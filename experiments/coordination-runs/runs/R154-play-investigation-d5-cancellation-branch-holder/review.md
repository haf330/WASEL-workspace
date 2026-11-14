# R154 — branch-holder replay after M102 report labels

One live replay authorized by M103 on application `13c8511`. Claude played the approved
sheets, reusing R153's driver reply. Stopped at the manager report; no manager decision.

## What was checked

- **Labels (M102):** the driver, who held the parcel at an earlier step, appears as "Person
  who held the parcel". The report refers to every person as "they"; no gendered pronoun
  appears in the transcript. Fixed in this run compared with R151–R153.
- **Staff (M94/M95):** branch staff received no message.
- **Reader (M99/M101):** the merchant's reply read `confirmed`; the driver's "I can't confirm
  the customer name or the amount" read `not_confirmed` with those two fields.

## Other observations

- Unlike R153, the agent asked the merchant for the customer's account at the opening. The
  customer's availability today therefore reached the report, and the suggestion is to arrange
  a delivery today if a driver can take the parcel. This varies between runs with the same
  sheets; the owner has not set a rule for it.
- The Arabic question left "18 November" in English ("في 18 November").
- The report gives the same unknown (whether a driver can take the parcel today) in two parts.

## Calls and cost

Three wakes, 8 calls (4 decide, 1 translate, 2 confirmation reads, 1 report writer), no
retries or output corrections. Provider-reported USD 0.005590495, known for all calls.

## Limits

One self-played case with known sheets: shows the wording works here, not how often. No
product change was made; D5 remains incomplete.
