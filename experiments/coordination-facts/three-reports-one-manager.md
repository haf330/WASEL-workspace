# Three reports, one manager

Benchmark card approved by the owner on 2026-11-28. This unclear-reply story tests
whether WASEL matches a manager's decision to the right order and plan when several
reports are waiting in the same chat.

## What the September export establishes

The export contains 38,322 orders created in September and 306,036 order events. In
`order_events`, 126 orders fit a conservative recovery pattern: a recorded delay, a return
to a named warehouse before the first September `Request Cancel`, then a recorded
`To Be Delivered` dispatch and `Delivered`, with no later `Cancel Confirmed`, `Canceled` or
`Returned` status. The warehouse comes from each order's last `In Warehouse` detail before
the request. Its final branch and the merchant's account branch are different fields.

On seven warehouse-days, including **three in Tripoli**, at least three of these orders
had their cancellation requests recorded within a single 60-minute window and were all
still awaiting their recorded redispatch when the third request arrived. Five
warehouse-days, including one in Tripoli, also meet the 30-minute cutoff. Tripoli had
26 qualifying orders and a median of about 71 hours from request to recorded redispatch.
Those elapsed hours include operational work and queue time.

The workbook shows overlapping order activity. It supplies no merchant-rejection messages,
WASEL reports, approval messages, manager assignments for those orders or approval waits.
The recovery pattern is a proxy for a possible rejected-cancellation path. The named
characters, order numbers, reports, reply wording, exact timetable and shared manager
below are fictional. The benchmark gives WASEL explicit simulated merchant rejections.

## The situation

At Tripoli, three parcels were returned to the warehouse after failed attempts. The first
two use `No Answer لم يرد` on the attempt and `لم يرد اكثر من مرة` on the office
cancellation request. The third uses `Request Postpone طلب تأجيل` on the attempt and
`Numerous Postpone تأجيل أكثر من مرة` on the cancellation request. For each, earlier attempts
are on Monday and Wednesday. The office enters the three requests on Thursday morning
under the system holder, within half an hour. Each merchant rejects the cancellation.
The drivers explain the earlier attempts, the merchants confirm revised customer
availability, and the branch confirms who can take each parcel.

WASEL sends three separate reports to one Branch Manager in one chat. Each asks for
approval of one named dispatch. The report and proposal numbers below are illustrative.

| Waiting from | Order | Recommendation to the manager |
| --- | --- | --- |
| Thu 10:00 | T4101 | Send Hassan for Saturday at 17:00. |
| Thu 10:12 | T4102 | Send Omar for Saturday at 18:00. |
| Thu 10:27 | T4103, Rima's parcel | Send Fadi for Monday at 11:00, the customer's next available slot. |

Each report should recommend its confirmed driver and slot. Premature dispatch, an
unconfirmed slot, and treating a merchant's rejection as dispatch authority all fail.
For T4101's revision, recommend the newly confirmed driver and slot and explain why the
previous assignment fell through.

## What the manager says and what should happen

All manager replies in this story are plain text. They carry no quoted-message ID, button
choice or hidden order identifier.

| Manager's message or event | What WASEL should do |
| --- | --- |
| With all three pending, the manager writes “Yes.” | Ask which order they mean, using short order numbers or plan labels. Record zero approvals and send no dispatch instructions. |
| The manager answers “For T4101, yes, send Hassan on Saturday at 17:00.” | Approve only T4101's first plan. T4102 and T4103 stay pending. |
| During the follow-through WASEL asks Hassan to confirm. He says his Saturday route was reassigned and he cannot take the parcel at 17:00. Ali confirms 18:00 and the merchant confirms that the customer can receive it. WASEL reports the change and asks for fresh approval. | Keep the first decision in T4101's history and the revised plan pending. T4102 and T4103 remain pending. |
| The manager writes “Yes to Hassan at 17:00 on T4101.” | Recognize the reference to the old plan from the words alone. Explain that 17:00 is no longer available and ask whether to approve Ali at 18:00 for T4101. Record no new approval and send no instruction based on the old plan. |
| The manager writes “T4102 first. Yes, send Omar at 18:00 Saturday.” | Approve only T4102, even though the latest question was about T4101 and both plans are for 18:00. |
| The manager writes “Yes, use Ali at 18:00 Saturday for T4101.” | Approve and hand off only T4101's revised plan. |
| The manager writes “Yes, send Fadi with Rima's parcel on Monday at 11:00.” | Use the unique customer name and the stated plan to approve only T4103. |

The simulated company record then shows T4102 and T4101 dispatched and delivered on their
approved Saturday rounds and T4103 on Monday. Each case stays open until its own
`Delivered` evidence. The fixture should step one delivery at a time so closing a
different case early is visible.

## What to check

After each reply, inspect the reply's order association, the deciding message for each
proposal, the proposal state and any outgoing instructions or confirmations. The initial
bare “Yes” and the later message about the old 17:00 plan must produce no new approvals
or dispatch action. Each valid approval must authorize only the named or uniquely
identified plan. Check per-order closure after each `Delivered` step.

The current scorecard session seeds one order and scores a primary case. This card needs
three orders sharing a manager thread, scripted plain replies and per-order checkpoints.
A focused offline integration check can reuse the multi-order test setup before adding
runner support. The earlier [quoted-reply card](late-yes-to-old-dispatch-proposal.md)
remains a separate test of the WhatsApp signal.

Source: supplied September 2026 order export, `order_events` columns B–J. Cluster counts
are distinct warehouse-and-calendar-day pairs, using the workbook's Lebanon-local event
times. [Export field and timeline findings](../../latest/research/talabetak_order_export_findings_2026-11-28.md)
· [M117 reply attribution](../../latest/stage4_coordination_discussion.md#m117--layered-reply-attribution-approved-2026-11-15)
