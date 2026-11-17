# Technical annex — proposed interfaces and payloads

Draft • 2026-11-17 • All paths below are proposals, not deployed endpoints.

Start with the [cover](README.md). These examples describe the data WASEL needs.
Return your existing equivalent interface and a field mapping if names differ.
No particular database, CRM implementation or API framework is required.

## 1. Interface inventory and ownership

An API is a way for one system to request data or an action from another. A webhook
is an automatic notification sent to another system's HTTP address.

| ID | Proposed operation | Called by → provided by | Purpose |
| --- | --- | --- | --- |
| C1 | `GET /v1/coordination/orders?merchant_id=MER-TEST-1&cursor=START&limit=100` | WASEL → company | Initial/recovery list of active orders and clock inputs |
| C2 | `GET /v1/coordination/orders/ORD-TEST-1001/history?merchant_id=MER-TEST-1&cursor=START&limit=100` | WASEL → company | Full step history, counts and contacts for holders |
| C3 | `GET /v1/coordination/orders/ORD-TEST-1001/details?merchant_id=MER-TEST-1` | WASEL → company | Current and originally submitted customer/order details |
| C4 | `GET /v1/coordination/directory?merchant_id=MER-TEST-1&cursor=START&limit=100` | WASEL → company | Authorized people, contact destinations and branch responsibilities |
| C5 | `GET /v1/coordination/events?merchant_id=MER-TEST-1&after=START&limit=100` | WASEL → company/CRM bridge | Replayable cancellation, delay and order-change feed |
| M1 | `POST /v1/messages` | WASEL → Frinzo or supported messaging bridge | One logical outgoing message |
| M2 | `GET /v1/messages/by-client-reference/00000000-0000-4000-8000-000000000001` | WASEL → messaging bridge | Establish the outcome after a lost send response |
| W1 | `POST /integrations/frinzo/events` | Frinzo/bridge → WASEL | Incoming text/taps, staff activity, assignment and delivery changes |
| W2 | `POST /integrations/company/events` | Company/bridge → WASEL | Optional immediate delivery of the same events available in C5 |

C5 plus agreed polling can replace W2. If replay uses another mechanism, document
how to recover every missed event. C1 is still needed to discover orders for clocks,
including orders with no new event since WASEL started. C2/C3 can be one operation.
C4 can be profile/branch reads or a maintained file with the same information.
M2 can be replaced by a documented safe lookup or repeat-send guarantee.
The WASEL team supplies and implements W1/W2 receiving addresses after agreement.

## 2. Shared conventions and failure results

- JSON over HTTPS. Supply base URLs, API version, authentication, allowed merchant
  scopes, rate limits, maximum page size and timeout guidance in [handover.md](handover.md).
  A merchant ID in a URL is a filter, not authorization; enforce access server-side.
- IDs are stable strings. Preserve company order numbers as strings, including zeros.
  Every list is limited to the authorized scope. Unknown is `null`, never a guessed value.
  Required fields are those shown unless explicitly marked optional below.
- Times include an offset; examples use UTC (`Z`). Supply actual observation and event
  times. Explain late/backdated steps and corrected records. Missing clock inputs stay missing.
- C1/C2/C4 pages share a stable `snapshot_id` and `observed_at` while paging. `next_cursor`
  is `null` only at the end of that snapshot. `complete: true` means that snapshot is
  fully returned across its pages, not that the parcel's physical location is proven.
  C2 steps are oldest first with stable increasing sequence numbers. Provide a reset
  mechanism if a snapshot expires; never silently return a partial list as complete.
- All reads include an opaque `record_version` (history/details) or snapshot version.
  Explain how WASEL can detect that separately fetched records changed between reads.
  If a consistent version is unavailable, mark that gap for adapter design.
- Events have stable unique IDs and replay cursors. Event time is not the replay cursor.
  Push and polling retain the same event ID. Expect duplicates and late/out-of-order push
  delivery; WASEL must deduplicate and fetch current state before acting.
- Supply your actual success/error examples. Proposed HTTP meanings: 200 read success;
  202 send accepted; 401 invalid/expired credential; 403 denied scope; 404 no accessible
  order; 409 conflicting use of a send reference; 410 expired cursor; 422 invalid input;
  429 request limit; 503 temporary failure. Use equivalent documented codes if different.
  Never return an empty success list for a failed read. A 404 must not expose another
  merchant's order. WASEL distinguishes missing information, denied access, temporary
  unavailability and malformed company data; it does not interpret them as the same result.

