# M147 offline verification — watch a decision nobody must act on, 2026-11-20

App `fb2a7c7` (base `8f76238`). Scripted models in the simulator; no paid or live calls.
These checks cover mechanics (watch, check time, close, follow-up path), not live reasoning
or wording.

## What was missing

- `_after_report` in `investigation/base.py` closed the case right after the decision messages
  when nobody had to act. No watch, no check.
- The check time (`_decision_window`) came only from the yes-reader (`read_follow_through`). With
  no one asked, there was no yes, so the manager's own words ("tomorrow morning") were never read
  for a time. `check_time` already handled a given latest time and the 20:30 default; only the
  source of the time was missing.

## Fix

- Approve or change with nobody acting: send the decision messages, then start the existing
  M131 watch and M142 check through one shared `_start_decision_watch` (the same code the yes path
  now calls). Close only on a newer company step the step reader judges as the decision.
- Decline or takeover (`kind: decline`): close at once, as before.
- `read_decision` now gets `now_local` and returns `latest` and `time_words` from the manager's
  words; used only when nobody was asked to act.
- `decide.md` `following_up`: also covers a decision nobody was asked to act on; ask the people
  who hold the parcel, and do not ask the merchant to act.

## Results

Story: the R196-style delay. Driver `synthetic:driver-7` says "I still have the parcel.", the
manager gets a report, then replies with a branch-owned plan.

1. **Branch plan, handoff seen.** Case stays open, not flagged; `decision_watch_started` at step 1;
   `decision_check_set` with `time_words` "tomorrow morning"; one pending check at tomorrow
   12:30 Beirut (12:00 + 30 minutes); no commitments; no "Will you do this?". Then steps
   "In Warehouse" (branch) and "Picked Up" (another driver) are added. At the check the step
   reader is shown the manager's exact words and the newer steps; it says done on the Picked Up
   step; the case closes on that company step. No decider call; no further message.
2. **Branch plan, overdue.** No new step by 12:30. The check wakes the decider with
   `decided_step_due_no_company_update`, stage `following_up`. Its one new message goes to the
   driver. The driver answers; the decider reports; a new pending proposal reaches the manager.
   Nothing new goes to the merchant after the decision update.
3. **Decline** ("No, leave the order as it is.") and **takeover** ("I'll handle this one
   myself."): the case closes at once with the manager's words; no check, no watch.
4. On the old code, runs 1 and 2 fail (the case was closed); run 3 passes on both.

Re-run and passing: direct driver request (`return-to-branch`, `prepare-for-pickup`); early
warning (`early-approval`, `approval-after-check`): 11 a.m. approval, driver confirmation, the
9:30 check cancelled or fired and superseded, the new 11:30 check; routine driver update; R196
same-day and 9 a.m. decisions; branch-owned plan wording; role-name refusals (14 tests).

Changed tests: `test_staff_questions_reply_claims_and_cancellation_report_use_distinct_recipients`
("Keep it active.", nobody acts) now expects an open, watched case. The "replies after closing"
test now closes through a takeover reply instead of an approval.

Full suite on Windows, Python 3.12: 2,559 passed, 1 failed. The failure is
`test_portable_core_does_not_import_runtime_or_company_implementations`: it reads the untouched
`coordination/entry.py` with the Windows default encoding and stops on Arabic text. It passes
with `PYTHONUTF8=1` (as on Linux). Ruff check and format pass.

## Every message, word for word

All runs share the opening (order number differs per run; it is shown as in run 1). The
simulator adds the "SIMULATED - no real delivery" first line to every message. The writer and
translator are scripted: the writer sends its brief's `need`, the translator returns "ترجمة 1".

To `synthetic:driver-7`:

```text
SIMULATED - no real delivery
Order SIM-93f2d4744edd444db9bd9b17318cb99e-000001 · Invented Customer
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
Order SIM-93f2d4744edd444db9bd9b17318cb99e-000001 · Invented Customer
Delivery delay · تأخير التوصيل

What happened: Calls at 10am; the customer cannot take calls before 5pm.
Agreed next step: Delivery on this trip was agreed.
Suggestion: Arrange a delivery the two limits allow.

What should happen with this order?
Reply "details" for the full report and everyone's exact words.
```

### Runs 1 and 2: branch-owned plan

From `synthetic:delivery-manager`: "Our branch staff will pick it up from the driver this
afternoon and give it to another driver tomorrow morning. Order unchanged."

To `fixture-merchant-sender`:

```text
SIMULATED - no real delivery
Order SIM-93f2d4744edd444db9bd9b17318cb99e-000001 · Invented Customer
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

### Run 3: decline and takeover

From `synthetic:delivery-manager`: "No, leave the order as it is." (decline) or "I'll handle
this one myself." (takeover). Both then send the same two messages, and the case closes.

To `fixture-merchant-sender`:

```text
SIMULATED - no real delivery
Order SIM-d80d1ddbf98c49578b26874c910bbd34-000001 · Invented Customer
Delivery delay · تأخير التوصيل

The Branch Manager will handle this.
```

To `synthetic:driver-7`:

```text
SIMULATED - no real delivery
The Branch Manager will handle this.
```

## Limits and open items

- Scripted models only. Whether the live reader gives the right `latest` from a manager's words,
  and whether the live decider asks the driver or branch staff (not the merchant) when following
  up, is untested. A paid replay needs owner approval.
- The follow-up guidance not to ask the merchant to act is a prompt rule; no code refuses it.
- A decision read while a manager task is still open (`_decision_after_task` in
  `investigation/agent.py`) still closes at once when nobody must act. That path records the
  task as the proposal's decision, so watching it needs a separate change.
- The follow-up question and the new report carry no order label: the existing rule (NC7 in
  `coordination/messages.py`) labels only a person's first message about a case.
- The extra driver question at setup stays separate.
