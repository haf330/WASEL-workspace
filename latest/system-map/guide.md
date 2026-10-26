# WASEL system connection map

Verified application baseline: `51a9afb9ed18c7e7c10e5cf6173972de1f86f6e7`, 2026-10-26. The session started from workspace `b980d80`; the geographic discussion update in `0a5ca8c` was also reviewed and is reflected in the future-components section. Neither workspace update implements product behavior.

The application currently implements data contracts and four asynchronous port declarations. It does not yet execute intake, geographic reasoning, authentication, company API calls, persistence, retries, or recovery. A **contract** defines accepted inputs, outputs and consistency rules. A **port** defines an operation a future adapter must provide. An **adapter** connects that operation to an external system. There is no production adapter in this checkout.

Start with **Order & case** for the case's four nested record types. **Company boundary** shows each of the four request → interface → result contracts. Select a node to inspect it. Fields, functions, connections, rules and exact source expand below the diagram. **Every definition** retains the full object, enum, function and alias inventory. The intended runtime flow is a separate collapsed section, explicitly unimplemented. Arrows describe stored fields or signature dependencies, not network execution. Function links distinguish statically resolved calls from callbacks run by Pydantic, the validation library.

The map covers all production Python declarations, including private helpers, repeated module-local base classes, and inline timestamp factories. Third-party implementations are outside this inventory. Test functions are an evidence index, not production operations. The interactive view includes exact source; this reference provides the full searchable text inventory. Definitions and fingerprints can be checked against the pinned application commit.

## Intended end-to-end connections

All workflow arrows below are future behavior. Their record types and four port signatures already exist. The exact stage order may be revised; shared checks and geography can depend on one another.

```mermaid
flowchart TD
  WA["WhatsApp entry — future integration"] --> AC["Trusted code → AccountContextPort.resolve_account_context"]
  AC --> COLLECT["Future intake: collect until explicit completion"]
  COLLECT --> D["CanonicalOrderDraft — implemented complete snapshot"]
  D --> CHECKS["Future WASEL checks + geographic reasoning"]
  CHECKS --> G["GeoResolution — implemented result contract"]
  CHECKS --> V["CompanyOrderValidationPort.validate_order — interface only"]
  V --> VR["CompanyOrderValidationResult: match request + inspect blocks_submission"]
  VR --> SUMMARY["Future full summary and authorized confirmation"]
  SUMMARY --> CONF["OrderConfirmation — implemented evidence/content record"]
  CONF --> CR["CompanyOrderCreationRequest — exact confirmed inputs"]
  CR --> CP["CompanyOrderCreationPort.create_order — interface only"]
  CP --> RESULT["CompanyOrderCreationResult: match original request"]
  RESULT --> ACCEPT["accepted + official number → future validated case replacement"]
  RESULT --> REJECT["invalid_input rejection → future correction/check/summary/confirmation loop"]
  RESULT --> DENY["access denial or unclassified refusal → future distinct handling"]
  RESULT --> FAIL["definite technical noncreation → future safe recovery policy"]
  RESULT --> UNKNOWN["unknown, or interrupted unfinished submission that may have reached company"]
  UNKNOWN --> LQ["CompanyOrderLookupRequest: saved creation request + lookup context"]
  LQ --> LP["CompanyOrderLookupPort.lookup_order — interface only"]
  LP --> LR["CompanyOrderLookupResult — separate evidence report"]
  LR --> FOUND["found → future case linkage with official number"]
  LR --> NC["not_created → requires definitive evidence; does not authorize retry"]
  LR --> OTHER["inconclusive / denied / unavailable / invalid → outcome remains unresolved"]
  WEB["Company website/backend — future trusted handoff"] --> WC["Company checks + shared WASEL checks/geography"]
  WC --> OWN["Company-owned website confirmation and creation"]
  OWN --> LINK["Future supported callback/linkage → OrderCaseFile"]
```

Website creation does not call the WASEL creation port again. This lookup contract concerns WASEL submissions; it does not cover a website order with no WASEL submission history. The website outcome-linking mechanism remains unverified.

## Current object relationships

```mermaid
flowchart LR
  CASE["OrderCaseFile"] -->|order| ORDER["CanonicalOrderDraft"]
  CASE -->|optional current geography| GEO["GeoResolution"]
  CASE -->|optional confirmation| CONF["OrderConfirmation"]
  CASE -->|optional submission| SUB["OrderSubmission"]
  SUB -->|frozen submitted_order| ORDER
  SUB -->|optional submitted_geo_resolution| GEO
  VQ["CompanyOrderValidationRequest"] --> ORDER
  VQ --> CONTEXT["AccountContext"]
  VQ --> GEO
  CQ["CompanyOrderCreationRequest"] --> ORDER
  CQ --> CONTEXT
  CQ --> CONF
  CQ --> GEO
  CR["CompanyOrderCreationResult"] --> SUB
  CR --> ISSUE["CompanyValidationIssue"]
  VRES["CompanyOrderValidationResult"] --> ISSUE
  VRES --> UNAVAILABLE["UnavailableCompanyCheck"]
  LQ["CompanyOrderLookupRequest"] -->|original exact request| CQ
  LQ -->|lookup-operation context| CONTEXT
  CONTEXT --> DEFAULTS["AccountOrderDefaults"]
  AR["AccountContextResult"] --> CONTEXT
  AR --> CHOICE["MerchantChoice"]
```