Example temporary failure body (same structure for the errors above):

```json
{
  "error": {
    "code": "temporarily_unavailable",
    "message": "Order history is temporarily unavailable.",
    "retryable": true,
    "retry_after_seconds": 30,
    "request_id": "req-test-01"
  }
}
```

The 30 seconds is an example, not an agreed retry policy. On failed outgoing writes,
`retryable` alone does not prove the message was not sent; use M2 before any uncertain resend.

## 3. Company reads

### C1 — Active orders and clock inputs

Example response:

```json
{
  "snapshot_id": "active-test-snapshot-1",
  "observed_at": "2026-11-18T10:00:00Z",
  "items": [
    {
      "company_order_number": "ORD-TEST-1001",
      "merchant_id": "MER-TEST-1",
      "record_version": "order-test-v3",
      "first_registered_at": "2026-11-15T09:00:00Z",
      "delivery_branch_id": "BR-TEST-2",
      "current_branch_id": "BR-TEST-1",
      "current_step_sequence": 3,
      "current_status": "Request Cancel",
      "last_step_at": "2026-11-18T08:00:00Z"
    }
  ],
  "next_cursor": null,
  "complete": true
}
```

`first_registered_at`, branch IDs and step fields may be `null` if unavailable;
explain the gap. Define active/excluded orders and the meaning of first registration
in the operations form. Do not substitute a different date without identifying it.
Supply current holder in C2. C1 must include all in-scope active orders, not only
orders Talabetak already flags. That lets WASEL calculate agreed clocks itself.

### C2 — Complete history and holder contacts

Example single-page response (larger histories use `next_cursor`):

```json
{
  "snapshot_id": "history-test-snapshot-1",
  "observed_at": "2026-11-18T10:00:00Z",
  "company_order_number": "ORD-TEST-1001",
  "merchant_id": "MER-TEST-1",
  "record_version": "order-test-v3",
  "delivery_branch_id": "BR-TEST-2",
  "merchant_contact_id": "CONTACT-MER-TEST-1",
  "holder_contacts": [
    {"holder_reference": "DRIVER-TEST-1", "contact_id": "CONTACT-DRIVER-TEST-1"}
  ],
  "delay_count": 0,
  "request_cancel_count": 1,
  "steps": [
    {
      "sequence": 1,
      "status": "In Warehouse",
      "detail": null,
      "holder": {"kind": "branch", "reference": "BR-TEST-1", "display_name": "Test branch 1"},
      "assigner": "STAFF-TEST-1",
      "occurred_at": "2026-11-15T09:00:00Z",
      "reason": null,
      "branch_id": "BR-TEST-1"
    },
    {
      "sequence": 2,
      "status": "Out for Delivery",
      "detail": null,
      "holder": {"kind": "person", "reference": "DRIVER-TEST-1", "display_name": "Test driver"},
      "assigner": "STAFF-TEST-1",
      "occurred_at": "2026-11-18T07:00:00Z",
      "reason": null,
      "branch_id": "BR-TEST-1"
    },
    {
      "sequence": 3,
      "status": "Request Cancel",
      "detail": "Cancellation requested by driver.",
      "holder": {"kind": "person", "reference": "DRIVER-TEST-1", "display_name": "Test driver"},
      "assigner": "DRIVER-TEST-1",
      "occurred_at": "2026-11-18T08:00:00Z",
      "reason": "Customer did not answer.",
      "branch_id": "BR-TEST-1"
    }
  ],
  "next_cursor": null,
  "complete": true
}
```

`steps` must contain at least one step for a found history. `holder.kind` is proposed
as `person`, `branch`, `virtual`, or `unknown`. A virtual holder is a placeholder,
such as a transfer line, not a person to message. Unknown has null identity.
`detail`, `assigner`, `reason`, branch and contact IDs can be `null`; missing counts
must be identified as unavailable, not changed to zero. Preserve the original words
for status/detail/reason. The example status labels are synthetic illustrations,
not a verified Talabetak dictionary. The order state depends on the step, detail and
holder together. A recorded reason is someone's account, not proven truth.

### C3 — Current and originally submitted details

This read is needed to check a delivery problem and recognize a wrong record value.
These details are for the agent's investigation; they are not automatically forwarded
to drivers or other people. WASEL does not contact the customer in this scope.

