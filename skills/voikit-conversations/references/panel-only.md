<!-- Generated from shared/panel-only.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# What is done only in the Voikit panel

The Voikit tools cover most of an account, not all of it. For the jobs below, tell the owner plainly that it is done in the panel, find the page with `search_help` (it returns the page name in the account's language; paths are in `references/panel-map.md`), and continue with the rest of the work. Never say an assistant did or can do these.

A good answer has three parts: where it is, what to enter there (prepare the exact values), and what you will do right after they finish.

## Only in the panel

| Job | Where the owner does it |
|---|---|
| Finish sign-up, set a password, switch on two-step verification | Account settings |
| The first phone setup of a new account (the business-hours table and base routing) | The setup assistant |
| Add a colleague as a phone user, give an extension, verify a mobile | Call center, users and extensions. An unverified mobile does not ring. |
| Build or edit a phone menu (press 1 for sales ...) | Call center, phone menus |
| Create voicemail boxes, record audio, record an audio greeting for an operator | Call center; the operator's page |
| Buy or renew a phone number; the line-activation steps (documents, details, contract, signature); identity verification | Numbers |
| Open a phone system's address lock, issue a new trunk password | Numbers |
| Pick a hold-music track by listening | The operator's transfer settings, call-center settings |
| Upload files to the knowledge base (PDF, Word, Excel, images) | My business, knowledge bank. The tools add texts, Q&A, products and websites. |
| Upload audio for "learning from audio", start a batch, approve or reject its findings | My business, learning from audio. The tools only read status and findings. |
| Install the store or website connector | On the owner's own site; afterwards the tools can test and sync it. |
| Connect a messaging channel, set up the website widget | Conversations, channels; Tools |
| Booking settings (working hours for appointments, slot length) | Appointments settings |
| Create a campaign, import its contacts, send it for Voikit's approval, run it | Campaigns. The owner confirms with a one-time code once per approved version. |
| Create or change a CRM automation rule or a follow-up sequence | CRM, automation. The tools read them and can put contacts on a sequence. |
| CRM stages, custom fields, close reasons; attempts and gaps of AI follow-up calls; import, export, merging duplicates | CRM settings; CRM contacts |
| Group SMS, quiet hours, sending caps, opt-out words; the SMS signature; the business's own SMS panel | CRM SMS; SMS |
| Connect the team bot (its token), approve who joins, message times | CRM settings, team bot |
| Invite team members, change roles | Team. The tools only read the team. |
| Buy a plan or credits, enter a discount code, invoice details | Plan and credits. Cancelling a plan is a support ticket. |
| Webhooks, API keys, outside connections | Tools; Developers |
| Talk to an operator yourself (browser, mobile) | The Test button on the operator. The automatic test can be run by tools. |
| Change what this connection may do (role, sections, approval mode, full trust, limits, expiry); restore a safe point; revert someone else's change | Tools, AI agents (MCP) |

## Tools do these now

Older versions of these skills sent the owner to the panel for the jobs below. Do them with the tools:

| Job | Tools |
|---|---|
| Connect the business's own phone system on a trunk, and check that it works | `phone_system_options`, `phone_system_connect`, `phone_system_guide`, `phone_systems_list` |
| Let the AI operator ring the desk phones behind that phone system (they become colleagues) | `phone_system_extensions_set`, `phone_system_test_extension`, `phone_system_diagnose` |
| A diverted office line whose callers all look like one person | `numbers_shared_lines`, `numbers_set_shared_line`, `calls_set_caller` |
| Each colleague's role and job description; transfer to colleagues together, in turn or by the best fit | `callcenter_list_colleagues`, `callcenter_set_colleague_job`, `agents_set_transfer_colleagues` |
| Flows an operator runs inside a call | `agents_set_call_flows` |
| Test an operator with simulated customers and apply the fixes | `agents_autotest_plan`, `agents_autotest_run`, `agents_autotest_result`, `agents_autotest_apply` |
| How calls are summarised, and which facts are taken out of a call into the CRM | `agents_get_summary_profile`, `agents_set_summary_profile` |
| Add Voikit's ready-made SMS templates | `sms_library_list`, `sms_library_import` |
| A contact's status, tags, own fields and "do not call" | `crm_update_contact` |
| Pass a task to a colleague, an AI operator or a department; take an unowned task | `crm_transfer_task`, `crm_claim_task` |
| Put contacts on a follow-up sequence | `crm_list_automations`, `crm_enroll_sequence` |
| How the business talks, what assistants may decide, what the business does and does not do | `memory_set_style`, `memory_set_decisions`, `memory_set_scope` |
