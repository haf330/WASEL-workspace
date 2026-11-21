# Moving the scorecard into the app — plan, 2026-11-21

**Approved** (owner, 2026-11-21: "Approve all five"): choices C1–C5 as recommended.

Owner, 2026-11-21: "Move it into the app" (stories, checks, runner, test people, grader), so the
operations dashboard reads test results from the app itself; then "Plan all steps first".
Planning only: nothing is built yet. Joins `evaluation_and_dashboard_plan_2026-11-20.md` ("built
once, used in both places") and `scorecard_design_2026-11-20.md`.

## Why

Today the scorecard is workspace tooling in `experiments/scorecard/`, resting on three play tools
(`experiments/coordination-play/`, `coordination-investigation/live_probe.py`,
`coordination-agent/live_probe.py`, about 2,000 lines together). The evaluation plan wants the
same checks on test stories and on real cases, and the dashboard to show test results. Both need
the scorecard inside the app.

## What goes where (choice C1)

| Part | Today | In the app |
| --- | --- | --- |
| Code checks (ending, first asked, not contacted, question budget, must-not-send, min questions, not stuck, message rules) | `scorecard/checks.py` | `wasel_core/evaluation/checks.py`: pure code, no files or network |
| Stories (37, data) | `scorecard/stories/*.json` | `WASEL/evaluation/stories/*.json`, quick set beside them; still one file per story, easy to swap for real ones |
| Story setup on the simulated company, clock moves, company steps | play tools | `wasel_runtime/evaluation/setup.py` |
| Test people (model-played) | `coordination-play/people.py` | `wasel_runtime/evaluation/people.py` |
| Runner (tries, stopping point, scripts, scoring, consistency) | `scorecard/runner.py` | `wasel_runtime/evaluation/runner.py` |
| Wording grader and its checklist | `scorecard/grader.py`, `grader_prompt.md`, `grader.toml` | `wasel_runtime/evaluation/grader.py`, its prompt as an app prompt file, settings in `WASEL/examples/` |
| Run write-ups, calibration messages and ratings, rating page | workspace | **stay in the workspace** (records and planning, not product) |

**Recommended:** as in the table. The workspace `experiments/scorecard/` then keeps only a short
note pointing to the app, and is archived once the app version has matched it in one paid run.
The owner's play tool (`coordination-play/play.py`) keeps working by importing the moved setup and
test people from the app instead of its own copies.

## The steps

### Step 1 — checks into the app (free)

The check functions move to `wasel_core/evaluation/checks.py` with their tests. They work on a plain
summary of a try, so later they can also read a real case (step 5).
**Done when:** the app's tests cover every check; the workspace scorecard uses the app's checks and
its own tests still pass.
**Status: done 2026-11-21** (app commit in the handoff): `wasel_core/evaluation/checks.py` with 6
unit tests (app `c7c6fe7`, full suite 2,575 pass); the workspace copy is deleted and the scorecard imports the app's checks.

### Step 2 — stories, setup, runner, test people and grader into the app (free, then one small paid run)

One app command (choice C2):

```bash
python -m wasel_runtime.evaluation --settings <file> list --stories quick --tries 3
python -m wasel_runtime.evaluation --settings <file> run --stories quick --tries 3 --live [--grade]
```

`list` costs nothing; `run --live` is paid and refuses unapproved stories, as today. Test runs use
their own simulated company and temporary stores, never the real service's data.
**Done when:** the app's offline tests play a report story, a quiet-watch story and the decision
story to their endings with stand-in models (as the workspace tests do now); the moved story setup
is shared by the play tool; then **one paid quick set (1 try, about USD 0.08)** run from the app
gives results in line with the last workspace runs. That run needs the owner's go-ahead.
**Status 2026-11-21: built offline** (app `b5c76d0`, full suite 2,591 pass). `wasel_runtime/evaluation/`:
stories and quick set (package data), `session.py` (story setup and one-process play), `people.py`,
`runner.py`, `grader.py` with `grader_prompt.md`, `__main__.py`; `examples/scorecard-grader.toml`;
16 app tests (report, quiet-watch and decision stories played to their endings; grading;
command). The workspace runner, grader readers and play tool use the app's stories, checks,
setup and people. **Waiting:** the paid confirmation run (about USD 0.08).

### Step 3 — results stored in the app (free)

New tables in the app database (choice C3), written at the end of each run:

| Table | One row per | Holds |
| --- | --- | --- |
| `evaluation_runs` | run | when, story set, tries, live or offline, app version (git commit), agent prompt version, model settings, total cost, status |
| `evaluation_tries` | story try | story, try number, ending, each check's result and detail, questions, people contacted, cost, hours |
| `evaluation_messages` | message sent in a try (only with `--grade`) | recipient, message type, the four wording marks with fault codes and reasons |

Every row is a **test run on simulated stories**; nothing mixes with real cases. The story results
(pass every try, at least once, consistency) are worked out from the tries, so there is one
definition.
**Done when:** a run's results are saved and read back in tests; a database upgrade adds the tables
to an existing database without touching other data; the backup includes them.
**Status: done 2026-11-21** (app `f044d6e`, full suite 2,598 pass). Schema 30: `evaluation_runs`,
`evaluation_tries`, `evaluation_messages` (append-only), `SQLiteEvaluationResults` to save and read,
`wasel_core/evaluation/scoring.py` as the one definition of story and wording results; `run --live`
checks the database of `--settings` before any paid call and saves the run with its commit,
prompt version and models. 7 new tests (read back equals the report, upgrade, backup, early
check, stamp).

### Step 4 — "Test results" on the operations dashboard (free)

A read-only section on `/operations` (choice C4):

- **Latest run:** date, app version, stories passing every try and at least once, consistency,
  cost, and whether wording was graded. Labelled "Simulated test stories, not real cases".
- **Per story:** every try, at least once, failed checks, wording (messages passing all four marks)
  and fault codes.
- **Earlier runs:** the last few runs in one line each, so a change between versions shows.
- A **run page** (`/operations/test-runs/<run>`) with each try's messages and checks.

No button to start a run from the dashboard (runs are paid); that can come later.
**Done when:** the section and run page show a saved run correctly on desktop and phone width, with
tests for the page content.
**Status: done 2026-11-21** (app `cd38be8`, full suite 2,602 pass): `test_results_page.py`, the
section on `/operations` and `/operations/test-runs/<run>`; 4 page tests (empty, latest and
earlier runs, run page with wording marks, local-only, escaped text). Checked in a browser at
desktop and phone width with two offline-played runs: no sideways page scroll; Arabic lines read
right to left. Steps 1–4 are done. **Confirmation run 2026-11-22:** 8 of 9 from the app, USD 0.072, in line
with the workspace runs (`experiments/scorecard/runs/2026-11-22-app-confirmation.md`); the
workspace runner is retired. Step 5 plan: `scorecard_step5_live_checks_plan_2026-11-21.md`.

### Step 5 — the same checks on real cases (later, planned only)

The checks that make sense on a live case (not stuck, message rules, question limits) run when a
case changes; a broken rule adds a "needs you" item on the dashboard. Which checks, and their
limits for real cases, are settled with the owner before building. Not part of this approval.

## Choices to approve

| | Choice | Recommended | Alternative |
| --- | --- | --- | --- |
| C1 | Where each part goes | As in the table above | Keep the grader in the workspace |
| C2 | How runs are started | One app command (`list` free, `run --live` paid) | Keep the workspace command |
| C3 | Where results are kept | New tables in the app's own database, marked as test runs | A separate evaluation database file |
| C4 | Dashboard | Read-only "Test results" section and a run page; no start button | Also a start button (paid runs from the page) |
| C5 | Version stamp | Each run records the app commit, the agent's prompt version and model settings | Commit only |

## What stays the same

- Story endings, checks, budgets and the quick set's allowance (up to USD 0.25 before a prompt
  change) are unchanged; full runs only on the owner's word.
- The grader stays informational until the owner decides otherwise.
- No agent, prompt or product behaviour change, apart from the new tables, command and dashboard
  section.

## Costs and risks

- Steps 1, 3 and 4 are free; step 2 ends with one paid quick set (about USD 0.08).
- It is a large move (about 3,000 lines of workspace code become app code with tests). Done in
  the order above, each step committed and tested on its own.
- Moustafa works in parallel on the agent: each step records a file reservation in
  `workspace_intentions.md` first. The operations page sections he built are not changed.
