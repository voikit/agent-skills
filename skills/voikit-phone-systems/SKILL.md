---
name: voikit-phone-systems
description: >-
  Bring a business's own telephony into Voikit: connect its office phone
  system (PBX) on a trunk so callers arrive with their real numbers, hand the
  technician the exact settings, check the result, let the AI operator ring
  the desk phones behind that phone system, and handle a diverted office line
  whose callers all look like one person. Use when someone says "connect our
  PBX / office phone system / switchboard", "we want to keep our own line",
  "we divert our line to Voikit", "every caller shows the same number or
  name", "transfer to extension 105", "the trunk does not register", "who
  really called", in any language.
license: Apache-2.0
compatibility: Needs the Voikit MCP server connected with the Call center section on (see voikit-mcp). The business's technician applies the settings on their phone system.
metadata:
  version: "0.2.0"
  tier: core
---

# Voikit and the business's own phone system

A business reaches Voikit by one of three roads. Know which one you are on before you change anything.

| Road | What it is | Callers arrive with | Set up by |
|---|---|---|---|
| A Voikit number | A number bought in the panel | their own number | The owner in the panel; then `voikit-call-center` routes it |
| Their phone system on a trunk | Their office phone system sends calls to Voikit, and Voikit can ring its desk phones | their own number (best) | This skill, with their technician |
| A diverted line | Their old line forwards every call to Voikit | the LINE's number, so all callers look like one person | This skill: register it as a shared line |

Read `references/operating-rules.md` first. What each tool does and when it applies: `references/tools-phone-systems.md`.

## Use it when / hand off when

- Use it for trunks, desk phones behind a phone system, and diverted lines.
- Hours, ring groups, queues, where a Voikit number goes -> `voikit-call-center`.
- Whom the AI operator connects callers to -> `voikit-ai-agents` (after the desk phones exist here).
- Buying a number, the line-activation documents, opening an address lock, a new trunk password -> the owner in the panel (`references/panel-only.md`).

## Before you start

1. `capabilities`, then `phone_systems_list` and `numbers_shared_lines`: what is already connected and in which state.
2. `phone_system_options`: what can answer a phone system's calls (numbers, operators, queues, menus, with ids) and whether connecting by a fixed address is on.
3. Ask the owner two things only: which phone system they have (its product name), and who looks after it. The settings are entered by that person, not by you and usually not by the owner.

## Workflow

### A. Connect the phone system (calls come in)

1. **Agree who answers.** Usually "like one of the account's numbers": calls then behave exactly like a call to that number (hours, menu, queue). Otherwise one destination: an operator, a queue, a ring group, the hours table. Take the choice from `phone_system_options`.
2. **Connect.** `phone_system_connect`. The default is a trunk that signs in with a username and a password Voikit creates; that fits almost every office. Connecting by a fixed public address (no password) is only for a site with a fixed address, needs a number on the account, and waits for Voikit support's approval before it works: say so before you choose it.
3. **Get the id.** `phone_systems_list` shows the new connection as waiting.
4. **Hand over the settings.** `phone_system_guide` returns everything the technician enters: server, port, username, the number to dial, step-by-step instructions and a ready settings text for their phone system, and how to keep the caller's number. The password is never given to an assistant: the guide carries a link to the connection's page, where the owner shows the password and copies it (or copies everything at once) for whoever looks after the phone system. If the guide says the server's name is not ready, nothing can connect yet: the owner contacts Voikit support.
5. **Test.** The technician applies the settings and someone calls the business's line from a mobile.
6. **Read the result.** `phone_systems_list` again: the state, the address it signed in from, the last call, and the verdict on the caller's number.
7. **Lock it** when the owner confirms the site has a fixed address: `phone_system_update` limits sign-in to the address it connected from. Opening the lock later is the owner's act in the panel.

| State | Meaning | Next |
|---|---|---|
| waiting | Nothing arrived yet | The technician has not entered the settings, or a firewall blocks them |
| wrong password | It tried with a wrong password | The technician re-enters the password from the panel |
| connected / working | Signed in; calls arrive | Check the verdict |
| pending review | A fixed-address connection waits for Voikit support | Wait; a ticket if it takes long |
| off | Switched off on the account | `phone_system_update` |
| suspended | Stopped by Voikit | A support ticket |

| Verdict on the caller's number | Meaning | Next |
|---|---|---|
| The real number comes through | Done | - |
| The phone system sends its own line's number | Every caller will look like one person | The technician changes the outbound caller-ID rule (the guide says how); until then treat it as a diverted line (C) |
| The test came from an extension | The test call was made from inside the office | Test again from a mobile |

