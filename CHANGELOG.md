# Changelog

All notable changes to the skills. Versions follow semantic versioning.

## 0.2.0 - 2026-12-24

The skills catch up with a month of Voikit, and can no longer fall behind unnoticed.

Corrected (older versions said these wrongly):

- **One connector address for everyone:** `https://voikit.ai/mcp`. The skill no longer asks which address you sign in with.
- **Full trust:** every change to the account applies; only what goes straight to a customer (a reply, an SMS, a product card, an AI call) waits for the owner. The assistant no longer asks for a confirmation of each change under full trust, and still shows customer-facing text first.
- **Campaigns:** the new flow - one stage and one next step per campaign, the readiness list, sending for Voikit's approval with the owner's code once per version, running after approval.
- **Recording:** calls are recorded by default; the assistant reports the state instead of offering to switch it on.
- **Testing:** the automatic operator test (simulated customers, a judge, a score, one-click fixes) is part of every go-live; real calls prove the phone path.
- **Transfers:** to a fixed number, to colleagues together or in turn, or to the best fit by each colleague's job description; working-hours rules; what callers hear while waiting.
- **What only the panel does** was rewritten, with a second list: jobs that used to be panel-only and are done with tools now.

New skills:

- `voikit-phone-systems` - connect the business's own office phone system on a trunk, hand the technician the settings, ring its desk phones, and handle a diverted line whose callers all look like one person.
- `voikit-call-summaries` - what is written after each call, the facts taken out of it, and which of them are saved into CRM fields.
- `voikit-crm-contacts` - contacts, segments, do not call, follow-up sequences, the sales report.
- `voikit-sms` - Voikit's ready-made SMS templates and packs, the signature, single texts, texts after a call.
- `voikit-billing-plans` - the plan Voikit suggests and why, credit and where it went, locked sections.

Every skill:

- Covers all 222 Voikit tools (42 had no skill before), among them: transfers to colleagues, flows inside a call, learning from audio, style / decision rights / scope of the charter, passing a task on, the team's messenger bot, store events in the CRM.
- "Understand the request before you act": say the job back, pick the guide, read once, check it can be done, show the plan, apply in order, verify, report. A new intent map goes from the words people use to the job and the first reads.
- Its own generated table of tools (what each is for, and whether a call applies at once or waits), and where useful the panel's pages with their paths, every operator setting, the operator templates, Voikit's ready setup designs and smart defaults, the campaign stages.
- A troubleshooting table across all areas.
- Premium deployment: the roadmap, intake, proposal, handover and hypercare follow the same changes; the brief, proposal, handover and go-live checklist templates were extended.

For maintainers:

- `scripts/refresh_from_product.py` reads the product and writes one snapshot (`shared/product/product.json`); `scripts/generate_references.py` builds the generated references from it. The old regex exporter missed three tools and is gone.
- The lint now fails for a tool no skill names, for stale wording (`scripts/stale-phrases.txt`), for versions that disagree, for generated files that are out of date, and for a skill without scenarios.
- One version for the whole set.
- `evals/scenarios.json`: 72 scenarios, at least two per skill; `scripts/evals_sheet.py` prints the sheet to fill in.
- `docs/keeping-in-step.md`: what to do after every Voikit release.

## 0.1.1 - 2026-11-16

Releases that install without surprises.

- A release now offers one download for every app: `voikit.zip`, with its checksum. The archive of all folders is gone; upload pages refused it.
- The build checks every zip against the rules of the upload pages (one folder, one `SKILL.md`, name, description, frontmatter keys, standard folders) and stops the release when one fails.
- Inside `voikit.zip` the guides moved into `references/`, so the skill uses only the standard folders of the Agent Skills format.
- `voikit.zip` carries optional metadata for ChatGPT and Codex (`agents/openai.yaml`): a display name, a starter prompt and the Voikit connector it works with.
- The skill knows its version and where the newest file is.
- Release notes are written from this changelog, with install and update steps at the top.
- `docs/releasing.md`: the steps and the checks of a release.

## 0.1.0 - 2026-11-16

First set of skills.

- Core: `voikit-mcp`, `voikit-onboarding`, `voikit-ai-agents`, `voikit-knowledge-base`, `voikit-business-memory`, `voikit-call-center`, `voikit-crm-followups`, `voikit-conversations`, `voikit-instagram-automation`, `voikit-flows-forms`, `voikit-appointments`, `voikit-campaigns`, `voikit-qa-testing`, `voikit-reviews`, `voikit-support`, `voikit-industry-playbooks`.
- Premium deployment: `voikit-premium-onboarding`, `voikit-premium-intake`, `voikit-premium-scenario-design`, `voikit-premium-handover`, `voikit-premium-hypercare`.
- Shared operating rules, the six answering modes and the panel-only list, copied into each skill.
- Templates: business brief, proposal, handover document, go-live checklist.
- Optional tools: `text_check.py`, `hours_check.py`, `scorecard.py`.
- Repository scripts: lint, sync, release build, tool-map export.
- One-file install: `voikit.zip`, a single skill named `voikit` that carries every guide and walks the person through connecting, step by step.
- Install straight from GitHub: paste-in prompts for Claude and ChatGPT; the one-file skill reads its guides from the repository when they are not installed with it.
- The Claude Code plugin now brings the Voikit connector with it.
- Release workflow template (`docs/ci/release.yml`): a version tag publishes the zips.
