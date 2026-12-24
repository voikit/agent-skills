<!-- Generated from shared/generated/campaign-stages.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Campaign stages

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

Every campaign is in exactly one stage. `campaigns_get` and `campaigns_list` return it with the next step; `campaigns_how_to_start` adds what is still missing. Say the stage in the owner's words.

| Stage | What it means for the owner |
|---|---|
| draft | Complete the campaign and send it for Voikit's approval to run it. |
| in_review | Voikit's experts are reviewing it. We will let you know the result. |
| needs_changes | A few things must be fixed before it runs. Fix them and send it again. |
| rejected | This version was not approved. Make a corrected version or appeal once. |
| ready | Approved. Run it whenever you like. |
| scheduled | It starts on its own at the set time. |
| running | Calls are going out with safe, varying timing. |
| paused | The campaign is paused; continue whenever you like. |
| failed | The campaign stopped with an error. See why and try again. |
| finished | The campaign is over; see the report. |
