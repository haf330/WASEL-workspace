# Simulated manager record access and first-delay timing

## Simulated manager and company record

All three first manager replies said the record showed delivery (13:04:13, 13:03:25 and
13:03:12 Beirut time). The story starts with `Delayed` and releases the delivery at 13:20
if the play reaches the scripted event. WASEL's order history was still `Delayed` when the
manager first replied. The offline probe reproduced that mismatch from the supplied prompt.

The held-out sheet tells the manager to say the order is already delivered whenever asked
about **any report about this order**. This instruction sits in `when_asked`; its availability
has no time or status guard. `StorySession.sheet_now` filters the `later` list by time and
passes the resulting sheet, chat and current time to `ModelPeople.answer`. That call has no
company history input. `layered_prompt` renders the available `when_asked` instructions and tells
the simulated actor to use the scripted outcome. WASEL's case file independently reads the order
history through its company port. The mismatch is in the fixture's knowledge, and the archived
model replies follow that fixture. [Story](../../experiments/scorecard/fresh_held_out/fresh-delivered-before-reply.json)
[Session reply input](https://github.com/haf330/WASEL/blob/3ddaefb/src/wasel_runtime/evaluation/session.py#L604-L641)
[Manager prompt](https://github.com/haf330/WASEL/blob/3ddaefb/src/wasel_runtime/evaluation/people.py#L77-L105)
[Company read](https://github.com/haf330/WASEL/blob/3ddaefb/src/wasel_core/coordination/case_agent/plug.py#L91-L101)

For a future fixture revision, let the manager who consults the order record receive the
current order status at reply time. Before a `Delivered` step, the manager can ask for more
evidence or respond to the proposal using the known `Delayed` state. After the update, the
manager can say delivery is on record. A clock-only condition could still misstate the record
if the event has yet to be applied. Cover both states in offline tests and use a fixture-specific
record view so role sheets retain their normal access boundaries. Keep staff handoff terminal.

## Shipment evidence for waiting before escalation

Read the September 2026 Talabetak cohort workbook directly and cross-checked the results against
the existing independent extraction. SHA-256 begins `0ac70de28dcc945c`. The workbook covers
38,322 orders created in September and 306,036 order events through extraction. There were
7,081 first raw `Delayed` steps. Exclude the 24 orders with a prior delivery or cancellation
flow step, leaving 7,057 orders. Use `step_no` to order each history, then compare recorded
minutes from the first delay. Preserve exact reason labels. Treat `Delivered` and `Delivered &
Return` as delivery. A new raw delay or a cancellation step (`Request Cancel`, `Cancel Confirmed`
or `Canceled`) takes precedence if its sequence comes first. Ignore intervening custody and
accounting rows. Cutoffs include events in the cutoff minute. The right-most column includes any
cancellation-flow step by 30 minutes, even if a repeat delay arrived first. The script retains
counts at the source's same-minute resolution. [Aggregate script](../../experiments/scorecard/first_delay_timing.py)

| First recorded reason | Orders | Delivery first ≤15 min | Delivery first ≤30 min | Delivery first ≤60 min | Repeat delay first ≤30 min | Any cancellation step ≤30 min |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All eligible | 7,057 | 35 | 50 | 80 | 2 | 179 |
| Existing quiet-watch reasons | 3,198 | 11 | 13 | 24 | 1 | 2 |
| ↳ Postpone | 2,078 | 9 | 11 | 17 | 1 | 2 |
| ↳ Deliver on next attempt | 585 | 2 | 2 | 3 | 0 | 0 |
| ↳ Transfer to another area | 535 | 0 | 0 | 4 | 0 | 0 |
| Other reasons combined | 3,859 | 24 | 37 | 56 | 1 | 177 |
| ↳ No answer | 1,579 | 14 | 25 | 36 | 0 | 49 |
| ↳ Customer refusal | 1,000 | 2 | 2 | 4 | 0 | 66 |
| ↳ Wrong number | 240 | 2 | 2 | 4 | 0 | 10 |
| ↳ Not ordered | 206 | 2 | 3 | 3 | 1 | 22 |
| ↳ Not available | 141 | 0 | 0 | 0 | 0 | 1 |
| ↳ Repeated no answer | 88 | 0 | 0 | 0 | 0 | 10 |

The three existing quiet-watch labels account for 2,606 eventual deliveries (81.5%). Within
48 hours, the first milestone was delivery for 1,132 (35.4%), a new delay for 316 and a
cancellation-flow step for 73. The other 1,677 had no such milestone by the cutoff. The direct
recount matches the prior audit at 48 hours. The strongest evidence for waiting is for these
existing labels, with a fresh record check and immediate reconsideration on a repeat delay or
cancellation step. The data supports testing selective waiting. It supplies no optimal timer.
[Prior operational audit](september_operational_evaluation_2026-11-28.md#4-which-interventions-survive-a-decision-time-test)

Only 13 low-risk orders had delivery as the first milestone within 30 minutes. The story's
*recorded* label is customer refusal, and the driver's detail says the customer did not order it. Each
label was checked independently. Customer refusal had two deliveries first within 30 minutes
and 66 cancellation-flow steps, rising to four and 109 at one hour. Not ordered had three and
22 at 30 minutes. These rates do not justify widening the quiet watch to either label for this
story. Prompt investigation and a fresh read before any manager message are consistent with the
evidence. A delay label alone does not establish a decision for a manager.

Recorded events reflect the existing operation, including whatever staff or drivers did before
the next row. The export lacks contact history, live feed receipt times and a randomized or
untreated comparison. The counts cannot measure how many escalations a wait would prevent,
whether earlier intervention would improve a particular outcome, or whether 15, 30 or 60
minutes is best. Any comparison of operational wait policies should measure actual staff
contacts, time to intervention and missed urgent cases.
