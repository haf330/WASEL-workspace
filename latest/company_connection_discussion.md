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
- **CC3 Expired position.** If the company no longer keeps events that old, WASEL starts
  reading again from the oldest kept event (repeats are ignored), re-reads all active orders,
  and records a warning that some updates may be missing. It never pretends nothing was missed.
- **CC4 Checking interval.** WASEL checks for new company events every 60 seconds, as a
  setting, until Talabetak's limits are known. Active orders (late / no action) are swept as
  before.
- **CC5 Outage visibility.** When company checks have failed for 5 minutes, the operations
  page shows it, and one WhatsApp message goes to the operations contacts named in the
  settings (not the Branch Manager); one more when the connection is back; nothing between.

## Build order

1. Plumbing and the pretend Talabetak (CC1–CC3), tested offline.
2. Service wiring: the 60-second check (CC4), the operations-page warning and the WhatsApp
   alert (CC5).
3. Safe message sending (CC1, next step).
