#!/usr/bin/env python3
"""Refresh the product snapshot the skills are generated from.

The skills name Voikit tools, panel pages and settings. Those facts live in the
Voikit product source, and they change. This script reads them from a checkout
of the product and writes ONE file:

    shared/product/product.json      the snapshot (English, ASCII, no vendors)

and then rebuilds everything derived from it:

    shared/tool-map.json / .md       the tool list the lint checks names against
    shared/generated/...             reference files (scripts/generate_references.py)
    skills/*/references/...          the copies (scripts/sync_shared.py)

Maintainers (the product source is private):

    python3 scripts/refresh_from_product.py --app ../app

When the product checkout carries exports/agent-skills/product.json (written by
the product's own exporter, which imports the real tool registry), the tools are
taken from it; otherwise they are read from the tool definitions directly. Both
paths are checked against exports/agent-skills/tools.lock when it exists.

Anyone else can refresh just the tool list from a live connection:

    VOIKIT_MCP_TOKEN=... python3 scripts/refresh_from_product.py --url https://voikit.ai/mcp

Nothing here copies a tool's arguments or schema: only names, risk flags, a
one-line digest of what the tool is for, page addresses and field meanings.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.request

from common import ROOT

PRODUCT = os.path.join(ROOT, "shared", "product", "product.json")
TOOLS_DIR = "server/services/agent-tools/domains"

# ---------------------------------------------------------------- text helpers

_MAP = {
    "\u2014": "-", "\u2013": "-", "\u2212": "-", "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
    "\u2192": "->", "\u2190": "<-", "\u2264": "<=", "\u2265": ">=", "\u00b7": ";", "\u2026": "...", "\u00d7": "x",
    "\u2039": "<", "\u203a": ">", "\u00b0": " degrees", "\u2248": "about ", "\u2260": "!=", "\u270b": "",
}


def ascii_text(s):
    """English, ASCII. Quoted Persian examples become "..."; stray characters go."""
    s = s or ""
    # a guillemet quote: keep it when it is ASCII inside, otherwise it is a Persian example
    s = re.sub(r"\u00ab([^\u00bb]*)\u00bb", lambda m: '"' + m.group(1) + '"' if all(ord(c) < 127 for c in m.group(1)) else '"..."', s)
    for a, b in _MAP.items():
        s = s.replace(a, b)
    s = "".join(c if 31 < ord(c) < 127 else " " for c in s)
    s = re.sub(r"\(\s*(?:e\.g\.|for example|such as)?[\s,;:]*\"\.\.\.\"(?:[\s,/]*(?:or|and)?[\s,/]*\"\.\.\.\")*\s*\)", "", s)
    s = re.sub(r"(?:,|;)?\s*(?:e\.g\.|for example|such as|like)\s+\"\.\.\.\"(?:[\s,/]*(?:or|and)?[\s,/]*\"\.\.\.\")*", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([,.;:)])", r"\1", s)
    s = re.sub(r"\(\s+", "(", s)
    return s


def digest(desc, limit=280):
    """The first sentences of a description, cut at a sentence end."""
    d = ascii_text(desc)
    if len(d) <= limit:
        return d
    cut = d[:limit]
    m = list(re.finditer(r"[.;:](?=\s)", cut))
    if m and m[-1].end() > limit * 0.45:
        return cut[: m[-1].end()].rstrip(";:") .rstrip() + ("" if cut[m[-1].end() - 1] == "." else ".")
    return cut.rsplit(" ", 1)[0].rstrip(",;:") + " ..."


def strings(expr):
    """Join the string literals of a TypeScript expression ("a" + `b` + 'c')."""
    out = []
    for m in re.finditer(r'"((?:[^"\\\n]|\\.)*)"|`((?:[^`\\]|\\.)*)`|\'((?:[^\'\\\n]|\\.)*)\'', expr, re.S):
        s = next(g for g in m.groups() if g is not None)
        s = re.sub(r"\$\{[^}]*\}", "", s)
        out.append(s.replace('\\"', '"').replace("\\'", "'").replace("\\`", "`").replace("\\n", " ").replace("\\\\", "\\"))
    return "".join(out)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


_STR = r"(\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'|`(?:[^`\\]|\\.)*`)"


def bi_en(block, key):
    """The English side of `key: { fa: "...", en: "..." }` or `key: L("fa", "en")` / `T('fa', 'en')`."""
    m = re.search(r"\b" + key + r":\s*\{[^{}]*?\ben:\s*" + _STR, block, re.S)
    if m:
        return ascii_text(strings(m.group(1)))
    m = re.search(r"\b" + key + r":\s*[A-Z]\(\s*" + _STR + r"\s*,\s*" + _STR, block, re.S)
    return ascii_text(strings(m.group(2))) if m else ""


# ---------------------------------------------------------------- tools


def _field(head, key):
    m = re.search(r"\b" + key + r":\s*\"([^\"]+)\"", head)
    return m.group(1) if m else None


def _description(head):
    m = re.search(r"\bdescription:\s*((?:\s*\+?\s*(?:\"(?:[^\"\\\n]|\\.)*\"|`(?:[^`\\]|\\.)*`))+)", head, re.S)
    return strings(m.group(1)) if m else ""


def tools_from_source(app):
    folder = os.path.join(app, TOOLS_DIR)
    if not os.path.isdir(folder):
        sys.exit(f"no tool definitions under {folder}")
    tools = []
    for path in sorted(glob.glob(os.path.join(folder, "*.ts"))):
        src = read(path)
        for block in re.split(r"\bdefineTool\(\{", src)[1:]:
            head = re.split(r"\n\s*(?:run|prepare):", block[:14000])[0]
            name = re.search(r"\bname:\s*\"([a-z0-9_]+)\"", head)
            if not name:  # a helper that builds tools (e.g. partTool): handled below
                continue
            surfaces = re.search(r"surfaces:\s*\[([^\]]*)\]", block[:16000])
            perm = re.search(r"\bpermission:\s*(\[[^\]]*\]|\"[^\"]+\")", head)
            title = bi_en(head, "title")
            tools.append(
                {
                    "name": name.group(1),
                    "domain": _field(head, "domain"),
                    "kind": _field(head, "kind"),
                    "risk": _field(head, "risk"),
                    "sensitive": bool(re.search(r"\bsensitive:\s*true", head)),
                    "customer_facing": bool(re.search(r"\bcustomerFacing:\s*true", head)),
                    "risk_reducer": bool(re.search(r"\briskReducer:\s*true", head)),
                    "title": title,
                    "permission": sorted(re.findall(r"\"([^\"]+)\"", perm.group(1))) if perm else [],
                    "summary": digest(_description(head)),
                    "mcp": bool(surfaces and '"mcp"' in surfaces.group(1)),
                }
            )
        # tools made by a local helper: helper("name", "...", { fa, en }, "description", {...})
        for helper in re.finditer(r"\nfunction (\w+)\(name: string[^)]*\)\s*\{\s*defineTool\(\{(.*?)\n\s*prepare:", src, re.S):
            fn, body = helper.group(1), helper.group(2)
            for call in re.finditer(r"\n" + fn + r"\(\"([a-z0-9_]+)\",\s*\"[a-z_]+\",\s*(\{[^{}]*\}),\s*(\"(?:[^\"\\]|\\.)*\")", src):
                surfaces = re.search(r"surfaces:\s*\[([^\]]*)\]", body)
                perm = re.search(r"\bpermission:\s*(\[[^\]]*\]|\"[^\"]+\")", body)
                tools.append(
                    {
                        "name": call.group(1),
                        "domain": _field(body, "domain"),
                        "kind": _field(body, "kind"),
                        "risk": _field(body, "risk"),
                        "sensitive": bool(re.search(r"\bsensitive:\s*true", body)),
                        "customer_facing": bool(re.search(r"\bcustomerFacing:\s*true", body)),
                        "risk_reducer": bool(re.search(r"\briskReducer:\s*true", body)),
                        "title": bi_en("title: " + call.group(2), "title"),
                        "permission": sorted(re.findall(r"\"([^\"]+)\"", perm.group(1))) if perm else [],
                        "summary": digest(strings(call.group(3))),
                        "mcp": bool(surfaces and '"mcp"' in surfaces.group(1)),
                    }
                )
    seen = {}
    for t in tools:
        if t["name"] in seen:
            sys.exit(f"tool defined twice: {t['name']}")
        seen[t["name"]] = t
    return [{k: v for k, v in t.items() if k != "mcp"} for t in tools if t["mcp"]]


def rpc(url, token, session, method, params=None, notify=False):
    body = {"jsonrpc": "2.0", "method": method}
    if params is not None:
        body["params"] = params
    if not notify:
        body["id"] = 1
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "Authorization": "Bearer " + token}
    if session:
        headers["Mcp-Session-Id"] = session
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=60) as res:
        session = res.headers.get("Mcp-Session-Id") or session
        raw = res.read().decode("utf-8")
    if notify or not raw.strip():
        return None, session
    if raw.lstrip().startswith("{"):
        return json.loads(raw), session
    for line in raw.splitlines():  # server-sent events
        if line.startswith("data:"):
            msg = json.loads(line[5:].strip())
            if msg.get("id") == 1:
                return msg, session
    raise SystemExit("no JSON-RPC answer from the server")


def tools_from_live(url):
    token = os.environ.get("VOIKIT_MCP_TOKEN")
    if not token:
        sys.exit("set VOIKIT_MCP_TOKEN (never pass a token on the command line)")
    init = {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "voikit-agent-skills", "version": "0.2.0"}}
    _, session = rpc(url, token, None, "initialize", init)
    rpc(url, token, session, "notifications/initialized", notify=True)
    tools, cursor = [], None
    while True:
        msg, session = rpc(url, token, session, "tools/list", {"cursor": cursor} if cursor else {})
        result = msg.get("result") or {}
        for t in result.get("tools", []):
            meta, ann = t.get("_meta") or {}, t.get("annotations") or {}
            tools.append(
                {
                    "name": t["name"],
                    "domain": meta.get("ai.voikit/domain"),
                    "kind": meta.get("ai.voikit/kind"),
                    "risk": meta.get("ai.voikit/risk"),
                    "sensitive": bool(ann.get("destructiveHint")),
                    "customer_facing": None,
                    "risk_reducer": None,
                    "title": ascii_text(t.get("title") or ""),
                    "permission": [],
                    "summary": digest(t.get("description") or ""),
                }
            )
        cursor = result.get("nextCursor")
        if not cursor:
            return tools


# ---------------------------------------------------------------- the rest of the product


def blocks(src, start_re):
    """Top-level `{ ... }` objects that follow a match of start_re, by brace depth."""
    out = []
    for m in re.finditer(start_re, src):
        i = src.find("{", m.start())
        depth, j, quote = 0, i, None
        while j < len(src):
            c = src[j]
            if quote:
                if c == "\\":
                    j += 1
                elif c == quote:
                    quote = None
            elif c in "\"'`":
                quote = c
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    out.append(src[i : j + 1])
                    break
            j += 1
    return out


def sections(app):
    src = read(os.path.join(app, "shared/mcp/types.ts"))
    default = re.search(r"DEFAULT_TOOL_DOMAINS[^=]*=\s*\[([^\]]*)\]", src)
    default = set(re.findall(r"'([a-z]+)'", default.group(1))) if default else set()
    out = []
    body = src[src.index("TOOL_DOMAIN_INFO") :]
    for m in re.finditer(r"\n\s{2}([a-z]+):\s*\{([^\n]*)\},", body[: body.index("DEFAULT_TOOL_DOMAINS")]):
        row = m.group(2)
        en = re.search(r"\ben:\s*'([^']*)'", row)
        hint = re.search(r"hintEn:\s*'((?:[^'\\]|\\.)*)'", row)
        out.append({"key": m.group(1), "name": ascii_text(en.group(1)) if en else m.group(1), "covers": ascii_text(hint.group(1)) if hint else "", "always_on": "always: true" in row, "on_by_default": m.group(1) in default or "always: true" in row})
    return out


def approval_modes(app):
    src = read(os.path.join(app, "shared/mcp/types.ts"))
    body = src[src.index("APPROVAL_MODE_INFO") : src.index("DIRECT_APPROVAL_MODES")]
    out = []
    for b in re.finditer(r"\n\s{2}([a-z]+):\s*\{(.*?)\n\s{2}\},", body, re.S):
        en = re.search(r"\ben:\s*'([^']*)'", b.group(2))
        hint = re.search(r"hintEn:\s*'((?:[^'\\]|\\.)*)'", b.group(2))
        out.append({"key": b.group(1), "name": ascii_text(en.group(1)), "meaning": ascii_text(hint.group(1))})
    return out


def places(app):
    src = read(os.path.join(app, "server/services/assistant/guide-map.ts"))
    body = src[src.index("GUIDE_PLACES") : src.index("PLACE_ALIASES")]
    out = []
    for m in re.finditer(r"\n\s{2}([a-z_]+):\s*\{\s*href:\s*\"([^\"]+)\",\s*fa:\s*" + _STR + r",\s*en:\s*" + _STR, body):
        out.append({"key": m.group(1), "path": m.group(2), "name": ascii_text(strings(m.group(4)))})
    return out


def help_cards(app):
    out = []
    for path in sorted(glob.glob(os.path.join(app, "server/services/assistant/knowledge/cards/*.md"))):
        text = read(path)
        href = re.search(r"^href:\s*(\S*)", text, re.M)
        out.append({"id": os.path.basename(path)[:-3], "path": (href.group(1) if href else "") or None, "sha": hashlib.sha256(text.encode()).hexdigest()[:12]})
    return out


def operator_fields(app):
    src = read(os.path.join(app, "server/services/agents/agent-fields.ts"))
    body = src[src.index("export const AgentPatchSchema") :]
    body = body[: body.index(".partial()")]
    consts = {m.group(1): re.findall(r"\"([a-z_]+)\"", m.group(2)) for m in re.finditer(r"export const ([A-Z_]+)\s*=\s*\[([^\]]*)\]\s*as const", src)}
    for imp in re.finditer(r"import \{([^}]*)\} from \"(@shared/[^\"]+)\"", src):
        p = os.path.join(app, imp.group(2).replace("@shared", "shared") + ".ts")
        if os.path.exists(p):
            for m in re.finditer(r"export const ([A-Z_]+)\s*=\s*\[([^\]]*)\]\s*as const", read(p)):
                consts.setdefault(m.group(1), re.findall(r"[\"']([a-z_]+)[\"']", m.group(2)))
    out = []
    for m in re.finditer(r"\n\s{4}([a-zA-Z]+):\s*(z(?:.|\n)*?)(?=,\n\s{4}[a-zA-Z]+:\s*z|,\n\s{2}\}\))", body):
        expr = m.group(2)
        d = re.search(r"\.describe\(\s*(\"(?:[^\"\\]|\\.)*\")", expr)
        en = re.search(r"\.enum\(([A-Z_]+)\)", expr)
        kind = "choice" if ".enum(" in expr else "yes/no" if "z.boolean" in expr else "number" if "z.number" in expr else "list" if "z.array" in expr else "text"
        out.append({"field": m.group(1), "kind": kind, "choices": consts.get(en.group(1), []) if en else [], "meaning": ascii_text(strings(d.group(1))) if d else ""})
    return out


def smart_defaults(app):
    src = read(os.path.join(app, "shared/defaults/catalog.ts"))
    out = []
    for b in blocks(src[src.index("export const RULES") :], r"\n\s{2}\{\n(?:\s*//[^\n]*\n)*\s{4}key:"):
        key = re.search(r"key:\s*\"([^\"]+)\"", b)
        risk = re.search(r"\n\s{4}risk:\s*\"([a-z]+)\"", b)
        link = re.search(r"\n\s{4}link:\s*\"([^\"]+)\"", b)
        out.append({"key": key.group(1), "area": _field(b, "domain"), "name": bi_en(b, "title"), "applied": {"auto": "by itself", "suggest": "offered; the owner accepts"}.get(risk.group(1) if risk else "", "offered; the owner accepts"), "path": link.group(1) if link else None})
    return out


def templates(app):
    src = read(os.path.join(app, "shared/agent-templates/catalog.ts"))
    out = []
    for b in blocks(src, r"\n\s{2}\{\n\s{4}slug:"):
        g = lambda k: (re.search(r"\b" + k + r":\s*'([^']+)'", b) or [None, None])[1]
        lst = lambda k: re.findall(r"'([a-z0-9_-]+)'", (re.search(r"\b" + k + r":\s*\[([^\]]*)\]", b) or [None, ""])[1])
        out.append(
            {
                "slug": g("slug"),
                "purpose": g("purpose"),
                "direction": g("direction"),
                "name": bi_en(b, "name"),
                "what": bi_en(b, "description"),
                "follows_up_task_types": lst("taskTypeSlugs"),
                "fits": lst("businessTags"),
                "needs_in_call": lst("required"),
                "can_use_in_call": lst("suggested"),
                "knowledge_it_needs": bi_en(b, "kbHint"),
            }
        )
    return out


def scenarios(app):
    src = read(os.path.join(app, "shared/onboarding/scenarios.ts"))
    out = []
    for b in blocks(src[src.index("DEFAULT_SCENARIOS") :], r"\n\s{2}\{\n\s{4}key:"):
        mode = re.search(r"\bmode:\s*\"([a-z_]+)\"", b)
        req = re.search(r"\brequires:\s*\[([^\]]*)\]", b)
        out.append({"key": _field(b, "key"), "name": bi_en(b, "title"), "what": bi_en(b, "summary"), "answering": mode.group(1) if mode else None, "needs": re.findall(r"\"([a-zA-Z_.]+)\"", req.group(1)) if req else []})
    return out


def campaign_stages(app):
    p = os.path.join(app, "shared/campaigns/campaign-stage.ts")
    if not os.path.exists(p):
        return []
    src = read(p)
    out = []
    body = src[src.index("STAGE_SENTENCES") :] if "STAGE_SENTENCES" in src else ""
    for m in re.finditer(r"\n\s{2}([a-z_]+):\s*\{[^\n]*?\ben:\s*\"((?:[^\"\\]|\\.)*)\"", body):
        out.append({"stage": m.group(1), "meaning": ascii_text(m.group(2))})
    return out


def versions(app, commit):
    v = json.loads(read(os.path.join(app, "package.json"))).get("version")
    if not commit:
        try:
            commit = subprocess.run(["git", "-C", app, "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True, timeout=20).stdout.strip() or None
        except Exception:
            commit = None
    return v, commit


# ---------------------------------------------------------------- write


def load_banned():
    terms = []
    local = os.path.join(ROOT, ".banned-terms.local")
    if os.path.exists(local):
        terms += [l.strip() for l in read(local).splitlines()]
    terms += os.environ.get("VOIKIT_BANNED_TERMS", "").split(",")
    return [t.strip().lower() for t in terms if t.strip() and not t.strip().startswith("#")]


def scrub(obj, banned, path="product"):
    """A vendor's name must never reach the public repository: fail loudly, say where."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            scrub(v, banned, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            scrub(v, banned, f"{path}[{i}]")
    elif isinstance(obj, str):
        low = obj.lower()
        for t in banned:
            if re.search(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", low):
                sys.exit(f"a banned term is in {path}: fix the wording in the product source (or drop the field) and run again")
        if any(ord(c) > 126 for c in obj):
            sys.exit(f"non-ASCII text in {path}")


def write_tool_map(tools, source, generated):
    tools = sorted(tools, key=lambda t: (t["domain"] or "", t["name"]))
    keep = ("name", "domain", "kind", "risk", "sensitive", "customer_facing", "risk_reducer", "title")
    out = {"generated": generated, "source": source, "count": len(tools), "tools": [{k: t.get(k) for k in keep} for t in tools]}
    with open(os.path.join(ROOT, "shared", "tool-map.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=True)
        f.write("\n")
    lines = ["# Voikit MCP tools", "", f"Generated {generated} from {source}. {len(tools)} tools. Do not edit by hand.", "", "A connection only sees the tools its role, sections, approval mode and plan allow;", "`capabilities` is the truth for one connection.", ""]
    domain = None
    for t in tools:
        if t["domain"] != domain:
            domain = t["domain"]
            lines += ["", f"## {domain}", "", "| Tool | Kind | Risk | Notes | What it is |", "|---|---|---|---|---|"]
        notes = [n for n, on in (("always owner-approved", t["sensitive"]), ("reaches customers", t["customer_facing"]), ("risk reducer", t["risk_reducer"])) if on]
        lines.append(f"| `{t['name']}` | {t['kind'] or ''} | {t['risk'] or ''} | {', '.join(notes)} | {t['title']} |")
    with open(os.path.join(ROOT, "shared", "tool-map.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--app", help="path of a checkout of the Voikit product")
    g.add_argument("--url", help="MCP server address, e.g. https://voikit.ai/mcp (tool list only)")
    p.add_argument("--commit", help="the product commit this snapshot is taken from (read from git when left out)")
    args = p.parse_args()
    today = datetime.date.today().isoformat()
    banned = load_banned()
    if not banned:
        print("warning: no banned-terms list loaded (.banned-terms.local or VOIKIT_BANNED_TERMS); the snapshot is not checked for vendor names")

    if args.url:
        tools = tools_from_live(args.url)
        scrub(tools, banned, "tools")
        write_tool_map(tools, "a live connection", today)
        print(f"wrote {len(tools)} tools to shared/tool-map.json (the rest of the snapshot needs --app)")
        return

    app = os.path.abspath(args.app)
    exported = os.path.join(app, "exports", "agent-skills", "product.json")
    source = "the product's tool definitions"
    tools = tools_from_source(app)
    if os.path.exists(exported):
        ex = json.load(open(exported, encoding="utf-8"))
        names, mine = {t["name"] for t in ex.get("tools", [])}, {t["name"] for t in tools}
        if names != mine:
            sys.exit("exports/agent-skills/product.json and the tool definitions disagree:\n  only exported: %s\n  only in source: %s\nrun the product's exporter again (npm run export:agent-skills)" % (sorted(names - mine), sorted(mine - names)))
        source = "the product's tool registry"
    lock = os.path.join(app, "exports", "agent-skills", "tools.lock")
    if os.path.exists(lock):
        locked = {l.strip() for l in read(lock).splitlines() if l.strip() and not l.startswith("#")}
        mine = {t["name"] for t in tools}
        if locked != mine:
            sys.exit("tools.lock and the tool definitions disagree:\n  only in lock: %s\n  only in source: %s\nrun npm run check:agent-skills -- --update in the product" % (sorted(locked - mine), sorted(mine - locked)))

    version, commit = versions(app, args.commit)
    product = {
        "meta": {"generated": today, "product_version": version, "product_commit": commit, "source": source},
        "tools": sorted(tools, key=lambda t: (t["domain"] or "", t["name"])),
        "sections": sections(app),
        "approval_modes": approval_modes(app),
        "pages": places(app),
        "operator_fields": operator_fields(app),
        "smart_defaults": smart_defaults(app),
        "operator_templates": templates(app),
        "setup_scenarios": scenarios(app),
        "campaign_stages": campaign_stages(app),
        "help_cards": help_cards(app),
    }
    for key in ("tools", "sections", "approval_modes", "pages", "operator_fields", "smart_defaults", "operator_templates", "setup_scenarios", "help_cards"):
        if not product[key]:
            sys.exit(f"nothing read for {key!r}: the product source changed shape; fix the reader in this script")
    scrub(product, banned)
    os.makedirs(os.path.dirname(PRODUCT), exist_ok=True)
    with open(PRODUCT, "w", encoding="utf-8") as f:
        json.dump(product, f, indent=1, ensure_ascii=True)
        f.write("\n")
    write_tool_map(product["tools"], f"{source} (product {version}, {commit or 'unknown commit'})", today)
    print("product %s (%s): %d tools, %d pages, %d operator fields, %d smart defaults, %d templates, %d scenarios, %d help cards" % (version, commit, len(tools), len(product["pages"]), len(product["operator_fields"]), len(product["smart_defaults"]), len(product["operator_templates"]), len(product["setup_scenarios"]), len(product["help_cards"])))
    here = os.path.dirname(os.path.abspath(__file__))
    for script in ("generate_references.py", "sync_shared.py"):
        if os.path.exists(os.path.join(here, script)):
            if subprocess.run([sys.executable, os.path.join(here, script)]).returncode != 0:
                sys.exit(f"{script} failed")


if __name__ == "__main__":
    main()
