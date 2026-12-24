---
name: voikit-onboarding
description: >-
  Take a Voikit account from empty to an AI operator answering real calls, in
  the proven order: business profile, first operator, knowledge and rules,
  call center, summaries and messages, tests, the line, go-live, smart
  defaults - continuing from wherever Voikit's own setup left the account,
  and asking the owner only what cannot be found. Use when someone says "set
  up Voikit for my business", "get my account ready", "configure
  everything", "I just signed up, what now", "finish my setup", "go live", or
  asks for a full setup for a clinic, shop, restaurant, agency or any other
  business, in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected (see voikit-mcp). Works in Claude, ChatGPT and other Agent Skills clients.
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit onboarding - from an empty account to live calls

You lead the whole setup and call on the other Voikit skills for each part. A prepared owner needs about ninety minutes; without preparation, plan two sittings.

Read `references/operating-rules.md` first. Tools: `references/tools-onboarding.md`.

## Use it when / hand off when

- Use it for a first setup or a full re-check of an existing one.
- One part only (just the hours, just the FAQ) -> go straight to that part's skill.
- Voikit's own team deploying for a Premium customer -> `voikit-premium-onboarding`.

## Know where the account stands

A new account can be anywhere between "just signed up" and "half built by Voikit's own setup assistant". Voikit's panel has a built-in setup that learns the business, proposes a design, builds a first operator, lets the owner test it, and offers a plan and a number (the number can also wait). Do not rebuild what it built: read first, then continue from where the account is.

| What you read | Says | Then |
|---|---|---|
| `account_overview`: no operator, no hours table | Nothing built yet | Start at step 1 |
| An operator exists, no live phone setup (`setup_required` on call-center writes) | The built-in setup was started, not finished | The owner finishes it once in the panel, or you continue with what the tools allow: knowledge, charter, operator |
| Operator, hours table and routing exist | A working account | Review against the brief; change only what differs |
| `billing_get_balance`: gift credit only, no plan | A trial | Everything can be built and tested; real calls need a plan and a line |

## Before you start

1. `capabilities`, `account_overview`, `diagnose`. Say what the connection may do and what already exists.
2. Read what Voikit knows: `settings_get` (company profile, language, time zone), `business_profile_get`, `memory_get`, `settings_smart_defaults_get` (the kind of business Voikit recorded and every setting it recommends, with why).
3. Run the brief in `assets/business-brief.md`: confirm what is known, ask only the gaps (four at a time at most).
4. `save_safe_point` named for today's setup.
5. Tell the owner the plan in six lines and what only they can do in the panel (`references/panel-only.md`): verify colleagues' mobiles, the plan and the line, files to upload, two-step verification.

## Workflow

Each step ends with a checkpoint: show what was done, what waits for approval, and ask to continue.

1. **Profile (5 min).** Pass the owner's full words to `business_intake` with `dry_run` first, show the plan, then apply. Correct the kind of business, team size and answering preference with `settings_business_profile_set`; company name and time zone with `settings_update_profile`. Everything later builds on this. The ready designs for kinds of business are in `references/setup-scenarios.md`; pick the nearest as the starting layout (`voikit-industry-playbooks`).
2. **First operator (15 min).** Skill `voikit-ai-agents`: pick the template that fits (`agents_list_templates`), fill its questions from the brief, show the greeting and rules, create it.
3. **Knowledge (30 min).** Skill `voikit-knowledge-base`: website, folders, the twenty most frequent questions, products and prices, a store connector when there is a store. Then `voikit-business-memory` for the hard rules, policies, tone and what the operator may decide. Knowledge comes before routing: an operator without knowledge fails every test.
4. **Call center (30 min).** Skill `voikit-call-center`: choose one of the six answering modes (`references/answering-modes.md`), hours and holidays, who rings, colleagues' roles, what happens after hours and when nobody answers. Then set whom the operator connects callers to (`voikit-ai-agents`).
5. **After the call (10 min, when the brief calls for it).** What the summary must contain and which facts go into the CRM (`voikit-call-summaries`); the SMS template pack for this kind of business (`voikit-sms`); which operator follows up which kind of task (`voikit-crm-followups`).
6. **Test (20 min).** Skill `voikit-qa-testing` with `assets/golive-checklist.md`: configuration checks, answer tests, the automatic operator test, fixes, retest. All of this works before a line exists.
7. **The line (5 min of your time).** One of three roads; agree which with the owner:
   - a Voikit number: bought and activated by the owner in the panel (it may ask for documents and a signature); then `numbers_list` and `numbers_set_route` to point it at the hours table;
   - the business's own phone system on a trunk, or
   - a diverted office line -> both in `voikit-phone-systems`.
   The line comes after the tests on purpose: from that moment real customers reach the operator.
8. **Real calls and go-live.** A few real calls through the line (`voikit-qa-testing`), the checklist scored, the owner's yes.
9. **Smart defaults (after go-live).** `settings_smart_defaults_get`: review what Voikit fitted for this kind of business and what is only offered (`references/smart-defaults.md` lists what to expect); apply the offered ones the owner agrees to with `settings_smart_defaults_apply`. Settings the owner chose are never overwritten.

Optional, when the brief calls for it: `voikit-appointments`, `voikit-conversations`, `voikit-instagram-automation`, `voikit-flows-forms`, `voikit-crm-contacts`.

## Decision rules

- An account that already has an operator and routing is reviewed, not rebuilt: list what differs from the brief and change only that.
- If the account has no live phone setup (`setup_required`), the owner runs Voikit's built-in setup once in the panel; continue from step 3 meanwhile.
- The plan and the line are the owner's purchase. Never name a plan before `billing_plan_advice` returned it (`voikit-billing-plans`). A line can wait: finish and test everything else first.
- Sections the plan does not include show a lock; do not design the setup around a locked section without telling the owner (`feature_availability`).
- If the owner stops answering mid-way, finish what is safe (knowledge, drafts), list what waits, and stop before the line.
- Regulated fields: apply the regulated rules of the operating rules from step 1.
- Under full trust the changes apply as you go: slow down at the checkpoints anyway. The owner still approves every text customers hear.

## Show the owner

At every checkpoint, one short card: done (with change ids) / waiting for your approval (and where to approve) / your turn in the panel / next step. At the end: the handover summary - what was built, the answering mode in one sentence, the defaults chosen for their kind of business, the test result, how to change things, how to undo.

## Never

- Point a line at the operator before the tests pass.
- Create a second operator, hours table or ring group when one that fits already exists.
- Skip the owner's approval of the greeting and the hard rules.
- Ask a question whose answer is on the website or in the profile.

## If something goes wrong

- A step keeps waiting for approval -> continue with steps that do not depend on it; list it in the card.
- Calls are not answered after go-live -> `diagnose`, then `voikit-support`.

## References

- `references/operating-rules.md`, `references/answering-modes.md`
- `references/setup-scenarios.md`, `references/smart-defaults.md` - Voikit's ready designs and what it fits per kind of business
- `references/tools-onboarding.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what the owner does in the panel, and where
- `assets/business-brief.md`, `assets/golive-checklist.md`
