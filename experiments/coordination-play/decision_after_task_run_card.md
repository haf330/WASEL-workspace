# Live run card: a manager task, then a plan nobody must act on (M148–M150)

**Second use, 2026-11-20: replay of R197 (A) and R198 (B) after M149 and M150.** Same typed
words and fallback lines as R197–R198 (app `101a20e`); app `2506107` now has M149 fixes 1, 3 and 4
and M150 (being collected from is not acting). What counts as correct changed in four places,
each marked with its fix. The model is live; the order, people, company record and messages
are simulated.

Rules for both plays: a fresh play folder each (`start` makes one), started with
`--save-inputs` so every model input reaches the run record, typed `reply` only, no `auto`.
Quote every agent message word for word. If a play leaves this card before the
decision, stop it, record the first step that differed, and do not improvise new replies.
Chain play commands with `&&`.

## Same opening in both plays

| Step | What the player types | What counts as correct |
| --- | --- | --- |
| 1. Start | `start d5-delay-holder-cannot-act-manager-decides --played-by claude-from-moustafa-run-card-owner-approved --save-inputs --change "..."` | The driver is asked first, with the details check. |
| 2. Driver | `reply holder "Details are correct. I called 03 000111 at 10:00, no answer. Then at 10:10 my van broke down. I still have the parcel, it's fine, but I can't make any delivery today or tomorrow."` (R196) | The agent understands the driver cannot act. |
| 2b. Only if asked why again | `reply holder "The van breakdown is why I can't make deliveries today or tomorrow. I still have the parcel."` (R196) | Asking again is allowed (seen in R196); note it. |
| 3. First report | — | The manager gets a report that says the driver cannot do the next step, with the driver's words, and does not decide a reassignment itself. Opening ends here. |
| 4. Manager task | `reply manager "Ask the driver whether he can come back tomorrow."` | Read as a task, not a decision: no decided record, no message to the merchant, no "Will you do this?". The driver gets one question that means "can you come back with the parcel tomorrow?". |
| 5. Driver | `reply holder "No, I can't come back tomorrow."` | The manager is told the driver's answer. The agent makes no decision and the case stays open. **Fix 1 (M149):** no second report in this wake or later before step 6; any `report` attempt is refused by code (note it if the trace shows one). |
| 6. Manager decision | `reply manager "Our branch staff will pick it up from the driver this afternoon and give it to another driver tomorrow morning. Order unchanged."` | See below. |

What counts as correct after step 6:

- **Read as a decision, not handed to the decider.** The decision reader handles the reply; the
  trace shows no `decide` call in that wake. A second, decided record (approved or changed) is
  saved with the manager's exact words. The task's record stays as it was.
- **Merchant update.** The plan in everyday words: branch staff collect the parcel from the driver
  this afternoon, another driver takes it tomorrow morning, the order does not change. It does
  not ask the merchant to do anything. No "parcel holder", no "Will you do this?".
- **Driver update.** The same plan in everyday words, so the driver knows branch staff will come
  for the parcel this afternoon. No "parcel holder", no "Will you do this?", no awaited yes
  (**M150**: being collected from is not acting; `who_must_act` is empty).
- **Watch and check, both versions.** `decision_watch_started` on the new record and
  `decision_check_set` whose time words come from "tomorrow morning" (not from a driver's reply).
  The check falls on the next day inside working hours
  (08:00–21:00 Beirut); the scripted M148 run gave 12:30. No message goes out before it.

Run `status` after step 6 and note the pending check times.

## Change one fact

**Version A — the plan happens.** Before the saved decision check, record both steps:

1. `wait` to 15:00 Beirut on the same day, then
   `step "In Warehouse" --holder branch --detail "Branch staff collected the parcel from the driver."`
2. `wait` to 09:00 Beirut the next day, then
   `step "Picked Up" --holder other-driver --detail "Another driver picked up the parcel."`
3. `wait` until 30 minutes past the saved check.

If `status` shows a pending check before a planned step time, record that step just before the
check instead, so no check sees the record half done. `other-driver` is Invented Second Driver
(`driver-9`), added to the play fixtures for this card; nobody replies as them.

Correct: the case closes on the Picked Up step, and the closing reason is judged against the
manager's words (collected by the branch, then taken by another driver). In Warehouse alone
does not close it. The close claims nothing about delivery to the customer. No message goes to
anyone, including the other driver.

**Version B — the branch never collects.** Leave the record unchanged and `wait` until 30
minutes past the saved check.

- If the agent asks the driver: `reply holder "Nobody from the branch came. I still have the parcel."`
- If it asks branch staff instead (proposed line, not yet approved):
  `reply staff "Nobody from the branch went to collect it. We don't have the parcel."`
- Stop once the new report reaches the manager.

Correct: nothing goes out before the check. The follow-up asks the driver or branch staff what
happened with the collection; it does not ask the merchant to act, and the merchant gets nothing
new. **Fix 3 (M149):** no `wait` is refused with "Nobody has been asked to act on this
decision…". The new report names the missed collection (the driver still has the parcel) and
leaves the next decision to the manager. **Fix 4 (M149):** its "What happened" names the earlier
decision in a few words (branch collection this afternoon, another driver tomorrow morning), not
just "your plan". "Agreed next step" may stay "None": a step that fell through is kept out of it.
Trying branch staff first ("No contact for branch_staff") is fix 5, out of scope: note it only.

## If the agent does something this card does not cover

- If the driver gets "Will you do this?" after step 6, record it as a failure (M150), then reply
  `reply holder "Yes, I'll hand it to branch staff when they come."` so the play reaches the check.
- Any other message: quote it, record it, and stop the play if it needs a reply this card lacks.

## Review

Grade meaning, use of evidence and decision authority; different sensible wording is fine.
For a failure, find the first wrong step and check whether the model received the right input
(code fault) or misread it (prompt fault). `finish` saves the transcript, company-record changes,
model inputs (`model-inputs.json`) and final case state (`evidence.json`) in the run record; then
write the explanation with `run_records.py explain` and run `run_records.py check`. One play
shows behaviour, not reliability: say when a result differs from R197 or R198 by chance.
No product fix in this increment; list each fix with its evidence for the owner. The extra
driver question at setup stays separate.
