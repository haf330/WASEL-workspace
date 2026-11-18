# Company connection (coordination) — discussion and decisions

Started 2026-11-17. Scope: the connection between WASEL's coordination agent and
Talabetak's records, built before Talabetak replies (agreed coordination-first scope; see
`talabetak-build-access-package/README.md` and the proposed contract in
`talabetak-coordination-package/technical-contract.md`). Nothing here is a company contract.

## What can be built before Talabetak replies (owner, 2026-11-17)

Only the access-independent plumbing: a saved reading position, page-by-page reading,
catch-up after downtime, no repeated handling, retries, clear failure results, and a pretend
Talabetak that follows our proposed contract and misbehaves on purpose. The translation to
Talabetak's real records, their access route (API, database or files), authentication,
Frinzo specifics and working rules wait for their reply. Judgment 6/10, rising to 8/10 once
the access route is known (to ask at the 18 November CTO meeting).

## Decisions — owner, 2026-11-17 ("yes to all, go ahead")

- **CC1 Scope.** Company reads first (events, order history, order details, active orders,
  contacts). Safe message sending through Frinzo (check a send after a lost reply, never send
  twice) is the next separate step.
- **CC2 Catch-up.** After WASEL was down, it reads everything it missed from its saved
  position; nothing is skipped silently. The agent sees each event's own time.
- **CC3 Expired position.** If the company no longer keeps events that old, WASEL re-reads all
  active orders and records a warning that some updates may be missing. It never pretends
  nothing was missed. (The first record of CC3 also said "starts reading again from the
  oldest kept event"; that was the agent's addition, not owner-approved, and is superseded by
  CC6.)
- **CC4 Checking interval.** WASEL checks for new company events every 60 seconds, as a
  setting, until Talabetak's limits are known. Active orders (late / no action) are swept as
  before.
- **CC5 Outage visibility.** When company checks have failed for 5 minutes, the operations
  page shows it, and one WhatsApp message goes to the operations contacts named in the
  settings (not the Branch Manager); one more when the connection is back; nothing between.

## Revision — owner, 2026-11-17 ("Yes, start from now and fix it, but be thoughtful on how
much you have to go back in time")

The owner asked whether WASEL reads "old data"; it never reads past chats or whole order
histories, only the company's update list after its saved position, and an order's history
for an open case or a new delay. Two places reached further back than intended and are fixed:

- **CC6 Start from now.** On the first connection (no saved position) and after an expired
  position, WASEL asks the company for its current position and continues from there. Updates
  from before that never open cases. The active-order re-read shows what is late or stuck now.
  Our contract proposal needs a way to ask for the current position (`after=LATEST`).
- **CC7 How far catch-up reaches back.** After an outage, WASEL still reads every missed
  update (CC2). A missed delay or rejected cancellation older than 24 hours (a setting) opens
  no new case: it is recorded as too old and counted in a warning, and the active-order sweep
  still finds the order if it is still late or stuck. A later change on an order with an open
  case still wakes that case, whatever its age, because the case is live. Reason for 24 hours
  (agent's judgment, adjustable): it covers an overnight or one-day outage, when a delay is
  still worth following up; beyond that the order has usually moved on, and the sweep covers
  orders that have not.

**Adjusted while building (agent, 2026-11-17, reported to the owner).** For an expired
position, "start from now" would lose updates the company still keeps from the last hours,
although WASEL was running and only missed them. With CC7's 24-hour limit, reading the kept
updates is bounded, so after an expired position WASEL reads from the oldest kept update, and
only the last 24 hours can open cases. The first connection still starts from now.

## Chats — owner, 2026-11-17 ("maybe we take the chats within the order lifecycle or
something like that?", then "yes, record the rules and add the question")

Not built yet; applies when the Frinzo connection is built. WASEL must never pull in all
chats "from who knows when". Two separate rules (agent's judgment 7/10: useful context, but
depends on Frinzo allowing reads of earlier messages, and matching messages to an order is
imperfect):

- **CC8 Answering messages.** WASEL answers only messages that arrive after it is
  connected, plus missed messages from the last 24 hours (also WhatsApp's free-reply window).
  It never answers anything older; older missed messages stay with staff in Frinzo, with a
  warning on the operations page. A reply sent hours late says it is sorry for the delay.
- **CC9 Earlier messages as background for a case.** When a case opens, WASEL may read what
  was already said about that order, read-only and never answered:
  - only from the order's registration until now;
  - only from the people on the case (merchant, the driver or person who held the parcel,
    branch staff, the Branch Manager);
  - only messages about this order: they name its number or customer, or reply to a message
    about it;
  - shown to the agent labelled as earlier conversation, with a size limit.
  Whether Frinzo allows this is asked in the connection form.

## Build order

1. Plumbing and the pretend Talabetak (CC1–CC3), tested offline.
2. Service wiring: the 60-second check (CC4), the operations-page warning and the WhatsApp
   alert (CC5).
3. Safe message sending (CC1, next step).

## Frinzo message connection — owner, 2026-11-18

Frinzo is confirmed as Talabetak's WhatsApp tool and Talabetak builds real APIs. No public
Frinzo API documentation was found. Owner decisions (answers to the agent's questions):

- **FZ1 Format.** Build against our proposed M1/M2/W1 format with a pretend Frinzo that
  fails on purpose; translate to Frinzo's real format once known.
- **FZ2 Lost reply.** After a lost send answer, ask Frinzo by WASEL's send reference. If
  Frinzo says it was not sent, retry once with the same reference; if it cannot tell, mark
  the message unknown, never resend, and show it on the operations page.
- **FZ3 Webhook check.** Incoming requests carry a signature made with a shared secret over
  the body, checked before anything is read; replaced by Frinzo's real method later.
- **FZ4 Staff takeover.** A staff message pauses WASEL for that person (SN2). Assignment
  changes are recorded only, until the working rule is agreed with Talabetak.
- **FZ5 Late replies (CC8).** Messages older than 24 hours are not answered; they stay with
  staff and are shown on the operations page. A message handled more than 1 hour after it
  was sent gets a short apology first.
- **FZ6 Failed delivery.** Recorded on the message and listed on the operations page; no
  automatic resend. Approved templates for the closed 24-hour window wait for Frinzo.
- **FZ7 Past chats (CC9).** Not in this step.
- **FZ8 Test bridge.** The Meta test bridge stays for demos; one channel runs at a time.
- **FZ9 Company menu (owner, 2026-11-18, "Yes, keep it").** Until Frinzo's menu is known,
  the menu arrives as the choices `wasel-menu:order` and `wasel-menu:pickup` (an agent
  assumption made while building, confirmed afterwards).

