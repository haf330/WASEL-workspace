# WASEL: design defense brief

**Proposed system, not a deployed product or measured result.** The active reference is HappyRobot; [research](research/established_systems.md) separates established behavior from the proposed local adaptation.

## What does the machine maintain?

It distinguishes one sender collection job from the recipient-specific delivery orders identified at sorting. It retains batch-to-order links and follows each child separately, including ordinary warehouse holding and routes departing on different days.

One delivery company's shipments through sender collection, its own warehouse and routes delivering multiple shipments to recipients. It checks inbound receipt, warehouse preparation/release and each final delivery. Waiting, rescheduling and human escalation remain visible work rather than disappearing tickets. See [warehouse operations](warehouse_operations.md).

The proposed demo uses 10–20 synthetic shipments and working tools. A small register, identifiable contacts and evidence records are sufficient inputs; a perfect national infrastructure or enterprise transport platform is not assumed. Access to a real operator and local business demand have not been validated.

## What is established, and what are we adding?

[HappyRobot's WWEX deployment](https://www.happyrobot.ai/customer-story/wwex) documents agents across shipment milestones and proof-of-delivery follow-up. Its [workflow product](https://www.happyrobot.ai/product/agents/workflow-logic) explicitly includes deterministic branches and retries. That establishes a business reference, not an autonomous architecture identical to ours.

Our proposed cut is one Operations agent with a durable controller, short-term case memory and selectively retrieved long-term records. The agent chooses facts to seek and actions to attempt as tool outcomes change. It can execute allowed operational changes through policy-validated tools and escalate unresolved or out-of-policy work to a human. Local fixtures and comparative evaluation test whether its adaptive investigation adds value.

## Why might agents help?

A delivery driver has five assigned warehouse shipments, but only three are ready and one recipient closes soon. The delayed shipments might still be with senders, on collection routes, or awaiting preparation. The Operations agent can select useful contacts, combine the evidence and investigate alternatives affecting several jobs. It can change the plan autonomously when the operating policy permits it and current constraints pass. A simple wrong-reference conversation that the driver and sender can settle is a secondary test, not the main justification.

Any fixed example can be scripted. The defensible hypothesis is improved resolution on held-out combinations of incomplete and conflicting information, within the same operational rules and tool budget. Variation between runs is not itself a benefit.

## Why one Operations agent?

Investigation, coordination and evidence checking share the same business records and tool vocabulary. The initial scope provides no demonstrated context overflow, independent reasoning workload or distinct expertise that requires specialist agents. Concurrent cases use separate invocations of the same agent design; parallel contact requests are ordinary asynchronous tool work. The controller prevents conflicting effects on shared orders, routes and drivers. There is no specialist router or agent-to-agent handoff in the adopted architecture.

## How does memory work?

Short-term memory is a bounded per-case working record: the goal, findings, unresolved questions, pending replies and next steps. The controller persists it between invocations so a wait does not erase ongoing work. Long-term memory stores source-linked operational records, event history, evidence and permitted retained knowledge. The agent retrieves relevant items rather than loading the whole company history. Live operational facts are refreshed on every invocation; source identities, timestamps and versions help detect stale information. A summary or remembered claim never constitutes delivery proof. See [memory design](memory_design.md).

## What remains deterministic?

Actor and shipment association, deadlines, event deduplication, state transitions, capacity/date checks, change-plan versioning, permissions and message effects. The agent uses `check_plan` to inspect constraints and `execute_change_plan` to request an allowed operational change. Code rechecks the current versions, configured operating policy and affected obligations before atomically applying it. Routine plans do not wait for human approval. A rejected tool request returns its reason; the agent can revise, gather missing facts or escalate when it cannot make allowed progress. Model context is not the authoritative record.

## How do we know work is finished?

A claim is an observation. A verified milestone requires the shipment's configured supporting evidence. Rescheduling leaves the shipment active; accepted escalation leaves an unresolved human-managed case. Verified delivery, confirmed return or a valid pre-pickup cancellation can end a shipment only when no obligations remain.

## What do we build first?

An operations view, persistent shipment and case records, a due-event worker, short-term working memory and long-term retrieval, simulated message and document tools, one Operations agent loop, policy-validated autonomous change execution and human escalation. The simulator responds from state and actions rather than returning a scripted next step. Live calls, WhatsApp, GPS, maps and transcription are later adapters.

## How do we test it?

Compare a competent deterministic workflow with the Operations agent using the same scenarios, tools and operational authority. Independently check supported outcomes, unresolved ownership, constraint violations, persistence, communication burden, cost and time. Measure retrieved context size, memory freshness and whether resumed work retains pending obligations. Report failed cases and repeated-run variation as well as successes. See the [evaluation plan](evaluation_plan.md).

The [previous delivery-recovery design](../archive/delivery-recovery/ARCHIVE.md) is preserved. [Wholesale invoice operations](alternatives/wholesale_invoice_operations.md) and [apartment guest operations](alternatives/apartment_guest_operations.md) remain prepared alternatives.
