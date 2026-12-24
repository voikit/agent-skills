<!-- Generated from shared/generated/tools-premium-onboarding.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-premium-onboarding`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: Account & help (always on).

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `account_overview` | What the account has: AI operators, users / extensions (status, unverified mobiles), and how many queues, ring groups, phone menus, business-hours rules and voicemail boxes. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `list_changes` | Changes proposed through this connection (or, with all_sources=true, every change on the account that the actor may see): status (proposed = waiting for the owner, applied, rejected, expired, stale, failed, reverted), risk, summary, before -> after items and the reason given. | control | no approval needed; changes no settings |
| `save_safe_point` | Save the current settings as a named safe point (changes nothing). Do it before a big reorganisation the owner may want to undo. | control | no approval needed; changes no settings |
