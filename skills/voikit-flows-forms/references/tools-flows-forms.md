<!-- Generated from shared/generated/tools-flows-forms.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-flows-forms`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Flows.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `flows_forms` | Forms of this account a Form node can collect (id, name, number of fields). | read | reads only |
| `flows_get` | One flow in full: every node (id, type, label, config, position), every connection (source, target, handle), the operator it runs on, run counts, and a validation report (errors and warnings). Read it before flows_edit / flows_update. | read | reads only |
| `flows_list` | The account's conversation flows: id, name, description, active, which operator runs it, node/edge counts, last update. | read | reads only |
| `flows_node_types` | The exact contract of the flow designer: every node type with what it does, its config fields (JSON Schema), its outputs (edge handles: default / true / false / failed), whether it waits for the caller, and an example. | read | reads only |
| `flows_templates` | Ready-made flows (lead qualification, appointment booking, support...) to start from with flows_create template=... | read | reads only |
| `flows_validate` | Check a flow document (nodes + edges) without saving: errors that block saving and warnings worth fixing. Use it while drafting, then flows_create / flows_update. | read | reads only |
| `forms_get` | One form with every question, its answer counts and where it is used. Read it before forms_update. | read | reads only |
| `forms_list` | The account's dynamic forms with their questions (id, type, options, required), number of answers and the flows whose "..." step asks them. A flow's form node takes a form id from here. | read | reads only |
| `forms_submissions` | Answers collected by a form, newest first (paged with `before` = the last submittedAt you saw). Callers' numbers are masked unless the role may see contacts. | read | reads only |
| `agents_set_call_flows` | The complete final list of flows (from callcenter_list_colleagues -> flows, or flows_list) the operator may run inside an inbound call, each with "when" in the owner's words. after "return": the operator carries on when the flow ends (recommended); "end". | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `flows_attach` | Make an operator run this flow on its calls (one flow per operator: a flow attached to that operator before is detached). operator=null detaches. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `flows_create` | Create a conversation flow: give nodes + edges (read flows_node_types first), or template=<id from flows_templates> to start from a template (nodes/edges then optional and override it). Validated before the card; positions are laid out automatically. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `flows_delete` | Delete a flow for good (its run history goes too). An attached operator falls back to its prompt. Revert recreates it with a new id. | write, high risk | waits for the owner in every mode below full trust |
| `flows_edit` | Change a flow precisely with operations: add_node (optionally connected after a node), update_node (merge config / label), remove_node (reconnects the line by default), connect / disconnect (handle true/false on conditions, failed on actions), move_node. The result is validated. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `flows_set_active` | Enable or disable a flow. A disabled flow is not run even if attached to an operator (the operator then answers from its prompt). | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `flows_update` | Replace a flow's whole graph (nodes + edges) and/or rename it. For a few changes prefer flows_edit. Validated before the card; the previous version is kept for revert. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `forms_create` | Create a dynamic form: a name, an optional description and up to questions in the order they are asked. Write questions as the operator should say them. Give each question a meaningful key (install_rating, delivered, low_rating_reason). Conditional questions. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `forms_delete` | Delete a form for good - only when no flow uses it and it has no answers (otherwise switch it off with forms_set_active). Revert recreates it with a new id. | write, high risk | waits for the owner in every mode below full trust |
| `forms_set_active` | Switch a form off (archive: kept with its answers, hidden from new flows) or back on. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `forms_update` | Rename a form, change its description, or replace its questions; `chat` sets what is said when it is asked in a chat (exit button, cancel / done texts) and quiz mode (right answers by question key, texts by score). `fields` is the whole new list in order. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
