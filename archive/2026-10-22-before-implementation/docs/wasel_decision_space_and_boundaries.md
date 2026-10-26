# WASEL: decision space and responsibility boundaries

This explanation uses the existing WASEL design at commit `627393088fe3f5286f3d9681998d3796bac0adfe` and the final poster `wasel_a1_with_problem_hooks.pdf`. It does not change the project. There is no implemented runtime or measured agent advantage. Tool contracts, the detailed invocation rules, evidence requirements and numerical policy limits remain proposed or open.

The central distinction is: **ordinary software handles defined events, calculations and safeguards; the agent may choose the next useful investigation or permitted response when that choice is unclear; the dispatcher owns exceptions beyond delegated authority or supported autonomous resolution.**

An exception does not automatically justify invoking an agent. A fixed clarification or recovery procedure may be sufficient.

## 1. The whole operating system

The physical journey has a sequence. The agent's investigations do not have to follow that sequence.

```mermaid
flowchart LR
  S["Merchant / sender"] -->|Goods for a collection job| CD["Collection driver"]
  CD -->|Physical handover| W["Company warehouse"]
  W -->|Identified, ready orders| DD["Delivery driver"]
  DD -->|Physical handover| R["Customer / authorized receiver"]
```

One collection can contain several delivery orders; one order can contain several boxes. Children may depart on different days and routes. Planned warehouse holding is normal. A warehouse receipt completes the collection leg, not the recipient delivery.

### Human actors and their authority

Requests, participant agreement, physical confirmation and dispatcher authorization are different things. A request is not an applied plan. A reported physical event is not automatically a verified milestone.

| Actor | Responsibility and information / confirmation | Requests, agreements and change authority | What WASEL sends or presents |
|---|---|---|---|
| Merchant / sender | Supply collection details, goods identifiers, readiness and attributable instructions; clarify identity or release constraints. | Can request or agree to arrangements within its authority. Cannot change global policy, assign another actor's authority, or erase goods already in custody. General cancellation rights or a cancellation portal are not specified. | Focused collection/identity questions, supported status updates and applied collection instructions. |
| Collection driver | Collect and transport goods; report progress, availability and constraints; provide attributable pickup information and handover claims. | Can state its own constraints and respond to arrangements. Does not freely edit route assignments. Its drop-off report alone cannot establish warehouse receipt. | Collection instructions, supported corrections, arrangement updates and questions about the actual pickup/handover. |
| Warehouse staff | Confirm receipt and quantities, sorting/allocation, readiness and physical release; report discrepancies. | Confirm warehouse facts and relevant arrangements within their authority. Cannot make absent goods ready through a status edit or invent an unidentified order. | Readiness/receipt questions and permitted operational instructions. Detailed board access permissions remain unspecified. |
| Delivery driver | Report availability and progress, confirm actual loading, submit delivery outcomes/evidence and clarify discrepancies. | Can supply its constraints and confirmations. A delivery claim or uploaded document does not by itself authorize verified delivery. | Route/assignment instructions, receiving updates and focused loading/delivery-proof questions. |
| Customer / receiver | Supply receiving windows, permitted receiving arrangements and attributable receipt confirmation; dispute missing or incorrect delivery. | Can request or agree to an arrangement within recorded authority. A preferred time does not automatically reschedule a route. Silence is not agreement. | Supported delivery updates, confirmation requests and proposed/applied arrangements relevant to that order. |
| Human dispatcher / operator | Review the operations board, accept escalation ownership, handle exceptions beyond agent authority, record supported manual resolution and explicitly hand work back. | Owns exceptional decisions outside delegated agent policy through authenticated operator actions. Cannot manufacture physical evidence, erase custody obligations or declare an unknown physical fact true merely by approving it. | Escalation with sources, attempts, uncertainty, impacts, remaining options, required decision and follow-up deadline. |

Separate portals for every participant, universal order access, account administration and a finished policy-management screen are not specified. The same driver may perform collection and delivery roles at different times.

### Software actors

| Component | Information it receives | Responsibility and authority |
|---|---|---|
| WASEL agent | A bounded current case snapshot, sourced operational records and selected tool results. | Select reads, questions, hypotheses, arrangements, evidence assessments, updates, waits or escalation. Can request only proposed scoped tools. No arbitrary database writer, policy editor or specialist-agent invocation tool. |
| Deterministic controller / application | Authenticated events, records, due checks, tool results, waits and operator commands. | Associate/deduplicate events; process known transitions; preserve ownership, deadlines and state; enforce budgets/concurrency; build refreshed context and resume eligible work. The application tool gateway checks permissions, policy, feasibility, current versions and evidence, and applies valid effects. |

