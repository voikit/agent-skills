# Notes for AI coding agents working on this repository

This repository holds Agent Skills for Voikit. A skill is read by an assistant at run time, so every sentence is an instruction to a model. Edit with that reader in mind.

## Rules

1. **English and ASCII only** in `skills/`, `shared/`, `templates/`, `docs/` and the README. The assistant translates at run time. The lint rejects other characters.
2. **Single source.** Never edit a file under `skills/*/references/`, `skills/*/assets/` or a synced script: edit the source in `shared/` or `templates/` and run `python3 scripts/sync_shared.py`. The map is in `scripts/common.py`. Files under `shared/generated/`, `shared/product/` and `shared/tool-map.*` are built by scripts from the product: never edit them by hand either.
3. **Real tools only, and all of them.** A tool name in backticks must exist in `shared/tool-map.json`. Name tools; never copy their arguments or schemas (the assistant reads the live description). If a field or status is not a tool, add it to `scripts/lint-allow.txt`. Every Voikit tool must be named by at least one skill: a tool no skill knows is a job no assistant will find (exceptions, with a reason, in `scripts/uncovered-allow.txt`).
4. **Behaviour over API.** In hand-written text do not write anything that the next product release makes false: counts, limits, prices, plan contents, field formats, button labels. Send the assistant to `capabilities`, `search_help`, `feature_availability` or `billing_plan_advice` instead. Detail that must follow the product (which tools exist and what applies when, the panel's pages, operator settings, templates, stages) lives only in the generated references, which carry the product version. When a product change makes a sentence wrong, fix the sentence AND add its old wording to `scripts/stale-phrases.txt` so it cannot come back.
5. **Never name vendors.** No phone-number suppliers, speech or voice engines, infrastructure or internal system names, anywhere, including comments and examples. The banned list is not in this repository on purpose: it is read from `.banned-terms.local` (git-ignored) or the `VOIKIT_BANNED_TERMS` secret.
6. **No secrets, no customer data.** No tokens, account addresses, real phone numbers or real customer names in files, issues or commits. Examples use invented businesses.
7. **One skill, one job.** A SKILL.md stays under 500 lines and reads top to bottom: when to use, before you start, workflow, decision rules, what to show, never, when things go wrong, references. It points to its own `references/tools-<area>.md`.
8. **Each skill folder must work alone.** No links to files outside the skill's own folder.
9. **Do not weaken the guardrails** in `shared/operating-rules.md` (approval, owner sign-off on customer-facing text, no retries of pending changes, red lines) without a maintainer's explicit request.

## Before you finish

```
python3 scripts/sync_shared.py
python3 scripts/lint_skills.py
```

Both must pass. When the product changed (tools added or renamed, pages moved, settings added), refresh the snapshot first: `python3 scripts/refresh_from_product.py --app <product checkout>`; it rebuilds the tool map and the generated references, and the lint then names every tool no skill covers yet. See `docs/keeping-in-step.md`.

## Commits

Conventional Commits with the skill as scope: `feat(voikit-call-center): ...`, `fix(voikit-mcp): ...`, `docs: ...`, `chore: ...`. The set is released as one version: `metadata.version` of every skill and of the bundle equals `version` in `.claude-plugin/plugin.json` (the lint checks). Add a line to `CHANGELOG.md`.