`CompanyOrderValidationResult` and `CompanyOrderLookupResult` are not fields on `OrderCaseFile`. Creation does not take a validation report. The future workflow must check report matching and gating before calling creation. No object implicitly saves another object or changes a case.

## Identities and snapshots

| Value | Role | Important limit |
| --- | --- | --- |
| `draft_id` | Logical WASEL order; case derives it from its order | Not an official company number |
| `submission_reference` | One exact confirmed WASEL creation request | UUID alone does not prevent duplicates |
| `company_order_number` | Official number supplied after company creation | Its external truth needs verified company evidence |
| actor ID | Person/account acting in the operation | Different namespace from merchant ID |
| merchant ID | Owning/selected merchant | A supplied ID is not permission |
| current case geography | Current conclusion beside the current order | Can change independently of the saved submission |
| submitted order/geography/context | Frozen core inputs for the creation request | Adapter still needs exact translated company parameters |
| original creation account context | Context recorded for creation | Later lookup must not overwrite it |
| lookup account context | Context for the lookup operation | Must use the same merchant; company decides current access |

## Fingerprints and invalidation

A fingerprint is a SHA-256 content digest. The encodings are versioned and preserve exact stored decimal strings. They detect changed inputs, not truth, authorization or company idempotency.

| Helper | Included | Excluded / limits |
| --- | --- | --- |
| `GeoResolution.fingerprint_for(order, country_code=...)` | Original address, clarified address, stored map URL, explicit country context | Draft UUID is checked separately by `matches_order`; no business details, mapping freshness or geographic truth |
| `OrderConfirmation.fingerprint_for(order)` | Draft UUID, merchant ID, customer/phone/address/map/price/currency/parcel/preferences allowlist | Timestamps, source metadata, creator/entry metadata, geography |
| Validation request `.fingerprint()` | Entire exact validation request, including metadata and account/geo snapshots | Does not establish completed coverage or rule freshness |
| Creation request `.fingerprint()` | Entire exact creation request, including confirmation, account, reference and geography | Does not establish dispatch, creation or duplicate prevention |
| Lookup request `.fingerprint()` | Entire original creation request plus lookup-operation account context | Does not establish company correlation or definitive noncreation |

Creation result matching also compares reference, exact submitted order/geography JSON, country context and recording time at or after confirmation. Lookup result matching also compares reference and time at or after confirmation and lookup-context check time. These helpers return booleans; a future caller must use them. Matching is not automatically performed on an unrelated request by result construction.

## Validation and failure behavior

Pydantic runs field validators, annotation callbacks, and then model validators during validated construction. Invalid data raises `ValidationError`, which contains field/model errors. Matching helpers return `True` or `False` for valid typed inputs; invalid country context supplied to geographic hashing can itself raise a validation error. Frozen records reject attribute assignment. Use validated replacement construction for edits; `model_copy(update=...)` does not validate updates.

Common records forbid extra fields, are frozen, and validate defaults. Domain records perform no external side effects. Timestamp factories create local UTC defaults. `phonenumbers` checks numbering metadata, not phone ownership or reachability. Positive price needs USD/LBP currency. Zero price may omit currency. Fractional price/weight uses strings or Decimal; floats and bools are rejected.

| Contract | Consistency rule |
| --- | --- |
| Geography | Resolved requires locality/branch/route and no reasons. Unresolved/failed require reasons. Failed needs a technical reason; technical-only uncertainty is failed. Missing/unresolved/failed geography requires future operations review but does not block the order contract. |
| Account | Ready contains context only. Selection contains at least two unique merchant IDs. Four failure categories require a reason and no context/choices. Defaults and their source appear together. |
| Company validation | Completed means checks ran, not passed. Incomplete requires unavailable checks. Errors, required unavailable checks and whole-operation failures block. Warnings and optional unavailable checks alone do not. Denial exposes no findings. |
| Confirmation/case | Confirmation binds approved business details. Attempted WASEL submission needs matching confirmation and ordered timestamps. Accepted submission needs official number; other attempted outcomes forbid it. Website cases can have a number without WASEL submission history. |
| Creation | Returns accepted/rejected/failed/unknown, never pending/not_attempted. Accepted requires number. Invalid-input refusal needs error issues. Denial/unclassified refusal carries no input findings. Failed is definite technical noncreation; unknown cannot establish creation. |
| Lookup | Found requires number and no reason. All other statuses require reason and forbid number. `not_created` needs definitive external evidence, which this model cannot verify. Empty search alone is insufficient. No result automatically authorizes retry. |

