<!-- Generated from shared/troubleshooting.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Troubleshooting: symptom, what to read, usual causes, where the fix is

Start every fault with `diagnose` (the product's own checklist, most serious finding first), then narrow down with the row that matches. Say the cause in one sentence, the fix, and who does it. Fix the cause, not the symptom. Never guess about what is behind Voikit (suppliers, engines, servers): describe the symptom and open a ticket when the cause is on Voikit's side.

## Calls

| Symptom | Read | Usual causes | Fix in |
|---|---|---|---|
| Calls are not answered at all | `diagnose`, `numbers_list`, `callcenter_get_status`, `billing_get_balance` | The number has no destination or is switched off; settings not live yet; the plan period ended; no credit (with the gift credit used up the operator stops answering real calls) | `voikit-call-center`, `voikit-billing-plans` |
| Calls go to the wrong place | `callcenter_get_config`, `numbers_list` | Hours table, a holiday, in-hours / after-hours destination, the number pointing at an operator directly instead of the hours table | `voikit-call-center` |
| A colleague's phone never rings | `account_overview`, `callcenter_list_colleagues` | Mobile not verified; the colleague did not press the accept key; not a member of the group; no phone on the colleague | `voikit-call-center` |
| Callers hang up while waiting | `calls_list`, `callcenter_get_config` | Ring time too long before the AI operator takes over; a queue with too few members | `voikit-call-center` |
| "It worked yesterday" | `list_changes` with `all_sources` | A change by a colleague, the built-in assistant or another connection | `revert_change` if the owner wants |
| No recording of a call | `callcenter_get_config` | Recording is on by default; it was switched off for the account, the line, the queue or the user; the retention time passed; the part with the AI operator is kept as a transcript | `voikit-call-center` |

## What the operator says

| Symptom | Read | Usual causes | Fix in |
|---|---|---|---|
| A wrong or missing fact | `knowledge_test_answer`, then `agents_list_knowledge` | The fact is missing; the wording does not match; the operator does not use that item or folder | `voikit-knowledge-base` |
| It broke a rule or made a promise | `memory_get`, `agents_get` | The rule is soft, missing, or not for that channel; the decision rights allow it | `voikit-business-memory` |
| It still says the old greeting | `callcenter_get_config`, `get_change` | The route points at another operator; the change is still waiting | `voikit-ai-agents` |
| Too long, too stiff, wrong tone | `memory_get` | Style of the charter; the prompt | `voikit-business-memory`, `voikit-ai-agents` |
| It mishears in a noisy place | `agents_get` | The call environment setting | `voikit-ai-agents` |
| Low score in the automatic test | `agents_autotest_result` | Read the failed scenarios and the suggested fixes | `voikit-qa-testing` |

## Connecting to a person

| Symptom | Read | Usual causes | Fix in |
|---|---|---|---|
| It says goodbye instead of transferring | `agents_get`, `callcenter_list_colleagues` | Transfer off; no number or colleague set; outside the transfer hours; the test call was placed from the transfer number itself | `voikit-ai-agents` |
| It connects to the wrong person | `callcenter_list_colleagues` | Best-fit transfer with empty or vague job descriptions | `voikit-call-center` |
| The colleague did not answer and the caller was lost | the call's page, `agents_get` | The operator did not come back: ring time, the "come back" settings | `voikit-ai-agents` |
| Desk phones behind the business's phone system do not ring | `phone_system_diagnose` | The direction is off; the phone system refuses calls from Voikit; a loop; an unknown extension | `voikit-phone-systems` |

## The business's own phone system and lines

| Symptom | Read | Usual causes | Fix in |
|---|---|---|---|
| The phone system does not connect | `phone_systems_list`, `phone_system_guide` | Wrong password; details not entered yet; a connection by fixed address still waits for support; the server name not ready | `voikit-phone-systems` |
| Every caller shows the same number | `phone_systems_list` (the verdict), `numbers_shared_lines` | The phone system replaces the caller's number with the line's; or the line is diverted | `voikit-phone-systems` |
| Different people appear as one contact | `numbers_shared_lines` | A diverted line not registered as shared | `voikit-phone-systems` |
| A call is filed under the wrong person | `numbers_shared_lines` | The caller gave no mobile, or a wrong one | `calls_set_caller` |

## Changes and the connection

| Symptom | Read | Usual causes | Fix |
|---|---|---|---|
| A change does nothing | `get_change` | Still waiting for approval, expired, or failed | Tell the owner where to approve |
| The assistant is refused everywhere | `capabilities` | Connection paused, expired, read only, section off | The owner widens or resumes it under AI agents (MCP) |
| A tool you expected is missing | `capabilities`, `feature_availability` | Its section is off; the plan does not include it; the mode is read only | Say which; do not work around it |
| Every call answers "set a new password" | - | Support reset the password | The owner signs in and sets a new one |

## CRM, follow-ups, messages

| Symptom | Read | Usual causes | Fix in |
|---|---|---|---|
| A follow-up call never happened | `crm_get_task`, `billing_get_balance` | No follow-up operator for the task type; outside the calling hours; no credit; the contact is "do not call"; the daily cap | `voikit-crm-followups` |
| The follow-up operator knew nothing | `crm_get_task` | A thin task description; the operator's knowledge selection | `voikit-crm-followups` |
| An SMS did not go out | `sms_list`, `sms_library_list` | The signature is not approved yet; quiet hours (it goes in the morning); the contact opted out; a per-person cap; no SMS credit | `voikit-sms` |
| Nobody takes the tasks | `crm_list_tasks`, `team_bot_status` | Unowned tasks; the team bot not connected or people not joined | `voikit-crm-followups` |
| A sequence did not start | `crm_list_automations` | Rule off, its last error, the contact already on it | `voikit-crm-contacts` |
| A summary lacks a field | `agents_get_summary_profile` | The field is not in the pattern; the operator follows the default; the call never mentioned it | `voikit-call-summaries` |

## Campaigns, knowledge, channels

| Symptom | Read | Usual causes | Fix in |
|---|---|---|---|
| A campaign will not start | `campaigns_how_to_start` | Its stage: something missing before sending, in review, changes asked, rejected, not yet run, no credit, outside calling hours | `voikit-campaigns` |
| The site shows no pages | `knowledge_list` | Still being read; the monthly reading quota | `voikit-knowledge-base` |
| The store connector fails | `knowledge_connectors`, `knowledge_connector_test` | Which direction failed; the fix is on the owner's site | `voikit-knowledge-base` |
| A comment rule did not fire | `automations_test`, `automations_activity` | Order of rules, the account paused, the plan's rule limit | `voikit-instagram-automation` |
| The AI answers over a colleague in chat | `conversations_get` | The conversation's mode | `voikit-conversations` |
| A section shows a lock | `feature_availability`, `billing_plan_advice` | Not in the plan | `voikit-billing-plans` |

## When to open a ticket without long digging

Billing and invoices, plan changes or cancellation, a number that will not activate, a phone system that waits for approval, anything `diagnose` reports as a platform-side problem, an internal error with a reference, a suspected security issue. Skill `voikit-support`.
