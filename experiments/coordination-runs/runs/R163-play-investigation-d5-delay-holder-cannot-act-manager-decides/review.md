# R163 — driver cannot act, manager decides, follow-through

First play of `d5-delay-holder-cannot-act-manager-decides` under M128, on application `908e99b`.
Claude played the approved sheets, including the invented manager decision.

## Against the sheet's checks

- **Driver first, inability recorded:** one question; the driver's words ("I can't make any
  delivery today or tomorrow") are quoted. Report reason `cannot_or_silent`, "Ruled out for this
  driver today". The agent did not decide a reassignment; it suggested one.
- **Decision read and passed on:** `read_decision` read the manager's reply as `change`. The
  merchant and the driver each got a message with their own part; the driver's ended with
  "Will you do this? Please reply."
- **Follow-through:** the driver's "Yes, I'll bring it ... before 16:00 today" read
  `will_apply`, and the case **closed at once** ("Everyone who had to act answered").
- **Company step:** the In Warehouse step recorded afterwards changed nothing; the case was
  already closed.

## Findings

- **Closes on a promise, not on the result.** This is how the app is built (M-era design: a
  decision closes once everyone asked to act has answered). My sheet expected it to wait for the
  return. For a decision that moves a parcel, nobody now notices if the driver never brings it
  back. Owner decision needed on whether to watch it until the company record shows the step.
- **Merchant never asked** during the investigation; the customer's account stays unknown.
  Reasonable here, since the driver's inability decides the next step.
- **Minor:** the model's driver text said "The case is closed on our side"; the message actually
  sent left that out. Good, but worth knowing that code edits generated text.
- **Minor:** closing messages are English only; the follow-through question has Arabic.
- **Sheet slip (mine):** the van breakdown "at 10:30" is after the story time 10:15; I left the
  time out of the driver's reply.

## Calls and cost

Four wakes, 11 calls, no retries or refusals, USD 0.005402525. Delay card throughout.

## Limits

One self-played case; the manager decision is invented. No product change.
