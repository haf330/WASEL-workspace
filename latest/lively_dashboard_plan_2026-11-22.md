# Lively, animated dashboard style — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all eight"): choices L1–L8 as recommended. Nothing is
built yet.

Owner, 2026-11-20 (`implementation_plan.md`, "Operations dashboard direction"): "the entire
interface to be a bit gamified and animated like the system is alive and enjoyable to use".
Liked: cases moving through stages, a pulse while the agent works, counters ticking, a small
celebration on close, a daily streak of cases handled without a person. Added: "moving parts
inside and around", and cases as rows (easier access) or larger cards (more information, more
aesthetic), switchable. Kept rule (proposed then, made a choice here, L7): animation never hides
a problem; anything red or needing a person stays obvious and still. From
`evaluation_and_dashboard_plan_2026-11-20.md` §4–§5: the lively style follows real events, is
layered on once the screens are right (they now are), and the "needs you" queue stays calm. From
`evaluation_dashboard_deployment_research_2026-11-20.md`: keep "needs you" apart from a live
activity feed.

**Limits.** Presentation only: no change to what the agent does, to saved data or to actions.
Free: no model calls. Some touches need new *read-only* counts (L5, L6); they read saved records
and write nothing.

## What is there today

Checked in the demo preview (invented data) at desktop and phone width. Every page is plain
server-made HTML, no JavaScript, all text escaped, local-only. `/operations` is one long page of
16 sections (open cases first, then system parts, Version and release, Service targets, Quality,
Test results, spending, recent actions). Cases are a table on desktop and compact two-line rows on
phone. Case stages are already named: Investigating, Report prepared, Report with manager,
Watching agreed step, Closed. `/operations/state` returns the whole page's data as JSON (large;
built for tools, not for frequent reading). **Honest limit:** with no real traffic, real events
are rare; the demo needs a way to play events so the style can be seen and checked.

## The touches, in build order (choice L1)

**Step A — the look, no JavaScript.** Works the moment the page loads, and with scripts off.
- **Stage track** on each case: the five stages as a small row of dots, the current one filled.
  Same on rows and cards.
- **Rows or cards switch** (L4) above the case list.
- **Flags as chips**; "needs you" cases on top with a solid red edge and a plain label. Still.
- **Header strip** with today's counts: open, needs you, closed today, handled without a person
  today, streak (L6). Plain numbers on load.
- **Pipeline strip** ("moving parts around"): one dot per open case placed on its stage, across
  the top of the page. Mirrors real cases only; nothing decorative.
- Shared colours and spacing for all five pages, so Insights, Ratings and Test results look like
  one product.

**Step B — alive, small JavaScript** (L2, L3). Turns real changes into motion.
- **Agent pulse:** a soft pulsing dot by the header while the agent is really working (the
  coordination and reply worker pools are busy). Still when idle.
- **Counters tick** to their new value when they change (never counting up from zero on load).
- **Cases move:** when a case changes stage, its dot slides along the track and on the pipeline
  strip; a new case slides into the list.
- **"Waiting since" and "next check"** count live (e.g. "4 min" becomes "5 min").
- **Activity feed** ("what is happening"): a short list of the latest real events, newest first,
  kept apart from "needs you".
- On the case page: new timeline entries slide in at the end.

**Step C — moments.**
- **Small celebration on close:** the case card gives a short glow and a check mark, then leaves
  the list; about one second; never covers anything else.
- **Streak:** the streak number gives a small bump when it grows; a quiet note when it resets.
- **Release recorded, a service target turning met, a test story passing:** a short highlight on
  that section and a line in the feed.
- **Later (optional):** fold the rarely used system sections under one "System" heading so the
  page is shorter. Not needed for the style.

*Recommended:* A, then B, then C, each checked in the browser before the next.
*Alternative:* everything at once (faster to see, harder to check and to undo).

## JavaScript (choice L2)

*Recommended:* yes, one small hand-written file served by the app (about 200–300 lines), no
libraries, no outside downloads, no build step. Pages keep working fully without it (Step A is
all server-made). The script never builds text from data itself: it either sets numbers or
swaps in pieces of HTML the server already made and escaped, so the escaping rule stays in one
place.
*Alternative:* no JavaScript, refresh the page every 30 seconds. Free of script, but the page
jumps, forms being typed into are lost, and nothing can move; it does not meet the request.

## How pages update live (choice L3)

*Recommended:* the page asks a new small read-only address, `/operations/pulse`, every 10 seconds,
only while the tab is visible. It answers with the counts, whether the agent is working, and the
real events since the last ask (L5). When something changed, the script fetches just the changed
parts (case list, counts, feed) as server-made HTML. It never replaces a part holding a form
someone is typing into; it shows "updated — show" instead.
*Alternatives:* reading `/operations/state` (the whole page's data every time; heavy and still
needs the event list); server-sent events (instant, but a held-open connection per tab on a
single-process service, more to test; worth it later if seconds matter once hosted).

## Rows or cards (choice L4)

*Recommended:* a two-button switch over the case list. Rows: today's table plus the stage track.
Cards: larger tiles with order, kind, stage track, waiting on whom and since when, next check,
flags as chips, cost and the latest event line. The choice is in the address (`?view=cards`, so
it works without script and can be shared) and remembered on that browser. Default: rows on
desktop, cards on phone (the phone layout is already card-like). "Needs you" cases come first in
both.

## Which events drive motion (choice L5)

