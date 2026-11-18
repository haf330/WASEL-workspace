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
| Working rules | Responsibilities, time limits, reminders and evidence of completion | To go through together |
| Test setup | Access, a few anonymized cases and connection limits | [Checklist](handover.md) |

We understand that your WhatsApp conversations run through Frinzo. Please correct
us if another system is used.

Please mark each item in the [checklist](handover.md) and add links to existing
documentation. The paths and payloads in the [API examples](technical-contract.md)
are proposals; they can be mapped to your existing interfaces. The working rules
(responsibilities, time limits and decisions) we would like to go through with your
operations team together.

## If the data APIs do not exist

We can share a separate form for building the connection with your existing systems.
