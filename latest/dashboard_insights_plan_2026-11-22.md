# Dashboard Insights and the weekly weakness report — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all five"): choices I1–I5 as recommended.

Owner, 2026-11-22: "Insights + weekly report" (the first part of the monitoring dashboard to
plan). From `tracing_and_failure_design_2026-11-20.md` §6 (owner, 2026-11-20: "we have to
aggregate some metrics to identify weaknesses in the system that need tackling"; weekly report:
"Yes, weekly") and `evaluation_and_dashboard_plan_2026-11-20.md`. Planning only; nothing is built.

## What it is for

Single traces explain one failure. Insights show where failures, slowness, cost and staff effort
pile up, so the next fix, test story or setting is chosen from numbers. The weekly report puts the
top weak spots in one place once a week.

## What the data can already tell

Every step of work is a saved span: its name and part of the system (agent, model provider,
conversation, channel, company, order job, operations), duration, result, failure code (from the
failure catalog, which also says who acts), and for model calls the model, provider, tries,
fallback and cost; spans link to their case or order. The app database adds the coordination
cases (kind, stage, report, decision, close, flags), staff actions and the step 5 checks.
**Not recorded today:** language, branch or merchant on each span, and message length; views that
need them wait.

**Honest limit:** there is no real traffic yet. Until there is, the views show the simulator and
test-chat use of the service, and most groups will be marked "too few to judge".

## The first views (choice I1)

| View | Answers | From |
| --- | --- | --- |
| **Top problems** | Which failure codes happen most, how many cases each touched, who must act; ranked, with example traces | spans, failure catalog |
| **Where time goes** | For each kind of step: how often, typical time, slowest 5% and 1%; which steps make up the slowest replies | spans |
| **Where money goes** | Model cost per case and per kind of step and model; the costliest kinds of case | spans (cost) |
| **Where cases get stuck** | For each kind of case: how many reached a report, an agreement or a close, how long they waited at each stage, how many are stuck now | coordination cases and trace |
| **Why people stepped in** | Staff take-overs, resends and reviews, grouped by reason; how often the manager decided against the suggestion | staff actions, case decisions |
| **Version against version** | Each measure above for the live version and the one before, with a real change flagged | version stamp on spans and cases |

**Later** (once data supports them): hot spots grid, unsteady areas, test against reality (kinds
that pass in tests but fail live), test coverage, and links with language or time of day.

**Recommended:** these six now, the rest later.

## How the numbers are worked out (choice I2)

**Recommended:** the views are worked out when the Insights page is read, from the span store and
the app database, for a chosen period (last 7 days by default, or 30). No model calls. Each view
reuses the existing definitions (the failure catalog's codes and who acts, the scorecard's checks,
the case stages), so a number means the same thing everywhere.
*Alternative:* collect the numbers into a separate metrics store as work happens (needed later for
Grafana graphs and alerts; more work now).

## Care with numbers (choice I5)

Every figure shows how many cases or steps it rests on. A group with fewer than 5 is shown as "too
few to judge" and never ranked. Versions are compared only on the same kinds of work. Test runs
(scorecard) never enter these numbers; they stay in "Test results".

## The weekly weakness report (choices I3, I4)

**What it holds:** the top five weak spots of the week, each with its numbers, the change against
the week before, up to three example traces (linked to the case page and Langfuse), and a
suggested next step.

**How weak spots are chosen:** from the views above, scored by how many cases they touched and how
much staff time or cost they took; "too few to judge" groups are left out.

**Suggested next step (choice I4).** *Recommended:* fixed, plain rules written in code, for example
a failure code that staff must handle → "fix the cause"; a stage where cases wait longest →
"add a test story for this path"; a step that got slower in the new version → "compare the two
versions". Free and predictable. *Alternative:* a model writes the summary and suggestions (paid,
about USD 0.01–0.05 a week; less predictable).

**When and where (choice I3).** *Recommended:* the service makes the report every Monday at 08:00
Beirut with its existing timers and keeps each week's report (one new table, so weeks can be
compared later); it is shown at `/operations/insights/weekly` with the earlier weeks listed, and
can also be made on demand from the command line. It is not sent anywhere (no WhatsApp or email)
until sign-in and an owner channel are decided.
*Alternative:* on demand only, nothing saved.

## Where it appears

An "Insights" link from the operations page to `/operations/insights` (the six views, a period
choice, local-only like the rest of the page, read-only), and `/operations/insights/weekly`.
Layout checked in a browser on desktop and phone.

## Done when

- The six views show correct numbers on a prepared set of invented spans and cases, with tests
  for each (including "too few to judge" and version comparison).
- The weekly report is made by the timer and on demand, saved once per week, picks weak spots as
  described, and shows the change against the week before; tests cover an empty week and a
  normal one.
- The pages are checked in a browser at desktop and phone width.

## Status

**Built 2026-11-22** (app `930371b`, full suite 2,622 pass): `wasel_runtime/insights.py` (the six
views and the weekly report), `insights_page.py`, `wasel_core/memory/insights.py`, schema 31
(`insights_weekly`), the Monday 08:00 timer in the order-worker loop, `insights-weekly` command,
`/operations/insights` and `/operations/insights/weekly`. 13 tests on invented spans and cases.
Browser-checked at desktop and phone width (empty and filled weekly report). No real traffic yet,
so on a real service most groups will show "too few to judge" for now.

## Costs and risks

- Free (with the recommended choices): no model calls.
- Reading the span store for 30 days could be slow once traffic is real; the page reads one period
  at a time and the span store already has time and failure indexes. Measured before finishing.
- One new table for weekly reports (schema 31).

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| I1 | First views | The six in the table; the rest later |
| I2 | How numbers are worked out | When the page is read, for a chosen period; no metrics store yet |
| I3 | Weekly report timing and keeping | Every Monday 08:00 Beirut by the service, kept per week, also on demand; not sent anywhere yet |
| I4 | Suggested next steps | Fixed rules in code (free) |
| I5 | Small numbers | Show the count; under 5 is "too few to judge"; test runs never counted |
