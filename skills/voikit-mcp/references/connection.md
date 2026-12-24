<!-- Generated from shared/generated/connection.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# The connection: sections, approval modes, what waits

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

`capabilities` is the truth for one connection. This page explains what its answer means.

## Sections (tool groups)

The owner switches sections on per connection. A tool whose section is off is not in your tool list.

| Section | Covers | On by default |
|---|---|---|
| Account & help | Account status, Voikit help, diagnosis, proposals and safe points | always |
| Call center | Hours, numbers, queues, ring groups, calls | yes |
| AI operators | Every operator setting: prompt, model, voice, rules, transfer, new operators | yes |
| Flows | Build and edit conversation flows (nodes, conditions, forms, webhooks) and attach them to operators | yes |
| Knowledge base | Q&A, texts, products, answer tests | yes |
| Customers & tasks (CRM) | Tasks, customers, pipelines | yes |
| Conversations | Inbox, assignment, notes, replies | yes |
| Contacts |  | no |
| Campaigns | Outbound campaigns (starting needs approval and a code) | no |
| SMS | SMS history and sending | no |
| Reports | Call, conversation and CRM summaries | no |
| Billing (read only) | Credit, transactions and plan; never buying | no |
| Team (read only) | Members, roles and departments | no |
| Account settings | Company profile, language, time zone | no |

## Approval modes

| Mode | What it means |
|---|---|
| Read only | The agent only reads and reports; no change can even be proposed |
| Propose, you approve | Every change becomes a proposal that waits for your approval |
| Assisted | Low-risk changes (a task, a note) apply at once; the rest wait for you |
| Autonomous | Low and medium-risk changes apply automatically; high-risk ones always wait for you in the panel |
| Full trust (time-boxed) | Every change to the account applies without confirmation or a code, high-risk ones too; switched on only with a one-time code and for a set time. Only sending a message or a call straight to a customer waits for you. |

## What applies at once, by mode

| The change | Propose | Assisted | Autonomous | Full trust |
|---|---|---|---|---|
| Makes things safer (pause a campaign, cancel a scheduled call) | at once | at once | at once | at once |
| Low risk | waits | at once | at once | at once |
| Medium risk | waits | waits | at once | at once |
| High risk | waits | waits | waits | at once |
| Sensitive tool (bulk delete and the like) | waits | waits | waits | at once |
| Text that reaches customers and holds a link, a phone number or a card number | waits | waits | waits | at once |
| Bulk change, a new outside phone number for calls, a restore | waits | waits | waits | at once, and the owner is told |
| Goes straight to a customer now (a reply, an SMS, a product card, an AI call) | waits | waits | waits | waits |

Read only: no write tool is offered at all. The plan can cap the mode (changes with approval only, or no contact with customers); `capabilities` shows it.

Full trust is given by the owner with a one-time code, for a set time. Under it do not ask the owner to confirm account changes: they apply. Still show customer-facing text before you write it, and still ask before anything that reaches a customer.
