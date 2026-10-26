# WASEL: workflow maps

**Status: adopted project direction, 2 October 2026; proposed execution maps, not an implemented system.** WASEL uses one Operations agent to maintain a portfolio of 10–20 synthetic delivery orders. Ordinary code manages durable records, event handling, waits, permissions and validation. Routine human approval is removed; the agent executes changes within a configured Operating policy and escalates when it cannot proceed within that policy.

The agent investigates progress, coordinates arrangements and checks evidence as duties within one role. These are not separate agents or compulsory phases. See [functional model](functional_model.md), [agent design](agent_design.md), [warehouse operations](warehouse_operations.md), [demo scenarios](demo_scenarios.md) and [evaluation plan](evaluation_plan.md). The earlier recovery design remains in [the archive](../archive/delivery-recovery/README.md).

## 1. The physical operation

```mermaid
flowchart LR
  Sender["Sender: one collection job"] --> Collection["Collection driver: batch pickup"]
  Collection --> Receipt["Company warehouse: batch receipt"]
  Receipt --> Sort["Identify separate delivery orders and destinations"]
  Sort --> Hold["Prepare and hold until each planned dispatch"]
  Hold --> Routes["Different routes, drivers and days"]
  Routes --> Recipient["Each recipient: verified delivery order"]
```

A collection job can contain ten boxes for ten different recipients, or several boxes for one order. Preserve parent/child links, goods allocations and quantities; unknown labels or recipients remain unresolved. Delivery routes can mix orders from several collection jobs. Warehouse holding across days is normal until the recorded dispatch date, and warehouse arrival is an intermediate milestone rather than final delivery.

Warehouse staff, drivers and authorized recipients provide attributable confirmations of physical actions. These confirmations establish facts under the evidence rules; they are not routine human signoff on agent decisions.

## 2. Persistent maintenance by one agent

```mermaid
flowchart TD
  Event["Message, confirmation, document or due check"] --> Controller["Durable controller: identify, deduplicate, link and record"]
  Controller -- Known routine event --> Rules["Apply defined event rules and update due work"]
  Controller -- Judgment needed --> Snapshot["Build bounded short-term case context from current records"]
  Snapshot --> Agent["One Operations agent: investigate, coordinate and assess evidence"]
  Agent --> Tools["Typed tools: reads, questions, observations, evidence and waits"]
  Tools --> Records["Long-term memory: operational records, original sources and case history"]
  Records --> Agent
  Agent --> Plan["execute_change_plan: exact change within Operating policy"]
  Plan --> Validate["Code checks scope, feasibility, versions and all affected obligations"]
  Validate -- Checks pass --> Apply["Atomically apply change; retain remaining work"]
  Validate -- Stale or invalid --> Agent
  Apply --> Controller
  Agent --> Return["Return result, wait request or escalation"]
  Return --> Controller
  Rules --> Due["Persist owner, obligations and wake conditions"]
  Controller --> Due
  Due --> Event
  Return -- Unresolved or beyond policy --> Human["Escalation: human owner and follow-up; case stays open"]
  Human -- Explicit handback --> Controller
```

The controller starts bounded invocations of the same agent design. It does not keep an LLM generating while a participant is unavailable. Different cases can run concurrently, and one invocation can request several independent facts. Shared route or driver mutations still require application-owned locks/version checks; concurrency is not a reason to introduce separate specialist roles.

The diagram shows available interactions rather than an agent's fixed reasoning sequence. The agent may resolve a discrepancy through one record read, investigate several sources, revise a hypothesis after a reply, execute a permitted plan or escalate. A routine due check can establish that no intervention is needed.

## 3. Short-term and long-term memory

```mermaid
flowchart LR
  Event["Eligible case event"] --> Build["Controller: retrieve relevant current facts"]
  Long[("Long-term memory<br/>records, originals, evidence,<br/>case summaries and event history")] --> Build
  Build --> Short["Short-term working context<br/>goal, versions, hypotheses,<br/>open questions, pending replies and next action"]
  Short --> Agent["Operations agent"]
  Agent --> Retrieve["Read/search tools when more context is needed"]
  Retrieve --> Long
  Agent --> Persist["Persist source-linked findings and continuation"]
  Persist --> Long
  Persist --> Wait["Wait: invocation ends"]
  Wait --> Event
```

Short-term memory is a bounded working context for a case, refreshed on every resumption. The controller saves a structured working checkpoint on wait or run end. Pending replies and continuation notes survive in durable storage; the prompt itself is not the authoritative record. The agent does not receive the entire company's history. See [memory design](memory_design.md).

Long-term memory retains collection jobs, delivery orders, routes, commitments, waits, original messages, evidence and source-linked case summaries. Structured lookups and filtered text search come first. Summaries are derivative aids, not proof; the agent retrieves original sources where relevant, and tools recheck current versions before consequential effects. A previous case's outcome can suggest an investigation but cannot establish current readiness or participant consent. No vector database is required by this design.

## 4. One agent investigating and adapting

This walkthrough starts with an overdue warehouse update. The same initial symptom can have different causes and lead to different next actions.

