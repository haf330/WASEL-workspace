# SN1 shared WhatsApp number — discussion

Started 2026-11-17 by the owner: the WhatsApp number the agent uses may also be used by
company staff to text people. What balance should we strike? Bases: app `6acceb8`. Choices N1–N9
were accepted on 2026-11-17 (see below); implementation status is in the handoff. No
capability of Talabetak's WhatsApp tool is assumed.

## What the code does today (facts)

- Every incoming event goes through the front door, which routes it by code rules: an active
  order or pickup, a reply to one of our messages, open coordination cases, or a fixed
  "choose from the menu" reply.
- The service knows only the messages it sent itself. It has no idea that a staff member
  wrote to someone from the same number.
- So after a staff message, the person's reply would be treated as part of an order or
  pickup, or answered with the menu sentence. Two voices would answer at once.
- Useful existing pieces: every agent message starts with a label ("New order", "Pickup
  request"); coordination messages can already be held for a busy merchant and released
  later (merchant outbox); the web entry has a neutral event format that can gain new kinds;
  an operations view is planned (P7).

## Common practice (reviewed 2026-11-17; vendor guides and forums, not a standard)

- A per-conversation pause: when a human replies, the bot goes quiet for that conversation
  only, and returns after a set time or when a human hands it back.
- Two timer styles: the pause restarts with every staff message, or runs once from the first.
- Advice against silently re-enabling the bot on an unresolved conversation.
- WhatsApp's "coexistence" mode lets the normal business app and an automated connection
  share one number; messages sent from the app are reported to the connected system. Sources
  disagree on whether messages sent from WhatsApp Web are reported.
- WhatsApp's 24-hour rule applies to staff and bot alike: after 24 hours without a message
  from the person, only pre-approved templates may be sent.

## Proposal

The agent answers by default. For one person at a time, it steps back when staff write to
them, and returns on a hand-back or after a quiet period. While it is back, nothing the
person wrote is lost, and facts they are waiting for still reach them.

## Choices (recommendations)

- **N1 What starts a takeover.** Any message staff send to that person from the number,
  when the channel reports it to us; and a manual "pause the agent for this person" switch
  in the operations view, which also works if the channel reports nothing.
- **N2 Scope.** One person only. Everyone else keeps talking to the agent.
- **N3 While staff hold the conversation.** The person's text messages are saved and not
  answered or interpreted. No model is called for them.
- **N4 Menu choices and button taps during a takeover.** A menu choice ("New order",
  "Request pickup") is the person asking for the agent: the agent returns for that person
  and handles it. A tap on an old agent button is held like text.
- **N5 Unfinished work.** An order or pickup in progress is kept as it is. The existing
  timers are unchanged (an order idle for 24 hours still becomes a draft).
- **N6 What the agent may still send.** Results of orders already confirmed, with their
  label. Coordination questions to that person wait and are released at hand-back, as they
  already do for a merchant busy in an order.
- **N7 Hand-back.** A "hand back" control, or automatically after two hours with no staff
  message to that person (each staff message restarts the two hours; a setting). On return
  the agent says nothing by itself and does not replay what was written during the
  takeover; it answers the next new message. Held coordination questions go out then.
- **N8 No announcements.** The person is not told about takeover or hand-back. Staff speak
  for themselves; agent messages keep their labels.
- **N9 Record.** Staff messages that the channel reports are saved with the conversation, so
  the history and the operations view show who said what.

## Accepted — owner, 2026-11-17

The owner accepted N1–N9 as written ("Yes, accept all"). Implementation of the core is
authorized: the per-person hold, the new channel events, coordination waiting and the
automatic hand-back. The pause and hand-back *controls in the operations view* come with P7;
until then they are channel events.

**Status 2026-11-17:** the core is implemented and verified offline (app `abb8618`).

## What this needs when built

- Channel events: two new kinds in our neutral format, "staff message" and "hand back".
- Front door: a per-person "staff hold this conversation until …" state, checked before
  routing; held text stored without processing.
- Merchant outbox: treat a takeover like "busy", so coordination waits.
- Operations view (P7): who holds each conversation, with pause and hand-back controls.
- Tests: reply after a staff message is not answered; other people unaffected; menu choice
  returns the agent; result still delivered; automatic and manual hand-back; restart.

It fits after the web entry (done) and is best built with the operations view. It does not
block connecting coordination (P6), but P6's regression runs should be repeated with it.

## Open, outside our control

- Which tool Talabetak's staff use to send from the number, and whether it reports
  staff-sent messages (including from WhatsApp Web) to a connected system.
- Whether that tool has its own "assigned to a person" state we should follow instead of
  our own timer.
- Whether the agent may send anything at all while a conversation is assigned to staff.

## Sources

- https://docs.360dialog.com/partner/onboarding/whatsapp-coexistence/coexistence-webhooks
- https://developers.telnyx.com/docs/messaging/whatsapp/coexistence/webhooks
- https://docs.jelou.ai/en/connect/settings/coexistence.md
- https://docs.pinecall.io/guides/human-takeover
- https://www.wati.io/en/blog/human-handoff-ai-agent-whatsapp-mcp/
- https://respond.io/faqs/what-is-best-whatsapp-automation-tool-for-ai-and-human-handoff
