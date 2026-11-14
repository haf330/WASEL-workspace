# R153 — branch-holder cancellation replay after M94–M97

One live replay authorized by M98, on application `ef4f2ef` (M94–M97 implemented) and
runner `ddf8e63`. Claude played the approved sheets; the owner did not supply replies.
Configured Luna, cancellation card. Stopped at the manager report; no manager decision.

## What M94–M97 changed, as observed

- Branch staff received nothing: no opening message, no details check and no question.
  The decider never tried to ask staff, so the custody-gap refusals were not exercised.
- The merchant received only the details check. The previous driver received the details
  check and one question about the attempt.
- After two replies the agent reported to the configured Branch Manager. The case is open
  with the report pending. Three outbound messages, two inbound replies.

Compared with R151/R152, the staff exchange (and the "warehouse vs branch" noise in R152's
report) is gone. The cause is reported from the driver's first-hand account.

## Findings

1. **Confirmation reader, again.** The driver wrote "I can't confirm the customer name or
   the amount." The reader returned `confirmed`. This is R151's error on a different role,
   so it is a general reader defect, not a staff one. The report itself quoted the driver's
   words correctly.
2. **Report labels.** The driver is still listed as "Parcel holder" while the report says
   the parcel is at the branch, and the report again calls the driver "he" without basis.
3. **Customer's account not sought.** The merchant was never asked what the customer said,
   so the customer's availability today (in the merchant sheet) never reached the report,
   which says no receiving window was given. The decider judged the driver's relay enough.
   Whether the merchant should always be asked on a rejected cancellation is a design
   question for the owner, not established here.

## Calls and cost

Two opening wakes failed first because the sandbox blocked openrouter.ai (8 transport
attempts, no provider response, USD 0). After the domain was allowed, three wakes made
8 calls: 4 decide, 1 translate, 2 confirmation reads, 1 report writer. No retries or
output corrections. Provider-reported cost USD 0.005178945, known for all calls.

## Limits

One self-played case with known sheets; not an independent human test or reliability
score. It shows staff are left alone when the driver explains the attempt. It does not
show how the decider uses `custody_gap` when a custody gap really exists. No product change
was made; D5 remains incomplete.