## Future components and unresolved connections

These names come from the proposed architecture/layout/plan, not executable declarations. Do not treat them as implemented APIs. Stack and module boundaries remain revisable. The installed production dependencies are Pydantic and phonenumbers; FastAPI, LangGraph, SQLAlchemy, HTTPX, PostgreSQL and Redis are proposed, not implemented runtime dependencies here.

| Future area | Proposed names/connections | Ownership and gap |
| --- | --- | --- |
| API/channel entry | `api/main.py`, `POST /api/v1/orders/validate`, `routes_validation.py`, `routes_simulator.py`; `whatsapp_cloud.py`, `portal_chat.py`; canonical inbound messages/events | Trusted handoff, routes, messaging, simulator and authentication absent; T002/T005 |
| Intake orchestration | `supervisor.py`, `intake_geo_graph.py`; `parse_input`, `run_checks`, `challenge_user_hitl`, `request_final_confirmation`, `commit_order`; `validate_order_draft`, `commit_confirmed_order` | Explicit completion, correction/full summary/confirmation/automatic submission accepted as future behavior; no graph/tool exists |
| Geographic reasoning | `analyze_and_resolve_address`, `geo_tools.py`, `search_lebanese_landmark`, `check_zone_coverage`, `detect_ambiguity`; proposed `GeoProviderPort`, `search_landmark`, `resolve_locality_to_zone`; `google_places.py`, gazetteer | Accepted future operation returns existing GeoResolution, takes a company-area snapshot, and may request replaceable external evidence. Snapshot/provider contracts, model and tool interfaces remain unsettled; T006 |
| Company integration/policy | `company_config.py`, Talabetak `config.yaml`, `api_client.py`, `mapper.py`, `webhooks.py`; proposed `LogisticsSystemPort`, `PolicyPort`, `validate_fields`, `get_sla_rules`, `get_zone_map` | One company per deployment. Company owns current authorization and merchant restrictions. Actual endpoint/rule/mapping support unverified |
| Messaging | Proposed `MessagingPort`, `send_text`, `send_confirmation_card`, `ask_question` | No concrete interface or delivery. Final intake summary is accepted as an ordinary readable message; names in the older target tree are proposals |
| Persistence | `memory/repository.py`, `checkpointer.py`; `ConversationThread`, `AuditLog`, lifecycle timeline, active conversation pauses | OrderCaseFile exists only as a data record. No DB/repository/history/checkpointer. T001 incomplete-input retention remains open |
| Events | `domain/events.py`; `InboundEvent`, `OrderSubmitted`, `CancelRejectedEvent`, `SLABreachEvent` | Proposed records/triggers; company events and status mappings unverified |
| Pickup | `pickup_graph.py`, `pickup_tools.py`; `get_merchant_confirmed_orders_today`, `notify_pickup_coordinator`; merchant pickup request → order grouping → branch/CS notification | Entire execution absent; no verified query/notification API; pickup grouping differs from intake batch |
| Exceptions | `exception_mediator_graph.py`, `exception_tools.py`; `load_case_and_custody`, `interview_merchant`, `interview_last_holder`, `synthesize_solution_and_report`; `get_last_holder`, `query_last_holder`, `record_party_statement`, `send_branch_report` | Proposed rejected-cancel/delay flow: load case/custody → statements → branch report → human decision. Company custody/status/event support and 72-hour rule unverified |
| Batch intake | At most ten individual orders for one merchant; text/CSV/spreadsheet; selected/collective confirmation, per-order edits and partial success | Future workflow only; no persisted batch object/ID |
| Receipt/amendment | Order price excludes delivery fee; fee added at receipt printing; later existing-order edits use authorized update flow | Rate/rounding/printing ownership and update endpoints unverified; T003/T004 |
| Recovery | Unknown creation or interrupted unfinished attempt → specific-request lookup → evidence-based next step | Workflow owns creation/lookup repeats; account/validation adapters own brief bounded safe retries. No retry execution, limits, waits or settled fallback. T007 correlation/finality/idempotency open |

Completion criteria for this map: every production declaration and field is represented; every port has its exact input/output; current relationships and proposed flows are separate; source locations and failure checks are available; no live integration is inferred from a type, fingerprint or synthetic test. Product scope and the existing progress count remain unchanged at 8/44.

## Regeneration

From the workspace root:

```sh
python3 latest/system-map/generate.py
```

This reads production source and tests without importing or changing the application. It regenerates `inventory.json`, the inline `wasel-system-map.html`, and `reference.md` from `template.html` and this guide. It records the current application commit and hashes each source file. Review `guide.md` and curated explanations after behavior changes; static extraction does not interpret business intent or prove correctness. Render the fragment with the visualize skill's `scripts/render.py` when a standalone preview is needed. The wrapper is environment tooling, not an application dependency. The map is a maintained snapshot, not a live monitor.
