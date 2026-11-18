# WASEL coordination connection

WASEL is an assistant that follows up on delivery problems over WhatsApp. We would
like to start with three kinds of case: rejected driver cancellations, delays and
orders with no recent action. This package lists the connections and information
that would let WASEL work on real orders. Existing APIs, documents or other
equivalents are welcome.

## What WASEL would do

When a case starts, for example a merchant rejects a driver's cancellation, WASEL:

1. Reads the order's history, details and contacts.
2. Asks the person who has the parcel what happened (the driver, or branch staff
   when the parcel is at a branch), and the merchant when needed.
3. Watches any next step that was agreed, such as another delivery attempt.
4. If the case is not resolved, sends the Branch Manager a short report with the
   facts and the options.
5. Passes on the manager's decision to the right people and checks that it happened.

WASEL would read company records and exchange messages. Changes to company records
would stay with your existing process. This behaviour is built and tested with
invented data; it has not run on real orders yet. Order entry and pickups can
follow in a later connection.

## What we need

| What we need | Examples | Details |
| --- | --- | --- |
| WhatsApp connection | Sending/receiving, replies, choices, delivery results and staff takeover | [M1–M2, W1](technical-contract.md#m1m2-sending-messages) |
| Order information | Active orders, full history, current/original details and contacts | [C1–C4](technical-contract.md#c1-active-orders) |
| Updates | Rejected cancellations, delays, later changes and missed-event recovery | [C5/W2](technical-contract.md#c5w2-company-updates) |
| Working rules | Responsibilities, time limits, reminders and evidence of completion | [Rules form](operations-templates.md) |
| Test setup | Access, a few anonymized cases and connection limits | [Checklist](handover.md) |

We understand that your WhatsApp conversations run through Frinzo. Please correct
us if another system is used.

## The files

| File | For | What it contains |
| --- | --- | --- |
| [API and event examples](technical-contract.md) | Technical team | Proposed requests and responses with invented data |
| [Rules and example cases](operations-templates.md) | Operations team | Questions about responsibilities, timing and decisions |
| [Availability and testing](handover.md) | Both | One checklist to mark what exists, plus joint tests |

The quickest start is the [checklist](handover.md): mark each item and add links to
existing documentation. Partial answers are useful; unknown items can stay blank.
The paths and payloads are proposals. They can be mapped to your existing
interfaces, and WASEL can adapt to them.

## Terms used

- **API**: a way for one system to request data from another.
- **Webhook**: an automatic notification sent from one system to another when
  something happens.
- **Cursor**: a saved position in a list, so reading can continue where it stopped.
- **Payload**: the data inside one request or notification.

## If you would prefer us to build the connection

If the data APIs do not exist, see the [single fill-in handover](../talabetak-build-access-package/README.md).
It includes the information and attachments for independent preparation, followed
by live setup and joint testing.
