# When WASEL watches, reports, closes or hands off — draft, 2026-12-01

Status: **approved** (owner, 2026-12-01: "it seems like we confused when wasel reports, when it
doesn't, when it waits, when it closes the case", "go on", then "Yes, all three" for choices A-C
as recommended). Applied in app `2dafcdc`: the charter's "When you watch, report, close or hand
off" section; guides point to it; code closes a long wait on the step after the watched one. The charter, the guides, the second reader and the code checks follow this page; story endings
are checked against it as they are played.

**The one idea.** Get the parcel moving with the fewest people and the least of the manager's
time. People who can act settle what they can; the manager decides only what nobody else can.

## Words used below

- **Own step:** what the driver who has the parcel arranges on their round, from what the order
  shows or what the customer agreed (directly or through the merchant): call again, another
  number on the order or from the merchant, a floor or entrance detail, a confirmed pin, an
  address the merchant confirmed in the same area, later today, or a later attempt the same driver
  agreed (also with the parcel at the branch overnight). If the customer gave a time, the driver's
  time fits it; if not, the driver's yes is enough.
- **Routine:** what the company does every day without a decision, such as parcels going back to
  the branch at the end of the day and out again on the next round.
- **Order change:** an address in another area, a number neither on the order nor from the
  merchant, a price change, a return, a cancellation, lifting a cancel request, and an attempt the
  branch must arrange because no driver agreed one.
- **Outcome on the record:** Delivered, Delivered & Return, Canceled, Cancel Confirmed, Returned;
  after an approved return also In Return.

## 1. Finding out (no plan with the manager)

| # | Situation | WASEL does |
| --- | --- | --- |
| 0 | A first delay with a low-risk label (Request Postpone, will be delivered next time, Transfer; delay triage, 2026-11-28) | Code **watches quietly** up to 48 h with no messages. Delivered closes (row 9); a new delay, a cancel request or the end of the watch starts row 1. *(added 2026-12-01)* |
| 1 | Case opens | Ask whoever holds the parcel: the driver, or branch staff while it is at a branch (the manager only if staff cannot say). Ask the merchant only what they may know that changes the next step. |
| 2 | An own step could fix it on this trip | Ask the driver whether they will; a yes → **watch**. |
| 3 | A later attempt is agreed by the driver | **Watch.** No manager. |
| 4 | Someone says a routine step will happen | **Watch** for it on the record. No manager. |
| 5 | The fix needs an order change | **Report** one plan; agree the attempt with a driver first when one can be agreed. |
| 5b | The order record itself is wrong (a mistyped number, an old address) and a fix on this trip exists | Give the fix as an own step (row 2) without waiting for the manager, and **report** the record correction at the same time; the report does not hold the fix. *(added 2026-12-01)* |
| 6 | Nobody who could act will, and the routine will not cover it (driver cannot or will not, customer refuses) | **Report.** |
| 7 | Accounts conflict and nobody reachable can settle it, or someone claims something the record does not show (a "cancelled" notice) | **Report.** |
| 8 | The person who must act stays silent past one reminder | Ask branch staff yourself where the parcel is; they cannot say → **report**. *(Choice B, approved; staff named by the owner 2026-12-02)* |

## 2. Watching (no decision)

| # | Situation | WASEL does |
| --- | --- | --- |
| 9 | The record shows an outcome | **Close.** |
| 10 | A step on the way (back at the branch at night, out again, a transfer, a new holder) | Keep **watching**. No message. |
| 10b | Out again with a different driver than the one who agreed | Tell the new holder what was agreed and get their yes → **watch** (row 3). Don't ask the first driver. *(added 2026-12-01)* |
| 11 | The watched time passes and the record shows nothing | Ask the person who promised, once. A new own step from them → **watch** again; otherwise → **report**. |
| 12 | A new delay is recorded after the agreed step | Start again at row 1 for the new failure. |

## 3. Waiting for the manager

| # | Situation | WASEL does |
| --- | --- | --- |
| 13 | The manager asks a question or gives a task to do before deciding | Do it, contacting only who they named; **update**. Not a decision. A reply that says what happens to the parcel, even with an "if", is a decision (row 15). *(owner 2026-12-02)* |
| 14 | News that would change their decision | **Update** (at most two unasked). |
| 15 | The manager decides | Record it; tell each person their part once. |
| 16 | The manager will not decide (asks for what nobody can give, or stays silent) | One update asking yes or no on one plan; still nothing → **hand to staff**. *(Choice C, approved)* |

## 4. After the decision

| # | Situation | WASEL does |
| --- | --- | --- |
| 17 | Waiting for the decided step | **Watch** the record. Don't ask whether it happened. |
| 18 | Steps on the way (back at the branch, a cancel request entered as the manager said), or a record correction not yet entered | Keep **watching**. No report. The branch makes its own corrections; don't ask for them. *(2026-12-02)* |
| 19 | The record shows the outcome | **Close.** |
| 20 | The decided step cannot happen as decided: its time passed with nothing on the record, or the person who must act says they cannot | **Report** again, once. |
| 21 | The same driver offers another time inside what was approved | **Update.** Outside it → **report**. |
| 21b | The manager changes a decision so it breaks something people agreed (a time the customer cannot receive it) | **Update** the manager with that fact before telling anyone; carry out what he then decides. *(added 2026-12-01)* |

## 5. Anytime

| # | Situation | WASEL does |
| --- | --- | --- |
| 22 | Stuck: nobody reachable can answer what is needed, or the record cannot be read for long | **Hand to staff.** |
| 23 | Someone says it was delivered or returned, but the record does not show it | Keep watching until the time given; then row 11 or 20. Never close on words. |

## Conflicts this removes (all seen in plays)

1. "Branch actions need the manager" against the routine (postponed-again, transfer).
2. "The manager decides a different driver" against "the branch picks the driver on the day"
   (reassigned driver).
3. "Report someone who cannot act" against a driver who is off (reassigned driver).
4. Reporting a step on the way after a decision (sealed earbuds: back at the branch, cancel
   entered) against "watch the decided step" (row 18).
5. A clock case's close: the transfer story expects arrival; code allows only a pickup.
6. Story endings written before later rules (8 manager sheets fixed today).

## Choices only the owner can make

- **A. A long-wait (clock) case closes on:** the step branch staff said would happen (such as
  arrival at the delivery branch). **Approved.**
- **B. Silence of the person who must act (row 8):** report at once, or first ask one other person
  who could know? **Approved: ask one other first.**
- **C. A manager who will not decide (row 16):** hand to staff after one yes-or-no update, or keep
  waiting? **Approved: hand to staff.**
- **D. Not ours to decide:** whether an off driver's parcels always go to another driver, and how
  transfers run, are Talabetak facts; add them to `questions_for_talabetak.md` rather than rules.
