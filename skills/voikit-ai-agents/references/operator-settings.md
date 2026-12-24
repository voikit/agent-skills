<!-- Generated from shared/generated/operator-settings.md by scripts/sync_shared.py. Edit the source, not this copy. -->

# Operator settings

Generated from Voikit 5.7.0 on 2026-12-24. Do not edit: run `python3 scripts/generate_references.py`.

Every setting of an AI operator that `agents_update` can change, with what it means. Read `agents_get` first: it lists which of these the kind of operator supports. Pass only what changes. Voice and model ids come from `agents_list_voices` and `agents_list_models`; never name the engine or vendor behind a voice.

| Setting | Kind | Meaning |
|---|---|---|
| name | text | The operator's name, as callers hear it. |
| description | text | A note for the team; callers never hear it. |
| systemPrompt | text | The full instructions the operator follows on every call |
| firstMessage | text | The first sentence callers hear |
| language | text | BCP-47-ish code: fa, en, ar, tr... |
| llmModel | text | A model id from agents_list_models |
| temperature | number | How freely it words answers. Leave it unless the owner complains of stiff or loose answers. |
| maxTokens | number | The longest single answer. Phone answers should stay short. |
| voiceCatalogId | text | A voice from agents_list_voices |
| interruptible | yes/no | Callers may talk over the operator |
| silenceTimeoutMs | number | How long it waits in silence before it speaks again. |
| maxDurationSeconds | number | The longest call. Time with a colleague after a transfer does not count. |
| endCallOnSilence | yes/no | Hang up when the caller stays silent. |
| businessRules | list | Short rules it always follows (replaces the list) |
| knowledgeBaseIds | list | Knowledge items it answers from (replaces the list; ids from agents_list_knowledge) |
| enableMemory | yes/no | Remember returning callers |
| memoryRetentionDays | number | How long it remembers a returning caller. |
| detectLanguageEnabled | yes/no | Answer in the caller's language when it differs from the operator's. |
| appointmentBookingEnabled | yes/no | The operator may book into the account's calendar. |
| endConversationEnabled | yes/no | The operator may end the call itself once the caller is done. |
| transferEnabled | yes/no | The operator may connect callers to a person. |
| transferPhoneNumber | text | Where callers are connected (null = none) |
| transferMode | choice | leave = hand the call over; monitor = stay on the line and take it back if the colleague hangs up |
| callEnvironment | choice | Where callers usually are: quiet (an office), normal, noisy (a shop, workshop, street). Noisy keeps other voices near the caller out more strictly and checks every turn was said to the operator |
| transferHours | choice | When callers may be connected to a colleague: always, or only within the business's working hours (the booking settings, in the business's time zone) Choices: always, business_hours. |
| transferOutOfHours | choice | Outside those hours: take_message = the operator records a message for colleagues (a CRM task); tell = it only says nobody is available |
| transferTimeoutSeconds | number | How long a colleague's phone rings before the operator comes back. |
| transferMessage | text | The sentence said before connecting. |
| transferHoldSound | choice | What the caller hears while a colleague's phone rings: ringback = a ringing tone, music = hold music, music_message = hold music with "still connecting you" about every 20 seconds |
| transferHoldMusicId | text | With hold music: the id of a track of the platform's hold-music library; null = the library's default track |
| transferResumeOnAgentHangup | yes/no | The operator comes back to the caller when the colleague hangs up. |
| messagingSmsEnabled | yes/no | Send an SMS after the call. |
| messagingSmsTemplate | text | The text of that SMS. A text with a link or number waits for the owner below full trust. |
| messagingEmailEnabled | yes/no | Send an e-mail after the call. |
| messagingEmailTemplate | text | The text of that e-mail. |
| messagingWhatsappEnabled | yes/no | Send a WhatsApp message after the call. |
| messagingWhatsappTemplate | text | The text of that message. |
| flowId | text | The flow this operator runs (null = free conversation from the prompt) |
| isActive | yes/no | On or off. Prefer the on/off tool: it refuses while a route still points at the operator. |