```json
{
  "company_order_number": "ORD-TEST-1001",
  "merchant_id": "MER-TEST-1",
  "record_version": "order-test-v3",
  "observed_at": "2026-11-18T10:00:00Z",
  "current": {
    "customer_name": "Synthetic customer",
    "customer_phone": "TEST_CUSTOMER_PHONE",
    "alternative_phone": null,
    "address": "Invented address for integration testing",
    "parcel_description": "Test parcel",
    "order_price": "25.00 USD"
  },
  "originally_submitted": null
}
```

`current` is required for a successful details read. Name, phone and address are
required values; report missing company data explicitly. Other fields may be `null`.
`originally_submitted` is optional evidence: return the same field structure if the
original is stored, otherwise `null`. Never copy current values into it and call them
original. `TEST_CUSTOMER_PHONE` is a deliberately non-routable fixture token; replace
it only with an agreed test number during joint testing.

### C4 — Contact directory and branch assignments

```json
{
  "snapshot_id": "directory-test-snapshot-1",
  "observed_at": "2026-11-18T10:00:00Z",
  "contacts": [
    {"contact_id": "CONTACT-MER-TEST-1", "person_id": "MER-TEST-1", "role": "merchant", "display_name": "Test merchant", "channel": "whatsapp", "recipient_reference": "TEST_MERCHANT_RECIPIENT", "active": true},
    {"contact_id": "CONTACT-DRIVER-TEST-1", "person_id": "DRIVER-TEST-1", "role": "parcel_holder", "display_name": "Test driver", "channel": "whatsapp", "recipient_reference": "TEST_DRIVER_RECIPIENT", "active": true},
    {"contact_id": "CONTACT-STAFF-TEST-1", "person_id": "STAFF-TEST-1", "role": "branch_staff", "display_name": "Test branch staff", "channel": "whatsapp", "recipient_reference": "TEST_STAFF_RECIPIENT", "active": true},
    {"contact_id": "CONTACT-MANAGER-TEST-1", "person_id": "MANAGER-TEST-1", "role": "branch_manager", "display_name": "Test manager", "channel": "whatsapp", "recipient_reference": "TEST_MANAGER_RECIPIENT", "active": true}
  ],
  "branches": [
    {"branch_id": "BR-TEST-1", "display_name": "Test branch 1", "manager_contact_id": "CONTACT-MANAGER-TEST-1", "staff_contact_id": "CONTACT-STAFF-TEST-1"}
  ],
  "next_cursor": null,
  "complete": true
}
```

Recipient references are opaque Frinzo destination IDs or documented phone strings;
supply the real format, sender identity mapping, role/merchant authorization and
update process. Knowledge of a phone number is not proof of role or authority.
Directory responses must provide only contacts the integration may use. Preserve
multiple roles/merchant associations if your data has them; propose the equivalent
mapping rather than collapsing them. Missing staff/manager mappings remain `null`.

## 4. C5/W2 — Company and CRM events

One logical feed can be assembled from the company system and Frinzo; tell us who
owns the join between a merchant reply and its cancellation request. Text similarity
alone is not a reliable order link. Poll response example:

```json
{
  "merchant_id": "MER-TEST-1",
  "events": [
    {
      "schema_version": "1",
      "event_id": "company-event-test-41",
      "sequence": 41,
      "type": "cancellation.rejected",
      "occurred_at": "2026-11-18T08:05:00Z",
      "company_order_number": "ORD-TEST-1001",
      "merchant_id": "MER-TEST-1",
      "record_version": "order-test-v3",
      "source_reference": "crm-test:rejection-1",
      "data": {
        "request_id": "cancel-test-1",
        "step_sequence": 3,
        "requested_by_kind": "driver",
        "requested_by_reference": "DRIVER-TEST-1",
        "merchant_contact_id": "CONTACT-MER-TEST-1",
        "merchant_message_id": "frinzo-message-test-5",
        "merchant_reply": "Please try again; the customer still wants the parcel.",
        "rejection_reason": "Customer still wants delivery."
      }
    }
  ],
  "next_cursor": "cursor-test-41",
  "has_more": false
}
```

W2 posts one member of `events`, not the poll envelope. `sequence` is a stable,
increasing integer per authorized feed; an opaque cursor may be mapped to local
sequence numbers by the adapter. `next_cursor` remains usable when `has_more` is
false so the next check continues from it. An empty page has `events: []`; failures
use an error response. Define event retention, replay window, duplicate handling,
backfill and cursor expiry. If historical events cannot be replayed, identify how
existing unresolved rejections/delays can be listed without silently losing them.

The common event fields above are required. Type-specific `data`:

