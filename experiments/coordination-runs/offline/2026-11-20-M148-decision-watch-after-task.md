# M148 offline verification — watch a decision given during a manager task, 2026-11-20

App `101a20e` (base `fb2a7c7`). Scripted models in the simulator; no paid or live calls. These
checks cover mechanics (record, yes question, watch, check time, close, follow-up path), not
live reasoning or wording.

## What was missing

- When the manager answers a report with a task, `_after_report` records the task as the report's
  decision (`decline`, task words in `decision_words`). The store records a decision only once.
- A later decision read by `_decision_after_task` (`investigation/agent.py`) was never stored.
  With nobody to act it closed the case at once. With someone to act, the closing messages went
  out as plain text (the record said `declined`), so nobody was asked "Will you do this?", no
  commitment or watch started, and the case went back to the investigation with the old task.
- Anything reading `tools._proposal().decision_words` (step reader, follow-up, later reports)
  would have read the task words.

## Fix (owner: "i will be away do what is most reasonable", taken as the recommended option)

- New store call `decide_after_task` saves the later decision as its own decided record: same
  report text, the manager's message and exact words, approved, changed or declined. The task's
  record stays as it was. Saving the same message again returns the same record; it refuses when
  the latest record is not a task or a newer report exists. It clears an old decision check on
  approve or change, as `decide_proposal` does.
- `tools.record_decision_after_task` checks the message is from the report's Branch Manager, came
  after the task and contains the quote, then saves; it clears the manager thread's timers and the
  flag, as `record_decision` does.
- `_decision_after_task` saves the decision, then calls `_carry_out_decision`, now shared with
  `_after_report` (moved out of it unchanged). So: decline or takeover closes at once; approve or
  change with nobody acting starts the existing `_start_decision_watch` from the manager's words;
  someone acting is told through `tell_decision`, which adds the yes question and commitment.
- Because the newest record is the decision, the old task (`manager_instruction`) no longer shows,
  and the existing yes reader, watch, check, step reader, follow-up and "earlier decision" in a
  new report all read the manager's decision words. No second watch was built.

## Results

Story: the R196-style delay. Driver `synthetic:driver-7` says "I still have the parcel.", the
manager gets a report and answers with a task: "Ask the driver whether he can come back
tomorrow." The agent asks the driver, who says "No, I can't come back tomorrow.", and tells the
manager. Then the manager decides. The three M147 tests now run on both paths (decision on the
report, and decision after a task); the after-task runs also check the two records.

1. **Branch plan after a task, handoff seen.** The decision is read by the reader, not the decider.
   Two records: the task (declined, task words) unchanged, and a new changed record with the
   manager's words. Case open, not flagged. `decision_watch_started` at step 1 on the new record;
   `decision_check_set` with `time_words` "tomorrow morning"; one pending check at tomorrow 12:30
   Beirut. No commitments; no "Will you do this?". After "In Warehouse" and "Picked Up", the step
   reader is shown the manager's exact words (not the task) and the case closes on the Picked Up
   step. No decider call.
2. **Branch plan after a task, overdue.** At 12:30 the decider wakes with
   `decided_step_due_no_company_update`, stage `following_up`, and no `manager_instruction`. Its one
   message goes to the driver. After the driver's answer, the new report's `earlier_decision` is
   the manager's decision words, a new pending report reaches the manager, and nothing new goes to
   the merchant.
3. **Decline or takeover after a task** ("No, leave the order as it is.", "I'll handle this one
   myself."): saved as a declined record with the manager's words; the case closes at once; no
   check, no watch.
4. **Someone must act after a task** ("Yes, have the driver return it to Invented Branch by 9 a.m."):
   saved as approved; the driver gets the request plus "Will you do this? Please reply."; one
   awaiting commitment on the new record; no check before the yes. The yes reader is shown the
   manager's words. On "Yes, I can bring it by 9 a.m." the watch starts on the new record with one
   check at 9:30. Case open.
5. **Store.** Saving the same decision message again returns the same record (still two records);
   a different message refuses ("a newer report exists"); a decided record cannot be used as a task.
6. On the old code all five after-task tests fail (no decision record is saved); the on-report
   tests pass on both.

Changed test: `test_a_manager_decision_after_a_task_closes_the_case` (approve, nobody acts) is now
`..._tells_everyone_and_is_watched`: the case stays open with a watch.

Re-run and passing in the full suite: M147 (on-report), M146 and R196 decision wording, direct
driver request (`return-to-branch`, `prepare-for-pickup`), early warning (`early-approval`,
`approval-after-check`), routine driver update, role-name refusals.

Full suite on Windows, Python 3.12, with `PYTHONUTF8=1`: 2,566 passed (18 min). UTF-8 mode
avoids the known Windows-only encoding failure in the untouched `coordination/entry.py` test
noted for M147. Ruff check and format pass.

## Every message, word for word

All after-task runs share this opening (order number differs per run). The simulator adds the
"SIMULATED - no real delivery" first line. The writer and translator are scripted: the writer
sends its brief's `need` (or the decider's question), the translator returns "ترجمة 1".

