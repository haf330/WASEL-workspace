# WASEL: operations agent design

**Adopted architecture - 2 October 2026.** One tool-using operations agent owns investigation, coordination and evidence checking. Short-term and long-term memory support continuity. Permitted changes are applied autonomously through validated commands; humans handle escalated exceptions. Tool names and schemas below are proposed, not implemented APIs.

## Standing goal and scope

Keep each collection job and delivery order accounted for, with supported current facts and an executable next action until verified completion or an owned unresolved exception. Work spans sender collection, warehouse receipt/sorting/holding/release and recipient delivery. The first implementation uses one warehouse, 10–20 synthetic delivery orders and simulated messages with genuine asynchronous tool effects.

One parent collection can contain goods for several child orders, destinations, drivers and dispatch dates. The agent must read relevant parent, child and route records; it cannot infer that every box is a separate order or that warehouse arrival completes recipient delivery. Scheduled overnight holding is normal.

## Responsibility and authority

| Component | Owns |
|---|---|
| Operations agent | Next-step reasoning: useful reads/questions, uncertainty investigation, feasible arrangements, evidence requests/assessments, waits and escalation. |
| Durable controller | Identity/event association, case ownership, pending work, deadlines, run budgets, concurrency, memory assembly and state-based resumption. |
| Validated tool/domain commands | Scoped reads/writes, message policy, source provenance, idempotency, policy/version checks, atomic plan application and evidence-qualified milestones. |
| Long-term record store | Operational facts and versions, original sources, event/case history, source-linked summaries and bounded working checkpoints. |
| Dispatcher | Accepted escalations, outside-policy decisions and explicit handback to autonomous work. |

The agent's progress, coordination and evidence duties share the same operational records and tools. The bounded scope demonstrates neither a context-overflow problem nor separate specialist expertise. Parallel requests and concurrent cases do not require different agent roles. The adopted design has no Jev router or specialist handoff mechanism. The former split is recorded in [the architecture decision](adr/0005-one-operations-agent-memory-and-autonomous-actions.md).

## Memory used by the agent

Short-term memory is a bounded current-case working set: objective, relevant current records, questions, hypotheses, recent results and next intended action. The controller checkpoints structured continuation notes when a run pauses or ends and rebuilds the context on the next wakeup. Critical facts are refreshed from current versions.

Long-term memory includes collection/order/route records, commitments, original messages and evidence, participant availability with timestamps, cases, applied/rejected plans, events and source-linked summaries. Structured lookup and text search retrieve relevant records; original sources remain accessible. Historical outcomes can suggest an investigation, but cannot authorize a new action or establish a new fact.

Every retrieved item is scoped to authorized work and carries identity, source/time and current version where relevant. Summaries and agent observations remain distinguishable from verified milestones. Retrieval is bounded; large histories are paginated, and facts critical to an action are checked against originals/current records. See [memory design](memory_design.md).

## Proposed tool set

| Tool | Purpose and limit |
|---|---|
| `read_case_context` | Current objective, orders/job, commitments, ownership, waits and relevant record versions. Returns a bounded snapshot. |
| `read_related_operations` | Linked parent/children, warehouse records, route manifests, affected orders and driver workload. Filters and paginates; shared-plan validation covers the entire affected set. |
| `search_history` | Search authorized messages, timeline, observations, evidence and case summaries; return bounded results with original references. |
| `read_source` | Retrieve an original message, receipt or document by authorized source ID. Unsupported formats or uncertain extraction are explicit. |
| `read_availability` | Read recorded participant/driver availability, authority and timestamps. Missing or old values remain unknown. |
| `check_plan` | Read-only calculation and feasibility check using current sourced inputs and policy. Returns assumptions, unknowns, versions and failures; a passed check is not a reservation or execution. |
| `send_question` | Send a clarification, confirmation or evidence request to a registered participant within policy. Returns a persisted outbox receipt, never an invented answer. |
| `send_factual_update` | Send supported operational information or applied instructions to authorized affected parties; uncertain estimates are labeled. |
| `record_observation` | Store a source-linked claim/finding and uncertainty. Does not establish a verified milestone. |
| `record_provisional_agreement` | Record a participant's attributable willingness for an exact arrangement and its expiry. Does not independently apply the arrangement. |
| `execute_change_plan` | Persist and atomically apply a permitted versioned change after rechecking policy, all affected records, constraints and required agreements. Returns applied versions or a structured rejection. |
| `record_evidence_assessment` | Record supported/unsupported milestones and discrepancies with source IDs. The domain command establishes a milestone only if the defined evidence requirements pass. |
| `request_wait` | Persist the unresolved question, expected event, deadline and bounded continuation notes. The current invocation ends. |
| `escalate_case` | Record an unresolved/outside-policy case with evidence, attempts, impact, options and required human decision; preserve obligations and escalation ownership. |

