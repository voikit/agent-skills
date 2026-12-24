---
name: voikit-business-memory
description: >-
  Write and maintain a Voikit account's business charter - the layer every AI
  operator obeys before its own prompt: hard and soft rules (must / never),
  policies (payment, shipping, returns, warranty, cancellation), how the
  business talks, what an assistant may decide alone (discounts, refunds,
  prices, bookings), what the business does and does not do - and file what
  the owner says about the business in the right place. Use when someone says
  "the agent must never ...", "always tell customers ...", "our return policy
  is ...", "be more formal / friendly", "it may give up to 10 percent off",
  "we do not do that", "remember that we ...", "here is everything about my
  business", "undo that rule", in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the Knowledge base section on (see voikit-mcp).
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit business memory (the charter)

The charter is how the business wants to be represented: what it does and does not do, what must and must never be said, its policies, how it talks, and what an assistant may decide alone. Every operator on every channel follows it before its own prompt and before the knowledge. It is versioned and can be rolled back.

Read `references/operating-rules.md` first. Tools: `references/tools-business-memory.md`.

## Use it when / hand off when

- Use it for rules, policies, tone, decision rights, scope, and for filing the owner's own description of the business.
- Plain facts (prices, addresses, how a service works) -> `voikit-knowledge-base`.
- A rule for one operator's job only -> `voikit-ai-agents`.

## The parts of the charter, and the tool for each

| Part | What it holds | Tool |
|---|---|---|
| Rules | Musts and nevers, hard (never broken) or soft (a preference), for all channels or one | `memory_set_rules` (several, one undo), `memory_set_rule`, `memory_remove_rule` |
| Policies | Payment, shipping, returns, warranty, cancellation and the like, said as written | `memory_set_policies`, `memory_set_policy` |
| Style | Formal, friendly or neutral; how customers are addressed; reply length; emoji; phrases to use and to avoid; a signature for written replies | `memory_set_style` |
| Decision rights | Discounts (never, up to a ceiling, or ask a person), refunds, prices (exact, ranges, never), bookings (confirm, take a request, never), and topics that always go to a person | `memory_set_decisions` |
| Scope | What the business offers, what it does NOT do (operators say so politely), and the areas it serves | `memory_set_scope` |
| Learned facts | Stable facts the owner states in passing | `memory_learn_fact` |
| Everything at once | The owner's own words, filed piece by piece | `business_intake` |

## Before you start

1. `capabilities`, then `memory_get`: scope, rules with ids (hard / soft, per channel), style, policies, decision rights, approved learnings, and what is still missing.
2. `business_profile_get` for context.

## Workflow

1. **The owner talks, you file.** When the owner describes the business in their own words, pass the complete text to `business_intake` with `dry_run` first. It compares with what exists and plans where each piece goes: charter rules and policies, style, decision rights, scope, Q&A, notes, an operator's own rule, learned facts. Show the plan, including what was skipped as already there and every conflict with an earlier statement. Then call it again without `dry_run` and the same `idempotency_key`.
2. **One precise wish.** Use the tool of that part from the table above. Write rules as the owner said them, one clear sentence each. Mark a rule hard or soft; ask when unsure. The lists of scope replace the old lists: read first, send the complete new list.
3. **Decision rights before rules.** "It may give up to ten percent off", "never promise a refund, pass it to a person", "say price ranges only" are decision rights, not free-text rules: set them with `memory_set_decisions` so every operator applies them the same way.
4. **Check the text** of rules customers may hear quoted: `python3 scripts/text_check.py --kind rule "<text>"` (optional).
5. **Learning loop.** `learning_list_findings` shows what the assistants learned from corrections, thumbs-down and unanswered questions, each with a proposal. Walk the owner through the proposed ones and record each decision with `learning_decide`. `memory_feedback` shows the raw signals.
6. **History.** `memory_versions` shows who changed what; `memory_rollback` restores one version.

## Decision rules

- Four questions settle most charters: what must the operator never say or promise; when must it hand over to a person; what may it decide alone (discounts, refunds, prices, bookings); what tone.
- A rule must be testable in a call. "Be careful with prices" is not a rule; "never quote a price for custom work; offer a call from sales" is.
- Do not turn every wish into a hard rule. Hard rules are for things that cause real damage when broken: money promises, medical or legal advice, other customers' information, safety.
- What the business does not do belongs in scope, not in a rule: the operator then declines politely instead of guessing.
- Emergencies in health and field service: the first hard rule sends the caller to the emergency number of their country.
- Tone is set once in style; do not repeat it in every operator's prompt.
- When a new statement contradicts an old one, show both and let the owner choose. The owner's latest explicit word wins only after they confirm.
- Removing a hard rule, or widening a decision right, needs the owner's confirmation every time.
- After a change to rules or decision rights, the automatic operator test is the quickest proof (`voikit-qa-testing`).

## Show the owner

The charter as they will recognise it: "never" list, "always hand over when" list, what the operator may decide, policies in one line each, tone in one sentence, what the business does not do. Mark what you added today and what was already there. After applying: the version it produced and how to roll back.

## Never

- Invent a rule or a policy, or "improve" the owner's wording into something they did not say.
- Store anything about a caller or a customer here.
- Soften a hard rule into a soft one, or raise a discount ceiling, without asking.
- Approve a learning proposal on the owner's behalf.
- File what customers said (in calls, chats or audio) as the business's rules.

## If something goes wrong

- The operator broke a rule -> check the rule is hard and applies to that channel, and that the decision rights do not allow what it did; then look at the call with `voikit-reviews`.
- Two rules conflict -> show both ids from `memory_get`, ask which stands.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/tools-business-memory.md` - the tools of this guide
- `scripts/text_check.py` - optional pre-check of customer-facing text
