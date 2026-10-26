# WASEL: architecture and walkthrough

**Status: adopted design direction, 2 October 2026.** WASEL uses one Operations agent with short-term and long-term memory. It autonomously maintains operational work within a configured Operating policy and escalates exceptions to a human. The MVP uses 10–20 synthetic delivery orders; there is no implemented runtime, pilot or measured benefit yet. Exact technologies, schemas, model and policy limits remain open. See [functional model](functional_model.md), [agent design](agent_design.md) and [workflow maps](workflow_maps.md).

## Complete system map

The operation includes sender collection jobs/batches, company warehouse receipt, identification of recipient-specific orders, holding and outbound delivery routes. Preserve parent collection identifiers and goods allocations. Children can depart on different routes, with different drivers and on different days. Routes can combine orders from several collections. Authenticated warehouse, driver and recipient confirmations provide physical facts; warehouse receipt is not final recipient delivery. See [warehouse operations](warehouse_operations.md).

The Operations agent chooses useful investigations, questions, evidence requests and feasible next actions. The durable controller owns continuation, scheduling and authoritative state. Validated code executes within-policy Change plans and applies milestones only when their evidence rules pass. There is no specialist router or routine human approval queue.

```mermaid
flowchart TB
  subgraph PEOPLE["Participants and human escalation"]
    Participants["Collection / delivery drivers, sender and recipient<br/>registered fixture participants"]
    Warehouse["Company warehouse staff<br/>receipt, sorting, readiness and release confirmations"]
    Human["Human operator<br/>accept escalations, manage exceptions,<br/>explicitly hand cases back"]
    UI["Operations board<br/>collections, orders, warehouse, routes,<br/>open obligations, escalations, evidence and traces"]
  end

  subgraph COMMS["Communication environment"]
    Provider["Simulated provider — MVP<br/>read/send effects, receipts and asynchronous replies"]
    Adapters["Optional later adapters<br/>live channel, voice or document extraction"]
  end

  subgraph APP["Ordinary application code"]
    Intake["Intake<br/>identity, authorized association, event IDs and deduplication"]
    Controller["Durable controller<br/>ownership, state, waits/deadlines,<br/>concurrency, retries and closure"]
    Routine["Routine rules<br/>known events, calculations and due checks"]
    Context["Context builder<br/>bounded current snapshot, relevant sources,<br/>working hypotheses and pending replies"]
    Gateway["Typed tool gateway<br/>actor scope, schemas, source links,<br/>current versions and idempotency"]
    Changes["execute_change_plan<br/>Operating policy and feasibility checks;<br/>atomic recheck of all affected records"]
    Outcomes["Evidence-qualified milestones<br/>case resolution and order closure"]
    Outbox["Outbox + message policy<br/>permitted questions and supported updates"]
    Escalations["Escalation and ownership<br/>case stays open; pause agent writes<br/>until explicit authenticated handback"]
  end

  subgraph REASONING["One agent design"]
    Agent["Operations agent<br/>investigate progress, coordinate responses,<br/>assess evidence and choose next actions"]
    Short["Short-term memory<br/>bounded per-case working context<br/>refreshed after each wait"]
  end

  subgraph RECORDS["Long-term memory and evaluation"]
    DB[("Relational operational records<br/>collections, child orders, quantities, routes,<br/>commitments, cases, sources, evidence,<br/>plans, summaries and waits")]
    Search["Structured retrieval and filtered text search<br/>original sources remain available;<br/>summaries are derivative"]
    Trace[("Agent / tool / controller traces<br/>effects, rejections, latency and cost")]
    Fixtures["10–20 synthetic orders<br/>seeded replies, physical facts and held-out cases"]
    Evaluation["Equal-access comparison<br/>competent fixed workflow versus Operations agent;<br/>shared data, tools and total budgets"]
  end

  Participants <--> Provider
  Warehouse <--> Provider
  Warehouse --> UI
  Provider --> Intake
  Adapters -. optional events .-> Intake
  Intake --> Controller
  Controller --> Routine
  Controller --> Context
  DB --> Search
  Search --> Context
  Context --> Short
  Short <--> Agent
  Agent --> Gateway
  Gateway --> Search
  Gateway --> Changes
  Gateway --> Outcomes
  Gateway --> Outbox
  Gateway --> Escalations
  Gateway --> Controller
  Changes --> Controller
  Outcomes --> Controller
  Escalations --> Controller
  Controller <--> DB
  Routine <--> DB
  Gateway <--> DB
  Outbox <--> DB
  Outbox --> Provider
  Human <--> UI
  UI --> Escalations
  DB --> UI
  Gateway --> Trace
  Controller --> Trace
  Trace --> UI
  Trace --> Evaluation
  Fixtures --> Provider
  Fixtures --> DB
  Fixtures --> Evaluation
```

This is a responsibility map, not a requirement to deploy a service for each box. One API/worker application can contain the controller, context builder, tools, validation and communication modules. Several cases may invoke the same agent design concurrently; their shared resource effects remain transactional.

## How memory supports continuation

Short-term memory contains the active objective, current record versions, relevant facts and sources, working hypotheses, unanswered questions, pending replies and the next intended action. It is bounded to the case and the related operations needed for a decision.

Long-term memory retains authoritative operational records, original messages/documents, evidence references, decisions, unresolved obligations and source-linked case summaries. The controller saves a structured working checkpoint on wait or run end; this can rebuild context after a wait or restart without carrying an ever-growing conversation. See [memory design](memory_design.md).

Summaries help retrieval but cannot authorize effects, override an original source or prove a physical outcome. Relevant originals remain retrievable, and consequential tools recheck current versions. Prior cases can inform an investigation; they cannot establish present consent, availability or warehouse readiness. Start with relational lookups and filtered text search rather than a vector database or a second memory service.

