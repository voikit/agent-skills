<!-- Generated from shared/generated/tools-campaigns.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-campaigns`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: Billing (read only), Campaigns.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `billing_get_balance` | The account's credit balance and current plan (name, what it includes for agents). Read only; buying credit or changing the plan is done by the owner in the panel. | read | reads only |
| `campaigns_get` | One campaign with its script / goal and counts. | read | reads only |
| `campaigns_how_to_start` | Agents cannot start or send campaigns: every campaign is sent for Voikit's approval from the panel (with the owner's one-time code, once per version) and runs after it. Call this to get the campaign's stage, what is still missing and the exact next step to tell the owner. | read | reads only |
| `campaigns_list` | The account's outbound call campaigns with status and counts. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `campaigns_pause` | Pause a running campaign at once (a risk reducer: applied immediately in every mode; the owner can resume it from the panel or by reverting). | write, low risk | applies at once in every mode that can write (it makes things safer) |
| `campaigns_stop` | Stop a campaign for good (no more calls). A risk reducer, applied at once; cannot be undone - a new campaign would have to be made. | write, medium risk | applies at once in every mode that can write (it makes things safer) |
