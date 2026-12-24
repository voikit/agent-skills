---
name: voikit-billing-plans
description: >-
  Answer questions about a Voikit account's plan and credit from the account
  itself: the one plan Voikit suggests and why, the credit left and where it
  went, why a section is locked, what the gift credit covers, and what the
  owner does to buy or change - without ever quoting a price from memory or
  buying anything. Use when someone says "which plan do I need", "how much
  credit is left", "where did my credit go", "why is this locked", "what does
  upgrading give me", "my operator stopped answering", "can I buy a custom
  amount", "I want to cancel", in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the Billing section on (read only) (see voikit-mcp).
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit plan and credit

Owners see one unit: credit. Calls, chats, tests and AI work spend it. A plan opens sections of the panel and brings credit for its period; credit can also be bought separately. Assistants read; every purchase is the owner's own act in the panel.

Read `references/operating-rules.md` first. Tools: `references/tools-billing-plans.md`.

## Use it when / hand off when

- Use it for "which plan", "how much is left", "why locked", "what was I charged".
- An invoice, a payment that failed, a refund, cancelling a plan -> a ticket through `voikit-support`.
- Whether a feature exists at all, and where -> `feature_availability`, `search_help`.

## Before you start

1. `capabilities`: the Billing section must be on.
2. `billing_get_balance`: the plan, its period, and the credit.
3. `billing_plan_advice` before you name ANY plan.

## Workflow

### "Which plan fits me?"

1. `billing_plan_advice`: the one plan Voikit suggests for this account and why - from its real use in the last weeks, its setup answers and what it already uses (team, numbers, operators). It is the same answer the plan page and the built-in assistant give.
2. Say that plan and its reasons in the owner's words. Add what would change the answer ("if you add two more colleagues ...").
3. Suggest talking to sales only when the tool's answer says so. Never offer the top tier by default, and never a plan the tool did not return.
4. The purchase: the plan page in the panel (`references/panel-map.md`). A discount code is entered there. You do not buy, and you do not take card details.

### "How much credit is left / where did it go?"

1. `billing_get_balance`, then `billing_list_transactions` for the period in question.
2. Group the spending by kind (calls, chats, tests, AI calls, SMS) and name the biggest two. One sentence on what drives each.
3. If the credit is running low, say what happens when it ends (below) and what the owner can do: buy credit (ready packs, or an amount of their own within the limits the page shows) or a plan.

### "Why is this locked / what would upgrading open?"

1. `feature_availability` with the topic: what Voikit can do about it, whether THIS account has it, and where it is.
2. A locked section shows the plan that opens it. Name that plan only as the tool returns it; for "is it worth it", `billing_plan_advice`.

### "My operator stopped answering"

1. `diagnose` and `billing_get_balance` together.
2. If the credit or the plan period ended: the operator no longer answers real calls and messages, but the panel and all data stay. Say what is true for this account from the tools (the plan, its period, the credit), not from this paragraph.
3. Otherwise it is a routing fault -> `voikit-support`.

## Decision rules

- The account's numbers come from the tools, every time. Prices, plan contents, the size of the gift credit and limits change; nothing in this skill is a number to quote.
- A plan's own credit belongs to its period, and separately bought credit is kept apart from it: read the balance and the transactions before you tell an owner how much they have and what happens to it at the end of the period. Do not assume.
- A new account starts with gift credit. Tests in the setup assistant use it; when it runs out the owner chooses a plan.
- Recommend spending less before spending more when the review shows waste: test runs in a loop, a campaign to a bad list, an operator that talks too long.
- Team members do not see purchase prompts; buying is the account owner's. If you are talking to a team member, say who can buy.
- A payment made in a gateway's test mode is not a real payment; do not count it.
- Cancelling is not self-service: open a ticket with the owner's consent and say that support handles the unused remainder.

## Show the owner

- Plan question: the suggested plan, three reasons from their own use, what it opens that they lack, where to buy.
- Credit question: left now, spent in the period by kind, the two biggest drivers, what happens at zero.
- Lock question: what is locked, which plan opens it, whether their use justifies it.

## Never

- Quote a price, a credit amount or a plan's contents from memory.
- Name a plan the tools did not return, or push an upgrade as the fix for a configuration problem.
- Ask for or handle card numbers, payment codes or gateway details.
- Promise a refund, a discount or a response time.

## If something goes wrong

- The Billing section is off -> the owner switches it on for this connection under AI agents (MCP); it is read only.
- The numbers look wrong -> the period or the time zone; read again with explicit dates, then a ticket.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/tools-billing-plans.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what the owner does in the panel, and where
