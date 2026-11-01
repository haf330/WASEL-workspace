# Stage 3 pickup coordination discussion

Decision ledger for the WhatsApp Pickup Coordinator (Stage 3). Planning only: no
pickup product code exists yet. Synthetic data, the company simulator and the
recording messaging adapter only; no live WhatsApp or company integration. No
company rule, API or delivery guarantee is inferred. Company capability questions
are in `questions_for_talabetak.md` under T008.

## Starting point — 2026-11-01

Base commits: application `0653235`, workspace `75af24f`.

Established code facts:
- `OrderCaseFile` cases are stored per merchant and draft UUID. No query lists a
  merchant's cases by date or state.
- `LogisticsSystemPort` reads status and custody for one known company order number.
  `CompanyOrderLookupPort` only correlates one WASEL submission. General company
  order search was deferred to Stage 3 (Stage 0 decision #92).
- The simulator `orders` table has number, submission reference, merchant, request
  and visibility time. It has no order status and no orders entered outside WASEL.
- Accounts and merchant fixtures have no pickup address and no pickup branch. The
  branch inside an order's geography is the delivery branch, not a pickup branch.
- `operations_recipients` is one flat list of recipients with no branch key.
- Intake conversations recognize continue/finished/cancel/unclear only. Nothing
  routes a message to a pickup flow.

## Batch 1 answers — owner, 2026-11-01

| # | Question | Owner answer | Recorded decision |
|---|---|---|---|
| P1 | Which orders count toward a pickup? | "We should only fetch orders from the company's records." | The pickup order list comes from company records, not from WASEL's own cases. This supersedes the agent's proposal to count WASEL-accepted cases. Orders entered on the company portal are included whenever the company returns them. WASEL cases are not the source of truth for pickup. |
| P2 | Where do the pickup address and branch come from? | "The merchant should already have his records straight with the company and WASEL would have access to those." | The merchant's pickup address and branch come from the merchant's company record, read by WASEL. WASEL does not collect or geocode a pickup address in the pickup conversation. |
| P3 | Recipient routing per branch | Not understood. | Open; re-explained in batch 2. |
| P4 | What WASEL tells the merchant about timing or promises | "We will later agree on such things." | Deferred. Until agreed, WASEL makes no timing or scheduling promise, and merchant-facing wording is not part of the first increment. |

Consequences:
- P1 needs a new company read: "this merchant's orders awaiting pickup". This is
  the general company order search deferred by Stage 0 decision #92. No real API is
  known (T008). The simulator must model it, labelled as simulated.
- P1 also needs a definition of "awaiting pickup". The simulator has no order
  status, so a synthetic status is required. Its meaning is not a company rule.
- P2 needs a new company read of the merchant's pickup profile (address, branch).
  The simulator account fixtures must supply synthetic values. No real source is
  known (T008).
- With P1, an empty or failed company read must not be filled from WASEL cases.

## Open

- P3 recipient routing (batch 2).
- P4 merchant-facing wording, timing and promises (deferred by owner).
- Which simulated status counts as awaiting pickup; whether WASEL keeps its own
  pickup request record; extra packages; repeat requests on the same day.
- Pickup intent detection requires real LLM calls when implemented.
