# Questions for Talabetak

## Prioritised list to send — draft, 2026-11-15

Drafted for the owner to send (M116: coordination first). Each question points to its full
entry below. Nothing here is a confirmed company rule. Answers go into the entry with their
source and date.

**A. Needed before the coordination agent can run on real orders (T009)**
1. **Order history access.** Can WASEL read each order's full step history (status, holder,
   time, reason, detail) and the merchant's contact? Are new steps pushed to us, or do we
   check, and how often may we check?
2. **Who requested a cancellation.** Does the record show whether the driver, the branch or
   the merchant requested it? (WASEL should take only driver requests, M97.)
3. **Rejections.** Where is the merchant's rejection and its reason stored, and how do we
   receive it?
4. **Messaging channel.** Which WhatsApp CRM do you use? Can WASEL send and read through it,
   or does it need its own number? Is there a record of each driver's WhatsApp number?
5. **Branch contacts.** For a parcel at a branch, warehouse or transfer line, who answers for
   it (a staff member, the Branch Manager), and how are they reached? Is there one manager per
   branch, and for a parcel in transfer, which branch's manager decides?
6. **Applying decisions.** How do Branch Managers apply a decision today (re-dispatch, change
   a phone number, return)? Could WASEL see that the change happened?

**B. Needed to tune the coordination agent (T009)**
7. **The 72-hour rules.** What starts each clock, what counts as an action, and do weekends or
   branch transfers count? Do limits differ per branch?
8. **Role limits.** Are our draft role limits right: drivers report but do not arrange
   redeliveries; merchants speak for the customer; Branch Managers decide and arrange?
9. **Statuses and reasons.** The full list of order statuses and delay/cancel reasons.
10. **Examples.** An anonymized month of order steps with delay and cancel counts, a few real
    rejected-cancellation cases, and anonymized CS conversations, so we can test on real
    patterns instead of invented ones.

11. **Sending data to a model provider.** The reply router sends a person's own messages on
    their open cases to OpenAI's Decisions API without a zero-data-retention guarantee (M120).
    Does Talabetak permit that for real merchants, drivers and customers?

12. **Typing signal.** Does your WhatsApp tool tell the business when a customer or merchant
    is typing, or only when a message arrives? (MB1/B8; we assume only messages.)

13. **Shared number.** Which tool do your staff use to send from the WhatsApp number the
    agent will use? Does it report staff-sent messages (including from WhatsApp Web) to a
    connected system, and does it mark a conversation as assigned to a person? May the agent
    send anything while a conversation is assigned to staff? (SN1)

**C. Other areas, after coordination (one line each)**
- T007: does order creation accept a client reference to prevent duplicates, and how do we
  look up an order after a timeout?
- T002: the complete order-entry validation rules, and what order sizes (such as 1X) mean.
- T005: account roles and permissions for merchant versus data-entry confirmation.
- T003: can an existing order be updated through the API, and which fields?
- T006: the current route/area mapping and who maintains it.
- T001, T004, T008: incomplete-order retention, delivery charge fields, pickup handling.

## Parcel-service questions — unresolved, 2026-10-31 (T002/T006)

The owner supersedes WASEL's mandatory exact-weight requirement and former 10 kg
test selector. The order export has no kilogram field; sample screenshots reportedly
show Order Size 1X; v7 distinguishes normal and bulky/heavy without a verified cutoff.
What do 1X and other size codes mean? What authoritative production criteria distinguish
normal from bulky/heavy, who supplies the category, and how do they apply per parcel
versus per order? Which API field/allowed values represent the category and explicit
unknown, is weight optional, and how are unresolved service/route and supported partial
geography accepted and surfaced to company operations? Please supply sourced examples,
validation rules and current mappings. No cutoff, code meaning or API capability is
assumed. [Accepted WASEL behavior and compatibility](parcel_service_classification.md).

Confirmed-background implementation uses simulated company/messaging only. Still
needed: supported create payload for resolved/unresolved partial geographic fields,
permissions/retention for confirmed real orders, mapping/service authority and
creation finality/retry/reconciliation guarantees. A later merchant notification
must reflect actual creation evidence. Separate amendments need T003 answers.

## Revised background handoff — 2026-10-30

