<!-- Generated from shared/generated/tools-appointments.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-appointments`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Account settings, Call center.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `agents_get` | Everything about one AI operator - any of the three kinds: the platform's own-engine operators, incoming operators and campaign operators (kind in the result). | read | reads only |
| `agents_list_templates` | Voikit's ready agent templates (Persian first, own voice engine): slug, purpose, direction (inbound/outbound), what it does, the setup questions to ask the owner, which of this account's CRM task types it follows up and whether they already have an agent, and the agents already ... | read | reads only |
| `appointments_availability` | Free appointment slots on a date (per the account's booking settings). | read | reads only |
| `appointments_list` | Booked appointments in a date range (default: today -> +14 days), paged, with status (scheduled / completed / cancelled / no_show). | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `settings_smart_defaults_get` | How this account's panel is laid out for its business: the business profile Voikit built (field of work - and whether the site/pages corrected the sign-up choice -, individual/company, team, hours, booking, prices policy, style), how much of the panel is fitted (coverage), and ... | read | reads only |
| `agents_update` | Change any field of an AI operator in one go: name, description, systemPrompt (full replacement - for a partial edit use agents_edit_prompt), firstMessage, language, llmModel (agents_list_models), temperature, maxTokens, voiceCatalogId (agents_list_voices), interruptible ... | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `appointments_cancel` | Cancel a scheduled appointment (the customer is not messaged automatically - tell the owner if they should be). | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `appointments_create` | Book an appointment for a customer (name + phone, date YYYY-MM-DD, time HH:MM, optional duration minutes, service and notes). The slot is re-checked at booking time. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
