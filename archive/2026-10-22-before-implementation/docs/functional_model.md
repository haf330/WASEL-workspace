# WASEL: functional model

**Adopted design - 2 October 2026.** One operations agent maintains collection, warehouse and delivery work. It acts autonomously within an explicit operating policy and escalates exceptions to a human. Runtime, model choice, numerical policy limits and comparative results remain unimplemented or provisional.

## Purpose and operating setting

The desk maintains a supported status and feasible next action for every active collection job and delivery order until verified completion or an accountable unresolved exception. It follows up across messages, deadlines and days.

The confirmed setting is a delivery company in Lebanon with its own warehouse. Collection drivers bring goods from senders; warehouse staff receive, identify, prepare and hold them; delivery drivers take multiple orders on routes to recipients. The same driver may perform collection and delivery at different times. The first demonstration has one warehouse and 10–20 synthetic delivery orders.

One sender pickup is a **Collection job** and physical **Collection batch**, possibly containing goods for many recipients. Orders may be identified before collection or during sorting. Preserve the parent receipt and link goods allocations to child **Delivery orders**; one box may be part of a multi-box order. Unidentified goods remain explicitly unresolved. Children can depart on different routes and dates. Holding across days is normal when consistent with the schedule.

[HappyRobot's WWEX account](https://www.happyrobot.ai/customer-story/wwex) supplies an established logistics precedent. Our warehouse model, one-agent architecture and memory design are WASEL's choices; the vendor account does not validate local demand or performance.

## People and interfaces

| Participant | Work and authority |
|---|---|
| Collection/delivery driver | Reports current constraints and supplies attributable collection, loading and delivery confirmations. |
| Warehouse staff | Confirm receipt, quantities, sorting, readiness and physical release. |
| Sender | Supplies collection details and attributable instructions within its authority. |
| Recipient | Supplies receiving availability, permitted receiving arrangements and receipt confirmation. |
| Operations agent | Investigates, coordinates, checks evidence and executes permitted changes through validated tools. |
| Dispatcher | Handles escalated exceptions and decisions outside the operating policy; returns work to the agent when appropriate. |

Start with a browser operations board and simulated messaging. The board shows current jobs, orders, evidence, plans, waits and escalations. Routine action does not require a dispatcher review or approval screen. Arabic, English and Arabizi fixtures need measured language accuracy; voice transcription is a later adapter.

Participant identity and job association are checked before data access or effects. Ambiguity leads to targeted clarification or escalation rather than guessing an order identity.

## Minimum information

Collection jobs record the sender, goods units, expected/collected/received quantities, assignment, source-linked receipt and child orders. Sorting allocates goods to recipients and destinations while preserving unresolved quantities. Each child records planned dispatch/delivery dates, goods, participant contacts, collection/warehouse/delivery stages, route links, commitments and milestone evidence requirements.

Routes record all assigned orders, stop windows, driver workload and planned versus confirmed loads. Warehouse records distinguish expected, received, ready, released and loaded goods. Quantity and capacity units must be compatible for a plan check to pass. Unknown readiness or receipt is not physical availability.

The register also contains participant availability, original messages and evidence, observations, provisional agreements, versioned change plans, operating policy, pending replies, follow-up deadlines and case history. Sources and timestamps distinguish current confirmed facts from claims or estimates.

## Standing work

1. **Watch commitments.** Code detects due follow-ups and processes known structured events. Scheduled holding is judged against the relevant order's commitment.
2. **Investigate uncertainty.** The operations agent chooses what to read, which source to ask and what competing explanations to distinguish.
3. **Find workable next actions.** It examines constraints, asks for relevant participant availability or provisional agreement, and revises its approach after refusals or new facts.
4. **Act within policy.** It executes a versioned change plan through a tool that rechecks every affected order, route and driver before atomic application. No routine human signoff is required.
5. **Check actual outcomes.** It obtains and reconciles physical evidence. Application commands establish permitted milestones only when evidence and authority requirements pass.
6. **Continue or escalate.** It preserves the next action through waits and resumption. An unresolved or outside-policy exception is offered to a dispatcher with evidence, attempts and a specific decision needed.

These are responsibilities, not a mandatory sequence. An evidence discrepancy can prompt a new investigation, a refusal can change the chosen arrangement, and a verified routine event can need no model call.

## One agent, two memory scopes

Progress investigation, coordination and evidence checking belong to one **Operations agent**. A separate semantic router and specialist handoffs are unnecessary in the adopted scope. Several case-specific invocations of the same agent design may run concurrently; each has its own working context.

**Short-term memory** contains the current objective, relevant operational snapshot, unresolved questions, hypotheses, recent tool results and intended next action. It is bounded and refreshed when work resumes. **Long-term memory** contains durable records, original sources, event/case history and source-linked summaries. The agent retrieves relevant material instead of receiving the whole company's history.

Working notes can be checkpointed for restart, but remembered claims never replace current authoritative records. Detailed memory lifecycle and access rules are in [memory design](memory_design.md).

## Autonomous authority

The **Operating policy** defines allowed change types, actor/contact authority, service limits, message limits, evidence requirements and conditions requiring escalation. Concrete numerical limits must be set in the fixtures before execution; the model cannot invent them or change the policy.

For the MVP, policy can permit factual instruction corrections, feasible driver/route reassignment, partial route departure with retained obligations and rescheduling within declared service limits. Availability or participant agreement is required where the proposed arrangement depends on it. A refusal or silence cannot become agreement. An authenticated cancellation before collection can be applied only where policy permits it and no goods or commitments remain unaccounted for.

The agent may execute such changes without a human approval step. The application rechecks the policy version, record versions, related commitments, workload, quantities, readiness and required agreement. A successful application changes the plan and records outgoing instructions; it does not establish physical collection, loading, delivery or return.

Unknown critical constraints, unresolved contradictions, unsupported timing, outside-policy return/cancellation requests or an absence of feasible options lead to further investigation, a bounded wait or escalation. This boundary preserves autonomy for permitted work and provides an accountable route for exceptions.

## Completion and ownership

Collection and sorting issues can have cases before children are known. Resolving one collection issue leaves sorting and child deliveries visible. Shared issues link affected jobs and orders without merging recipients or inventing identifiers.

One active operations case per order can collect its current issues. A route-wide issue may produce one shared change plan covering all affected cases. Current versions and ownership are checked across the full change, and every omitted order retains an assignment or accountable next action.

Case status and physical order status are separate. A case may resolve after a supported plan repair is applied while the delivery order remains active. A terminal order outcome requires verified recipient delivery, confirmed physical return or a permitted cancellation before collection with no pending goods or obligations. Warehouse receipt completes the collection leg, not the child deliveries. A return instruction is not sender receipt.

Escalation is not completion. Requesting escalation makes the case `escalation_pending` and immediately pauses agent-initiated changes and ordinary outbound effects on the affected work. Until accepted, it stays visible with controller-owned notification and accountable follow-up. Acceptance records a human owner and makes the still-open case `human_managed`. Intake keeps recording incoming facts, but a late reply cannot resume the agent. The human may resolve the exception through authenticated commands or explicitly hand it back with updated instructions within policy. Other independent cases keep working; shared plans cannot bypass the suspension. Evidence requirements and record consistency still apply. Late contradictory evidence creates a linked review.

## Failure behavior and first demonstration

Code enforces identity, permissions, idempotency, current versions, atomic changes and investigation budgets. Tool failures return structured errors rather than fabricated success. A crash or delayed reply resumes from records and the refreshed working checkpoint. Exhausted retries or continuing uncertainty produce an open escalation.

The anchor walkthrough begins with five assigned warehouse orders: three ready, two delayed and one recipient closing soon. The agent investigates collection/warehouse facts, checks route-wide consequences, autonomously applies a permitted arrangement and follows physical confirmations for each order. Other fixtures cover receipt discrepancies, changed windows, unsupported delivery claims, overnight holding and delayed replies.

Basic physical accountability and both transport legs are core. Live channels, GPS, parcel scanning, financial settlement, advanced route optimization and commercial warehouse software remain deferred. Compare adaptive investigation with a competent fixed workflow under equal data, tools, policy and budgets; see [evaluation plan](evaluation_plan.md).
