# Delay question set

The small delay question set required by M87, drafted after the delay plays R150, R155 and
R156. Eight frozen decision points; each asks the decider for its next action at one moment of
a saved play. Labels were **APPROVED** by the owner on 2026-11-15 (M112). Nothing has been run against a model
and nothing is scored; running needs its own go-ahead.

- `points.json`: for each point, the events up to that moment (the agent's actual questions and
  the people's actual words), the situation, and draft acceptable/unacceptable actions.
  SHA-256 `4f60c10ee9c52066b8575163f6f7b7e5b46e1153f04fc1c728335dabd978d942`.
- `build.py OUTPUT` replays each point through the application's investigator with scripted
  models and saves the decide input right after the last event to `OUTPUT/inputs.json`. No
  provider calls; use an ignored `scratch/` path. Rebuild after any runtime change.
- `review.md`: the labels in plain form and the open questions for the owner.

Event kinds: `agent` (the agent's asks, then it waits), `reply`, `agree` (scripts the agent's
saved quiet-wait agreement quoting a reply) and `step` (the play's company observation, then a
wait for the timeline check). Earlier agent steps are scripted, so their notes are placeholders.

Once labels are approved, the existing runner can call the decider on `inputs.json`
(`experiments/coordination-chain/open/question_set/run_set.py` needs its points path pointed here,
or a small copy). Running needs a separate owner authorization of the number of calls.

Built 2026-11-15 on application `3a01124`: 8 inputs, sha256 `440d2a53453c`, no provider calls.

## R158, 2026-11-15

First run (M113): 8 × 3 decide calls via `question_set/run_set.py --points` on `3a01124`.
20 acceptable, 4 other (read-only order_details checks in DL05 ×3 and DL08 ×1), 0 unacceptable.
USD 0.014404420. See R158's review and grades.

## M114 regrade of R158, 2026-11-15

The owner accepted harmless read-only checks (M114). Under the updated labels the four R158
"other" decisions (read-only order_details checks) are acceptable: 24 of 24. The original
grades stay in `grades.json`; the regrade is `grades_m114.json`.

## Over-asking points and fix (M132), 2026-11-15

`overasking.json` adds DL09–DL11 (from R159–R164) and held-out DH01–DH02. Build with
`build.py OUT --points overasking.json`. Baseline R165 on `bce780f`: 10 acceptable, 3
unacceptable, 2 other of 15. After the delay-card change (app `fae5255`), R166: 13 acceptable,
2 unacceptable (DL09 and DL10 once each); held-out 6 of 6. Old set R167: 24 of 24. Bar (zero
unacceptable) not met.
