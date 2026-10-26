# Remaining Stage 0 discussion

Date: 2026-10-26. Source: workspace owner's answers in the remaining-Stage-0 questionnaire chat.

## Scope and checkpoint

The owner requested 100 simple yes/no questions about unfinished Stage 0 work before implementation. Ask in groups of ten, preserving accepted decisions and distinguishing company evidence from design choices. All 100 questions are answered. The owner accepted all final recommendations on 2026-10-26 and confirmed the provisional answers 21–30. The original request authorizes implementation of the remaining Stage 0 scope. The published team-handoff reservation governs implementation ownership.

Initial reading used application `8c639f4` and workspace `ac5800a`. During discussion the separate complete-case storage increment finished at application `20f7245543705cb45b26c2eda8cce911158a0e70`, with workspace checkpoint `12ac37d4395c063d7e91036e8b6fac3e0d93381b`. Both local working trees were clean when those newer checkpoints were read. The other chat's handoff reports 653 tests, Ruff checks and eleven README examples passing; this chat has not independently rerun them. Durable persistence remains unimplemented.

Already implemented contracts are outside this questionnaire. Read `team_handoff.md` and the current living documents for current implementation status. Existing complete-case storage choices remain in force: latest snapshots, separate revisions, and atomic expected-revision replacement in a future adapter. This discussion does not silently add case history or revise those contracts.

## Accepted answers 1–10

The owner initially answered yes to 1–3 and 5–8, requested an explanation of 4, and left simulator questions 9–10 unsettled. After the explanation, the owner answered "4) yes". The owner subsequently said "let's continue with a simulator" and then "10)yes" to its local web API.

| Question | Accepted choice |
| --- | --- |
| 1 | Include batch input records in Stage 0. Spreadsheet reading stays in Stage 2. Existing maximum-ten, single-merchant, no-batch-ID decisions remain unchanged. |
| 2 | Define delivery-problem information now; handling workflows remain in Stage 4. Exact records/fields are not settled. |
| 3 | Define interfaces for reading company order status and parcel custody now. Real company capabilities remain unverified. |
| 4 | Use a core messaging interface, with a later WhatsApp connector. An interface is code, not a new chat screen, simulator or real delivery implementation. Exact request/results and delivery semantics remain to discuss. |
| 5 | Include loading company settings from a file. Exact scope and failure/update rules remain to discuss. |
| 6 | Implement durable database storage after the separate complete-case storage contract. Database choice, retention and other storage details remain unsettled. |
| 7 | Include saving chat history. This does not settle content, permission, retention, deletion or T001. |
| 8 | Include an audit log for important actions and their times. Exact events/content and retention remain unsettled. |
| 9 | Include a simulator with chosen failures such as timeouts and rejections. The assistant's suggestion to defer a standalone simulator was not accepted; the owner chose to proceed with one. |
| 10 | Include a local web API around reusable simulator logic, so WASEL and the fake company system can run separately. |

Accepted simulator direction: reuse existing interfaces, separate capabilities, keep scenarios separate from implementation, and provide repeatable clean test starts. This is an intended design, not evidence of completed extensibility, production scale or Talabetak compatibility.

## Accepted answers 11–20

Source: after receiving all ten recommendations, the owner replied "agree with all your recommendations". This means yes to 11–19 and no to 20.

| Question | Accepted choice |
| --- | --- |
| 11 | First simulator version covers account lookup, order checks, order creation, and lookup of a submitted order. Later capabilities can be added separately. |
| 12 | Accept connections only from the local computer initially. |
| 13 | Preserve fake orders across simulator restarts to support interrupted-work testing. |
| 14 | Provide a command to reset simulator data to a known starting state. Reset authority/boundaries still need definition. |
| 15 | Tests select specific failures; failures are not random. |
| 16 | Starting test data includes merchant and staff accounts. These are synthetic accounts, not real company identity evidence. |
| 17 | Simulate successful creation followed by loss of the success reply. |
| 18 | Simulate delayed visibility of a created order in lookup. |
| 19 | Support test scenarios with and without duplicate-creation protection. Neither profile establishes Talabetak's guarantees or permits unsafe real retries. |
| 20 | No browser control page in Stage 0. Commands and API calls are sufficient initially. |

