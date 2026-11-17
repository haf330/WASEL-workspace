# Handover form and joint checks

Draft • 2026-11-17. Please fill this in or attach equivalent existing documentation.
No passwords, API keys, customer data or real phone numbers belong in this shared form.

## H1. Who to work with

| Responsibility | Name / company reference | Approved contact channel |
| --- | --- | --- |
| Order-system technical contact | TBD | TBD |
| Frinzo account/integration contact | TBD | TBD |
| Operations rules owner | TBD | TBD |
| Test coordination and outage contact | TBD | TBD |

## H2. Capability mapping

For each row use **available**, **alternative**, **unavailable**, or **needs checking**.
In the last column give the actual operation/document/file and any missing fields.
An unavailable item requires an agreed alternative or an explicit limitation before
production use; filling the form does not mean it works.

| Item | Status | Existing equivalent / evidence / gap |
| --- | --- | --- |
| C1 Active orders + clock inputs | TBD | TBD |
| C2 Full history + counts + holder links | TBD | TBD |
| C3 Current and original order details | TBD | TBD |
| C4 Contacts, roles and branch assignments | TBD | TBD |
| C5 Event replay / missed-update recovery | TBD | TBD |
| M1 Send text and supported choices/templates | TBD | TBD |
| M2 Establish send outcome after timeout | TBD | TBD |
| W1 Incoming messages + reply/choice identifiers | TBD | TBD |
| W1 Staff sends + current assignment + changes | TBD | TBD |
| W1 Delivery/failure results | TBD | TBD |
| W2 Immediate order/rejection/delay events, if provided | TBD | TBD |
| O1–O5 Case scope, responsibility and follow-up rules | TBD | TBD |
| O6 Anonymized cases | TBD | TBD |

For every different payload, provide a mapping:

| Our field/operation | Your field/operation | Transformation or meaning | Missing/alternative |
| --- | --- | --- | --- |
| Example: `company_order_number` | TBD | Preserve official number as string | TBD |

## H3. Connection and test setup

| Detail | Please supply |
| --- | --- |
| Base URLs, version and docs | Test and production addresses, actual paths, technical documentation links |
| Authentication | Method, scopes, expiry/renewal, credential owner and secure exchange method |
| Authorized starting scope | Merchant IDs and branches, including how newly permitted/removed accounts are communicated |
| Webhook delivery | Who configures it, authentication/signature verification, sample headers, receipt timeout, retry schedule and replay method |
| Read limits | Maximum page sizes, per-endpoint request limits, minimum polling interval and timeout guidance |
| Data consistency | Snapshot/version support, visibility delays, corrections/deletions and cursor expiry/reset behaviour |
| Send guarantees | Stable client reference or supported equivalent, retention period, lookup finality and automatic retries |
| Messaging constraints | Allowed recipient format/types, text/choice limits, template requirements and send-window rules |
| Test setup | Test account and business number references, test merchants/people/orders, reset procedure and test-data restrictions |
| Safe production connection | Agreed receiving/sending deployment and network access, live enablement owner, rollback/disable contact |
| Change notifications | Who announces API/schema/rule/contact changes and how far ahead |

WASEL's team will provide the receiving URLs and deploy/verify the adapters after
these details are agreed. Today's local service is not yet a public production
connection. The setup work and its verification remain part of implementation.

## H4. Joint checks

Use invented or anonymized cases in the agreed test setup first. For each check
record the date, environment, input IDs, API/event evidence, observed WASEL result,
pass/fail, and remaining gap. Passing document/example checks alone is insufficient.
No messages should go to real customer numbers during these tests.

| Check | Expected evidence / behaviour |
| --- | --- |
| Authorized reads | Correct merchant/order data; missing order distinguishable from a failed read; unauthorized scope blocked |
| Full history and details | Multi-page history has no gaps; current/original values remain distinct; contacts resolve correctly |
| Rejected driver cancellation | Linked request, merchant reply and driver source open the correct order's case |
| Other/unknown requester | Branch/merchant requests stay outside current scope; unknown source is not treated as driver |
| Delay | Correct Delayed step, reason and holder reach the case without inventing an account |
| Clocks | Initial active orders are found; agreed thresholds work with missing dates, transfers and excluded statuses |
| Reply and menu mapping | Text reply, reply-to, buttons/lists and several open cases attach or ask for clarification correctly |
| Send outcome | Acceptance differs from delivery; failed/unknown sends remain explicit; timeout/retry causes no unverified duplicate send |
| Staff takeover | Staff reply/assignment pauses the correct person; other people continue; agreed hand-back works after restart |
| Contact/role change | Replacement manager, revoked access and unknown holder do not route work to an unverified person |
| Missed/duplicate/late events | Duplicates do not duplicate work; restart/replay recovers missed events; stale state cannot silently override new state |
| Manager decision | Decision is attributed to the correct manager; staff apply company changes; WASEL reads matching newer evidence |
| Overdue action | Missing completion or silence follows the agreed reminder/escalation rule |
| Outage/recovery | Authentication expiry, 429/503, expired cursor and unavailable contacts produce explicit gaps and recover through the agreed mechanism |

**Technical sign-off:** TBD. **Operations sign-off:** TBD. **WASEL verification:** TBD.
Open limitations and whether they block the agreed starting scope: **TBD**.

## Draft verification by WASEL — 2026-11-17

The 13 JSON examples parse, package-local links resolve, and eight illustrative
translations validate against the existing WASEL records at application `eb217a0`.
The examples use synthetic identifiers. This is document/record compatibility
verification only; no Frinzo/company call, real message, model call, adapter
implementation or joint integration check was performed.
