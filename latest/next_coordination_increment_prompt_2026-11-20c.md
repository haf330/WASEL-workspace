# Next coordination increment — live replay of a decision after a manager task

Draft, 2026-11-20, after M148. Copy the prompt below into a new session.

Why this one: M146, M147 and M148 changed what the decision reader returns (`latest`,
`time_words`, everyday names), the follow-up guidance and the task path. All three are
checked only with scripted models. One live replay shows whether the real models do the
right thing on the new paths before more is built on them.

```text
Prepare, and after my approval run, one live replay of the M148 story: the manager first
gives the agent a task, then decides a plan nobody must act on.

Start from the app and workspace `main` commits that record M148 (see the M148 entry in
`latest/team_handoff.md`). If either is not on GitHub yet, stop and tell me. Read
`AGENTS.md`, `latest/team_workflow.md`, `latest/team_handoff.md`, M146, M147 and M148 in
`latest/stage4_coordination_discussion.md`, the M148 verification in
`experiments/coordination-runs/offline/2026-11-20-M148-decision-watch-after-task.md`,
`experiments/coordination-play/README.md`, the run card
`experiments/coordination-play/delay_second_decision_run_card.md` and the R196 review in
`experiments/coordination-runs/runs/R196-*/review.md`. Check both repos and keep local tags
and untracked files.

Step 1, free: write a run card next to the existing one, using scenario
`d5-delay-holder-cannot-act-manager-decides`, and record the intention. Make no model calls.
- Opening as in R196 until the first report reaches the manager.
- Manager task, typed: "Ask the driver whether he can come back tomorrow." The driver
  answers, typed: "No, I can't come back tomorrow."
- Manager decision, typed: "Our branch staff will pick it up from the driver this afternoon
  and give it to another driver tomorrow morning. Order unchanged."
- Version A: before the saved check, add `In Warehouse` (branch) and then `Picked Up`
  (another driver); advance to the check. The play runner's `step --holder` offers only
  `driver`, `line` and `branch` today. Add an "another driver" holder to the play fixtures
  in this free step, with a test, rather than recording the pickup under the current driver.
- Version B: leave the record unchanged and advance to the check. If the agent asks the
  driver, reply: "Nobody from the branch came. I still have the parcel." Stop once the new
  report reaches the manager.
- Typed replies only, no `auto` players, so both versions start from the same words.
State what counts as correct for each step. At least: the task is read as a task and the
later reply as a decision, not handed to the decider; the decision is saved as its own
record; the merchant and driver updates keep the plan in everyday words, with no "parcel
holder" and no "Will you do this?"; the check time comes from "tomorrow morning" and falls
inside working hours; A closes on the Picked Up step, judged on the manager's words; in B
the follow-up asks the driver or branch staff, does not ask the merchant to act, and the new
report names the earlier decision and the missed collection.

Then ask me for approval with the number of model calls per version, the rough cost (R196:
33 responses, USD 0.019) and what each version adds. Do not start a paid call before my
"yes".

Step 2, after my yes: record the reservation, then run both versions as R-numbered plays on
fresh play folders with `--change` saying what changed and why. Save the exact transcript,
company-record changes, model inputs and final case state, and write each run's
explanation with `run_records.py explain`; run `run_records.py check`.

Review: grade meaning, use of evidence and decision authority; different sensible wording is
fine. For any failure, find the first wrong step and say whether the model got the right
input (code) or misread it (prompt). Do not fix product code in this increment: list each
fix with its evidence and ask me before changing anything. Quote every message the agent
sends word for word.

Update the handoff, intention and M148 ledger entry briefly, without copying a paragraph
into several files. Commit and push the workspace in my name only, with no co-author or
"generated with" lines, and check the remote ref. The extra driver question at setup stays
separate. After each step, tell me in plain words what happened, why, and what's next.
```
