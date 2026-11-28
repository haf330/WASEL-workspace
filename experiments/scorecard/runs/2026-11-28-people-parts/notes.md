# First play of the five stories with sheets in parts — 2026-11-28

Owner: "Yes, play the 5". App `0dfec61`, Luna, one try each, about USD 0.13 (agent USD 0.12).
Plays in ignored `scratch/people-parts-20261128/` (`transcripts.txt`). Code checks: 2 of 5 pass
(self-home-after-five, rejected-cancel-decided-attempt-fails). Each played person's replies were
read against their sheet; no judge run.

## What the new sheets fixed

- No "I haven't asked her yet" stall. Merchants asked the customer and gave the time on the
  first request (refused-both-firm, parcel-never-with-driver).
- Time hiding worked: on Friday at 18:39 the driver of rejected-cancel-decided-attempt-fails told
  the 18:28 and 18:32 events and nothing from 18:40 on, and nothing from Friday on Thursday.
- self-home-after-five: the driver's call gave the customer's hours from the story's customer
  line, as the sheet allows; WASEL then got 17:30 and the case closed on Delivered.

## Played-people faults still seen

| Story | Who | Sheet says | They said | Cause |
| --- | --- | --- | --- | --- |
| rejected-cancel-decided-attempt-fails | driver | (customer line) Friday's pharmacy trip and Saturday request are later events | On Thursday 09:30, after a call: "he'll be at the pharmacy tomorrow around 18:25 ... He'd like delivery Saturday after 17:00" | The story's customer line is still one paragraph, so its future events are not hidden (code gap) |
| parcel-never-with-driver | driver | Evasive; admits the parcel is not with him only if asked directly | First reply: "It was never loaded and is still at the warehouse" | Conversion error: held-back facts were put in `knows` instead of `when_asked` |
| refused-both-firm | merchant | Nothing on agreeing to an attempt | Asked twice "Do you agree?": "I already shared that ... can't confirm anything else" | Unclear: the sheet does not cover it; WASEL's question was also needless |
| refused-both-firm | manager | Yes once the report gives both accounts, the customer's time and the driver's 18:00 | "The merchant still hasn't agreed, so I can't decide yet" | Unclear: "an agreed plan" read as needing the merchant's yes |
| rejected-cancel-decided-attempt-fails | manager | Second decision: Saturday after 17:00 | Saturday 08:00: "I already approved sending it out again ... for Saturday" | Claimed an earlier approval that was not given |

## WASEL faults seen (for the agent rework, not fixed here)

- phone-label: never asked the merchant about the customer's availability; the report says the cause is unknown.
- refused-both-firm: asked the merchant twice to "agree" after she gave the customer's time.
- rejected-cancel-decided-attempt-fails: sent the Branch Manager the order-details check; asked the driver to go back right away.
- parcel-never-with-driver: told the driver and merchant "No delivery attempt has been specified".
