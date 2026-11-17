# WASEL coordination connection — handover request

Draft for Talabetak review • 2026-11-17

We want to start with rejected driver cancellations, delayed orders, and orders with
no recent action. This package shows the information and connections we need, with
examples, so your team can tell us what already exists and what needs another approach.

**Please use your existing interfaces wherever possible.** The API paths and payloads
in the technical annex are proposed examples, not a requirement to rebuild your
systems. Equivalent fields and operations are fine if we can map them reliably.
Nothing in this package claims that Frinzo or Talabetak already supports an interface.
All example people, contacts, orders and events are invented.

## What we ask you to return

| Deliverable | What to provide | Owner to involve |
| --- | --- | --- |
| 1. WhatsApp connection | Send/receive documentation; access to test it; staff-message and assignment event examples; buttons, replies and delivery results | Frinzo/account technical contact |
| 2. Company reads | Existing APIs and sample responses for active orders, full history, current/original details, and contacts | Order-system technical contact |
| 3. Case/update feed | Rejected cancellations, delays and later order changes, with a way to recover missed updates | Order-system and CRM technical contacts |
| 4. People and rules | Completed contact/responsibility, case scope, clock and decision-evidence tables | Operations lead |
| 5. Setup and joint check | Test setup, connection limits, named support contacts and a few anonymized cases | Both teams |

Return the [handover form](handover.md), using **available**, **alternative**, **unavailable**,
or **needs checking** for each item. Link existing documents rather than rewriting them.
Keep unknown answers marked unknown. Exchange credentials through an agreed secure channel,
not in the form or sample files.

## Who reads what

- **Technical contact:** [APIs, events and payloads](technical-contract.md).
- **Operations contact:** [short forms and example-case template](operations-templates.md).
- **Project contact:** [handover and joint checks](handover.md).

## Responsibility and scope

Talabetak/Frinzo provide supported access, actual data meanings, company rules and
examples. The WASEL team builds the translation adapters, validates the mapping and
runs the joint checks. We agree any missing capability before choosing a workaround.

For this first connection WASEL reads company records and messages the relevant
merchant, parcel holder, branch staff and manager. It does not contact customers or
edit company orders. Company staff carry out company-record changes. The exact cases,
responsibilities and timing rules still need Talabetak's confirmation in the forms.
Order entry, creation, pricing, routing and pickups are later integration work.

## What counts as ready

The handover is complete when each requested item has evidence or an agreed alternative,
the operations forms are answered, and test access is usable. Real coordination is
ready only after the WASEL adapters are implemented and the joint checks pass. This
proposal does not change runtime behaviour or establish production acceptance.
