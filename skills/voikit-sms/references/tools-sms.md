<!-- Generated from shared/generated/tools-sms.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-sms`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Billing (read only), Customers & tasks (CRM), SMS.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `agents_get` | Everything about one AI operator - any of the three kinds: the platform's own-engine operators, incoming operators and campaign operators (kind in the result). | read | reads only |
| `billing_get_balance` | The account's credit balance and current plan (name, what it includes for agents). Read only; buying credit or changing the plan is done by the owner in the panel. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `sms_library_list` | Voikit's ready-made service SMS templates (calls and follow-up, requests, appointments, orders, payments, notices, business info, surveys), which ones this account already imported, the packs that fit its kind of business, and its SMS signature. | read | reads only |
| `sms_list` | SMS the account sent (own line or platform templates), newest first, paged; filter by recipient or status. | read | reads only |
| `agents_update` | Change any field of an AI operator in one go: name, description, systemPrompt (full replacement - for a partial edit use agents_edit_prompt), firstMessage, language, llmModel (agents_list_models), temperature, maxTokens, voiceCatalogId (agents_list_voices), interruptible ... | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `crm_send_sms` | Send a service SMS to one contact: free text with {{contact.first_name}}-style variables (own panel) or an approved template. The account's opt-outs, quiet hours and per-person caps apply. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `sms_library_import` | Add Voikit's ready-made SMS templates to this account - by slug (from sms_library_list) or a whole pack (basic, appointments, orders, support, notices). Already imported ones are skipped. Nothing is sent to anyone; the templates become usable in operators, flows and the CRM. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `sms_send` | Send a text message from the account's own SMS line to one number. A real message to a real person: always approved by the owner, counted against the daily customer-message ceiling, and it costs the account's SMS credit. Not revertible. | write, medium risk | ALWAYS waits for the owner, also under full trust (it reaches a customer) |
| `get_change` | One proposed change by change_id: its status, risk, before -> after items, steps and errors. Poll this (not more than every 30 s) while a change is pending_confirmation. | control | no approval needed; changes no settings |