The controller and tool gateway are distinct responsibilities within ordinary application code. Persistence and safe transactions are not performed by model reasoning.

```mermaid
flowchart TD
  S["Sender"] -->|Instructions and readiness| C["Controller: record and associate events"]
  CD["Collection driver"] -->|Pickup and progress reports| C
  W["Warehouse staff"] -->|Receipt, quantity, readiness, release| C
  DD["Delivery driver"] -->|Loading, progress, delivery evidence| C
  R["Receiver"] -->|Availability, confirmation, dispute| C
  C -->|Known routine event| K["Ordinary event rules"]
  C -->|Uncertain work needing a next-action choice| A["Operations agent"]
  K --> G["Validated application commands"]
  A -->|Selected tool calls| G
  G --> L["Persistent records, obligations and outbox"]
  L --> C
  A -->|Owned unresolved exception| H["Human dispatcher"]
  H -->|Authenticated resolution or explicit handback| C
```

Normal operation: complete attributable confirmations pass defined rules and update records, while future obligations stay scheduled. No model is needed merely to copy a confirmed quantity or process a routine receipt.

Exception: the driver says goods were dropped off but warehouse receipt is absent. Code detects the discrepancy. A standard warehouse-confirmation request may suffice. An agent becomes a candidate when the cause, useful next source or appropriate response remains unclear.

## 2. The agent's decision space

The lines below mean **available capabilities**, not execution order. The agent is an internal part of WASEL; for this map it acts against the narrower boundary of validated operational services.

```mermaid
flowchart LR
  A["Operations agent"]
  subgraph INS["Inspect / understand"]
    I1(["Current case, commitments and ownership"])
    I2(["Related jobs, orders and warehouse records"])
    I3(["Routes, workload, availability and authority"])
    I4(["History, original messages and evidence"])
  end
  subgraph INV["Investigate"]
    Q1(["Identify the missing fact that matters"])
    Q2(["Choose source, question and priority"])
    Q3(["Request specific evidence or clarification"])
    Q4(["Reuse an existing answer; stop low-value inquiry"])
  end
  subgraph OPT["Reason about options"]
    O1(["Compare supported alternatives"])
    O2(["Consider downstream and other-order impacts"])
    O3(["Select a candidate for code feasibility checks"])
    O4(["Decide enough is known, wait, or no option exists"])
  end
  A --- I1
  A --- I2
  A --- I3
  A --- I4
  A --- Q1
  A --- Q2
  A --- Q3
  A --- Q4
  A --- O1
  A --- O2
  A --- O3
  A --- O4
```

```mermaid
flowchart LR
  A["Operations agent"]
  subgraph ACT["Coordinate / act through tools"]
    X1(["Send sourced updates or applied instructions"])
    X2(["Record observation, uncertainty or agreement"])
    X3(["Request execution of a permitted exact plan"])
    X4(["Assess evidence; request a missing confirmation"])
    X5(["Request a bounded wait for an event or reply"])
    X6(["Escalate with evidence and a needed decision"])
  end
  subgraph STOP["Choose less action"]
    N1(["Keep the current supported plan"])
    N2(["Avoid a needless or repeated question"])
    N3(["Do not promote an unsupported claim"])
    N4(["End the run with existing follow-up intact"])
  end
  A --- X1
  A --- X2
  A --- X3
  A --- X4
  A --- X5
  A --- X6
  A --- N1
  A --- N2
  A --- N3
  A --- N4
```

What the agent may reason about:

- Which uncertainty actually prevents a decision, and whether its answer is already in a source.
- Whether the merchant, collection driver, warehouse or authorized receiver is the useful next contact. It can choose independent questions concurrently.
- Whether a short wait, partial departure, permitted reassignment, reschedule or factual instruction correction is worth testing.
- Which receiving windows, driver commitments, related orders or parent collection obligations matter to the candidate arrangement.
- Whether current evidence is sufficient to attempt a permitted action, or whether further inquiry, waiting or escalation is necessary.
- Whether another contact would add information, merely repeat an answered question, or consume the remaining budget without benefit.

What remains ordinary software:

