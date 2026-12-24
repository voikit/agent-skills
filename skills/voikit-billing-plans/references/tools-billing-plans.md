<!-- Generated from shared/generated/tools-billing-plans.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-billing-plans`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: Billing (read only).

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `billing_get_balance` | The account's credit balance and current plan (name, what it includes for agents). Read only; buying credit or changing the plan is done by the owner in the panel. | read | reads only |
| `billing_list_transactions` | Recent credit movements (purchases, call costs, refunds), newest first. | read | reads only |
| `billing_plan_advice` | The one plan Voikit suggests for this account, with why: from its real use in the last 30 days, its setup answers and what it already uses (team, numbers, agents...). The same answer as the billing page and Ava's cards. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `diagnose` | Run the checklist of what usually stops calls from being answered on THIS account: phone-system problems and publishing, numbers without a destination or switched off, queues nobody can answer, colleagues' unverified mobiles, many unanswered calls this week. | read | reads only |
| `feature_availability` | What Voikit can do about a topic and whether THIS account can use it (plan / platform), plus where it is in the panel. Call it before saying something is or is not possible. | read | reads only |
| `search_help` | Search Voikit's help cards (every panel page, task and concept, written from the product). Call it before answering any how / where / why question about the panel or a feature, and before changing something you are not sure Voikit supports. Answer only from what it returns. | read | reads only |
