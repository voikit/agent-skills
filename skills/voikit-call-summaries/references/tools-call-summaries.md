<!-- Generated from shared/generated/tools-call-summaries.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-call-summaries`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Customers & tasks (CRM).

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `agents_get_summary_profile` | How calls are summarised: the account's default pattern and, when operator_id / campaign_id is given (or chats=true for social-media leads), that one's own pattern (mode: default / custom). | read | reads only |
| `agents_list` | The account's AI operators: id, name, extension, greeting, extra rules, transfer number and smart-reception departments; plus switched-off operators, and the incoming and campaign operators (incomingAndCampaignOperators - read and change them with agents_get / agents_update). | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `crm_field_catalog` | The fields a filter can use for contacts or tasks (built-in and the account's own), with types and choices. | read | reads only |
| `crm_get_customer` | One customer with contact details (phone masked unless allowed), tags, notes and their tasks. | read | reads only |
| `crm_get_task` | One task with its customer, stage, assignees, notes and timeline. | read | reads only |
| `agents_add_rule` | Add one short, clear instruction the operator follows on calls. Existing rules stay. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `agents_set_summary_profile` | Set how calls are summarised. Without operator_id: the account default every operator follows. With operator_id: that operator's own pattern (needs the plan's per-operator patterns), or follow_default=true to make it follow the default again. Give the whole pattern. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