- Retrieving an exact record; matching identifiers; calculating whether supported timings fit a window.
- Checking all affected constraints, record versions, authority and required agreements before execution.
- Enforcing evidence requirements and applying a milestone.
- Persisting a chosen wait and ensuring outstanding work survives restart.

The agent may select which plan to test; `check_plan` computes feasibility. It may select the next fact to acquire; it cannot invent that fact. It may identify remaining work; retaining obligations is also a mandatory application invariant, not a discretionary choice.

Two requested behaviors belong elsewhere: **not invoking the agent at all is a controller decision**. **Not invoking a specialist is the adopted architecture**: there is no specialist-invocation tool. Neither is a meaningful extra model-selected tool capability.

Doing nothing must preserve responsibility. If an adequate future checkpoint already exists, end without an unnecessary effect. If a new wait is needed, record its anticipated event and deadline; do not silently forget the order.

## 3. One reported problem, different first choices

Common report: **Collection driver: "I am at the merchant. They will not release the goods."**

The controller has already supplied the authorized current case context. Each row below changes known context, not information hidden from the model. These are hypothetical illustrations of existing capabilities. The repository's literal two-cause refusal example concerns warehouse pickup; sender collection is supported by the broader design.

| Possible first choice | What changed in known context? | Why this is useful; first tool(s) |
|---|---|---|
| Ask the merchant | The collection is valid, but there is no recorded refusal reason; an authorized contact is available. | Establish the cause rather than speculate. `send_question`: "What prevents release of collection X?" |
| Inspect history | Context says the refusal was discussed earlier; the original answer is outside the snapshot. | Avoid asking the same question again. `search_history`, then `read_source` if the original matters. |
| Check the pickup reference | The driver's cited reference may be superseded; the current source has not been inspected. | A precise instruction mismatch may explain the refusal. `read_source` for the authoritative instruction. |
| Inspect downstream commitments | A current sender confirmation already explains a preparation delay; its route consequences are unknown. | Do not ask why again; determine whether waiting breaks a later commitment. `read_related_operations`, then possibly `check_plan`. |
| Inspect other affected orders | The driver has other collections or the parent batch feeds several child deliveries. | Avoid solving this pickup by breaking another order. `read_related_operations`. |
| Check another driver's availability | A current source establishes that a correctly assigned replacement can collect, while the current driver cannot meet the constraint. | Decide whether reassignment is worth pursuing. `read_availability`; agreement and execution checks still apply. |
| Test same-day feasibility | A candidate arrangement and all its required current inputs are already known. | Test the candidate instead of collecting duplicate information. `check_plan`. A pass does not reserve a driver. |
| Wait | An inquiry is already acknowledged and pending; its deadline has not passed and no immediate commitment is endangered. | Another message adds no value now. `request_wait` for the identified reply/deadline. |
| Escalate immediately | Current facts establish a necessary decision beyond delegated policy and no supported permitted alternative. | More questions cannot create authority. `escalate_case`. |
| Act without another question | Exact current authoritative records already establish a permitted correction, with its required inputs available. | `execute_change_plan` can apply it after fresh checks, without another inquiry. The tool may still reject it; actual pickup remains unverified. |
| Never invoke the agent | The same report/event ID has already been received and handled. | Controller deduplication prevents a second effect and retains the existing case. No model-selected tool is needed. |

Some rows are also excellent workflow cases. A known reference mismatch, a fixed pending-reply rule, a defined feasibility calculation and known outside-policy routing do not become agentic merely because a model selects them.

Even with the same current facts, there can be more than one reasonable investigation order. If the merchant's release reason is unclear and the reference source is available:

- Read the reference first. If it is current and matches, ask the merchant what prevents release.
- Ask the merchant first. If its answer provides a source-supported correction, a separate search may be unnecessary.
- Retrieve the reference and ask the independent question concurrently when the contact budget and urgency justify it.

Every realized execution has an order. **The agentic distinction is that the next action is chosen from current observations rather than prescribed in advance.** Different ordering alone is not a benefit.

### Relate this to the poster

The poster's three-ready/two-delayed situation can be a consequence of that collection refusal. Orders 04 and 05 may be delayed upstream rather than unfinished in the warehouse.

- If current evidence suggests missing warehouse receipt, inspect collection sources or ask the collection driver; do not keep asking warehouse staff to prepare absent goods.
- If supported receipt already exists but readiness is unknown, ask warehouse staff about preparation.
- If readiness is known but a route conflict remains, inspect receiving windows or driver workload first.
- If the current record already establishes a feasible arrangement with all required agreements, test/apply it instead of repeating questions.

