---
name: voikit-ai-agents
description: >-
  Design, create and tune Voikit AI operators (the AI agents that answer calls
  and chats): pick a template, fill it from the business's own words, write
  and check the greeting, add rules, choose voice and model, attach
  knowledge, set how callers are connected to people (a number, colleagues
  together or in turn, or the best fit by job description), run flows inside
  a call, switch on or retire. Use when someone asks to "create an AI
  receptionist / operator / agent", "change the greeting", "the operator says
  X, fix it", "add a rule", "transfer to my mobile / to sales / to whoever
  handles it", "change the voice", "it mishears in our shop", "make a sales /
  support / follow-up agent", in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the AI operators section on (see voikit-mcp).
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit AI operators

An AI operator is what callers and chat visitors talk to. It follows, in this order: the business charter (skill `voikit-business-memory`), its own prompt and rules, and the knowledge attached to it.

Read `references/operating-rules.md` first. Tools: `references/tools-ai-agents.md`. Every setting and its meaning: `references/operator-settings.md`. The templates: `references/operator-templates.md`.

## Use it when / hand off when

- Use it to create, change, switch off or review an operator, and to set how it connects callers to people.
- A rule that every operator should follow (never promise a discount) -> `voikit-business-memory`.
- A wrong answer about facts (price, address) -> `voikit-knowledge-base`.
- Where calls go before and after the operator -> `voikit-call-center`. Desk phones behind the business's own phone system -> `voikit-phone-systems`.
- What is written after the call -> `voikit-call-summaries`. How good the operator is -> `voikit-qa-testing`.

## Before you start

1. `capabilities`, then `agents_list`. For one operator: `agents_get` (with `include_prompt` when you will edit the prompt). It also tells you which settings that kind of operator supports.
2. `business_profile_get` and `memory_get`: the facts and rules the prompt must agree with.
3. For a new operator: `agents_list_templates` - purpose, direction, the setup questions, and which CRM task types it can follow up.
4. For anything about transfers: `callcenter_list_colleagues` - colleagues with their role, job description, department and whether a phone can ring, the departments, and the account's flows.

## Workflow

### A new operator

1. Choose the template by the job (reception, after hours, sales, support, order status, appointment booking or confirmation, follow-up, survey ...). One operator per job; do not build two receptionists.
2. Answer the template's questions from what is already known. `company_name` and the offerings are required; "never promise" and "hand over when" come from the brief or the charter. Ask the owner only for what is missing.
3. Draft the greeting. Check it: `python3 scripts/text_check.py --kind greeting "<text>"` (optional; without code execution apply the same checks by eye: short, about ten seconds spoken, numbers written as they are said, no link or phone number).
4. Show the owner: name, job in one sentence, greeting word for word, rules, when it connects to a person and to whom. Get a yes.
5. `agents_create_from_template` with the answers. It also becomes the follow-up operator of the CRM task types the template serves that have none. Use `agents_create` only when no template fits; it writes the prompt from the business itself, so do not ask the owner for a prompt.
6. Set the transfer (next part).
7. If it should answer a number or a time of day, continue in `voikit-call-center`. A new operator does not receive calls until a route points at it.
8. Test it: `voikit-qa-testing` (the automatic test, then a real call).

### Connecting callers to a person

Agree three things with the owner, then set them:

| Decide | Choices | Tool |
|---|---|---|
| To whom | One fixed number; or colleagues and departments of the call center | `agents_set_transfer`; `agents_set_transfer_colleagues` |
| In which way (colleagues) | All ring together; one after another; or the best fit, where the operator reads each colleague's role and job description and chooses | `agents_set_transfer_colleagues` |
| When | Always, or only in the business's working hours; outside them the operator takes a message (a CRM task) or only says nobody is available | `agents_update` |

1. For the best fit, write the job descriptions first: `callcenter_set_colleague_job` for each colleague - a short role and what they handle, in the customer's words ("invoices, payment problems, refunds"). No phone numbers in them. Without good descriptions the operator cannot choose.
2. `agents_set_transfer_colleagues` takes the complete final list and returns warnings (a colleague with no phone, a missing description): fix them before you call it done.
3. While the colleague's phone rings the caller hears a ringing tone, hold music, or hold music with a "still connecting you" message; the track is picked by ear in the panel. How long to ring, whether the operator stays on the line, and whether it comes back when the colleague hangs up are operator settings (`references/operator-settings.md`).
4. Smart reception with departments that each have their own mobiles and a "use it when" sentence: `agents_set_departments` (the complete final list).
5. Switching transfer off means callers cannot reach a person: high risk; state the consequence before proposing it.
6. Test a transfer from a phone that is not the transfer number itself.