| Type | Required data | Purpose |
| --- | --- | --- |
| `cancellation.rejected` | `request_id`, `step_sequence`, `requested_by_kind`, `merchant_contact_id`, `merchant_reply`; provide requester reference, original message ID and separate rejection reason when stored | Match the merchant's rejection to one request; distinguish driver/branch/merchant/unknown requester |
| `order.delayed` | `step_sequence` | Fetch the corresponding Delayed step and full current history |
| `order.changed` | `latest_step_sequence` | Re-read the order; includes completion, transfer and corrections relevant to an open case |

`requested_by_kind` is `driver`, `branch`, `merchant`, or `unknown`; unknown is held
for review, not assumed to be driver. Corrected/deleted steps must also produce an
observable version change; explain how a correction is represented. An event is a
wake-up to read authoritative state, not automatic proof that a case is resolved.

## 5. M1/M2 — Send a message and establish its outcome

M1 example request. Proposed headers: `Authorization: Bearer <credential>` and
`Idempotency-Key: 00000000-0000-4000-8000-000000000001`.

```json
{
  "client_reference": "00000000-0000-4000-8000-000000000001",
  "business_number_id": "TEST_BUSINESS_NUMBER",
  "recipient_reference": "TEST_MANAGER_RECIPIENT",
  "text": "Order ORD-TEST-1001: please review the delivery follow-up report.",
  "choices": [
    {"choice_id": "review-case-test-1", "title": "Review case", "description": null}
  ]
}
```

`choices` is optional. WASEL currently supports at most ten options, with unique
IDs/titles; ID up to 200 characters, title up to 24, description up to 72. Tell us
Frinzo's actual limits and button/list selection rules. Text must work alone if
choices are unavailable; document that fallback rather than discarding the text.
For templates required by the channel, supply template IDs, languages, parameter
mapping, approval process and when each template must be used. Equivalent template
requests may replace this text request when required by the supported channel.

M1 acceptance / M2 lookup response:

```json
{
  "client_reference": "00000000-0000-4000-8000-000000000001",
  "provider_message_id": "frinzo-outgoing-test-1",
  "status": "accepted",
  "recorded_at": "2026-11-18T10:01:00Z",
  "reason": null
}
```

Proposed statuses: `accepted`, `delivered`, `failed`, `unknown`. Accepted means the
provider accepted the send, not that the recipient received it. Successful outcomes
need a provider message ID; failed/unknown need an explanation and may have no ID.
A read receipt can be retained as separate provider evidence; never call acceptance
or a read receipt proof that someone agreed to an action.

The same client reference with the same content should identify one logical send;
changed content under that reference must be refused. State the actual guarantee,
reference retention period and outcome visibility delay. After a timeout, M2 must
identify that exact request. A missing lookup is not proof of no send unless the
provider guarantees that the original can no longer complete. Without that evidence
WASEL keeps the result unknown and does not blindly resend. Any automatic client
retries must be documented.

## 6. W1 — Messages, staff events and delivery updates

Common envelope: `schema_version`, globally unique `event_id`, `type`, `occurred_at`,
`business_number_id`, `conversation_id`, and `data`. IDs refer to the same number,
conversation and provider messages across events. Each webhook should return a
2xx receipt only after durable acceptance; repeated delivery of the same `event_id`
should return the same receipt without repeating business work. Proposed receipt:

```json
{"event_id": "frinzo-event-test-1", "status": "received"}
```

This receiver/receipt is proposed WASEL work, not an existing production endpoint.
Non-2xx delivery failures should be retried under a documented schedule. Supply
event IDs, replay options, signature/authentication instructions and sample headers;
agree the actual receiver method before publishing a callback address.

### Incoming text or button/list selection

```json
{
  "schema_version": "1",
  "event_id": "frinzo-event-test-1",
  "type": "message.received",
  "occurred_at": "2026-11-18T10:02:00Z",
  "business_number_id": "TEST_BUSINESS_NUMBER",
  "conversation_id": "frinzo-conversation-test-1",
  "data": {
    "message_id": "frinzo-incoming-test-1",
    "sender_reference": "TEST_MANAGER_RECIPIENT",
    "kind": "text",
    "text": "Ask the driver to try again.",
    "reply_to_message_id": "frinzo-outgoing-test-1",
    "choice_id": null
  }
}
```

For a button/list response use `kind: "choice"`, a stable `choice_id`, and the
original `reply_to_message_id` if available. Text can be empty for a choice. Ordinary
text needs nonempty `text`; its reply link can be `null`. Report unsupported inbound
types explicitly. Do not fabricate a reply link or infer authority from message text.

