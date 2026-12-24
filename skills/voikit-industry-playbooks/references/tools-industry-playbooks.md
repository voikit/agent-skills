<!-- Generated from shared/generated/tools-industry-playbooks.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-industry-playbooks`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: Account settings.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `feature_availability` | What Voikit can do about a topic and whether THIS account can use it (plan / platform), plus where it is in the panel. Call it before saying something is or is not possible. | read | reads only |
| `settings_smart_defaults_get` | How this account's panel is laid out for its business: the business profile Voikit built (field of work - and whether the site/pages corrected the sign-up choice -, individual/company, team, hours, booking, prices policy, style), how much of the panel is fitted (coverage), and ... | read | reads only |
| `settings_business_profile_set` | Corrects one part of the business profile the smart defaults are built on, as the owner said it: industry (a category key from settings_smart_defaults_get / sign-up list. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
