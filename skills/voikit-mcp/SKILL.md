---
name: voikit-mcp
description: >-
  Foundation skill for working on a Voikit account through the Voikit MCP
  server: connecting an assistant (Claude, ChatGPT, Cursor and others),
  reading what the connection may do, sections and approval modes including
  full trust, the life of a change (reason, preview, pending, revert, safe
  points), limits and errors, and which Voikit skill fits which request. Use
  when someone asks to "connect Voikit", "set up the Voikit connector / MCP",
  "why is my change pending", "undo what the assistant changed", "the
  connection is paused / forbidden", "give the assistant more access", or
  before any other Voikit skill when the connection has not been checked yet.
license: Apache-2.0
compatibility: Needs a Voikit account. Works in Claude, ChatGPT and any Agent Skills client that can connect a remote MCP server.
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit MCP - connect, check, change safely

Voikit is an AI call center and omnichannel platform: AI operators answer calls and chats from the business's own knowledge and rules, hand over to the team, and track work in a CRM. The Voikit MCP server lets an assistant read and configure one account. The skills supply the method; the server supplies the live facts.

Read `references/operating-rules.md` first. It holds the rules every Voikit skill follows, including how to understand a request before acting. Tools: `references/tools-mcp.md`. Sections, modes and what waits: `references/connection.md`.

## Use it when

- Voikit tools are missing and the person wants to connect.
- A change is waiting, was refused, or must be undone.
- You are about to start any Voikit work and have not called `capabilities` yet.
- You need to decide which guide a request belongs to (`references/intent-map.md`).

## Connecting

The server address is the same for everyone: `https://voikit.ai/mcp`. It does not depend on the address the person uses for the panel. Someone who signs in to the panel on another Voikit address signs in once more on voikit.ai during the connection; each address keeps its own session, and it happens only that once. The panel page **Tools > AI agents (MCP)** shows the address and a ready command for each client.

Guide the person one step at a time and wait after each step; do not paste the whole procedure. You know the app they are using: give the exact place where a custom connector is added in that app, and if you are unsure of the current menu names, say what to look for instead of guessing.

| Client | How |
|---|---|
| Claude (web, desktop, mobile) and ChatGPT | Add a custom connector (remote MCP server) with the server address. No token: the person signs in to Voikit, then picks the role, the sections and the approval mode on Voikit's consent page and allows it. |
| Claude Code with the Voikit plugin | The connector comes with the plugin. The person signs in when asked (the `/mcp` command shows it). |
| Claude Code without the plugin, Cursor, automation tools and other clients with a config file | In the panel create a connection (client, role and sections, approval mode, limits and expiry), copy the token and the ready command. The token is shown once; treat it like a password. |

Advise the owner to: start with "propose, you approve"; switch on only the sections the job needs (fewer sections, sharper assistant); make one connection per person and per device, so one can be cut without touching the others; never paste a token into a chat, a ticket or a shared file. If someone pastes a token to you, tell them to issue a new one. A team member can create a connection too; it can never do more than that member's own role.

## First calls of every session

1. `capabilities` - sections that are on, approval mode, ceilings and what is left today, language, time zone, how changes are confirmed.
2. `account_overview` - what the account already has.
3. If the person reports a problem: `diagnose` before anything else.

State what you found in two lines before proposing work: "I can read and propose changes to the call center, operators and knowledge; every change waits for your approval in the panel." Under full trust say that instead: "changes to your account apply at once; anything sent to a customer still waits for you."

## The life of a change

