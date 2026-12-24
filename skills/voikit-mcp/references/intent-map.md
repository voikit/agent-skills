<!-- Generated from shared/intent-map.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# From what the person says to the job

People describe a wish, not a feature. Use this map to turn their words into one job, pick the guide, and know what to read first. When a sentence fits two rows, ask one question that names both. When it fits none, call `search_help` with their words, then `feature_availability`.

| The person says something like | The job | Guide | Read first |
|---|---|---|---|
| "Set up Voikit for my business", "I just signed up", "configure everything", "go live" | Full setup in the proven order | `voikit-onboarding` | `account_overview`, `business_profile_get`, `settings_smart_defaults_get` |
| "Connect my account", "why is it pending", "undo that", "it refuses everything" | The connection and the life of a change | `voikit-mcp` | `capabilities`, `list_changes` |
| "Make me a receptionist / sales / support / follow-up agent" | A new operator from a template | `voikit-ai-agents` | `agents_list`, `agents_list_templates` |
| "Change the greeting", "it should say ...", "add a rule", "change the voice", "it talks too much" | Tune one operator | `voikit-ai-agents` | `agents_get` |
| "Connect callers to me / to sales / to whoever handles it", "it hangs up instead of transferring" | Transfer to a person | `voikit-ai-agents` | `agents_get`, `callcenter_list_colleagues` |
| "It gives a wrong price", "it does not know our address", "add my FAQ / products / website" | Facts the operators answer from | `voikit-knowledge-base` | `knowledge_test_answer`, `knowledge_list` |
| "Here are recordings of our old calls", "learn from my voice notes" | Learning from audio | `voikit-knowledge-base` | `audio_intake_status` |
| "Connect my store", "order status on the phone" | Store or site connector | `voikit-knowledge-base` | `knowledge_connectors` |
| "It must never ...", "always tell them ...", "our return policy is ...", "be more formal", "it may give up to 10 percent off", "we do not do repairs" | Rules, policies, tone, decision rights, scope | `voikit-business-memory` | `memory_get` |
| "Here is everything about my business" (a long text) | File the owner's words where each piece belongs | `voikit-business-memory` | `business_intake` with a dry run |
| "We are open ...", "add a holiday", "who answers first", "after hours", "ring my team first", "a queue", "voicemail", "stop recording calls" | Call routing | `voikit-call-center` | `callcenter_get_config`, `numbers_list` |
| "Connect our office phone system / PBX", "we have desk phones", "keep our own line" | The business's own phone system on a trunk | `voikit-phone-systems` | `phone_system_options`, `phone_systems_list` |
| "Every caller shows up as the same person / the same number", "we divert our line to you" | A diverted (shared) line | `voikit-phone-systems` | `numbers_shared_lines`, `calls_list` |
| "The summary should include the address / order number", "put the caller's city into the CRM", "summaries are too long" | How calls are summarised | `voikit-call-summaries` | `agents_get_summary_profile`, `crm_field_catalog` |
| "What is open / overdue", "create a task", "who handles this", "give this to Sara", "nobody took it", "schedule an AI call", "follow up missed calls" | Tasks and follow-ups | `voikit-crm-followups` | `crm_list_pipelines`, `crm_list_tasks` |
| "Find customers who ...", "tag them", "add a field", "do not call this person", "put them on the follow-up sequence", "how are sales going" | Contacts, segments, sequences, sales | `voikit-crm-contacts` | `crm_field_catalog`, `crm_search_contacts` |
| "Text the customer", "send a confirmation SMS after the call", "SMS templates", "why did the SMS not go" | SMS | `voikit-sms` | `sms_library_list`, `sms_list` |
| "Answer this chat", "who is waiting", "take over from the AI" | The inbox | `voikit-conversations` | `conversations_list` |
| "When someone comments PRICE send them ...", "Instagram leads", "send the catalogue" | Instagram automation | `voikit-instagram-automation` | `automations_list`, `leads_list` |
| "Ask these questions in this order", "register complaints with a tracking code", "a survey", "a form" | Flows and forms | `voikit-flows-forms` | `flows_node_types`, `flows_templates` |
| "Book / cancel an appointment", "let the operator take bookings" | Appointments | `voikit-appointments` | `appointments_list` |
| "Call this list", "why will my campaign not start", "pause the calls" | Outbound campaigns | `voikit-campaigns` | `campaigns_list`, `campaigns_how_to_start` |
| "Is it ready?", "test my operator", "how good is it" | Testing | `voikit-qa-testing` | `agents_autotest_plan`, `diagnose` |
| "How did last week go", "what should I fix" | A review | `voikit-reviews` | `reports_summary` |
| "Which plan do I need", "how much credit is left", "why is this locked", "what did I pay" | Plan and credits | `voikit-billing-plans` | `billing_plan_advice`, `billing_get_balance` |
| "Calls are not answered", "it is broken", "how do I ...", "open a ticket" | Troubleshooting and support | `voikit-support` | `diagnose` |
| "What would you set up for a clinic / shop / restaurant" | A ready layout | `voikit-industry-playbooks` | `settings_smart_defaults_get` |
| "Deploy this customer for us" (Voikit's team or a partner) | Done-for-you deployment | `voikit-premium-onboarding` | `account_overview`, `list_changes` |

## Words owners use, and what they mean in Voikit

| They say | They mean |
|---|---|
| bot, agent, assistant, receptionist, secretary, robot | an AI operator |
| IVR, menu, "press 1" | a phone menu (panel-only to build) |
| routing, call path, "where calls go" | the hours table, its destinations, and where the number points |
| extension, internal number, desk phone | a colleague's phone in the call center, or a phone behind their own phone system |
| PBX, switchboard, office phone system, trunk | the business's own phone system |
| forward, divert | a diverted line (callers arrive with the line's number) |
| FAQ, knowledge, training, "teach it" | the knowledge base (facts) or the charter (rules): ask which if unclear |
| prompt, instructions, script | the operator's prompt and rules; a fixed script is a flow |
| lead, deal, ticket, case, request | a CRM task (the kind is its task type) |
| pipeline, board, kanban, funnel | a CRM process with stages |
| blacklist, "do not call" | the contact's do-not-call switch |
| campaign, blast, bulk call | an outbound campaign (reviewed before it runs) |
| credit, balance, minutes, charge | account credit; the unit owners see is credit |
