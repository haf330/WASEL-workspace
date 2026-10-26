# Delivery recovery: functional model

**Status:** Agreed conceptual design. The application-oriented path, Lebanon-wide setting, operations-room scope, parcel-accountability objective, and dispatcher approval of changed assignments and reschedule/return decisions are confirmed. The agent workflow is the project focus; routine route planning is supporting functionality. Routing reliability and exact operating hours remain open. The first implementation uses one incident agent; this document does not choose a maps provider, technology stack, or poster layout.

## Purpose and setting

The system helps a dispatcher recover a route when a driver cannot continue. Its aim is to account for every affected parcel and reach a recorded outcome: delivered, rescheduled, or returned. On-time delivery matters, but the system does not promise it when recovery makes that impossible.

The intended setting is a courier operation serving Lebanon with one central dispatch team and one depot in the initial workflow. The reference workload is approximately 40 active drivers, a few hundred deliveries per day, and up to two simultaneous recovery incidents. Exact operating hours remain open. The system covers route interruptions generally. Its anchor incident is a vehicle breakdown: the driver is safe, responsive, and still has undelivered parcels. A report of danger or injury goes directly to the dispatcher.

## People and interfaces

| Participant | Role in the recovery |
|---|---|
| Original driver | Reports the interruption through WhatsApp-style messaging, answers only critical questions, and confirms the receiving driver's parcel record at handoff. |
| Replacement driver | Receives an offer through messaging, accepts provisionally, declines, or states a constraint. At handoff, enters the parcel count and individual IDs in the driver app. |
| Dispatcher | Reviews the proposed plan and alternatives, approves changed assignments, rejects with a reason, changes a constraint and requests replanning, or takes over manually. One named dispatcher owns each incident at a time; ownership can be transferred with a recorded handover. |
| Customer | Receives concise information relevant to their delivery: a factual disruption notice or, after approval, an estimated delivery window. |
| Sender | Receives an update when an order is rescheduled, returned, or needs their action. |

The provisional channel split is messaging for incident reports and driver offers, and the driver app for delivery status and handoff confirmation. A dispatcher can also open an incident after a phone report; the source is recorded. The operations room manages drivers and parcels, creates and assigns routes, tracks deliveries, and handles incidents and plan review. Routine route creation may be simple because the agent workflow is the project focus. Commercial and warehouse functions are outside the current scope. Arabic, English, Arabizi, and voice notes are core. The agent responds in the driver's language and asks a short follow-up when a critical fact is unclear. Driver reports must match a registered number and active route; mismatched senders get no reply and cannot trigger incident or customer actions.

## Information the workflow uses

- A live manifest: the driver confirms an order delivered only after accounting for all its parcels, with driver identity and timestamp. The remaining undelivered entries are used immediately when an incident begins. The original driver is not asked for a routine recount.
- Orders may contain multiple parcels. An order's parcels stay together for assignment and delivery; a customer receives the complete order or none of it. Individual parcel IDs remain visible for handoff and custody checks.
- Driver assignments, active routes, recent app locations, and maximum parcel counts. The project model assumes demonstration parcels are similar in size; weight and volume are deferred.
- Each order's promised latest delivery time. Arrival predictions are estimates, and their accuracy remains a concern.
- Travel and route estimates requested during planning. Their reliability in Lebanon is an explicit design question. A deterministic check applies the feasibility rules; no provider or fallback is chosen yet.
- An incident timeline recording observations, questions, candidate offers and replies, calculations, approvals, messages, handoff confirmations, exceptions, and final outcomes.

When an app location is old or route progress makes it unreliable, the agent asks the driver for a current location rather than treating the last reading as current.