Owner intends WASEL to save a confirmed order, resolve geography internally, then
send the order and its resolved/unresolved result together, including supported
partial fields. Talabetak operations handle unresolved orders inside Talabetak;
there is no separate WASEL operations message. Can the creation operation accept
this status and partial fields and make them available to operations? Provide the
payload schema, acknowledgment and failure handling and operational review workflow. Confirm
permission, retention and requirements for WASEL saving confirmed real orders;
incomplete-order retention remains independently open under T001. Confirm current
Beirut scope, route/branch/area mappings and authoritative parcel-service criteria; the owner
direction is not evidence of external API support or authoritative data.

Record answers with their source and date. Open questions are not confirmed company requirements.

## T001 — Incomplete order information

Status: Open. Raised during order-model discussion on 2026-10-22 (question 7).

May WASEL retain incomplete order information while it asks the merchant or staff for missing details? If so, should it remain only in WASEL until complete, or does Talabetak support an incomplete order record through its API? Which fields are required at each point, and when does Talabetak consider the order officially created?

Decision pending: Whether incomplete orders may exist as drafts, where they are stored, and when they can be submitted. No answer has been assumed.

Stage 0 foundation update — 2026-10-26: synthetic case/conversation/audit/request journals and a fake company now exist. The owner's 100-question design acceptance does not answer T001 or grant real-data retention permission. Runnable Stage 0 rejects real-data saving. No real retention periods are selected; simulated accounts/orders are not company evidence.

Owner statement — 2026-11-17 (later the same day): all the data we work with may be stored,
and storing it is required for accountability if anything goes wrong. Recorded as the
owner's report; no written company requirement or retention period is on file. Design
consequence: failures and actions are kept append-only (turn failures, operations actions).
Sending data to outside model providers stays limited to zero-data-retention routes for the
order chat; the owner offered a layer that replaces identifiers in message metadata with fake
ones (not message content, no extra model call) if needed. Not built.

Owner statement — 2026-11-17: "we have agreed previously that we can store all the data we
want, talabetak agrees." Recorded as the owner's report of Talabetak's position; no written
confirmation, scope or retention periods are on file, and the earlier records above show no
such answer. Treat storage as permitted for design purposes (for example keeping sent
messages). Still open: how long each kind of data is kept, deletion on request, and whether
an incomplete order may exist in Talabetak's own system. The application's real-data switch
stays off until a real adapter exists.

## T002 — Exact order contract and input rules

Status: Open. Customer and phone decisions are tentative pending this answer.

Historical weight clarification — 2026-10-29 (superseded by the 2026-10-31 revision above): the owner reports merchants supply weight during order entry and company rules classify bulky orders. For testing only, the owner authorizes assuming total order weight and choosing a replaceable threshold; use >10 kg bulky, positive <=10 kg normal, with exactly 10 kg normal. These are WASEL test assumptions, not confirmed Talabetak rules. The current optional `weight_kg` contract is unchanged. Later confirm the actual rule, unit, threshold/boundary, per-order versus per-parcel interpretation, any other conditions and API representation. Later owner correction, 2026-10-29: "no, always ask for the weight". Accepted WASEL intake policy requires valid positive total weight for every order, including outside Beirut. Ask when missing/invalid, reuse already supplied valid weight and hold intake readiness until weight is supplied. This settles the WASEL requirement; actual company validation/API support remains external. No runtime/schema change or geographic-blocking rule is implemented.

The user reports that Talabetak enforces order-entry checks through its website. WASEL must apply the applicable rules to WhatsApp intake too. Please provide the complete current create/update validation rules, including conditional requirements, limits, allowed values, and representative failing examples. Which checks run only in the website, and which are enforced by the backend/API? Is there a validation-only endpoint that checks an order without creating it? How are rule changes communicated? Include checks dependent on account permissions, merchant settings, or current company data. This requirement is agreed; the exact rules and mechanisms remain unverified.

Validation-contract investigation — 2026-10-23 (external capability open; WASEL records/interface implemented with synthetic tests only): If a validation-only operation exists, confirm that it does not create or reserve an order. Does it report all detected problems, distinguish blocking errors from warnings, identify affected fields, and identify checks that could not run? Provide stable problem/check identifiers, safe explanations, and examples of partial results. How does a response establish which applicable checks completed? Distinguish invalid order details from denied current authorization, temporary unavailability, and malformed/incomplete company data. No response format or capability is assumed.

