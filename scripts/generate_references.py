#!/usr/bin/env python3
"""Build the generated reference files from the product snapshot.

Input   shared/product/product.json   (scripts/refresh_from_product.py)
        shared/panel/pages.json       (English notes for each panel page)
        skills/*/SKILL.md             (which tools each skill names)

Output  shared/generated/*.md         then scripts/sync_shared.py copies them
                                      into the skills that use them.

Needs no product checkout: anyone can run it. `--check` exits 1 when a file on
disk differs from what would be generated (the lint and CI use it).
"""
import json
import os
import re
import sys

from common import ROOT, SKILLS_DIR, area, read, skill_names

OUT = os.path.join(ROOT, "shared", "generated")
TOKEN_RE = re.compile(r"`([a-z][a-z0-9_]*)`")


def product():
    return json.loads(read(os.path.join(ROOT, "shared", "product", "product.json")))


def stamp(p):
    m = p["meta"]
    return f"Generated from Voikit {m['product_version']} on {m['generated']}. Do not edit: run `python3 scripts/generate_references.py`."


def when_applies(t):
    """What happens when the tool is called, from the approval rules of the product."""
    if t["kind"] == "read":
        return "reads only"
    if t["kind"] == "control":
        return "no approval needed; changes no settings"
    if t.get("risk_reducer"):
        return "applies at once in every mode that can write (it makes things safer)"
    if t.get("customer_facing"):
        return "ALWAYS waits for the owner, also under full trust (it reaches a customer)"
    if t.get("sensitive"):
        return "waits for the owner in every mode below full trust"
    return {
        "low": "applies at once in assisted mode and above; waits in propose mode",
        "medium": "applies at once in autonomous mode and above; otherwise waits",
        "high": "waits for the owner in every mode below full trust",
    }.get(t.get("risk") or "", "follows the approval mode")


def cell(s):
    return (s or "").replace("|", "/").replace("\n", " ")


def tools_file(p, skill, names):
    by = {t["name"]: t for t in p["tools"]}
    sections = {s["key"]: s["name"] for s in p["sections"]}
    mine = [by[n] for n in sorted(names) if n in by]
    order = {"read": 0, "write": 1, "control": 2}
    mine.sort(key=lambda t: (order.get(t["kind"], 3), t["name"]))
    need = sorted({sections.get(t["domain"], t["domain"]) for t in mine if t["domain"] != "account"})
    lines = [
        f"# Tools of `{skill}`",
        "",
        stamp(p),
        "",
        "What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.",
        "",
        "Sections of the connection these tools belong to: " + (", ".join(need) if need else "Account & help (always on)") + ".",
        "",
        "| Tool | What it is for | Kind | When you call it |",
        "|---|---|---|---|",
    ]
    for t in mine:
        kind = t["kind"] + (f", {t['risk']} risk" if t["kind"] == "write" and t.get("risk") else "")
        lines.append(f"| `{t['name']}` | {cell(t['summary'] or t['title'])} | {kind} | {when_applies(t)} |")
    return "\n".join(lines) + "\n"


def panel_map(p):
    notes = json.loads(read(os.path.join(ROOT, "shared", "panel", "pages.json")))
    lines = [
        "# The Voikit panel, page by page",
        "",
        stamp(p),
        "",
        "Use it to tell the owner where something is, and to know what only the panel can do. Paths are the same in every language; the page names here are the English ones. For the name in the owner's own language call `search_help`, and say that name. Sections a plan does not include show a lock and the plan that opens them; `feature_availability` tells you which.",
        "",
        "| Page | Path | What the owner does there | Only here (no tool does it) |",
        "|---|---|---|---|",
    ]
    for page in p["pages"]:
        n = notes.get(page["key"], {})
        lines.append(f"| {cell(page['name'])} | `{page['path']}` | {cell(n.get('what', ''))} | {cell(n.get('only_here', '')) or '-'} |")
    return "\n".join(lines) + "\n"


FIELD_NOTES = {
    "name": "The operator's name, as callers hear it.",
    "description": "A note for the team; callers never hear it.",
    "temperature": "How freely it words answers. Leave it unless the owner complains of stiff or loose answers.",
    "maxTokens": "The longest single answer. Phone answers should stay short.",
    "silenceTimeoutMs": "How long it waits in silence before it speaks again.",
    "maxDurationSeconds": "The longest call. Time with a colleague after a transfer does not count.",
    "endCallOnSilence": "Hang up when the caller stays silent.",
    "memoryRetentionDays": "How long it remembers a returning caller.",
    "detectLanguageEnabled": "Answer in the caller's language when it differs from the operator's.",
    "appointmentBookingEnabled": "The operator may book into the account's calendar.",
    "endConversationEnabled": "The operator may end the call itself once the caller is done.",
    "transferEnabled": "The operator may connect callers to a person.",
    "transferTimeoutSeconds": "How long a colleague's phone rings before the operator comes back.",
    "transferMessage": "The sentence said before connecting.",
    "transferResumeOnAgentHangup": "The operator comes back to the caller when the colleague hangs up.",
    "messagingSmsEnabled": "Send an SMS after the call.",
    "messagingSmsTemplate": "The text of that SMS. A text with a link or number waits for the owner below full trust.",
    "messagingEmailEnabled": "Send an e-mail after the call.",
    "messagingEmailTemplate": "The text of that e-mail.",
    "messagingWhatsappEnabled": "Send a WhatsApp message after the call.",
    "messagingWhatsappTemplate": "The text of that message.",
    "isActive": "On or off. Prefer the on/off tool: it refuses while a route still points at the operator.",
}


