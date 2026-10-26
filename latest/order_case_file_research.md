# OrderCaseFile boundary research — 2026-10-23

Research only. This note does not approve an implementation or change the accepted contract. Talabetak behavior remains unverified.

## Finding

Separate order content from approval and submission responsibilities, but do not claim that separate classes or tables are an industry requirement. Established APIs use both separate resources and combined records. For WASEL, retaining the already implemented immutable `CanonicalOrderDraft` inside a small `OrderCaseFile` is a reasonable fit, not the only correct design.

## Primary-source evidence

- **Shopify:** completing a draft creates a regular order. However, `DraftOrder` itself also holds `status`, `completedAt`, and a reference to the resulting `order`. Thus, distinguishing preparation from the official order does not imply a content-only draft model. [DraftOrder](https://shopify.dev/docs/api/admin-graphql/latest/objects/DraftOrder), [DraftOrderCompletePayload](https://shopify.dev/docs/api/admin-graphql/latest/payloads/DraftOrderCompletePayload).
- **commercetools:** an Order is a durable transaction snapshot, with copied cart data. Its Order API also includes separate order, payment, and shipment states within that record. Updates use an expected version to detect concurrent changes. This illustrates separate meanings without requiring a separate record for every meaning. [Carts and Orders overview](https://docs.commercetools.com/api/carts-orders-overview), [Orders API](https://docs.commercetools.com/api/projects/orders).
- **Stripe:** a PaymentIntent contains transaction details such as amount and currency while tracking payment progress. Stripe recommends reusing it when an interrupted checkout resumes. This is another valid combined content-and-lifecycle model. Stripe confirmation initiates payment; it is not the same business action as a WASEL merchant approving order details. [Payment Intents](https://docs.stripe.com/payments/payment-intents).
- **Stripe error handling:** a timeout can leave success unknown. Retrying the same operation requires the same idempotency key and parameters. Before changing parameters, establish that the original operation did not succeed and is no longer executing. A server error can also leave an indeterminate outcome. These guarantees are Stripe-specific; Talabetak must confirm its equivalent mechanism. [Advanced error handling](https://docs.stripe.com/error-low-level).

## Recommendation for WASEL — engineering judgment

Keep the accepted small case containing the draft, optional matching geographic result, confirmation, and submission outcome. Let it enforce consistency between those parts. Do not duplicate customer, address, price, or routing fields. Do not introduce separate database tables, services, event sourcing, a general workflow engine, or a new case identifier merely to achieve this split.

The justification is WASEL's existing contract: the draft is already a complete pre-confirmation snapshot, while the case tracks its handling. A broader combined `OrderRecord` would also be defensible if that contract were deliberately revised. Immutability alone does not require separation: a combined record could also be immutable and replaced on updates.

Confirmation must identify the approved business details. Do not blindly hash all draft fields: timestamps and source references are not necessarily details the person approved. Define the relevant content explicitly; preserve the accepted rule that changed order details require reconfirmation and internal routing alone does not.

Distinguish **approved content** from the **actual outgoing request**. An internal route change need not require human approval, but if a route is included in the company API request, changing it changes that request. Retries of one unresolved operation must retain its exact original parameters. A current geographic result can evolve separately only if the future submission mechanism preserves what was actually sent. This corrects the earlier suggestion that geographic results can simply change during pending/unknown submission without qualification.

Keep unknown submission outcome distinct from rejection. Define pending carefully as submission in progress, not company acceptance or delivery progress. The adapter must map company responses to these meanings. An official order number may differ from an API identifier; T007 must settle the returned identifiers and lookup/retry rules before integration.

The case model does not itself authenticate a confirmer, persist data, call the company, prevent duplicate remote orders, or guarantee audit history. Those are future workflow/integration responsibilities. Incomplete retention (T001), amendment support (T003), and company retry/reconciliation rules (T007) remain open.

Judgment: **8/10** for the small nested case under the existing contract. It would lose value if it became a container for unrelated future logistics features or if fields were added without rules that use them.