Entry-path clarification — 2026-10-23: the user states that company website entry already covers company checks; WASEL should add its own checks/geographic reasoning without repeating company validation on that path. Confirm where those checks run in the website/backend and how the trusted backend hands the checked order to WASEL. If WASEL processing changes a company-checked value, how does the company enforce applicable rules on the updated value before creation? WhatsApp still needs company checks through the integration. This is agreed WASEL behavior, not verified validation parity or an implemented website connection.

Can company validation run before geographic processing, or with an absent, unresolved, or failed geographic result? Which checks depend on derived routing, and can the remaining checks still run? If no validation-only operation exists, which authoritative shared rules may be applied locally, and how can company-owned merchant-specific checks be performed before creation? Provide validation request limits, timeout/retry guidance, and any validity period or rule version returned with results. Account-lookup retry decisions do not establish validation retry behavior. WASEL now implements the agreed records/interface: required unavailable company checks block the future WhatsApp flow; reliable partial findings remain available. Website entry keeps company checks company-owned and adds WASEL checks. No live capability, rule parity, retry limits, or timing is verified by that implementation.

Please provide the order-create API schema, representative request/response examples, validation errors, and required versus optional fields. Specify merchant and staff authentication, how staff associate an order with a merchant, identifier types, and the official order-number field and whether business names exist. WASEL will use the company order number as its operational reference after creation.

For customer data, confirm name constraints, primary and alternative phone support, accepted Lebanese/international formats, country-code conventions, and whether addresses are a free-text field. Confirm whether derived locality, zone, branch, or route is required by the API at creation. WASEL's intended behavior is to accept unresolved geography and flag it for operations during route splitting; identify any API constraint that prevents this.

WASEL will support one order containing multiple physical parcels (for example, parcel_count=2). Confirm how your API represents this, and its support for weight, fragile handling, delivery preferences, and parcel descriptions.

Website intake must receive WASEL geographic reasoning too. Can the website's backend call WASEL before creating the order and then save the returned routing/review information through the existing create operation? Who owns final creation, and what trusted merchant/staff identity and confirmation evidence can that connection supply? If only after-creation events are supported, identify the event and supported geographic update mechanism (also T003/T006). Explain how company order references and WASEL evaluation references can be linked without duplicate creation. No pre-create hook, event, or update capability is assumed.

## T003 — Changes after an order is created

Status: Open. Raised from question 80.

After Talabetak returns an official order ID, can WASEL update that existing order through an API? Provide editable fields and allowed lifecycle statuses, especially customer phone, address, collection amount/currency, and parcel details. Who can authorize changes: merchant, data-entry staff, or another role?

When does an edit require approval or a cancellation and replacement order? Does the order retain its ID? How should WASEL detect concurrent changes, report rejected updates, and notify operations if routing or printed information has already changed? Provide supported endpoints and example responses.

Purpose: distinguish correction of information before submission from amendment of an existing operational order, without accidentally creating duplicates or silently changing information already used for delivery.

## T004 — Order price and receipt delivery charge

Status: Product behavior clarified by the user; integration details open.

The merchant enters the order price excluding delivery charge. Delivery charge is added automatically when printing the receipt. Provide the API fields representing order price, delivery charge, and final receipt collection total. Confirm which system calculates the charge and prints the receipt, how the rate is supplied, and whether it varies by route, merchant, or other policy. Define currencies, conversion if needed, rounding, zero-price behavior, maximum amounts, and supported precision. Explain how reprinting avoids adding the charge a second time. WASEL must preserve the entered price separately and must not add the fee twice.

## T005 — Entry-based confirmation permissions

Status: Product authority clarified by the user; external permission contract open.

Data-entry staff confirm staff-entered orders under their own credentials. Only the owning merchant confirms merchant-entered orders. Provide the account roles, API permissions, merchant association, and audit fields needed to enforce and record these rules. This does not require staff to use merchant credentials. Post-submission editing authority is a separate question under T003.

How can the integration retrieve the current merchant profile, account status, permitted merchant associations, and merchant-specific order defaults? Can a recognized WhatsApp number be associated with multiple merchants? WASEL's accepted design supports selecting among authorized merchants where applicable and uses the selected merchant's defaults for staff entry. What mechanisms communicate profile/access changes, and which account/access checks are enforced when creating an order? No local profile-cache policy is assumed.

