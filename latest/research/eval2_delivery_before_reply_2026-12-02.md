# Evaluation 2 delivery before the reply — 2026-12-02

## Simulator delivery after handoff

The order was delayed at 13:00 Beirut time and the case opened at 13:02. The first manager
messages in the three archived tries went out at 13:04:08, 13:03:20 and 13:03:07. Each try
handed off to staff around 13:05–13:06 with no recorded delivery. The story schedules the
delivery at 13:20. Its `wait_until 13:21` runs one minute early by the runner's existing margin.

The offline replay reproduced the early stop. `runner._play` returns on an agent-initiated
handoff before it next considers the phase-based story script. Applying the same company update
at 13:20 after the stopped play successfully records `Delivered`. The record can advance after
handoff if the event is supplied. The scorecard ended before it supplied this one.

## Manager and WASEL record consistency

At the early report, WASEL reads `Delayed`. The manager prompt already offers the answer that the
record shows delivery. That answer is tied to the question about the order, with no time or
record condition. The manager role reads its sheet and the conversation. WASEL reads the
simulator's order history. The replay checked both views at the same simulated time.

For a future benchmark version, tie the manager's reply to the order state at the time of the
reply. Schedule the driver-recorded delivery independently of the case phase if the benchmark
needs to observe it after handoff. Keep the early escalation and handoff visible in the score.
The original story, archived tries and 0/3 result remain the historical evaluation.

## Short-watch prototype

The probe temporarily admits the story's refusal label to the existing quiet-watch path and
sets a 30-minute timer in the test process. The watch closes on `Delivered` with zero messages
or reports. In the no-delivery control, it times out and the scripted agent can report.
A separate control writes `Delivered` while the model drafts its report. The existing fresh
history read holds the draft, then the scripted agent closes on the company step.

Thirty minutes is a trial value. The existing policy treats this refusal label as high risk,
and the probe temporarily admits it without an age guard. Before proposing a production change,
specify when a recent first delay qualifies and check the cost of waiting on unresolved refusals
and cases with a new delay or cancellation request. The probe covers a company change during
model drafting. The subsequent review-to-send interval is outside that check.

## Reproduce

Use the application test environment with `WASEL/src` and `WASEL/tests/integration` on
`PYTHONPATH`. Run `python -m pytest -q experiments/scorecard/test_delivery_before_reply_probe.py`
from the workspace. The probe uses local simulated orders, fixed message replies and a scripted
agent. It requires no provider calls. The app base was `347e895`. The runner, people, session
and case-agent paths exercised here match the frozen `3ddaefb` revision.

Verification passed all 4 probes, 3 existing case-agent play tests and 16 existing delay-triage
tests. Ruff lint and format checks passed for the probe.