```mermaid
sequenceDiagram
  participant C as Durable controller
  participant M as Long-term records
  participant A as Operations agent
  participant T as Validated tools
  actor P as Warehouse, driver or recipient
  actor H as Human operator
  C->>M: Read current case, related orders and relevant sources
  C->>A: Bounded short-term context and current objective
  A->>T: Read supporting records or ask targeted questions
  T->>P: Persist and deliver permitted questions
  A->>T: Request wait with expected replies and deadline
  T->>C: Persist continuation; end invocation
  P-->>C: Separate asynchronous reply or confirmation
  C->>M: Record reply; refresh current versions and related obligations
  C->>A: Resume same agent design with refreshed context
  Note over A: Choose next action from new evidence
  alt A supported within-policy change is available
    A->>T: execute_change_plan with exact affected records and versions
    T->>T: Check policy, availability, readiness, quantities and commitments
    T-->>C: Atomically apply plan or return structured rejection
    C->>C: Keep required order and route follow-up active
  else Physical outcome is reported
    A->>T: Read evidence and record source-linked assessment
    T->>C: Apply milestone only when defined evidence rules pass
    C->>C: Assess remaining case and order obligations
  else No supported action within authority or budget
    A->>T: Escalate unresolved facts, attempted options and deadline
    T->>C: Mark escalation_pending; pause agent effects on affected work
    T->>H: Request accountable ownership
    H-->>C: Accept case ownership
    C->>C: Keep open human-managed case; suspension continues
  end
```

There is no routine approval request. Participant availability and authorized physical confirmations remain necessary inputs when the selected action depends on them. Silence is not consent, an unanswered message is not availability, and a suggested time does not change a commitment until a valid Change plan is applied.

A tool rejection can lead to refreshed reads, a revised plan, another targeted question or escalation. It cannot be bypassed by a confident model explanation.

## 5. Main warehouse example

A delivery driver has five assigned orders. Three are ready, two are delayed, and one recipient closes soon. The Operations agent first gathers the information needed to choose a workable response. It can ask the warehouse about the two delayed orders while checking the recipient's receiving window and recorded driver availability.

If a supported within-policy plan exists, the agent can execute leaving with the three ready orders and arranging the remaining work. The change must cover the route, the driver and every affected order together. It must preserve a next assignment or an owned unresolved action for both orders left behind. Departure still requires warehouse release and driver loading evidence; editing a manifest does not establish that goods moved.

If evidence instead shows that a short wait preserves every commitment, the agent can retain the current plan and set a bounded follow-up. If no known feasible option exists, or the needed action exceeds policy, it escalates. These are evidence-dependent possibilities rather than a simulator script dictating the agent's actions.

A simpler release-reference problem remains useful as a test:

| New evidence | Possible warranted action | State consequence |
|---|---|---|
| Old pickup reference; warehouse confirms readiness under a corrected reference | Retrieve the authoritative correction and send it through a permitted channel | Correct instructions; release remains unverified until confirmed |
| Correct reference; goods unfinished | Clarify readiness and receiving constraints; explore a supported alternative | Retain blocker until a permitted plan is applied or escalation is owned |
| Warehouse response contradicts collection record | Retrieve the relevant source or ask a targeted clarification | Preserve conflicting observations; do not invent receipt or readiness |
| Relevant party refuses or does not reply | Clarify refusal, consult another valid source, request bounded wait or escalate | Keep owner, next action and deadline |

## 6. Autonomous Change plans and escalation

A Change plan names the exact affected collection jobs, orders, routes and commitments; expected versions; supporting sources and participant responses; the proposed actions; uncertainty; and the obligations remaining afterward. It can change only what the configured Operating policy permits.

The `execute_change_plan` tool checks actor and case authority, permitted action type, contact authority, relevant availability, required participation, recorded readiness, quantities, known feasibility, commitments and versions. It atomically rechecks the Operating policy version and every affected record, including a shared driver's workload. Execution may create instructions and outbox records; physical changes still require attributable confirmations. Unknown critical prerequisites, stale versions or conflicts return a structured rejection without partial application. The agent cannot mark its own plan valid or impersonate a physical confirmation.

Escalation is the exception path for missing authority, unresolved critical facts, unacceptable conflicts, repeated failures or exhausted investigation budgets. It includes the objective, sources, uncertainty, attempted options, requested decision and deadline. Requesting escalation sets `escalation_pending` and immediately suspends agent-initiated changes, ordinary messages and scheduled agent decisions on the affected work. Acceptance records a human owner and `human_managed` status while keeping the case open and suspended. Intake still records facts; late replies do not resume the agent. Explicit authenticated handback can resume work, while supported human resolution can end the case. Unaccepted escalations remain visible with controller-owned notifications and follow-up. Independent cases keep running; a shared plan or queued ordinary message cannot bypass the affected case's suspension.

## 7. Evidence, closure and overnight continuation

A driver saying “delivered” or uploading a document creates an Observation. Evidence tools check order identity, authorized source, required fields, supporting references and contradictions. A mismatched or disputed proof cannot establish a Verified milestone. The agent can find clarification or additional sources, but cannot manufacture receipt, release, loading or recipient delivery.

A case is resolved only when its specific blocker has a supported resolution or a valid plan has actually been applied, with no remaining case action. A Reschedule leaves the delivery order active with its future wake condition. Escalation is not case resolution. A child order closes only with verified delivery, confirmed return, or source-authenticated within-policy cancellation before pickup and no remaining obligations. Cancellation after pickup cannot erase goods or custody obligations. Completing one child does not close siblings or discard an unresolved parent quantity discrepancy.

Records, ownership, pending replies and wake conditions persist overnight and across process restart. A new event rebuilds short-term memory from current long-term records. Contradictory new evidence can reopen a resolved case. Retries and waits are bounded; failures preserve the trace and lead to owned escalation when further autonomous work is not warranted.