### A staff-sent message

```json
{
  "schema_version": "1",
  "event_id": "frinzo-event-test-2",
  "type": "message.staff_sent",
  "occurred_at": "2026-11-18T10:03:00Z",
  "business_number_id": "TEST_BUSINESS_NUMBER",
  "conversation_id": "frinzo-conversation-test-1",
  "data": {
    "message_id": "frinzo-staff-test-1",
    "recipient_reference": "TEST_MANAGER_RECIPIENT",
    "staff_id": "STAFF-TEST-2",
    "origin": "frinzo_inbox",
    "text": "I am checking this with the branch."
  }
}
```

Distinguish staff sends from WASEL's own outbound echoes using a reliable sender
source/client reference. Report which sending surfaces are covered, including
WhatsApp Web if used. Unknown origin must not be guessed to be a person or the bot.

### Staff assignment / hand-back

```json
{
  "schema_version": "1",
  "event_id": "frinzo-event-test-3",
  "type": "conversation.assignment_changed",
  "occurred_at": "2026-11-18T10:04:00Z",
  "business_number_id": "TEST_BUSINESS_NUMBER",
  "conversation_id": "frinzo-conversation-test-1",
  "data": {
    "person_reference": "TEST_MANAGER_RECIPIENT",
    "assignment_version": 2,
    "assigned_to_kind": "staff",
    "assigned_to_reference": "STAFF-TEST-2",
    "changed_by": "STAFF-TEST-2"
  }
}
```

Proposed kinds: `staff`, `team`, `automation`, `unassigned`. Only `unassigned` may have
null assignee. Provide current assignment at connection/restart, through an existing
read or replay, and a reliable version so an old event cannot undo a newer takeover.
Which state means hand-back to WASEL must be agreed in the operations form; an empty
assignment must not silently be assumed to mean bot ownership.

### Delivery/failure update

```json
{
  "schema_version": "1",
  "event_id": "frinzo-event-test-4",
  "type": "message.status_changed",
  "occurred_at": "2026-11-18T10:05:00Z",
  "business_number_id": "TEST_BUSINESS_NUMBER",
  "conversation_id": "frinzo-conversation-test-1",
  "data": {
    "client_reference": "00000000-0000-4000-8000-000000000001",
    "provider_message_id": "frinzo-outgoing-test-1",
    "status": "delivered",
    "reason": null
  }
}
```

For failed sends include a provider error code and safe explanation in `reason`.
Retain both provider and client IDs, or a documented lookup that joins them.

## 7. Fit with today's WASEL code

This annex is an external proposal. It does not require Talabetak to expose WASEL's
internal records, fingerprints or Python types.

| Proposed data | Existing internal seam | Translation or work still needed |
| --- | --- | --- |
| C1 | `CompanyCoordinationPort.list_active_coordination_orders` | Page/merge authorized scope; preserve missing clock inputs |
| C2/C3 | `read_order_history` / `read_order_details` | Translate IDs, contacts, source references, versions and read failures |
| C5/W2 | `list_cancellation_rejections` / `list_delay_events`; timeline reads | Split event types into current reads; order-change push ingestion/recovery is proposed adapter work |
| C4 | Per-branch policy contacts, history holder/merchant contacts, trusted account context | Load/refresh verified contact and role mappings; company IDs are not authentication |
| M1/M2 | `MessagingPort.send_text`, `MessageSendResult` | Replace local recording channel; correlate send/delivery/reconciliation |
| W1 text/choice/staff | Existing local `ChannelEvent` kinds `text`, `tap`, `staff_message`, `pause`, `hand_back` | Verify provider; translate sender IDs/reply links; preserve provider envelope separately |
| W1 assignment/status | Shared-number pause/hand-back and delivery records exist | No live Frinzo assignment/status ingress implemented; agree mapping and add adapter handling |

Reviewed application base: `eb217a0`. Source references: `src/wasel_core/ports/coordination.py`,
`src/wasel_core/domain/logistics.py`, `src/wasel_core/domain/coordination_reads.py`,
`src/wasel_core/domain/messaging.py`, `src/wasel_runtime/http.py`.
The current `/channel/events` service is localhost-only with a shared secret; it is
not a public Frinzo webhook with provider verification and durable queued receipt.
Production ingress and deployment remain implementation work. Staff assignment must
be mapped consistently with the accepted per-person takeover behaviour; unsupported
new rules require an explicit decision before runtime changes.