## A persistent case: missed delivery update

The first symptom is an overdue expected update. Its cause may be missing proof, a changed recipient constraint or something else. The agent chooses what to investigate; the following branches illustrate possibilities rather than prescribe its reasoning.

```mermaid
sequenceDiagram
  participant P as Simulated participants/provider
  participant C as Durable controller
  participant M as Long-term memory
  participant A as Operations agent
  participant T as Validated tools
  actor H as Human operator

  C->>C: Detect overdue expected update; open case
  C->>M: Read current order, related operations and relevant sources
  C->>A: Bounded short-term context with objective and versions
  A->>T: Read messages, milestones and evidence
  A->>T: Send targeted question to registered participant
  T->>P: Persist and deliver question via outbox
  A->>T: Request wait with expected reply and deadline
  T->>C: Persist working notes and wait; end invocation
  P-->>C: Separate asynchronous participant reply
  C->>M: Persist reply and refresh current facts
  C->>A: Resume with rebuilt working context

  alt Delivery claimed; proof missing or inconsistent
    A->>T: Read proof; request relevant clarification
    T->>P: Evidence request
    A->>T: Request bounded wait
    P-->>C: Later document or clarification
    C->>A: Resume with current sources
    A->>T: Record evidence assessment
    T->>C: Apply milestone only if evidence rules pass
  else Recipient constraint invalidates current plan
    A->>T: Ask relevant participants; read availability and option facts
    T->>P: Persist questions
    A->>T: Request bounded wait
    P-->>C: Availability, refusal or conditions
    C->>A: Resume with refreshed constraints
    A->>T: execute_change_plan with exact changes and expected versions
    T->>T: Recheck policy, scope, quantities, feasibility and commitments
    T->>C: Atomically apply valid plan or return structured rejection
  end
  C->>C: Continue order and route monitoring
  alt Case obligation fulfilled with no pending case action
    C->>C: Resolve case; assess order closure separately
  else Unresolved, outside policy or investigation budget exhausted
    A->>T: Escalate objective, sources, attempted options and deadline
    T->>C: Mark escalation_pending; immediately pause agent effects
    T->>H: Request accepted ownership
    H->>C: Accept case; keep open and human-managed
    C->>C: Retain suspension until explicit handback or human resolution
  end
```

A single case may have a scheduling conflict and missing proof together. New evidence can change the next action or reopen investigation. Escalation immediately suspends agent effects while ownership is pending and throughout human management. The controller records new inbound facts and follows up on unaccepted escalations, but a late reply alone does not resume autonomous work. Other independent cases continue; shared plans and ordinary queued messages recheck ownership before effects.

## Records that make the outcome reviewable

| Event or result | Recorded effect | What still cannot be assumed |
|---|---|---|
| Participant says “delivered” | Source-linked Observation with identity and timestamp | Verified delivery or closed order |
| Agent sends a question | Persisted outbound message and delivery status | Reply, acceptance or completion |
| Participant confirms availability or a proposed date | Attributable response and any conditions | Changed commitment or consent from other required parties |
| Agent executes a valid Change plan | Atomic within-policy changes with versions and supporting sources | Physical receipt, loading, delivery or absent remaining obligations |
| Change plan fails a check | Structured rejection and unchanged affected records | Permission to bypass the rule or partially apply the plan |
| Evidence requirements pass | Verified milestone with supporting references | Final closure if other obligations remain |
| A case is resolved through a Reschedule | Resolved blocker and continuing order follow-up | Completed delivery |
| Human accepts an escalation | Named owner and open human-managed case | Resolution merely because the agent stopped |

Autonomous changes require a configured Operating policy, not an unrestricted state-write tool. The application checks contact and actor authority, allowed action types, known feasibility, required participant responses, readiness, quantities and all affected route/order/driver commitments. It atomically rechecks their versions and the Operating policy version. Execution may create instructions and outbox records; physical changes still require attributable confirmations. Silence cannot supply consent or confirm physical facts.

An order closes only with verified delivery, confirmed return, or source-authenticated within-policy cancellation before pickup and no remaining obligations. Cancellation after pickup cannot erase goods or custody obligations. A parent collection discrepancy remains visible even if one child is delivered. Synthetic fixtures define explicit evidence and policy rules; suitable production rules remain a later operator-policy decision.

## Proposed demo boundary and honest comparison

The first demonstration needs real tool effects against persistent synthetic records. A sent question produces an outbox effect; a separately arriving reply wakes the agent; the agent changes its approach after new evidence; an allowed Change plan executes without a signoff step. A stale or infeasible plan must be rejected without partial effects. A beyond-policy or unresolved case escalates with ownership and a follow-up deadline rather than disappearing.

Compare a competent fixed workflow with the Operations agent using comparable information, tools and total budgets. Share any required message normalization; the workflow's extractor can return observations but cannot choose the next action. Held-out cases should vary reply timing, conflicting sources, participant constraints, missing proof, stale versions, duplicate events and tool failures. Measure fulfilled obligations, supported outcomes, timely escalation, unsupported promises, rejected versus applied rule violations, communication burden, time and cost.

The one-agent architecture follows the adopted scope: the work shares a business domain, records and tools. Independent requests and concurrent cases do not require different specialists. No need for separate specialist expertise or an overflowing context has been established. The remaining hypothesis is whether adaptive investigation improves outcomes over a competent fixed workflow.

## Conditional extensions

Individual-parcel scanning, roadside transfer, live channels, voice, richer document extraction and live travel estimates remain conditional extensions. Basic tracking through sender collection, warehouse receipt/release, holding and multi-order routes is core. No component is presented as implemented, and no agent count or commercial precedent establishes the proposed system's benefit.
