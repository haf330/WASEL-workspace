# Access and information

Supporting reference only. The [single fill-in handover](README.md) now contains the
complete request to send and return; this file does not need to be filled separately.

## The systems and available access

| Question | Answer or existing document |
| --- | --- |
| Which systems hold orders, order history, contacts and chat records? | |
| Is the order system maintained by Talabetak or an outside supplier? Who can help with its integration? | |
| Are there existing APIs, reporting interfaces or supported exports we could use? | |
| If database access is possible, what database type/version is used? Can access be restricted to the needed tables or views? | |
| Could we read an updated database copy instead of the live operational database? How far behind can it be? | |
| If only exports are possible, what fields, frequency and delivery method are available? | |
| What approval or supplier agreement is needed to build and run this connection? | |

A database view is a named query that can expose only selected records and fields.
A read-only account would let the service read those records without changing them.
An updated copy can reduce the load on the operational system, but its delay matters.

## Records we would need

The references below match the [existing API examples](../talabetak-coordination-package/technical-contract.md).
They describe the information needed, not a requirement to use those exact paths.

| Reference | Information | Useful supporting material |
| --- | --- | --- |
| C1 | All active orders in the agreed scope; registration time, current status, latest step and relevant branches | How “active” and registration are defined; where the clock inputs are stored |
| C2 | Full status history, times, reasons, notes, assigners, parcel holders and delay/cancellation counts | Links between steps and orders; whether holder means actual physical custody |
| C3 | Current customer/order details; originally submitted details if retained | Which changes are recorded; how to distinguish unavailable originals from current values |
| C4 | Authorized merchant, driver, branch staff and manager contacts and branch assignments | Stable person/branch IDs, roles, replacements and inactive accounts |
| C5 | Rejected driver cancellations, delays and later changes | Where rejection, request source and merchant reason are saved and linked to the order |

Please provide the relevant table/field descriptions, how records link together,
status/reason lists and a few anonymized examples. Keep replacement identifiers
consistent so we can still follow one order across its history and contacts.
Missing information can be identified explicitly; it should not be replaced with
an assumed value. If an important fact is not saved today, we would need to discuss
how to capture it before using it in live coordination.

## Changes and missed updates

| Question | Answer |
| --- | --- |
| Can the system send an automatic update when an order changes? | |
| Otherwise, is there a saved change log or a reliable way to retrieve changed records? How often may we check? | |
| Do changes have stable IDs or sequence numbers? Can an order change several times between checks? | |
| Are corrections, deletions and cancellation rejections included? How long is history retained? | |
| How can we recover everything missed during a disconnection? What if the outage exceeds the retained history? | |
| How can we read a long history or list consistently while new changes arrive? | |

A latest-update timestamp may help find changed orders, but does not necessarily
preserve every change. For example, two status changes between checks can disappear
from a current-state-only record. We would need retained history or another suitable
source for the events that matter.

## Messaging and working rules

Building an order-data service does not give us access to WhatsApp. For Frinzo,
existing documentation and test access would help establish what is available:

- Send messages, choices and approved templates; check an uncertain send.
- Receive messages, reply links, selections and delivery/failure results.
- Read staff assignments and receive staff replies, takeover and hand-back signals.
- Identify allowed recipients and account permissions.

The [working-rule forms](../talabetak-coordination-package/operations-templates.md)
cover case responsibilities, clocks, decisions and completion evidence. Technical
access alone cannot establish these rules.
