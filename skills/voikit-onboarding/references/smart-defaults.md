<!-- Generated from shared/generated/smart-defaults.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Smart defaults: what Voikit fits to a kind of business

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

Voikit lays the panel out from the business profile. `settings_smart_defaults_get` returns, for THIS account, each setting below with its current value, the recommended value, why, and its state (applied, offered, the owner's own, manual). Start every configuration job from that answer; this list only tells you what to expect in it. A setting the owner chose is never overwritten.

| Setting | Area | How it is applied | Where it lives |
|---|---|---|---|
| Time zone | account | by itself | `/app/settings` |
| CRM stages & task types | crm | by itself | `/app/crm?tab=settings` |
| Automated call hours | crm | by itself | `/app/crm?tab=settings` |
| Daily AI call cap | crm | by itself | `/app/crm?tab=settings` |
| Retries when the customer does not answer | crm | by itself | `/app/crm?tab=settings` |
| Gap between two AI calls to one person | crm | by itself | `/app/crm?tab=settings` |
| Move tasks on after a call | crm | by itself | `/app/crm?tab=settings` |
| Tools in follow-up calls | crm | by itself | `/app/crm?tab=settings` |
| Duplicate task matching | crm | by itself | `/app/crm?tab=settings` |
| Open tasks per customer | crm | by itself | `/app/crm?tab=settings` |
| How far the AI goes in CRM | crm | by itself | `/app/crm?tab=settings` |
| Follow-up operators | agents | offered; the owner accepts | `/app/agents?tab=templates` |
| Conversation routing | inbox | by itself | `/app/conversations?view=settings` |
| First reply target | inbox | by itself | `/app/conversations?view=settings` |
| AI takes back left conversations | inbox | by itself | `/app/conversations?view=settings` |
| Lead analysis | leads | by itself | `/app/conversations?view=leads` |
| Qualified lead score | leads | by itself | `/app/conversations?view=leads` |
| Reminder when a lead goes quiet | leads | by itself | `/app/conversations?view=leads` |
| Lead unresponsive after | leads | by itself | `/app/conversations?view=leads` |
| AI call to a quiet lead | leads | offered; the owner accepts | `/app/conversations?view=leads` |
| Ask for a number before Instagram's window closes | leads | offered; the owner accepts | `/app/conversations?view=leads` |
| Thank-you when a customer leaves a number | leads | offered; the owner accepts | `/app/conversations?view=leads` |
| Chat tone | channels | by itself | `/app/tools/widgets` |
| Answer strictness | channels | by itself | `/app/tools/widgets` |
| Hand-over to a person | channels | by itself | `/app/tools/widgets` |
| Booking in chat | channels | by itself | `/app/tools/widgets` |
| Call recording | callcenter | by itself | `/app/callcenter/settings` |
| Same colleague for returning callers | callcenter | by itself | `/app/callcenter/settings` |
| Short survey after calls | callcenter | offered; the owner accepts | `/app/callcenter/settings` |
| Booking hours | appointments | by itself | `/app/flows/appointments` |
| Buffer between appointments | appointments | by itself | `/app/flows/appointments` |
| Team departments | team | by itself | `/app/team` |
| Conversation style | charter | by itself | `/app/knowledge-base?tab=rules` |
| Decisions (prices, discounts, refunds, bookings) | charter | by itself | `/app/knowledge-base?tab=rules` |
| Must-have rules for your field | charter | by itself | `/app/knowledge-base?tab=rules` |
| Main offerings | charter | by itself | `/app/knowledge-base?tab=rules&section=scope` |
| Knowledge folders | knowledge | by itself | `/app/knowledge-base` |
| Two-step sign-in for the owner | security | offered; the owner accepts | `/app/settings?tab=security` |
