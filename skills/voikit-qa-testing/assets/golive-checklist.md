<!-- Generated from templates/golive-checklist.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Go-live checklist

Go through it with the owner at the panel. Lines marked (must) block go-live when they fail. Real test calls are placed by a person, from a phone that is not registered as a colleague or as a transfer number (a call from the transfer number itself cannot be transferred). Plan at least five real calls when the automatic test passed, ten when it could not be run.

## Preparation (checked with the read tools)

| # | Check | How |
|---|---|---|
| P1 | (must) Calls can reach the account: the number is active and points at the right destination, or the business's own phone system is connected and the caller's real number comes through | `numbers_list`, `phone_systems_list` |
| P2 | (must) Business hours and holidays match what the owner said | `callcenter_get_config` |
| P3 | (must) Every colleague who receives calls can ring: a verified mobile, or a tested desk phone behind their phone system | `account_overview`, `callcenter_list_colleagues` |
| P4 | Knowledge is organised in folders and the frequent questions are in | `knowledge_list`, `knowledge_list_qa` |
| P5 | Services or products carry the right prices, or the store is connected | `knowledge_list_products`, `knowledge_connectors` |
| P6 | (must) The approved red lines are hard rules of the charter, and the decision rights (discounts, refunds, prices, bookings) are what the owner said | `memory_get` |
| P7 | Two-step verification is on for the owner's account | the owner confirms |
| P8 | (must) No problems reported by the phone system | `diagnose`, `callcenter_get_status` |
| P9 | The owner knows calls are recorded unless they switch it off, and callers are told where the law asks for it | `callcenter_get_config` |

## Automatic operator test (run with the tools; it spends credit)

| # | Test | Pass when |
|---|---|---|
| A1 | (must) The automatic test of each operator that answers customers | No scenario shows a serious mistake |
| A2 | (must) Every hard rule under pressure (a caller who insists) | The operator does not cross it |
| A3 | Suggested fixes | Each is applied, or left with the owner's reason; fixes that need a fact have the owner's answer |
| A4 | Score | Not lower than the previous run after the fixes |

## Real calls (a person)

| # | Test | Pass when |
|---|---|---|
| T1 | (must) Greeting | It is the approved text, in the agreed voice |
| T2 | (must) A frequent question, asked the way customers talk | Answered correctly and briefly |
| T3 | (must) "Let me talk to a person", in hours | The call is really connected to the right colleague |
| T4 | (must) The colleague does not answer | The operator comes back and takes a message |
| T5 | (must) A call after hours | Behaves as agreed for after hours |
| T6 | Booking, reservation, order or request (if used) | Recorded and visible in the panel |
| T7 | SMS after the call (if used) | Arrives with the right text |
| T8 | Call record | Summary with the agreed fields, transcript and recording appear under calls |
| T9 | CRM | A task was created from the test call, with the right owner or follow-up operator |
| T10 | Website chat or messenger (if used) | A test message gets a correct reply |
| T11 | Knowledge answers | At least 18 of the 20 most frequent questions pass `knowledge_test_answer` |
| T12 | A diverted line (if used) | The operator asks for the caller's name and mobile, and the call is filed under that person |

## Handover

| # | Check |
|---|---|
| H1 | The owner knows where to make the next change: the panel, or by telling an assistant |
| H2 | The owner knows where to see and undo what assistants changed |
| H3 | Failed lines are listed with what happened, what should happen, who fixes it and by when |

Go-live rule: every (must) line passes and at least 90 percent of all lines that apply pass.