Provider documentation lists [geocoding, traffic, and driving directions coverage in Lebanon](https://developers.google.com/maps/coverage), and [traffic-based travel times are predictions](https://developers.google.com/maps/documentation/routes/traffic-model). These sources establish tool availability, not accuracy for this operator's addresses, handoffs, or delivery times. We have not measured local error or chosen a provider.

## Recovery sequence

1. **Open and investigate.** A driver reports a route interruption. The system links the message to the driver, reads the live undelivered manifest, checks location freshness and safety, and asks only for missing critical facts. After verifying the report, it may send affected customers a factual disruption notice; it does not make a new arrival promise.
2. **Prepare options.** The system considers both free drivers and drivers with active routes. Driver acceptance, available parcel-count capacity, and a reachable handoff are mandatory. Orders are assigned as indivisible groups of parcels. Among feasible plans it prioritizes deliveries within commitments, then total delay, then detour and extra handoffs. If no plan can meet a promise, a late recovery plan remains eligible and its expected lateness is visible to the dispatcher.
3. **Seek provisional responses.** Before dispatcher approval, a small number of candidates receive offers in parallel with a response deadline. Each offer includes parcel count, proposed handoff place and time, added travel estimate, and effect on existing deliveries. An acceptance holds the proposed capacity briefly; it is not an assignment. A driver can have only one active provisional acceptance at a time. The agent tries further suitable candidates within a bounded time when offers are refused or unanswered. It may divide the remaining orders among drivers when one driver cannot take all of them feasibly or doing so materially protects delivery commitments. The parcels within an order stay together.
4. **Validate and approve.** The system rechecks capacity, location, and commitments just before dispatcher review. The dispatcher sees affected parcels, responses, location, expected delivery windows, delays, and why the proposal ranked above alternatives. Only the dispatcher approves a changed assignment. Unused provisional offers are released and those drivers are informed.
5. **Arrange handoff.** The receiving driver meets the original driver at the breakdown location or another agreed safe point and physically takes a complete transfer batch. If several receiving drivers are involved, the plan divides complete orders into separate batches. After taking a batch, the receiving driver records its parcel count and IDs in the app. The original driver confirms that record. The entire batch changes recorded custody only after both actions succeed; an incomplete or disputed batch has no confirmed custody transition. The last confirmed custodian remains visible and the dispatcher is alerted to establish the parcels' actual whereabouts. If the drivers cannot meet or the original driver cannot confirm, the handoff does not complete and the dispatcher handles the exception.
6. **Communicate and follow through.** The agent prepares concise customer and sender updates. It may send a factual disruption notice after verifying the report, but sends a new estimated arrival window only after plan approval and calculation. A meaningful change that invalidates the window calls for another update. The system follows the affected orders and parcels after handoff and intervenes when the revised plan starts to fail. The recovery incident closes only when every affected order is delivered, has a dispatcher-approved reschedule, or is physically returned with confirmation, and no custody dispute remains. A rescheduled order remains active in the delivery system until its eventual delivery or return. Approval to return creates a pending return, not a completed one.

If no feasible plan is accepted, the agent escalates with the options tried and their constraints. The dispatcher chooses whether to seek another driver, reschedule, or arrange a return; rescheduling or return requires dispatcher approval. If an approved replacement misses the handoff, custody remains with the last confirmed driver; the system asks for status, alerts the dispatcher, and replans if necessary. Any changed assignment after approval needs another dispatcher approval.

## Anchor walkthrough for explanation

One driver breaks down with several undelivered parcels. A first candidate declines. Two other drivers accept provisional offers that divide the remaining work. The system checks the combined plan, the dispatcher approves it, the drivers confirm the parcel handoffs, and the recovery incident follows the parcels to their recorded outcomes. The walkthrough shows a refusal, replanning, a split, human approval, and custody verification without requiring a fully built prototype for the upcoming poster.

## Responsibility boundary under review

The agent handles multilingual reports, targeted follow-up questions, candidate conversations, and plan construction and revision. Conventional software checks capacity, whole-order integrity, custody transitions, and records state changes. The dispatcher approves consequential assignment changes. The first implementation uses one incident agent; adding another agent would require evaluation evidence.

## Open or provisional items

- **Routing:** Provider choice and local estimate accuracy remain unverified. When data is unavailable or doubtful, the agent seeks relevant facts and can present an option with feasibility marked unverified for dispatcher judgment; it cannot make a new delivery promise from that estimate.
- **Architecture:** The first implementation uses one incident agent. The tool contracts and any later split of agent responsibilities remain open.
- **Exploratory:** Automatic incident detection and occasional proactive agent check-ins. The core walkthrough starts from a driver report; no detection trigger has been chosen.
- **Open:** Exact operating hours, detailed tool schemas, routing accuracy evidence, and evaluation thresholds and results.
- **Provisional:** Channel split and the promised-time model may change after review.
- **Later:** Exact example data, integration choices, and poster content. The poster presents the idea and expected execution plan; it does not require a working prototype.
