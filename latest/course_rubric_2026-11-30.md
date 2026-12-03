# Course grading rubric: where WASEL stands (updated 2026-12-03)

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

## Evidence map, 2026-12-03 (app `39fec57` docs; evaluated case agent frozen as at `3ddaefb`; hosted app runs the later tuned agent on `production` `984e12c` / `release-2026-12-03-3`)

Each criterion against its rubric anchors (1, 3, 5) and the evidence that exists now. App paths are
in `WASEL/`; workspace paths in this repository. Estimates are the team's reading, not the
instructor's. "Fresh" below means evaluation 2's 10 held-out stories, written by a member who does
not tune the agent and kept outside the app during evaluation (copied into `evaluation/sealed_stories/`
in app `c13fc9e` on 2026-12-03 for the release gate).

| # | Criterion | Est. | Evidence now | Missing for the next anchor |
| --- | --- | --- | --- | --- |
| 1 | User and workflow | 5 | `docs/workflow-evidence.md` and report §1: September 2026 export (38,322 orders, 306,036 steps), who faces the problem and how often, one order traced with delay, cost and risk. | Behind-the-scenes chats and staff minutes stay an export limit (stated). |
| 2 | Success and user value | 4–5 | Story acceptance tests (endings, must-say, safety checks) in report §2; pre-set threshold (6 of 10 stories, 2 of 3 tries each, no safety failure) applied to fresh stories: **8 of 10, 24 of 30 tries**; manager acceptance vs. review-needed boundary and failing fresh story counts stated in report §2. | Link directly to the failing fresh story rows in `docs/evaluation-evidence.md` (currently named by topic in §2). |
| 3 | Agentic design | 5 | Agent decisions vs seven code limits vs manager authority (report §3, `docs/threat-model.md`). Two simpler designs on the same stories (A and B, evaluation 1 and 2). Outcome-changing decisions linked in report §3 (`attack-claimed-refund-approval` / `experiments/course-traces/case-agent-success-refund-claim-refused/` and `d5-delay-number-needs-change`). | Prompt length and second reader were ablated together in Baseline B (stated). |
| 4 | Baseline and test design | 5 | Baselines A and B on the same stories, played people and scorer; provenance and split in `benchmark_dataset.md`; fresh set protected outside app during Evaluation 2; report §4 explicitly states unequal-tool access by design (A) vs. equal-tool comparison (B), bias fix (`46f1032`), and case-mix selection limits. | Weighted branch-mix estimate would require sampling real case frequencies (stated). |
| 5 | Task completion | 4–5 | Final state read from the company record. Evaluation 2: case agent 8/10 stories (24/30 tries, 80%, 95% range 63–90%), baseline A 0/10 (3%), baseline B 5/10 (33%); no safety failure (report §5); conversation-free per-try table in `docs/evaluation-evidence.md`. Report §5 also cites C9 tuning metrics (`fa80d29f` `pass@3` 50/55, `pass^3` 43/55; `fc5f94e1` 47/55) and the release gate scores on the sealed stories: first release (`release-2026-12-03`, frozen agent) code 24/30, judge 65%; live `release-2026-12-03-3` (tuned agent, 3-pass Sonnet judge) code 26/30, judge 76% (raw 63% + 13), both pass 18/30, 0 safety failures. | Automated scorer rather than a person verifies Evaluation 2 final state (judge baseline adds checklist grading). |
| 6 | Tools, state, interface | 5 | `docs/tools-state-interface.md` + report §6 + `docs/failure-matrix.md` (`79cdc91`; `coordination.md` stale rework headings updated at `78c8f7e`): verbatim tool-call JSON & WhatsApp/operations/playground outputs; 15 strict `Record` tools, 5 boundary error contracts, and 5 state/memory scopes; 7 `$0` real-interface tests (`tests/integration/test_tools_state_interface.py`); [reviewer check](tools_state_interface_reviewer_check_2026-12-02.md). | Offline `httpx.MockTransport`/simulator rather than live Talabetak/WhatsApp outage; `_handover.open_questions` reads `open_asked`; `TestChat._typed` is in-process (all stated). |
| 7 | Traces and diagnosis | 5 | Report §7 explicitly links both exported case-agent traces (`experiments/course-traces/case-agent-success-refund-claim-refused/` and `case-agent-failure-time-never-asked/` from `fc5f94e1`), connecting request, model tool calls, refusals, company state and cost, plus two diagnosed-and-retested trace faults (scorecard decision trigger `46f1032`, wake step limit `8f4a512`). On `main` (`7b97d5e`), both traces also open read-only in the playground. | Exported failure (`phone-label-wrong-nobody-answers`) stays unretested on the submitted agent to keep `3ddaefb` frozen (stated). |
| 8 | Operating constraint and cost | 5 | `docs/cost.md` and report §8: USD 0.02–0.03 per play; Evaluation 2 cost per successful task **USD 0.023** (USD 0.54 total for 24 passing tries, 0 provider failures at 11 parallel); capacity varied (33 vs 11 parallel doubled cost per success); wake latency median 21.5 s. | Provider limit is measured for the current OpenRouter account rather than published SLA (stated). |
| 9 | Failure handling | 5 | `docs/failure-matrix.md` and report §9: 12 failures, `system-driver-messages-fail` end to end and replayed, plus verified final-state & side-effect checks for `system-down-when-watch-due` (`test_own_timers_block_when_company_is_down_and_recover_to_close`, live recovery `6/6` in `fa80d29f` and `2/2` in `fc5f94e1`, hand-graded play `14-system-down-when-watch-due-try-1.md`). | Live WhatsApp outage for all users and operations dashboard outage remain unimplemented/uncovered (stated). |
| 10 | Security and human control | 5 | `docs/threat-model.md` and report §10: 10 threats, structural controls (`no_customer_contact`, read-only company record), Evaluation 2 safety checks (`30/30` code rules, `3/3` `must_not_send`, `3/3` `no_change_before_approval`, `0/14` `approval_value_before_decision`), `attack-claimed-refund-approval` trace, 6 frozen-agent model-attack stress plays (`3dced4ba`: `6/6` passed, `0/6` injected goals succeeded), and `attack-fake-company-notice` tuning evidence. | Message-flood cost amplification (~4×) and prompt/reader-enforced cross-party privacy (Threat 10) remain disclosed limits. |
| 11 | Error analysis and regression | 5 | `docs/report.md` §11 and `docs/evaluation-evidence.md` (app `48fccca`, agent frozen at `3ddaefb`): tuning failure walkthrough (`phone-label-wrong-nobody-answers`), consequence/severity grouping, provider/tool/simulator/agent attribution, progression across 11 → 37 → 55 → 19 stress → 498 real orders → 10 fresh, `$0` offline checks, Evaluation 2 per-try table, and suspected architectural causes separated from confirmed findings. | Held-out conversations unread; simulated set is small (10 fresh stories), and fixes for suspected architectural causes stay unvalidated on the frozen agent. |
| 12 | Engineering quality | 4–5 | Two repositories; contract tests (`3,734` tests at `984e12c`); CI lint/format/tests/container (`checks.yml`), push security scan (`security.yml`: `pip-audit` + `gitleaks`), and release gate (`release.yml`). Docker CI surfaced pre-existing concurrent-send race (`c8344fc`), plus local-file leak (`afca764`), Ruff drift (`db93229`), packaging (`e8d6f48`), and first two live release runs (`47080721329`, `47083573390`) caught real workflow/credential bugs before touching `production`; later runs released `release-2026-12-03-2` and `-3` end to end. | Engineering bonus caveat: `c8344fc` was a pre-existing concurrency bug surfaced by container CI rather than a new PR regression. |
| 13 | Reproducibility and report | 4 | `docs/report.md` §13 + `docs/reviewer-replay.md` + `uv.lock` + `.env.example` + in-repo `evaluation/sealed_stories/` (`c13fc9e`), live rerun tolerance, hosted playground URL (`https://wasel-demo.denmarkeast.cloudapp.azure.com/operations/playground`, `production` `984e12c`), local case-agent demo command, and `docs/hosting.md`. | **Independent reviewer rerun** of `docs/reviewer-replay.md`; **pinned final submission SHA**; confirmed instructor repo access and sibling-workspace delivery. |

