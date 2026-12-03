# Questions for Talabetak

## First-round request — coordination, 2026-11-17

Owner direction: focus the first external request on the connections and rules needed
for real coordination; ask about the other areas later. The requested AI-provider
question is excluded from this first round. This changes the external handover order,
not the application's development priority or permission to change product policy.

Use the [short cover and deliverable checklist](talabetak-coordination-package/README.md)
with the [proposed APIs/payloads](talabetak-coordination-package/technical-contract.md),
[operations forms](talabetak-coordination-package/operations-templates.md), and
[handover/test checklist](talabetak-coordination-package/handover.md).

If Talabetak would prefer us to build the data connection, use the
[single fill-in handover](talabetak-build-access-package/README.md). Return that form
with its requested attachments in one response. It includes source access, record
mappings, messaging, working rules and hosting/setup; live credentials and joint
connection checks can follow after preparation. Essential gaps remain explicit.

The first round asks for six things:

1. **Frinzo connection:** send/receive access, replies and selections, delivery results,
   and staff takeover/hand-back information.
2. **Order data and contacts:** full history, current/original order details, active-order
   clock inputs, and authorized merchant/holder/branch contacts.
3. **Cases and updates:** rejected driver cancellations, delays, later order changes,
   and recovery of missed updates.
4. **Responsibilities:** agreed case scope, contact ownership and each role's authority.
5. **Timing rules:** late/no-action clocks, reminder/escalation timing and overdue actions.
6. **Decisions and completion:** manager decision channel, who carries out each action,
   and the company evidence that shows it happened.

Also request technical/operations contacts, documentation, test access and a few
anonymized cases. Proposed interfaces are review material, not implemented capabilities.
Detailed T001–T009 and the broader bank below remain the record for later rounds.

**Answered by the September 2026 export, 2026-11-28.** Talabetak sent every order created in
September 2026 with its full step history ([findings, aggregates only](research/talabetak_order_export_findings_2026-11-28.md)).
A month of order history, the observed status and reason labels and the volume figures are no
longer needed. Item 2 still asks for live read access (the export is a one-off file), and items
1 and 3–6 are unchanged. The anonymized cases we still want are rejection texts and CS/merchant
conversations, which the export does not hold. Questions the export answers or narrows are
marked below; T009 holds the details.

## Full question bank — retained for later review, 2026-11-17

We are building WASEL to help with order entry, pickup requests, and follow-up on
orders with delivery problems. These questions will help us connect it to your
systems and make sure it follows your actual working rules.

For each answer, please describe what happens today. If something is not available,
please tell us how your team handles it instead. Screenshots or examples with real
names, phone numbers, and other identifying details removed would help. For system
connections, your technical team can provide the API details: the way one system
reads information from, or sends information to, another system.

This broader bank is not the first-round sendable request. The groups below are for
readability, not a development priority order. The T001–T009
labels link each topic to our detailed notes further down. Please record who supplied
each answer and the date. The older notes include past assumptions; the questions
below do not treat those assumptions as confirmed company rules.

### WhatsApp and working alongside your staff

1. **Can WASEL connect through your Frinzo account? (T009)**
   We understand that you use Frinzo, which advertises an API for sending messages.
   Is that access enabled for your account, and can WASEL use your existing number?
   Please connect us with the person who can provide the connection instructions
   and examples of how new messages reach an outside system. How should work move
   between customer service and WASEL? We need to use your actual setup and make
   clear who handles each conversation.

2. **Can Frinzo tell WASEL when staff take over a conversation? (T009)**
   Frinzo supports assigning chats to staff. Can WASEL read that assignment and
   receive updates when it changes? Can it also receive staff-sent messages,
   including messages sent from WhatsApp Web if you use it? While staff are
   handling a conversation, should WASEL stay silent, and how should staff hand
   it back? We need to prevent overlapping or conflicting replies.

