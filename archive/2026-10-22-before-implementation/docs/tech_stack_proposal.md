# WASEL: technology proposal

**Status: adopted architecture and provisional technology recommendation, 2 October 2026.** WASEL uses one Operations agent with short-term and long-term memory, a durable controller and validated tools. It autonomously executes allowed Change plans within an Operating policy; unresolved or beyond-policy situations escalate to a human. Exact technologies, schemas, model and operating limits remain open. No runtime implementation or live messaging integration is established. See [functional model](functional_model.md), [agent design](agent_design.md) and [memory design](memory_design.md).

## Proposed first stack

Use a small modular monolith with one browser interface, an API/domain layer, durable relational storage and a worker. Bounded invocations of the same Operations agent design run within that application. Independent cases can execute concurrently without introducing different specialist roles or separately deployed agent services.

| Concern | Proposed first choice | Decision to validate |
|---|---|---|
| Operations interface | React, TypeScript, Vite | A lightweight board for collections, orders, routes, cases, messages, evidence, traces and escalations |
| API and tool contracts | Python, FastAPI, Pydantic | Team delivery speed and typed requests; a TypeScript implementation remains viable if materially simpler |
| Authoritative state and long-term memory | PostgreSQL with migrations and transactional domain commands | Durable records, source history, version checks and shared-resource concurrency; SQLite may support a single-worker spike but does not establish the intended concurrency behavior |
| Short-term memory | Bounded context builder and persisted structured working checkpoint in the same database | Refresh current facts on resumption; preserve hypotheses, questions, pending replies and next action without an ever-growing prompt |
| Long-term retrieval | Structured relational lookups and filtered text search | Relevant source retrieval with case/participant scope, pagination and freshness; no vector database is required initially |
| Durable continuation | Database-backed inbox, outbox, waits/deadlines and worker | Recovery after restart and duplicate events without keeping a model process alive |
| Agent runtime | A small tool loop, or one SDK only if it simplifies the first slice | Bounded runs, structured outputs, asynchronous continuation and trace capture; no framework is selected yet |
| Operations model | Tool-capable model behind an adapter | Quality, language reliability, latency, context limits and cost on held-out cases; no model/version is committed |
| Communication | In-app simulated provider with read/send effects and asynchronous replies | Genuine durable side effects and replayable scenarios; no live channel is required for the demo |
| Evidence | Synthetic document/message fixtures with original references and extracted fields | Start with text/structured proof; image/PDF extraction and voice only if selected scenarios require them |
| Evaluation | Fixture runners, invariant checks and trace/cost export | Competent fixed workflow versus Operations agent with shared access and budgets; score against fixture truth |

These technologies are recommendations rather than Course requirements. Agent working context is not an authoritative order record. The controller builds and persists memory from existing records; the design requires no additional memory model, memory agent or independent memory service.

## Modules and authoritative data

Collection jobs/batches and recipient-specific delivery orders are separate linked records. Record batch receipt, sorting, goods-to-order allocations, planned dispatch dates, warehouse holding and route assignments. Collection routes carry parent jobs; delivery routes carry child orders from one or several collections. Validate quantities in the chosen fixture units and preserve unresolved labels, missing goods and unknown recipients. No same-day-departure default is assumed.

The physical model is documented in [warehouse operations](warehouse_operations.md). Warehouse receipt, preparation/readiness, release, actual loading and last confirmed holder/location are core records. Planned assignments and physical confirmations remain distinguishable.

| Module | Responsibility |
|---|---|
| Operational ledger | Collection jobs, delivery orders, participant links, Observations, Verified milestones, Operating commitments and explicit evidence references |
| Warehouse and routes | Both transport legs, goods allocations, receipt/readiness/release, quantities, stops, driver workload and planned versus actual loads |
| Case controller | Ownership, event association, waits, deadlines, execution claims, bounded retries, escalation handback and resolution rules |
| Context and retrieval | Bounded working context, saved checkpoints, structured lookups, filtered search, relevant originals and source-linked summaries |
| Operations agent | Investigate progress, coordinate responses, assess evidence and choose the next action within a bounded invocation |
| Tool/domain gateway | Scoped typed reads/writes, message policy, Operating policy checks, evidence assessment and atomic Change plan execution |
| Simulated provider | Registered participants, messages, delivery acknowledgments, asynchronous replies and failure modes |
| Operations interface | Current objectives, unresolved obligations, evidence, actions/rejections, escalation ownership and explicit handback |
| Evaluation harness | Equal-access comparisons, seeded participant behavior, outcome checks and cost/latency analysis |

