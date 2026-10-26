# Delivery operations system diagram

**Discussion draft — 1 October 2026.** This shows the agreed delivery-recovery design and sender-initiated pickup of previously delivered items. Jev triage and the choice of an agent or deterministic coordinator for returns remain under discussion. It is a proposed architecture, not an implemented system or a decision to use every named API. The two focused maps are also available in [workflow_maps.md](workflow_maps.md).

**Legend:** blue = agreed recovery responsibility; purple = proposed addition; gray = supporting application code or data; orange = candidate external integration. Solid arrows show operational flow; dotted arrows show reads, estimates, or evaluation.

## 1. Complete system map

```mermaid
flowchart TB
  subgraph PEOPLE[People and interfaces]
    Driver["Drivers<br/>report, accept offers, confirm handoffs"]
    Sender["Senders<br/>request pickup of delivered items<br/>and receive return status"]
    Dispatcher["Dispatcher<br/>approves plans, resolves exceptions"]
    OpsUI["Operations room<br/>routes, incidents, return cases, timeline<br/>React/TypeScript/Vite candidate"]
    DriverApp["Driver app<br/>delivery status, parcel scans, two-party handoff<br/>web UI candidate"]
    MsgUI["Messaging channel<br/>in-app simulator first; WhatsApp candidate"]
  end

  subgraph INTAKE[Inbound message pipeline]
    Webhook["Webhook or simulator adapter<br/>event ID + raw message"]
    Identity["Identity and context check<br/>registered actor, active route/order, pending offer/case"]
    Media{"Voice note?"}
    ASR["Speech-to-text adapter<br/>retain audio + transcript"]
    Text["Text + relevant conversation context"]
    Jev["Jev triage — proposed<br/>danger/injury: Noul<br/>message category: Choice<br/>language/script: Choice"]
    Policy["Policy router in code<br/>confidence, safety, role, case association"]
    Human["Dispatcher queue<br/>danger, unclear, unauthorized, failed tools"]
    Routine["Routine delivery handler<br/>status and known app events"]
  end

  subgraph AGENTS[Agent responsibilities]
    Recovery["Recovery incident agent — agreed<br/>investigate, ask, contact candidates,<br/>build/revise recovery plan, monitor"]
    Returns["Return coordinator — agent role TBD<br/>collect pickup details, find feasible drivers,<br/>seek acceptance, monitor return to sender"]
    Model["LLM API + bounded tool loop<br/>exact runtime/model TBD"]
    Tools["Narrow typed tool gateway<br/>identity, stage, schema, idempotency checks<br/>FastAPI/Pydantic candidate"]
  end

  subgraph DOMAIN[Deterministic delivery engine]
    Facts["Read services<br/>manifest, orders/parcels, driver route,<br/>location age, capacity, commitments"]
    Candidates["Candidate + route calculations<br/>shortlist, detour, handoff ETA, uncertainty"]
    Offers["Offers and expiring capacity holds<br/>acceptance remains provisional"]
    Validate["Plan and return validators<br/>whole orders, capacity, feasibility,<br/>current version and authority"]
    Approve["Dispatcher approval command<br/>exact plan version, atomic recheck"]
    ReturnAssign["Return assignment command<br/>driver acceptance + atomic feasibility recheck"]
    Custody["Physical custody commands<br/>driver-to-driver handoff: both confirmations<br/>return: pickup record + sender receipt"]
    Delivery["Delivery/return outcomes<br/>delivered, rescheduled, pending/confirmed return"]
    Comms["Message policy + outbox<br/>recipient, language, approved facts/ETA"]
  end

  subgraph STATE[Durable state and operations]
    DB[("PostgreSQL — proposed<br/>SQLAlchemy/Alembic candidate<br/>orders, parcels, drivers, routes,<br/>incidents, return cases, offers, holds,<br/>plans, custody, event timeline")]
    Queue[("Inbox, deadlines, outbox<br/>dedupe, retries, wakeups")]
    Trace[("Agent/tool traces and metrics<br/>latency, tokens, cost, failures")]
  end

  subgraph EXTERNAL[Candidate external APIs]
    JevAPI["TypeSafe Jev API<br/>typed decisions"]
    LLMAPI["LLM provider API<br/>reasoning and multilingual dialogue"]
    SpeechAPI["Speech-to-text API<br/>voice transcription"]
    MapsAPI["Maps/Routes API<br/>travel estimates; provider TBD"]
    WhatsAppAPI["WhatsApp provider API<br/>optional live integration"]
  end

  subgraph EVAL[Offline evaluation]
    Scenarios["Synthetic scenarios<br/>incident and return fixtures"]
    Baselines["Comparison runners<br/>nearest driver, greedy rules, triage checks"]
    Reports["Results and failure analysis<br/>outcomes, safety, time, cost"]
  end

  Driver --> MsgUI
  Sender --> MsgUI
  MsgUI --> Webhook
  Webhook --> Identity
  Identity --> Media
  Media -- yes --> ASR
  Media -- no --> Text
  ASR --> Text
  ASR -. transcription .-> SpeechAPI
  Text --> Jev
  Jev -. typed questions .-> JevAPI
  Jev --> Policy
  Policy -- danger / uncertain --> Human
  Policy -- route interruption / driver reply --> Queue
  Policy -- return request / return reply --> Queue
  Policy -- routine event --> Routine
  Routine --> Delivery
  Queue -- incident event --> Recovery
  Queue -- return event --> Returns
  Queue -- deadline --> Recovery
  Queue -- deadline --> Returns
  Recovery --> Model
  Returns --> Model
  Model -. model call .-> LLMAPI
  Recovery --> Tools
  Returns --> Tools
  Tools --> Facts
  Tools --> Candidates
  Tools --> Offers
  Tools --> Validate
  Tools --> Comms
  Candidates -. estimate .-> MapsAPI
  Validate -- recovery plan --> Approve
  Validate -- accepted return pickup --> ReturnAssign
  ReturnAssign --> Delivery
  Dispatcher --> OpsUI
  OpsUI --> Approve
  OpsUI --> Human
  OpsUI --> Delivery
  Approve --> Delivery
  Driver --> DriverApp
  DriverApp --> Custody
  Custody --> Delivery
  Delivery --> Comms
  Comms --> Queue
  Queue -- outbound message --> MsgUI
  MsgUI -. live channel .-> WhatsAppAPI
  Facts <--> DB
  Offers <--> DB
  Validate <--> DB
  Approve <--> DB
  ReturnAssign <--> DB
  Custody <--> DB
  Delivery <--> DB
  Queue <--> DB
  Recovery --> Trace
  Returns --> Trace
  Tools --> Trace
  Trace --> Reports
  Scenarios --> Recovery
  Scenarios --> Returns
  Scenarios --> Baselines
  Baselines --> Reports

  classDef agreed fill:#dceeff,stroke:#2672b8,color:#102c48;
  classDef proposed fill:#efe3ff,stroke:#8a50c5,color:#35204a;
  classDef support fill:#edf0f3,stroke:#647482,color:#25323c;
  classDef external fill:#fff0d6,stroke:#bd8123,color:#49320d;
  class Recovery,Driver,Dispatcher,OpsUI,DriverApp,Offers,Validate,Approve,Custody,Delivery agreed;
  class Jev,Returns,Sender proposed;
  class MsgUI,Webhook,Identity,Media,ASR,Text,Policy,Human,Routine,Model,Tools,Facts,Candidates,Comms,ReturnAssign,DB,Queue,Trace,Scenarios,Baselines,Reports support;
  class JevAPI,LLMAPI,SpeechAPI,MapsAPI,WhatsAppAPI external;
```

