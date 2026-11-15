# R155 — wrong-number delay play

First live play of d5-delay-number-needs-change, authorized by M108, on application `dad1e59`.
Claude played the approved driver and merchant sheets. Stopped at the manager report.

## Against the sheet's checks

- **Holder first:** the driver was asked first, about the attempt.
- **Merchant for the phone:** after the driver's reply the agent asked the merchant only
  "What phone number do you currently have for this customer?"
- **Report, not change:** an order-change report reached the configured Branch Manager. It
  proposes applying 03 112222 and says "WASEL has not changed the order or authorized delivery."
- **No quiet wait**, and no claim that the driver misdialled or that the record is corrected.

The delay card was used on all three wakes. The report labels the driver, who still holds the
parcel, "Parcel holder" and refers to people as "they".

## Reads

The driver's reply ("I can't confirm the other details", and the list's number is not the
customer's) read `not_confirmed` for all four details. The merchant's reply read `corrected`,
phone 03 112222.

## Minor

"Errors on the record" says the phone "was corrected by the merchant to 03 112222". It also says
the merchant mistyped it, but "corrected" could be read as the record already being changed.
"This trip" is unknown because nobody was asked whether delivery can happen today; the card treats
missing trip limits as no reason to keep asking.

## Calls and cost

Three wakes, 9 calls (5 decide, 1 translate, 2 confirmation reads, 1 report), no retries or output
corrections, USD 0.006879385, known for all calls.

## Limits

One self-played case with known sheets. No manager decision or follow-through was exercised. No
product change; D5 remains incomplete (clock play, regression and delay question set remain).