Account-context contract investigation — 2026-10-23 (open): What trusted WhatsApp sender or authenticated portal/staff reference can identify the acting account without exposing credentials to WASEL domain records or model context? Provide example lookup responses for an unrecognized sender, a recognized account with no permitted merchant, denied or disabled access, expired authentication, temporary service failure, and an invalid/incomplete response. WASEL must distinguish an unrecognized sender from an inability to check identity; no agent response is sent to an unrecognized WhatsApp number.

Can the integration obtain authorized merchant identifiers and display labels before fetching the selected merchant's context? Which selected-merchant defaults are available for currency, national-phone interpretation, and delivery country? Distinguish a setting that is absent from one that could not be retrieved or is invalid. The WASEL account-context records and result distinctions are implemented as a reusable contract; their availability in Talabetak is not established. Confirm how current authorization is enforced at the company action after context has been reused during entry.

Website/WhatsApp clarification — 2026-10-23: the intended website integration supplies actor identity and selected merchant already verified by the company backend, without a second WASEL login or merchant-selection step. What authenticated backend handoff supplies these facts and distinguishes merchant entry from staff entry? How does company-owned login/session renewal affect calls to WASEL? For WhatsApp staff entry, can the integration list authorized merchants and check a merchant identifier supplied by staff? Show the current website selection flow, labels, identifier format, and handling of identical merchant names so the WhatsApp choice can be designed from actual examples. Do not assume these mechanisms exist.

The user approved initial WASEL deployment fallbacks of USD, Lebanese national-phone region (`LB`), and Lebanon delivery country (`LB`) when merchant settings are absent. These are deployment choices, not verified Talabetak profile defaults. Confirm whether merchant settings can override each value and how absent, invalid, and unavailable settings are represented.

Account-context contract status: implemented records and a single async integration interface, tested with synthetic accounts only. Final accepted behavior includes automatic selection of exactly one authorized WhatsApp merchant, explicit identifier checks, and the four distinct failure results described above. The adapter will own brief, bounded retries of temporary account-lookup failures. Provide request limits, timeout guidance, retryable errors, and any required wait information so attempt limits/timing can be chosen from company constraints. No live lookup or retry execution is implemented.

## T006 — Geographic mappings and operations review

Current WASEL test status — 2026-10-29: owner answers settle legacy group Beirut as test scope, sole-route use at every weight and external processing of the company reference (Talabetak approval confirmed by owner report). The configured local intake and real resolver now use the independent partial reference, required positive total weight and provisional >10 kg dual-service split. Earlier pending-answer/unimplemented descriptions below are historical and superseded for this test scope. Production mappings/API IDs/actual rules and T001 remain external gaps. See `geographic_intake_integration.md` for bounded live evidence and limits.

Status: Partially clarified by owner report on 2026-10-29; external data/API contract remains open. Raised during GeoResolution discussion on 2026-10-22. Working rules and test assumptions below do not establish direct API capability or a complete corrected mapping.

Supplied evidence — 2026-10-29: the owner supplied `Talabetak_Route_Plan_v7.xlsx` and attributed it to Talabetak. [Read-only analysis](talabetak_route_data_analysis.md) verifies 2,773 exact area labels in 2,925 mapping rows, 61 routes and seven warehouse categories. `Notes!A1` calls it a draft for review dated 18 October 2026. It partially supplies names and proposed assignments; current approval, company API authority and applicability remain unverified. No data import, geographic execution, policy acceptance or completion claim follows from receipt. The source stays local and untracked; only structural findings are published.

Owner-reported company clarification — 2026-10-29: Beirut areas have at most two routes, one normal and one bulky; areas outside Beirut have one route. Merchant-supplied weight feeds company bulky rules. For our Achrafiye case the owner says to use normal BM01/BEY-WH3 and bulky BC12/BEY-WH2. This supersedes the earlier multiple-normal-route/load-balancing proposal for the working design. The draft's eight ordinary split labels remain observed source data, not current rules. The bounded example does not supply a corrected full mapping or verify stable API IDs. The owner separately authorizes a per-order test assumption; the selected >10 kg bulky threshold is provisional company-policy test data, not Talabetak evidence. See the routing ledger in `core_order_intake_discussion.md` and T002.

