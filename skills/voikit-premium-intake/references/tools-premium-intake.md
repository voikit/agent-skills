<!-- Generated from shared/generated/tools-premium-intake.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Tools of `voikit-premium-intake`

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

What each tool this guide names is for, and what happens when you call it. The live tool description is the authority for arguments and formats: read it before the first call. A tool missing from your tool list is off for this connection (its section, the approval mode or the plan): say so, do not work around it.

Sections of the connection these tools belong to: Account settings, Knowledge base.

| Tool | What it is for | Kind | When you call it |
|---|---|---|---|
| `audio_intake_findings` | The findings of one audio batch (from audio_intake_status): business rules, policies, Q&A, operator improvements, new operators and flows, test scenarios - each with its credibility (owner / strong / candidate), how many calls support it, its evidence and its status. | read | reads only |
| `audio_intake_status` | Whether the account's plan has "..." (audio -> business memory, operators, flows), this month's allowance and price per audio hour, and the latest batches with their status (collecting, processing, paused, review, applied) and how many findings wait for the owner. | read | reads only |
| `business_profile_get` | What Voikit learned about THIS business from its website, social pages, files and setup: offerings with prices and popularity, current offers, customers' frequent questions, tone, audience, opening hours. Facts only. | read | reads only |
| `capabilities` | Call this first. Returns what THIS connection may do on the account: the tool groups that are on, the approval mode (readonly / propose / assisted / autonomous - what gets applied at once and what waits for the owner), the plan's ceilings and what is left today, the account's ... | read | reads only |
| `knowledge_list` | The account's knowledge items (texts, pages, files, sites, Q&A and product collections, live data sources) with the folder each one sits in, and the folder tree. Filter with folder_id ('root' = top level), type or q. | read | reads only |
| `memory_get` | The business charter every assistant of this account follows with customers, before its own prompt and the knowledge: scope (what we do / don't), rules (must / never, hard / soft, per channel, with ids), style, policies, commitments, decision rights (discounts, refunds, prices ... | read | reads only |
| `settings_smart_defaults_get` | How this account's panel is laid out for its business: the business profile Voikit built (field of work - and whether the site/pages corrected the sign-up choice -, individual/company, team, hours, booking, prices policy, style), how much of the panel is fitted (coverage), and ... | read | reads only |
| `business_intake` | Give the owner's own words about the business (musts and nevers, terms like payment / shipping / warranty / hours, how to talk to customers, discounts and prices, common questions with answers, what the company does). | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `knowledge_add_site` | Add a public website whose pages are read into the knowledge base (counts against the plan's monthly crawl quota). Reading runs in the background; check knowledge_list later. folder_id puts the site in a folder. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `memory_learn_fact` | Keeps one stable fact about the BUSINESS that the owner just stated (never about callers or people): team.count, team.departments, hours.weekly ({days:[0..6] 0=Saturday, start, end}), hours.pattern, answering.humansAnswer, offerings.booking, offerings.slotMinutes ... | write, low risk | applies at once in assisted mode and above; waits in propose mode |
| `settings_business_profile_set` | Corrects one part of the business profile the smart defaults are built on, as the owner said it: industry (a category key from settings_smart_defaults_get / sign-up list. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
| `settings_update_profile` | Change the company name, contact name, IANA time zone or UI language (fa / en). Pass only what changes. | write, medium risk | applies at once in autonomous mode and above; otherwise waits |
