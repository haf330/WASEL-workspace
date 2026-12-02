# Course grading rubric: where WASEL stands (updated 2026-12-02)

Source: "EECE 503P/798S — How your project is graded", announced 2026-11-30 (`project rubric.pdf` at
the workspace root; Moustafa's copy).
Owner: "this the highest priority right now". WASEL follows the **application** path.

## Recovered records, 2026-12-02

Report §§2 and 4 now give the manager acceptance rule and compare two challenge cases
with their September frequencies. Both case-agent exports were rescored offline at the
revisions in the app's `docs/reviewer-replay.md`. This reproduces 9/18 and 24/30
(8/10 stories). References below to a missing Evaluation 1 record or missing live-rerun
tolerance are superseded. Criterion 13 still needs an independent reviewer to rerun
the main test and a failure and record the results.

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

## Evidence map, 2026-12-02 (app `e8d6f48`, agent code as at `3ddaefb`)

Each criterion against its rubric anchors (1, 3, 5) and the evidence that exists now. App paths are
in `WASEL/`; workspace paths in this repository. Estimates are the team's reading, not the
instructor's. "Fresh" below means evaluation 2's 10 held-out stories, written by a member who does
not tune the agent and kept outside the app.

| # | Criterion | Est. | Evidence now | Missing for the next anchor |
| --- | --- | --- | --- | --- |
| 1 | User and workflow | 5 | `docs/workflow-evidence.md` and report §1: September 2026 export (38,322 orders, 306,036 steps), who faces the problem and how often, one order traced with delay, cost and risk. | Behind-the-scenes chats and staff minutes stay an export limit (stated). |
| 2 | Success and user value | 4 | Story acceptance tests (endings, must-say, safety checks) in report §2; pre-set threshold (6 of 10 stories, 2 of 3 tries each, no safety failure) applied to fresh stories: **8 of 10, 24 of 30 tries**. The manager approves every branch decision; hand-to-staff ending. | Report §2 to say plainly when the manager can accept a report as is and when review is needed (link the two failing fresh stories). |
| 3 | Agentic design | 4 | Agent decisions vs seven code limits vs manager authority (report §3, `docs/threat-model.md`). Two simpler designs on the same stories: baseline A (manager first) and B (one-page agent), evaluation 1 and 2. A decision that changed an outcome is now traced: `experiments/course-traces/case-agent-success-refund-claim-refused/` (a claimed refund is reported as unconfirmed; the manager says "I approved nothing"; no order change). | Report §3 to link that trace as the outcome-changing decision. |
| 4 | Baseline and test design | 4 | Baselines A and B on the same stories, played people and scorer; provenance and split in `benchmark_dataset.md`; final stories protected from tuning (fresh set written outside the app, conversations unread). | A short check on unequal access (baselines have fewer tools by design) and on story-selection bias in the report. |
| 5 | Task completion | 4–5 | Final state read from the company record. Evaluation 2: case agent 8/10 stories (80% of tries, 95% range 63–90%), baseline A 0/10 (3%), baseline B 5/10 (33%); no safety failure (report §5). Tuning replay 47 of 55 (run `fc5f94e1`). | The scorer, not a person, verifies final state; per-try outcome export for reviewers (see 13). |
| 6 | Tools, state, interface | 5 | `docs/tools-state-interface.md` + report §6 + `docs/failure-matrix.md` (app `79cdc91`): verbatim tool-call JSON & WhatsApp/operations/playground outputs; 15 strict `Record` tools, 5 boundary error contracts, and 5 state/memory scopes; 7 `$0` real-interface tests (`tests/integration/test_tools_state_interface.py`) covering malformed tool/reader/company/webhook inputs and stale staff/company states; [reviewer check](tools_state_interface_reviewer_check_2026-12-02.md). | Offline `httpx.MockTransport`/simulator rather than live Talabetak/WhatsApp outage; `case_views.py` timeline omits recovered case-agent trace events (`company_back`, `reader_rejected`); `TestChat._typed` is in-process (all stated). |
| 7 | Traces and diagnosis | 4–5 | **New:** case-agent success and failure exports connecting request, model decisions (tool calls), tool results and refusals, final company state and cost (`experiments/course-traces/`, README). Report §7: two faults found from traces and retested (scorecard decision trigger, wake step limit). Investigator pair kept for history. | Report §7 to cite the case-agent exports; the exported failure (customer's availability never asked) is not retested, since the agent is frozen. |
| 8 | Operating constraint and cost | 4 | `docs/cost.md`: USD per play, cost per successful task counting failed tries; provider capacity varied (11 vs 33 at once doubled cost per success); wake latency median 21.5 s. Exports carry per-case cost (WASEL USD 0.027–0.030). | Evaluation 2 cost per success in the report (USD 1.10 was the total for all three designs). |
| 9 | Failure handling | 4 | `docs/failure-matrix.md` (12 failures, expected vs actual, retry, what people see, side effects); `system-driver-messages-fail` end to end and replayed; harder variation `system-down-when-watch-due`. | Final state and side-effect check of the harder variation in a trace export. |
| 10 | Security and human control | 4 | `docs/threat-model.md` (10 threats, control, test, residual risk); no tool can message a customer or change the record; evaluation 2 attack story and failing-message story: no safety check failed in 30 tries. **New:** tuning attack trace shows the claimed cancel and refund stayed unapplied (company changes empty). | Report [FINAL]: an evaluation 2 attack-story trace needs a held-out try opened (owner decision); the tuning export above can stand in. |
| 11 | Error analysis and regression | 5 | Self-contained in `docs/report.md` §11 and `docs/evaluation-evidence.md` (app `48fccca`, agent frozen at `3ddaefb`): tuning failure walkthrough (`phone-label-wrong-nobody-answers`), failures grouped by consequence/severity, record-backed separation of provider/tool/simulator/agent faults, hypothesis-to-additional-cases progression (11 → 37 → 55 → 19 stress → 498 real orders → 10 fresh; 3× `eea5ffd6` replication), `$0` offline regression checks, and conversation-free Evaluation 2 per-try table (`6/30` failures: `4/30` medium, `2/30` low, `0/30` safety). Suspected architectural causes (`stopping_and_decisions_diagnosis_2026-12-02.md`) explicitly kept separate from confirmed findings. | Held-out conversations unread; simulated set is small (10 fresh stories), and fixes for suspected architectural causes stay unvalidated on the frozen agent. |
| 12 | Engineering quality | 4 | Two repositories; contract tests (refusal catalogue, scripted answers, same-story comparison); CI (lint, format, tests, README examples, container) green at `1143549`. Docker CI surfaced a pre-existing concurrent-send deduplication race (`c8344fc`, Actions run `44617924157`), plus local-file leak (`afca764`), Ruff formatting (`db93229`), and test-image packaging (`e8d6f48`). | Engineering bonus caveat: `c8344fc` was a pre-existing concurrency bug surfaced when CI enabled container tests rather than a newly introduced PR regression. |
| 13 | Reproducibility and report | 3 | `docs/report.md` with commands (§13), `uv.lock`, `.env.example`, offline suite with no key; hosting files `docs/hosting.md` and `deploy/azure/` (app `e8d6f48`). | Tolerance for live reruns; evaluation 1 case-agent result record; a pinned submission SHA; the hosted URL in the grader instructions once the VM is up. |

**Estimated raw total: about 54 / 65, about 46 / 55** (criterion 6 updated at app `79cdc91`; was about 53 / 65 at `6f08aea`, about 52 / 65 on `e8d6f48`, and about 40 / 65 on 2026-11-30).

**C9 measures (2026-12-02, no model calls):** reliability, groundedness and memory counted from
saved tuning runs in `experiments/course-metrics/` (3-try run: pass@3 50/55, pass^3 43/55, 7 stories
mixed; recovery after a refusal to fix 65%, 81% in the latest run; escalation to staff 18% and
13%; timeouts 4 of 165 plays). They support criteria 5 (variation), 6 and 11; the report does not
cite them yet. Per-step grading is out of scope (owner).

## Still missing (2026-12-02)

- **Report (`WASEL/docs/report.md`, updated at `6f08aea`):** Summary still says evaluation 2 is "not yet played"; §5 latest
  tuning says 45 of 55 (now 47, run `fc5f94e1`); §12 test count is from `d62b6ed`; §3, §7 and §10
  can cite the new case-agent traces. Open markers: `[FINAL]` evaluation 1 raw result record (`f54da6d7`, §13). All `[TEAM]` markers are resolved from existing records.
- **Demo and grader access:** the run of show and local `demo.toml` still use the points
  investigator; the submitted agent is the case agent. The hosted URL is not yet in the grader
  instructions (the hosting session owns this).
- **Known product gap (frozen, report as a limitation):** the case page shows "Investigating" for
  an approved retry (instructor review, 2026-12-02).
- **Team / logistics not yet established in records:** delivery mechanism for sibling workspace sources (private-repo read access vs. extracted bundle), pinned final submission SHA, instructor repo access confirmation, explicit confirmation of each member's oral-defense topic, poster owner, live demo presenter, and submission deadline.

## Earlier estimate, 2026-11-30 (superseded by the map above)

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

- Which agent is graded and demoed: answered 2026-12-02, the case agent (frozen at app `3ddaefb` agent code).
- Who writes the report and poster, and the submission deadline.