To `synthetic:driver-7`:

```text
SIMULATED - no real delivery
Order SIM-92e365093f1c4732abb27a2698258d96-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Hello, this is WASEL. Please check the order details and tell us if anything is wrong:
• Customer: Invented Customer
• Phone: 03 111222
• Address: Invented street
• Amount to collect: 10 USD

What happened?

— — —

مرحباً، معك WASEL. يرجى التحقق من تفاصيل الطلب وإخبارنا إن كان فيها أي خطأ:
• الزبون: Invented Customer
• الهاتف: 03 111222
• العنوان: Invented street
• المبلغ المطلوب: 10 USD

ترجمة 1
```

From `synthetic:driver-7`: "I still have the parcel."

To `synthetic:delivery-manager` (scripted report fields):

```text
SIMULATED - no real delivery
Order SIM-92e365093f1c4732abb27a2698258d96-000001 · Invented Customer
Delivery delay · تأخير التوصيل

What happened: Calls at 10am; the customer cannot take calls before 5pm.
Agreed next step: Delivery on this trip was agreed.
Suggestion: Arrange a delivery the two limits allow.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

From `synthetic:delivery-manager`: "Ask the driver whether he can come back tomorrow."

To `synthetic:driver-7`:

```text
SIMULATED - no real delivery
Can you come back with the parcel tomorrow?
```

From `synthetic:driver-7`: "No, I can't come back tomorrow."

To `synthetic:delivery-manager`:

```text
SIMULATED - no real delivery
The driver said: No, I can't come back tomorrow.
```

### Runs 1 and 2: branch-owned plan after the task

From `synthetic:delivery-manager`: "Our branch staff will pick it up from the driver this
afternoon and give it to another driver tomorrow morning. Order unchanged."

To `fixture-merchant-sender`:

```text
SIMULATED - no real delivery
Order SIM-92e365093f1c4732abb27a2698258d96-000001 · Invented Customer
Delivery delay · تأخير التوصيل

Branch staff will collect the parcel from the driver this afternoon and hand it to another driver tomorrow morning. The order will not change.
```

To `synthetic:driver-7`:

```text
SIMULATED - no real delivery
Branch staff will collect the parcel from the driver this afternoon and hand it to another driver tomorrow morning. The order will not change.
```

Run 1 sends nothing more; it closes on the Picked Up step.

Run 2, after the 12:30 check, to `synthetic:driver-7` (the scripted decider's question):

```text
SIMULATED - no real delivery
Did branch staff collect the parcel from you yesterday afternoon?
```

From `synthetic:driver-7`: "Nobody from the branch came. I still have the parcel."

To `synthetic:delivery-manager` (scripted new report):

```text
SIMULATED - no real delivery
What happened: Branch staff did not collect the parcel as decided.
Suggestion: Decide how the parcel reaches another driver.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

### Run 3: decline and takeover after the task

From `synthetic:delivery-manager`: "No, leave the order as it is." (decline) or "I'll handle
this one myself." (takeover). Both then send the same two messages, and the case closes.

To `fixture-merchant-sender`:

```text
SIMULATED - no real delivery
Order SIM-d48a67a138164182a2c2231a26f0ea4d-000001 · Invented Customer
Delivery delay · تأخير التوصيل

The Branch Manager will handle this.
```

To `synthetic:driver-7`:

```text
SIMULATED - no real delivery
The Branch Manager will handle this.
```

### Run 4: a decision someone must act on, after the task

From `synthetic:delivery-manager`: "Yes, have the driver return it to Invented Branch by 9 a.m."

To `synthetic:driver-7`:

```text
SIMULATED - no real delivery
Please bring the parcel to Invented Branch by 9 a.m.

Will you do this? Please reply.
```

From `synthetic:driver-7`: "Yes, I can bring it by 9 a.m.." (the test's scripted reply; the
double full stop is in the test text). No further message; the 9:30 check is pending.

## Limits and open items

- Scripted models only. Live wording and the live reader's `latest` after a task are untested; a
  paid replay needs owner approval.
- The follow-up guidance not to ask the merchant to act is still a prompt rule; no code refuses it.
- An unclear manager reply during a task still goes to the decider (unchanged, by choice).
- A "decline" that still names someone to act keeps the direct path's behaviour: messages are
  sent, no close, no watch.
- The task question, the manager update, the follow-up question and the new report carry no order
  label (existing NC7 rule: only a person's first message about a case is labelled).
- The extra driver question at setup stays separate.
