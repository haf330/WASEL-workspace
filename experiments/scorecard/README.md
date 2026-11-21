# Coordination scorecard

Owner, 2026-11-20: evaluate the coordination agent with a scorecard that is part of one plan with
the operations dashboard (`latest/evaluation_and_dashboard_plan_2026-11-20.md`; design and draft
endings in `latest/scorecard_design_2026-11-20.md`).

- `stories/` — one file per story: the sheet (order, company steps, each person's facts) and its
  expected ending (`ending`, `first_asked`, `not_contacted`, question `budget`, `must_say`,
  `must_not_say`, and a `script` of company events applied when the case reaches a state; a
  script waits `wait_hours` or `wait_until` a Beirut time on the story's start day plus `day`,
  and always waits its full length). Real
  stories can be added or replaced as files. The 23 endings were approved by the owner on 2026-11-21; a new story starts unapproved
  (`approved: false`) until the owner approves it. `build_stories.py` recreated them from the 23 old sheets once.
- `quick_set.json` — the 8 stories of the quick set (standing allowance: up to USD 0.25 before a
  prompt change; full runs only on the owner's word).
- `checks.py` — code checks per try: ending, first person asked, people not to contact, question
  budget (questions before the first report only), not stuck, and rules on every message (no internal ids, plain letters, no system labels
  to people, the manager addressed as "you", no customer contact).
- `runner.py` — plays each story k times with model-played people (M145), moving the clock to
  the next deadline and applying the story's company events, and stopping the people at the
  story's stopping point (`Play.auto(until=…)`); reports pass every try (pass^k),
  pass at least once (pass@k), consistency (same ending, first person asked, people contacted),
  question and cost ranges, and the failed checks.

```bash
uv run --project WASEL python experiments/scorecard/runner.py --stories quick --tries 3          # lists only
uv run --project WASEL python experiments/scorecard/runner.py --stories quick --tries 1 --live   # PAID
uv run --project WASEL python experiments/scorecard/runner.py --stories quick --tries 1 --live --grade   # PAID, plus wording grades
uv run --project WASEL pytest experiments/scorecard/test_scorecard.py -q
```

- `grader.py` — the wording grader (informational, never gating): four pass/fail marks per
  outgoing message, from the closed checklist in `grader_prompt.md` (rubric v2.1). `runner.py
  --live --grade` grades a run's messages right after it and adds a "Wording" table (messages
  passing all four marks and fault codes per story) to `report.md`; see
  `wording_rubric.md`. `rating_page/` builds the calibration rating page; ratings are in
  `calibration_ratings.csv`.

```bash
uv run --project WASEL python experiments/scorecard/grader.py scratch/scorecard/<run>          # lists only
uv run --project WASEL python experiments/scorecard/grader.py scratch/scorecard/<run> --live   # PAID
```

Not yet built: the grader as a gate (after calibration on fresh messages), the 7 "solve it
yourself" stories and 2 twins,
the attack and ambiguous stories, and writing results to the dashboard. Offline tests cover the
report path; the watch and decision paths are first exercised in a live run.
