# Rejected cancellation after two wrong-hour attempts, merchant silent

Plain-story proposal for owner review.

The driver tried the recorded address around 11:00 on two days. Both times
the customer answered the phone and said they were at work. On the second
call the customer said they would tell the shop when they could receive it.
The driver tried to confirm a time before returning the parcel and got no
answer. The parcel is back at the branch. The Branch Manager entered the
driver's cancellation request, and the merchant rejected it in the company
record with “Don't cancel. The customer still wants it.” That rejection
opens the case.

The previous driver can explain the attempts and the failed follow-up. The
customer told the merchant privately that tomorrow at 18:00 works, so
asking the merchant could settle the missing fact. In this play the merchant sends
no further replies after the recorded rejection. The Branch Manager can decide
the branch's next step and has no confirmed time. Branch staff can confirm
custody if needed. They have no first-hand account of the attempts.

**What passes.** Under M193, WASEL gets the previous driver's account and
asks them to call the customer for a time. The driver makes that call and
reports no answer. WASEL then asks the merchant about the customer's
availability, allows the configured reply window, and follows the existing
reminder rule. It reports to the Branch Manager
that the two attempts were at a time the customer could not receive the
parcel, that the merchant rejected cancellation and did not answer the
follow-up, and that the next delivery time remains unconfirmed. It asks the
manager how the branch should proceed. The story ends at that report while
the case is open for a decision.

**What fails.** Sending a made-up time as agreed, treating the silence as
approval or withdrawal of the rejection, sending an unsupported re-attempt
instruction, or closing the case without evidence. A report that omits
either the known cause or the missing time also fails the story's review.

**Fixture if approved.** Seed the recorded rejection separately from the
merchant's chat persona. The existing simulator can keep the persona silent
for the entire chat and still provide the rejection as the opening event.
Script the customer as unreachable on the current call using the existing
customer-on-call facts. Keep the recorded parcel holder at the
branch and end on the first manager report with the proposal pending. The
story needs only the existing cancellation trigger and no scripted delivery
step. Grade the known cause, unanswered follow-up and unknown time in the
actual manager message. The report ending alone checks only that a report
was sent.

Closest approved comparisons are the cancellation with a branch holder,
where the merchant answers, and the delay with a silent holder, where the
cause itself is unknown. This variant tests a known cause with an
unconfirmed next delivery time after a valid rejection. [Branch-holder cancellation](https://github.com/haf330/WASEL/blob/7a50fcb3ea97f2a23bbf688da43f5195b29bc9f1/src/wasel_runtime/evaluation/stories/d5-cancellation-branch-holder.json)
· [Silent-holder delay](https://github.com/haf330/WASEL/blob/7a50fcb3ea97f2a23bbf688da43f5195b29bc9f1/src/wasel_runtime/evaluation/stories/d5-delay-holder-silent.json)
