# Setup and joint checks

Supporting reference only. The [single fill-in handover](README.md) now contains the
complete request to send and return; this file does not need to be filled separately.

Each item can be marked “available”, “alternative”, “unavailable”, or “unknown”.
These are discussion points; the hosting location and responsibilities are not yet agreed.

| Setup point | Available arrangement or open question |
| --- | --- |
| Test environment with anonymized orders, histories and contacts | |
| Test messaging account/number and controlled recipients | |
| Server location: Talabetak infrastructure or an approved cloud account | |
| Who supplies the hosting account, pays running costs and retains control of it | |
| Who deploys releases, grants access and maintains the service | |
| Private network connection to the data source, if needed | |
| Approved incoming connection for provider updates, if needed | |
| Credentials, permitted records/fields and access revocation | |
| Expected order volume, history size, request limits and acceptable update delay | |
| Data storage location, retention, deletion and backup requirements | |
| Logs that avoid unnecessary customer details; access and incident records | |
| Health checks, automatic restart, outage alerts and recovery arrangements | |
| Technical/operations contacts and notice of system or field changes | |

Credentials would be stored outside source code. The company database would not
need to be exposed publicly. Where an outside system sends updates, its receiving
connection would need agreed authentication and network access.

Before connecting real operations, suggested joint checks are:

| Check | Evidence we would look for |
| --- | --- |
| Read one known order | Details, contacts and complete history match the company system |
| Check scope | Access includes permitted records and denies records outside that scope |
| Check case inputs | A rejected cancellation and a delay can each be identified from saved facts |
| Observe several changes | Required intermediate steps, corrections and timestamps remain visible |
| Disconnect and reconnect | Missed changes are recovered; duplicates do not repeat work |
| Check unavailable data | Missing facts and failed reads are reported clearly |
| Exchange test messages | Incoming replies/selections match their conversation; uncertain sends are resolved without blind duplication |
| Staff takeover | WASEL pauses and resumes according to the agreed staff process |
| Restart the service | Saved progress survives; workers restart and failures are visible |
| Compare case outcome | Operations staff can confirm the correct contact, next step and completion evidence |

For each check, record the test date, input reference, observed result and remaining
gap. A small controlled pilot could follow once the essential checks pass and the
live scope, support arrangements and stop procedure are agreed.