Remaining questions: provide the approved/current mapping, effective date, owner and update channel, with corrected assignments for draft rows conflicting with the clarified rule. Define which company areas count as Beirut; do not infer this from a physical boundary or an unverified old-system grouping. Confirm warehouse/route API IDs and warehouse-to-branch meaning, stable area IDs and verified aliases/boundaries. Confirm actual bulky rules later (T002). Missing-weight intake handling is now settled by the owner: always obtain valid weight for every order; ask when absent/invalid and hold readiness. This is implemented in the configured WASEL test intake; it is not company API evidence. Can an order retain supported locality/branch with route pending, and how does operations receive unresolved cases? Supply underlying coordinate/place-match data and corrections for the 248 flagged labels, including 220 old-city-center fallbacks; explain coverage completeness and excluded warehouses. Clarify adjusted daily-volume arithmetic if those metrics will be used operationally. T001 remains open; owner reports external processing of the company reference approved on 2026-10-29. No import, product change, live evaluation or geographic-pause revision is included.

Please provide authoritative locality, zone, branch and route data consistent with the clarification above, including stable identifiers, aliases, coverage boundaries, applicable service conditions and update/version information. Document any additional applicability conditions without reopening the settled one-normal/one-bulky Beirut and one-route outside-Beirut direction.

Historical readiness clarification before owner answers — 2026-10-29: the curated local copy has 163 area labels in legacy group Beirut, with 136 bulky assignments and 27 normal-only areas; no bulky row occurs outside that group. Company Beirut scope remains external evidence. Separately, the owner is asked whether to use that legacy group as an explicit test scope and leave unsupported heavy-order branch/route fields unresolved in the 27 areas; neither recommendation is accepted merely by being recorded. Company approval for sending its reference to external LLM/geographic services is still unconfirmed. An alternative is local company-data handling with invented mappings for initial live wiring tests. Preserve minimum provider inputs and do not send the route catalogue to Google as a geographic query.

Local-test override — 2026-10-29: owner authorizes an independent working copy with warned areas removed and lowest-numbered ordinary route selected for retained conflicts. Preparation yields 2,525 areas / 2,661 normal/bulky assignments; all 248 warned areas are excluded, including Beirut Central District. Seven retained normal conflicts use the numeric minimum. This settles the local test-data choices, superseding the earlier Achrafiye-only proposal; the production corrections requested below remain company questions, not blockers to preparing the owner's test reference. The data is partial and company-derived, not verified production policy or external processing permission. Original/source outputs remain local and untracked/ignored; no runtime import or model/provider call occurred.

Focused correction list — 2026-10-29: owner-selected Achrafiye BM01 settles one working case. Seven ordinary-route choices remain in the draft: El Hamra BM12/BM13; Beirut Central District BM14/BM15; Hasbaiya el Metn BC04/BC05; Aley BC07/BC09; Jbail KS01/KS06; Saida GZ01/GZ07; Aakkar El Attiqa TR02/TR03. Each pair shares its warehouse. Please identify the current ordinary route for each. These are route-selection conflicts; the 248 geographic warning labels need separate quality review. No other route is selected by this record.

Geographic-operation contract investigation — 2026-10-26: WASEL now has supplied company-snapshot/request records, deterministic consistency checks and one interface returning the existing result; no real mappings or reasoning execute. Supply authoritative examples of scoped complete coverage versus a partial selection, area names/descriptions/aliases, permitted branch/route/zone combinations (including partial data), source references and available mapping versions. How is applicability to the order established, and how are unavailable retrieval, legitimately absent mappings and malformed data distinguished? A no-match in a partial list cannot prove outside coverage; source references and a completeness flag alone do not establish company truth. Existing address fingerprints do not bind company definitions or establish their freshness. These are evidence requests, not assumed company capabilities.

How should unresolved routing reach operations during route splitting? Provide supported API fields or workflow mechanisms for review reasons, partial assignments, and later corrections. Distinguish an unknown destination from a known destination outside coverage and a temporary lookup failure. T002 separately asks whether orders can be created without resolved geography; T003 covers later amendments.

Does the API preserve original and clarified address text and supplied map links separately? If it accepts only one address field, which representation should WASEL send, and what related information can remain in WASEL? These are integration questions, not permission to discard the original input.

Stage 1 investigation — 2026-10-27: WASEL plans real LLM reasoning through OpenRouter and one Google geographic evidence connector, initially evaluated with invented/nonprivate inputs. Google is the WASEL owner's selected provider, not a verified Talabetak-approved service. Which address components and company area definitions may be sent to external LLM/geographic services, and under what company-approved processing, logging and retention conditions? Are there approved or prohibited providers or data-location requirements? Provide the responsible company contact and dated requirements; owner acceptance of WASEL's design does not establish company permission. This does not answer incomplete-input retention under T001.

