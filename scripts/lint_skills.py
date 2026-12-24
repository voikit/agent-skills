#!/usr/bin/env python3
"""Lint the skills. Standard library only; no network.

Checks
  - frontmatter: name == folder, name pattern, description length and a "Use" trigger
  - SKILL.md is at most 500 lines
  - every file the SKILL.md points to (references/, assets/, scripts/) exists
  - every tool name written in backticks exists in shared/tool-map.json
  - text is plain ASCII (the skills are English; the assistant translates at run time)
  - no banned term (suppliers, engines, internal names) appears anywhere
  - copies of shared files are in sync, generated references are up to date
  - coverage: every Voikit tool is named by at least one skill, or is listed with a
    reason in scripts/uncovered-allow.txt (a tool no skill knows is a blind spot)
  - no stale phrase: wording that an older product made true (scripts/stale-phrases.txt)
  - one version: every skill and the bundle carry the version of .claude-plugin/plugin.json

Banned terms are deliberately NOT stored in this public repo. They are read from
  .banned-terms.local   (one term per line, git-ignored), and / or
  VOIKIT_BANNED_TERMS   (comma-separated; used by CI from a secret)
"""
import json
import os
import re
import subprocess
import sys

from common import ROOT, SKILLS_DIR, area, parse_frontmatter, read, skill_names

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TOKEN_RE = re.compile(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`")
WORD_RE = re.compile(r"`([a-z][a-z0-9_]*)`")  # any backticked word: tools such as `capabilities` have no underscore
POINTER_RE = re.compile(r"\b((?:references|assets|scripts)/[A-Za-z0-9._-]+)")
TEXT_EXT = (".md", ".py", ".json", ".yml", ".yaml", ".txt")
STALE_SKIP = ("stale-phrases.txt",)
SKIP_DIRS = {".git", "dist", "node_modules", "__pycache__"}

errors = []


def err(path, msg):
    errors.append(f"{os.path.relpath(path, ROOT)}: {msg}")


def load_tools():
    path = os.path.join(ROOT, "shared", "tool-map.json")
    if not os.path.exists(path):
        print("warning: shared/tool-map.json is missing; tool names are not checked")
        return None
    return {t["name"] for t in json.loads(read(path))["tools"]}


def load_allow():
    path = os.path.join(ROOT, "scripts", "lint-allow.txt")
    return {l.strip() for l in read(path).splitlines() if l.strip() and not l.startswith("#")}


def load_banned():
    terms = []
    local = os.path.join(ROOT, ".banned-terms.local")
    if os.path.exists(local):
        terms += [l.strip() for l in read(local).splitlines()]
    terms += os.environ.get("VOIKIT_BANNED_TERMS", "").split(",")
    return [t.strip().lower() for t in terms if t.strip() and not t.strip().startswith("#")]


def text_files():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.endswith(TEXT_EXT) and f != ".banned-terms.local":
                yield os.path.join(base, f)


def plugin_version():
    return json.loads(read(os.path.join(ROOT, ".claude-plugin", "plugin.json")))["version"]


def load_pairs(rel):
    """Lines of `key => reason` (comments and blanks skipped)."""
    path = os.path.join(ROOT, "scripts", rel)
    out = []
    if not os.path.exists(path):
        return out
    for line in read(path).splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, _, why = line.partition("=>")
        out.append((key.strip(), why.strip()))
    return out


def check_coverage(names, tools):
    """Every tool must be named by a skill: an unnamed tool is a job no assistant will find."""
    if tools is None:
        return
    named = set()
    for name in names:
        named |= set(WORD_RE.findall(read(os.path.join(SKILLS_DIR, name, "SKILL.md"))))
    allowed = dict(load_pairs("uncovered-allow.txt"))
    for tool in sorted(tools - named):
        if tool in allowed:
            if not allowed[tool]:
                errors.append(f"scripts/uncovered-allow.txt: `{tool}` needs a reason after =>")
            continue
        errors.append(f"coverage: no skill names the tool `{tool}`; teach a skill to use it, or list it in scripts/uncovered-allow.txt with a reason")
    for tool in sorted(set(allowed) - tools):
        errors.append(f"scripts/uncovered-allow.txt: `{tool}` is not a Voikit tool any more; remove the line")
    for tool in sorted(set(allowed) & named):
        errors.append(f"scripts/uncovered-allow.txt: `{tool}` is named by a skill now; remove the line")


def check_evals(names, tools):
    """Every skill has scenarios; every tool a scenario names exists."""
    path = os.path.join(ROOT, "evals", "scenarios.json")
    if not os.path.exists(path):
        return err(path, "missing")
    rows = json.loads(read(path)).get("scenarios", [])
    seen, count = set(), {}
    for r in rows:
        for key in ("id", "skill", "setup", "prompt", "must", "must_not"):
            if key not in r:
                err(path, f"scenario {r.get('id', '?')} lacks {key!r}")
        if r.get("id") in seen:
            err(path, f"scenario id used twice: {r.get('id')}")
        seen.add(r.get("id"))
        count[r.get("skill")] = count.get(r.get("skill"), 0) + 1
        if not r.get("must"):
            err(path, f"scenario {r.get('id')} has no 'must' line")
        if tools is not None:
            for line in list(r.get("must", [])) + list(r.get("must_not", [])):
                for tok in TOKEN_RE.findall(line):
                    if tok not in tools:
                        err(path, f"scenario {r.get('id')} names `{tok}`, which is not a Voikit tool")
    for name in list(names) + ["voikit", "every skill"]:
        if count.get(name, 0) < 2:
            err(path, f"{name}: needs at least two scenarios, has {count.get(name, 0)}")
    for name in sorted(set(count) - set(names) - {"voikit", "every skill"}):
        err(path, f"scenarios for {name!r}, which is not a skill")


def check_stale(path, text, stale):
    for pattern, why in stale:
        m = re.search(pattern, text, re.I)
        if m:
            line = text.count("\n", 0, m.start()) + 1
            err(path, f"line {line}: stale wording /{pattern}/ - {why}")


def check_skill(name, tools, allow):
    path = os.path.join(SKILLS_DIR, name, "SKILL.md")
    text = read(path)
    meta, body = parse_frontmatter(text)
    if meta is None:
        return err(path, "no frontmatter")
    version = (meta.get("metadata") or {}).get("version") if isinstance(meta.get("metadata"), dict) else None
    if version != plugin_version():
        err(path, f"metadata.version is {version!r}; the set is released as one version: {plugin_version()!r} (.claude-plugin/plugin.json)")
    if tools is not None and set(WORD_RE.findall(body)) & tools and f"references/tools-{area(name)}.md" not in body:
        err(path, f"names tools but does not point to references/tools-{area(name)}.md")
    if meta.get("name") != name:
        err(path, f"frontmatter name {meta.get('name')!r} != folder {name!r}")
    if not NAME_RE.match(name) or len(name) > 64:
        err(path, "bad skill name")
    desc = meta.get("description", "")
    if not 40 <= len(desc) <= 1024:
        err(path, f"description length {len(desc)} (want 40-1024)")
    if "Use " not in desc:
        err(path, 'description must say when to use the skill ("Use when ...")')
    if "<" in desc or ">" in desc:
        err(path, "description must not contain angle brackets")
    if not isinstance(meta.get("metadata"), dict) or meta["metadata"].get("tier") not in ("core", "premium"):
        err(path, "metadata.tier must be core or premium")
    if text.count("\n") > 500:
        err(path, "SKILL.md is longer than 500 lines")
    for rel in sorted(set(POINTER_RE.findall(body))):
        if not os.path.exists(os.path.join(SKILLS_DIR, name, rel)):
            err(path, f"points to a missing file: {rel}")
    if "references/operating-rules.md" not in body:
        err(path, "must tell the assistant to read references/operating-rules.md")


def check_bundle(names):
    """bundle/voikit.md is the router of the single-file skill built by build_release.py."""
    path = os.path.join(ROOT, "bundle", "voikit.md")
    if not os.path.exists(path):
        return err(path, "missing (the single-file voikit skill is built from it)")
    meta, body = parse_frontmatter(read(path))
    if meta is None or meta.get("name") != "voikit":
        err(path, 'frontmatter name must be "voikit"')
    desc = (meta or {}).get("description", "")
    if not 40 <= len(desc) <= 1024 or "Use " not in desc or "<" in desc or ">" in desc:
        err(path, "description: 40-1024 characters, says when to use, no angle brackets")
    listed = set(re.findall(r"`references/(voikit-[a-z0-9-]+)\.md`", body))
    for name in sorted(set(names) - listed):
        err(path, f"does not route to references/{name}.md")
    for name in sorted(listed - set(names) - {"voikit-something"}):
        err(path, f"routes to references/{name}.md but there is no such skill")
    if ((meta or {}).get("metadata") or {}).get("version") != plugin_version():
        err(path, f"metadata.version must be {plugin_version()!r} (.claude-plugin/plugin.json)")
    shared = {"references/" + f for f in os.listdir(os.path.join(ROOT, "shared")) if f.endswith(".md")}
    shared |= {"references/" + f for f in os.listdir(os.path.join(ROOT, "shared", "generated")) if f.endswith(".md")}
    for rel in sorted(set(POINTER_RE.findall(body))):
        if rel.startswith("references/") and not rel.startswith("references/voikit-") and rel not in shared:
            err(path, f"points to {rel}, which is not in shared/")
    if "{{VERSION}}" not in body or not os.path.exists(os.path.join(ROOT, "bundle", "openai.yaml")):
        err(path, "needs the {{VERSION}} line and bundle/openai.yaml beside it")


def check_tool_names(path, tools, allow):
    if tools is None:
        return
    prefixes = {t.split("_")[0] for t in tools if "_" in t}
    for tok in sorted(set(TOKEN_RE.findall(read(path)))):
        if tok in tools or tok in allow:
            continue
        if tok.split("_")[0] in prefixes:
            err(path, f"`{tok}` looks like a tool name but is not in shared/tool-map.json")


def main():
    tools, allow, banned = load_tools(), load_allow(), load_banned()
    names = skill_names()
    if not names:
        err(SKILLS_DIR, "no skills found")
    for name in names:
        check_skill(name, tools, allow)
    check_bundle(names)
    check_coverage(names, tools)
    check_evals(names, tools)
    stale = load_pairs("stale-phrases.txt")
    product = os.path.join(ROOT, "shared", "product", "product.json")
    if tools is not None and os.path.exists(product):
        snap = {t["name"] for t in json.loads(read(product))["tools"]}
        if snap != tools:
            errors.append("shared/tool-map.json and shared/product/product.json list different tools; run scripts/refresh_from_product.py")
    for path in text_files():
        rel = os.path.relpath(path, ROOT)
        text = read(path)
        for i, line in enumerate(text.splitlines(), 1):
            bad = [c for c in line if ord(c) > 126 or (ord(c) < 32 and c != "\t")]
            if bad:
                err(path, f"line {i}: non-ASCII character {bad[0]!r}")
                break
        if path.endswith(".md") and not rel.startswith(("CHANGELOG", os.path.join("shared", "product"))) and rel != os.path.join("docs", "keeping-in-step.md"):
            check_stale(path, text, stale)
        low = text.lower()
        for term in banned:
            if re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", low):
                err(path, "contains a banned term (see .banned-terms.local)")
                break
        if path.endswith(".md") and not rel.startswith(os.path.join("shared", "tool-map")):
            check_tool_names(path, tools, allow)
    gen = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "generate_references.py"), "--check"], capture_output=True, text=True)
    if gen.returncode != 0:
        errors.append((gen.stdout + gen.stderr).strip())
    sync = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "sync_shared.py"), "--check"], capture_output=True, text=True)
    if sync.returncode != 0:
        errors.append(sync.stdout.strip())
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} problem(s)")
        sys.exit(1)
    note = "" if banned else " (no banned-terms list loaded)"
    print(f"ok: {len(names)} skills, {0 if tools is None else len(tools)} known tools{note}")


if __name__ == "__main__":
    main()
