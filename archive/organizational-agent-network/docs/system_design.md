# System design: permissioned organizational agents

This is a conceptual architecture for the [project brief](project_brief.md). It deliberately leaves model, framework, database, and vendor choices open until the interfaces and experiments justify them.

The agreed initial organizational structure uses Department, Project, and Employee Agents. The [organization model](organization_model.md) records this structure and distinguishes proposed authority and publication rules from agreed decisions. Employee Agent is the personal-agent role, including for managers; Department and Project Agents are context-agent roles. Knowledge retrieval is a shared tool capability and does not require a separate knowledge agent.

## Organizational shape

```mermaid
flowchart TB
    H[People: ask, delegate, approve, correct] --> F[Personal request endpoint]
    F --> A[Authorization and audit service]
    A --> R[Direct approved-record lookup]
    R -->|Exact, current, authorized fact| H
    R -->|Missing, stale, ambiguous, or coordination needed| P[Personal agent runtime]
    P <--> G[Governed message exchange]
    G <--> C[Context agents: projects, teams, departments, processes]
    G <--> K[Knowledge context: approved source records]
    C <--> K
    G --> A
    C --> T[Validated read and write tools]
    K --> T
```

The company's structure is a **graph of work contexts and decision authorities**, not a fixed chain of command. A person can belong to several projects. A project can depend on another department. An executive can request an authorized summary without inheriting access to every private record. The “building” metaphor describes controlled doors; it does not imply that every request must travel through management. A governed organizational directory records context membership, source ownership, dependencies, and decision rights so agents can propose a route; the policy service verifies that route before use.

## Agent responsibilities

| Role | State it may use | Autonomous behavior | Human boundary |
|---|---|---|---|
| Personal agent | Its owner's delegation, permitted sources, preferences, and pending requests | Answer within delegation; seek information from other agents; offer authorized availability or status; prepare proposed commitments | Ask owner for missing knowledge, sensitive disclosure, or any commitment outside delegation |
| Project or process agent | Approved shared records, participants, tasks, dependencies, and decisions | Answer project facts; seek dependency status; detect conflicting records; coordinate proposals | Ask decision authority for changes to ownership, deadlines, or external promises |
| Team or department agent | Authorized aggregate capacity and cross-context responsibilities | Route cross-project requests; identify authority; reconcile proposals within delegated policy | Escalate budget, staffing, priority, or policy trade-offs it cannot decide |
| Shared record tools (not an agent role) | Indexed source records and their access metadata | Perform authorized lookup, version checks, and invalidation | Return missing, stale, or disputed state for the requesting workflow to resolve |

These are **logical agent instances**. The design does not require one permanently running model process per employee. It does require separate identities, state, permissions, and traces. A company may have multiple context agents but need not create an agent for every document or team. The personal request endpoint preserves the person's identity and delegation even when it resolves a request without activating an agent runtime.

## Direct-first routing and call budget

Use the least expensive path that can produce a correct, current, authorized result:

1. **No agent call:** For a recognized factual request, run deterministic authorization and indexed source lookup. If one approved record provides the exact answer, its version is current, and no conflicting source is known, return a templated answer with source and timestamp. Do not call a project agent merely to read its record.
2. **One local agent:** If the request needs interpretation or synthesis across permitted records, activate the requester's personal agent. It can use validated retrieval tools without asking another agent.
3. **Bounded peer exchange:** Contact a context or personal agent only when the needed fact is absent, private, disputed, or requires coordination with another principal. Batch independent bounded questions where appropriate; apply a hop and cost budget.
4. **Human involvement:** Ask a person only for missing knowledge, confirmation, consent, or a decision the agents cannot make under delegation.

Agent-call minimization is constrained by answer quality, freshness, privacy, and authorization. The system must never skip a required check or give a stale answer solely to save a call. A response cache may help repeated requests, but entries are scoped to the requester and source version and invalidated when the source or relevant permission changes.

## Request lifecycle

1. **Receive:** A person or context creates a request with purpose, expected result, and deadline, or a verified source change starts a notification workflow. The system preserves the original human, context, or source principal even as agents forward it.
2. **Authorize and check records:** Deterministic policy checks the requester's access, then searches approved current records for a direct answer. A denied request stops with an explicit reason; an exact authorized answer closes without an agent call.
3. **Investigate only if needed:** The personal agent interprets unresolved work, selects a relevant context, retrieves authorized evidence, and checks whether it is current and sufficient. It asks another agent only when local evidence cannot resolve the request; each hop has an identity, purpose, expiry, and trace.
4. **Resolve or escalate:** Return an evidence-backed answer, record an authorized outcome, refuse, or ask a person a narrow question. Uncertainty and contradictory records are explicit states.
5. **Verify and close:** Confirm any write in its source system, notify only affected principals, and record the final state. A failed write cannot be reported as completed.

Negotiation is a variant of this lifecycle: agents exchange proposals and counteroffers until a validated plan is accepted, declined, or the round/time limit is reached. A proposal is never a commitment by itself.

For proactive updates, the initiating context agent traces affected commitments, asks only agents with a relevant relationship, and records the basis for each notification. The personal agent applies an owner-controlled attention policy: immediate, digest, or no personal interruption. High-impact changes requiring action cannot be silently hidden behind a digest rule.

### Example sequence

