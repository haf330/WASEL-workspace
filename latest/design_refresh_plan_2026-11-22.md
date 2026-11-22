# Design refresh for the operations pages — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all eight"): D1–D8 as recommended. D2 revises G8
(staff-action sections move off home; waiting items stay as "needs you" cards). D5 revises L5
(real ongoing state may move as well as events).

Owner, 2026-11-22: "let's focus on enhancing the design. Right now it seems crowded, very verbose,
not alive (no moving things around), the buttons are not alive. We also need a color palette for
WASEL", and to use the installed design skills.

Part 2 puts the case list ahead of the route strip on desktop and phones. System holds the
maintenance pages and actions. Home keeps a short status link and links to active staff queues.

**Owner revision, 2026-11-22.** The screenshot sets the neumorphic direction. This supersedes
D1 and the flat part 2 treatment. Use Cream Ivory `#F5EFE3` for most surfaces, Pine Velvet
`#203C32` for navigation and key panels, and Coral Rocket `#EF795F` for emphasis, in an
approximate 60/30/10 balance. Group admin navigation by work, performance and maintenance.
The overview uses saved cases for today's handling gauge and seven-day closure chart.

## What the design skills found

Skills used: `impeccable` (design review and its pattern checker), `ui-ux-pro-max` (palette and
style search for a logistics operations dashboard), and our own `wasel-soft-ui`. The review was
done in one pass, not with the two separate reviewers the `impeccable` skill prefers.

- **Crowded.** `/operations` stacks 16 sections on one page. Most are system plumbing (workers,
  stopped jobs, failed bursts, Frinzo, company connection, spending) that is empty or normal on
  most days, yet each takes a heading and a paragraph.
- **Verbose.** Every section opens with an explanation sentence. The pattern checker flags 38
  dashes on `/operations` (25 on Insights, 32 on a case page): almost all are "—" placeholders for
  empty values, which add noise.
- **Not alive.** Motion follows real events only (lively plan L5). With no real traffic, nothing
  happens, so the page looks still. Live motion also never shows the agent's ongoing work
  (watching cases, waiting for replies).
- **Dead buttons.** Buttons have no hover lift, no press feedback, no "sending" state and no
  "done" check. `ui-ux-pro-max` asks for feedback within 100 ms and 150–300 ms transitions.
- **No brand colour.** The page has no WASEL colour of its own; orange came from the screenshot.
  `ui-ux-pro-max`'s logistics palette is "tracking blue + delivery orange", with red for danger.

## Choices

**D1 — Palette.** *Recommended:* **Route**: soft blue-grey surface `#E9EEF5`, route blue `#1D4ED8`
for actions, links and the chosen tab, delivery orange `#EA580C` for things that are moving
(agent working, current stage, today), red `#B91C1C` only for "needs you", green `#15803D` for done,
amber `#A16207` for at risk, ink `#1E293B`. Blue keeps orange and red apart, so problems stand out.
*Alternatives:* **Cedar** (cedar green actions, saffron moving; "done" becomes teal) or **Sand**
(warm paper, deep teal actions). All text meets 4.5:1 contrast; this is checked by a test.

**D2 — A calm home and a System page.** *Recommended:* `/operations` keeps only the daily work:
today's counts, the case strip, "needs you", the cases and "What is happening". Everything else
moves to a new **System** page (workers and timers, stopped jobs, failed bursts, Frinzo, geography,
company connection, held conversations, version and release, service targets, quality, test
results, spending, recent actions). Home shows one health line, such as "All systems normal" or
"2 problems · open System" in red. Anything that waits for a staff action (a stopped job, a
message that may not have arrived) still appears on home as a "needs you" card. This revises
G8's "keep existing staff actions in their original sections" (Moustafa, 2026-11-21).
*Alternative:* keep one page and fold each system section into a closed panel that opens itself
when it has a problem.

**D3 — Fewer words.** *Recommended:* explanations move behind a small "?" that opens on click.
Empty sections disappear instead of saying "Nothing here". Empty values are left blank instead of
"—". Times are short ("10:19", "2 h ago"), with the full date on hover.

**D4 — Buttons that respond.** *Recommended:* a button lifts on hover and sinks on press
(150–200 ms). After a click it shows "Sending…" and then a check, or the error next to it. Each
area has one blue main button; the others are quiet. Every button gets a visible focus ring and
is at least 44 px tall on phones.

**D5 — Motion that shows ongoing work.** This revises lively plan L5 (motion only from events).
*Recommended:* also let real *state* move, never invented activity. A thin route line in the top
bar flows while the agent is watching open cases and stops when there are none. Dots of cases
waiting for a reply breathe slowly. "Waiting since" times tick every second for the first minute.
The case strip's dots drift along their lane as their next check comes closer. "Needs you" still
never moves, and Calm and reduce-motion still stop everything. *Alternative:* keep L5 as it is.

**D6 — Font.** *Recommended:* ship **Nunito Sans** (free licence) inside the app, so it works
offline. It is a rounded, friendly sans that suits the soft look. *Alternative:* keep the
system font.

**D7 — Icons.** *Recommended:* small line icons (a free icon set, stored in the app as SVG) next
to the menu items, counts, stages and actions, always with a word beside them.

**D8 — Order, with Moustafa's staff-actions work.** Moustafa's session holds `case_pages.py`
(case list and case page) until staff actions step 1 lands. *Recommended:* build in this order.
First D1, D4, D6 and D7 through the shared style. Then D2 and D3 on `operations_page.py`. Then the
case list and case page parts of D3 and D5, after his step 1 is merged.

## Not changed

No behaviour or data change, no model calls. The calm rule stays: "needs you" stays red,
labelled and still. Pages keep working without the script, and stay this machine only.

## How it is checked

Python tests for page structure, the health line, hidden empty sections and contrast. Browser
checks at desktop and 375 px, with Calm on and off, using the demo controls. A last pass of the
`impeccable` pattern checker.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| D1 | Palette | Route: blue actions, orange moving, red only for "needs you" |
| D2 | Layout | Calm home page and a new System page; one health line on home (revises G8) |
| D3 | Words | Explanations behind "?", empty sections hidden, blanks instead of "—", short times |
| D4 | Buttons | Lift, press, "Sending…" then a check; one main button per area |
| D5 | Motion | Also show real ongoing state (route line, breathing waits); revises L5 |
| D6 | Font | Nunito Sans, shipped inside the app |
| D7 | Icons | Small line icons with words, stored in the app |
| D8 | Order | Shared style first, then home and System, case pages after Moustafa's step 1 |
