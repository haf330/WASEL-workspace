# M149 offline verification — three fixes from R197–R198, 2026-11-20

App `9179403` (base `101a20e`). Scripted models in the simulator; no paid or live calls. Owner: "Fixes 1, 3
and 4" of the list in the handoff's M148 replay entry.

## Fixes

1. **No second report during a manager task (R197).** While `manager_instruction` is set the
   decider's view leaves out `report_required`, and `_act` refuses a `report` step with "The Branch
   Manager already has your report and gave you a task (manager_instruction): do what they asked
   and tell them the answer. Do not report again." `decide.md` adds "they already have your report,
   so do not `report` again". `require_delay_report` is not reached on a refused report.
2. **No M32 nudge on a watched decision (R198).** `_tool_wait` skips "Nobody has been asked to act
   on this decision…" once `_decision_watch()` shows the decision's watch started.
3. **Follow-up report names the earlier decision (R198).** `write_report.md`, R179 rule: name the
   decision in a few words (who was to do what, and when), not just "your plan" or "your
   direction". Placed in `cause` ("What happened"), not "Agreed next step": `delay.json`
   `write_report_0` keeps a step that fell through out of that line.

## Results

- `test_a_report_during_a_manager_task_is_refused_and_the_decision_is_read_after_it`: first
  report with `cannot_or_silent`; manager task; driver answers; the scripted decider tells the
  manager, then tries `report`. All three views carry `manager_instruction` and no
  `report_required`; the third shows the refusal in `not_done`; no second report is written and
  the only record is the task. The manager's branch plan is then read after the task
  (`open_decision_after_task`, no decider call) and saved as its own record.
- `test_a_watched_plan_follow_up_waits_without_the_who_acts_nudge` (on the report and after a
  task): at the overdue check the decider asks the driver and waits; the wait is accepted at once
  (exactly two decider calls) and no trace event carries the nudge.
- On the old code (fixes 1 and 3 reverted, tests kept) all three tests fail.
- Fix 4 is a prompt sentence; scripted models cannot test it. The existing overdue test still
  shows the writer receives `earlier_decision` with the manager's words.

Full suite on Windows, Python 3.12, `PYTHONUTF8=1`: 2,569 passed (19 min), before rebasing onto
haf330's `fe427a8` (failure-code catalog, new files only). After the rebase the catalog test and
`test_investigation_delays.py` pass (66). Ruff check and format pass. App commit `9179403`.

## Limits

- No live call. Fix 4 and the `decide.md` sentence are untested with the real model; fix 1's
  refusal is enforced by code whatever the model chooses.
- A refused report means new facts found during a task reach the manager only by `tell`.
- Fix 2 (whether the person a parcel is collected from must act) remains the owner's call.
