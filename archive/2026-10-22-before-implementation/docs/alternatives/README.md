# Retained project alternatives

The current baseline is **WASEL: one autonomous operations agent with short-term and long-term memory**. These are prepared fallback specifications, not simultaneous implementation commitments. Architecture notes updated 2 October 2026.

| Alternative | Standing objective | Small local setting | Main implementation advantage |
|---|---|---|---|
| [Wholesale invoice operations](wholesale_invoice_operations.md) | Keep commercial invoices progressing toward verified settlement or an evidenced, owned exception | One wholesaler with invoices, delivery records and receipts | Resolution can be checked against ledger and document facts |
| [Apartment guest operations](apartment_guest_operations.md) | Keep stays feasible and service problems moving toward confirmed resolution | One guesthouse or furnished-apartment operator | Varied requests support adaptive investigation and tool selection |

Both can reuse the one-agent pattern: a durable controller for state, deadlines and permissions; one operations agent for adaptive investigation and tool use; bounded short-term working context and long-term source-linked records. Validated commands can apply permitted changes autonomously under an explicit domain policy. Unresolved or outside-policy decisions escalate to an accountable human; there is no routine approval queue or specialist router.

Reusable design work includes event records, selective memory retrieval, validated tools, idempotent actions, atomic versioned execution, escalation ownership, simulated messages, traces and outcome-based evaluation. Resource holds can be added when an alternative needs them, such as protecting a proposed apartment arrangement. Shipment-specific rules and autonomy limits do not transfer automatically: invoices need ledger/allocation evidence, while guest operations need reservation/readiness evidence.

The [established-system research](../research/established_systems.md) separates vendor behavior from our proposed extensions. Selecting an alternative requires updating the active domain model, operating policy, invariants, tools and evaluation fixtures while preserving the surrounding controller, memory and one-agent pattern.
