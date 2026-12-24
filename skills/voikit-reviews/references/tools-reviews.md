<!-- Generated from shared/generated/tools-reviews.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-reviews`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Billing (read only), Call center, Conversations, Customers & tasks (CRM), Knowledge base, Reports.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `agents_autotest_result` | An automatic test's progress and result: status (queued, running, judging, done, failed, canceled), score 0-100 and its change from the previous test, scores by skill, each scenario (passed, score, serious mistakes), and the suggested fixes (id, title, problem, a question for ... | read | reads only |
| `billing_get_balance` | The account's credit balance and current plan (name, what it includes for agents). Read only; buying credit or changing the plan is done by the owner in the panel. | read | reads only |
| `billing_list_transactions` | Recent credit movements (purchases, call costs, refunds), newest first. | read | reads only |
| `billing_plan_advice` | The one plan Voikit suggests for this account, with why: from its real use in the last 30 days, its setup answers and what it already uses (team, numbers, agents...). The same answer as the billing page and Ava's cards. | read | reads only |
| `calls_list` | What happened to calls recently: counts by outcome, why calls were not answered, and the latest unanswered calls. Callers' numbers are masked unless the connection may see contacts. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `conversations_list` | The inbox, paged by cursor: filter by status (open / resolved / all), channel, unread, text search. | read | reads only |
| `crm_list_tasks` | Tasks on the CRM board, paged: filter by status (open / done...), pipeline, stage, customer, overdue, unassigned, due today, text search. Sorted by recent / due / created. | read | reads only |
| `crm_sales_report` | Won/lost, win rate, average deal and cycle, weighted open value, funnel, lost reasons, sources, AI vs people, forecast - for a date range (default last 30 days). | read | reads only |
| `diagnose` | Run the checklist of what usually stops calls from being answered on THIS account: phone-system problems and publishing, numbers without a destination or switched off, queues nobody can answer, colleagues' unverified mobiles, many unanswered calls this week. | read | reads only |
| `feature_availability` | What Voikit can do about a topic and whether THIS account can use it (plan / platform), plus where it is in the panel. Call it before saying something is or is not possible. | read | reads only |
| `learning_list_findings` | What this account's assistants learned from its own feedback (, the owner's corrections, unanswered questions, charter breaches). | read | reads only |
| `memory_feedback` | What this account's assistants can learn from (agent signals, last days): the owner's corrections and on AI replies in the inbox (with the right answer when given), AI drafts rewritten before sending, replies that broke the business charter (which rule), questions the assistant ... | read | reads only |
| `reports_summary` | Numbers for the last N days (1-30): calls by outcome and unanswered reasons, the inbox (active / unassigned / unread), CRM (open, overdue, created, closed), appointments and agents' activity. Heavy: counts several units. | read | reads only |
| `team_bot_status` | The account's own Bale/Telegram team bot: whether it is connected and working, its groups, how many people joined (and requests waiting for approval), when the nightly messages go, and - with include_day - today's team numbers (who took, finished or still holds what, unowned ... | read | reads only |
| `learning_decide` | Approve or reject one learning proposal (from learning_list_findings). Approving applies it to the business's own data (a Q&A, a charter rule, a policy, the style, a hand-over topic) and measures it for 14 days; it can be undone. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `list_changes` | Changes proposed through this connection (or, with all_sources=true, every change on the account that the actor may see): status (proposed = waiting for the owner, applied, rejected, expired, stale, failed, reverted), risk, summary, before -> after items and the reason given. | control | no approval needed; changes no settings |