def operator_settings(p):
    lines = [
        "# Operator settings",
        "",
        stamp(p),
        "",
        "Every setting of an AI operator that `agents_update` can change, with what it means. Read `agents_get` first: it lists which of these the kind of operator supports. Pass only what changes. Voice and model ids come from `agents_list_voices` and `agents_list_models`; never name the engine or vendor behind a voice.",
        "",
        "| Setting | Kind | Meaning |",
        "|---|---|---|",
    ]
    for f in p["operator_fields"]:
        meaning = f["meaning"] or FIELD_NOTES.get(f["field"], "")
        if f["choices"] and not all(c in meaning for c in f["choices"]):
            meaning = (meaning + " Choices: " + ", ".join(f["choices"]) + ".").strip()
        lines.append(f"| {f['field']} | {f['kind']} | {cell(meaning)} |")
    return "\n".join(lines) + "\n"


def smart_defaults(p):
    lines = [
        "# Smart defaults: what Voikit fits to a kind of business",
        "",
        stamp(p),
        "",
        "Voikit lays the panel out from the business profile. `settings_smart_defaults_get` returns, for THIS account, each setting below with its current value, the recommended value, why, and its state (applied, offered, the owner's own, manual). Start every configuration job from that answer; this list only tells you what to expect in it. A setting the owner chose is never overwritten.",
        "",
        "| Setting | Area | How it is applied | Where it lives |",
        "|---|---|---|---|",
    ]
    for s in p["smart_defaults"]:
        lines.append(f"| {cell(s['name'])} | {s['area']} | {s['applied']} | {('`' + s['path'] + '`') if s['path'] else '-'} |")
    return "\n".join(lines) + "\n"


def operator_templates(p):
    lines = [
        "# Operator templates",
        "",
        stamp(p),
        "",
        "The ready templates an operator is built from. `agents_list_templates` returns them live for this account, with the setup questions to answer and which CRM task types still have no follow-up operator. Pick by the job, not by the department's name. One operator per job.",
        "",
        "| Template | Job | Direction | What it does | Follows up (CRM task types) | Knowledge it needs |",
        "|---|---|---|---|---|---|",
    ]
    for t in p["operator_templates"]:
        lines.append(f"| {t['slug']} ({cell(t['name'])}) | {t['purpose']} | {t['direction']} | {cell(t['what'])} | {', '.join(t['follows_up_task_types']) or '-'} | {cell(t['knowledge_it_needs']) or '-'} |")
    return "\n".join(lines) + "\n"


ANSWERING = {
    "ai_only": "1. AI operator only",
    "ai_first": "2. AI operator first, transfer when needed",
    "team_first": "3. Team first, AI operator as backup",
    "ivr": "4. Phone menu",
    "smart_reception": "5. Smart reception",
    "after_hours": "6. After hours only",
    "after_hours_only": "6. After hours only",
}


def setup_scenarios(p):
    lines = [
        "# Setup scenarios",
        "",
        stamp(p),
        "",
        "The ready designs Voikit's own setup offers. Each is one of the six answering modes plus defaults for a kind of business. Use them as the starting layout of a proposal; what a design needs must be confirmed with `feature_availability` for this account.",
        "",
        "| Scenario | What happens | Answering mode | Needs |",
        "|---|---|---|---|",
    ]
    for s in p["setup_scenarios"]:
        lines.append(f"| {cell(s['name'])} | {cell(s['what'])} | {ANSWERING.get(s['answering'], s['answering'] or '-')} | {', '.join(s['needs']) or '-'} |")
    return "\n".join(lines) + "\n"


