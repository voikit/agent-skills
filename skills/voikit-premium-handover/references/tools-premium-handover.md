<!-- Generated from shared/generated/tools-premium-handover.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-premium-handover`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Call center, Customers & tasks (CRM), Knowledge base.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `account_overview` | What the account has: AI operators, users / extensions (status, unverified mobiles), and how many queues, ring groups, phone menus, business-hours rules and voicemail boxes. | read | reads only |
| `agents_autotest_result` | An automatic test's progress and result: status (queued, running, judging, done, failed, canceled), score 0-100 and its change from the previous test, scores by skill, each scenario (passed, score, serious mistakes), and the suggested fixes (id, title, problem, a question for ... | read | reads only |
| `agents_get_summary_profile` | How calls are summarised: the account's default pattern and, when operator_id / campaign_id is given (or chats=true for social-media leads), that one's own pattern (mode: default / custom). | read | reads only |
| `agents_list` | The account's AI operators: id, name, extension, greeting, extra rules, transfer number and smart-reception departments; plus switched-off operators, and the incoming and campaign operators (incomingAndCampaignOperators - read and change them with agents_get / agents_update). | read | reads only |
| `callcenter_get_config` | The account's live configuration with the ids and names the write tools take: business-hours tables (weekly hours, destinations in / after hours and on holidays), inbound numbers and where each sends calls, queues (members, strategy, wait), ring groups, voicemail boxes, upcoming ... | read | reads only |
| `callcenter_list_colleagues` | The call center's colleagues (extension, name, role, job description, department, whether a phone can ring), departments (with how many can ring) and the account's flows - what agents_set_transfer_colleagues and agents_set_call_flows choose from. Paged: limit (<=100) and offset. | read | reads only |
| `crm_list_pipelines` | The CRM pipelines with their stages and task types (ids the task tools take). | read | reads only |
| `knowledge_list` | The account's knowledge items (texts, pages, files, sites, Q&A and product collections, live data sources) with the folder each one sits in, and the folder tree. Filter with folder_id ('root' = top level), type or q. | read | reads only |
| `memory_get` | The business charter every assistant of this account follows with customers, before its own prompt and the knowledge: scope (what we do / don't), rules (must / never, hard / soft, per channel, with ids), style, policies, commitments, decision rights (discounts, refunds, prices ... | read | reads only |
| `numbers_list` | The account's phone numbers: where each one sends calls and, for numbers with business hours, where a call would go right now and why. | read | reads only |
| `phone_systems_list` | The customer's own phone systems (Issabel, FreePBX, 3CX, Asterisk...) connected on a trunk, live: state (connected / working / waiting / wrong_password / off / pending_review / suspended), the address it signed in from, the last call and `verdict` - whether the caller's REAL ... | read | reads only |
| `list_changes` | Changes proposed through this connection (or, with all_sources=true, every change on the account that the actor may see): status (proposed = waiting for the owner, applied, rejected, expired, stale, failed, reverted), risk, summary, before -> after items and the reason given. | control | no approval needed; changes no settings |
