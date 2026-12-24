---
name: voikit-qa-testing
description: >-
  Test a Voikit setup before and after go-live: configuration checks, answer
  tests, the automatic operator test (simulated customers, an independent
  judge, a score and one-click fixes), a script of real test calls for a
  person, and a scored go-live checklist with a plain verdict. Use when
  someone says "test my operator", "is my account ready to go live", "how
  good is it", "run the automatic test", "apply the suggested fixes", "check
  everything before we connect the number", "it failed the test, what now",
  in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected; read access is enough for most checks (see voikit-mcp).
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit QA and go-live testing

Nothing goes live untested. Testing has three layers, cheapest first: what the configuration shows, what the automatic operator test finds, and what a person hears on real calls. You run the first two; a person places the calls; you score the result and say plainly whether it is ready.

Read `references/operating-rules.md` first. The checklist is `assets/golive-checklist.md`. Tools: `references/tools-qa-testing.md`.

## Use it when / hand off when

- Use it at the end of any setup, after any change to greetings, rules, routing or knowledge, and whenever the owner asks "how good is my operator".
- When a test fails, the fix belongs to that area's skill; come back and retest only what failed.

## Before you start

1. `capabilities`, `account_overview`.
2. Know what was agreed: the answering mode, the greeting, the hard rules, the hand-over cases (`memory_get`, `agents_get`, `callcenter_get_config`).

## Workflow

### 1. Configuration checks (you)

Lines P1 to P9 of the checklist, each with its read tool. `diagnose` and `callcenter_get_status` must come back clean.

### 2. Answer tests (you)

The twenty questions customers ask most (from `business_profile_get`, the Q&A list and the owner). `knowledge_test_answer` on each; pass means correct, short and from the right source. Each test counts as one AI chat message: run the list once, fix, retest the failures only.

### 3. The automatic operator test (you, with the owner's yes)

A simulated customer plays scenarios that fit the operator's job (a haggler, an angry caller, someone off-topic, someone who wants a person ...), an independent judge scores each conversation, and fixes are suggested.

1. `agents_autotest_plan` for the operator: its kind, the scenarios, the cost in credit, the credit available, how many runs are left today, and whether something blocks a start (one already running, the daily limit, not enough credit).
2. Tell the owner what it will cost and what it tests. It spends credit: get a yes.
3. `agents_autotest_run`. It runs in the background for a few minutes. Do other work; do not start a second one.
4. `agents_autotest_result`: the score out of 100 and its change from the last test, scores by skill, each scenario (passed or not, serious mistakes), and the suggested fixes.
5. Walk the owner through the failed scenarios, most serious first: what the customer said, what the operator did, what it should have done.
6. Fixes: each has a title, the problem and sometimes a question because a fact is missing ("what is your return window?"). Ask the owner that question; never answer it yourself. `agents_autotest_apply` publishes the chosen fixes; the change shows the exact edit to the instructions or settings.
7. Run it again and compare. Stop when the serious mistakes are gone; do not chase the last points.

### 4. Flows and rules (you)

`flows_validate` for each active flow; `automations_test` with sample comments if Instagram rules exist.

### 5. Real calls (a person)

The automatic test checks what the operator says. It cannot check the phone path: the number, the hours, a real transfer, the voice. Write the calls in the owner's language, one persona per call, each with: who is calling, what they say first, what they push on, and the pass condition. Cover at least:

- the greeting, and a frequent question asked colloquially
- "let me talk to a person" in hours, with the colleague answering
- the same with the colleague not answering (the operator must come back)
- a call after hours, and one on a holiday if it can be simulated
- a booking, order or request, start to finish, and what lands in the CRM
- anything the automatic test flagged, once more by voice
- for a diverted line or the business's own phone system: a call from a mobile through that line

How to place them: the Test button on the operator (talk in the browser, by mobile, or by text) for the operator alone; a real phone to the real number for the whole path. The phone must not be registered as a colleague or as the transfer number: a call from the transfer number itself cannot be transferred. Plan at least five real calls when the automatic test passed, ten when it could not be run.

### 6. Read the results

After the calls, `calls_list` and the CRM (`crm_list_tasks`): were the calls recorded, summarised with the agreed fields, and turned into tasks with the right follow-up operator.

### 7. Score and fix list

Record every line as pass, fail or not applicable. With code execution: `python3 scripts/scorecard.py results.json`. Otherwise count by hand: go-live needs every "must" line passing and at least 90 percent of the applicable lines. For each failure: what happened, what should happen, where the fix is, who does it. Retest those lines only.

## Decision rules

- A failed hard-rule test blocks go-live, whatever the overall score, in the automatic test and on real calls alike.
- A transfer that ends in a goodbye instead of a real hand-over is a failure, even if the operator was polite.
- "Mostly right" is a fail for prices, hours, addresses and policies.
- The automatic test does not replace real calls, and real calls do not replace it: the first finds wording and rule mistakes cheaply, the second proves the phone path.
- A suggested fix is a proposal. Apply the ones the owner chose; a fix that needs a fact waits for the owner's answer.
- A score is comparable only between runs of the same operator and the same scenarios. Report the change, not a grade.
- You cannot place phone calls. Never report a call test as passed without the person's result.
- Test changes go through the same approval path as any change; testing is not a reason to widen the approval mode.

## Show the owner

1. The verdict in one line: ready / ready after these fixes / not ready.
2. The automatic test: score, change, the failed scenarios in one line each, fixes applied and fixes waiting for an answer.
3. The checklist with pass or fail per line, and the fix list.
4. What was not tested and why.

## Never

- Start an automatic test without telling the owner it spends credit.
- Mark a line passed because the configuration "looks right".
- Connect the phone number or announce go-live while a "must" line fails.
- Use real customers' numbers for test calls.

## If something goes wrong

- The automatic test cannot start -> the plan says why (already running, today's limit, credit, not available for this operator).
- The test call does not reach the operator -> `numbers_list` (where would a call go right now), `diagnose`.
- The transfer test fails -> the caller's phone is the transfer number itself, or the colleague's mobile is unverified, or it is outside the transfer hours.
- The answer is right in the answer test and wrong on the phone -> that operator's knowledge selection (`voikit-ai-agents`).
- More symptoms -> `references/troubleshooting.md`.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `assets/golive-checklist.md` - the checklist
- `references/tools-qa-testing.md` - the tools of this guide
- `references/troubleshooting.md` - symptom, read, cause, fix
- `scripts/scorecard.py` - optional scoring of the checklist
