# Draft: fixes for the R137–R138 defects — 2026-11-13

**Status:** fix 1 (1a, 1b, 1c) CANCELLED and reverted by the owner after R139. Otherwise APPLIED 2026-11-13 on owner approval: 1a, 1b, 2a, 2b, 3a, 3b, 4a and 4b. 2c is not
applied. On 1c the owner ruled that a pending details check holds the report only when that
detail matters to solving the case. This is implemented as: code lets the report through when only
a details check is owed, and `decide.md` tells the decider to wait for it only when a detail could
change the cause. Tests: `test_a_details_check_alone_does_not_block_a_question`,
`test_a_report_held_by_an_unanswered_question_waits_instead_of_stalling`,
`test_a_details_check_alone_does_not_hold_the_report`,
`test_a_manager_task_after_the_report_reaches_the_decider`, plus pinned prompt wording.
The stall test now uses refused empty `tell` steps. Model behavior is unmeasured.

## 1. A pending details check blocks the merchant, and refused actions repeat

**Cause, in the code.** Every person first gets a "please check these details" message. That
message has reply deadlines, so `tools._awaiting_reply` (WASEL `tools.py:219`) treats the person
as owing a reply until they answer. Two rules then fire:

- `open_design.py:494` refuses any question to that person: "one open question per person".
  In R138 three merchant questions were refused this way.
- `_report` calls `_require_replies_in` (`tools.py:761`), so it refuses a report while anyone
  owes a reply. In R137 the decider retried `report` three times.

Each refusal counts toward the three-in-a-row stall limit (`open_design.py:417`), so the case is
flagged "agent_stalled". The prompt says "choose again" after a refusal; the model retried the
same action.

**Proposed changes:**

- **1a.** In `OpenCoordinator._ask`, allow a question when the only thing the person has not
  answered is the details check. Code already knows this: `_unconfirmed` is true, and no question
  to them in `questions_asked` is unreplied. The question goes as its own message; the
  confirmation stays open and is still read from their reply.
- **1b.** When `report` is refused only because replies are still owed, code records a wait,
  not a refusal. The wake ends, the reply wakes the case, and the decider can report then. This
  removes the stall without a new gate. It changes what happens after a refusal, not what is
  allowed.
- **1c (owner choice).** Should a pending details check block the report at all? Today the report
  waits for the confirmation, up to the 24-hour deadline. A details check is not an investigative
  question, and the merchant's account is usually in the rejection already. The alternative is to
  block the report only for unanswered questions, and have the report say "details not confirmed
  by the merchant". Recommendation: **no change for now**. 1b already removes the stall, and the
  confirmation can catch a wrong phone number or address.

**Tests.** A question to a person who owes only the confirmation is sent, not refused. A report
refused for owed replies ends the wake as "waiting" with no stall. The existing one-question-per-
person test still refuses a second question.

## 2. Report fields are cut at their length limits

**Cause.** `OpenReport` caps each field at 400–600 characters (`open_design.py:136`), and the
structured output enforces the cap. `write_report.md` never states the limits, so a long field
stops mid-word. R137: `decision_needed` at 500, ending "…the merchant's reply confirms,".
R138: `requests_and_results` at 400, ending "After the old-v". R138's field also listed the
details checks, which the prompt says are not requests.

**Proposed changes:**

- **2a.** In `write_report.md`, give each field a target well under its cap: "at most 2–3 short
  sentences, about 250 characters", with `driver_account` and `customer_account` allowed a little
  more. Also: "Do not cite message numbers; the manager does not see them."
- **2b.** In the `requests_and_results` line, add: "The details check is not a request; leave it
  out."
- **2c.** A code safety net: if a field is exactly at its cap and does not end with sentence
  punctuation, call the writer once more and tell it which field was cut. Optional. 2a should
  normally prevent the cut.

**Tests.** The prompt states the budgets. A scripted report with a field at its cap and no final
punctuation triggers exactly one rewrite (only if 2c is approved).

## 3. A plain statement read as "unknown" (this trip)

**Cause.** The driver wrote "i am going there to deliver now". The writer reported "this trip:
unknown… did not report whether delivery was feasible". The line in `write_report.md:13` asks for
possible / ruled out / unknown, but never says that a person's plain statement settles it from
their side.

**Proposed changes** to `write_report.md`, as general rules:

- **3a.** "Take people's plain words at face value: when someone says they can, cannot, or are
  doing something now, report that as their account; do not mark it unknown for lack of more
  detail."
- **3b.** From R137: put a reason under `record_errors` only when an undisputed account shows
  the record is wrong. While accounts conflict, say the reason is not established, under `cause`.

**Test.** The prompt test pins the new wording. Behavior needs a model check (see measurement).

## 4. A manager task after the report that the decider will not do

**Cause.** After the manager replies, `read_decision` can classify the reply as a task
(`split.py:1299`). Code then sets the stage back to "investigating" and adds the task to the case
file as `manager_instruction` (`split.py:607`). But `decide.md` never mentions
`manager_instruction`. It only says that once the report is with the manager, just tell, wait and
handoff are allowed. In R138, "perfect" became the task "confirm with the driver whether delivery
was completed". The decider remembered reporting, concluded it could not ask, and waited with
nobody owing a reply. In R137 it did ask, because the manager's words were the question itself.

**Proposed changes** to `decide.md`, in the Stage section:

- **4a.** "`stage` is set by code from the case; trust it over your memory of having reported. If
  `manager_instruction` is set, the Branch Manager gave you a task: carry it out with the actions
  allowed, then `tell` the manager the result."
- **4b.** "While `report_with_manager`, if you cannot do what the manager asked, `tell` them why
  rather than waiting silently."

**Separate observation.** Reading a bare "perfect" as approving the report's suggestion is
defensible, so `read_decision` is unchanged. The suggestion itself asked WASEL to confirm the
delivery, which is the defect-3 under-reading: the driver had already said he was going now.

**Test.** A scripted manager task after a report reaches a decide call that has `manager_instruction`
and stage "investigating". The prompt test pins 4a.

## Measurement

- **Offline:** fixes 1, 2c and 4 are mechanical and get the tests above. The 189 existing tests
  must still pass.
- **Model:** fixes 2a, 3 and 4a change model behavior. The 12-point set does not cover them: it
  stops before any report or manager reply. Options:
  - re-run the 12 points (to check nothing regressed, about $0.02);
  - one live play of `phone-driver-used-old-number`, which reproduces defects 1–4.

## Order and judgment

1a + 1b, 2a + 2b, 3a + 3b, and 4a + 4b together: **7/10**. Each targets a confirmed cause, and they
touch different parts. 2c: **5/10**, a safety net that may never fire. 1c: hold.