Proposed records include `collection_jobs`, `delivery_orders`, `goods_allocations`, `routes`, `route_stops`, `warehouse_events`, `participants`, `observations`, `milestones`, `operating_commitments`, `operating_policies`, `operations_cases`, `case_events`, `case_checkpoints`, `case_summaries`, `messages`, `evidence_records`, `provisional_agreements`, `change_plans`, `escalations`, `inbox_events`, `outbox_messages`, `waits` and `agent_runs`. The final schema may consolidate tables where it retains source history and authority.

Messages, claims and verified facts are different data. A source-linked summary is derivative and cannot replace an original receipt or current commitment. A participant's suggested date remains provisional until a valid Change plan applies it. An authenticated physical confirmation records a fact under evidence rules rather than routine approval of the agent's choice.

## One event through the stack

1. The simulator or future adapter delivers a uniquely identified participant event. Intake authenticates it, associates it with an authorized operation and persists it before acknowledgment.
2. The worker claims eligible work and checks case ownership, policy and current record versions. Known routine events can be handled directly in code.
3. For judgment work, the controller builds short-term memory from current authoritative facts, relevant sources and the latest working checkpoint. It starts the Operations agent with its objective, permitted tools and bounded budget.
4. The agent chooses reads, questions, evidence assessment or a Change plan. A send operation creates an outbox record; `execute_change_plan` performs application validation and atomically applies a valid permitted change. It returns structured rejection on failure.
5. When more information or a future check is needed, `request_wait` records the expected event, deadline and continuation. The controller stores a structured working checkpoint on wait or run end; the model invocation ends.
6. A later reply, evidence arrival or deadline resumes work with rebuilt context and current versions. Relevant original sources can be retrieved on demand. The agent can revise its strategy after new facts.
7. Every consequential execution atomically rechecks the policy version and versions/constraints of all affected records. It may create instructions and outbox records, but physical receipt, loading, delivery or return awaits attributable confirmation.
8. Unresolved or beyond-policy work escalates. The request immediately sets `escalation_pending` and suspends affected agent actions. Controller notifications/follow-up and inbound recording continue. Acceptance assigns a human owner without resolving the case; explicit authenticated handback resumes the agent after refreshing records, while supported human resolution can end the case.

This persistence model does not require a multiagent graph or a continuously running model conversation. A library can simplify implementation, but cannot replace validation, authoritative records or idempotent effects.

## Tool contracts to define first

Use the 14-tool surface defined in [agent design](agent_design.md):

| Tool | Contract responsibility |
|---|---|
| `read_case_context` | Current objective, facts, versions, commitments, unresolved questions and pending work |
| `read_related_operations` | Linked collections/orders, goods allocations, warehouse records, route manifests and shared driver workload |
| `search_history` | Scoped, filtered and bounded source/history search |
| `read_source` | Original message, receipt or document with identity, timestamp and source reference |
| `read_availability` | Recorded participant and resource availability, freshness and unknowns |
| `check_plan` | Calculate quantities and check candidate plan facts/constraints; this does not execute it |
| `send_question` | Persist an authorized targeted question through the outbox |
| `send_factual_update` | Communicate supported operational information under message policy |
| `record_observation` | Source-linked finding, including uncertainty; no silent promotion to verified fact |
| `record_provisional_agreement` | Attributable participant response and conditions without changing commitments |
| `execute_change_plan` | Exact within-policy changes, expected versions, all affected obligations and atomic execution |
| `record_evidence_assessment` | Supporting sources and contradictions; milestone validation stays application-owned |
| `request_wait` | Expected reply/evidence/event, deadline and working continuation |
| `escalate_case` | Unresolved objective, uncertainty, attempted actions, requested human decision and due follow-up |

Each tool must define actor scope, typed inputs/outputs, source references, freshness, applicable record versions, idempotency, preconditions and structured failure results. Read outputs are bounded and can be paginated. The model has no SQL, unrestricted network access, arbitrary-recipient sending or generic state-write tool.

Authenticated warehouse receipt/readiness/release, driver loading and recipient confirmations enter through the corresponding actor interface or provider event. Human acceptance of an escalation and explicit handback are operator commands rather than model tools.

The minimum execution rules cover:

