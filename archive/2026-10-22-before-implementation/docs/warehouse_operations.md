# Company warehouse operation

**Confirmed project setting — 2 October 2026.** WASEL serves a delivery company with a warehouse and follows goods from sender collection through warehouse handling to recipient delivery. One Operations agent investigates exceptions, coordinates permitted changes and assesses evidence. Ordinary code maintains durable records, wakes work and validates effects.

## The normal physical journey

```mermaid
flowchart TD
  S["Sender: one collection job, potentially many delivery orders"] --> C["Collection driver: confirmed batch pickup"]
  C --> W["Company warehouse: confirmed batch receipt and quantity"]
  W --> R["Identify and sort recipient-specific delivery orders"]
  R --> H["Hold until each order's planned dispatch day"]
  H --> L["Assign and load suitable delivery routes and drivers"]
  L --> D["Different routes and days for different destinations"]
  D --> F["Each delivery order: verified recipient delivery"]
```

A collection job and its delivery orders are different records. One sender pickup can bring ten boxes that represent ten different customer orders. Sorting identifies each order's goods, recipient and destination from labels, sender documents or clarification. Boxes do not universally equal orders: one customer order may contain multiple boxes.

Keep the collection job/batch identifier, warehouse receipt and links to all resulting delivery-order identifiers. If orders are known before collection, link them then; otherwise identify and register them during sorting. Do not discard the original collection history.

Staff can group orders from one or several collection jobs into routes. Orders from the same pickup can leave with different drivers, to different areas and on different days. Holding is an ordinary warehouse stage; ready goods can still be awaiting their planned departure. WASEL checks agreed dates and windows rather than assuming everything leaves on arrival day.

The collection and delivery drivers can be different people. The same driver can perform both roles under the appropriate assignments.

## What WASEL follows

| Stage | What needs checking | Example problem |
|---|---|---|
| Sender collection | Sender readiness, assigned collection driver, collection window and actual pickup | Driver is late or sender cannot release the goods |
| Transport to warehouse | Collection driver's progress and expected warehouse arrival | Collected goods have not reached the warehouse |
| Warehouse receipt | Batch/order identity, quantity, attributable staff confirmation and any discrepancy | Driver reports drop-off but staff cannot confirm receipt |
| Sorting and preparation | Received quantities, order allocation, preparation status and expected readiness | A label is missing or goods are not ready for the delivery route |
| Loading and departure | Current valid route manifest, ready orders, actual release and driver load | Five orders assigned but only three ready |
| Recipient delivery | Each stop's receiving window, outcome and required proof | A delay at one stop threatens another order |

Verified warehouse receipt completes the collection leg, not the delivery order. Arrival alone does not establish receipt. “Ready” is not “loaded”; “loaded” is not “delivered.”

## Basic accountability and autonomous changes

Account for the received batch while its delivery orders are being identified. Link physical units and quantities to the resulting orders without losing, duplicating or silently reallocating goods. Missing labels, unknown recipients or unexplained quantity differences remain unresolved; the agent cannot invent the distribution. Completing collection does not complete the resulting deliveries.

Record the last confirmed holder/location and supporting evidence for each physical transition. A collection-driver report does not itself establish warehouse receipt; warehouse staff must confirm the identified batch/order and quantity under the configured evidence requirements. Release to a delivery driver needs an attributable warehouse handover and driver loading confirmation. Text or structured confirmation is sufficient for synthetic fixtures; barcode scanning is optional.

Expected arrivals cannot be loaded as if they were present. A quantity or identity mismatch leaves a visible discrepancy, preserves the last confirmed history and blocks unsupported receipt/release. Warehouse readiness requires a supported receipt and the necessary preparation. Agent reasoning never establishes that somebody physically moved goods.

The Operations agent can execute a versioned Change plan within the configured Operating policy. For example, it can revise an assignment, route or delivery window when the policy permits the change and required participant availability/agreement is established. The tool gateway rechecks the Operating policy version and every affected order, route, driver workload, quantity, readiness constraint and relevant record version before applying the change atomically. Invalid or conflicting changes have no partial effect.

A departure with fewer orders changes the manifest and retains a next assignment or owned unresolved action for every order left behind. Applying a plan is separate from confirming release, loading and delivery.

There is no operator approval queue for normal changes. Physical confirmations and a participant's required agreement are operational evidence, not permission from a supervising operator. The agent escalates when no supported permitted arrangement exists, a contradiction cannot be resolved, or a necessary decision falls outside the Operating policy.

## Main agent-work example

A delivery driver is assigned five orders at the warehouse. Three are ready, two are delayed, and one recipient closes soon.

The Operations agent investigates why the other two are delayed: still with their senders, collected but not received, or received but unfinished. It seeks useful readiness/arrival evidence and checks the impact on all five receiving windows and the driver's other work. It may ask several relevant parties concurrently and resume as their replies arrive.

Depending on the evidence and Operating policy, it can wait, execute a plan to leave with three and arrange later delivery for the remaining two, or pursue another feasible plan. Before execution, `check_plan` exposes recorded conflicts and unknowns; `execute_change_plan` rechecks current policy and versions. Warehouse and driver confirmations then establish actual loading. Every order remains individually accounted for.

Investigation, coordination and evidence checking are duties of the same agent. New facts can change its next action; the warehouse journey does not prescribe a fixed sequence of agent calls.

If the agent cannot proceed, `escalate_case` retains the unresolved objective, sources, attempted options, affected orders and next decision needed. An escalated case remains open with ownership and follow-up obligations. Autonomous case writes pause during escalation/manual handling; an explicit handback resumes agent work.

## Memory and continuing work

Short-term memory is a bounded current-case working snapshot: the objective, source-linked findings, unresolved hypotheses, next action and pending replies. It is saved as a Working checkpoint between invocations, but it is not a complete warehouse history.

Long-term memory holds durable collection/order records, messages, evidence, commitments, case histories and past outcomes. The agent selectively retrieves related batch and route records when their consequences matter. Current versions and source timestamps remain visible; remembered summaries do not prove receipt, readiness or participant availability.

The controller persists waits and deadlines, so overnight work resumes without keeping a model conversation running. It reloads current records before a change, preserves the parent/child links and does not treat a planned later departure as a delay. Concurrent instances of the same Operations agent can handle separate cases; shared-route changes remain protected by the validated application transaction. See [memory design](memory_design.md).

## Small implementation cut

Use one warehouse, 10–20 synthetic delivery orders, linked collection jobs, preconfigured collection/delivery routes, contact and driver availability, timestamped receipt/readiness/release records and a simulated clock/inbox. Build basic route and physical-stage records alongside the durable controller, short-term snapshot, long-term retrieval and validated tool gateway.

This models warehouse handling needed for the delivery operation. Shelf optimization, purchasing, inventory forecasting and a commercial warehouse-management integration are later scope decisions.

See [functional model](functional_model.md), [workflow maps](workflow_maps.md), [demo scenarios](demo_scenarios.md) and [evaluation plan](evaluation_plan.md).
