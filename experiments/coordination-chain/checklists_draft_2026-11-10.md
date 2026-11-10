# Draft checklists per recorded reason (2026-11-10)

For the owner to review before stage three is built. Chosen from the 98 ideas in `checklist_ideas_2026-11-10.md`
(ids in brackets point there). **Drafts only:** none of this is a Talabetak rule, and the real reason codes and what a
dispatcher does for each are still asked under T009.

How to read them:
- Each item is a fact to find out, not words to send. The writer phrases it; the agent may combine two items in one
  message (code allows two points).
- **Who** is who would know first-hand. "Tool" means the agent looks it up instead of asking.
- **Stage** matches the stage-two rules in code: `cause` items come first; `ability` asks whoever would have to act
  whether they can; `condition` is anything else a way forward needs, only after an ability answer.
- **Skip when** says when an item is not needed. An item is also skipped when someone already said it.
- Reasons are the five our scenarios use. A reason with no list gets the general list only.

## Every reason

| # | Fact to find out | Who | Stage | Skip when |
|---|---|---|---|---|
| E1 | Phone, address and price now, against what the merchant first submitted [G5] | tool `order_details` | cause | never: first step |
| E2 | Earlier cases on this order and how they ended [G13] | tool `earlier_cases` | cause | never: first step |
| E3 | What the driver actually did: went to the address, called, or both, and how many times [G2, G3] | driver | cause | the driver's account already says it |
| E4 | Whether the merchant has spoken to the customer since the failure, and what the customer said [G6, G7] | merchant | cause | the merchant already passed on the customer's words from after the failure |

### Way forward (after the cause is stated)

| # | Fact to find out | Who | Stage | Skip when |
|---|---|---|---|---|
| F1 | Whether the driver could still deliver on this outing, and whether the parcel is with them now [G10, G1] | driver | ability | the driver already said they cannot, or the outing is over |
| F2 | What the way forward needs from the customer's side (for example, someone there to receive), through the merchant [N11] | merchant | condition | F1 answered no |
| F3 | When the main way is blocked: whether another way exists (another person to receive, another place) [G12] | someone who has not already said no, at most once | condition | the main way is open |
| F4 | One try now, if something changed that could make it work (for example, calling a corrected number), and its result [P8] | driver | ability (request) | nothing has changed since the failure |

## No Answer

| # | Fact to find out | Who | Stage | Skip when |
|---|---|---|---|---|
| N1 | Which number the driver called, and where they took it from: the order list or their own phone [G4, N8] | driver | cause | never for this reason |
| N2 | What happened on the call: it rang with no answer, was switched off, busy, or out of service [N1] | driver | cause | already said |
| N3 | At what time of day the calls were made, and how many [N2] | driver | cause | already said |
| N4 | Whether the customer says they had a call or missed call [N5] | merchant | cause | E4 already gives the customer's account |
| N5 | What kept the customer from answering, or what limits when they can take a call, as the customer said it [N6, N7, G9] | merchant | cause | already said |

## Wrong Number

| # | Fact to find out | Who | Stage | Skip when |
|---|---|---|---|---|
| P1 | Exactly which number the driver called, and where they took it from: the order list or their own phone [P1, P3] | driver | cause | never for this reason |
| P2 | What happened on the call: a stranger answered, out of service, no ring, no answer [P2, P9] | driver | cause | already said |
| P3 | The number the merchant has for the customer, and when they last reached the customer on it [P4, P7] | merchant | cause | already said |
| P4 | If the numbers differ: where the difference came from (tools first; then the merchant, for example from the customer's own message) [P5, P6] | tool, then merchant | cause | the numbers match |

Way forward: F4 is the usual first one (the driver calls the right number now and says what happened).

## Customer refused

| # | Fact to find out | Who | Stage | Skip when |
|---|---|---|---|---|
| R1 | The customer's own words, and whether it was at the door or by phone [R1, R2] | driver | cause | already said |
| R2 | Who refused: the customer or someone else at the address [R3] | driver | cause | R1 makes it plain |
| R3 | Whether they refused the order, or only that moment or day; any date or limit they gave, as given [R5, R6] | driver | cause | R1 makes it plain |
| R4 | If money came up: the amount the driver asked for, against the record [R7] | driver, tool | cause | money did not come up |
| R5 | If money came up: the amount the merchant agreed with the customer [R8] | merchant | cause | money did not come up |
| R6 | Whether the merchant's "the customer wants it" comes from speaking to the customer after the refusal (covered by E4) [R11] | merchant | cause | E4 answered |

Way forward: if the amount is the issue, whether the merchant would accept the customer's amount, or the customer the
listed one, through the merchant [R9] (condition, after F1).

## Address not found

| # | Fact to find out | Who | Stage | Skip when |
|---|---|---|---|---|
| A1 | Which part of the address could not be found, and where the driver looked [A1, A2] | driver | cause | already said |
| A2 | Whether the driver called the customer for directions, and what happened [A3] | driver | cause | already said |
| A3 | The address now against as submitted (E1) [A8] | tool | cause | E1 done |

Way forward: F1 asked as "with a fuller address, could you still deliver on this outing" (ability); then the fuller
address from the customer through the merchant: building, floor, a nearby landmark or a map location [A4, A5]
(condition).

## Customer not at address

| # | Fact to find out | Who | Stage | Skip when |
|---|---|---|---|---|
| H1 | What the driver did at the address: rang, knocked, called from the door, and at what time [H1, H2, H3] | driver | cause | already said |
| H2 | Whether anyone else was there, and what they said [H4] | driver | cause | already said |
| H3 | What the customer says about that time: were they there, did anyone come [H5] | merchant | cause | E4 already gives it |
| H4 | Whether the place the driver went is the one in the address (building, floor) [H6] | driver | cause | already said |

When the driver's and the customer's accounts cannot both be right, the report gives both and blames neither [H8].

## Left out on purpose

- Anything that needs records WASEL does not have: GPS, call logs, door photos, timestamps of the driver's moves.
- Asking for a delivery time or a preferred slot (owner's rule); only a limit someone gives is passed on.
- Whether the customer still wants the order: taken as yes after the merchant's rejection unless someone says otherwise.
- Lebanon cash details (currency, banknotes, change, wallets) and the other refusal reasons from the second search
  (damage, unexpected fee, part of the order, opening the box). They are possible R items, but every one depends on
  Talabetak's practice; I would add them after T009 or if you say so.
- Attempt limits, holding days and return fees: company rules, T009.