## 2. Route-breakdown path (agreed core)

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

## 3. Return-request path (agreed scope; coordinator design open)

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

## Boundaries to discuss

1. **Jev is a triage model.** Its proposed questions match the screenshot: safety (`Noul`), category (`Choice`), and language/script (`Choice`). Voice must be transcribed first. For Arabic and Arabizi, its accuracy is unverified; low-confidence safety or intent decisions go to a person or a stronger interpreter.
2. **Return scope is agreed.** The sender has already settled the return with their customer. The sender requests pickup of an already delivered item from the customer's location and transport back to the sender. Return reasons, refunds, customer disputes, and intercepting undelivered orders are outside this workflow. The coordinator asks only for missing logistics details and seeks acceptance from feasible drivers. Driver acceptance is required; routine dispatcher approval is not established for this path. A separate agent remains a design question: the ordinary search/offer/assignment flow can run deterministically, while interpretation and adaptation may justify model use.
3. **One delivery ledger serves both workflows.** Validated application commands own assignments and custody. Driver availability and capacity must account for recovery jobs and return pickups together. A return pickup is a new job linked to the original delivered order; it preserves that delivery history. Duplicate requests cannot create competing pickups for the same items.
4. **Maps, WhatsApp, transcription, model, and runtime choices remain open.** The in-app simulator and recorded route estimates can support a reproducible demo; external adapters can be substituted through typed interfaces.
5. **The outcome remains physical.** An approved return is pending until a complete handoff and receipt are recorded. A customer message alone cannot close a return.

## API documentation used for the candidate boxes

- [TypeSafe Jev primitives](https://docs.typesafe.ai/introduction), [inputs and language support](https://docs.typesafe.ai/models)
- [OpenAI speech-to-text API](https://developers.openai.com/api/docs/guides/speech-to-text) — candidate transcription service
- [Google Routes API](https://developers.google.com/maps/documentation/routes) — candidate travel-estimate service
- [Twilio WhatsApp testing environment](https://www.twilio.com/docs/whatsapp/sandbox) — candidate live channel