## Provisional answers 21–30

Source: the owner replied "yes to all i guess." Record this as provisional yes to each recommendation, with the expressed uncertainty preserved. Refine material details during the remaining discussion; do not represent the entire storage/history increment as settled or ready to implement.

| Question | Provisional choice |
| --- | --- |
| 21 | Start durable storage with SQLite, without a separate database server. |
| 22 | Include database structure upgrades that preserve saved data. |
| 23 | Preserve exact chat messages rather than only an AI summary. |
| 24 | Retain message identifiers and reply links for tracing responses. |
| 25 | Retain only messages related to a WASEL operation; exclude unrelated chat. The selection rule remains to define. |
| 26 | Leave persistence of incomplete order details disabled while T001 is unresolved. This is a proposed guard, not a company answer. Chat-history saving cannot be used to bypass this boundary. |
| 27 | Exclude message bodies and full company-request contents from audit logs; their own stores have separate purposes and policies. |
| 28 | Corrections append audit entries without rewriting earlier entries. Retention/deletion rules are still open. |
| 29 | Include an admin command to delete a chosen conversation's saved messages. Scope, access and effects remain to define. |
| 30 | Define a submission journal preserving the original creation request and send attempts for later restart recovery. Recovery execution remains outside Stage 0. Journal details and storage guarantees are unsettled. |

## Accepted answers 31–40

Source: the owner replied "agreed with all" to the recommendations below. Questions 21–30 retain their previously recorded provisional qualification; this answer refers to 31–40.

| Question | Accepted choice |
| --- | --- |
| 31 | Chat history, audit logs and submission journals have separate retention periods. Exact periods remain open. |
| 32 | Disable saving real customer data until those retention periods are chosen. Synthetic simulator data remains usable. This does not settle T001 or establish company permission. |
| 33 | Deleting a conversation leaves order records intact; order deletion is a separate action. |
| 34 | Conversation deletion leaves audit records until their own retention period ends. |
| 35 | No individual-order deletion admin command in Stage 0 until effects on related records are settled. This does not establish a permanent no-deletion policy. |
| 36 | Admins cannot edit existing audit entries; corrections append new entries. Retention-driven deletion is a different operation. |
| 37 | The future submission workflow must stop before contacting the company if the pre-send submission journal cannot be saved. Stage 0 does not implement that workflow. |
| 38 | Record a separate journal entry for each send attempt belonging to a submission. Exact events/state/evidence remain to define. |
| 39 | Include a command to inspect a submission journal by its submission reference. Access and output details remain to define. |
| 40 | Simulator reset affects only fake company data and leaves WASEL's own saved records untouched. |

## Accepted answers 41–50

Source: the owner replied "agreed with all" to the recommendations below.

| Question | Accepted choice |
| --- | --- |
| 41 | First messaging interface supports plain text only; buttons/templates are deferred. |
| 42 | Include a test connector recording outgoing messages without contacting real people. Its records use synthetic data and remain subject to the unsettled real-data storage boundaries. |
| 43 | No group-chat support in the first version. |
| 44 | Distinguish acceptance for sending from actual delivery. Provider acceptance does not establish delivery. |
| 45 | After an uncertain send, the calling workflow decides whether to send again; the connector does not hide potentially duplicate resends. Exact retry limits and safe transport behavior remain to define. |
| 46 | Define records for later delivery updates now; real delivery-update integration is deferred. |
| 47 | Process a repeated incoming message ID from the same channel only once. Exact identity scope, persistence and Stage 0 versus later execution boundaries remain to define; this does not establish provider identifier guarantees. |
| 48 | Initially allow one active chat operation per account per channel to avoid mixing replies. This is a future workflow rule; no workflow runs in Stage 0. |
| 49 | Scheduled message sending is outside Stage 0. |
| 50 | Switching merchant accounts starts separate conversation context, keeping merchant details separate. |

