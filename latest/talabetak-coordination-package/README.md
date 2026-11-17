# WASEL coordination connection

We would like to start with rejected driver cancellations, delays and orders with
no recent action. These are the connections and information that would help.
Existing APIs, documents or other equivalents are welcome.

| What we need | Examples |
| --- | --- |
| WhatsApp connection | Sending/receiving, replies, choices, delivery results and staff takeover |
| Order information | Active orders, full history, current/original details and contacts |
| Updates | Rejected cancellations, delays, later changes and missed-event recovery |
| Working rules | Responsibilities, time limits, reminders and evidence of completion |
| Test setup | Access, a few anonymized cases and connection limits |

- [API and payload examples](technical-contract.md)
- [Rules and example-case form](operations-templates.md)
- [Availability and testing checklist](handover.md)

The paths and payloads are proposals with invented data. They can be mapped to
existing interfaces. This first connection covers coordination; order entry and
pickups can follow later. WASEL would read company records and exchange messages;
company-record changes would remain with the existing process.

If the data APIs do not exist and you would prefer us to build the connection,
see the [single fill-in handover](../talabetak-build-access-package/README.md). It includes
the information and attachments for independent preparation, followed by live setup
and joint testing.