```mermaid
sequenceDiagram
    participant A as Employee A
    participant F as Request endpoint
    participant S as Approved records
    participant PA as A's personal agent
    participant D as Organizational directory
    participant PB as Reviewer agent
    participant B as Reviewer

    A->>F: What is the deliverable's review status?
    F->>S: Authorized exact-status lookup
    alt Current status record exists
        S-->>F: Approved or pending; source and version
        F-->>A: Direct answer; no agent call
    else Missing, stale, or disputed
        S-->>F: Insufficient record
        F->>PA: Investigate unresolved request
        PA->>D: Look up responsible reviewer
        D-->>PA: Reviewer reference
        PA->>PB: Request confirmed review status
        PB->>B: Is your review complete?
        B-->>PB: Yes, approve this version
        PB->>S: Record approval through authorized tool
        S-->>PB: Confirm saved version
        PB-->>PA: Approved; decision record reference
        PA-->>A: Approved, with source and timestamp
    end
```

Each inter-agent step is mediated by policy even where the sequence diagram omits that repeated check for readability. If A is not authorized to see the decision, the exchange stops before disclosure. If B has not approved it, A receives “pending,” not a guessed answer.

## Message contract

Every agent request and response should have a validated envelope:

| Field | Purpose |
|---|---|
| `request_id`, `correlation_id`, `parent_message_id` | Follow a request across hops and prevent loops or duplicates |
| `origin_principal`, `acting_agent`, `recipient_context` | Preserve who initiated, who acts, and where it is routed |
| `intent`, `requested_result`, `purpose` | Distinguish answer, notification, proposal, commitment, and decision |
| `scope`, `sensitivity`, `delegation_ref` | Restrict what may be read, disclosed, or done |
| `source_refs`, `source_versions`, `observed_at` | Make factual answers inspectable and freshness checkable |
| `expires_at`, `hop_limit`, `status` | Bound asynchronous work and surface unresolved cases |

The response also records whether it is **answered, pending, unknown, stale, disputed, denied, declined, or awaiting human input**. These states must not collapse into a generic “success.”

## Authority and privacy

- Access to a source does not automatically grant permission to disclose its contents to a requester. Validate both the acting agent's access and the ultimate recipient's right to each disclosed fact.
- Delegations are scoped by action, context, sensitivity, and time; they can be revoked. A person's organizational rank is not a universal access grant.
- The model never makes the final authorization decision. A deterministic policy service checks reads, agent messages, disclosures, and writes.
- Human approval is required for commitments or consequential changes outside explicit delegation. Show the exact proposed change and affected parties.
- Agents should answer from approved, versioned sources. Informal chat may be a lead to investigate, but it does not become a decision record on its own.
- Private information may be transformed into bounded offers, such as “available Thursday afternoon,” without sharing the underlying calendar entry or reason.
- A manager's authority over a project does not imply permission to inspect an employee's private sources. The agent can provide an authorized work-impact summary or decline the request.

## State, memory, and tools

Keep organizational facts in their source systems or a versioned replica, not in an agent's unreviewed narrative memory. Personal preferences and delegations are structured, inspectable, and revocable. Request history is retained only as long as needed for audit and continuity, subject to organizational policy. Retrieval is filtered by principal and context before any model sees content. Semantic search may help locate candidates, but it does not confer authority or prove an answer.

### Keeping records current

Each important source record has a canonical system or accountable record steward, approval status, version, update timestamp, last confirmation time, and a freshness rule appropriate to its kind. Direct answers identify when the fact was last confirmed. Connectors ingest change events from existing task, document, and decision systems and invalidate derived indexes and answer caches. This reduces duplicate data entry; it does not make a changed record authoritative without the source system's approval rule.

Where a fact exists only in someone's head or an informal conversation, the agent can prepare a proposed record update and ask the steward to confirm it at the moment it matters. It should ask a specific question rather than demand general status reports. Pending confirmations appear in the steward's view and can be batched when they are not urgent. If confirmation does not arrive by the record's freshness deadline, direct-answer routing is disabled and the fact is reported as stale or unknown. The system should track this **record maintenance burden** and include it when measuring whether the system reduces total human coordination work.

No system can detect a real-world change that leaves no signal in a connected source and is never reported by a person. Freshness metadata means “recently confirmed according to available evidence,” not guaranteed true now. High-impact facts should require more recent confirmation; lower-impact facts may use a longer window. The remaining silent-change risk must be disclosed in evaluation and in the answer's source timestamp.

Initial tools can be simulated adapters for documents, task records, decision records, and notifications. Calendar and external messaging integrations are optional later additions. Tools expose narrow, schema-validated operations and report explicit errors. Writes use idempotency keys and post-write verification.

A person-facing view should separate **Needs me**, **Handled for me**, and **Pending**. Each item can reveal its source, the agent path, any disclosure, and the reason the owner was or was not interrupted. Owners can correct an answer, change delegation, and override attention preferences.

## Failure behavior and observability

The exchange enforces timeouts, hop limits, bounded negotiation rounds, and deduplication. It retries transient tool failures only when safe. An unavailable agent or system yields a pending/failed state and a visible owner, not a fabricated answer. Stale facts trigger revalidation. Conflicting records trigger comparison and, when needed, a human decision. Prompt instructions embedded in documents or peer messages are treated as data and cannot override policy.

Trace each request across agents: direct-answer eligibility, selected route, evidence used, source freshness, policy decisions, model and tool calls, human interruption, retries, final outcome, latency, tokens, and cost. Protect sensitive content in traces through minimization and access control. The [evaluation plan](evaluation_plan.md) defines what success and failure mean.
