<!-- Generated from shared/generated/tools-mcp.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-mcp`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: Account & help (always on).

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `account_overview` | What the account has: AI operators, users / extensions (status, unverified mobiles), and how many queues, ring groups, phone menus, business-hours rules and voicemail boxes. | read | reads only |
| `ask_ava` | Ask Voikit's built-in assistant (Ava) a question about this account or about how Voikit works, in Persian or English, and get her answer. She reads the same account; she will not change anything here. Counts against the account's assistant quota. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `diagnose` | Run the checklist of what usually stops calls from being answered on THIS account: phone-system problems and publishing, numbers without a destination or switched off, queues nobody can answer, colleagues' unverified mobiles, many unanswered calls this week. | read | reads only |
| `feature_availability` | What Voikit can do about a topic and whether THIS account can use it (plan / platform), plus where it is in the panel. Call it before saying something is or is not possible. | read | reads only |
| `search_help` | Search Voikit's help cards (every panel page, task and concept, written from the product). Call it before answering any how / where / why question about the panel or a feature, and before changing something you are not sure Voikit supports. Answer only from what it returns. | read | reads only |
| `cancel_change` | Withdraw a change this connection proposed that is still pending_confirmation. Nothing else changes. | control | no approval needed; changes no settings |
| `get_change` | One proposed change by change_id: its status, risk, before -> after items, steps and errors. Poll this (not more than every 30 s) while a change is pending_confirmation. | control | no approval needed; changes no settings |
| `list_changes` | Changes proposed through this connection (or, with all_sources=true, every change on the account that the actor may see): status (proposed = waiting for the owner, applied, rejected, expired, stale, failed, reverted), risk, summary, before -> after items and the reason given. | control | no approval needed; changes no settings |
| `list_safe_points` | The account's safe points (saved copies of the settings that can be restored), newest first, with id, name and time. | control | no approval needed; changes no settings |
| `revert_change` | Undo a change that was applied (restores the exact previous values; refuses when something else changed the same thing since). A change this connection applied in the last 24 hours reverts at once; anything else is proposed to the owner as a revert. | control | no approval needed; changes no settings |
| `save_safe_point` | Save the current settings as a named safe point (changes nothing). Do it before a big reorganisation the owner may want to undo. | control | no approval needed; changes no settings |
