---
name: voikit-call-summaries
description: >-
  Shape what Voikit writes after every call: the account's summary pattern
  and an operator's, campaign's or chat channel's own pattern - the owner's
  instructions, the length, the facts to take out of the call (address, order
  number, device model, a second phone), which of them are saved into CRM
  fields, and how the finished summary is laid out. Use when someone says
  "the summary should include ...", "summaries are too long / too vague",
  "put the caller's address into the CRM", "I want the order number from
  every call", "a different summary for the sales operator", "what does the
  team see after a call", in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the AI operators section on; the CRM section helps (see voikit-mcp).
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit call summaries

After a call Voikit writes a summary and can take named facts out of the conversation. A summary pattern says how: the owner's instructions, the length, the fields to extract, and the layout. The account has one default pattern every operator follows; an operator, a campaign or the chat channels can have their own when the plan allows it.

The AI writes the wording; the system fills in what it recorded itself (numbers, dates, durations, form answers, the appointment). Those facts cannot be wrong or made up, so prefer them over asking the AI to "mention the time".

Read `references/operating-rules.md` first. Tools: `references/tools-call-summaries.md`.

## Use it when / hand off when

- Use it to read, design or change a summary pattern.
- What the operator asks during the call -> `voikit-ai-agents` (a fact nobody asked for cannot be summarised). A fixed set of questions -> `voikit-flows-forms`.
- Creating a new CRM field -> the owner in the panel (CRM settings); then map it here.
- Who receives summaries in the team group -> the team bot, `voikit-crm-followups`.

## Before you start

1. `capabilities`, then `agents_get_summary_profile`: the account default, and with an operator, a campaign or the chat channels named, that one's own pattern or "follows the default". It also returns what the plan allows (a pattern per operator, per campaign, how many fields).
2. `crm_field_catalog`: the CRM fields a value can be saved into (built-in and the account's own).
3. `agents_list` when the wish is about one operator.

## Workflow

1. **Hear the wish in the owner's words** and sort it into four parts:
   - what the summary should say and how (instructions);
   - how long (short, normal, detailed);
   - which facts to take out (fields);
   - how it should read (layout).
2. **Decide the level.** A wish that holds for every call goes into the account default. A wish for one job ("for the service operator, always the device model and the address") goes into that operator's own pattern. Check that the plan allows a pattern per operator before you promise it.
3. **Design the fields.** For each fact: a short key, the label the owner uses, a type (text, long text, number, phone, date, address, a choice from options, yes / no), and whether it is sensitive. A sensitive field is kept out of shared places such as the team group and shown in private only.
4. **Map fields to the CRM** where the owner wants the value kept: a field of the customer (name, e-mail, company, or one of their own fields) or of the call's task. Choose "fill only when empty" unless the owner says the newest call should overwrite.
5. **Write the layout** only if the owner cares how it reads; otherwise leave it to the default. Use the tokens the tool description lists: the AI's summary, each field, and recorded facts (caller number, date, time, duration, operator, form answers, appointment, next actions).
6. **Show the owner** the pattern as they will see it: the instructions word for word, the fields as a list, and one made-up example of a finished summary for their kind of call.
7. `agents_set_summary_profile` with the WHOLE pattern (it replaces the previous one; read first, change, send everything back). For an operator that should follow the default again, set it to follow the default instead of copying the default into it.
8. **Check** after the next real or test call: the call's page shows the summary and the extracted fields; `crm_get_customer` or `crm_get_task` shows the saved values. A missing field usually means the call never mentioned it: make the operator ask for it.

## Decision rules

- Few fields, each used. Every field is a question the operator must get answered; five well-chosen fields beat fifteen.
- A field that must always be present needs the operator to ask for it: add one instruction to the operator (`agents_add_rule`) or a form question, not only a field here.
- Instructions are the owner's words. Tighten vague ones together with the owner ("be precise" becomes "one line on what the customer wants, one line on what we promised").
- Short for owners who read on a phone; detailed only where someone acts on the text (service dispatch, legal intake).
- Phone numbers and addresses are personal data: mark them sensitive unless the whole team needs them, and never ask the AI to write them into the free text when a field holds them.
- A diverted line (many callers behind one number): include the name and mobile the caller gave, so the summary says who it was (`voikit-phone-systems`).
- Regulated fields: no diagnosis, advice or judgement in a summary; record what was said and what was agreed.
- The summary text can reach customers only through a template or message the owner approved; a pattern itself is internal.

## Show the owner

- The current pattern and whose it is (account default, or this operator's own).
- The proposal: instructions / length / fields with type, sensitive or not, and where each is saved in the CRM / layout.
- One example summary, marked as an example.
- After applying: the change id or "waiting for your approval", and how to see the result on the next call.

## Never

- Send a partial pattern: fields you leave out are removed.
- Invent a CRM field key; take it from `crm_field_catalog`.
- Put a customer's health, legal or financial details into a shared summary without the owner deciding so.
- Promise a pattern per operator or per campaign before the tool shows the plan has it.

## If something goes wrong

- The summary ignores the instructions -> they contradict each other or the charter; simplify, one instruction per line.
- A field stays empty -> the call did not contain it; or the operator follows the default and the field is in another pattern.
- The CRM field was not updated -> it was set to fill only when empty and already had a value.
- `plan_required` -> a pattern per operator or per campaign is not in the plan; keep the wish in the account default or see `voikit-billing-plans`.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/tools-call-summaries.md` - the tools of this guide
