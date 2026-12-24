<!-- Generated from shared/generated/setup-scenarios.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Setup scenarios

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

The ready designs Voikit's own setup offers. Each is one of the six answering modes plus defaults for a kind of business. Use them as the starting layout of a proposal; what a design needs must be confirmed with `feature_availability` for this account.

| Scenario | What happens | Answering mode | Needs |
|---|---|---|---|
| AI receptionist for a one-person business | The AI answers all calls; only important matters reach your mobile. | 1. AI operator only | - |
| Your receptionist first, AI as backup | The receptionist rings 20 s; the AI answers when they can't. | 3. Team first, AI operator as backup | ringGroups |
| AI front desk for a multi-doctor clinic | The AI takes booking requests per doctor, answers FAQs and escalates urgent cases. | 2. AI operator first, transfer when needed | appointments |
| Order support for a shop | The AI answers shipping, price and returns questions and logs order follow-ups. | 2. AI operator first, transfer when needed | - |
| Phone menu with a queue per department | Short menu and a queue per department; the AI helps when the wait is long. | 4. Phone menu | ivr, queues |
| Smart reception without a menu | The AI greets, understands, and connects the right department. | 5. Smart reception | smartTransfer |
| Your team first, AI for unanswered calls | All colleagues ring; the AI answers after 25 s. | 3. Team first, AI operator as backup | ringGroups |
| AI for nights and holidays only | In hours calls go to your people; outside hours the AI. | 6. After hours only | ringGroups |
| Reservations and answers for a restaurant | The AI answers menu, hours and delivery and takes table requests. | 2. AI operator first, transfer when needed | - |
| Service requests and dispatch | The AI checks the area, logs the request and escalates emergencies. | 2. AI operator first, transfer when needed | - |
| Lead qualification for real estate | The AI asks area, budget and type and routes serious leads to the right agent. | 2. AI operator first, transfer when needed | - |
| Course info and counselling bookings | The AI answers course questions and books counselling. | 2. AI operator first, transfer when needed | - |
| Requests and response promise for B2B | The AI logs requests, states the response time and connects account managers in hours. | 2. AI operator first, transfer when needed | - |
| Information line | The AI only informs; it takes messages for everything else. | 1. AI operator only | - |