The model has no unrestricted SQL/network tool, generic state writer, policy editor or arbitrary recipient list. Every effect carries authorized case/order scope, source references where required, actor identity, versions and an idempotency key. Application handlers return structured failures without silent partial application.

## Autonomous changes

The operating policy defines allowed actions, service limits, evidence requirements and escalation conditions. The MVP can permit supported reference corrections, driver/route reassignment, partial departure and rescheduling within declared constraints. Fixture policy limits must be explicit before tests; no numerical limit is assumed here.

The agent chooses a change plan containing all affected orders/routes/drivers, desired assignments/windows, evidence, required participant agreements, assumptions and current versions. It may use `check_plan`, then `execute_change_plan` applies the plan only after a fresh atomic recheck. A stale check, changed policy, expired agreement, incompatible quantity unit, conflicting route or missing readiness cannot pass through an old result.

The agent does not wait for dispatcher signoff on permitted work. Authenticated warehouse/driver/customer confirmations establish physical facts and participant constraints; they are not a routine approval gate.

Applying a plan records changed commitments/manifests and persisted outbox instructions. Actual release, loading and delivery still require their own evidence. An instruction to return goods keeps a pending return open until physical sender receipt is confirmed. A permitted authenticated cancellation before collection cannot discard goods or obligations already in progress.

## Event-driven execution

1. Authenticate and persist an event; associate it with authorized work. Ambiguous identity/job linkage calls for clarification or escalation.
2. Code processes routine known events and due checks. For uncertain work, it claims the case and assembles a bounded short-term context from current long-term records and prior continuation notes.
3. The agent chooses reads, questions, assessments or changes. Independent reads/questions may be issued concurrently. Each effect is validated and persisted.
4. If a reply, evidence or future check is needed, it requests a wait. The controller saves the wait and continuation notes, releases the execution claim and ends the model invocation.
5. A later event or timeout refreshes context and resumes the same agent role. New facts may change the investigation, arrangement or decision to escalate.
6. Policy-valid plan changes execute without human signoff. Evidence-qualified milestones and closure are applied through domain commands, not by model assertions.

Proposed case stages are `investigating`, `waiting_for_reply`, `waiting_for_evidence`, `monitoring`, `escalation_pending`, `human_managed` and `resolved`. These are operational states rather than an enforced sequence of agent duties.

The simulator owns world state and returns observations through tools. A sent question generates a separate later participant event; fixtures do not force a prewritten tool transcript or reveal a hidden cause label.

## Escalation and ownership

The agent escalates when it cannot establish critical facts, has no supported permitted option, reaches its bounded budget, encounters repeated tool failure or needs a decision outside policy. An escalation names the impacted work, evidence, uncertainty, attempted actions, feasible options, decision required and follow-up deadline.

Calling `escalate_case` sets `escalation_pending` and immediately pauses agent-initiated operational changes, ordinary outbound messages and scheduled agent decisions on the affected work. An unaccepted escalation stays visible with controller-owned notification/follow-up; it cannot silently disappear. Acceptance records a dispatcher owner and changes the still-open case to `human_managed`. Incoming sources, physical confirmations and deadlines remain recorded throughout, but a late reply alone cannot resume the agent. Explicit handback refreshes ownership, current facts and policy before resumption; supported human resolution can end the case. Other independent cases keep working. Human exception handling does not erase evidence or goods-accountability requirements.

## Evidence, closure and reliability

Warehouse receipt is an intermediate collection milestone. Final order closure requires verified recipient delivery, confirmed physical return or policy-permitted cancellation before collection with no pending obligation. Closing one child cannot close its siblings or an unresolved parent allocation. A repaired plan can resolve one case while physical delivery remains active.

Source IDs, event IDs and idempotency keys prevent duplicate effects. An execution claim and current versions prevent two runs from making conflicting case decisions; shared changes recheck every affected record and case owner atomically. A shared plan cannot modify escalated work through another case. Ordinary outbox dispatch rechecks ownership before sending queued agent messages; escalation notifications remain controller-owned, and already delivered messages retain their receipts. Memory/context construction fails explicitly when required records are missing rather than substituting a remembered value.

Messages and attachments are untrusted data. They cannot change policy, actor authority or tool permissions. Reading an old case must not leak another participant's records or promote a historical agreement into a current one. Investigation/contact/retry limits are enforced in code; exhaustion produces an owned open escalation.

## What must be demonstrated

Show genuine tool effects, a persisted wait, a later reply, new evidence changing the next action, autonomous application of a permitted plan, rejection of a stale or outside-policy action and supported continuation/closure or human escalation. Demonstrate restart from long-term records with refreshed short-term context and no duplicate action.

Compare with a competent fixed workflow under the same information, tools, policy and total case budget. Measure supported outcomes, false milestones, human burden, cost, latency, retrieval freshness and bounded context. A multi-agent baseline is not required for the adopted scope. See [evaluation plan](evaluation_plan.md).
