---
name: voikit-sms
description: >-
  Set up and send SMS from a Voikit account: import Voikit's ready-made
  service templates and packs, explain the SMS signature and when templates
  become usable, text one contact with a template or their own wording,
  switch on the SMS an operator sends after a call, and find out why a text
  did not go out. Use when someone says "send the customer an SMS", "text
  them the address", "confirmation SMS after the call", "SMS templates",
  "add the appointment reminders", "why was the SMS not sent", "what did we
  text this customer", in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the SMS section on; CRM and AI operators help (see voikit-mcp). Texts reach real people: the plan must allow customer contact.
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit SMS

Voikit sends service SMS in the business's name: a follow-up after a missed call, a tracking code, an appointment reminder, an order update, the address and hours. Texts go out from templates. Voikit keeps a library of ready-made templates whose wording is fixed and already fit for sending on Voikit's line; only their variables (name, date, time, code) are filled in. The business can also connect its own SMS panel and write its own texts.

Read `references/operating-rules.md` first. Tools: `references/tools-sms.md`.

## Use it when / hand off when

- Use it for templates, single texts, after-call SMS and "why did it not go".
- A reply inside a chat -> `voikit-conversations`. Instagram messages -> `voikit-instagram-automation`.
- Texting many people at once, quiet hours, sending caps, opt-out words, the SMS signature request, the business's own SMS panel -> the owner in the panel (`references/panel-only.md`).
- Promotion to a list -> not SMS from here; `voikit-campaigns` explains the compliance path.

## Before you start

1. `capabilities`: the SMS section is on, the plan allows contact with customers, and what is left of today's ceiling.
2. `sms_library_list`: the ready-made templates by group (calls and follow-up, requests, appointments, orders, payments, notices, business information, surveys), which ones the account already imported, the packs that fit its kind of business, and the state of its SMS signature.
3. `sms_list` for what was sent before (to one number when the question is about one customer).

## Workflow

### Give the account its templates

1. Pick by what the business does, not everything: the pack `sms_library_list` suggests for this kind of business, plus single templates the owner asks for.
2. Show the owner the exact text of each template you will add. The wording is fixed; say so.
3. `sms_library_import` by pack or by template. Nothing is sent to anyone; already imported ones are skipped.
4. **Signature.** Imported templates become usable once the account's SMS signature is approved; until then they wait. If the signature is missing or pending, tell the owner where to ask for it (the SMS page) and go on with other work.
5. Templates that state the address, hours or phone take them from the business details on the SMS page: make sure those are filled, or the text goes out with gaps.

### One text to one customer

1. Find the person (`voikit-crm-contacts`) and read what they were sent before.
2. Prefer an imported template when one fits. Free wording with variables works only on the business's own SMS panel.
3. Show the recipient and the exact text. Get a yes, in every approval mode: a text cannot be unsent.
4. `crm_send_sms` for a CRM contact (the account's opt-outs, quiet hours and per-person caps apply); `sms_send` for a number without a contact. Sends to a customer wait for the owner's approval.
5. Report: sent, or waiting for approval and where, or held until morning by quiet hours.

### SMS after a call

1. `agents_get` for the operator; the after-call message settings are part of it (`voikit-ai-agents`).
2. Choose the template or write the text with the owner. A text with a link or a phone number waits for the owner below full trust; say so in advance.
3. `agents_update` with only those settings. Test with a call to the operator from the panel and check `sms_list`.

### Why did a text not go out

Read `sms_list` for the number, then check in this order: signature not approved yet; quiet hours (it is queued for the morning); the person opted out; the per-person cap; no SMS credit (`billing_get_balance`); a survey template without the business's own panel. Say the cause in one sentence.

## Decision rules

- One text, one purpose, as short as it can be. A service text says what happened and what the customer does next.
- Service only. A text that sells, offers a discount or asks for a deposit is promotion: it is not in the library on purpose and does not go from here.
- A tracking code, an appointment time or an address in a text must come from the record, never from memory.
- Write in the customer's language, in the tone of the charter. Check free text if you can run code: `python3 scripts/text_check.py --kind sms "<text>"` (optional).
- Someone who opted out, or is marked do not call, gets nothing automatic. If the owner must reach them, a person calls.
- Appointment and order texts sent at night are held until morning: tell the owner, do not look for a way around quiet hours.
- A newer version of a library template is offered on the template; the old wording stays until the owner updates it in the panel.

## Show the owner

- For templates: group, the exact text of each, and "usable now" or "waits for the signature".
- For a single text: to whom, the exact words, the cost in SMS credit when the tool shows it, and that it goes out in the business's name after they approve.

## Never

- Send, or queue, a text the owner has not seen.
- Reword a library template or present your wording as one.
- Use SMS to reach people who never gave the business their number.
- Put a customer's personal details into a text to someone else.

## If something goes wrong

- The send stays pending -> it waits in the panel for the owner; `get_change` shows the state.
- `plan_required` -> the plan does not let assistants contact customers; the owner sends it from the panel, or see `voikit-billing-plans`.
- Templates stay "waiting" -> the signature; the owner follows it up on the SMS page or by a ticket (`voikit-support`).

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/tools-sms.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what the owner does in the panel, and where
- `scripts/text_check.py` - optional pre-check of message texts
