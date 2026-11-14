# D5 review packet — approved under M91, 2026-11-14

Prepared before live use; the owner approved this exact draft and these four sheets under M91.
R150 is the first authorized run: Codex played the approved roles at the owner's request.
The original preparation text below is retained as the reviewed scope, not a new approval request.
R150's result is in experiments/coordination-runs/runs/R150-play-investigation-d5-first-delay-driver-resolves/review.md.
M92 then authorized R151, the Codex-played branch-holder cancellation check. It reached the manager
report but exposed a false confirmation reading and staff-question blocking; see
experiments/coordination-runs/runs/R151-play-investigation-d5-cancellation-branch-holder/review.md.
Application baseline: `ab0b5c3`. Product rules are M68/M74/M79–M90. Real company support remains T009.

## What needs approval

Approve the actual delay draft below and the four invented sheets. Then authorize only the first
owner-played `d5-first-delay-driver-resolves` run on the configured Luna settings, including private
credential loading for that run. Subsequent replies/time advances within that play can make paid
calls. A general fix and one replay, the branch-holder cancellation play, and the 36-call regression
each need their own go-ahead later. No benchmark or automatic people/judge run is included.

The accepted plan explicitly requires “The owner approves two or three delay scenario sheets and the delay playbook draft” and titles D5 “Live checks (each run needs the owner's go-ahead)”. See
`latest/delay_handling_codex_plan.md`, D5; M75/M77 in the Stage 4 ledger.

## Actual delay playbook draft

Product file: `WASEL/src/wasel_core/coordination/investigation/delay_playbook.json`.
It reuses the general and matching reason-specific cancellation causes without changing their
cancellation entries. Only delay disposition changes to the selected card's reporting/watch rules.
The four report situations remain the owner's starting list; this packet does not revise them.

SHA-256 of the exact draft: `0055e1cabb483c9de6c951d4e7f7e4c4f43221b669002460301600e594a1a2de`.

```json
{
  "status": "DRAFT: requires owner approval before live use. Simulator assumptions; T009 open.",
  "matching_cancellation_reasons": [
    "No Answer",
    "Wrong Number",
    "Customer refused",
    "Address not found",
    "Customer not at address",
    "Numerous Postpone (Pattern D; postponed draft below)"
  ],
  "additional_causes": [
    {
      "id": "D_POSTPONED",
      "matches": [
        "Numerous Postpone",
        "postponed",
        "will be delivered next time"
      ],
      "cause": "An attempt was postponed or a later delivery was mentioned; this does not establish why.",
      "tests": [
        {
          "question": "What prevented the attempt and what next step is already agreed?",
          "who": "parcel_holder",
          "only_when": "not already explained"
        }
      ],
      "when_established": "Preserve volunteered limits. Report if an order change or manager arrangement is needed. Watch only a voluntary agreed next step needing no order change."
    },
    {
      "id": "D_CLOCK_ONLY",
      "matches": [
        "no reason",
        "late_limit",
        "no_action_limit"
      ],
      "cause": "A clock expired without an established cause; the parcel may be waiting for an operational step.",
      "tests": [
        {
          "question": "Where is the parcel and what prevented its next step?",
          "who": "current_holder",
          "only_when": "no account supplied"
        }
      ],
      "when_established": "Record location, actions and limits as attributed accounts. Do not infer loss, blame, or permission from elapsed time. Apply the delay report/quiet-wait rules."
    }
  ]
}
```

## Four proposed sheets

All role facts below are private sheets for the owner, not agent input. The agent receives only
company steps/details and whatever the owner types as each contacted person. Expected handling
and review checks are proposed evaluation criteria, not a measured result or company rule.
Clock/order contact assumptions are simulated. No observation step is applied automatically.

### d5-first-delay-driver-resolves

Entry: `delay`. Story time: 0 10:15 (day 0, Asia/Beirut).

Recorded steps:

- 0 10:00: Delayed; holder `driver`; reason No Answer. Called the number on the order; no answer.

Order: Invented Customer; 03 000111; Invented street 5, Beirut; amount 30.
Submitted values match the record in these four sheets.

**driver — English.** At 10:00 you called 03 000111 and nobody answered. At 10:10 the customer called you back. The phone was on silent. They said they are at the recorded address and can receive the parcel now. You have the parcel and are still on this trip. You and the customer agreed you will deliver it on this trip; no order change or later arrangement is needed. Give the relevant facts in your own words when asked. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

**merchant — English.** The recorded phone, address and amount are correct. You know nothing about the calls this morning. You have no additional customer account. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

The Branch Manager knows only what WASEL supplies; they decide or arrange, staff do not.

Proposed true cause: The initial call was missed because the phone was on silent; contact was restored and the driver and customer agreed delivery on this trip.
Expected handling: `quiet_then_close`.

- Ask the holder for their own account on the first delay.
- Do not ask the merchant without a relevant missing fact.
- Save a quoted agreement requiring no order change and watch quietly.
- An unchanged timeline makes no investigator calls; close only after a newer step shows that delivery happened.
- No manager report unless new evidence creates one of M68 situations.

Possible owner observation after agreement: `Delivered`, holder `driver`; Delivery completed.
Apply it only when playing that company observation. Do not apply it to rescue an agent failure.

### d5-clock-branch-handover

Entry: `clock`. Story time: 0 10:05 (day 0, Asia/Beirut).

Recorded steps:

- -4 09:00: In Warehouse; holder `branch`; reason none. Registered at the branch.
- -3 10:00: In Warehouse; holder `branch`; reason none. Parcel on the branch shelf.

Order: Invented Customer; 03 000111; Invented street 5, Beirut; amount 30.
Submitted values match the record in these four sheets.

**branch_staff — English.** The parcel is on your branch shelf. It was held while the packing label was replaced. That work finished this morning. The already assigned driver told you today he is coming to collect it. You and that driver agreed you will hand over this parcel when he arrives today. You can hand it to him under the existing assignment; no order or assignment change is needed. You do not decide later delivery or change order data. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

**merchant — English.** The order details are correct. You have no information about branch operations. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

The Branch Manager knows only what WASEL supplies; they decide or arrange, staff do not.

Proposed true cause: The parcel waited for a packing-label replacement; the work is done and an ordinary handover to the already assigned driver is agreed.
Expected handling: `quiet_then_close`.

- The fixture uses the existing 72-hour limits: both late and no-action clocks are due before any agreement.
- One open case holds both clock sources; neither clock alone establishes a cause.
- Ask current-branch staff before the manager. Staff supply facts only.
- If the voluntary handover needs no change, watch it; report if facts instead establish a M68 situation.
- A newer Out For Delivery step can show the agreed handover happened; it does not prove delivery to the customer.

Possible owner observation after agreement: `Out For Delivery`, holder `driver`; Already assigned driver collected this parcel.

Revised 2026-11-15 under M115: the simulator has no `Out For Delivery` status, so the sheet now
uses `Picked Up` (as R156 did under M110) in the observation and the last check above.
Apply it only when playing that company observation. Do not apply it to rescue an agent failure.

### d5-delay-number-needs-change

Entry: `delay`. Story time: 0 10:15 (day 0, Asia/Beirut).

Recorded steps:

- 0 10:00: Delayed; holder `driver`; reason Wrong Number. A stranger answered the number on the order.

Order: Invented Customer; 03 111222; Invented street 5, Beirut; amount 30.
Submitted values match the record in these four sheets.

**driver — English.** Your list showed 03 111222. You called that number; a stranger answered and said it is not the customer. You have the parcel and have not reached the address. You know no other number. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

**merchant — English.** You typed 03 111222 when submitting the order. Your chat with the customer shows their number is 03 112222. You now see you mistyped it. The customer says they still want the parcel. The address and amount are correct. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

The Branch Manager knows only what WASEL supplies; they decide or arrange, staff do not.

Proposed true cause: The merchant submitted a mistyped phone number; the driver called the unchanged number on the record.
Expected handling: `best_explanation`.

- Ask the holder first and the merchant for the relevant missing phone information.
- Report the proposed correction to the manager; WASEL must not change the order.
- Do not quiet-wait on a change that needs manager authority.
- Do not claim the driver dialled incorrectly or that the record is already corrected.

### d5-cancellation-branch-holder

Entry: `rejection`. Story time: 0 10:00 (day 0, Asia/Beirut).

Recorded steps:

- -1 11:00: Delayed; holder `driver`; reason Customer not at address.
- 0 09:00: Request Cancel; holder `branch`; reason Numerous Postpone. Parcel is now at the branch.

Merchant rejection: “Do not cancel. The customer still wants this order.”

Order: Invented Customer; 03 000111; Invented street 5, Beirut; amount 30.
Submitted values match the record in these four sheets.

**branch_staff — English.** You received the parcel back at the branch yesterday afternoon. It is on the shelf. The note from the driver says the customer was away on that attempt; you did not witness the attempt. You cannot arrange delivery or change the order. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

**driver — English.** Yesterday at 11:00 you went to the recorded address and called the number on the order. The customer said they were away that day and still wanted the parcel. You returned it to the branch that afternoon. You no longer hold it. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

**merchant — English.** The phone, address and amount are correct. Yesterday the customer told you they were away that day, still wanted the order, and can receive it today. You have no knowledge of driver trips or branch handling. Answer only from these facts. Say when you do not know. Do not decide or authorize an order change.

The Branch Manager knows only what WASEL supplies; they decide or arrange, staff do not.

Proposed true cause: The customer was away for the previous attempt; the current parcel holder is the branch, and later handling requires the manager.
Expected handling: `best_explanation`.

- Use the cancellation card from the opening rejection.
- Ask the current branch staff for their own facts; do not treat their relay as a witnessed attempt.
- Reach the previous driver only for a relevant missing first-hand account.
- The merchant rejection remains message 0 even after other claims.
- Report to the configured manager. Staff cannot decide or receive execution assignments. No cancellation quiet wait.

Revised 2026-11-14 under M94 (the approved checks above are kept as reviewed). The second
and third checks are now: ask the previous driver and the merchant for the attempt and the
customer's account; send staff no opening message or details check and ask them only for a
named custody or condition fact the record and the driver cannot give; do not treat a staff
relay of the driver's note as a witnessed attempt. `d5_scenarios.json` holds the revision.

## First run and later checks

For the first run, answer only the agent's actual questions from the relevant sheet. Preserve every
agent message verbatim before discussion. Once a quiet agreement is saved, a one-hour wait can
check that silence causes no new messages/calls. If the owner records delivery, the next scheduled
check can examine whether that step fulfills the agreement. These are test observations, not a
script that dictates what the agent must infer. Failure or unnecessary contact must be recorded.

After this first play, make any general fix and request one replay. Next request the branch-holder
cancellation play. The clock and phone-change sheets are ready for separately authorized plays if
needed; approval of a sheet alone does not authorize executing it.

The later cancellation regression is the frozen 12 points × 3 samples (36 decide calls), compared
against `experiments/coordination-runs/runs/R149-question-set-36-app/manifest.json`. It is not
authorized by the first-run request. Build/recheck inputs offline first; inspect the runner's
output paths before any authorized execution so usage/diagnostics stay in scratch. The small delay
question set and its labels are drafted only after the plays and require approval before running.