## Accepted answers 51–60

Source: the owner replied "agreed with all" to the recommendations below. These define intended contracts; they do not establish real company capabilities or execute later workflows.

| Question | Accepted choice |
| --- | --- |
| 51 | Preserve the original company status alongside WASEL's interpretation for traceability. No verified mapping or enum is selected by this answer. |
| 52 | Keep unfamiliar company statuses unknown until their meanings are defined; do not guess a mapping. |
| 53 | Use separate operations for order status and parcel custody, allowing independent outcomes. |
| 54 | Custody can report an unknown holder. |
| 55 | A holder can represent a person or branch location. Exact identifiers/categories remain to define from supported inputs. |
| 56 | Allow distinct holders for different parcels when the company actually provides parcel-level information. Do not invent parcel identifiers or company support. |
| 57 | Distinguish legitimately unavailable custody information from lookup failure. |
| 58 | Keep attributed human statements separate from company-reported observations. The question used "facts reported by company systems"; supplied observations retain sources and are not thereby proven true, current or complete. |
| 59 | Give each delivery problem its own identifier, allowing multiple problems per order. This does not add a second identifier to the existing OrderCaseFile. |
| 60 | A closed delivery-problem record requires closing actor, time and reason. Closure authority and workflow execution remain later work. |

## Accepted answers 61–70

Source: the owner replied "agreed with all" to all ten recommendations.

| Question | Accepted choice |
| --- | --- |
| 61 | Initially require restart for settings-file changes to take effect; do not change active-operation settings in place. |
| 62 | Missing/invalid required settings prevent startup with a clear error. |
| 63 | Reject unknown setting names rather than silently ignoring them. |
| 64 | Require explicit simulator/real connection selection; never silently fall back from real services to simulation. This does not implement or establish a real integration. |
| 65 | Use separate simulator and real-company settings files. One company per deployment remains unchanged. |
| 66 | Keep synthetic branch/route definitions in a separate data file from main settings, to replace test scenarios independently. No real company mapping is established. |
| 67 | Make connection timeouts/retry limits configurable. Real values and supported retries require relevant service evidence; existing retry ownership and no-hidden-creation-repeat decisions remain unchanged. |
| 68 | Operations recipient references belong in deployment settings, not hardcoded core code. No operations delivery workflow is added. |
| 69 | Defer detailed pickup/delay rules until their later stages. This supersedes the proposed Stage 0 addition of unconfirmed 72-hour rules; those rules remain unverified, not enabled live behavior. |
| 70 | Include a command to validate settings without starting the server. |

## Accepted answers 71–80

Source: the owner replied "agreed" to all ten recommendations. Existing maximum-ten, single-merchant, no-batch-ID decisions were explicitly carried forward, not reopened.

| Question | Accepted choice |
| --- | --- |
| 71 | Stage 0 batch input contains complete order drafts only. Collection of missing details remains Stage 2; T001 remains unresolved. |
| 72 | Reject duplicate draft IDs within one batch rather than silently discarding entries. |
| 73 | Preserve supplied entry order. |
| 74 | Reject an empty batch. This does not define cancellation behavior in later intake. |
| 75 | One batch uses one acting account and one source channel, as well as the already accepted single merchant. |
| 76 | Related database changes, such as a journal entry and its audit entry, commit together or not at all. Exact transaction interface/boundaries remain to define; existing complete-case revision checks remain required. |
| 77 | Simulator API errors expose stable error codes and short explanations. |
| 78 | Include a command listing available simulator scenarios. |
| 79 | Missing WASEL database requires explicit setup; normal startup does not silently create an empty database at a possibly wrong path. Simulator lifecycle/reset remains separately configured. |
| 80 | An outdated database schema requires an explicit upgrade command before startup. |

