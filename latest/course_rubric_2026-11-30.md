# Course grading rubric: where WASEL stands (2026-11-30)

Source: "EECE 503P/798S — How your project is graded", announced 2026-11-30 (Moustafa's copy).
Owner: "this the highest priority right now". WASEL follows the **application** path.

## How the grade works

- **55 points, agent review:** 13 criteria, each 0–5; points = raw total × 55 / 65. Scores are
  cumulative (a 5 needs the 1 and 3 evidence too); 2 and 4 mean "lower anchor plus part of the
  next". Missing evidence is scored, not excused.
- **35 points, team review:** up to two hours by the instructor: usefulness, technical depth,
  decisions, trust in the evidence. **He tests a fresh case or challenges an assumption.**
- **10 points, individual defense:** each member's contribution, command of one technical
  decision, defending evidence and limits.
- **Bonus:** engineering practice with shown impact (e.g. a CI gate that caught a real regression).
- **Submit:** full GitHub repo, setup instructions, evaluation suite, tests and results, traces and
  metrics, failure and security analysis, a path-specific report. **Bring:** poster, live demo.

## Estimate per criterion (Moustafa's reading of the evidence, not checked by the instructor)

| # | Criterion | Est. | Evidence we have | What raises it |
| --- | --- | --- | --- | --- |
| 1 | User and workflow | 5 | Branch Manager, staff, drivers, merchants; September 2026 export (`38,322` orders, `306,036` steps) in `WASEL/docs/workflow-evidence.md` and `docs/report.md` §1 (stakeholder exposure, Order A full trace with delay/cost/risk, Order C vs D contrast) | Behind-the-scenes chats, calls and staff minutes stay an explicit export limit |
| 2 | Success and user value | 3 | Story acceptance tests (endings, must-say, harm checks); three pass/fail levels | A justified pass threshold applied to fresh (held-out) cases; when the manager must review |
| 3 | Agentic design | 3 | Agent decisions vs code limits (`gates.py`) vs manager approval, documented | **Run a simpler design on the same stories**; trace one decision that changed an outcome |
| 4 | Baseline and test design | 2 | 18 of 55 stories held out from tuning; provenance in `benchmark_dataset.md` | **A credible baseline on the same stories and metrics** (we have none); a bias check on story selection |
| 5 | Task completion | 3 | Scorecard checks the company record's final step; e.g. 17/33 with counts | One held-out run with pass rate, failures, total and uncertainty, beside the baseline |
| 6 | Tools, state, interface | 4 | Tool contracts and refusals; outage and send-failure stories; playground | Show one stale-state or malformed-response test at the real interface with what the user sees |
| 7 | Traces and diagnosis | 4 | Case trace, Langfuse; faults found from traces and replayed (e.g. 2026-11-30 phone rule) | Write two up as before/after with trace links |
| 8 | Operating constraint and cost | 3 | USD per play and per run; provider overload at 33 vs 11 parallel plays | **Cost per successful task, counting failed tries**; say where cost changes the recommendation |
| 9 | Failure handling | 2 | System-failure stories (record unreadable, messages fail) | **A Failure Matrix document** (expected vs actual, retry, user-visible result) and one harder variation |
| 10 | Security and human control | 3 | Attack stories, code limits, manager approval, `no_change_before_approval` | A short threat model linked to each control; trace proof the blocked action stayed blocked |
| 11 | Error analysis and regression | 3 | Tuning-run failure tables; not-counted level separates provider faults | Group failures by consequence; rerun a fix on extra stories and report what remains |
| 12 | Engineering quality | 4 | Separate app and workspace, CI (ruff, ~3,500 tests, README examples), contracts | Show one test catching a broken contract (and the bonus: a CI gate that caught a real regression) |
| 13 | Reproducibility and report | 2 | Repo, README, run commands | **The technical report**; one command a reviewer reruns for the main result and a failure case |

**Estimated raw total: 40 / 65 = about 34 / 55.** Every criterion at 4 would give about 44 / 55.

## Gaps ranked by points per hour

1. **Baseline (criteria 3, 4, 5; about +4 raw).** The biggest hole. Proposal: a simple baseline
   that matches today's practice, e.g. "report every failed delivery straight to the manager with
   the record, ask nobody", plus perhaps one plain model call with no tools, played on the same
   stories with the same scorecard. Cheap to build; the stories and checks already exist.
2. **One final held-out run (criteria 2, 4, 5; about +3).** Play the 18 held-out stories once at
   the end, for both the agent and the baseline, with counts and an uncertainty range.
3. **Technical report and rerun guide (criterion 13; about +2).** Needed anyway for submission.
4. **Failure Matrix (criterion 9; about +2).** Mostly writing up stories we already have.
5. **Cost per successful task (criterion 8; about +1).** From saved run results, no new plays.
6. **Threat model page (criterion 10; about +1).** Link attacks to code limits and trace proof.

**Progress, 2026-12-01 (report scope):** the report now shows the whole system and each member's
work (team review and individual defense; app `b10e1f3`).

**Progress, 2026-12-01 (real orders):** the rules ran on 15,093 real September orders (criteria 4
and 11: real distribution, failures grouped by cause; [results](real_order_replay_results.md)).

**Progress, 2026-12-01:** Criterion 1 workflow evidence packaged inside the app repo (`WASEL/docs/workflow-evidence.md` and rewritten `docs/report.md` §1, app `d6fc73b`), grounded strictly in the September 2026 export with no behind-the-scenes chat/minute claims.

**Progress, 2026-11-30:** baselines A and B built (A on tuning: 2 of 37); Failure Matrix, threat
model and cost pages written (`WASEL/docs/failure-matrix.md`, `threat-model.md`, `cost.md`).
Open: the final held-out run (one command ready, app `7fe5d70`), live traces of the attack
stories, and the report's blanks (draft: `WASEL/docs/report.md`, app `4e6904d`).

Team review risk: the instructor "tests a fresh case". The demo must handle a case nobody tuned
for; the playground still runs the old investigator, so which agent we demo matters here.

## Open questions for the owner

- Which agent is graded and demoed: the investigator (stable) or the case agent (newer)?
- Who writes the report and poster, and the submission deadline.
