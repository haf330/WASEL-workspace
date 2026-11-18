# API and event examples

These are proposed paths and payloads. Existing equivalents are welcome. The data is
invented.

C1–C5 are reads from your systems. M1–M2 send messages through Frinzo. W1–W2 are
notifications sent to WASEL. WASEL already reads C1–C5 in exactly this format from a
test simulator, so matching or mapping these reads lets us connect quickly. The
messaging connection (M1–M2, W1) will be built once Frinzo's interface is known.

| Reference | Example request | What we need |
| --- | --- | --- |
| C1 | `GET /v1/coordination/orders?merchant_id=MER-TEST-1&cursor=START&limit=100` | Active orders and clock inputs |
| C2 | `GET /v1/coordination/orders/ORD-TEST-1001/history?merchant_id=MER-TEST-1&cursor=START&limit=100` | Full history, counts and holder contacts |
| C3 | `GET /v1/coordination/orders/ORD-TEST-1001/details?merchant_id=MER-TEST-1` | Current and originally submitted details |
| C4 | `GET /v1/coordination/directory?merchant_id=MER-TEST-1&cursor=START&limit=100` | Contacts and branch assignments |
| C5 | `GET /v1/coordination/events?merchant_id=MER-TEST-1&after=START&limit=100` | Rejected cancellations, delays and later changes |
| M1 | `POST /v1/messages` | Send one message |
| M2 | `GET /v1/messages/by-client-reference/{client_reference}` | Check a send after a lost response |
| W1 | `POST /integrations/frinzo/events` | Receive messages, staff activity and delivery results in WASEL |
| W2 | `POST /integrations/company/events` | Receive company updates in WASEL; optional if C5 is available |

C2/C3 could be combined. C4 could be an existing profile API or maintained file.
WASEL's receiving URLs would be set up after agreement on the connection.

## Common details

We need stable IDs, timezone-aware times, authorized merchant access, and a clear
difference between missing information and a failed read. Unknown values can be
`null`; empty successful lists mean no items were found.

For C1/C2/C4, `snapshot_id` identifies the same data across pages. `next_cursor: null`
ends the list. `complete: true` means all pages of that snapshot are available.
For C2/C3, `record_version` helps detect changes between reads. What equivalent
paging/version mechanism is available?

For events, stable IDs and replay cursors let WASEL recover missed updates and ignore
duplicates. We also need replay limits, cursor-expiry handling and correction/deletion
behaviour. Event times alone are not enough to recover missed events.

Possible HTTP results: 200 read success, 202 send accepted, 401 expired/invalid access,
403 denied access, 404 no accessible order, 409 conflicting send reference, 410 expired
cursor, 422 invalid input, 429 request limit, and 503 temporary failure. Existing error
codes are fine with their meanings. An example temporary error is:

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

The retry delay is illustrative. For a message send, a temporary failure alone does
not tell us whether it was sent; M2 or an equivalent guarantee would resolve that.

## C1: Active orders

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

Registration date, branch IDs and step fields can be `null` when unavailable.
We need all active orders in the agreed scope, including those not already flagged.
The [rules form](operations-templates.md) asks what “active” and “registered” mean.

## C2: Order history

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

We need the full history, oldest first, with stable step numbers. Larger histories
can use pages. Details, reasons, assigners and contact/branch IDs may be unknown.
Unavailable counts stay unknown rather than becoming zero; WASEL then reports the
order as unreadable instead of guessing, so counts are needed for follow-up.

Holder kinds in this example are `person`, `branch`, `virtual`, or `unknown`.
A virtual holder could be a transfer line. The original status/reason wording helps
us avoid guessing its meaning. Does the holder describe actual physical custody?

## C3: Order details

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

The original submission is useful if it exists; otherwise `originally_submitted`
can be `null`. Copying current values into it would hide whether they changed.
Optional phone, parcel description and price can also be `null`. Missing customer
name, primary phone or address would be reported as missing company data.
The phone token above is invented and cannot receive messages.

## C4: Contacts and branches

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

We need the actual recipient format, verified role/merchant associations and a way
to receive updates. Multiple roles or associations can be represented separately.
Missing branch contacts can be `null`. Knowing a number alone does not establish authority.

## C5/W2: Company updates

C5 returns pages like this. W2 could send each event as it happens.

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

Common fields identify the event, order, merchant, time, source and record version.
`next_cursor` continues the feed even when `has_more` is false. An empty page contains
`events: []`. How long are events available, and how can we recover an expired cursor?

To start from now, WASEL asks with `after=LATEST`. The answer has `events: []` and a
`next_cursor` for the current position, so a first connection does not replay old
updates. If a saved cursor has expired, WASEL reads again from the oldest update you
still keep (`after=START`), and only updates from the last 24 hours can open new
cases; active orders (C1) still show what is late or stuck now. Is there an
equivalent way to ask for the current position and the oldest kept update?

| Event type | Data we need |
| --- | --- |
| `cancellation.rejected` | Cancellation request ID, related step, requester kind/reference, merchant contact, reply and reason; original message ID if stored |
| `order.delayed` | Related step number |
| `order.changed` | Latest step number; covers completion, transfer and corrected/deleted information |

Requester kinds could be `driver`, `branch`, `merchant`, or `unknown`. A rejection
needs a reliable link to one cancellation request. Unknown requester information
would remain unresolved. How is that link recorded today?

## M1/M2: Sending messages

Possible headers: `Authorization: Bearer <credential>` and an `Idempotency-Key`
matching `client_reference`. This reference identifies one logical send.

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

Choices are optional. WASEL currently supports up to ten choices: IDs up to 200
characters, titles up to 24, descriptions up to 72. What limits does Frinzo use?
If choices are unavailable, the text can stand alone. We also need the supported
templates, languages and parameters for messages that require an approved template.

A send response or later lookup could return:

```json
{
  "client_reference": "00000000-0000-4000-8000-000000000001",
  "provider_message_id": "frinzo-outgoing-test-1",
  "status": "accepted",
  "recorded_at": "2026-11-18T10:01:00Z",
  "reason": null
}
```

The proposed results are `accepted`, `delivered`, `failed`, and `unknown`.
Acceptance is different from delivery. A provider message ID links later results;
failed/unknown results include a reason.

We need a way to check the exact send after a timeout. Can the same client reference
safely be reused without sending twice? What are its retention period and lookup
delay? A missing lookup alone may not establish that no message was sent.

## W1: Incoming messages and staff activity

These events go to WASEL. Stable event/message IDs, sender references and reply links
help identify the right conversation. We need webhook authentication, retry and replay
details. A receipt could look like this after the event is saved:

```json
{"event_id": "frinzo-event-test-1", "status": "received"}
```

Incoming text example:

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

For a button/list selection, `kind` could be `choice`, with its stable `choice_id`.
Text may be empty for a selection. A reply link can be `null` when absent. How are
other message types represented?

Staff message example:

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

We need to distinguish staff sends from WASEL's own messages. Which sending tools
are covered, including WhatsApp Web if used?

Assignment change example:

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

Possible kinds are `staff`, `team`, `automation`, and `unassigned`. A null assignee
can represent unassigned. We need the current assignment after a restart and a
version or equivalent way to recognize stale changes. Which state means hand-back
to WASEL belongs in the [rules form](operations-templates.md).

Delivery result example:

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

For failures, a provider error code and explanation would help. Both client and
provider IDs, or a reliable lookup between them, link the result to the original send.
