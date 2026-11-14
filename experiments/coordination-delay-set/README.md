# Delay question set (DRAFT)

The small delay question set required by M87, drafted after the delay plays R150, R155 and
R156. Eight frozen decision points; each asks the decider for its next action at one moment of
a saved play. Labels are **DRAFT** until the owner approves them. Nothing has been run against a
model and nothing is scored.

- `points.json`: for each point, the events up to that moment (the agent's actual questions and
  the people's actual words), the situation, and draft acceptable/unacceptable actions.
  SHA-256 `5bd9c6bdb512a1e3431d99f7ab076652c9bc499a96b1d4fae68529029ce55361`.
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
