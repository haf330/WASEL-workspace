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

- Router asks "which order?" about 1 in 4 times (goal 1 in 10); 0 wrong (M127, held-out set).
- Over-asking: 2 of 15 wrong on the over-asking points after M132 (goal 0).
- Checked offline only: the 24-hour decision-not-seen notice, the setback update after a
  decision (M131) and the M134 report wording for disputed values (R155 replay ready).
- Reports sometimes name a question the agent could have asked itself (left alone on purpose).
- Real company events, messaging, taps and reply-to need Talabetak (T009).

## Regression sets to rerun on return (each live run needs the owner's go-ahead)

Build first (free; rebuild after CR9 added labels to coordination messages, 2026-11-16), then run with `run_set.py ... --credentials WASEL/.env --samples 3`.

| Set | Build | Last result |
| --- | --- | --- |
| Cancellation, 12 points | `experiments/coordination-chain/open/question_set/build.py OUT` | R169 (SV63): 36 of 36 acceptable |
| Delay, 8 points | `experiments/coordination-delay-set/build.py OUT` | R170 (SV63): 22 acceptable, 2 other |
| Over-asking, 5 points | `... build.py OUT --points .../overasking.json` | R171 (SV63): 15 of 15 |
| Router, 21 + 18 replies | `experiments/coordination-router-set/run.py OUT --luna-only [--set heldout.json]` | M127: 11/14 and 8/12 right, 0 wrong |

Offline: `uv run pytest -q` in `WASEL/` (2,146) and the play runner tests (27).
