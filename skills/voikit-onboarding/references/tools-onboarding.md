<!-- Generated from shared/generated/tools-onboarding.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-onboarding`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: AI operators, Account settings, Billing (read only), Call center, Knowledge base.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `account_overview` | What the account has: AI operators, users / extensions (status, unverified mobiles), and how many queues, ring groups, phone menus, business-hours rules and voicemail boxes. | read | reads only |
| `agents_list_templates` | Voikit's ready agent templates (Persian first, own voice engine): slug, purpose, direction (inbound/outbound), what it does, the setup questions to ask the owner, which of this account's CRM task types it follows up and whether they already have an agent, and the agents already ... | read | reads only |
| `billing_get_balance` | The account's credit balance and current plan (name, what it includes for agents). Read only; buying credit or changing the plan is done by the owner in the panel. | read | reads only |
| `billing_plan_advice` | The one plan Voikit suggests for this account, with why: from its real use in the last 30 days, its setup answers and what it already uses (team, numbers, agents...). The same answer as the billing page and Ava's cards. | read | reads only |
| `business_profile_get` | What Voikit learned about THIS business from its website, social pages, files and setup: offerings with prices and popularity, current offers, customers' frequent questions, tone, audience, opening hours. Facts only. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `diagnose` | Run the checklist of what usually stops calls from being answered on THIS account: phone-system problems and publishing, numbers without a destination or switched off, queues nobody can answer, colleagues' unverified mobiles, many unanswered calls this week. | read | reads only |
| `feature_availability` | What Voikit can do about a topic and whether THIS account can use it (plan / platform), plus where it is in the panel. Call it before saying something is or is not possible. | read | reads only |
| `memory_get` | The business charter every assistant of this account follows with customers, before its own prompt and the knowledge: scope (what we do / don't), rules (must / never, hard / soft, per channel, with ids), style, policies, commitments, decision rights (discounts, refunds, prices ... | read | reads only |
| `numbers_list` | The account's phone numbers: where each one sends calls and, for numbers with business hours, where a call would go right now and why. | read | reads only |
| `settings_get` | The account's profile: company name, contact name, time zone, UI language. | read | reads only |
| `settings_smart_defaults_get` | How this account's panel is laid out for its business: the business profile Voikit built (field of work - and whether the site/pages corrected the sign-up choice -, individual/company, team, hours, booking, prices policy, style), how much of the panel is fitted (coverage), and ... | read | reads only |
| `business_intake` | Give the owner's own words about the business (musts and nevers, terms like payment / shipping / warranty / hours, how to talk to customers, discounts and prices, common questions with answers, what the company does). | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `numbers_set_route` | Where every call to one of the account's phone numbers goes (an extension such as an operator, queue, ring group or hours table; a phone; or hang up). High risk: a mistake loses calls - always confirmed by the owner. | write, high risk | waits for the owner in every mode below full trust |
| `settings_business_profile_set` | Corrects one part of the business profile the smart defaults are built on, as the owner said it: industry (a category key from settings_smart_defaults_get / sign-up list. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `settings_smart_defaults_apply` | Applies recommended settings for this business (keys from settings_smart_defaults_get; empty = everything offered). adopt=true also lets Voikit keep the panel fitted automatically from now on (for accounts created before smart defaults). | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `settings_update_profile` | Change the company name, contact name, IANA time zone or UI language (fa / en). Pass only what changes. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `save_safe_point` | Save the current settings as a named safe point (changes nothing). Do it before a big reorganisation the owner may want to undo. | control | no approval needed; changes no settings |
