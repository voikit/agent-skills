# Keeping the skills in step with Voikit

A skill that describes last month's product gives wrong answers with full confidence. Between versions 0.1 and 0.2 the product gained 42 tools and changed how campaigns, recording, testing, transfers and the connection work, and nothing told this repository. This page is the mechanism that prevents a repeat.

## The three layers of a skill

| Layer | What | Written by | When the product changes |
|---|---|---|---|
| `SKILL.md` | The method: order of work, decision rules, what to show, never | People | Rarely changes |
| Hand-written references (`shared/*.md`, `shared/panel/pages.json`) | The operating rules, the intent map, troubleshooting, panel notes | People | The lint and the refresh name what to re-read |
| Generated references (`shared/generated/`, `shared/tool-map.*`) | Each skill's tools and what applies when, the panel's pages, operator settings, templates, setup designs, stages | `scripts/generate_references.py` from `shared/product/product.json` | One command |

Numbers an administrator can change (limits, prices, plan contents) are in none of the layers: skills send the assistant to `capabilities`, `feature_availability` and `billing_plan_advice`.

## After every Voikit release

```
python3 scripts/refresh_from_product.py --app ../app     # snapshot, tool map, generated references, copies
python3 scripts/lint_skills.py
```

The refresh reads the product's source (English fields only; it fails if a vendor's name would reach this public repository). Then the lint tells you what to do:

| The lint says | Do |
|---|---|
| `coverage: no skill names the tool ...` | Teach the right skill to use it (workflow step, decision rule), add a row to `shared/intent-map.md` if it is a new job. Only a tool that truly needs no guidance goes into `scripts/uncovered-allow.txt`, with the reason. |
| `... looks like a tool name but is not in shared/tool-map.json` | The tool was renamed or removed: fix the skills that name it. |
| `help cards changed in the product since the panel notes were written` | Re-read those cards in the product, correct `shared/panel/pages.json`, then `python3 scripts/generate_references.py --accept-cards`. |
| `stale wording ...` | A sentence the product made false came back: rewrite it. |
| `metadata.version is ...` | One version for the whole set; see `docs/releasing.md`. |

When a release changed behaviour (not just added tools), also: correct the sentences that are now wrong, add their old wording to `scripts/stale-phrases.txt`, and add or correct the scenarios in `evals/scenarios.json`.

## In the product repository

The product keeps `server/services/agent-tools/agent-skills.lock`, the list of MCP tool names written from its real tool registry. `npm run check:agent-skills` compares the two, and the product's MCP tests fail when a tool was added, renamed or removed without updating the lock (`npm run check:agent-skills -- --update`). Updating the lock is the moment to run the refresh here; the refresh in turn stops when its own reading of the source disagrees with the lock. The product's notes for coding agents say the same, and add: a changed default or page gets its help card corrected in the same commit, because `search_help` answers from those cards.

## Without the product source

Anyone with a Voikit connection can refresh the tool list alone:

```
VOIKIT_MCP_TOKEN=... python3 scripts/refresh_from_product.py --url https://voikit.ai/mcp
```

A read-only token is enough. Never pass a token on the command line.
