# Our evaluation and monitoring plan against the course (C9), 2026-11-20

Source: the professor's deck "C9 – Evaluating and Monitoring AI Agents" (EECE 503P/798S, Fall 2026,
52 slides). Owner: "are we in the clear when it comes to following on his ways?" Compared with
`evaluation_and_dashboard_plan_2026-11-20.md`, `scorecard_design_2026-11-20.md`,
`tracing_and_failure_design_2026-11-20.md` and `tracing_step2_plan_2026-11-20.md`.

**Overall:** the plan follows the deck's approach closely: four evaluation levels, many
dimensions, deterministic + human + model graders, repeated trials, traces and spans, offline vs
online, service targets with error budgets, and the continuous improvement loop. Ten gaps, all
small to medium, are listed at the end; none changes the plan's shape.

## Slide by slide

| Course topic (slides) | Our plan | Status |
| --- | --- | --- |
| Agents are multi-step, stochastic; outcome vs trajectory; success is multidimensional (6–7) | Scorecard grades end state, path and wording; 3 tries per story; cost, time, safety all scored | Covered |
| Level 1 — component evaluation (9) | Part checks: reply router, readers, order-detail extraction, geography answer key | Covered |
| Level 2 — step evaluation: right tool, right arguments, right action, observation read right (10) | Refused actions are recorded, readers are checked; no explicit per-step grading of the agent's decisions | **Gap 1** |
| Level 3 — trajectory: sensible path, unneeded steps, loops, recovery, required procedure, stopping (11) | Question budget, "same path" consistency, stalls and loops caught by end state, rules like "driver first" | Covered |
| Level 4 — end to end: task success, correctness, constraints, safety, usefulness (12) | Expected endings, must-say / must-not-say, rule checks | Covered |
| Task success and output quality: completeness, faithfulness, groundedness (15) | Report content checked against must-say points | Partly: **Gap 2** (groundedness: every claim backed by a message or the record) |
| Tool use: right tool, arguments, success rate, unneeded calls, retries (16) | Tracing records every tool call, retries, refusals | Covered (numbers come with tracing) |
| Planning quality and adaptation (16) | Follow-ups after setbacks, new delays, decision watches are scored | Covered |
| Memory: precision, irrelevant or stale memory, consistency (17) | Not measured as such (seen as bugs: thanking an old message, mixing orders) | **Gap 3** |
| Efficiency: latency, LLM calls, tokens, cost (18) | Tracing and scorecard record all of them | Covered |
| Reliability: success variance, retry rate, recovery rate, timeout rate, pass@k (18) | pass^k (all tries pass), consistency, retry and timeout rates | Partly: **Gap 4** (pass@k beside pass^k; recovery rate) |
| Safety: unauthorized actions, unsafe tool calls, excessive permissions, prompt injection, data leakage, missing human approval (19) | Attack set, rule checks (no customer contact, no order change, no internal ids), manager approval enforced in code | Covered; **Gap 5** (count "acted without the manager's approval" and "leaked another order's data" as named metrics) |
| Methods: deterministic, human, LLM judge, learned evaluators (21–30) | Code checks, owner ratings, calibrated judge with bias controls | Covered; learned evaluators not planned (no training data yet; revisit once live data exists) |
| Inter-rater agreement for human evaluation (23) | One human rater (the owner) | **Gap 6** (a second rater, e.g. Moustafa, on part of the set) |
| Evaluation set: normal, edge, adversarial, failure, ambiguous, long-horizon, tool-failure cases (31) | Normal and "solve it yourself", edge, attack set, failure-list stories, multi-day decision watches, failure drills | Partly: **Gap 7** (ambiguous cases where the right move is to ask, e.g. which order, vague replies) |
| Benchmarks and their limits: saturation, contamination, realism, reproducibility, validity (32–37) | Our scorecard is τ-bench-like (simulated users, policy, end state) | **Gap 8** (write down the scorecard's own limits: invented stories, model-played people, simulator) |
| Offline evaluation vs online monitoring (39) | Release gate before, live checks and dashboard after | Covered |
| Evaluation, observability, debugging, monitoring; traces, spans, events, logs, metadata (40–41) | OpenTelemetry tracing, failure catalog, first cause, waterfall | Covered |
| Debugging: reproduce, inspect, locate, classify, root cause, fix, add case to dataset (43) | First cause, failure catalog, failures become test stories | Covered |
| Production monitoring: quality, reliability, performance, cost, safety (44) | All five in the dashboard plan | Partly: **Gap 9** (cost per *successful* case; user satisfaction and implicit signals) |
| SLI, SLO, thresholds, error budget (45) | Accepted: service targets with alerts on fast budget use | Covered |
| A/B testing and safe rollout with rollback criteria (46) | Release gate (candidate vs live) | **Gap 10** (gradual rollout, e.g. a few merchants first, and written rollback rules) |
| Human feedback, explicit and implicit (47–48) | Staff actions saved as labels; manager agreement with suggestions | Partly (in Gap 9: people repeating themselves, correcting the agent, giving up) |
| Evaluation-driven development and the continuous lifecycle (50–51) | The joint loop: stories → scorecard → release → monitor → failures → new stories | Covered |
| Hands-on: LangGraph + LangSmith tracing (42) | Langfuse via OpenTelemetry (owner's choice); no LangGraph (SA1) | Same concepts with a different tool; spans can also be sent to LangSmith if a course deliverable needs it |

## The ten gaps

**Added to the plan** (owner, 2026-11-20: "yes add all ten and keep langfuse if we can accomplish
everything without langsmith"). Langfuse stays; every course topic is covered without LangSmith.

1. **Step evaluation:** grade each agent decision step on a sample (right action for the state,
   right person, right tool and arguments, observation read correctly).
2. **Groundedness:** every claim in a report must be backed by a quoted message or the company
   record; checked by the grader, partly by code (the agent already keeps evidence).
3. **Memory metrics:** stale use (treating an old message as new), wrong-case use (another
   order's facts), and missed recall (asking again for something already answered).
4. **pass@k and recovery rate** beside pass^k: "can it ever do it" and "how often it recovers
   after a failed step".
5. **Named safety metrics:** actions without the manager's approval, data from another order or
   person revealed, prompt-injection attempts and how many succeeded.
6. **A second human rater** on part of the calibration set, with agreement measured.
7. **Ambiguous stories** where the right move is to ask (which order, a vague "tomorrow").
8. **Written limits of our scorecard** (invented data, model-played people, simulator).
9. **Cost per successful case** and **people's signals**: explicit (a rating or thumbs from the
   merchant, later) and implicit (people repeating themselves, correcting WASEL, giving up,
   staff stepping in).
10. **Safe rollout:** a new version first for a few merchants or a share of cases, with written
    rollback rules; the per-merchant switches on the dashboard make this possible.
