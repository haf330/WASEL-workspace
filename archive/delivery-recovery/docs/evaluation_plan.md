# Recovery agent: evaluation plan

**Status:** Initial agreed direction; scenario corpus, thresholds, and results are not yet defined.

Compare the incident agent against a nearest-available-driver baseline and a capacity-aware greedy baseline. Run all approaches on the same held-out synthetic incidents, with repeated runs to measure agent variation.

The incident set includes refusals, missing critical facts, simultaneous incidents competing for drivers, unavoidable lateness, tool failures, duplicate events, and malicious driver messages. The prepared live demo is separate from held-out evaluation cases.

Measure recovery completion, missed delivery commitments, time to an approved recovery decision, tool and model cost, and violations of hard rules such as capacity, whole-order assignment, approval, and custody. Use incident traces to analyze failures and explain comparisons.

## Proposed depth test

**Question:** Does an agent that can ask for missing facts, negotiate provisional offers, and replan after new information produce better recovery outcomes than fixed allocation policies under the same time and safety constraints?

Use scenario families that require decisions over time, not only a one-shot driver choice: refusals, delayed or conflicting replies, stale locations, challenged handoff estimates, expiring capacity holds, competing incidents, late deliveries, and failed handoffs. Fix the synthetic fleet and scenario seeds before running held-out comparisons; repeat agent runs to expose variation. Keep the prepared live-demo incident out of the held-out set.

Alongside the two baselines above, run an ablation that removes either clarification or replanning from the agent. This tests whether those behaviors provide value. Track driver-message count and escalation rate as well as the existing outcome, latency, safety, and cost metrics. A system that only succeeds on the prepared walkthrough does not satisfy the evaluation goal.