### Flows inside a call

An inbound operator can run flows in the middle of a free conversation: "when the customer wants to register a complaint, run the complaint flow". `agents_set_call_flows` takes the complete final list, each flow with its "when" in the owner's words, and what happens after it: the operator carries on (the usual choice) or the flow ends the call. Questions the caller already answered are not asked again. This is different from attaching one flow that replaces how the operator behaves on every call (`voikit-flows-forms`).

### Changing an operator

- Greeting -> `agents_set_greeting`. Name -> `agents_set_name`.
- One more instruction -> `agents_add_rule` (one clear sentence, in the owner's words).
- Part of the prompt -> `agents_edit_prompt` (append, replace an exact passage, set or remove a section by its heading). Read the prompt first; never retype the whole prompt for a small change.
- Voice, model, knowledge selection, call behaviour, the call environment, booking, after-call messages, memory of returning callers -> `agents_update`, with ids from `agents_list_voices`, `agents_list_models`, `agents_list_knowledge`. Only what you pass changes.
- On / off -> `agents_set_active`. Switching off is refused while a route, menu, queue or number still points at the operator: move the routes first.
- Retire -> `agents_retire`: switched off for good and its extension freed (high risk; the owner's decision). It can be brought back from the panel or by reverting the change. For a pause use `agents_set_active`.

## Decision rules

- Greeting: who you reached, then an offer to help. One or two sentences.
- A rule belongs to the operator only if it is about that operator's job. Business-wide rules go to the charter, so every operator and channel follows them.
- On calls an operator answers only from the knowledge selected for it; in chat, when nothing is selected, all knowledge is used. After adding knowledge, check the operator's selection. Selecting a folder means everything in it, including what a connected store brings.
- Voice: pick by language and the gender the owner wants from `agents_list_voices` and offer the preview link. Describe voices by label, never by vendor. Customers never learn which engines are behind an operator.
- The call environment (quiet office, normal, noisy shop or street) changes how strictly the operator ignores other voices near the caller. Set it to where callers really are; do not leave a workshop on "quiet".
- Callers must be able to talk over the operator; keep answers short. Change the fine timing settings only for a complaint the owner can describe.
- Best fit is right when departments overlap or callers do not know whom they need; ring together is right for a small team where anyone can take the call; one after another when there is a clear first choice.
- Transfer during working hours only is a common wish; say plainly what happens outside those hours.
- A greeting for known callers by name, and memory of returning callers, are the owner's choice; never address a caller with a gendered title.
- Outbound follow-up operators are tied to CRM task types -> `voikit-crm-followups`.
- After any change to the prompt, rules or transfer of an operator that customers reach: run the automatic test again.

## Show the owner

Before: the card in step 4, and for transfers: to whom, in which way, when, what callers hear while waiting, what happens when nobody answers. After: what changed, the change id or "waiting for your approval", and one sentence on how to test it (the Test button on the operator).

## Never

- Invent offerings, prices or promises in a prompt or a rule.
- Put a link, phone number or card number in a greeting without telling the owner it waits for their approval below full trust.
- Create an operator when the plan's operator limit is reached; say so and offer to reuse or retire one.
- Rewrite a prompt the owner or their team tuned by hand; edit the part that needs it.
- Leave a transfer whose every colleague has no phone that can ring.

## If something goes wrong

- "The operator still says the old thing" -> check which operator the route points at (`callcenter_get_config`) and whether the change is still pending.
- "It does not know X" -> `knowledge_test_answer`, then the knowledge selection of that operator.
- "It hangs up instead of transferring" -> transfer off or empty, outside the transfer hours, an unverified mobile, or the test call came from the transfer number itself; then `diagnose`.
- "It connects to the wrong colleague" -> vague or missing job descriptions.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/operator-settings.md` - every operator setting and its meaning
- `references/operator-templates.md` - the templates and what each is for
- `references/tools-ai-agents.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what the owner does in the panel, and where
- `scripts/text_check.py` - optional pre-check of customer-facing text