## T007 — Submission outcomes and safe retries

Status: Open. Raised during OrderCaseFile contract discussion on 2026-10-23.

Does order creation support a stable client reference or idempotency key (a key that prevents repeat requests from creating duplicate orders)? What are its scope, lifetime, and rules when the request content changes? Can WASEL look up the result by that reference after a timeout? Which responses prove rejection without creation, which confirm creation, and which require reconciliation? Provide examples and identify the official order-number field, including whether a separate API record ID is required. No duplicate-prevention or lookup capability is assumed.

Accepted WASEL requirement: query company records after an uncertain creation outcome to establish whether that specific order was created, then report the result. What supported lookup identifies the order when WASEL never received its official number? Is a negative lookup definitive, or can a newly created order appear later? Explain how repeated legitimate orders with identical customer/details are distinguished. This requirement does not assume direct database access; provide the supported integration mechanism. WASEL will retry unchanged approved orders automatically only through a verified safe mechanism and will return explicit input rejections to the correction/confirmation flow.

Creation-contract investigation — 2026-10-24 (WASEL records/interface implemented; external capabilities open): Provide authoritative create responses for acceptance with official order number, definitive input rejection with stable codes/messages/affected fields, denied current authorization, definite technical failure without creation, and uncertain creation outcome. Which responses prove no order was created? Can input rejection and denied access be distinguished reliably? Explain how unusable or incomplete success responses are reconciled without creating again. The implemented contract preserves an unclassified definitive refusal rather than inventing input errors or denied access; no such company response format is assumed.

WASEL's later workflow will control creation retries and call a separate lookup operation/tool. The creation adapter will not hide repeat create calls or reconciliation. Confirm how exact translated parameters and the submission reference can be preserved across attempts while authentication remains company-owned. Provide retry constraints and identify any transport/client defaults that repeat writes. Clarify whether a safe retry is possible after a definitive technical noncreation result, and after conclusive reconciliation. No timing, attempt limit, lookup completeness, or idempotency guarantee is established by WASEL's contract tests.

Lookup-contract investigation — 2026-10-24 (WASEL records/interface implemented; external capabilities still open): What authoritative evidence links the returned official company number to one specific WASEL submission request, including when the create call returned no result? Similar customer/address/price details alone cannot distinguish repeated legitimate orders. Provide supported request/response examples, lookup authorization requirements, and official-number mapping. No lookup, correlation or permission mechanism is assumed.

What company evidence definitively establishes noncreation? An empty search alone is insufficient: explain completeness, visibility delays and whether the original dispatched request can still complete later. Identify finality guarantees and which response establishes them. WASEL's not_created result requires a safe explanation of that evidence; otherwise the result stays inconclusive. The contract does not itself verify these guarantees or authorize retry.

Provide examples distinguishing inconclusive evidence from denied lookup access, temporary lookup unavailability and malformed/incomplete company data. WASEL's later workflow owns repeated lookup attempts and waits; adapters may perform calls needed for one lookup without hiding repeated-lookup retry/polling or any create call. Supply lookup request limits, timeout/wait guidance and client retry defaults. Actual request retention, interrupted-submission recovery, attempt limits, timing and fallback remain unimplemented/open. These WASEL choices do not establish Talabetak capability.

## T008 — Pickup coordination

Status: Open. Raised during the Stage 3 scope discussion on 2026-11-01. Owner
decisions: pickup orders come only from company records, and the merchant's pickup
address and branch come from the merchant's company record
([discussion](pickup_coordination_discussion.md)).

How do merchants request pickups today, and who receives the request (branch
manager, customer service, someone else)? What supported operation lists one
merchant's orders that are awaiting pickup, including orders entered on the
company portal? Which order statuses mean "created but not yet collected", and is
there a pickup or collection status? Where is the merchant's pickup address and
home or pickup branch stored, can a merchant have several pickup locations, and
can WASEL read them? Are there pickup cutoffs, time windows or minimum order
counts? Provide request/response examples, permissions and the official field
names. No search operation, status meaning, merchant profile field or pickup rule
is assumed.

