<!-- Generated from shared/generated/tools-crm-contacts.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-crm-contacts`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: Contacts, Customers & tasks (CRM), Knowledge base.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `contacts_search` | The account's contact book, paged: search by a name or a phone number (any way it is written). Each contact shows the campaigns they were in and how often they were called / messaged. | read | reads only |
| `contacts_timeline` | Everything that happened with one contact (by phone number): calls, messages, appointments, campaign results - newest first. | read | reads only |
| `crm_contact_history` | Everything that happened with one contact - calls, texts, chats, notes, changes - newest first, paged by `before`. | read | reads only |
| `crm_field_catalog` | The fields a filter can use for contacts or tasks (built-in and the account's own), with types and choices. | read | reads only |
| `crm_get_customer` | One customer with contact details (phone masked unless allowed), tags, notes and their tasks. | read | reads only |
| `crm_list_automations` | The CRM's automation rules (trigger, actions, on/off, runs in 7 days, last error) and follow-up sequences (steps, people on them). | read | reads only |
| `crm_list_customers` | Customer files, paged: text search, tags, with open tasks, do-not-call. | read | reads only |
| `crm_sales_report` | Won/lost, win rate, average deal and cycle, weighted open value, funnel, lost reasons, sources, AI vs people, forecast - for a date range (default last 30 days). | read | reads only |
| `crm_search_contacts` | Contacts, paged, by text and/or a filter (status lead/customer/repeat/inactive, tags, own fields, last activity...). Answers the total too. | read | reads only |
| `fetch` | One record by an id that `search` returned (customer:..., task:..., conversation:..., qa:..., product:...), with its full content. | read | reads only |
| `knowledge_connectors` | The account's connected sites and stores (the WordPress/WooCommerce plugin, the Digilara module "...", SDKs): whether each is heard from, what it brought (products, FAQ, pages, live questions such as order status), products left out by the plan's product limit, the store events ... | read | reads only |
| `search` | Search across the account's customers, CRM tasks, conversations, knowledge Q&A and products (only the sections this connection may read). Returns ids to pass to `fetch`. | read | reads only |
| `contacts_set_profile` | Set the display name and / or the notes kept for a contact (by phone number). Pass only what changes. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `crm_create_customer` | Create a customer file by phone number (if the number already exists, the existing file is used and enriched with the given name / email / company). Not revertible. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `crm_enroll_sequence` | Put up to 200 contacts on a follow-up sequence (see crm_list_automations for sequence ids). Someone already on it is skipped. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `crm_update_contact` | Change a contact's name, email, company, status (lead/customer/repeat/inactive), tags (the full list) or own fields (`fields`: key -> value, null clears), or switch "do not call" on or off (`do_not_call`. | write, low risk | applies at once in assisted mode and above; waits in propose mode |
