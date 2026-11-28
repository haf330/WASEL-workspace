# WASEL connection — information to return

We would like to build the connection ourselves, using your existing systems.
Please fill in this form and return it with the attachments below in one folder.
Existing documents can replace written answers; give the file name and section.
For unavailable items, write “unavailable” and describe the current alternative.
For unknown items, list what is missing and when it can be supplied.

This first connection covers rejected driver cancellations, delays and orders with
no recent action. WASEL would read company records and exchange messages. Company
record changes would stay with your existing process. Order creation and pickups
are outside this first package.

The aim is to build and test locally from your documentation and anonymized samples,
then return for credentials, live connection setup and joint testing. Missing essential
information may leave part of the build waiting. Please include a single list of any
gaps so we can assess them together.

| About this response | Answer |
| --- | --- |
| Date; system/documentation version | |
| Technical contact; operations contact | |
| Missing items and expected availability | |

## 1. Connection and hosting

Our preferred arrangement is to host the connection with WASEL, using restricted
read access to your data. Please describe whether that is possible or give the
supported alternative. No live passwords or keys are needed in this form.

| Question | Answer or attached reference |
| --- | --- |
| Which software holds orders, history and contacts? Who maintains it: Talabetak or a supplier? | |
| Which access route can we use: database, existing API or regularly updated files? State the supported route, not only possible options. | |
| For a database: type/version, relevant tables/views, and a schema with field types, keys and relationships. For an API: documentation/version, sample requests/responses and errors. For files: format, columns and delivery/update method. | |
| Can the integration run with WASEL in an approved cloud account? Which hosting locations and data storage/retention limits apply? | |
| How does our server reach yours: encrypted internet connection, private connection or VPN? What connection addresses, ports, certificates and network approvals are required? Details not yet assigned can be identified for final setup. | |
| How will our service authenticate? What credentials will you issue, what may they read, and how are they renewed or disabled? Can access be limited to the agreed merchants and records? | |
| What are the expected daily/peak order volumes, request limits, allowed checking frequency and maximum data delay? | |
| Who supplies/pays for hosting and network access, maintains credentials, and supports system or data-format changes? | |

## 2. Data and changes

For each row, name the source tables/fields, API operation or file columns. An
attached mapping is fine. Include how IDs link records, units, timezone, allowed
values and the meaning of blank/null fields. Mark facts not recorded today.

| Information needed | Source and meaning, or attachment reference |
| --- | --- |
| Active orders: order/merchant IDs, registration time, status, latest step, current/delivery branch; what counts as active | |
| Full history: ordered steps, status, time, reason, notes, assigner, holder and branch; delay/cancellation counts; whether holder means actual parcel custody | |
| Details: current customer name/phones/address, parcel description and price/currency; original submission and later corrections if retained | |
| Contacts: merchant, driver/holder, branch staff and manager; stable IDs, authorized message destination, branch/merchant links, active status and replacements | |
| Case triggers: driver cancellation request, merchant rejection and reason, delay; how each links to the order/request and when it happened | |

Please attach the status/reason list with meanings (we have the labels seen in the
September 2026 export; meanings and any other labels are still needed). Also explain:

| Changes and recovery | Answer or reference |
| --- | --- |
| How can we retrieve new changes: automatic notifications, saved change log or checking records? Include formats, stable event/step IDs and ordering. | |
| Can we recover every relevant change after a disconnection? State retention, how to resume, and what happens when the saved position is too old. | |
| Can we ask for the current position, so a first connection starts from now and never reads past changes? | |
| How are corrections, deletions and several changes between checks represented? Are earlier steps retained? | |
| How do we read large lists/histories in pages without missing records while data changes? How are unavailable, empty and failed reads distinguished? | |

## 3. Messaging

Please attach Frinzo's applicable developer documentation and real-format examples
with identifying details removed. A product feature list alone does not describe
how we can connect. For each row, say “supported”, “unsupported” or “unknown”, with
the operation/event name and example file where available.

| Connection capability | Answer and documentation/example reference |
| --- | --- |
| Account/API access, authentication, limits and use of the existing WhatsApp number | |
| Sending text, choices and approved templates; required templates/restrictions | |
| Checking whether a send succeeded after a lost response; duplicate-send prevention | |
| Incoming messages, quoted replies and button/list selections, with stable message/person IDs | |
| Staff-sent messages, current chat assignment, takeover and hand-back events | |
| Message acceptance, delivery and failure results | |
| Event authentication, retries, duplicate IDs, ordering and recovery of missed messages/events | |
| Can we read a conversation's earlier messages for a date range (for example since an order was registered), with sender, time and reply links? We would use this only as background for an open case, never to reply. | |

## 4. Working rules and example cases

Please describe the actual process. If a rule does not exist, mark it as undecided.

| Rule | Answer or attached reference |
| --- | --- |
| Cancellation: which requests we follow, where rejection is recorded, and who returns the order to delivery | |
| Responsibilities: whom to ask for a driver-held, branch-held or in-transfer parcel; which manager decides; missing/replacement contacts | |
| Clocks: late/no-action start, limit, resets/stops and branch differences; working hours, weekends/holidays and timezone | |
| Follow-up: reminder/escalation waits, permitted contact times/frequency, and what happens when the manager does not reply | |
| Authority: who may agree another attempt/time, alternate receiver/address, branch collection, transfer, correction, return or cancellation; required approvals | |
| Manager decision: how it is received, who carries it out, what company evidence proves completion, and overdue/conflicting-account handling | |
| Staff takeover: when WASEL pauses, whether it may send anything during takeover, and how work is handed back | |
| Messages: which language(s) to use with merchants, drivers and staff, and how WASEL should introduce itself | |

## 5. Attachments and final connection

Please return these files with the completed form. Use consistent replacement IDs
across records and messages so we can follow the same order and people. Remove real
names, numbers, addresses, passwords and tokens while preserving formats and links.

| Attachment | File/reference, or gap |
| --- | --- |
| Data structure and mapping from section 2; status/reason meanings | |
| Small anonymized dataset in the source format: related orders, full history, contacts and branches; database table/view definitions if relevant; instructions to load/read it locally | |
| Before/after records or event samples for a change, correction, rejection and deletion where supported; IDs/times showing how to resume after missed updates | |
| Frinzo documentation and sample send request/result, incoming reply/choice, staff takeover/hand-back and delivery/failure event where supported | |
| Three worked cases: rejected driver cancellation, delay, and branch/transfer; each with linked records/messages, manager decision, later outcome and expected handling | |

Please include or reference test cases for missing data, denied access, an empty
result, duplicate events and temporary failures. State any sample behaviour that
differs from the live system, including missing history or unsupported message events.

The following can be completed when we return with the prepared integration:

| Final setup item | Available arrangement, prerequisite or gap |
| --- | --- |
| Test environment/accounts, controlled message recipients and known orders; reset procedure | |
| Secure exchange of service credentials, test/production addresses, certificates and required network access; installation of our receiving URLs if needed | |
| Joint checks: compare reads, trigger a case/change, disconnect/recover, test replies and staff takeover, deny out-of-scope access, and confirm outcome evidence | |
| Named technical/operations contacts available for the connection session; agreed live scope, support and stop procedure before a pilot | |

Before returning, please check that every answer is filled or references an attachment,
all referenced files are included, sample records link together, and all gaps are
listed at the top. This completed form and its attachments are the requested handover;
the earlier API examples are optional reference material.