- Authorized participants, scoped reads and an active case execution owner.
- Claims and summaries cannot silently establish a Verified milestone or Operating commitment.
- Change plan execution uses permitted action types, supporting facts and required participant responses under the current Operating policy; silence is not consent.
- The policy version and all affected collection/order/route/driver versions are atomically rechecked, including availability, compatible quantity units, readiness and existing commitments.
- Unknown critical prerequisites or failed checks reject the whole Change plan without partial effects.
- Duplicate events/actions return the earlier effect rather than sending another message or applying the plan again.
- Waits, checkpoints and ownership survive restart, and competing case mutations are prevented.
- A Reschedule retains an active order; accepted escalation retains an open human-managed case.
- Final order closure requires verified delivery, confirmed return, or source-authenticated within-policy cancellation before collection and no pending obligation. After pickup, goods and custody obligations cannot disappear through cancellation.
- Agent-initiated case changes, ordinary messages and scheduled decisions pause from escalation request through human management until explicit authenticated handback. Intake and controller escalation follow-up continue; shared plans and queued outbox sends recheck every affected case's ownership.

If selected scenarios need provisional resource reservations, add transactional holds and expiry rules. The earlier design's one-offer-per-driver and ten-minute hold are not general requirements.

## Runtime spike and build order

The first slice covers sender collection, verified warehouse receipt, sorting/holding and outbound multi-order loading/delivery. Routes can be fixtures. Receipt precedes supported readiness; readiness and assignment precede release; release/loading and delivery require the appropriate evidence. A route change rechecks the driver and every affected order together. Warehouse arrival cannot close a recipient-delivery obligation.

1. **Contracts and fixtures.** Define the Operating policy, 14 tool contracts and 10–20 synthetic orders with related collections/routes. Include text/messages/evidence, allowed changes and explicit beyond-policy situations.
2. **Controller and memory.** Build durable inbox/outbox effects, waits, ownership, structured checkpoints, bounded context and filtered retrieval. Demonstrate a sent question, delayed separate reply, rebuilt context and a revised next action. Test restart, stale summaries, duplicate events and scoped retrieval.
3. **Autonomous execution and evidence.** Implement `execute_change_plan` with atomic policy/resource/version checks, attributable physical confirmations, evidence-qualified milestones and explicit closure. Exercise concurrent cases sharing a driver or route, stale plans and unknown readiness.
4. **Escalation and operations view.** Show an unresolved or beyond-policy case becoming openly human-managed with owner/deadline, paused autonomous actions and explicit handback. Display current records, evidence, tools, rejections and unresolved waits rather than an approval queue.
5. **Outcome evaluation.** Separate prepared walkthroughs from held-out cases. Compare the competent fixed workflow and the Operations agent under equal access and total budgets. Report supported resolutions, valid autonomous changes, timely escalation, unsupported promises, applied versus rejected rule violations, communication burden, latency and cost.
6. **Optional adapters.** Add a live channel, transcription, document extraction or travel estimates only when a selected requirement demonstrates the need. Retain replayable fixtures for evaluation.

This is a later build sequence, not a claim that implementation or testing has already occurred.

## Technology excluded unless a need is demonstrated

- A specialist router, role handoffs or a multiagent framework: the adopted architecture uses one Operations agent design.
- A separate memory service/model or vector database: short-term checkpoints and long-term relational records with text search meet the initial memory requirements.
- A route optimizer, map service, perfect GPS or capacity-hold system: use ordinary calculations and recorded participant estimates first; add capabilities only for concrete scenarios.
- Individual-parcel scanning and roadside transfer: conditional extensions; basic accountable handovers and multi-order manifests remain core.
- Production messaging or voice connectors: the simulated provider proves real read/send effects and asynchronous continuation.
- Multiple orchestration layers: choose the smallest runtime that passes the slice.
- API model names inferred from this desktop app: app availability does not establish the team's API access or model identifier.

Conventional calculations or optimization should handle well-defined computations when useful. Agent autonomy concerns choosing how to investigate and respond to uncertain situations, not replacing ordinary checks with model judgment.

## Remaining decisions

Select the final model/runtime, team language, retrieval/context budgets, action/response limits, exact Operating policy boundaries, simulated participant rules and milestone evidence requirements. Real transport-office record quality and local adoption remain unvalidated. A fixture corpus is a test environment, not measured market demand.

The one-agent architecture is adopted because the current work shares tools, context and business knowledge. The design makes no claim that context overflow or separate specialist expertise requires more agents. Its central research question remains whether adaptive operations work improves supported outcomes over a competent fixed workflow at acceptable cost and effort.