*Recommended:* only real changes found by the server in saved records: a case opened, a case
changed stage, a case closed (with its reason), a release recorded, a service target turning
from missed to met, a test story passing in a saved run; plus "agent working" from the worker
pools. Each event carries its time and a link. The script only shows what the server reports;
it invents nothing. Test runs stay labelled as tests and never count towards the streak.

## The streak (choice L6)

*Recommended:* "handled without a person" means a case closed with no staff action on it
(take-over, send as staff, resend, mark sent, decision recorded by staff, close by staff) and
never shown as "needs you". The header shows how many such cases closed today, and the streak
as days in a row on which at least one case closed and every closed case was handled without a
person. A day with no closed cases neither adds nor breaks it. The exact list of staff actions is
taken from the recorded action names when built.
*Alternative:* a run of cases in a row instead of days (moves more often, but one hard case wipes
it out at any moment).

## Calm and accessibility (choice L7)

- "Needs you" items, red text and banners never animate, never fade or slide away by
  themselves, and stay at the top. They change only on a page update, without motion.
- Nothing flashes (no blinking, nothing faster than a slow pulse); the pulse is a gentle change
  of size and shade.
- The computer's "reduce motion" setting turns all motion off; changes are shown by a still
  highlight instead. A "Calm" switch on the page does the same for anyone, remembered on that
  browser.
- The activity feed is read out by screen readers politely (not interrupting); counters are not.
- Colour is never the only signal: stages and flags also have words.

## Speed and phone width

Motion uses only cheap effects (moving and fading), at most a handful at once; the every-10-
seconds ask is small and stops when the tab is hidden. Cards and the pipeline strip fit 375 px
wide with no sideways scroll; the feed goes below "needs you" on phone and beside the list on
desktop.

## How it is tested (choice L8)

- **Python tests** (the existing suite): `/operations/pulse` gives the right counts, events and
  streak on invented cases (including an empty day and a reset); the rows/cards switch renders
  both; "needs you" markup never carries a motion class; the reduce-motion rule is in the page;
  pages work with no script; text stays escaped.
- **Browser checks** in the demo preview at desktop and phone width: the demo gets a "play
  events" control (in `scratch/`, not the app) that opens, advances and closes invented cases,
  so each motion can be seen; also checked with motion turned off and with the Calm switch.
- No new test tools.

## Files a build would reserve (for later)

App: `operations_page.py`, `case_pages.py`, `insights_page.py`, `ratings_page.py`,
`test_results_page.py` (shared look), `case_views.py` (stage track data), `http.py` (pulse
route and the script file), a new `operations_pulse.py` (counts, events, streak) and the new
script file, their tests, `README.md`. Workspace: the demo under `scratch/`. Reserved when the
build is approved.

## Status

**Step A built 2026-11-22** (owner: "Yes, build step A"; app `6f1d033`, 2,664 pass). New `wasel_runtime/operations_pulse.py`
reads today's counts and the streak. `case_pages.py` draws the stage track, rows or cards, the
pipeline strip and the shared top bar on all five pages. 9 new tests. The view choice is kept in
a cookie on the server, not in browser storage (no script yet). Browser-checked at desktop and
phone width with no sideways scroll. Two departures: the cards have no "latest event" line yet
(it comes with step B's events), and the streak looks back at most 60 days. Steps B and C are
not built.

**Step B built 2026-11-22** (owner: "Yes, build step B"; app `7e9754e`, 2,667 pass). `/operations/pulse`, the event list
("What is happening"), live times, the agent pulse, the Calm switch and
`wasel_runtime/static/lively.js` are built; cards now end with the latest event. 12 tests in the
lively test file. Checked in the browser with an invented "play events" control in the demo
(open, move, close, agent busy): counters ticked, cases slid, new lines slid in, nothing marked
"needs you" moved, and Calm stopped all motion. Also checked at phone width and on a case page,
where a new timeline entry slid in and the rating forms were left alone. Departures: a target
turning met is seen by the script between two asks (it is not saved as an event); the
computer's reduce-motion setting is respected by the styles and the script, but the browser pane
could not switch it on, so only Calm was checked live. One ask takes about 0.12 s with 100 open
and 200 closed cases. Step C is not built.

**Step C built 2026-11-22** (owner: "Yes, build step C"; app `2b2900f`, 2,668 pass). Closing moment (glow,
"✓ Closed", dot glides to "Closed today", then leaves), streak bump and "Streak reset" note, and
highlights for a release, a saved test run and a target turning met. Release, targets and test
sections refresh live; a part with changed form fields waits for "Updated — show", which then
plays its moment. Checked in the browser with invented events (close, release, test run, typed
text kept). Not checked live: a streak growing (it changes at most once a day) and a target
turning met (no live spans in the demo); both are covered by the same code path as the checked
moments. All three steps are built.

**Soft UI look added 2026-11-22** (app `d2eff42`): see `experiments/design/wasel-soft-ui/`. The
calm rule is unchanged.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| L1 | Build order | A (look, no script), then B (live motion), then C (moments) |
| L2 | JavaScript | Yes: one small file from the app, no libraries; pages work without it |
| L3 | Live updates | Ask a new read-only `/operations/pulse` every 10 s while visible; no server-sent events yet |
| L4 | Rows or cards | Switch in the address, remembered; rows on desktop, cards on phone by default |
| L5 | Events | Only real changes from saved records (open, stage, close, release, target met, story passed) and real agent work |
| L6 | Streak | Days in a row where every closed case needed no person; plus today's count |
| L7 | Calm rule | "Needs you" and red never move or vanish; no flashing; reduce-motion and a Calm switch |
| L8 | Testing | Python tests for data and markup; browser checks with a demo "play events" control |
