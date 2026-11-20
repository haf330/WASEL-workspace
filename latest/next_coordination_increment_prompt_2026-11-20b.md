# Next coordination increment — watch a decision given during a manager task

Draft, 2026-11-20, after M147. Copy the prompt below into a new session.

```text
Watch a manager decision given while a manager task is open, the same way M147 watches
other decisions.

Start from the app and workspace `main` commits that record M147 (see the M147 entry in
`latest/team_handoff.md`). If either is not on GitHub yet, stop and tell me. Read
`AGENTS.md`, `latest/team_workflow.md`, `latest/team_handoff.md`, M131, M142, M146 and M147 in
`latest/stage4_coordination_discussion.md`, and the M147 verification in
`experiments/coordination-runs/offline/2026-11-20-M147-decision-watch-without-actors.md`.
Check both repos and keep local tags and untracked files. Record the intention, the
reservation and ledger entry M148, then commit and push them before you edit the app.

The problem: when the manager first gives the agent a task ("ask the driver whether he can
come back tomorrow") and later decides, `_decision_after_task` in
`investigation/agent.py` reads the decision, sends the decision messages and closes the case
at once when nobody must act. M147 fixed this only for a decision that answers the report
directly (`_after_report` in `investigation/base.py`). On the task path the task was stored
as the proposal's decision (`record_decision` with `decline`), so the later decision has no
proposal of its own. As a result, the watch, the check time and the follow-up (which all
read `tools._proposal().decision_words`) would use the task words, and `_loop` sends a case
with a manager task to the investigation stage, not to the decision watch.

The rule (M147): an approved step stays planned until the company record shows it.
- Approve or change after a task, nobody must act: send the decision messages, then start
  the same watch and check. Close only on a newer company step showing the decision.
- Someone must act: the same yes/no follow-through and watch as the direct path.
- Decline or takeover after a task: close at once.
- First explain how the decision should be stored so the watch, the step reader, the
  follow-up and the reports all see the manager's decision words, not the task. Propose the
  smallest change, with the choices that change behavior, and wait for my answer before
  editing product code.
- Reuse `_start_decision_watch` and the existing watch. Do not build a second one. Fixes must
  be general, not tailored to one example.

Verify offline in the scripted simulator:
1. Task, then a branch-owned decision: the case stays open, the watch and check time come
   from the manager's decision words, a newer step showing it closes the case, and an
   overdue check starts the normal follow-up (driver or branch staff asked, new report, no
   request for the merchant to act).
2. Task, then a decision someone must act on: the yes is asked and the watch starts on it.
3. Task, then decline or takeover: closes at once.
4. Re-run the M147, M146, direct-driver, early-warning and R196 tests.
Quote every message the agent sends word for word. Run the full suite before committing.

No live model calls. A paid replay needs my separate approval, with the number of calls and
the rough cost. The extra driver question at setup stays separate.

Save the verification results. Update the affected docs and handoff, keeping entries short
and not copying a paragraph into several files. Commit and push the app and workspace
separately in my name only, with no co-author or "generated with" lines. Then check both
remote refs. After each step, tell me in plain words what happened, why, and what's next.
```