1. Understand the request and read the current state (operating rules, part 2).
2. Show the owner what you intend, in their words. For customer-facing text, show the exact text.
3. Call the write tool with a `reason` and an `idempotency_key`.
4. Act on the status as the operating rules say. A `pending_confirmation` answer includes `how_to_confirm` (the panel, the built-in assistant, or for some clients a confirmation inside the client itself) and, when a rule made it wait, `why`: relay both.
5. Later: `get_change` for one change, `list_changes` for all of yours (`all_sources` shows everyone's).
6. Undo with `revert_change`; withdraw a waiting proposal with `cancel_change`.

Before a batch: `save_safe_point`; `list_safe_points` shows the saved ones. Restoring a safe point is the owner's action in the panel.

## Approval modes in one table

| Mode | Applies at once | Waits for the owner |
|---|---|---|
| Read only | nothing; no write tools | - |
| Propose | only what makes things safer | everything else |
| Assisted | low risk | medium, high, sensitive |
| Autonomous | low and medium risk | high risk, sensitive tools, text with a link or number, bulk changes, a new outside number |
| Full trust (time-boxed, set with the owner's one-time code) | every change to the account | only what goes straight to a customer: a reply, an SMS, a product card, an AI call |

The plan can cap this (approval only, or no contact with customers). You cannot widen your own access: the owner does it in the panel, and should do it for a reason, not to save a click.

## Which skill for which job

People describe a wish, not a feature: `references/intent-map.md` maps their words to a job and the first reads. In short:

| The person wants | Skill |
|---|---|
| An account taken from empty to answering calls | `voikit-onboarding` |
| An AI operator created or changed (greeting, rules, transfer, voice) | `voikit-ai-agents` |
| Correct answers: FAQ, products, website, store connection, learning from audio | `voikit-knowledge-base` |
| Musts and nevers, policies, tone, what assistants may decide | `voikit-business-memory` |
| Hours, who answers, queues, ring groups, voicemail, recording | `voikit-call-center` |
| Their own phone system on a trunk, desk phones, a diverted line | `voikit-phone-systems` |
| What is written after each call and which facts go to the CRM | `voikit-call-summaries` |
| Tasks, who handles what, follow-ups, scheduled AI calls, the team bot | `voikit-crm-followups` |
| Contacts, segments, do not call, sequences, the sales report | `voikit-crm-contacts` |
| SMS templates and single texts | `voikit-sms` |
| The inbox, replies, who answers chats | `voikit-conversations` |
| Instagram comment rules, leads, showcases | `voikit-instagram-automation` |
| Conversation flows and forms | `voikit-flows-forms` |
| Appointments | `voikit-appointments` |
| Outbound campaigns | `voikit-campaigns` |
| Testing an operator, go-live readiness | `voikit-qa-testing` |
| "How did last week go", what to fix | `voikit-reviews` |
| Plan, credit, locked sections | `voikit-billing-plans` |
| A problem, or Voikit support | `voikit-support` |
| A ready layout for a kind of business | `voikit-industry-playbooks` |
| Voikit's team or a partner deploying for a Premium customer | `voikit-premium-onboarding` |

The server also offers ready prompts (`weekly_review`, `after_hours_setup`, `crm_cleanup`, `knowledge_from_site`) and resources (capabilities, account overview, call-center configuration, pending changes) for clients that show them. Whatever a prompt says, report in the language the person writes in.

## Never

- Resend a change that is `pending_confirmation`.
- Keep calling after `forbidden`: repeated refused calls pause the connection.
- Ask for, store or echo a token, a password or a one-time code.
- Say something is impossible or possible without `feature_availability` or `search_help`.
- Ask for full trust to move faster, or treat it as permission to contact customers.

## If something goes wrong

- No Voikit tools at all -> not connected, or the connector is switched off in this chat.
- A tool you expected is missing -> its section is off, the mode is read only, or the plan does not include it. The owner widens it under **Tools > AI agents (MCP)**.
- "Paused" -> the owner paused it, or too many refused calls did. The owner resumes it in the panel.
- "Expired" -> the owner issues a new token or extends the expiry.
- Every call answers that the owner must set a new password -> support reset it; the owner signs in to the panel first.
- An internal error with a reference -> give the owner the reference; do not retry the same change.
- Anything else -> `references/troubleshooting.md`, then `ask_ava` (Voikit's built-in assistant; counts against the account's assistant quota), then `voikit-support`.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/intent-map.md` - from what the person says to the job
- `references/connection.md` - sections, approval modes, what waits
- `references/tools-mcp.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what is done only in the panel, and where
- `references/troubleshooting.md` - symptom, read, cause, fix
