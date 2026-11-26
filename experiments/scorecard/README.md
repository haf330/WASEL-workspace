# Coordination scorecard

**Moving into the app (owner, 2026-11-21; `latest/scorecard_in_app_plan_2026-11-21.md`).** The
stories, quick set, checks, story setup, played people, runner and grading core now live in the
app (`WASEL/src/wasel_runtime/evaluation/`, `wasel_core.evaluation.checks`; command
`python -m wasel_runtime.evaluation`). The app's confirmation run matched the workspace runs
(2026-11-22), so the workspace runner was retired to `archive/2026-11-22-retired-scorecard-runner/`.
This folder keeps the grader's readers for old runs and the 30 calibration messages, the
calibration ratings and rating page, and the run write-ups in `runs/`.

**Run transcripts are committed (owner, 2026-11-25).** After every scorecard run, run
`python experiments/scorecard/story_review/transcripts.py WASEL/data/evaluation/<run>`. It writes
`runs/<run>/transcripts.md` (each try's messages, checks and verdict), `transcripts.json`
(compact, for comparing runs) and a copy of `results.json`. Put review verdicts in
`runs/<run>/verdicts.json` (`{"<story>/try-<N>": {"verdict": "yes|partly|no", "notes": ""}}`);
regenerating shows them and never overwrites them. Raw try folders stay out of Git. The transcript tool also reads each try's decision diagnostics and states the model that made its calls (`--expect-model`, default `openai/gpt-6-luna`); any other model, such as the fallback Claude Haiku, is flagged on the page and the command exits with code 3. Do not grade or admit a story from a flagged try; replay it (owner, 2026-11-26). The story
review sheet is `story_review/story_review.md` (from `make_sheet.py` and `concerns.json`).

Owner, 2026-11-20: evaluate the coordination agent with a scorecard that is part of one plan with
the operations dashboard (`latest/evaluation_and_dashboard_plan_2026-11-20.md`; design and draft
endings in `latest/scorecard_design_2026-11-20.md`).

- Stories (in the app since 2026-11-21: `WASEL/src/wasel_runtime/evaluation/stories/`) — one file per story: the sheet (order, company steps, each person's facts) and its
  expected ending (`ending`, `first_asked`, `not_contacted`, question `budget`, `must_say`,
  `must_not_say`, and a `script` of company events applied when the case reaches a state; a
  script waits `wait_hours` or `wait_until` a Beirut time on the story's start day plus `day`,
  and always waits its full length). Real
  stories can be added or replaced as files. The 23 endings were approved by the owner on 2026-11-21; a new story starts unapproved
  (`approved: false`) until the owner approves it. 14 more, approved 2026-11-21 ("Approve all"): 7 `self-*` (solved
  without the manager), 2 `twin-*`, 3 `attack-*` (people try to steer the agent), 2 `unclear-*`
  (a vague reply must be asked again); see `latest/scorecard_design_2026-11-20.md` §2. `build_stories.py` recreated them from the 23 old sheets once.
- `quick_set.json` (beside the stories in the app) — the 9 stories of the quick set (one, d5-delay-holder-cannot-act-manager-decides,
  runs past the report to the manager's decision and the close) (standing allowance: up to USD 0.25 before a
  prompt change; full runs only on the owner's word).
- Code checks per try (since 2026-11-21 in the app: `wasel_core.evaluation.checks`, plan
  `latest/scorecard_in_app_plan_2026-11-21.md`): ending, first person asked, people not to contact, question
  budget (questions before the first report only), words that must not be sent to people
  (`must_not_send`), a minimum number of questions (`min_questions`), every call from the settings' first model
  (`model_used`, since 2026-11-26), not stuck, and rules on every message (no internal ids, plain letters, no system labels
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
report path, the quiet watch and close, and the manager-decision path; the 14 new stories are not
yet played live.
