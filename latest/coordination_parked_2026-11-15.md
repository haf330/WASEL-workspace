# Coordination parked — 2026-11-15 (M135)

The coordination agent (Stage 4) is parked so the rest of WASEL can be built; come back to
polish it after. This note is the starting point for that return.

## What works (simulator only)

One case investigator handles rejected cancellations, Delayed events and per-branch clocks. It
asks each person on their own thread, reports to the Branch Manager, watches agreed next steps
quietly, carries out the manager's decision and watches the company record until it shows the
promised step (M131). Live plays R150–R164 cover: cancellations, a no-answer delay, a wrong
number, a clock handover, an unsettled conflict, a silent driver, a new delay after an
agreement, and a driver who cannot act followed by a manager decision. Reply routing between
several open cases: taps, reply-to, the one waiting case, then Luna with three agreeing tries.

## Still open

- Router asks "which order?" about 1 in 4 times; 0 wrong (M127). **Accepted by the owner,
  2026-11-19 (M141)**; revisit with real taps and reply-to data (T009).
- Over-asking: R171 (2026-11-18) 15 of 15 acceptable after M132 and SV63 (was 2 of 15 wrong).
- M142 (2026-11-19, app `e697f26`): checks timed from people's words, working hours, a full
  agent follow-up on an overdue decided step, and an order-history line in reports. Follow-up
  live-checked in R179 after two fixes (R177, R178); the history line is checked offline only.
- Wording after R183 (app `71ce2a2`): the report says "you" to the manager; the repeated "Agreed
  next step: None" line is gone; one milder record remark ("explaining the recorded delay") remained in R183. Second decision played live:
  R183 (missed return) passed; R182 (return recorded at 09:02 against "by 9 a.m.") stalled; fixed
  at app `452d4d5` and R184 passed. Stray letters are now refused and instructions asked as requests (app `3c61c17`, R185).
  The second "I'm WASEL." and thanks for old messages are fixed (app `06df339`, R188); "as
  recorded" remarks are fine (owner).
  A new delay after a decision now starts a follow-up at once (M143, app `c88abd4`, R190). The M134 disputed-values
  report wording passed live (R192).
- Reports sometimes name a question the agent could have asked itself (left alone on purpose).
- Real company events, messaging, taps and reply-to need Talabetak (T009).

Update 2026-11-19 (haf330): done since parking — short manager report with "details" (NC),
the merchant question before a vague cancellation report (M140), over-asking (above).
**Dropped by the owner, 2026-11-19:** following up a vague manager decision ("the branch will
arrange delivery next week") with a date question or a watch. The current close is reasonable:
the step is the branch's, a date question adds a message for the busiest person, and the
late/no-action clocks reopen a stalled order (M131 already watches promised actions by people).
Also open from 2026-11-18/19 runs: delay set R170 had 2 "other" answers (an extra company read
instead of acting); a merchant's first question once opened with "Thanks for clarifying";
scripted test people answer by keyword and repeat themselves (addressed by M145: model-played
people in plays and paid S4/S7, R194; load-test answers say each fact once).

## Regression sets to rerun on return (each live run needs the owner's go-ahead)

Build first (free; rebuild after CR9 added labels to coordination messages, 2026-11-16), then run with `run_set.py ... --credentials WASEL/.env --samples 3`.

| Set | Build | Last result |
| --- | --- | --- |
| Cancellation, 12 points | `experiments/coordination-chain/open/question_set/build.py OUT` | R174 (M140): 36 of 36 acceptable |
| Delay, 8 points | `experiments/coordination-delay-set/build.py OUT` | R170 (SV63): 22 acceptable, 2 other |
| Over-asking, 5 points | `... build.py OUT --points .../overasking.json` | R171 (SV63): 15 of 15 |
| Router, 21 + 18 replies | `experiments/coordination-router-set/run.py OUT --luna-only [--set heldout.json]` | M127: 11/14 and 8/12 right, 0 wrong |

Offline: `uv run pytest -q` in `WASEL/` (2,146) and the play runner tests (27).
