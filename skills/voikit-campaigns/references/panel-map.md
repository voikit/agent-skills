<!-- Generated from shared/generated/panel-map.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# The Voikit panel, page by page

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

Use it to tell the owner where something is, and to know what only the panel can do. Paths are the same in every language; the page names here are the English ones. For the name in the owner's own language call `search_help`, and say that name. Sections a plan does not include show a lock and the plan that opens them; `feature_availability` tells you which.

| Page | Path | What the owner does there | Only here (no tool does it) |
|---|---|---|---|
| Setup assistant | `/app/setup` | The built-in setup assistant: continue the first setup, test the operator, choose a plan and a number. | The first phone setup of a new account; paying for the plan and the number. |
| Dashboard | `/app/dashboard` | Today at a glance: calls, what waits for the owner, the getting-started card. | - |
| Operators | `/app/agents` | AI operators: create from a template, edit, voice and instructions, the Test button (talk in the browser, by mobile, or by text) and the automatic test with scores and one-click fixes. | Talking to the operator yourself (browser or phone test); recording an audio greeting. |
| My business (knowledge) | `/app/knowledge-base` | My business: everything the assistants know and obey - the knowledge bank (files, questions and answers, products, website), the business profile, rules and style, automatic settings. | Uploading files (PDF, Word, Excel, images). |
| Connect a site or store | `/app/knowledge-base?connect=wordpress` | Connect a website or store: download the plugin and enter the connection code on the owner's own site. | Installing the plugin and entering the code. |
| Connect a Digilara store | `/app/knowledge-base?connect=digilara` | Connect a Digilara store with the code shown in the store's own panel; store events then reach the CRM. | Entering the code. |
| Developers | `/app/developers` | Developer start: SDK quick start, code samples, the API reference. | API keys. |
| Rules & style (My business) | `/app/knowledge-base?tab=rules` | Rules and style: musts and nevers, how the business talks, policies, what assistants may decide, and improvement proposals from feedback. | - |
| Business profile (My business) | `/app/knowledge-base?tab=business` | Business profile: field of work (one-click correction), individual or company, team, hours, booking, prices, tone; the pages and site that were read; what the built-in assistant learned in conversations. | - |
| Learning from audio (My business) | `/app/knowledge-base?tab=audio` | Learning from audio: upload voice notes or recorded calls (single, several, or a zip), or pick the account's own calls; get a call map and proposals (rules, questions and answers, operator improvements, new operators and flows), each with its audio evidence. | Uploading audio, starting a batch, approving or rejecting each finding. |
| Automatic settings (My business) | `/app/knowledge-base?tab=setup` | Automatic settings: what Voikit fitted to this kind of business, offers waiting for a yes, and undo. | - |
| Numbers | `/app/phone-numbers` | Numbers: buy a number, connect the business's own phone system or line, renew, see diverted lines. | Buying or renewing a number, the line-activation steps (documents, contract, signature), opening an address lock or issuing a new trunk password. |
| Calls | `/app/calls` | Calls: the list, recordings, AI summaries, the transcript, who the caller was. | Listening to a recording. |
| Plan & credits | `/app/billing` | Plan and credits: the suggested plan, buying a plan or credits (also a size of your own), discount code, invoices. | Every purchase, discount codes, invoice details. |
| Users & extensions | `/app/callcenter/users` | Users and extensions: colleagues, their mobiles and SMS verification, roles and job descriptions, devices. | Adding a colleague as a phone user, verifying a mobile (an unverified mobile does not ring). |
| Queues | `/app/callcenter/queues` | Queues: callers wait in line for the next free colleague. | - |
| Ring groups | `/app/callcenter/ring-groups` | Ring groups: several colleagues ring together or in turn. | - |
| IVR menus | `/app/callcenter/ivr` | Phone menus (press 1 for sales ...). | Building or editing a phone menu. |
| Time conditions | `/app/callcenter/time` | Business hours: where calls go in hours, after hours and on holidays. | Creating the first hours table. |
| Voicemail | `/app/callcenter/voicemail` | Voicemail boxes and SMS notices of new messages. | Creating a voicemail box, recording audio. |
| Inbound routes | `/app/callcenter/routes` | Where each number's calls go. | - |
| Call center settings | `/app/callcenter/settings` | Call-center settings: call recording (on by default, per direction), the recording notice, retention, the after-call survey, hold music. | Retention time, survey, per-user and per-line recording exceptions. |
| Reports | `/app/callcenter/reports` | Call-center reports. | - |
| Appointments | `/app/flows/appointments` | Appointments booked by operators, the widget and the team. | Booking settings: working hours for bookings, slot length. |
| Campaigns | `/app/campaigns` | Outbound campaigns: three-step creation, the readiness list, one stage and one next step per campaign, results. | Creating a campaign, importing contacts, sending it for Voikit's approval (the owner's code, once per version), running it. |
| SMS | `/app/sms` | SMS: sent messages, the account's templates, Voikit's ready-made template library and packs, the SMS signature, business details used in templates. | Asking for the SMS signature, connecting the business's own SMS panel. |
| Settings | `/app/settings` | Account settings: profile and security. | Two-step verification, password. |
| Call center | `/app/callcenter` | Call center home: colleagues, queues, ring groups, phone menus, voicemail. | - |
| Flows | `/app/flows` | Flows: step-by-step conversations built by drag and drop, where each flow is used and how it ran, the live test. | The live flow test. |
| AI agents (MCP) | `/app/tools/ai-agents` | AI agents (MCP): connect outside AI apps, approve their changes, see usage and what each one changed, pause or cut access, give or take back full trust. | Everything about what a connection may do: role, sections, approval mode, full trust, limits, expiry; restoring a safe point; reverting someone else's change. |
| Conversations | `/app/conversations` | The inbox for the website widget and the messaging channels. | - |
| Channels | `/app/conversations?view=channels` | Connect messaging channels. | Connecting or disconnecting a channel; the website widget's settings. |
| Instagram leads | `/app/conversations?view=leads` | Instagram leads with the assistant's score, their CRM task and follow-up. | - |
| Customers | `/app/crm` | CRM, right under Home in the main menu: contacts, tasks and stages, passing a task to a colleague or an AI operator, follow-ups, group SMS, automation, quotes and the sales report. | - |
| CRM contacts | `/app/crm?tab=contacts` | CRM contacts: status, tags, own fields, segments, spreadsheet import and export. | Import and export, creating a custom field, saving a segment, merging duplicates. |
| CRM automation | `/app/crm?tab=automation` | CRM automation: "when ... if ... do this" rules and multi-day follow-up sequences. | Creating or changing a rule or a sequence. |
| CRM SMS | `/app/crm?tab=messaging` | CRM SMS: group sends, quiet hours, sending caps, opt-out words, SMS panels. | Group sends, quiet hours, caps, opt-out words. |
| CRM settings | `/app/crm?tab=settings` | CRM settings: stages, fields, wording for the kind of business, close reasons, AI-call attempts and gaps, connections to other systems. | Stages and fields, close reasons, attempts and gaps of AI follow-up calls. |
| Team bot | `/app/crm?tab=settings&section=teambot` | Team bot: the business's own messenger bot - unowned tasks posted to the team group with a take-it button, status buttons in private, reminders, the nightly team summary and the owner's daily report. | Connecting the bot (pasting its token), approving who joins, message times. |
| Tools | `/app/tools` | Tools: forms, booking, the website widget, connections and webhooks, AI agents, integrations. | Webhooks and outside connections. |
