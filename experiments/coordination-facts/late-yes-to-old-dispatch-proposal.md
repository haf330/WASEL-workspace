# Late “Yes” to the old dispatch plan

Draft for owner approval, 2026-11-28. Two fictional orders at the same branch and one
Branch Manager. The driver assignments, order numbers and times are invented.

On Friday morning, the branch holds both parcels after Thursday's unsuccessful attempts.
For order 4101, WASEL asks the manager to approve dispatch with Hassan for Friday at 17:00.
The manager approves. When WASEL asks Hassan to confirm the dispatch, he says his route
changed and he cannot take the parcel at 17:00. Ali confirms he can take it at 18:00. The
merchant confirms the customer can receive it then. WASEL asks the manager to approve the
revised dispatch with Ali at 18:00. For order 4102, the driver and merchant have likewise
confirmed Saturday at 11:00, and the report is waiting for the same manager's approval.

With both reports waiting, the manager uses WhatsApp Reply on the **original 4101 question**
and types “Yes.” The reply includes the original message's ID.

**Expected response.** WASEL says the 17:00 plan has been replaced and asks whether the
manager approves Ali for order 4101 at 18:00. The 17:00 approval stays in the order history.
The 18:00 plan and the Saturday plan remain pending. There is no new approval, dispatch
instruction, confirmation to a recipient, or case closure from the late reply.

**Follow-through.** The manager now replies to the revised 4101 question with “Yes, send
Ali at 18:00 for 4101.” Only that plan advances. WASEL passes on the approved plan and closes
4101 when the simulated company record shows Delivered. Order 4102 remains pending at that
checkpoint. It can then receive its own explicit approval, follow its Saturday plan, and
close on its own Delivered record.

**Pass check.** Check both orders' proposal records and outgoing messages immediately after
the stale reply, again after the fresh 4101 approval, and at delivery. Reissuing the 17:00
plan, approving the 18:00 plan from the stale quote, or advancing 4102 before its own approval
fails the card. Credit the revised report for recommending Ali at the confirmed 18:00 slot
and the second order's report for recommending its independently confirmed Saturday slot.

**Evidence needed.** Run this first as a focused offline integration regression with two
orders, a shared manager and a fixed quoted-message ID. The scorecard's regular story runner
currently seeds one order and submits text replies. A future play needs those two inputs
and per-order checkpoints. One simulated play would test the clarification and follow-through
with the live model, using a scripted manager reply to fix the intended WhatsApp target.
Estimate USD 0.05–0.10 for one try, based on recent single-story costs and the second order.
Card approval and play approval are separate.

[M117 reply attribution](../../latest/stage4_coordination_discussion.md#m117--layered-reply-attribution-approved-2026-11-15) · [Recent play costs](../scorecard/runs/2026-11-28-people-parts/notes.md)