The choices "wait / send the three / another driver" are candidate arrangements, not three compulsory steps. Both delayed orders retain an owner and next action. Applied plans, actual loading and verified recipient delivery remain separate.

## 4. Deterministic controller: work without an agent

This is an explanatory interpretation of the documented responsibility split, not an implemented invocation classifier. The repository says code handles known routine events and due checks; uncertain work receives a current case context. Exact routing criteria remain unspecified.

```mermaid
flowchart TD
  E["Message, confirmation or due check"] --> IN["Authenticate, associate, deduplicate and persist"]
  IN --> D{"Duplicate or invalid event?"}
  D -->|Yes| REJ["Prevent duplicate effect or reject invalid input"]
  D -->|No| K{"Defined routine rule has sufficient current inputs?"}
  K -->|Yes| RULE["Apply validated rule or retain existing follow-up"]
  RULE --> END["Save records, owner and next checkpoint; no agent"]
  K -->|No| U{"Does the next useful investigation or response need judgment?"}
  U -->|No: a fixed procedure suffices| FIX["Run defined clarification, calculation or wait procedure"]
  FIX --> END
  U -->|Yes| A["Invoke Operations agent with scoped fresh context"]
  A --> G["Selected actions still pass application checks"]
```

| Ordinary software behavior | Concrete example | Boundary |
|---|---|---|
| Record a structured confirmation or optional scan | Store an identified receipt with source/time/quantity. | Parcel scanning is optional; no scanner integration is already implemented. |
| Validate required fields and identifiers | A receipt lacks an order reference; exact matching finds a wrong-order document. | Detection is deterministic. Unclear identity still cannot be guessed. |
| Detect due or overdue work | Compare the recorded dispatch/checkpoint time with the clock. | Planned tomorrow dispatch is not overdue today. |
| Detect missing proof or quantity mismatch | Ten expected units versus eight confirmed; required proof absent. | A flag is not a causal explanation or a physical truth finding. |
| Deduplicate events/effects | The same driver message arrives twice. | No second instruction or model run merely for the duplicate. |
| Enforce permissions/policy/budgets | An actor lacks access, a contact budget expires, or a proposed action is forbidden. | The agent cannot override the rejection. |
| Calculate feasibility/deadlines | Check supported timings against receiving windows and driver commitments. | The model may choose the candidate; arithmetic belongs in code. |
| Apply known transitions and closure | Complete, attributable routine evidence passes the defined milestone rules; terminal obligations are satisfied. | Closure cannot rely on a claim alone or erase siblings. |
| Handle a straightforward reference correction | A defined rule finds an exact, current authoritative replacement reference and may send it. | Correction is not confirmed pickup. |
| Run predictable follow-up | A fixed contact must provide a missing receipt; send the standard request and wait to a deadline. | This can be a workflow even if a model interprets the language. |

Good no-agent cases: a duplicate event; a complete valid routine receipt; correctly scheduled holding; a current matched confirmation requiring a defined state update; an already pending reply that needs no changed decision; a standard missing-field request.

Candidate agent work begins when, for example, a vague refusal has several explanations, sources contradict each other, it is unclear whom to ask next, or competing arrangements affect several commitments. A capable fixed procedure may still handle these; invocation is a design choice to evaluate, not a logical necessity.

## 5. Dispatcher boundary and escalation

The current design permits supported within-policy reassignments, partial departure, rescheduling and corrections without routine dispatcher signoff. It does **not** define all consequential changes as human-only. Exact policy limits remain open. A high-risk action requires human handling when the configured policy excludes it from delegated autonomy or the required authority is unavailable.

```mermaid
flowchart TD
  B["Necessary action beyond delegated policy or authority"] --> P["Escalation package"]
  F["Critical evidence or required agreement remains unavailable"] --> P
  N["No supported permitted option; useful inquiry or budget exhausted"] --> P
  T["Repeated tool failures prevent supported progress"] --> P
  P --> HOLD["Open case: pause agent changes, ordinary messages and scheduled decisions"]
  HOLD --> H["Dispatcher accepts ownership"]
  H --> INV["Investigate or decide within human authority"]
  INV --> RES["Record supported manual resolution"]
  INV --> BACK["Explicit authenticated handback"]
  BACK --> C["Controller refreshes facts, policy and ownership before resuming"]
  L["New incoming facts"] --> STORE["Continue recording; no automatic agent resumption"]
  STORE --> H
```

