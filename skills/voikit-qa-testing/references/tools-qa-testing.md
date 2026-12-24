<!-- Generated from shared/generated/tools-qa-testing.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-qa-testing`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Call center, Conversations, Customers & tasks (CRM), Flows, Knowledge base.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `account_overview` | What the account has: AI operators, users / extensions (status, unverified mobiles), and how many queues, ring groups, phone menus, business-hours rules and voicemail boxes. | read | reads only |
| `agents_autotest_plan` | Before starting an automatic test of an operator: its kind (sales, support..., inbound / outbound), the scenarios a simulated customer would play (haggling, angry customer, off-topic, wants a human...), the cost in credits (per judged scenario), the credit available, today's ... | read | reads only |
| `agents_autotest_result` | An automatic test's progress and result: status (queued, running, judging, done, failed, canceled), score 0-100 and its change from the previous test, scores by skill, each scenario (passed, score, serious mistakes), and the suggested fixes (id, title, problem, a question for ... | read | reads only |
| `agents_get` | Everything about one AI operator - any of the three kinds: the platform's own-engine operators, incoming operators and campaign operators (kind in the result). | read | reads only |
| `automations_test` | What the rules of an Instagram account would do with a sample comment: which rule takes it (and why each other did not), the direct message and public reply that would go, the comment's intent when a rule reads it. Nothing is sent. | read | reads only |
| `business_profile_get` | What Voikit learned about THIS business from its website, social pages, files and setup: offerings with prices and popularity, current offers, customers' frequent questions, tone, audience, opening hours. Facts only. | read | reads only |
| `callcenter_get_config` | The account's live configuration with the ids and names the write tools take: business-hours tables (weekly hours, destinations in / after hours and on holidays), inbound numbers and where each sends calls, queues (members, strategy, wait), ring groups, voicemail boxes, upcoming ... | read | reads only |
| `callcenter_get_status` | Problems the phone system reports for this account right now (each with a plain hint and where to fix it) and whether the latest settings are already live on the phone servers. | read | reads only |
| `calls_list` | What happened to calls recently: counts by outcome, why calls were not answered, and the latest unanswered calls. Callers' numbers are masked unless the connection may see contacts. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `crm_list_tasks` | Tasks on the CRM board, paged: filter by status (open / done...), pipeline, stage, customer, overdue, unassigned, due today, text search. Sorted by recent / due / created. | read | reads only |
| `diagnose` | Run the checklist of what usually stops calls from being answered on THIS account: phone-system problems and publishing, numbers without a destination or switched off, queues nobody can answer, colleagues' unverified mobiles, many unanswered calls this week. | read | reads only |
| `flows_validate` | Check a flow document (nodes + edges) without saving: errors that block saving and warnings worth fixing. Use it while drafting, then flows_create / flows_update. | read | reads only |
| `knowledge_test_answer` | Put a customer's question to THIS account's chat assistant and get its exact answer, how sure it was, and which knowledge items it used. Use it to check what customers are told or why something was not known. Counts as one AI chat message of the account. | read | reads only |
| `memory_get` | The business charter every assistant of this account follows with customers, before its own prompt and the knowledge: scope (what we do / don't), rules (must / never, hard / soft, per channel, with ids), style, policies, commitments, decision rights (discounts, refunds, prices ... | read | reads only |
| `numbers_list` | The account's phone numbers: where each one sends calls and, for numbers with business hours, where a call would go right now and why. | read | reads only |
| `agents_autotest_apply` | Publish chosen fixes from an automatic test (fix ids from agents_autotest_result). A fix with needs_answer requires the owner's answer in answers[id] (ask the owner; never invent it). The card shows the exact change to the instructions and settings. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `agents_autotest_run` | Start an automatic test of an operator: a simulated customer plays scenarios that fit its kind, an independent judge scores each conversation, and fixes are suggested. Spends credits (see agents_autotest_plan). Runs in the background for a few minutes. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
