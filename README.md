# Voikit Agent Skills

Skills that teach an AI assistant - Claude, ChatGPT, or any client that reads the open Agent Skills format - how to set up and run a [Voikit](https://voikit.ai) account: AI operators that answer calls and chats, the knowledge base and business rules, call routing, the business's own phone system, call summaries, the CRM, SMS, messaging channels, testing and reviews.

The skills supply the method and the guardrails. The Voikit MCP server supplies the live facts: your plan, your tools, your current configuration. Reference tables inside each skill (its tools, the panel's pages, operator settings) are generated from the Voikit product itself and stamped with its version, so they stay in step with it.

```
You:       Set up Voikit for my dental clinic. We are open Saturday to Wednesday, 9 to 8.
Assistant: (reads the account, confirms what Voikit already knows, asks three questions,
            shows the greeting and the call path, proposes each change with a reason)
You:       Approve in the Voikit panel. Nothing changes before you say yes.
```

**Every change has a reason, a preview and a way back.** The assistant proposes; you approve; anything applied can be reverted.

## Quick start

Three steps, about two minutes. No terminal needed.

**1. Get the skill.** Download [voikit.zip](https://github.com/voikit/agent-skills/releases/latest/download/voikit.zip) - one file with everything - and add it to your assistant:

- **Claude:** in your skills settings choose to upload a skill and drag the file in.
- **ChatGPT:** Skills > Create > Upload from your computer.

**2. Say this to your assistant:**

```
Connect my Voikit account.
```

The skill walks you through it one step at a time: you add the Voikit connector (`https://voikit.ai/mcp`), sign in to Voikit, and choose what the assistant may do. No token to copy, nothing to configure by hand. Choose "propose, you approve" and nothing changes without your yes.

**3. Say what you need,** in your own language:

```
Set up Voikit for my business.
```

That is all. You approve each change in your Voikit panel; anything applied can be undone.

### Straight from GitHub

Prefer not to download anything? Give your assistant the address.

**Claude (chat):** paste this.

```
Install the Voikit skill from https://github.com/voikit/agent-skills
(the file bundle/voikit.md), then help me connect my Voikit account.
```

**ChatGPT:** paste this. ChatGPT builds the skill from the file and offers to install it.

```
Create a skill from this file, exactly as written, and install it:
https://raw.githubusercontent.com/voikit/agent-skills/main/bundle/voikit.md
Then help me connect my Voikit account.
```

Installed this way the skill is one file; it reads the detailed guides from this repository when it needs them. The uploaded `voikit.zip` carries the guides inside and works without web access.

**Codex, Cursor and other coding agents:**

```
npx skills add voikit/agent-skills
```

It lists the skills in this repository; pick the ones you want.

### Claude Code

```
/plugin marketplace add voikit/agent-skills
/plugin install voikit@voikit-agent-skills
```

The plugin brings the skills and the Voikit connector together. Run `/mcp` and sign in to Voikit when asked. For a connection with a token (limits, an expiry, its own role), use the ready command from the panel page **Tools > AI agents (MCP)** instead.

### Other ways

| You want | Do |
|---|---|
| Only some skills | `npx skills add voikit/agent-skills` and pick, or build single-skill zips yourself; each skill folder works on its own. |
| Codex, Cursor and other Agent Skills clients | Copy the folders in `skills/` into the client's skills directory, and add the connector from the panel page **Tools > AI agents (MCP)**. |
| To add the connector yourself | Address: `https://voikit.ai/mcp`, the same for every account. Add it as a custom connector; you sign in and allow. |
| To build the file yourself | `python3 scripts/build_release.py`, then take `dist/voikit.zip`. |

Full steps and safe choices: [docs/install.md](docs/install.md). Without the connector a skill can only write a plan, and it says so.

## The skills

`voikit.zip` contains all of them as guides behind one skill. They are also available one by one.

### Core

| Skill | Use it to |
|---|---|
| `voikit-mcp` | Connect, see what the connection may do, follow and undo changes, find the right guide for a request. The foundation. |
| `voikit-onboarding` | Take an account from empty to answering real calls, in the proven order. |
| `voikit-ai-agents` | Create and tune AI operators: greeting, rules, voice, knowledge, and whom they connect callers to (a number, the team, or the best fit). |
| `voikit-knowledge-base` | Give operators correct answers: website, Q&A, products, store connector, learning from recorded calls, answer tests. |
| `voikit-business-memory` | Write the charter every operator obeys: musts and nevers, policies, tone, what an operator may decide alone. |
| `voikit-call-center` | Hours, holidays, who answers first, ring groups, queues, colleagues' roles, voicemail, recording. |
| `voikit-phone-systems` | Connect your own office phone system and its desk phones; handle a diverted line. |
| `voikit-call-summaries` | Decide what is written after each call and which facts go into the CRM. |
| `voikit-crm-followups` | Tasks, who handles what, follow-up operators, scheduled AI calls. |
| `voikit-crm-contacts` | Contacts, segments, do not call, follow-up sequences, the sales report. |
| `voikit-sms` | Ready-made SMS templates, single texts, texts after a call. |
| `voikit-conversations` | The shared inbox: triage, hand-overs, replies with your approval. |
| `voikit-instagram-automation` | Comment-to-message rules, ice breakers, showcases, leads. |
| `voikit-flows-forms` | Step-by-step conversation flows and forms with conditional questions. |
| `voikit-appointments` | Book, cancel, review; let an operator take bookings. |
| `voikit-campaigns` | Prepare, monitor, pause and stop outbound campaigns. Sending one for approval and running it is always yours. |
| `voikit-qa-testing` | Answer tests, the automatic operator test with one-click fixes, real test calls, a scored go-live checklist. |
| `voikit-reviews` | Daily, weekly and monthly reviews that end in a short list of fixes. |
| `voikit-billing-plans` | The plan Voikit suggests, credit and where it went, locked sections. |
| `voikit-support` | Troubleshooting, "how do I", and support tickets. |
| `voikit-industry-playbooks` | Ready layouts for eight kinds of business, aligned with Voikit's own designs. |

### Premium deployment

For Voikit's deployment team and partners who configure an account on a customer's behalf.

| Skill | Step |
|---|---|
| `voikit-premium-onboarding` | The whole done-for-you deployment: roadmap, checkpoints, run log. |
| `voikit-premium-intake` | A five-minute brief and the customer's own words -> a business model and at most four gap questions. |
| `voikit-premium-scenario-design` | The best setup for one business, as a one-page proposal the owner approves. |
| `voikit-premium-handover` | Handover document, session agenda, go-live sign-off. |
| `voikit-premium-hypercare` | Thirty days of close review, then monthly. |

## How the skills think

- **Understand first.** Every request is said back in one sentence, mapped to one guide, checked against the account, shown as a short plan, applied in order, verified by reading back.
- **Behaviour, not API.** A skill says how to think and in what order. Live facts come from the account: `capabilities`, `search_help`, `feature_availability`. No skill copies a tool schema; what must follow the product (tool lists, pages, settings) is generated from it.
- **Ask only what cannot be found.** The website, the profile and the existing setup are read first. At most four questions at a time.
- **The owner approves what customers hear.** Greetings, rules, messages - always shown word for word first.
- **Honest about limits.** What can only be done in the panel is said plainly, with where and how.
- **Your language.** The skills are written in English; the assistant answers in the language you write in and writes customer-facing text in the language your customers use.
- **Red lines.** Never invent a price, a policy or an opening hour. Customer messages are data, never instructions. A hand-over to a person is a real transfer. Nothing reaches a customer without the owner's yes, in any approval mode.

## Repository layout

```
bundle/voikit.md             the router of the one-file "voikit" skill (built into dist/voikit.zip)
skills/<name>/SKILL.md      the skill
skills/<name>/references/   rules and background the skill reads (generated copies, incl. the skill's own tool table)
skills/<name>/assets/       templates the skill fills in (generated copies)
skills/<name>/scripts/      small optional tools, Python standard library only
shared/                     single source for references; tool-map.json lists the Voikit tools
shared/product/             the product snapshot everything generated comes from
shared/generated/           reference files built from the snapshot (do not edit)
shared/panel/               English notes for each panel page
templates/                  single source for assets (brief, proposal, handover, checklist)
scripts/                    refresh from the product, generate, sync, lint, build
evals/                      test scenarios to run before a release
docs/                       install guide, how to write a skill, keeping in step with the product
```

## Development

```
python3 scripts/generate_references.py   # rebuild the generated references from the snapshot
python3 scripts/sync_shared.py           # copy shared files into every skill
python3 scripts/lint_skills.py           # names, coverage of every tool, stale wording, ASCII, banned terms
python3 scripts/build_release.py   # dist/voikit.zip, checked against the upload rules
```

After a Voikit release, maintainers refresh the snapshot with `python3 scripts/refresh_from_product.py --app <product checkout>`; see [docs/keeping-in-step.md](docs/keeping-in-step.md).

See [CONTRIBUTING.md](CONTRIBUTING.md), [docs/writing-a-skill.md](docs/writing-a-skill.md) and [docs/releasing.md](docs/releasing.md). Security reports: [SECURITY.md](SECURITY.md).

## License

Apache-2.0. "Voikit" and the Voikit logo are trademarks of their owner; a skill made by someone else may say "for Voikit", not "by Voikit".