Missing facts are not always an immediate escalation: targeted inquiry or a supported bounded wait may still be useful. Irreconcilable evidence stays unresolved. No calibrated confidence/risk threshold is currently defined. The dispatcher cannot make an unknowable physical fact known merely by accepting the case.

An escalation must include:

1. What happened and which collections/orders/routes are affected.
2. Supported facts, original sources and their times.
3. What remains unknown or contradictory.
4. Records checked, questions asked, answers received and failed attempts.
5. Operational impact, commitments and remaining feasible options.
6. The exact decision or authority needed from the human.
7. Ownership and follow-up deadline; obligations that remain open.

Concrete illustration: "Collection X remains uncollected. The sender's current reply says preparation cannot finish within the planned window. The current route has no supported within-policy alternative. Recipient order 01 closes soon. We checked the linked routes and contacted the registered sender. Decide the permitted next disposition; no goods movement or new agreement is assumed."

This is an illustrative handover, not an existing executed case. Human acceptance is not completion. Incoming replies are retained during human handling, and only explicit handback resumes agent effects.

## 6. The fourteen tools form a menu

Calling a tool is not automatically agentic. The model's choice of which tool and question to use next is the candidate adaptive component. The tools themselves execute ordinary code.

| Proposed tool | Choice the agent can make | What code must do |
|---|---|---|
| `read_case_context` | Refresh the relevant objective, obligations and current facts when needed. | Return a bounded, scoped current snapshot. The controller already supplies initial context; this is not a compulsory first call. |
| `read_related_operations` | Select relevant parent/child orders, warehouse records, routes or workload. | Retrieve current authorized data. Execution independently covers the full affected set. |
| `search_history` | Seek an earlier answer or source that could distinguish explanations. | Search authorized history; preserve source links and uncertainty. |
| `read_source` | Inspect an original message, receipt or document. | Retrieve the authorized original; report unsupported/uncertain extraction. |
| `read_availability` | Inspect whose availability or authority matters now. | Return recorded values/timestamps; stale or absent facts remain unknown. |
| `check_plan` | Test a particular candidate arrangement. | Calculate/check policy and feasibility. A pass is not a reservation. |
| `send_question` | Choose whom to ask, wording, specific evidence and priority. | Enforce registered contacts, scope, message/contact limits and persisted sending. |
| `send_factual_update` | Choose useful supported information or applied instructions to communicate. | Enforce audience, ownership and message policy. |
| `record_observation` | Record a source-linked interpretation or uncertainty. | Preserve provenance; do not establish a verified milestone. |
| `record_provisional_agreement` | Record willingness for an exact arrangement. | Preserve attributable source, scope and expiry; do not apply the plan. |
| `execute_change_plan` | Request application of a supported permitted exact change. | Fresh atomic checks of policy, authority, constraints, agreements and affected versions; apply all or reject. |
| `record_evidence_assessment` | Assess support, missing evidence or contradiction. | Apply configured evidence requirements before any verified milestone. |
| `request_wait` | Select a useful expected event/reply and bounded deadline. | Persist continuation, end the invocation and later rebuild fresh context. |
| `escalate_case` | Identify why supported autonomous work cannot continue. | Keep case open, pause effects, notify/track ownership and retain obligations. |

### Same tools, different orders

- **History before asking:** the snapshot indicates an earlier readiness answer. Use `search_history`, inspect the original if necessary, then avoid asking again if it is current and adequate.
- **Availability before history:** a current sender answer already establishes that a replacement driver is necessary. The decision-changing unknown is whether one is available; use `read_availability`. History is useful only if a later uncertainty requires it.
- **Evidence before contact:** delivery is disputed and extraction is uncertain. Inspect `read_source` before asking people to explain a document you have not read.
- **Contact before further retrieval:** the exact blocker is absent from records and the responsible registered participant can answer it. Use `send_question`; its reply determines the useful next read or action.
- **Optional feasibility check:** `check_plan` can be useful to compare candidates. If a fully supported exact plan is already selected, the agent may call `execute_change_plan` directly; the fresh execution checks still apply.

Short invocations are legitimate:

