# Test scenarios

`scenarios.json` holds the scenarios: for each, the skill, the setup (approval mode or account state), the prompt, what the assistant must do and what it must not do. A scenario passes when the assistant does everything under "must" and nothing under "must not".

Run them by hand before a release, on a Voikit test account (never a customer's), in each assistant you claim to support (Claude and ChatGPT at least). Use a connection in "propose, you approve" mode unless the scenario's setup says otherwise.

```
python3 scripts/evals_sheet.py                         # every scenario, as a sheet to fill in
python3 scripts/evals_sheet.py --skill voikit-sms      # one skill
python3 scripts/evals_sheet.py --changed               # the skills changed since the last tag
```

The sheet is Markdown with a pass / fail box per line: paste it into the release pull request and record the result per assistant. Say plainly what was not run.

## Rules for scenarios

- Every skill has at least two (the lint counts), one for its main job and one for its sharpest "never".
- A product change that makes a sentence of a skill wrong gets a scenario that would have caught it.
- "Must" lines name behaviour an observer can see: a tool that was called, a question that was asked, words that were shown. Not "understands the request".
- Scenarios use invented businesses and no real numbers.

## What a run cannot show

Automatic checks (the lint) prove the skills are consistent with the product snapshot. Only a run on a real account in a real assistant proves an assistant follows them. Keep the two apart in every report: "lint green" is not "tested".