def connection(p):
    lines = [
        "# The connection: sections, approval modes, what waits",
        "",
        stamp(p),
        "",
        "`capabilities` is the truth for one connection. This page explains what its answer means.",
        "",
        "## Sections (tool groups)",
        "",
        "The owner switches sections on per connection. A tool whose section is off is not in your tool list.",
        "",
        "| Section | Covers | On by default |",
        "|---|---|---|",
    ]
    for s in p["sections"]:
        lines.append(f"| {s['name']} | {cell(s['covers'])} | {'always' if s['always_on'] else 'yes' if s['on_by_default'] else 'no'} |")
    lines += ["", "## Approval modes", "", "| Mode | What it means |", "|---|---|"]
    for m in p["approval_modes"]:
        lines.append(f"| {m['name']} | {cell(m['meaning'])} |")
    lines += [
        "",
        "## What applies at once, by mode",
        "",
        "| The change | Propose | Assisted | Autonomous | Full trust |",
        "|---|---|---|---|---|",
        "| Makes things safer (pause a campaign, cancel a scheduled call) | at once | at once | at once | at once |",
        "| Low risk | waits | at once | at once | at once |",
        "| Medium risk | waits | waits | at once | at once |",
        "| High risk | waits | waits | waits | at once |",
        "| Sensitive tool (bulk delete and the like) | waits | waits | waits | at once |",
        "| Text that reaches customers and holds a link, a phone number or a card number | waits | waits | waits | at once |",
        "| Bulk change, a new outside phone number for calls, a restore | waits | waits | waits | at once, and the owner is told |",
        "| Goes straight to a customer now (a reply, an SMS, a product card, an AI call) | waits | waits | waits | waits |",
        "",
        "Read only: no write tool is offered at all. The plan can cap the mode (changes with approval only, or no contact with customers); `capabilities` shows it.",
        "",
        "Full trust is given by the owner with a one-time code, for a set time. Under it do not ask the owner to confirm account changes: they apply. Still show customer-facing text before you write it, and still ask before anything that reaches a customer.",
    ]
    return "\n".join(lines) + "\n"


def campaign_stages(p):
    lines = [
        "# Campaign stages",
        "",
        stamp(p),
        "",
        "Every campaign is in exactly one stage. `campaigns_get` and `campaigns_list` return it with the next step; `campaigns_how_to_start` adds what is still missing. Say the stage in the owner's words.",
        "",
        "| Stage | What it means for the owner |",
        "|---|---|",
    ]
    for s in p["campaign_stages"]:
        lines.append(f"| {s['stage']} | {cell(s['meaning'])} |")
    return "\n".join(lines) + "\n"


def skill_tools(names_known):
    out = {}
    for skill in skill_names():
        text = read(os.path.join(SKILLS_DIR, skill, "SKILL.md"))
        out[skill] = sorted(set(TOKEN_RE.findall(text)) & names_known)
    return out


def build():
    p = product()
    known = {t["name"] for t in p["tools"]}
    files = {
        "panel-map.md": panel_map(p),
        "operator-settings.md": operator_settings(p),
        "smart-defaults.md": smart_defaults(p),
        "operator-templates.md": operator_templates(p),
        "setup-scenarios.md": setup_scenarios(p),
        "connection.md": connection(p),
        "campaign-stages.md": campaign_stages(p),
    }
    for skill, names in skill_tools(known).items():
        if names:
            files[f"tools-{area(skill)}.md"] = tools_file(p, skill, names)
    return files


def stale_cards(p):
    """Panel notes written from a help card that has changed since."""
    notes = json.loads(read(os.path.join(ROOT, "shared", "panel", "pages.json")))
    lock_path = os.path.join(ROOT, "shared", "panel", "cards.lock.json")
    lock = json.loads(read(lock_path)) if os.path.exists(lock_path) else {}
    now = {c["id"]: c["sha"] for c in p["help_cards"]}
    used = sorted({c for n in notes.values() if isinstance(n, dict) for c in n.get("cards", [])})
    changed = [c for c in used if c in lock and now.get(c) != lock[c]]
    missing = [c for c in used if c not in now]
    return used, now, changed, missing, lock_path


def main():
    check = "--check" in sys.argv
    accept = "--accept-cards" in sys.argv
    p = product()
    files = build()
    os.makedirs(OUT, exist_ok=True)
    stale = []
    for name, text in sorted(files.items()):
        path = os.path.join(OUT, name)
        have = read(path) if os.path.exists(path) else None
        if have == text:
            continue
        if check:
            stale.append(name)
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote shared/generated/" + name)
    extra = sorted(f for f in os.listdir(OUT) if f.endswith(".md") and f not in files)
    for name in extra:
        if check:
            stale.append(name + " (no longer generated)")
        else:
            os.remove(os.path.join(OUT, name))
            print("removed shared/generated/" + name)
    used, now, changed, missing, lock_path = stale_cards(p)
    if missing:
        print("panel notes name help cards the product no longer has: " + ", ".join(missing))
    if changed and not accept:
        print("help cards changed in the product since the panel notes were written; re-read them, fix shared/panel/pages.json, then run with --accept-cards:")
        for c in changed:
            print("  ", c)
    if not check and (accept or not os.path.exists(lock_path)):
        with open(lock_path, "w", encoding="utf-8") as f:
            json.dump({c: now[c] for c in used if c in now}, f, indent=1, sort_keys=True)
            f.write("\n")
    if check and (stale or missing):
        print("generated references are stale (run scripts/generate_references.py):")
        for s in stale:
            print("  ", s)
        sys.exit(1)
    if check:
        print("generated references are up to date")


if __name__ == "__main__":
    main()