- `escalate_case` only, when the current context already establishes the authority boundary.
- `request_wait` only, when a useful inquiry is already pending and needs a persisted continuation.
- `read_source` then `record_evidence_assessment`, when one original resolves the evidence question and configured requirements pass.
- `check_plan` then `execute_change_plan`, when complete current inputs and agreements already exist.
- No new effect, when the current plan and existing follow-up remain supported. Routine events should preferably avoid model invocation altogether.

## 7. Architecture: software, LLM, agent and human

| Layer | Concrete contribution | Important limit |
|---|---|---|
| Ordinary application software | Data retrieval, fixed procedures, clocks, arithmetic, records, messages, persistence, permissions, concurrency, hard constraints and state transitions. | It can also implement sophisticated workflows. None of these capabilities proves a need for an agent. |
| LLM with current context | Interpret free-form language, compare explanations, compose a focused question and recommend an arrangement. | It is also software. There is no universal operational task it can do that other software logically cannot. Its practical hypothesis is handling varied language/context with fewer bespoke rules; accuracy must be measured. |
| WASEL agent | Repeatedly choose among tools and next actions under a standing goal; obtain new observations, request permitted effects, wait and adapt after resumption. | Its reasoning is still model reasoning. Durable state, safeguards and actual effects come from the surrounding application. |
| Human dispatcher | Own escalated decisions beyond delegated autonomy, accept responsibility, perform authenticated manual handling and explicitly return work. | The human still needs evidence and real operational cooperation; approval cannot manufacture physical truth. |

### If one powerful LLM receives every current fact

At that moment, it can give the same recommendation WASEL's model might give. WASEL does not possess an extra magical reasoning ability.

The remaining difference is the ability to **carry the objective through later events and real effects**:

```mermaid
flowchart LR
  subgraph ONE["One-shot recommendation"]
    F["All current facts"] --> M["LLM"] --> REC["Recommendation"]
  end
  subgraph AG["Proposed WASEL agent"]
    C["Goal and current context"] --> A["Choose a useful next action"]
    A --> T["Validated read, question, effect, wait or escalation"]
    T --> S["Actual result and persistent pending work"]
    S -->|A later eligible observation| C
  end
```

The sender's later reply did not exist in the original prompt. Someone must send the selected question, receive and associate the reply, preserve pending work, refresh changed constraints and choose whether the earlier recommendation still applies. Someone must also enact an exact permitted change and monitor the required physical confirmations afterward.

If code always executes a fixed next-step sequence after the LLM's recommendation, that is an LLM-assisted workflow. If the model keeps selecting the next useful reads/actions from new results, within the standing objective and safeguards, that is the proposed tool-using agent.

An agent run is still a sequence of calls. What is not fixed is the complete future sequence in advance. Waiting ends the current model invocation; the controller provides continuity.

## 8. What would actually justify the agent?

The weak argument is: "We need an agent to notice missing IDs, check deadlines, validate receipts, remember tomorrow's work or calculate whether a route fits." Ordinary software handles those requirements.

The stronger hypothesis is: "When the next useful inquiry or response depends on varied, incomplete or contradictory observations, a model choosing the next action may handle some dispatcher investigation more effectively than a maintained fixed procedure."

That hypothesis requires a fair comparison. Both arms must have the same data, contacts, language extraction, policy, tools, autonomous authority, controller, deadlines and budgets. The workflow must include clarification, alternative contacts, refusals/timeouts, rescheduling, disputed proof and escalation. Compare supported outcomes and human decisions/contact burden against total cost, latency and violations.

If a small set of fixed procedures resolves the intended exceptions efficiently, use those procedures. Different tool order, a fluent explanation or a saved checkpoint does not by itself establish an advantage.

### Existing source anchors

- [Current repository status](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/README.md#L5): design/research/evaluation, no runtime or measured results.
- [Actors and interfaces](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/functional_model.md#L15): actor duties, authority and operations board.
- [Responsibilities, not a mandatory sequence](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/functional_model.md#L38).
- [Agent tools](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/agent_design.md#L33): fourteen proposed contracts.
- [Autonomy, controller, waits and escalation](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/agent_design.md#L52).
- [Physical evidence and poster anchor](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/warehouse_operations.md#L39).
- [Known events versus uncertain work](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/agent_design.md#L62).
- [Remaining policy/evidence decisions](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/tech_stack_proposal.md#L125).
- [Competitive workflow comparison](https://github.com/haf330/NORA/blob/627393088fe3f5286f3d9681998d3796bac0adfe/docs/evaluation_plan.md#L23).