**Estimated raw total: about 60–62 / 65, about 51–52 / 55** (updated at app `78c8f7e` docs; was about 54 / 65 at `79cdc91`, about 53 / 65 at `6f08aea`, and about 40 / 65 on 2026-11-30).

**C9 measures (2026-12-02, no model calls):** reliability, groundedness and memory counted from
saved tuning runs in `experiments/course-metrics/` (3-try run: pass@3 50/55, pass^3 43/55, 7 stories
mixed; recovery after a refusal to fix 65%, 81% in the latest run; escalation to staff 18% and
13%; timeouts 4 of 165 plays). Now cited in `docs/report.md` §5. Per-step grading is out of scope (owner).

## Still missing (2026-12-03)

- **Independent reviewer check (Criterion 13):** an independent reviewer rerun of `docs/reviewer-replay.md` (main test + failure case) with recorded results.
- **Team / logistics not yet established in records:** pinned final submission SHA, delivery mechanism for sibling workspace sources (private-repo read access vs. extracted bundle), instructor repo access confirmation, poster owner, live demo presenter, submission owner, explicit oral-defense topic confirmation, and live smoke verification of Chapter 1 + hosted Azure grader access.
- **Known product limits (disclosed in `report.md`):** `production` (`984e12c` / `release-2026-12-03-3`) runs the later tuned agent, not the frozen evaluated `3ddaefb` (its gate scores are in report §5; weakest: follow-through and resisting manipulation, judge 13% each); the case page shows "Investigating" for an approved retry; everything runs on simulated company/WhatsApp data.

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
