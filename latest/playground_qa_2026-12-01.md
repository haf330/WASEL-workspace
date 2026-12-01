# Playground browser check, no model calls (2026-12-01, Moustafa)

App `d773043`. Two local copies in the built-in browser: the local demo (`examples/demo.toml`)
and the graders' setup (`deploy/playground.toml`: 7 branches, sign-in). In both copies the
coordination agent was off and the model key was invalid, so nothing was charged. Settings
copies are in ignored `scratch/playground-qa/`.

## Not checked (needs the agent)

Steps ticking as the agent works, Your turn moving between people, reply ideas inside
situations, case pages, the twists, how cases end. The owner selected the case agent. A scripted HTTP walkthrough verified the driver turn and closure after delivery. The [live refused-cancel walkthrough](team_handoff.md#live-grader-rehearsal-completed-2026-12-01-moustafa) reached closure on Delivered. The manager got reply ideas, while the initial driver and shop-owner questions did not show reply guidance.

## Works as the README says

- The tour shows on the first visit (six steps) and doesn't come back after Skip. Take the tour
  wasn't clicked.
- Chapter 1: the step ticks, Your turn lights the shop owner, and a reply idea fills and focuses
  the box. When the model fails, the shop owner gets a bilingual "we are a little slow" note and
  the turn retries.
- Chapters 2 and 3 and all 8 More situations create the order with September's reason label and
  the role brief. On the graders' setup, the refused cancel shows yesterday's Picked Up, then
  Delayed: No Answer, then In Warehouse, then today's Request Cancel (لم يرد اكثر من مرة).
- +1 hour, +1 day and Handle now move the clock. Mark delivered records Picked Up then
  Delivered on a parcel in the warehouse.
- Start fresh asks with a second click and gives a clean new shop.
- Reload and a service restart keep the sign-in, the current situation and the orders.
- A phone width has no sideways scroll. The page is light-only by design and stays readable in
  dark mode.
- Blocked browser storage is handled in the code: all three uses are wrapped. This could not be
  forced in the pane.

## Problems found

1. **Fixed in app `7932fa0`.** **Arabic lines show their period on the wrong side.** Chat bubbles (`.pg-msg`) have no
   `dir="auto"`, so the Arabic half of the bilingual slow note is left-aligned, and
   "قريباً." shows as ".قريباً". Any Arabic a grader types will look the same. Fix: give each
   paragraph `dir="auto"` (or `unicode-bidi: plaintext`).
2. **Fixed in app `7932fa0`.** **A cancel story can lose its own history.** "What happened" shows only the newest 20 events
   (`playground.events`, `limit=20`). A cancel story's earlier steps are dated yesterday, so they
   are cut first. After a few situations, a newly started refused cancel shows only "created"
   and "refused" (seen on #000006 and #000007).
3. **Fixed in app `a258d7f`.** **"Order created" is dated after its own pickup.** In the cancel story, the order is created
   now, but its Picked Up step is dated yesterday.
4. **Fixed in app `a258d7f`.** **The clock buttons stay clickable while the clock moves.** Fast clicks overlap, and the
   notice under them can describe the earlier click ("moved 1 h" after +1 day).
5. **Fixed in app `a258d7f`.** **A raw "Failed to fetch" shows when the service is down.** It should be a plain sentence,
   such as "Can't reach the service; try again in a moment."
6. **Fixed in app `a258d7f`.** **Small wording points.** (Beirut Moto's staff member is now Rana Yammine.)
   - "1 orders" in the company line.
   - The branch manager and branch staff are both called Nadine on Beirut Moto.
   - Surprise me treats only finished situations as played, but the README says "one you have
     not played".
   - With the agent off, the notice still says "the agent … did its due work". This is local
     only; the hosted service always runs the agent.

## Operations pages pass (2026-12-01, later)

Local copy, agent off, no model calls. Overview (rows and cards), System (staff queues, release
controls, company connection, spending), Testing, Production agent, Service health, Weekly report,
Ratings and the case page were all checked at desktop width for stray "undefined"/"NaN"/raw codes,
long order numbers, sideways overflow and broken links. None found. Case page staff actions "Take
over" and "Clear the flag" work and show their result; the paid "Check now" was not pressed. Case
page, System and Testing have no sideways scroll at phone width.

Fixed in this pass (app `990d5d9`): a held case's page repeating "Waiting on" and "Next check";
the playground's 4px overflow (an order chip that did not
wrap, and the closed More situations panel still taking space), and Open cases breaking "Delivery"
mid-word (Kind column now 5.5rem).

Fixed in app `60b8f7a` (offline tests only, no browser pass yet):
- System's `_when` (including "Recent failed turns") and the Weekly report's `_when` now show
  Beirut time as `02 Dec 12:04` (with full Beirut time on hover), and the Weekly report heading
  and earlier-weeks links show `16 Nov 2026`.
- On a phone (`<=700px`), the "Recent failed turns" table (`.failed-turns`) gives the Reason
  column `min-width:14rem;overflow-wrap:break-word` and keeps `When` on one line.
