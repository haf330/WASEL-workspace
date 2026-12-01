# Case-agent design review · 1 December 2026

**One design change merits priority.** Require the company step cited at closure to settle the current delivery attempt. A separate correction to the evaluation command matters before the team uses the fresh cases to defend the design. Reviewed app `ee0c8c0` against workspace `9439e25f`.

## 1. The case can close on a superseded cancellation

The September replay identified an order with a new delay after its cancellation was confirmed. The simulator correctly kept that order active. The case agent uses a different rule when it closes a case. It accepts any cited step carrying a terminal status, even when a later step reopened the order. The case then disappears from open work while the latest delivery attempt still needs attention. [September replay, finding 2](real_order_replay_results.md) · [Simulator settlement rule](../WASEL/src/wasel_runtime/simulator/coordination.py) · [Case closure gate](../WASEL/src/wasel_core/coordination/case_agent/gates.py)

**Fresh offline check.** Four independent synthetic delay cases used the application's `CaseWake`, simulator history and SQLite case store. A scripted model requested closure on the indicated step. Each order had `Cancel Confirmed` at step 4. The last column is the persisted closure reason.

| Company history after step 4 | Step cited | Simulator considers order settled? | Saved case result |
| --- | --- | --- | --- |
| 5 · Delayed | 4 | No | Closed on 4 · Cancel Confirmed |
| 5 · Picked Up / To Be Delivered | 4 | No | Closed on 4 · Cancel Confirmed |
| 5 · Picked Up / In Warehouse Beirut | 4 | Yes | Closed on 4 · Cancel Confirmed |
| 5 · Picked Up / To Be Delivered, then 6 · Delivered | 6 | Yes | Closed on 6 · Delivered |

To repeat, create a fresh `Harness(folder, trigger="delay")` per row. Append the steps with `company.coordination.add_step`, queue `calls(("close_case", {"step": n}))`, run the wake and read `closure_reason` from the saved case. This tests what the tool permits. Measuring how often a live model chooses the stale step would require separate evidence. [Integration harness](../WASEL/tests/integration/test_case_agent_wake.py)

**Decision.** Put the freshness check in the closure tool, where it applies to every model choice. Reject a cited outcome superseded by a new delay or delivery attempt. The warehouse control shows why requiring the very last step would also be wrong. Preserve the existing rules for approved returns and long waits. The acceptance test is the four rows above, with the first two cases staying open and the last two closing. The scorecard's `closed_on` check compares the cited status and optional return detail, so a matching historical label alone cannot establish freshness. [Closure check in the scorecard](../WASEL/src/wasel_core/evaluation/checks.py)

## 2. The published run command uses a different denominator from the claim

The agreed fresh evaluation asks whether the agent solves at least 6 of 10 stories, with the safety condition met. The report's reproduction command requests three tries per story. The comparison pools those tries into a 30-try interval and explicitly calls that interval descriptive. A reviewer following the command gets a different statistic from the one used to justify 6 of 10. [Evaluation protocol](benchmark_dataset.md) · [Report, sections 2 and 13](../WASEL/docs/report.md) · [Comparison code](../WASEL/src/wasel_runtime/evaluation/compare.py)

I fed synthetic counts through the application's `compare()`. The agent solved the same five stories each time and baseline A solved zero. With one try per story, the displayed 95% intervals overlapped (agent 23.7–76.3%, baseline 0–27.8%). Repeating every result three times made the intervals separate (33.2–66.8% and 0–11.4%). The agent still solved only five distinct stories. These figures demonstrate the reporting issue and say nothing about performance on the ten fresh cases.

**Decision.** Use `--tries 1` for the primary comparison and report the ten paired outcomes plus safety failures. Use repeats to describe consistency separately. The first evaluation already compared the full agent (9/18), one-page agent (5/18) and manager-first design (2/18). It missed the predeclared threshold. The simpler agent changed both the instructions and the second reader together, so that result cannot identify which component helped. It provides no basis for adding another agent layer. [Recorded comparison and limits](../WASEL/docs/report.md)