Working assumption, 2026-11-01 (owner): when a merchant says the pickup location
differs from the company record, WASEL sends the request with the merchant's
statement as a labelled note beside the record address. How should the company
handle a merchant-reported different pickup location, and how should merchants
update their pickup address? Not a company rule until answered.

## T009 — Rejected cancellations, delays and coordination

Status: Open. Raised during the Stage 4 discussion on 2026-11-02
([discussion](stage4_coordination_discussion.md)). Simulated behaviour there is the
team's working assumption, not a company rule.

**Cancellation flow.** The owner reports that the driver sends a cancel request and a
WhatsApp CRM automatically asks the merchant; the deck says the Branch Manager enters the
request after the driver returns and the merchant approves through CS. Which is current,
per branch? When a merchant rejects, who changes the order back, and where is the
merchant's reason stored? Can a request come before any delivery attempt?
The owner says branch- and merchant-requested cancellations are handled directly and do not
need WASEL (M97, 2026-11-14). Does the order record show who requested a cancellation (driver,
branch or merchant), so WASEL can take only driver requests?

**WhatsApp CRM.** Which product is it? Can WASEL read merchant replies and send through it,
or does it need its own number? What is the plan for moving work from CS, and who owns a
conversation during the move?

**Contacting people.** The owner reports the agent may message merchants, drivers and
Branch Managers. Through which channels and numbers, and with what limits? Is there a
record of each driver's WhatsApp number? Who receives work when the holder is a virtual
driver such as a warehouse or transfer line?

**Order history.** Can WASEL read each order's full step history (status, detail, holder,
assigner, time, reason), `Delay Count` and `Request Cancel Count`? Are events pushed, or
must WASEL check regularly, and how often is allowed? What is the full status and reason
list? Does the system's holder reflect where the parcel physically is? What does
`Dispatch Date` mean? Does a transfer step before the first warehouse step mean the parcel
was already at a branch?

**The 72-hour rules.** What starts each clock? What counts as an action? Do weekends and
branch transfer schedules count? Do limits differ per branch? Who owns a flagged order
today, and does the system already flag them?

**Volume and workload.** Please supply an anonymized export of about a month, with step
history, delay and cancel counts and reasons, plus a few confirmed rejected-cancellation
cases and anonymized CS and merchant conversations. How many orders does CS follow up on a
day, and which cases take the most effort?

**Reaching people.** Is one manager responsible per branch, and for an order in transfer, is that the
delivery branch or the current branch? Are the working silence timings (2 and 24 hours) reasonable? When a
parcel is stuck at a branch, warehouse or transfer line, is there a staff member per branch (other than
the manager) who can say where it is and why it has not moved, and how are they reached?

**What each role may do.** The test copy assumes a draft of role limits
(`experiments/coordination-chain/split/roles.json`, 2026-11-07): merchants speak for and contact the customer and accept or refuse
changes; parcel holders report what happened and where the parcel is and say whether they could deliver at a time, but do not arrange
routes, drivers, warehouse handling or returns; Branch Managers decide and arrange. Is that right? May a driver arrange a redelivery or
deal with the warehouse directly? May a merchant agree a new delivery time with the driver?

**Delivery times.** The owner reports (2026-11-09) that nobody, not even the Branch Manager, promises a delivery time, so the
test copy never asks for a customer's preferred time; a date the customer gives, such as being away until a day, is passed to the
manager, who may accommodate it. Is that how Talabetak works? Are there cases where a time window is agreed?

**Correcting a wrong record value.** When a value on the order record is wrong, such as a customer phone number that differs
from what the merchant submitted (seen in a simulated play on 2026-11-09), who corrects it, and how? In the test copy no role
may change company records, so the report does not suggest a correction.

**Other ways to deliver.** When the customer cannot receive at the usual place or time, which alternatives does Talabetak accept:
another person receiving for the customer, another address, collection from a branch, or others? The test copy (2026-11-10) only
asks whether such a way exists and passes the answer to the Branch Manager; it never offers one as possible.

**Applying decisions.** How do Branch Managers apply a decision today? Could WASEL ever
read that a change happened, and is any WASEL write acceptable later?

### T009 follow-up from D4 — 2026-11-14

Can authorized order-history reads return the merchant's contact for a delay/clock investigation,
without waiting for a cancellation rejection? M90 accepts an optional field in our contract; the
simulator uses a configured fake contact. Real availability and access remain unverified.