3. **Does your WhatsApp tool show when someone is typing? (T009)**
   Can a connected system receive that signal, or does it learn only when the next
   message arrives? We need to know when WASEL should wait because someone may
   still be writing their request.

4. **Who can WASEL contact, and where are their contact details stored? (T009)**
   Can it read the WhatsApp numbers of merchants, drivers, Branch Managers, and
   branch staff? Which channels may it use, and are there limits on when or how
   often it may contact them? We need to reach the right person for each order.

   *Answered by the September 2026 export, 2026-11-28:* partly answered: cancel steps are recorded under a system holder
   called "Virtual Driver" by about 20 staff accounts. Still ask what those accounts are and who
   receives work for a virtual holder; contact details are not in the export. See T009.

5. **Which data may WASEL send to outside AI and map services? (T001/T006/T009)**
   May it send messages, addresses, phone numbers, and company area information?
   Are any providers or countries required or prohibited? Must the provider
   guarantee that it does not keep the data after processing it? We need these
   rules before using real company or customer data with those services. This is
   separate from permission for WASEL itself to store data.

### Cancellations, delays, and delivery follow-up

6. **How does a cancellation request work today? (T009)**
   Who starts it, who asks the merchant to approve it, and can it happen before a
   delivery attempt? Does the order record show whether the driver, branch, or
   merchant requested it? We need to identify the driver-requested cancellations
   that WASEL should follow up on.

   *Answered by the September 2026 export, 2026-11-28:* partly answered: a request can come before any attempt (15.5% of
   requests had no earlier attempt); no merchant account recorded a cancel step. The record has
   no "requested by" field. Still ask: please confirm our proxy (a cancel request after a
   driver's delay with the same or an escalated reason is a driver request), and what the
   "Cancellation" creator type means. See T009.

7. **What happens when a merchant rejects a cancellation? (T009)**
   Where are the rejection and the merchant's reason saved? How can WASEL receive
   them? Who puts the order back into the delivery process? We need to start
   follow-up from the actual rejection and understand what remains to be done.

   *Answered by the September 2026 export, 2026-11-28:* partly answered: a rejection is not a status. It shows as a cancel
   request with no Cancel Confirmed, then the parcel back "In Warehouse" and dispatched again
   (about 11 a day). No rejection text is in the export. Still ask: where the merchant's text is
   kept, and who lifts the request and with which status. See T009.

8. **What order history can WASEL read? (T009)**
   Can it read every step, including status, time, reason, notes, who assigned the
   step, who holds the parcel, and the delay and cancellation-request counts? Can
   it also get the merchant's contact for a delayed order? What does “Dispatch
   Date” mean, and does the recorded holder show the parcel's actual location?
   We need to understand what happened and whom to ask next.

   *Answered by the September 2026 export, 2026-11-28:* answered for the content: every step has status, detail, holder role,
   assigner, time and reason, plus delay, dispatch and cancel-request counts. Still ask: live
   read access, the merchant's contact for a delayed order, `Dispatch Date`, and whether the
   holder is the physical location. See T009.

9. **How will WASEL learn that an order has changed? (T009)**
   Can your system send an update automatically, or must WASEL check for changes?
   If it must check, how often is allowed? Please also provide the full list of
   statuses and delay/cancellation reasons, with their meanings. We need to react
   to real changes and avoid treating an unfamiliar status as something else.

   *Answered by the September 2026 export, 2026-11-28:* the observed status and reason labels are known (findings, sections
   2 and 4). Still ask: how WASEL learns of changes, the meanings of the labels, any label not
   seen in September, and what the "Resend" and "Cancel Order" tags mean and who sets them.

10. **Who is responsible when a parcel is at a branch or moving between branches? (T009)**
    Is there a staff member who can confirm where it is and why it has not moved?
    Is there one manager per branch? During a transfer, does the current branch's
    manager or the delivery branch's manager decide what happens next? We need to
    ask the right person for facts and send decisions to the right manager.

    *Answered by the September 2026 export, 2026-11-28:* the real branch and warehouse names are known (findings, section 6).
    Who decides at a branch is still open.

11. **How do your 72-hour follow-up rules work? (T009)**
    What starts each clock, and what action resets or stops it? Do weekends and
    transfer schedules count? Do rules differ by branch, and does your system
    already flag these orders? Are a reminder after 2 hours and escalation after
    24 hours without a reply suitable? We need to avoid chasing people too early
    or leaving orders unattended for too long.

    *Answered by the September 2026 export, 2026-11-28:* no rule is in the data. It shows 4,343 orders with a gap over 72
    hours while still open, most often with a driver or "In Return". The question stands.

12. **What may each person decide or arrange? (T009)**
    Our draft approach is that merchants speak for the customer, drivers and
    parcel holders explain the situation, and Branch Managers decide and arrange
    the next action. Where does this differ from your practice? For example, may
    a driver arrange another delivery attempt or contact a warehouse directly?
    We need WASEL to respect each person's authority.

13. **What delivery arrangements are allowed? (T009)**
    Can anyone agree a delivery time or time window? Can another person receive
    the parcel, can the address change, or can the customer collect it from a
    branch? Who approves each option? We need to avoid offering an arrangement
    your team cannot provide.

    *Owner's working rule, 2026-12-01 ("no branch pickups"):* WASEL treats branch pickups as not offered and
    never promises or arranges one, until Talabetak answers this question.

    *Answered by the September 2026 export, 2026-11-28:* customers do ask for a specific time and an address change (the
    reasons "Specific Time" and "Change Address" exist). Who may agree each option is still open.

14. **How are decisions and corrections carried out? (T003/T009)**
    After a manager decides on another delivery attempt, a return, or another
    action, who records and carries it out? Who corrects wrong information such
    as a phone number? Can WASEL read proof that the action happened, and would
    it ever be allowed to make a change itself? We need to distinguish an agreed
    action from a completed one.

    *Answered by the September 2026 export, 2026-11-28:* phone corrections happen (a "Number Correct" tag on 368 orders).
    Who corrects and how is still open.

    *Added 2026-11-30 (Moustafa):* WASEL now assumes a driver who still has the parcel may call a
    number the merchant gives for the customer, or go to an address the merchant confirms in the
    same area, without waiting for the Branch Manager; the manager is told so the record can be
    corrected. Is that how your drivers and managers work, and who may agree an address in
    another area?

15. **Can you share examples of real follow-up work? (T009)**
    Please provide about a month of order histories with delay and cancellation
    counts and reasons, a few confirmed rejected-cancellation cases, and sample
    customer-service conversations with merchants. Remove identifying details.
    Roughly how many orders does customer service follow up on each day, and
    which cases take most effort? We need to test on real patterns and focus on
    work that would help your team.

    *Answered by the September 2026 export, 2026-11-28:* the month of histories and the volume are answered (about 1,280
    orders, 236 delays, 132 cancel requests and 11 rejected cancellations a day). Still ask for
    a few rejection texts and CS/merchant conversations, and which cases take most effort.

### Order entry and connection to your system

16. **What information and checks are required to create an order? (T002)**
    Please share the fields, allowed values, limits, and examples of rejected
    entries. Include customer names, phone formats, extra phone numbers,
    addresses, and orders with several parcels. Can your system check an order
    without creating it? Which checks depend on the merchant or account? We need
    WhatsApp orders to meet the same rules as orders entered on your website.

17. **How can your website and WASEL work together? (T002/T005/T006)**
    Can the website send WASEL an order for address and route checks before it is
    created? What checked order details, staff or merchant identity, and approval
    can it send? Which system would create the final order? If WASEL can receive
    it only after creation, how can routing be updated? We need one clear flow
    that preserves your checks and does not create the order twice.

18. **What do your parcel sizes and service types mean? (T002/T006)**
    What do “1X” and the other size codes mean? What makes a parcel normal or
    bulky/heavy? Is the rule based on weight, dimensions, contents, or something
    else, and does it apply to each parcel or the whole order? Who supplies the
    category, and what should happen if it is unknown? Please show how your
    system stores it. We need the right service and route without guessing a
    size code or weight limit.

19. **How do we identify users and check their permissions? (T005)**
    Can a WhatsApp number be linked to a merchant or staff account, and can one
    account act for several merchants? How do we read its permitted merchants,
    current access, and order defaults such as currency? How are blocked accounts
    and changed permissions handled? We need merchants to confirm their own
    orders and staff to confirm staff-entered orders under their own accounts.

20. **How can WASEL avoid creating duplicate orders? (T007)**
    Can WASEL send a unique reference so that repeating the same request does not
    create another order? If the connection stops before a reply arrives, can we
    use that reference to find out whether the order was created? How long can
    it take to appear, and what proves it was not created? Please show success
    and error examples, the official order-number field, and any retry limits.
    We need to recover from connection failures without losing or duplicating orders.

21. **Which details can be changed after an order is created? (T003)**
    Can WASEL update the existing order's phone number, address, amount, or parcel
    details? Who may approve each change, and at which statuses? When is a
    replacement order required? How are simultaneous edits and already printed
    receipts handled? We need to correct the existing order safely and make sure
    operations sees the latest information.

22. **How are prices and delivery charges stored and calculated? (T004)**
    Our understanding is that the merchant enters the price without delivery,
    and the delivery charge is added when the receipt is printed. Which fields
    store each amount and the final amount to collect? Who calculates the charge,
    and how do merchant rates, currencies, conversion, rounding, and reprints
    work? We need to preserve the merchant's price and avoid adding delivery twice.

    *Answered by the September 2026 export, 2026-11-28:* partly answered for currency: the amount to collect has separate
    USD and LBP columns. The rest stands. See T004.

23. **Can you provide the current approved area and route list? (T006)**
    Please include the system identifiers for areas, routes, branches, and
    warehouses, their relationships, and which areas count as Beirut. Who
    maintains the list, how do we receive changes, and can you resolve the
    conflicting or unclear entries we found in the draft? We need current
    company assignments rather than treating the draft as final.

24. **What happens when an order is incomplete or its route is unresolved? (T001/T002/T006)**
    Can your system save an incomplete order, or should it stay in WASEL until
    ready? Can a confirmed order be created with a known area or branch but no
    route, and how would operations see and resolve it? Can original addresses,
    clarified addresses, and map links be kept separately? We need to know when
    an order becomes official and how to pass on useful information when routing
    cannot be completed. Our project owner has reported that Talabetak permits
    storage in WASEL; how long should each kind of data be kept, and what should
    happen when someone asks for their data to be deleted?

### Pickup requests

25. **How should WASEL request a pickup? (T008)**
    Who receives pickup requests today? Can WASEL read all of a merchant's orders
    awaiting pickup, including orders entered on the website? Which statuses mean
    not yet collected? Where are the pickup address and branch stored, and can a
    merchant have several locations? Are there cutoffs, time windows, or minimum
    order counts? What should happen if the merchant gives a different pickup
    address? We need to request pickup for the right orders, from the right place,
    through the right person.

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

Status: Decided 2026-12-03 (policy below; owner delegated it). Was open. Raised during order-model discussion on 2026-10-22 (question 7).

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

Owner statement — 2026-12-03: Talabetak accepts both keeping customer cases in WASEL and
sending them, with names, phone numbers and addresses, to outside AI models (this also answers
the AI-provider part of question 5). Recorded as the owner's report; no written confirmation is
on file. First use: the judge sample may grade real closed cases. Still open: how long each kind
of data is kept, deletion on request, and whether an incomplete order may exist in Talabetak's
own system. The application's real-data label stays "synthetic" until a real channel exists.

**Decided (owner delegated to us, 2026-12-03): retention and deletion.** Owner: "it is up to us
so do whatever is good". The policy:

| Data | Kept for |
| --- | --- |
| Closed cases: messages, decisions, staff actions, company steps, judge grades | 2 years after the case closes, then names, phones and addresses are removed; times, steps and outcome stay for quality numbers |
| Order details that never became an order | 30 days after the last message |
| Traces, model-call logs, Langfuse | 90 days |
| Usage and cost ledgers | 2 years (no personal details) |
| Backups | 30 days, rolling |

Deletion on request: within 30 days, remove the person's name, phone, address and the text of
their messages from every case; keep the case's times, steps and outcome without them. A case
still open, or under a dispute, is cleaned when it ends. Data already sent to an outside model
cannot be called back; providers that keep data are avoided where a choice exists.

Incomplete orders stay in WASEL until complete; nothing incomplete is sent to Talabetak's
system. Enforcing all this in code waits until real data arrives (a real channel); until then
everything is simulator data. Any company or legal rule given later replaces this policy.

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

Follow-up, 2026-11-23 (from `order_amendments_discussion.md`): until you answer, WASEL assumes
a merchant may change an order only while it is "New Order" and sends any later request to
your staff (AM1). Is that the right cut-off, or may changes continue while the parcel is in
the warehouse? If a customer wants fewer parcels, is that an edit of the parcel count or a
partial cancellation with its own status? Can a merchant cancel a whole order themselves, or
does it always go through your staff?

## T004 — Order price and receipt delivery charge

Status: Product behavior clarified by the user; integration details open.

The merchant enters the order price excluding delivery charge. Delivery charge is added automatically when printing the receipt. Provide the API fields representing order price, delivery charge, and final receipt collection total. Confirm which system calculates the charge and prints the receipt, how the rate is supplied, and whether it varies by route, merchant, or other policy. Define currencies, conversion if needed, rounding, zero-price behavior, maximum amounts, and supported precision. Explain how reprinting avoids adding the charge a second time. WASEL must preserve the entered price separately and must not add the fee twice.

*Answered in part by the September 2026 export, 2026-11-28:* the amount to collect has separate
USD and LBP columns (see T009, "Currency on the collection amount"). Fields for the delivery
charge and the final total, and the calculation questions, are still open.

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

*Answered by the September 2026 export, 2026-11-28 (partly).* Request Cancel, Cancel Confirmed and Canceled are recorded under a
system holder ("Virtual Driver") by about 20 staff accounts; no merchant account made any step.
A request can come before any attempt: 15.5% had no earlier attempt (likely merchant- or
office-started, which M97 skips). A rejection is not a status: it shows as a Request Cancel with
no Cancel Confirmed, then the parcel back "In Warehouse" and dispatched again; 335 orders (8.5%
of requests) went this way and 334 were delivered. The record has no "requested by" field.
Timing: the request comes about 20 hours after a delay with the same reason, confirmation about
45 hours after the request, and a rejected cancellation's next dispatch about 60 hours after it.
**Still open:** (a) who enters a request and asks the merchant today (driver, CRM or Branch
Manager); (b) please confirm our proxy: a cancel request after a driver's delay with the same or
an escalated reason (for example "No Answer" then "no answer several times") is a driver
request; (c) who lifts a request and which status follows (see "Who can lift" below).

**WhatsApp CRM — partly clarified, 2026-11-17.** The owner remembers the product
as "Frinzo"; Talabetak's account/configuration has not been inspected. Frinzo's
[official site](https://frinzo.com/) advertises a message-sending API, and its
[chat support page](https://frinzo.com/features-details/7) describes staff chat
assignments. Its [FAQ](https://frinzo.com/faq) advertises buttons/lists and webhook
workflows, but does not establish inbound-message or staff-event delivery to WASEL.
This narrows the product-name and basic-feature questions; it does not establish
account access, existing-number use, external assignment visibility, staff-message
events, or inbound typing signals. See [the sourced assessment](frinzo_integration_research_2026-11-17.md).
Which features are enabled for Talabetak, and can we obtain the API/event documentation
and sample messages? How should customer service and WASEL hand conversations over?
For delivery locations, please include one sanitized Frinzo inbound event for a driver
forwarding a native WhatsApp location pin and one for a pasted Maps link. Do the events
retain the coordinates or text, sender, message ID and reference to the message answered?
Can Frinzo redeliver that event with the same message ID?
Does the order API provide a confirmed pin alongside the address text?

**Contacting people.** The owner reports the agent may message merchants, drivers and
Branch Managers. Through which channels and numbers, and with what limits? Is there a
record of each driver's WhatsApp number? Who receives work when the holder is a virtual
driver such as a warehouse or transfer line?

*Answered by the September 2026 export, 2026-11-28 (partly).* Virtual holders exist: cancel steps sit under "Virtual Driver".
Contact details are not in the export. **Still open:** channels, numbers and limits; what the
"Virtual Driver" accounts are and who receives their work; what the "Cancellation" creator type
means.

**Order history.** Can WASEL read each order's full step history (status, detail, holder,
assigner, time, reason), `Delay Count` and `Request Cancel Count`? Are events pushed, or
must WASEL check regularly, and how often is allowed? What is the full status and reason
list? Does the system's holder reflect where the parcel physically is? What does
`Dispatch Date` mean? Does a transfer step before the first warehouse step mean the parcel
was already at a branch?

*Answered by the September 2026 export, 2026-11-28.* Each step has status, detail, holder role, assigner, time and reason, and
each order has delay, dispatch and cancel-request counts. The statuses and reasons seen in the
month are listed in the findings (sections 2 and 4), with real bilingual labels.
**Still open:** live access (the export is a one-off file), pushed events or polling and how
often, the meaning of each label and any not seen in September, whether the holder is the
physical location, `Dispatch Date`, transfer before the first warehouse step, and what the
"Resend" and "Cancel Order" tags mean and who sets them.

**The 72-hour rules.** What starts each clock? What counts as an action? Do weekends and
branch transfer schedules count? Do limits differ per branch? Who owns a flagged order
today, and does the system already flag them?

*September 2026 export, 2026-11-28 (context only, not answered).* 4,343 orders had a gap over
72 hours between steps while still open, most often "To Be Delivered" with a driver (937 gaps),
"In Return" (889), in a warehouse, or at Request Cancel (299). Sunday is quiet. WASEL's 72-hour
no-action clock remains our working assumption. **Still open:** all questions above.

**Volume and workload.** Please supply an anonymized export of about a month, with step
history, delay and cancel counts and reasons, plus a few confirmed rejected-cancellation
cases and anonymized CS and merchant conversations. How many orders does CS follow up on a
day, and which cases take the most effort?

*Answered by the September 2026 export, 2026-11-28 (partly).* The month export arrived: about 1,280 orders, 236 delayed orders,
132 cancel requests and 11 rejected cancellations a day. **Still open:** confirmed rejection
texts (see "What does a merchant's rejection say?"), CS and merchant conversations, CS follow-up
volume and the cases that take most effort.

**Reaching people.** Is one manager responsible per branch, and for an order in transfer, is that the
delivery branch or the current branch? Are the working silence timings (2 and 24 hours) reasonable? When a
parcel is stuck at a branch, warehouse or transfer line, is there a staff member per branch (other than
the manager) who can say where it is and why it has not moved, and how are they reached?

*Answered by the September 2026 export, 2026-11-28 (names only).* Current branches: Beirut Main, Ein Remene, Tripoli, Riyaq,
Ghaziyeh, Zouk, Jiyeh; delivering warehouses include Ein Remene, Beirut, Tripoli, Riyaq,
El Nabatieh, Keserwan, Chouf and Sour. Delays are recorded by drivers (99.6%), only 27 by a
Branch Manager. **Still open:** who decides at a branch and during a transfer, the silence
timings, and branch staff contacts.

**What each role may do.** The test copy assumes a draft of role limits
(`experiments/coordination-chain/split/roles.json`, 2026-11-07): merchants speak for and contact the customer and accept or refuse
changes; parcel holders report what happened and where the parcel is and say whether they could deliver at a time, but do not arrange
routes, drivers, warehouse handling or returns; Branch Managers decide and arrange. Is that right? May a driver arrange a redelivery or
deal with the warehouse directly? May a merchant agree a new delivery time with the driver?

**Delivery times.** The owner reports (2026-11-09) that nobody, not even the Branch Manager, promises a delivery time, so the
test copy never asks for a customer's preferred time; a date the customer gives, such as being away until a day, is passed to the
manager, who may accommodate it. Is that how Talabetak works? Are there cases where a time window is agreed?

*Answered by the September 2026 export, 2026-11-28 (partly).* Customers do ask: the reason "Specific Time طلب توصيل بوقت محدد" was
the first delay on 91 orders. **Still open:** who, if anyone, may agree a time.

**Correcting a wrong record value.** When a value on the order record is wrong, such as a customer phone number that differs
from what the merchant submitted (seen in a simulated play on 2026-11-09), who corrects it, and how? In the test copy no role
may change company records, so the report does not suggest a correction.

*Answered by the September 2026 export, 2026-11-28 (partly).* Corrections happen: 368 orders carry the tag "Number Correct
تم تصحيح الرقم". **Still open:** who corrects, how, and whether WASEL could read the change.

**Other ways to deliver.** When the customer cannot receive at the usual place or time, which alternatives does Talabetak accept:
another person receiving for the customer, another address, collection from a branch, or others? The test copy (2026-11-10) only
asks whether such a way exists and passes the answer to the Branch Manager; it never offers one as possible.

*Answered by the September 2026 export, 2026-11-28 (partly).* Address changes are requested: "Change Address تغيير عنوان" was the
first delay on 24 orders. **Still open:** which alternatives are accepted and who approves.

**Applying decisions.** How do Branch Managers apply a decision today? Could WASEL ever
read that a change happened, and is any WASEL write acceptable later?

### T009 follow-up from D4 — 2026-11-14

Can authorized order-history reads return the merchant's contact for a delay/clock investigation,
without waiting for a cancellation rejection? M90 accepts an optional field in our contract; the
simulator uses a configured fake contact. Real availability and access remain unverified.

### Currency on the collection amount — 2026-11-25

When WASEL reads an order's details to check them with the driver and merchant, does the record
give the currency of the amount to collect (USD, LBP, or both for one order)? WASEL now sends
"30 USD" when the record has a currency and "30 (currency not given)" when it does not; it never
guesses. Our simulator takes the currency from the order WASEL submitted.

*Answered by the September 2026 export, 2026-11-28.* The record has separate USD and LBP columns: USD on 95% of orders, LBP
only on 0.1%, both on 10 orders, neither on 4.6%. WASEL's "currency not given" wording covers the
blank case. **Still open:** what a blank amount means (none to collect, or not entered), and
whether the live read will carry both columns.

### Does the driver have the customer's contact? — 2026-11-25

The owner expects drivers to have the customer's phone and to get the location (often a WhatsApp
location) from the customer directly, without the merchant. Is that so for every order? Does the
driver see the customer's number in the driver app, and may a driver share a location the customer
sent? WASEL's coordination agent currently asks the merchant first for a missing delivery detail.

**Settled in part, 2026-11-25 (Moustafa):** Talabetak's workflow says, "Driver contacts customers
and attempts delivery." So the driver arranges delivery with the customer. This is common practice,
not a blocker; check the exact limits when Talabetak answers. Still open: the number in the driver
app, and sharing a customer's location.

*September 2026 export, 2026-11-28:* not answered; the export does not show what the driver app
displays. Still open as above.

### Who can lift a cancel request? — 2026-11-25

Owner decision M190: when the people involved can settle a rejected cancellation, WASEL hands the
Branch Manager what happened and the agreed plan, and the manager approves or not and lifts the
cancellation or not. Who can lift a "Request Cancel" in Talabetak's system: only the Branch
Manager, or also branch staff or customer service? Once lifted, which status does the order show,
so WASEL can see that the agreed delivery is back on route?

*Answered by the September 2026 export, 2026-11-28 (partly).* For a rejected cancellation the record shows the parcel back "In
Warehouse" and dispatched again (next dispatch about 60 hours after the request), with no
step that names a lift. **Still open:** who lifts it, and whether "In Warehouse" is the status
that follows or only the parcel's return.

### What does a merchant's rejection say? — 2026-11-27

The owner reported from company meetings that a merchant who rejects a cancellation gives "a
reason, a solution or other details" through the WhatsApp CRM. We have never seen one. Please share
a few real rejection texts (names and numbers removed). How often does a rejection give the
customer's own reason and a time they can receive, and how often only the shop's guess? Does the
text reach the order record or only the CRM chat? WASEL may report to the Branch Manager faster
when a rejection already gives the customer's own reason and time; this answer decides whether
that is common enough to build.

*September 2026 export, 2026-11-28:* not answered. The export holds no rejection text, and no
merchant account recorded any step, so the text likely lives only in the CRM chat. Still open
as above.

### Is the agreed date of a postponed delivery recorded? — 2026-11-28

In September 2026, `Request Postpone` was the most common delay reason. The export shows
only the label, with no agreed day or time. When a customer postpones, does the driver or
the office write down the new date anywhere (the system, a note, the driver's app, a sheet)?
If not, could they? WASEL could then follow up only when an agreed date passes with no
attempt. Without the date, a timer after the postpone would mostly flag orders that are on
schedule: about 18 alerts for each missed failure
(`research/postponed_deliveries_2026-11-28.md`).

### New questions from the September 2026 export — 2026-11-28

The export raised four points we cannot read with confidence
([findings](research/talabetak_order_export_findings_2026-11-28.md)):

- **"Virtual Driver" holder.** Cancel steps are recorded under this holder by about 20 staff
  accounts. Who are these accounts (CS, branch staff, the CRM), and is a Virtual Driver ever a
  real place where a parcel sits?
- **"Cancellation" creator type.** What does it mean, and does it tell who asked for the
  cancellation?
- **"Resend" and "Cancel Order" tags.** What does each mean, who sets them, and when?
- **Who requested a cancellation.** There is no direct field. Is our proxy right: a cancel
  request after a driver's delay with the same or an escalated reason is a driver request, and
  one with no earlier attempt is a merchant or office request?

### Can the order reads give the manager context? — 2026-11-28

In September 2026, three things went with lower delivery: the same customer had an earlier
failed order that month (63% delivered against 90% for first orders), some merchants had far
more cancel requests than others (1% to 51% among merchants with 100+ orders), and orders with
the "Cancel Order" tag were 11% delivered. WASEL would show these to the Branch Manager as
context only, never as the cause. WASEL's proposed reads (C2 history, C3 details) carry none of
them today. Could your order API return, for one order:

1. its tags (such as "Cancel Order", "Resend", "Number Correct"), with who set each and when;
2. the outcomes (delivered, cancelled, returned) of the same customer's other orders in the last
   30 days, matched by your own customer record or phone number;
3. the merchant's share of orders with a cancel request over a recent period you choose?

If only some exist, which ones, and may WASEL show them to the Branch Manager?

### Off drivers and branch transfers — 2026-12-01

Two story assumptions WASEL now treats as company facts to confirm, not rules (owner, 2026-12-01,
decision table choice D):

1. When a driver is off the next day, does the branch always give their parcels to another
   driver that morning, and does that driver learn any time the first driver agreed with the
   customer?
2. Do parcels to another branch go on scheduled transfers (which days and hours), and can branch
   staff see when a parcel is loaded and when it arrives?
