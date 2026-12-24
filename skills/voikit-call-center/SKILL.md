---
name: voikit-call-center
description: >-
  Configure how calls reach a Voikit account: business hours and holidays, who
  answers first (the AI operator, the team, a phone menu or smart reception),
  ring groups and queues, each colleague's role and job description, what
  happens after hours and when nobody answers, voicemail notices, call
  recording, and where each phone number goes. Use when someone says "set
  business hours", "after-hours", "who answers the phone", "add a holiday",
  "ring my team first", "create a queue / ring group", "voicemail", "stop /
  start recording calls", "route my number", "calls are not reaching us", in
  any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the Call center section on (see voikit-mcp).
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit call center

The call center decides where every incoming call goes: to whom during business hours, to whom after hours and on holidays, and where next when nobody picks up.

Read `references/operating-rules.md` first. The six answering modes are in `references/answering-modes.md`. Tools: `references/tools-call-center.md`.

## Use it when / hand off when

- Use it for hours, routing, ring groups, queues, colleagues' roles, voicemail, recording.
- What the AI operator says, and whom it connects callers to -> `voikit-ai-agents`.
- The business's own phone system, its desk phones, a diverted line -> `voikit-phone-systems`.
- Calls not answered and you do not know why -> start with `diagnose` here, then `voikit-support`.

## Before you start

1. `capabilities`, then `callcenter_get_config`: hours tables with their destinations, numbers and where each goes, queues, ring groups, voicemail boxes, holidays, extensions, operators, recording. It carries the ids the write tools take.
2. `callcenter_get_status` and `numbers_list` ("where would a call go right now, and why").
3. `account_overview` and `callcenter_list_colleagues`: colleagues, their role and job description, their department, and whether a phone can ring (a verified mobile, or a desk phone).
4. `business_profile_get` for hours, team size and the owner's answering preference; `settings_smart_defaults_get` for what Voikit recommends for this kind of business.
5. More than three changes ahead -> `save_safe_point`.

## Workflow

1. **Agree the mode.** State it in one sentence the owner can confirm: "In hours the AI operator answers first and connects to the team when needed; after hours it takes messages."
2. **Hours.** Show the weekly table. Check it if you can run code: `python3 scripts/hours_check.py hours.json`. Then `callcenter_set_hours`, passing only the days that change.
3. **Holidays.** Public holidays are kept up to date by Voikit. Add only the company's own closing days with `callcenter_add_holiday` (take one out with `callcenter_remove_holiday`); never invent one. Read the tool description for the date format the account uses.
4. **People.** Colleagues who take calls must exist as phone users with verified mobiles (panel-only; see `references/panel-only.md`), or be desk phones behind the business's connected phone system (`voikit-phone-systems`). Prepare the list for the owner: name, mobile, department. An unverified mobile does not ring.
5. **Roles.** Give each colleague a short role and a job description in the customer's words with `callcenter_set_colleague_job`. The AI operator reads them to choose whom to connect; they are also what makes the team list readable. No phone numbers in them.
6. **Ring group or queue.** `callcenter_create_ring_group` for most teams; `callcenter_create_queue` plus `callcenter_set_queue_members` when callers must wait in line. Later changes: `callcenter_update_ring_group`, `callcenter_update_queue`. Member lists are complete final lists, not additions. Set "if nobody answers" to the AI operator.
7. **Destinations.** `callcenter_set_destination` for in hours, after hours and holidays of the hours table. High risk: it waits for the owner below full trust.
8. **Number.** `numbers_set_route` to point the phone number at the hours table. High risk, and the last step of a first setup. A number can also be connected straight to one AI operator; then the hours table, the team and the fallbacks do not apply to it. When the owner wants "in hours the team, after hours the operator", the number must point at the hours table, not at the operator.
9. **Voicemail.** `callcenter_set_voicemail_notify` for where notices of new messages go.
10. **Recording.** Calls are recorded by default, in every direction, and the owner can switch it off. `callcenter_set_recording` switches recording of inbound calls on or off for the whole account; finer choices (per line, per colleague, how long recordings are kept, the "this call is recorded" notice) are in the call-center settings in the panel. Tell the owner the state you read, and what the law where their callers are asks of them.
11. **Verify.** Read `callcenter_get_config` and `numbers_list` again and walk three calls with the owner: one now, one at 22:00, one on a holiday. Real test calls -> `voikit-qa-testing`.

## Decision rules

- Mode choice and its fallbacks: `references/answering-modes.md`.
- Build new pieces before pointing anything at them, and repoint before switching anything off. The safe order is: group or queue -> destinations -> number.
- While rebuilding, keep the AI operator as the temporary destination so no call is lost.
- One hours table for the business is enough unless departments truly keep different hours.
- Split shifts and a short day are separate ranges of the same day.
- Recording: the default is on. Do not switch it off unasked, and do not present it as something you turned on. In regulated fields callers are told; elsewhere say that telling callers is the safe choice. The part of a call with the AI operator is kept as a transcript.
- Changing queue members during business hours affects live calls: say so, and prefer a quiet moment.
- A returning caller can be sent to the colleague who handled them before, and a short survey can follow calls with people; both are offered by Voikit's smart defaults when they fit: read them there instead of building around them.
- Queues, ring groups and live monitoring depend on the plan: `feature_availability` before you design with them.

## Show the owner

One card: hours table / the answering mode in one sentence / who rings, in what order, for how long / after-hours path / nobody-answered path / whether calls are recorded / defaults chosen for their kind of business / change ids or "waiting for your approval".

## Never

- Leave a path that ends in silence: every route ends at a person or a recorded message.
- Point a number at an operator that is switched off, or at a group whose members all have no phone that can ring.
- Promise a phone menu, a new phone user or a new number through the tools: those are panel-only.
- Change the recording setting without the owner's explicit word.

## If something goes wrong

- A colleague's phone never rings -> the mobile is not verified, or the colleague must press a key to accept the call and did not.
- "It worked yesterday" -> `list_changes` with `all_sources` to see what changed, then `revert_change` if the owner wants.
- `callcenter_get_status` says settings are not live yet -> wait and read again before testing.
- "After hours the operator does not answer" -> the number points straight at something other than the hours table, or the hours say around the clock.

## References

- `references/operating-rules.md`, `references/answering-modes.md`
- `references/tools-call-center.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what the owner does in the panel, and where
- `scripts/hours_check.py` - optional check of a weekly hours table
