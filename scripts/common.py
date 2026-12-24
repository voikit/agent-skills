"""Helpers shared by the repo scripts. Standard library only."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")

# shared/<file>            -> copied into skills/<skill>/references/<file>
# shared/generated/<file>  -> the same (built by scripts/generate_references.py)
# templates/<file>         -> copied into skills/<skill>/assets/<file>
# shared/scripts/<file>    -> copied into skills/<skill>/scripts/<file>
# "*" means every skill. Skills are named without the "voikit-" prefix here.
# Every skill also gets its own references/tools-<area>.md (see tools_targets).
_PANEL = [
    "mcp", "onboarding", "ai-agents", "knowledge-base", "call-center", "phone-systems", "crm-followups",
    "crm-contacts", "sms", "conversations", "campaigns", "billing-plans", "support",
    "premium-onboarding", "premium-scenario-design", "premium-handover",
]
_SYNC = {
    "shared/operating-rules.md": ("references", "*"),
    "shared/answering-modes.md": ("references", ["onboarding", "call-center", "industry-playbooks", "premium-scenario-design"]),
    "shared/panel-only.md": ("references", _PANEL),
    "shared/troubleshooting.md": ("references", ["support", "mcp", "qa-testing", "premium-hypercare"]),
    "shared/intent-map.md": ("references", ["mcp", "support"]),
    "shared/generated/panel-map.md": ("references", _PANEL),
    "shared/generated/connection.md": ("references", ["mcp"]),
    "shared/generated/operator-settings.md": ("references", ["ai-agents"]),
    "shared/generated/operator-templates.md": ("references", ["ai-agents", "crm-followups", "premium-scenario-design"]),
    "shared/generated/setup-scenarios.md": ("references", ["onboarding", "industry-playbooks", "premium-scenario-design"]),
    "shared/generated/smart-defaults.md": ("references", ["onboarding", "industry-playbooks", "premium-scenario-design"]),
    "shared/generated/campaign-stages.md": ("references", ["campaigns"]),
    "shared/scripts/text_check.py": ("scripts", ["ai-agents", "business-memory", "instagram-automation", "sms"]),
    "templates/business-brief.md": ("assets", ["onboarding", "premium-onboarding", "premium-intake"]),
    "templates/proposal.md": ("assets", ["premium-scenario-design"]),
    "templates/handover.md": ("assets", ["premium-handover"]),
    "templates/golive-checklist.md": ("assets", ["qa-testing", "onboarding", "premium-handover"]),
}
SYNC_MAP = {src: (sub, who if who == "*" else ["voikit-" + w for w in who]) for src, (sub, who) in _SYNC.items()}


def area(skill):
    """voikit-call-center -> call-center (used in per-skill file names)."""
    return skill[len("voikit-") :] if skill.startswith("voikit-") else skill


def tools_targets():
    """(source, destination) of each skill's own generated tool reference."""
    for skill in skill_names():
        src = os.path.join(ROOT, "shared", "generated", f"tools-{area(skill)}.md")
        if os.path.exists(src):
            yield os.path.relpath(src, ROOT), os.path.join(SKILLS_DIR, skill, "references", f"tools-{area(skill)}.md")


def skill_names():
    return sorted(
        d
        for d in os.listdir(SKILLS_DIR)
        if os.path.isfile(os.path.join(SKILLS_DIR, d, "SKILL.md"))
    )


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_frontmatter(text):
    """Minimal YAML subset: `key: value`, folded `key: >-` blocks, one-level maps."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    raw, body = text[4:end], text[end + 5 :]
    data, key, mode = {}, None, None
    for line in raw.split("\n"):
        if not line.strip():
            continue
        if line[0] not in " \t":
            k, _, v = line.partition(":")
            k, v = k.strip(), v.strip()
            if v in (">-", ">", "|", "|-"):
                data[k], key, mode = "", k, "text"
            elif v == "":
                data[k], key, mode = {}, k, "map"
            else:
                data[k], key, mode = v.strip("\"'"), None, None
        elif key and mode == "text":
            data[key] = (data[key] + " " + line.strip()).strip()
        elif key and mode == "map":
            k, _, v = line.strip().partition(":")
            data[key][k.strip()] = v.strip().strip("\"'")
    return data, body
