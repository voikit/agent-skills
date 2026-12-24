<!-- Generated from shared/generated/tools-premium-scenario-design.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-premium-scenario-design`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Account settings.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `account_overview` | What the account has: AI operators, users / extensions (status, unverified mobiles), and how many queues, ring groups, phone menus, business-hours rules and voicemail boxes. | read | reads only |
| `agents_list_templates` | Voikit's ready agent templates (Persian first, own voice engine): slug, purpose, direction (inbound/outbound), what it does, the setup questions to ask the owner, which of this account's CRM task types it follows up and whether they already have an agent, and the agents already ... | read | reads only |
| `feature_availability` | What Voikit can do about a topic and whether THIS account can use it (plan / platform), plus where it is in the panel. Call it before saying something is or is not possible. | read | reads only |
| `settings_smart_defaults_get` | How this account's panel is laid out for its business: the business profile Voikit built (field of work - and whether the site/pages corrected the sign-up choice -, individual/company, team, hours, booking, prices policy, style), how much of the panel is fitted (coverage), and ... | read | reads only |
