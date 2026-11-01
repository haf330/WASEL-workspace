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

## Batch 2 answers — owner, 2026-11-01

| # | Question | Owner answer | Recorded decision |
|---|---|---|---|
| P3 | Should settings name, per branch, who receives pickup requests (branch manager or customer service), with one fallback? | "Oh yes makes sense, I think the merchant information would have that too." | Accepted. Deployment settings map a pickup branch to one recipient, plus one optional fallback. The branch comes from the merchant's company record (P2). With no mapped or fallback recipient, WASEL sends nothing and records why. Agent reading of "would have that too": the merchant record carries the branch. Whether the company record also names a pickup contact is asked under T008 and is not used until answered. |
| P5 | Add a simulated order status (one value meaning created, not yet collected) and some portal-entered simulated orders? | Yes. | Accepted. Labelled simulator data only; not a company status or rule. |
| P6 | Should WASEL keep its own record of each pickup request it sends (orders included, recipient, send outcome)? | Yes. | Accepted. The record prevents duplicate sends of the same request and gives an audit trail. It does not decide which orders count; company records do (P1). |

## First increment — S3-1, 2026-11-01 (implemented, application `0aae772`)

Goal: given a recognized merchant, read the merchant's pickup profile and orders
awaiting pickup from the simulated company, choose the recipient for the pickup
branch, record a pickup request and send one structured notification through the
recording messaging adapter. Deterministic code only: no LLM, no merchant-facing
reply, no WhatsApp, no live geography.

Planned parts:
1. Records (`wasel_core/domain/pickup.py`): merchant pickup profile (address text,
   pickup branch), orders-awaiting-pickup result (company order number, original
   status, observed time), and a pickup request record (reference, merchant, profile
   snapshot, order numbers, recipient, notification state and reason). Read results
   reuse the logistics outcome set: found, no_information, access_denied,
   temporarily_unavailable, invalid_company_data.
2. Port (`wasel_core/ports/pickup.py`): `read_pickup_profile` and
   `list_orders_awaiting_pickup`. Docstring states that no real company operation
   is known (T008).
3. Simulator: synthetic pickup address and branch per merchant in the account
   fixtures; a synthetic order status (for example `awaiting_pickup`, `collected`);
   seeded portal-entered orders; a command to mark simulated orders collected; HTTP
   endpoints and client methods for both reads.
4. Settings: `pickup_recipients` (branch to recipient) and an optional
   `pickup_fallback_recipient` in the strict TOML settings and `CompanyPolicy`.
5. Memory: migration 6 adds a `pickup_requests` table; create, claim-before-send
   and outcome recording, scoped by merchant.
6. Coordinator (`wasel_core/pickup/coordinator.py`): profile read, order read,
   recipient choice, record, claim, send. Any read failure, zero orders or missing
   recipient produces a held result with a reason and no message. An unknown or
   failed send is never resent automatically.

Completion criteria (tests):
- The simulator returns only the requesting merchant's orders whose simulated
  status is awaiting pickup, including portal-entered orders; collected and other
  merchants' orders are excluded.
- Each read failure outcome stops the flow with no message and a saved reason.
  WASEL cases are never used to fill a failed or empty company read.
- Branch mapping, fallback and no-recipient cases choose the expected recipient or
  hold.
- Exactly one recorded message per pickup request, sent to the chosen recipient,
  listing the profile address, branch and order numbers.
- Claim before send: rerunning after a claimed, unknown or failed send does not
  resend. Records survive a restart; migration from schema 5 to 6 works.
- Strict settings reject duplicate branch mappings.
- Full application suite and Ruff pass.

Excluded from S3-1: pickup intent detection (needs real LLM calls), merchant
conversation and wording (P4), extra packages, repeat-request policy, multiple
pickup locations, real company or WhatsApp adapters.

## Implementation assumptions — owner, 2026-11-01

Asked before coding; the owner accepted each recommendation.

| # | Choice | Decision |
|---|---|---|
| A1 | Who may request a pickup | Any recognized account with current company access to the merchant: the merchant's own account and data-entry staff. |
| A2 | Requests that cannot go out | Saved as held with a reason; nothing sent; no automatic retry. A later merchant request is a new request. |
| A3 | Older simulator databases | Upgraded in place; existing simulated orders become `awaiting_pickup`, entered through WASEL. |
| A4 | Notice text | Fixed English template with reference, merchant, branch, address and order numbers, marked SIMULATED. |

## S3-1 result — 2026-11-01

Application `0aae772` implements the parts listed above: `wasel_core/domain/pickup.py`,
`wasel_core/ports/pickup.py` (`CompanyPickupPort`), `wasel_core/pickup/coordinator.py`,
`wasel_core/memory/pickups.py` with application schema 6, simulator schema 2 with
`sim-portal-order` and `sim-pickup-status`, `/v1/pickup/profile` and
`/v1/pickup/orders`, and `pickup_recipients`/`pickup_fallback_recipient` settings.
Product documentation: WASEL `docs/pickup-coordination.md`.

Verification: 25 new tests (records, simulator filtering, every read failure, order
read failure, no awaiting orders, branch/fallback/no recipient, sent/failed/unknown/
raised/mismatched sends without resend, claim left by a crash, restart, schema 5→6
and simulator 1→2 upgrades, HTTP client and transport failure, settings duplicates,
admin commands). Full suite 1,704 passed; Ruff check/format and the 11 README
examples pass. All behavior is simulated; no LLM, WhatsApp or company call.

## S3-2 merchant conversation — batch 1 answers, owner, 2026-11-01

Correction recorded: the earlier agent statement that pickup intent must be detected
from free text conflicts with the accepted intake rule that the company menu selects
the operation (`core_order_intake_discussion.md`). The model's S3-2 role is the
conversation after the merchant chooses pickup; that still requires real LLM calls.

| # | Question | Owner answer | Recorded decision |
|---|---|---|---|
| P7 | Start a pickup only when the merchant chooses it from the company menu? | Yes. | Accepted. No free-text pickup detection; a pickup request mid-conversation is not started automatically. |
| P8 | Show the found orders and pickup address and wait for merchant confirmation before notifying the branch? | Yes. | Accepted. Nothing is sent to the branch without the merchant's confirmation. The confirmation message promises no timing (P4 still deferred). |
| P9 | Add merchant statements not in company records (extra packages, readiness time) to the branch notice as labelled notes? | "Fine with me." | Accepted. Notes are labelled as merchant statements not in company records; the order list still comes only from company records (P1). WASEL suggests entering extra packages as orders and promises nothing back. |

## Open

- P4 merchant-facing wording, timing and promises (deferred by owner).
- Repeat requests: if an order already appeared in an earlier sent request but the
  company still reports it awaiting pickup, include it again or not?
- Extra packages not yet entered as orders; merchant confirmation step before
  sending; several pickup locations per merchant.
- Operation routing from the company menu (P7); the pickup conversation requires real LLM calls.
- T008 company capabilities.
