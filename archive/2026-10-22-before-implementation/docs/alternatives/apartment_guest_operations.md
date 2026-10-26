# Alternative: apartment guest operations desk

**Status:** Reserved alternative to WASEL; architecture updated 2 October 2026 to one operations agent with memory and escalation. This is a proposed local replica inspired by Conduit, with persistent resolution behavior to evaluate.

## Established reference and its limits

[Conduit Agents](https://www.conduit.ai/product/agents) documents guest communication, reservation-context retrieval and supported booking/task actions through connected tools. Its [V3 announcement](https://www.conduit.ai/blog/conduit-v3-is-live) describes internal operational agents. The [Haven customer story](https://www.conduit.ai/customers/haven-2026) establishes deployed support automation with configured workflows and missing-information follow-up. This supports real use, not autonomous repair or verified property readiness.

The Agents page labels its unified housekeeping/maintenance/inspection **Operations** module “Coming soon.” Our persistent physical-service follow-through is therefore a proposed extension. [Standalone Airbnb documentation](https://docs.conduit.ai/channels/airbnb/standalone) establishes message/reservation imports without a PMS; it does not establish every reservation or payment write integration. Our prototype implements explicit simulated write tools rather than assuming commercial integration access.

## Local cut and standing goal

Serve one small guesthouse or operator of approximately 5–10 furnished apartments in Lebanon. This means short-stay accommodation, not a municipal or organized-building maintenance system. Local demand and available records still need operator validation.

**Standing goal:** keep every upcoming stay feasible and every active service problem progressing toward evidenced resolution or an accountable owner escalation. A cleaner's task marked “done” is not sufficient proof that a unit is ready; a guest conversation marked closed is not proof that their problem is solved.

## Controller, operations agent and memory

The durable controller maintains bookings, open cases, commitments, deadlines, holds and escalation ownership. One operations agent investigates and chooses next actions across the following duties. Short-term memory keeps current stay constraints and unresolved questions; long-term memory preserves reservation/service records, original sources and case history for scoped retrieval.

| Duty of the operations agent | Responsibility | Minimum tools |
|---|---|---|
| Stay/reservation | Availability, capacity, dates and permitted reservation changes | Read reservation/unit; check availability; hold/release unit; check and execute a policy-permitted amendment |
| Readiness/service | Cleaning/service uncertainty and evidence of restoration | Read readiness/history; ask cleaner/caretaker; inspect evidence; reserve service slot; create/update task; schedule verification |
| Guest recovery | Guest constraints and acceptance of an alternative | Read guest commitments/policies; contact guest; compare options; record accepted proposal; request bounded concession/owner decision |

A reservation move requires current availability, guest agreement where applicable and a configured policy that permits the exact change. Validated commands check versions, holds, capacity and policy before autonomous execution. Outside-policy compensation or an unresolved arrangement escalates to the owner. Routine changes have no approval queue; invented availability and hazardous physical instructions remain outside the agent's authority.

## Minimum records and smallest MVP

SQLite records: units/capacity/amenities, reservations, timestamped readiness evidence, contacts and service availability, guest requirements, compensation limits, message histories, holds and open commitments. A booking spreadsheet and knowledgeable operator can seed this; sensors, CMMS, universal smart locks and historical telemetry are unnecessary. Unknown availability remains unknown until verified.

Build a simulated guest/cleaner/caretaker inbox, controller, one operations agent, a small set of validated tools, memory retrieval and a case/evidence view. Synthetic conversations demonstrate Arabic/English/Arabizi handling only after tests; vendor language claims do not prove local dialect accuracy. Exclude actual payments, OTA/PMS synchronization, contractor procurement and physical repairs from the first implementation. Simulated unit/reservation/task records change and are checked.

## Demonstration with the same symptom

Both variants start: **“The apartment will not be ready for check-in.”**

1. The operations agent chooses what to ask next: remaining cleaning work, access problem or an unresolved service issue. It checks the booking and guest's actual arrival constraint instead of assuming the standard check-in time.
2. Variant A reveals cleaning can finish in one hour and the guest accepts later entry. The agent coordinates the slot, records the accepted timing, schedules verification and confirms readiness evidence before releasing access.
3. Variant B reveals a service failure with no credible restoration time. The agent finds one substitute too small and another available for only one night. It asks about a temporary move, then autonomously applies a guest-accepted split stay if policy and current availability permit it, or escalates an over-budget alternative. Holds protect availability while the arrangement is checked.
4. A missed later readiness deadline reopens investigation. Closure requires the accepted arrangement, verified unit/service status and relevant guest confirmation; unresolved work stays with an owner.

These are proposed fixtures. The system coordinates people who perform the physical work; it does not itself clean or repair a unit.

## Deterministic controls and adaptive decisions

Code prevents double bookings, expires holds, enforces policy and atomic versioned execution, schedules follow-up and checks required evidence. Scripts can answer FAQs and execute known cleaning notifications. Agent value must come from discovering unstated guest/service constraints, choosing among investigations, combining feasible alternatives and revising after new evidence. Random variation is not an outcome metric.

## Evaluation, reuse and open assumptions

Compare a competent workflow with observation-only language extraction and one operations agent under equal tools, data, policy and action budgets. Hold out combinations of early arrival, capacity limits, late cleaner, incomplete evidence and restricted substitutes. Measure feasible accepted stays, verified readiness/resolution, false closure, double booking, unauthorized actions, memory freshness, contacts, delay, cost and escalation burden. No results or thresholds are asserted.

Reuse the shipment controller's durable timeline, source-linked memory, idempotent messages/writes, atomic versioned execution, escalation/explicit handback, typed tools and traces. Add unit holds and replace shipment milestone/commitment rules with unit occupancy, service availability and readiness evidence. Human-managed cases remain open and pause autonomous effects until explicit handback.

Open assumptions: operator access to reservation data; current unit information; reachable service contacts; guest/owner authority; acceptable evidence; channel integrations and local language accuracy. Physical safety issues go to the responsible human/service professional. Live guest communication and consequential reservation/payment writes require configured permissions; the MVP uses synthetic records and counterparties.