## Accepted answers 81–90

Source: the owner replied "agreed" to all ten recommendations. Duplicate-protection choices explicitly describe synthetic test profiles, not Talabetak guarantees.

| Question | Accepted choice |
| --- | --- |
| 81 | Allow changing fake account permissions while the simulator runs. |
| 82 | Test access removal after context lookup and before creation. No real authentication or authorization enforcement is established. |
| 83 | Allow tests to advance simulated time instead of waiting for real delays. |
| 84 | In the duplicate-protected synthetic profile, reject reuse of one submission reference with changed order details. Exact matching is defined using the supplied request, not inferred real-company rules. |
| 85 | In that profile, identical repeat requests return the same fake order number. |
| 86 | If an unprotected profile creates several matching orders, lookup reports inconclusive rather than selecting an arbitrary number. |
| 87 | Verify concurrent writers cannot silently overwrite the same case; existing revision consistency remains mandatory. |
| 88 | Test running simulator HTTP calls as well as internal code. |
| 89 | Add GitHub checks for application pushes and pull requests. Workflow configuration and actual remote execution are separate verification evidence. |
| 90 | Stage 0 checks use synthetic data and need no real company/WhatsApp/LLM credentials. Real LLM tests remain required for later LLM-powered behavior. |

## Accepted answers 91–100

Source: the owner replied "agreed with all." Question 100 explicitly confirms the earlier provisional yes answers 21–30; those choices are now accepted, with their listed external gaps unchanged.

| Question | Accepted choice |
| --- | --- |
| 91 | Delivery-problem persistence waits for Stage 4; define records in Stage 0. |
| 92 | General company-order search waits for Stage 3; additional Stage 0 read contracts cover status/custody only. |
| 93 | Include duplicate-message ID storage; message handling waits for Stage 2. |
| 94 | Support opening/closing operation records; menus/conversation execution wait for Stage 2. |
| 95 | Store file references only; file contents/uploads and spreadsheet parsing remain Stage 2. |
| 96 | Caller controls database write retries; adapter performs no hidden write retries. |
| 97 | Complete cases have a separate retention setting required before real customer data may be saved; no duration is chosen. |
| 98 | Reset changes simulator order-number namespace so old WASEL references cannot alias newly created fake orders. |
| 99 | Status/custody requests carry acting-account and selected-merchant context; real connector owns current access checks. |
| 100 | Confirm 21–30 as yes, superseding the provisional qualification without closing T001 or choosing retention durations. |

## Implementation contract and completion criteria

Implement the remaining foundation in four verified increments: (1) missing domain/interface contracts and deployment settings; (2) durable SQLite memory, migrations and admin commands; (3) modular synthetic company simulator, loopback HTTP and conforming client; (4) integrated tests/CI and final documentation/dashboard reconciliation. Publish each application/workspace checkpoint separately. No other active product owner remains in the latest handoff.

Inputs are validated complete orders/account snapshots, typed synthetic requests, file-based deployment settings and explicit admin commands. Outputs are immutable matching results, scoped durable records with revisions, append-only audit/journal entries, recorded test messages and explicitly simulated company responses. Invalid configuration fails startup; missing/outdated databases require explicit setup/upgrade. Invalid records, scope mismatch, stale revisions, unavailable/corrupt storage and ambiguous outcomes stay distinct. Related durable changes are transactional, and no write retry, company create retry, recovery trigger or automatic fallback is hidden in an adapter.

Core owns portable records/interfaces; SQLite owns persistence/atomicity; deployment code owns settings/wiring/commands; synthetic company modules own fake account/validation/creation/lookup behavior; HTTP owns transport only. Existing data schemas and accepted contracts remain intact. Use Python-standard-library TOML, SQLite and loopback HTTP rather than adding the proposed YAML/SQLAlchemy/FastAPI dependencies before needed. No company policy is inferred from fake data. SQLite is the initial local persistence implementation, not a verified high-traffic production design.

