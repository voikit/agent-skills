---
name: voikit-campaigns
description: >-
  Help with a Voikit outbound call campaign: explain how a campaign moves
  from draft through Voikit's approval to running, say exactly which stage it
  is in and what is still missing, prepare the purpose, audience, script and
  schedule with the owner, monitor results, pause and stop. Creating, sending
  for approval and running are always the owner's acts in the panel. Use when
  someone says "call this list", "start my campaign", "why will my campaign
  not start", "it says changes needed / rejected", "people are complaining
  about the calls", "pause the calls", "how is the campaign going", in any
  language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the Campaigns section on (see voikit-mcp).
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit outbound campaigns

A campaign has an AI operator call a list of people for one purpose. Because unwanted calls harm people and can get a business's lines blocked, every campaign is sent to Voikit for approval before it may run, and sending it is the owner's own act.

Read `references/operating-rules.md` first. Tools: `references/tools-campaigns.md`. Stages: `references/campaign-stages.md`.

## What an assistant can and cannot do

- Can: read campaigns and their stage, say exactly what is missing and what the next step is, help prepare the purpose, audience and script, pause, stop.
- Cannot, in any approval mode: create a campaign, import its contacts, send it for approval, or run it. Those are the owner's acts in the panel.

## Use it when / hand off when

- Use it for anything about calling a list.
- One call to one customer about their own task -> `voikit-crm-followups`.
- The operator that will make the calls -> `voikit-ai-agents`. A follow-up over several days for a segment -> `voikit-crm-contacts`.

## How a campaign moves

Every campaign is in exactly one stage, and its page in the panel shows one next step. `campaigns_get` and `campaigns_list` return the stage and the next step; `campaigns_how_to_start` adds the list of what is still missing and the steps for that stage.

| Stage | What is true | The owner's next step |
|---|---|---|
| Draft | Being built; a readiness list shows what is missing before it can be sent | Fix what the list names, then send it for approval. The owner confirms with a one-time code, once per version. |
| In review | Voikit's reviewers have it; editing and adding contacts are closed | Nothing. The result comes by SMS and in the panel. To edit, take it back first. |
| Changes needed | The review asked for specific fixes | Fix each item (each has a link to where), then send it again. |
| Rejected | It may not run as it is | Build a corrected version, or appeal once. |
| Ready | Approved | Run it; a promotional campaign asks for the owner's code. It can also be set to start by itself right after approval. |
| Scheduled | It starts by itself at the set time, inside the allowed calling hours | Nothing. |
| Running, paused, finished | Calls are being placed, are on hold, or are done | Monitor; pause or stop when needed. |

Read the stage from the tools every time; say it in the owner's words.

## Before you start

1. `capabilities`.
2. `campaigns_list`; for one campaign `campaigns_get` (script or goal, counts, stage, next step).
3. "Why will it not start?" -> `campaigns_how_to_start` first.

## Workflow

### Help prepare

1. Purpose in one sentence, and the kind: a service call the people expect (an appointment, a delivery, a renewal they asked about) or promotion. Promotion carries more risk and more conditions.
2. Audience: where the numbers came from and what those people agreed to. If the owner cannot say, stop here and explain why.
3. Script: who is calling, why, and how to opt out, in the first sentences. Voikit itself adds the introduction and the opt-out to campaign calls; the script must not fight them. Honest about being an AI operator when asked.
4. Operator: one built for outbound work (`voikit-ai-agents`). Editing an operator or a flow that an approved campaign uses can send the campaign back for approval: say so before you change either.
5. Schedule: inside the calling hours of the destination country. Voikit refuses to save a schedule outside them; do not help work around that. Outside the allowed hours a running campaign pauses and resumes by itself.
6. Credit: starting needs enough credit for the list (`billing_get_balance`; the campaign page states the estimate).
7. The owner creates the campaign in the panel (three steps, with defaults for their kind of business), imports the contacts and sends it for approval.
8. Relay `campaigns_how_to_start` so the owner sees exactly what is left, item by item, with where each is fixed.

### Monitor

`campaigns_get`: reached, not reached, outcomes. Compare with the purpose and report in three lines: what happened, what it means, what to change. Results that create CRM tasks are worked in `voikit-crm-followups`.

### Pause or stop

- `campaigns_pause` applies at once in every mode that can write. Use it the moment something looks wrong: complaints, a wrong script, wrong numbers, calls at a bad hour.
- `campaigns_stop` ends the campaign for good and cannot be undone. Confirm with the owner unless harm is ongoing; when in doubt, pause.

## Decision rules

- Pause first, ask second, when people are being called wrongly. Pausing is always safe.
- A list bought or scraped is not consent. Say so plainly.
- People who asked not to be called stay off every list; mark them do not call (`voikit-crm-contacts`).
- What Voikit fixed by itself before approval (numbers set aside, a corrected kind, a start moved to after approval) is shown on the campaign page: explain it, do not undo it.
- If a campaign needs changes or was rejected, read the reason back in plain words and help fix that reason only.
- A campaign that waits for review is not stuck: do not suggest sending it again or opening a ticket before the response time the panel states.

## Show the owner

- Before: a readiness card - purpose, audience and its consent basis, the opening lines of the script, the schedule, the stage, and what is still missing.
- During: counts and outcomes, and one recommendation.
- After a pause or stop: what was halted, the change id, how many calls were left.

## Never

- Suggest a way to run a campaign without approval or outside calling hours.
- Describe a promotional campaign as a service call.
- Promise results (answer rates, sales) or a review time.
- Stop a campaign for good on a guess.

## If something goes wrong

- "It will not start" -> `campaigns_how_to_start` names the stage and the missing step: something on the readiness list, in review, changes needed, rejected, not yet run, a schedule outside hours, or no credit.
- Complaints from people called -> pause, then review the audience and script with the owner; mark those people do not call.
- The campaign went back to review after an edit -> the operator or flow it uses changed; that is by design.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/campaign-stages.md` - every stage and what it means
- `references/tools-campaigns.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what the owner does in the panel, and where