### B. Let the AI operator ring their desk phones (calls go back)

1. `phone_system_diagnose` without an id: which connections can carry it. With the id: whether it is ready, what is left in the order to fix, and a report to hand to the technician.
2. Tell the owner what will change: the operator, queues and menus will be able to ring desk phones, and each desk phone you add becomes a call-center colleague.
3. `phone_system_extensions_set`: switch the direction on and add the extensions, each with the person's name and what calls go to them. Only real internal extensions are accepted; a mobile or an outside number is refused (those are colleagues' mobiles, `voikit-call-center`). Where the phone system signs in with a password you can also define short codes its own phones dial to reach a Voikit destination.
4. The technician must allow calls from Voikit to reach extensions: give them the guide or the technician report from `phone_system_diagnose`.
5. **Test one extension.** Tell the owner first: a real desk phone will ring. `phone_system_test_extension` rings it briefly; whoever answers hears one sentence. The result is not in the tool's answer: wait about half a minute, then read `phone_system_diagnose`. It says whether the phone rang, was answered, or what the phone system replied and what to change. One test at a time, and only a few per hour.
6. Point the operator at the new colleagues: `callcenter_set_colleague_job` for each, then `agents_set_transfer_colleagues` (`voikit-ai-agents`).

### C. A diverted line (all callers look like one person)

1. Recognise it: the owner says every caller shows the same number or name, or that they forward their office phone. `calls_list` shows many calls from one odd-looking number; `numbers_shared_lines` may already show it as suggested.
2. Explain the consequence: from the next call the operator knows nothing about "that number", asks each caller for their name and mobile, and the contact, the summary, the task and any SMS go by the mobile the caller gave.
3. `numbers_set_shared_line` with the number exactly as `calls_list` shows it.
4. Earlier calls: offer to separate them. A call in which exactly one mobile was given moves to that person; the rest become unknown. It runs in the background and cannot be undone: get an explicit yes.
5. Unknown and misfiled calls: `numbers_shared_lines` lists recent calls whose caller gave no number. When the owner knows who it was, `calls_set_caller` files that call, with its task and summary, under the right person. To correct a mistake, call it again with the right number.
6. If the line is in fact always the same person, set it so, or `numbers_remove_shared_line`: its calls count as one person again and earlier calls stay as they are.

## Decision rules

- Trunk beats divert. If the business has a phone system and someone who can configure it, connect it: callers keep their own numbers, returning callers are recognised, and SMS goes to the right person. Diverting is the fallback for a plain line.
- One change at a time with the technician: connect, test, then desk phones, then test. Do not switch on the outgoing direction before incoming calls work.
- Never invent an extension list. Take names and extension numbers from the owner or the technician.
- A loop reported by `phone_system_diagnose` means their phone system sends unanswered calls back to Voikit: their "no answer" rule must end inside the office, not at Voikit. That is the technician's fix.
- `phone_system_remove` is final: calls stop at once and the same password cannot be reused. To pause, switch the connection off with `phone_system_update`.
- The summary pattern of a shared line should ask for the caller's mobile and name (`voikit-call-summaries`); operators already ask.
- Phone-system and vendor names behind Voikit are never discussed. The business's own phone system is theirs to name.

## Show the owner

- Before connecting: who will answer, which way of connecting and why, what the technician will receive, and that the password is read in the panel.
- After the test: state, verdict in one sentence, and the next step.
- For desk phones: the list (name, extension, what calls), and which phone will ring in the test.
- For a diverted line: what changes for callers from now on, and what happens to earlier calls.

## Never

- Ask for, repeat or pass on a trunk password.
- Test-ring a desk phone without telling the owner first.
- Separate earlier calls of a line without an explicit yes: it cannot be undone.
- Remove a connection to "restart" it.
- Promise that the caller's number will come through before the verdict says so.

## If something goes wrong

- Still waiting after the technician says it is done -> the details were not saved or applied on their side, or their network blocks the connection; read the guide's steps with them.
- Desk phone does not ring -> `phone_system_diagnose` names the reply of their phone system and what to change; hand its technician report over.
- Calls arrive but the operator greets callers as one known person -> a diverted or caller-ID-replacing line: part C.
- Anything on Voikit's side (server name not ready, pending review for long, suspended) -> `voikit-support`.

## References

- `references/operating-rules.md` - rules for every Voikit skill
- `references/tools-phone-systems.md` - the tools of this guide
- `references/panel-only.md`, `references/panel-map.md` - what the owner does in the panel, and where