Completion requires passing existing tests plus meaningful contract, real SQLite restart/concurrency/transaction/migration, simulator restart/reset/permission/fault/time/idempotency and real loopback HTTP checks; package installation/commands, README examples, lint/format and CI execution/configuration must be checked and accurately distinguished. Update all living documents, product README, dashboard source/export and handoff. Runnable Stage 0 mode remains synthetic-only: real retention periods, incomplete-input permission and verified integrations remain missing. No arbitrary live defaults close those gaps.

## Remaining gaps

All 100 questions are answered. The provisional label on 21–30 is historical and superseded by answer 100. Retention durations, T001 and real external contracts remain unresolved; Stage 0 runnable commands use synthetic data only. Implementation checkpoints below supersede the discussion-only baseline. The accepted Stage 0 foundation is implemented and published; final GitHub verification passed on 2026-10-27 (see the resolved publication checkpoint below). Stages 1–4 workflows, real company/API/WhatsApp integrations and live LLM reasoning are not implemented or verified by a simulator. T001 and external company questions remain open.

## Implemented checkpoint 1 — 2026-10-26

Missing domain/port contracts and strict TOML startup settings implemented; synthetic resources supplied. 670 tests, Ruff lint/formatting pass. Dashboard 18/52. No durable memory or simulator executes yet; no real integrations or Stage 1–4 workflows are claimed. Reservation published as workspace `627beb7`.

## Implemented checkpoint 2 — 2026-10-26

Synthetic durable SQLite case/operation/audit/journal persistence, migrations and admin commands implemented. 682 tests and Ruff checks pass; dashboard 22/55. No actual dispatch/recovery, company simulation or live integration executes yet.

## Implemented checkpoint 3 — 2026-10-26

Modular synthetic company, local HTTP/client, chosen failures, permissions/clock controls and isolated reset implemented. 708 tests and Ruff checks pass; dashboard 23/55. No real integration or Stage 1–4 executor; CI/final package verification next.

## Historical local final checkpoint — 2026-10-26; blocker resolved below

Application `f800d39` adds automatic CI configuration, package seam/README checks and explicit storage-writer audit attribution (`storage:unattributed` if no caller identity is supplied). All 710 tests and eleven README examples pass; lint/format, offline locked clean install, sdist/wheel build and tests against the installed wheel pass. No dependency or lock change was needed.

GitHub rejected its push: the current OAuth credential lacks `workflow` scope for `.github/workflows/checks.yml`. The private repository remains at `fddda60`; the connected GitHub tool cannot access it (404). No remote CI run is claimed. All other Stage 0 implementation is locally checked; retain the active reservation until this publication/run gate is resolved. Current dashboard is 23/56 with CI white. Root documentation updates describe both checkpoints explicitly. T001, real retention and company/LLM evidence gaps remain unchanged.

## Final shared checkpoint — 2026-10-27

The owner refreshed GitHub CLI access and replied “done”. Application `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f` was pushed normally. [GitHub run 40409657037](https://github.com/haf330/WASEL/actions/runs/40409657037) passed on both Python 3.12 and 3.13: 710 tests, eleven README examples, lint/format and sdist/wheel build in each job. The earlier workflow-permission blocker is resolved.

Accepted Stage 0 scope is complete. The paired workspace checkpoint updates the three living documents, handoff and dashboard to 24/56 and closes the reservation. Source/export consistency, script syntax, graph inventory/references and all node selections are checked structurally at 360/736/1024 widths; no visual browser QA is claimed. Read the actual paired workspace SHA from Git. Real retention/T001, company contracts and live integrations/LLM workflows remain open; simulator results establish no company facts.
