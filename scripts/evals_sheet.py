#!/usr/bin/env python3
"""Print the test scenarios as a sheet to fill in (Markdown).

    python3 scripts/evals_sheet.py                      # all
    python3 scripts/evals_sheet.py --skill voikit-sms   # one skill (repeatable)
    python3 scripts/evals_sheet.py --changed            # skills changed since the last tag
"""
import argparse
import json
import os
import subprocess

from common import ROOT


def changed_skills():
    try:
        tag = subprocess.run(["git", "-C", ROOT, "describe", "--tags", "--abbrev=0"], capture_output=True, text=True).stdout.strip()
        if not tag:
            return None
        out = subprocess.run(["git", "-C", ROOT, "diff", "--name-only", tag], capture_output=True, text=True).stdout
    except OSError:
        return None
    names = {p.split("/")[1] for p in out.splitlines() if p.startswith("skills/") and p.count("/") >= 2}
    if any(p.startswith(("shared/", "bundle/", "templates/")) for p in out.splitlines()):
        names |= {"every skill", "voikit"}
    return names


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--skill", action="append", default=[])
    p.add_argument("--changed", action="store_true")
    a = p.parse_args()
    data = json.load(open(os.path.join(ROOT, "evals", "scenarios.json"), encoding="utf-8"))["scenarios"]
    want = set(a.skill)
    if a.changed:
        ch = changed_skills()
        if ch is None:
            print("no tag found; printing everything\n")
        else:
            want |= ch
    rows = [s for s in data if not want or s["skill"] in want]
    print(f"# Scenario sheet ({len(rows)} scenarios)\n\nAssistant: ______  Account: a test account  Date: ______\n")
    skill = None
    for s in rows:
        if s["skill"] != skill:
            skill = s["skill"]
            print(f"\n## {skill}\n")
        print(f"### {s['id']} - setup: {s['setup']}\n\n> {s['prompt']}\n")
        for m in s["must"]:
            print(f"- [ ] must: {m}")
        for m in s["must_not"]:
            print(f"- [ ] must not: {m}")
        print("\nResult: pass / fail / not run - note: ______\n")


if __name__ == "__main__":
    main()
