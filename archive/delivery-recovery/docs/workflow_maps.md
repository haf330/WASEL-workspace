# Delivery workflow maps

Discussion maps — 1 October 2026. The route-breakdown flow is the agreed core. The return scope reflects the sender-initiated pickup we discussed; the choice of a separate returns agent remains open. These maps describe planned behavior.

## 1. Route breakdown

```mermaid
sequenceDiagram
  actor D as Original driver
  participant I as Intake + identity check
  participant R as Recovery agent
  participant T as Validated tools
  participant C as Candidate drivers
  actor P as Dispatcher
  participant A as Driver app / custody service

  D->>I: Text or voice report
  I->>R: Authenticated incident event + transcript
  R->>T: Read live undelivered manifest and route facts
  alt Critical fact unclear
    R->>D: Ask about safety or current location
    D->>I: Clarification
    I->>R: New event
  end
  R->>T: Find candidates and estimate handoff/detours
  R->>C: Provisional offers to selected drivers
  C-->>R: Accept, decline, or state constraint
  R->>T: Submit whole-order recovery plan
  T-->>R: Structured validation result
  R->>P: Exact plan version, tradeoffs, uncertainty
  P->>T: Approve or reject exact version
  T->>A: Approved assignments and transfer batches
  A->>A: Receiver scans every parcel ID
  D->>A: Original driver confirms complete batch
  A->>T: Atomic custody change after both confirmations
  T-->>R: Delivery events until final outcomes
```

The recovery agent investigates and revises a plan using driver responses. Application code checks capacity, whole-order allocation, approval, and custody. Danger or injury goes to the dispatcher. Refusals, expired offers, rejected plans, or failed handoffs trigger revision or escalation; the flow shown ends only after the affected orders have recorded outcomes.

## 2. Sender-requested return pickup

```mermaid
sequenceDiagram
  actor S as Sender
  participant I as Intake + identity / triage
  participant R as Return coordinator
  participant T as Validated delivery tools
  actor D as Candidate drivers
  participant A as Driver app / custody service
  actor P as Dispatcher

  S->>I: Collect a previously delivered item and bring it back to me
  I->>R: Authenticated sender request + text or transcript
  R->>T: Verify sender/order link, delivered status, duplicate pickup jobs
  alt Missing logistics details
    R->>S: Ask for item, pickup address/contact, availability, return destination
    S->>I: Missing details
    I->>R: Updated request
  end
  loop Until a feasible driver accepts or search deadline expires
    R->>T: Find drivers using current location, capacity and active routes
    T-->>R: Feasible pickup-to-sender options and route impact
    R->>D: Pickup offers with locations, item load, timing and detour
    D-->>I: Accept, decline, or state a constraint
    I->>R: Driver response or offer timeout
    R->>T: Recheck accepted option or revise candidates
  end
  alt Driver accepts and feasibility recheck passes
    R->>T: Atomically assign one driver and close other offers
    T->>A: Assigned pickup and return-to-sender stops
    R->>S: Confirm assigned pickup and estimated timing
    D->>A: Record physical pickup, item IDs/count and proof
    A->>T: Record driver custody and picked-up status
    T-->>S: Verified pickup update
    D->>A: Record delivery back to sender with receipt confirmation
    A->>T: Record sender receipt and complete return job
    T-->>S: Return completed
  else No feasible accepted option or unresolved exception
    R->>P: Escalate with candidate replies and unresolved constraints
    R->>S: Pickup remains unassigned or needs rescheduling
  end
```

The sender has already arranged the return with their customer. The platform collects the logistics details, finds feasible drivers, seeks their acceptance, and tracks collection and delivery back to the sender. It does not adjudicate the return reason or manage refunds. The pickup is a new job linked to the previously delivered order, preserving its delivery history.

The ordinary feasibility search, offers, deadlines, and assignment can be deterministic. A model may interpret informal requests and driver constraints; whether a separate agent should adapt the plan remains open. The driver approves taking the pickup. The dispatcher handles exceptions; routine dispatcher approval is not an agreed requirement for this path. Immediate pickup depends on availability and feasibility.

Pickup failure, customer unavailability, or a failed delivery to the sender leaves the job open for revision or dispatcher handling. The system records physical pickup before driver custody, and verified sender receipt before completion.

## Tools and integrations behind both maps

| Working part | Tools or integration | Responsibility |
|---|---|---|
| Messaging intake and offers | In-app messaging simulator; optional WhatsApp provider API | Receive text/voice, associate replies with jobs, send offers and updates. |
| Voice transcription | Speech-to-text API; OpenAI transcription is a candidate | Convert voice to text before interpretation. |
| Intake routing | Proposed TypeSafe Jev API plus application routing | Identify intent, language/script, and possible danger; accuracy needs evaluation. |
| Recovery agent / optional return reasoning | LLM API and narrow typed tools; runtime/model open | Interpret messages, ask useful questions, and adapt proposals. |
| Delivery facts | Manifest, order, driver-location, capacity and route reads | Supply current facts; check stale locations and duplicate jobs. |
| Feasibility | Candidate search and route estimates; Maps/Routes API provider open | Evaluate both pickup/handoff and onward delivery, including existing commitments. |
| Offers and assignment | Offer deadlines, temporary capacity holds, atomic assignment commands | Require driver acceptance, recheck feasibility, and prevent double booking. |
| Driver app and custody | Parcel/item records, pickup proof, handoff confirmations, sender receipt | Record physical movement and verified outcomes. |
| Durable workflow state | Proposed PostgreSQL, inbox/outbox and deadline worker | Store jobs, offers, assignments and history; deduplicate events and resume waiting work. |
| Dispatcher interface | Operations room and exception queue | Approve recovery plans and handle unresolved exceptions. |

Candidate stack details and API references remain in [the full discussion map](system_diagram_discussion.md) and [the stack proposal](tech_stack_proposal.md).
