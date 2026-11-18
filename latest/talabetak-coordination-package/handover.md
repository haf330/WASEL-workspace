# Availability and testing

Each item can be marked “available”, “alternative”, “unavailable”, or “unknown”.
Links to existing documentation and examples are enough to start. The references
(C1, M1, W1…) match the [API and event examples](technical-contract.md).

| About this response | Answer |
| --- | --- |
| Date; system/documentation version | |
| Technical contact; operations contact | |
| Missing items and expected availability | |

| Item | Status | Link, example or alternative |
| --- | --- | --- |
| C1 Active orders and clock inputs | | |
| C2 Full order history and counts | | |
| C3 Current/original order details | | |
| C4 Contacts and branch assignments | | |
| C5 Cases, updates and missed-event recovery; start from the current position | | |
| M1 Sending messages, choices and templates | | |
| M2 Checking an uncertain send | | |
| W1 Incoming messages and reply/choice IDs | | |
| W1 Staff messages, current assignment and changes | | |
| W1 Message delivery/failure results | | |
| W2 Immediate company events, if available | | |
| A few anonymized example cases (working rules to go through together) | | |

For different payloads, a short mapping would help:

| Proposed field/operation | Existing equivalent | Difference or missing information |
| --- | --- | --- |
| `company_order_number` | | |

Useful connection details:

- Test/production URLs, API versions and authentication/scopes.
- Page sizes, request limits, timeouts and polling intervals.
- Webhook authentication, receipts, retries and replay.
- Data visibility delays, versions, corrections, cursor expiry and how to get the current position.
- Send-reference guarantees, lookup delays and message/template limits.
- Test accounts, number and orders, with a reset procedure.
- A contact for connection issues and a way to hear about changes.

Credentials can be exchanged separately through a secure channel.

Suggested joint checks:

| Check | What we would verify |
| --- | --- |
| Reads | Correct scope; full history; current/original details remain distinct |
| Cases | Driver rejection, delay and clock cases reach the correct order |
| Conversations | Replies and choices attach correctly; staff takeover and hand-back work |
| Sending | Acceptance/delivery differ; uncertain retries do not duplicate messages |
| Updates | Duplicate/late events and restarts do not lose or repeat work |
| Decisions | Correct manager, action evidence and overdue follow-up |
| Failures | Missing contacts, expired access, limits and outages remain visible |

A test date, input references, observed result and remaining gaps would make each
check easy to review. The examples have been checked against WASEL's data records;
real connections and joint tests are still to be done.
