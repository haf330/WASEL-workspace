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


## Complete source inventory

Application commit: `51a9afb9ed18c7e7c10e5cf6173972de1f86f6e7`. Generated from 15 production Python files.

This inventory includes every locally declared class, method, function, inline lambda factory, model field, enum member, and module-level assignment. It excludes third-party internals and test helpers from the production map. Test files and test names are listed separately. Type edges describe stored fields or signatures, not network calls. Direct-call edges are statically resolved references, not a trace of execution. Pydantic invokes validators and annotation callbacks during validated construction.


### wasel_core.__init__

Source: `WASEL/src/wasel_core/__init__.py`. SHA-256: `9a8a7de61dcdd14a1f738cf27d1738364e1550bedf155afcfc5a9f9504f3671a`.

Company-independent logistics operations.


### wasel_core.domain.__init__

Source: `WASEL/src/wasel_core/domain/__init__.py`. SHA-256: `9b26a9f4783f1e756e416ce750ea6956e21e56c25eff4a7f5e798e0986e757a5`.

Domain data contracts.


#### Module value `__all__`

`WASEL/src/wasel_core/domain/__init__.py:33`

```python
__all__ = [
    "AccountContext",
    "AccountContextRequest",
    "AccountContextResult",
    "AccountContextStatus",
    "AccountOrderDefaults",
    "CanonicalOrderDraft",
    "CompanyOrderCreationRequest",
    "CompanyOrderCreationResult",
    "CompanyOrderLookupRequest",
    "CompanyOrderLookupResult",
    "CompanyOrderLookupStatus",
    "CompanyOrderRejectionKind",
    "CompanyOrderValidationRequest",
    "CompanyOrderValidationResult",
    "CompanyValidationIssue",
    "CompanyValidationSeverity",
    "CompanyValidationStatus",
    "DefaultSource",
    "GeoResolution",
    "GeoResolutionReason",
    "GeoResolutionStatus",
    "MerchantChoice",
    "OrderCaseFile",
    "OrderConfirmation",
    "OrderSubmission",
    "SubmissionStatus",
    "UnavailableCompanyCheck",
]
```


### wasel_core.domain.accounts

Source: `WASEL/src/wasel_core/domain/accounts.py`. SHA-256: `d363389f3fb9e3268e6da01c58dbfe4c278f26f5c3c7d102f4e56bec18a10387`.

Account-context records; constructing them performs no identity or access check.

```mermaid
flowchart LR
  n0["AccountContext"]
  n1["AccountContextRequest"]
  n2["AccountContextResult"]
  n3["AccountOrderDefaults"]
  n4["MerchantChoice"]
  n5["_Record"]
  n6["AccountContextStatus"]
  n7["Currency"]
  n8["DefaultSource"]
  n9["EntryMode"]
  n10["SourceChannel"]
  n1 -->|"source_channel"| n10
  n1 -->|"inherits"| n5
  n3 -->|"currency"| n7
  n3 -->|"currency_source"| n8
  n3 -->|"phone_region_source"| n8
  n3 -->|"delivery_country_source"| n8
  n3 -->|"inherits"| n5
  n4 -->|"inherits"| n5
  n0 -->|"entry_mode"| n9
  n0 -->|"defaults"| n3
  n0 -->|"inherits"| n5
  n2 -->|"status"| n6
  n2 -->|"context"| n0
  n2 -->|"merchants"| n4
  n2 -->|"inherits"| n5
```


#### _Record — base

`WASEL/src/wasel_core/domain/accounts.py:36`

Module-local base record: frozen, unknown fields forbidden, defaults validated. Repeated names are separate classes.

- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### AccountContextRequest — record

`WASEL/src/wasel_core/domain/accounts.py:40`

Trusted channel actor reference and optional selected merchant. Website/warehouse require merchant selection.

Reference from a trusted channel integration, never credentials/model output.

actor_reference identifies a sender or company-authenticated account in the
source channel's namespace. Its mapping belongs to the company integration.
Website/warehouse callers supply their company-selected merchant; WhatsApp
may omit it until selection. Supplying an ID does not establish permission.

| Field | Type | Default |
| --- | --- | --- |
| `actor_reference` | `_Text` | `REQUIRED (even if nullable)` |
| `source_channel` | `SourceChannel` | `REQUIRED (even if nullable)` |
| `merchant_id` | `_Text \| None` | `None` |

#### AccountOrderDefaults — record

`WASEL/src/wasel_core/domain/accounts.py:60`

Optional currency, phone region and delivery country, each paired with its merchant/company source.

Resolved settings with provenance; None means genuinely absent/unknown.

The adapter prefers merchant settings, then deployment configuration, and
records the source of each supplied value. Invalid settings or failed
retrieval must produce a failure, never an empty successful defaults record.
No currency or country fallback is hardcoded here. Explicit order input
takes precedence over defaults in the later intake workflow.

| Field | Type | Default |
| --- | --- | --- |
| `currency` | `Currency \| None` | `None` |
| `currency_source` | `DefaultSource \| None` | `None` |
| `phone_region` | `CountryCode \| None` | `None` |
| `phone_region_source` | `DefaultSource \| None` | `None` |
| `delivery_country` | `CountryCode \| None` | `None` |
| `delivery_country_source` | `DefaultSource \| None` | `None` |

#### MerchantChoice — record

`WASEL/src/wasel_core/domain/accounts.py:92`

One company-supplied authorized merchant option. Unique IDs matter; names may repeat.

An authorized choice supplied by the company; final menu layout is future work.

| Field | Type | Default |
| --- | --- | --- |
| `merchant_id` | `_Text` | `REQUIRED (even if nullable)` |
| `display_name` | `_Text` | `REQUIRED (even if nullable)` |

#### AccountContext — record

`WASEL/src/wasel_core/domain/accounts.py:99`

Operation-start actor, merchant, entry mode, defaults and check time. Company actions must enforce current authority.

Immutable operation-start snapshot supplied by a trusted integration.

Staff keep their own actor identity and use the selected merchant's defaults.
checked_at is the actual time context was established, not a validity expiry
or proof of access. The company action must still enforce current authority.
delivery_country checks syntax only; company coverage remains company-owned.

| Field | Type | Default |
| --- | --- | --- |
| `actor_id` | `_Text` | `REQUIRED (even if nullable)` |
| `merchant_id` | `_Text` | `REQUIRED (even if nullable)` |
| `merchant_name` | `_Text` | `REQUIRED (even if nullable)` |
| `entry_mode` | `EntryMode` | `REQUIRED (even if nullable)` |
| `defaults` | `AccountOrderDefaults` | `REQUIRED (even if nullable)` |
| `checked_at` | `AwareDatetime` | `REQUIRED (even if nullable)` |

#### AccountContextResult — record

`WASEL/src/wasel_core/domain/accounts.py:121`

Ready context, at least two merchant choices, or a distinct failure with a safe reason.

Ready context, merchant choices, or a failure with a safe explanation.

Failure reasons must be safe for workflow use: no raw company responses or
credentials. Validation checks shape, not whether text is secret-free or
company facts are true. Unrecognized WhatsApp senders receive no agent reply;
this record does not itself send messages or implement that workflow.

| Field | Type | Default |
| --- | --- | --- |
| `status` | `AccountContextStatus` | `REQUIRED (even if nullable)` |
| `context` | `AccountContext \| None` | `None` |
| `merchants` | `tuple[MerchantChoice, ...]` | `()` |
| `reason` | `_Text \| None` | `None` |

#### _not_blank — helper

`WASEL/src/wasel_core/domain/accounts.py:27`

```python
def _not_blank(value: str) -> str
```

Reusable annotation callback: reject whitespace-only text.

Static call expressions: `ValueError`, `value.strip`.

Explicit raised messages: `"text must not be blank"`.


#### AccountContextRequest.require_website_selection — validator

`WASEL/src/wasel_core/domain/accounts.py:54`

```python
@model_validator(mode='after')
def require_website_selection(self) -> Self
```

Require merchant_id for portal and warehouse requests. WhatsApp may omit it.

Static call expressions: `ValueError`, `model_validator`.

Explicit raised messages: `"website/warehouse context requires the company-selected merchant"`.


#### AccountOrderDefaults.require_supported_phone_region — validator

`WASEL/src/wasel_core/domain/accounts.py:79`

```python
@field_validator('phone_region')
@classmethod
def require_supported_phone_region(cls, value: str | None) -> str | None
```

Require supplied phone region to exist in phonenumbers metadata.

Static call expressions: `ValueError`, `field_validator`.

Explicit raised messages: `"phone_region must be supported by phone numbering metadata"`.


#### AccountOrderDefaults.require_default_sources — validator

`WASEL/src/wasel_core/domain/accounts.py:85`

```python
@model_validator(mode='after')
def require_default_sources(self) -> Self
```

Require each supplied default and its provenance to appear together.

Static call expressions: `ValueError`, `getattr`, `model_validator`.

Explicit raised messages: `f"{name} and {name}_source must be supplied together"`.


#### AccountContext.normalize_timestamp — validator

`WASEL/src/wasel_core/domain/accounts.py:117`

```python
@field_validator('checked_at')
@classmethod
def normalize_timestamp(cls, value: datetime) -> datetime
```

Convert the timezone-aware datetime to UTC. AwareDatetime rejects a missing timezone.

Static call expressions: `field_validator`, `value.astimezone`.


#### AccountContextResult.check_result — validator

`WASEL/src/wasel_core/domain/accounts.py:136`

```python
@model_validator(mode='after')
def check_result(self) -> Self
```

Enforce exclusive ready/selection/failure shapes and unique IDs for at least two choices.

Static call expressions: `ValueError`, `len`, `model_validator`, `set`.

Explicit raised messages: `"failure requires a reason and no context or merchant choices"`; `"merchant choices must have unique identifiers"`; `"merchant selection requires at least two choices only"`; `"ready requires context only"`.


#### Module value `_Text`

`WASEL/src/wasel_core/domain/accounts.py:33`

```python
_Text = Annotated[str, Field(min_length=1), AfterValidator(_not_blank)]
```


### wasel_core.domain.cases

Source: `WASEL/src/wasel_core/domain/cases.py`. SHA-256: `d0a0f94d166406786714a5ef5a197294e5e42d756d9ec7be9e6fc7632bbbd9b6`.

Immutable order case records; no persistence, authorization, or API calls.

```mermaid
flowchart LR
  n0["OrderCaseFile"]
  n1["OrderConfirmation"]
  n2["OrderSubmission"]
  n3["SubmissionStatus"]
  n4["GeoResolution"]
  n5["CanonicalOrderDraft"]
  n2 -->|"status"| n3
  n2 -->|"submitted_order"| n5
  n2 -->|"submitted_geo_resolution"| n4
  n0 -->|"order"| n5
  n0 -->|"geo_resolution"| n4
  n0 -->|"confirmation"| n1
  n0 -->|"submission"| n2
```


#### OrderConfirmation — record

`WASEL/src/wasel_core/domain/cases.py:58`

Records who approved which business details, when, and the evidence reference. Does not authenticate that actor.

Evidence that an actor approved specific business content.

Actor identity and evidence are supplied by a trusted caller. Matching a
fingerprint does not authenticate an actor or establish merchant ownership.

| Field | Type | Default |
| --- | --- | --- |
| `confirmed_by` | `_Text` | `REQUIRED (even if nullable)` |
| `confirmed_at` | `_Timestamp` | `REQUIRED (even if nullable)` |
| `order_fingerprint` | `_Fingerprint` | `REQUIRED (even if nullable)` |
| `evidence_reference` | `_Text` | `REQUIRED (even if nullable)` |
- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### OrderSubmission — record

`WASEL/src/wasel_core/domain/cases.py:93`

Frozen core inputs and the reported state of one WASEL creation request. Distinct from the logical order.

Current state of one WASEL-initiated creation request.

A reference identifies this request, not a new order or each network retry.
Submitted snapshots preserve core inputs independently of later conclusions.
Future adapters must also preserve the exact translated company parameters;
this record deliberately excludes credentials and raw company payloads.

| Field | Type | Default |
| --- | --- | --- |
| `status` | `SubmissionStatus` | `SubmissionStatus.NOT_ATTEMPTED` |
| `submission_reference` | `UUID \| None` | `None` |
| `submitted_order` | `CanonicalOrderDraft \| None` | `None` |
| `submitted_geo_resolution` | `GeoResolution \| None` | `None` |
| `country_context` | `CountryCode \| None` | `None` |
| `recorded_at` | `_Timestamp \| None` | `None` |
| `reason` | `_Text \| None` | `None` |
- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### OrderCaseFile — record

`WASEL/src/wasel_core/domain/cases.py:151`

Current complete order, current geography, optional confirmation/submission, and official company number. No persistence.

One immutable case for a complete order, regardless of entry channel.

The draft UUID is the case identity; no separate case ID is generated.
Company-owned creation can supply an official number without inventing
WASEL confirmation or submission history. No result means not evaluated;
missing/uncertain geography needs future operations review, not a block.

Validators check one snapshot, not transition history, authenticated roles,
company rules, retry safety, or whether an external event actually occurred.

| Field | Type | Default |
| --- | --- | --- |
| `order` | `CanonicalOrderDraft` | `REQUIRED (even if nullable)` |
| `country_context` | `CountryCode \| None` | `REQUIRED (even if nullable)` |
| `geo_resolution` | `GeoResolution \| None` | `None` |
| `confirmation` | `OrderConfirmation \| None` | `None` |
| `submission` | `OrderSubmission \| None` | `None` |
| `company_order_number` | `_Text \| None` | `None` |
| `created_at` | `_Timestamp` | `Field(default_factory=lambda: datetime.now(UTC))` |
| `updated_at` | `_Timestamp` | `Field(default_factory=lambda: datetime.now(UTC))` |
- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### _not_blank — helper

`WASEL/src/wasel_core/domain/cases.py:23`

```python
def _not_blank(value: str) -> str
```

Reusable annotation callback: reject whitespace-only text.

Static call expressions: `ValueError`, `value.strip`.

Explicit raised messages: `"text must not be blank"`.


#### _utc — helper

`WASEL/src/wasel_core/domain/cases.py:29`

```python
def _utc(value: datetime) -> datetime
```

Reusable annotation callback: normalize a timezone-aware datetime to UTC.

Static call expressions: `value.astimezone`.


#### OrderConfirmation.fingerprint_for — helper

`WASEL/src/wasel_core/domain/cases.py:73`

```python
@staticmethod
def fingerprint_for(order: CanonicalOrderDraft) -> str
```

Bind exact business details to this draft and owning merchant.

Static call expressions: `encoded.encode`, `hashlib.sha256`, `hashlib.sha256(encoded.encode('utf-8')).hexdigest`, `json.dumps`, `order.model_dump`, `str`.


#### OrderConfirmation.matches_order — helper

`WASEL/src/wasel_core/domain/cases.py:89`

```python
def matches_order(self, order: CanonicalOrderDraft) -> bool
```

See exact implementation and validation errors below.

Static call expressions: `self.fingerprint_for`.


#### OrderSubmission.check_submission — validator

`WASEL/src/wasel_core/domain/cases.py:113`

```python
@model_validator(mode='after')
def check_submission(self) -> Self
```

Enforce empty not_attempted shape; attempted reference/order/time; outcome reasons; submitted geography matching.

Static call expressions: `ValueError`, `any`, `model_validator`, `self.submitted_geo_resolution.matches_order`.

Explicit raised messages: `"attempted submission requires reference, submitted_order, recorded_at"`; `"not_attempted cannot contain a submission reference or details"`; `"only rejected, failed, or unknown can contain a reason"`; `"rejected and failed require a reason"`; `"submitted geography must match submitted order and country context"`.


#### OrderCaseFile.<lambda@171> — factory

`WASEL/src/wasel_core/domain/cases.py:171`

```python
lambda: datetime.now(UTC)
```

Generate a local UTC default timestamp.

Static call expressions: `datetime.now`.


#### OrderCaseFile.<lambda@172> — factory

`WASEL/src/wasel_core/domain/cases.py:172`

```python
lambda: datetime.now(UTC)
```

Generate a local UTC default timestamp.

Static call expressions: `datetime.now`.


#### OrderCaseFile.draft_id — property

`WASEL/src/wasel_core/domain/cases.py:175`

```python
@property
def draft_id(self) -> UUID
```

Return the nested order UUID. No second case identifier is stored.


#### OrderCaseFile.needs_operations_review — property

`WASEL/src/wasel_core/domain/cases.py:179`

```python
@property
def needs_operations_review(self) -> bool
```

Return true for unresolved/failed geography; the case also returns true when current geography is absent. This flag sends no notification.


#### OrderCaseFile.submission_status — property

`WASEL/src/wasel_core/domain/cases.py:183`

```python
@property
def submission_status(self) -> SubmissionStatus
```

Return nested submission status, or not_attempted by WASEL when submission is absent.


#### OrderCaseFile.check_case — validator

`WASEL/src/wasel_core/domain/cases.py:187`

```python
@model_validator(mode='after')
def check_case(self) -> Self
```

Check current geography/confirmation, attempted submission approval, event ordering and accepted official-number consistency.

Static call expressions: `ValueError`, `model_validator`, `self.confirmation.matches_order`, `self.geo_resolution.matches_order`.

Explicit raised messages: `"WASEL submission requires confirmation"`; `"accepted submission requires company_order_number"`; `"company order number requires accepted WASEL submission"`; `"confirmation must match current order business details"`; `"confirmation time cannot follow case updated_at"`; `"geography must match order and country context"`; `"submission time cannot follow case updated_at"`; `"submission time cannot precede confirmation"`; `"submitted order must match the confirmed order"`; `"updated_at cannot precede created_at"`.


#### Module value `_Text`

`WASEL/src/wasel_core/domain/cases.py:33`

```python
_Text = Annotated[str, Field(min_length=1), AfterValidator(_not_blank)]
```


#### Module value `_Timestamp`

`WASEL/src/wasel_core/domain/cases.py:34`

```python
_Timestamp = Annotated[AwareDatetime, AfterValidator(_utc)]
```


#### Module value `_Fingerprint`

`WASEL/src/wasel_core/domain/cases.py:35`

```python
_Fingerprint = Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]
```


#### Module value `_business_fields`

`WASEL/src/wasel_core/domain/cases.py:38`

```python
_business_fields = frozenset(
    {
        "customer_name",
        "customer_phone",
        "alternative_phone",
        "original_address",
        "clarified_address",
        "map_link",
        "order_price",
        "currency",
        "parcel_count",
        "parcel_description",
        "weight_kg",
        "fragile",
        "preferred_delivery_date",
        "preferred_time_window",
    }
)
```


### wasel_core.domain.creation

Source: `WASEL/src/wasel_core/domain/creation.py`. SHA-256: `5867fec144b57130f0dff7969bcde90895cfc830e6ae496d8f2f495afb9fd58d`.

Confirmed company-creation contracts; no creation or recovery executes here.

```mermaid
flowchart LR
  n0["AccountContext"]
  n1["OrderConfirmation"]
  n2["OrderSubmission"]
  n3["CompanyOrderCreationRequest"]
  n4["CompanyOrderCreationResult"]
  n5["_Record"]
  n6["CompanyOrderRejectionKind"]
  n7["GeoResolution"]
  n8["CanonicalOrderDraft"]
  n9["CompanyValidationIssue"]
  n3 -->|"order"| n8
  n3 -->|"account_context"| n0
  n3 -->|"confirmation"| n1
  n3 -->|"geo_resolution"| n7
  n3 -->|"inherits"| n5
  n4 -->|"submission"| n2
  n4 -->|"rejection_kind"| n6
  n4 -->|"issues"| n9
  n4 -->|"inherits"| n5
```


#### _Record — base

`WASEL/src/wasel_core/domain/creation.py:32`

Module-local base record: frozen, unknown fields forbidden, defaults validated. Repeated names are separate classes.

- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### CompanyOrderCreationRequest — record

`WASEL/src/wasel_core/domain/creation.py:36`

Exact confirmed creation inputs and a supplied submission UUID. Prior validation report is deliberately absent.

Exact confirmed inputs from trusted workflow code, never credentials.

The workflow enforces completed checks; no prior validation report is an
input. Consistency does not prove identity, permission, or confirmation.
Keep this snapshot and its reference unchanged for verified safe retries.
Adapters must also preserve the exact translated company parameters.

| Field | Type | Default |
| --- | --- | --- |
| `order` | `CanonicalOrderDraft` | `REQUIRED (even if nullable)` |
| `account_context` | `AccountContext` | `REQUIRED (even if nullable)` |
| `confirmation` | `OrderConfirmation` | `REQUIRED (even if nullable)` |
| `submission_reference` | `UUID` | `REQUIRED (even if nullable)` |
| `country_context` | `CountryCode \| None` | `REQUIRED (even if nullable)` |
| `geo_resolution` | `GeoResolution \| None` | `None` |

#### CompanyOrderCreationResult — record

`WASEL/src/wasel_core/domain/creation.py:82`

Reported accepted/rejected/failed/unknown outcome, submission snapshot, fingerprint, and acceptance number or rejection details.

One reported outcome, not a case mutation or proof of an external event.

Reuse OrderSubmission for exact core inputs, request reference, outcome time,
and safe reason. Only accepted/rejected/failed/unknown are return outcomes.
An unclassified definitive rejection has no rejection_kind or issues; do
not invent an input or access classification from an unmapped response.

| Field | Type | Default |
| --- | --- | --- |
| `submission` | `OrderSubmission` | `REQUIRED (even if nullable)` |
| `input_fingerprint` | `_Fingerprint` | `REQUIRED (even if nullable)` |
| `company_order_number` | `_Text \| None` | `None` |
| `rejection_kind` | `CompanyOrderRejectionKind \| None` | `None` |
| `issues` | `tuple[CompanyValidationIssue, ...]` | `()` |

#### _not_blank — helper

`WASEL/src/wasel_core/domain/creation.py:22`

```python
def _not_blank(value: str) -> str
```

Reusable annotation callback: reject whitespace-only text.

Static call expressions: `ValueError`, `value.strip`.

Explicit raised messages: `"text must not be blank"`.


#### CompanyOrderCreationRequest.check_inputs — validator

`WASEL/src/wasel_core/domain/creation.py:53`

```python
@model_validator(mode='after')
def check_inputs(self) -> Self
```

Validate the actor/merchant/entry relationships and optional geography; creation also requires matching confirmer and approved content.

Static call expressions: `ValueError`, `model_validator`, `self.confirmation.matches_order`, `self.geo_resolution.matches_order`.

Explicit raised messages: `"confirmation must match order business details"`; `"confirmer must match the acting account"`; `"geography must match order and country context"`; `"order actor must match account context"`; `"order entry mode must match account context"`; `"order merchant must match account context"`.


#### CompanyOrderCreationRequest.fingerprint — helper

`WASEL/src/wasel_core/domain/creation.py:71`

```python
def fingerprint(self) -> str
```

Bind all stored inputs, preserving exact decimal strings.

Static call expressions: `encoded.encode`, `hashlib.sha256`, `hashlib.sha256(encoded.encode('utf-8')).hexdigest`, `json.dumps`, `self.model_dump`.


#### CompanyOrderCreationResult.check_outcome — validator

`WASEL/src/wasel_core/domain/creation.py:98`

```python
@model_validator(mode='after')
def check_outcome(self) -> Self
```

Permit only accepted/rejected/failed/unknown. Exactly accepted needs a number. Only rejected has classification; invalid_input needs blocking error issues.

Static call expressions: `ValueError`, `any`, `model_validator`.

Explicit raised messages: `"creation must return accepted, rejected, failed, or unknown"`; `"invalid_input rejection requires blocking error issues only"`; `"only accepted requires company_order_number"`; `"only invalid_input rejection can contain order findings"`; `"only rejected can contain rejection kind or input issues"`.


#### CompanyOrderCreationResult.matches_request — helper

`WASEL/src/wasel_core/domain/creation.py:121`

```python
def matches_request(self, request: CompanyOrderCreationRequest) -> bool
```

Check reference, exact snapshots, request fingerprint and event ordering.

Static call expressions: `request.fingerprint`, `request.geo_resolution.model_dump`, `request.order.model_dump`, `submission.submitted_geo_resolution.model_dump`, `submission.submitted_order.model_dump`.


#### Module value `_Text`

`WASEL/src/wasel_core/domain/creation.py:28`

```python
_Text = Annotated[str, Field(min_length=1), AfterValidator(_not_blank)]
```


#### Module value `_Fingerprint`

`WASEL/src/wasel_core/domain/creation.py:29`

```python
_Fingerprint = Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]
```


### wasel_core.domain.enums

Source: `WASEL/src/wasel_core/domain/enums.py`. SHA-256: `bf3198869b6d4c6047adac5386dffe828563b64332477a3a3c55a78db646c2e3`.

Company-independent values shared by domain contracts.


#### Currency — enum

`WASEL/src/wasel_core/domain/enums.py:6`

Allowed named values shared by domain contracts.

- `USD = "USD"`
- `LBP = "LBP"`

#### EntryMode — enum

`WASEL/src/wasel_core/domain/enums.py:11`

Allowed named values shared by domain contracts.

- `MERCHANT = "merchant"`
- `DATA_ENTRY = "data_entry"`

#### SourceChannel — enum

`WASEL/src/wasel_core/domain/enums.py:16`

Allowed named values shared by domain contracts.

- `WHATSAPP = "whatsapp"`
- `PORTAL = "portal"`
- `WAREHOUSE_ENTRY = "warehouse_entry"`

#### DefaultSource — enum

`WASEL/src/wasel_core/domain/enums.py:22`

Allowed named values shared by domain contracts.

- `MERCHANT = "merchant"`
- `COMPANY = "company"`

#### AccountContextStatus — enum

`WASEL/src/wasel_core/domain/enums.py:27`

Allowed named values shared by domain contracts.

- `READY = "ready"`
- `MERCHANT_SELECTION_REQUIRED = "merchant_selection_required"`
- `UNRECOGNIZED_SENDER = "unrecognized_sender"`
- `ACCESS_DENIED = "access_denied"`
- `TEMPORARILY_UNAVAILABLE = "temporarily_unavailable"`
- `INVALID_COMPANY_DATA = "invalid_company_data"`

#### GeoResolutionStatus — enum

`WASEL/src/wasel_core/domain/enums.py:36`

Allowed named values shared by domain contracts.

- `RESOLVED = "resolved"`
- `UNRESOLVED = "unresolved"`
- `FAILED = "failed"`

#### GeoResolutionReason — enum

`WASEL/src/wasel_core/domain/enums.py:42`

Allowed named values shared by domain contracts.

- `INSUFFICIENT_ADDRESS = "insufficient_address"`
- `AMBIGUOUS_DESTINATION = "ambiguous_destination"`
- `CONFLICTING_EVIDENCE = "conflicting_evidence"`
- `MISSING_MAPPING = "missing_mapping"`
- `OUTSIDE_COVERAGE = "outside_coverage"`
- `PROVIDER_UNAVAILABLE = "provider_unavailable"`
- `LOOKUP_ERROR = "lookup_error"`

#### SubmissionStatus — enum

`WASEL/src/wasel_core/domain/enums.py:52`

Allowed named values shared by domain contracts.

- `NOT_ATTEMPTED = "not_attempted"`
- `PENDING = "pending"`
- `ACCEPTED = "accepted"`
- `REJECTED = "rejected"`
- `FAILED = "failed"`
- `UNKNOWN = "unknown"`

#### CompanyOrderRejectionKind — enum

`WASEL/src/wasel_core/domain/enums.py:61`

Allowed named values shared by domain contracts.

- `INVALID_INPUT = "invalid_input"`
- `ACCESS_DENIED = "access_denied"`

#### CompanyOrderLookupStatus — enum

`WASEL/src/wasel_core/domain/enums.py:66`

Allowed named values shared by domain contracts.

- `FOUND = "found"`
- `NOT_CREATED = "not_created"`
- `INCONCLUSIVE = "inconclusive"`
- `ACCESS_DENIED = "access_denied"`
- `TEMPORARILY_UNAVAILABLE = "temporarily_unavailable"`
- `INVALID_COMPANY_DATA = "invalid_company_data"`

#### CompanyValidationSeverity — enum

`WASEL/src/wasel_core/domain/enums.py:75`

Allowed named values shared by domain contracts.

- `ERROR = "error"`
- `WARNING = "warning"`

#### CompanyValidationStatus — enum

`WASEL/src/wasel_core/domain/enums.py:80`

Allowed named values shared by domain contracts.

- `COMPLETED = "completed"`
- `INCOMPLETE = "incomplete"`
- `ACCESS_DENIED = "access_denied"`
- `TEMPORARILY_UNAVAILABLE = "temporarily_unavailable"`
- `INVALID_COMPANY_DATA = "invalid_company_data"`

### wasel_core.domain.geo

Source: `WASEL/src/wasel_core/domain/geo.py`. SHA-256: `a9993ee0ffb1cd2259c9e44f2ecd859146aefe943f7e4bb84c8a7c7f7150a0e6`.

Geographic result contracts; no address reasoning or external calls.

```mermaid
flowchart LR
  n0["GeoResolutionReason"]
  n1["GeoResolutionStatus"]
  n2["GeoResolution"]
  n2 -->|"status"| n1
  n2 -->|"reasons"| n0
```


#### GeoResolution — record

`WASEL/src/wasel_core/domain/geo.py:30`

One supplied geographic conclusion beside an order. Checks shape and address matching; performs no geographic reasoning.

One immutable evaluation beside an order draft.

No result means not evaluated. A resolved result needs locality, branch,
and route; unresolved and failed results retain supported partial data.
Locality is a named area, not a coordinate or exact delivery point.

Callers supply the actual evaluation time and validate company mappings.
Constructing this object does not verify the supplied conclusions or
authorize submission. Neither uncertainty nor technical failure blocks
the order contract. Future workflows deliver review flags to operations.

| Field | Type | Default |
| --- | --- | --- |
| `draft_id` | `UUID` | `REQUIRED (even if nullable)` |
| `input_fingerprint` | `Annotated[str, Field(pattern='^[0-9a-f]{64}$')]` | `REQUIRED (even if nullable)` |
| `status` | `GeoResolutionStatus` | `REQUIRED (even if nullable)` |
| `evaluated_at` | `AwareDatetime` | `REQUIRED (even if nullable)` |
| `locality` | `NonEmptyText \| None` | `None` |
| `country_code` | `CountryCode \| None` | `None` |
| `branch_id` | `NonEmptyText \| None` | `None` |
| `route_id` | `NonEmptyText \| None` | `None` |
| `zone_id` | `NonEmptyText \| None` | `None` |
| `reasons` | `tuple[GeoResolutionReason, ...]` | `()` |
| `evidence_references` | `tuple[NonEmptyText, ...]` | `()` |
| `mapping_version` | `NonEmptyText \| None` | `None` |
- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### GeoResolution.reject_blank_text — validator

`WASEL/src/wasel_core/domain/geo.py:60`

```python
@field_validator('locality', 'branch_id', 'route_id', 'zone_id', 'mapping_version')
@classmethod
def reject_blank_text(cls, value: str | None) -> str | None
```

Reject whitespace-only optional text while preserving nonblank stored text.

Static call expressions: `ValueError`, `field_validator`, `value.strip`.

Explicit raised messages: `"text must not be blank"`.


#### GeoResolution.reject_blank_references — validator

`WASEL/src/wasel_core/domain/geo.py:67`

```python
@field_validator('evidence_references')
@classmethod
def reject_blank_references(cls, value: tuple[str, ...]) -> tuple[str, ...]
```

Reject whitespace-only entries in the reference tuple.

Static call expressions: `ValueError`, `any`, `field_validator`, `reference.strip`.

Explicit raised messages: `"evidence references must not be blank"`.


#### GeoResolution.normalize_timestamp — validator

`WASEL/src/wasel_core/domain/geo.py:74`

```python
@field_validator('evaluated_at')
@classmethod
def normalize_timestamp(cls, value: datetime) -> datetime
```

Convert the timezone-aware datetime to UTC. AwareDatetime rejects a missing timezone.

Static call expressions: `field_validator`, `value.astimezone`.


#### GeoResolution.check_outcome — validator

`WASEL/src/wasel_core/domain/geo.py:78`

```python
@model_validator(mode='after')
def check_outcome(self) -> Self
```

Require locality/branch/route and no reasons when resolved; otherwise require reasons. Failed needs a technical reason; technical-only failure cannot use unresolved.

Static call expressions: `ValueError`, `all`, `any`, `model_validator`.

Explicit raised messages: `"failed requires a technical failure reason"`; `"resolved cannot contain unresolved or failure reasons"`; `"resolved requires locality, branch_id, and route_id"`; `"technical failure alone must use failed status"`; `"unresolved and failed require at least one reason"`.


#### GeoResolution.needs_operations_review — property

`WASEL/src/wasel_core/domain/geo.py:98`

```python
@property
def needs_operations_review(self) -> bool
```

Return true for unresolved/failed geography; the case also returns true when current geography is absent. This flag sends no notification.


#### GeoResolution.fingerprint_for — helper

`WASEL/src/wasel_core/domain/geo.py:103`

```python
@staticmethod
def fingerprint_for(order: CanonicalOrderDraft, *, country_code: str | None) -> str
```

Hash exact stored address inputs and explicit country context.

Static call expressions: `_country_code_adapter.validate_python`, `hashlib.sha256`, `hashlib.sha256(payload.encode('utf-8')).hexdigest`, `json.dumps`, `payload.encode`, `str`.


#### GeoResolution.matches_order — helper

`WASEL/src/wasel_core/domain/geo.py:126`

```python
def matches_order(self, order: CanonicalOrderDraft, *, country_code: str | None) -> bool
```

Check draft identity and inputs, not mapping freshness or correctness.

Static call expressions: `self.fingerprint_for`.


#### Module value `CountryCode`

`WASEL/src/wasel_core/domain/geo.py:23`

```python
CountryCode = Annotated[str, Field(pattern=r"^[A-Z]{2}$")]
```


#### Module value `_country_code_adapter`

`WASEL/src/wasel_core/domain/geo.py:24`

```python
_country_code_adapter = TypeAdapter(CountryCode | None)
```


#### Module value `_technical_reasons`

`WASEL/src/wasel_core/domain/geo.py:25`

```python
_technical_reasons = frozenset(
    {GeoResolutionReason.PROVIDER_UNAVAILABLE, GeoResolutionReason.LOOKUP_ERROR}
)
```


### wasel_core.domain.lookup

Source: `WASEL/src/wasel_core/domain/lookup.py`. SHA-256: `4535191e875864700ad97b260b579517c7cd9de7c8ca713fc67c87594f78292b`.

Lookup records for one saved creation request; no reconciliation executes.

```mermaid
flowchart LR
  n0["AccountContext"]
  n1["CompanyOrderCreationRequest"]
  n2["CompanyOrderLookupStatus"]
  n3["CompanyOrderLookupRequest"]
  n4["CompanyOrderLookupResult"]
  n5["_Record"]
  n3 -->|"creation_request"| n1
  n3 -->|"account_context"| n0
  n3 -->|"inherits"| n5
  n4 -->|"status"| n2
  n4 -->|"inherits"| n5
```


#### _Record — base

`WASEL/src/wasel_core/domain/lookup.py:34`

Module-local base record: frozen, unknown fields forbidden, defaults validated. Repeated names are separate classes.

- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### CompanyOrderLookupRequest — record

`WASEL/src/wasel_core/domain/lookup.py:38`

Original exact creation request plus lookup-operation account context. Only merchant agreement is required here.

Original creation snapshot plus the lookup operation's trusted context.

Never refresh fields inside the original request. Reuse operation-start
context when continuing that operation; later operations supply their own.
Only the merchant must agree with the original request here. The company
determines the lookup actor's current permission, not these consistency checks.
No creation result is required: an interrupted attempt may have none.

| Field | Type | Default |
| --- | --- | --- |
| `creation_request` | `CompanyOrderCreationRequest` | `REQUIRED (even if nullable)` |
| `account_context` | `AccountContext` | `REQUIRED (even if nullable)` |

#### CompanyOrderLookupResult — record

`WASEL/src/wasel_core/domain/lookup.py:64`

Evidence report for one saved creation request. Found needs an official number; every other outcome needs a reason.

Reported company evidence, separate from creation and submission state.

Found requires the official number for this specific creation request.
Not_created requires a safe reason explaining definitive company evidence;
a negative search alone is inconclusive. All other outcomes also require a
safe reason and cannot include an order number. Validation cannot establish
the truth of evidence or that reason text is safe. No outcome alone authorizes retry.

| Field | Type | Default |
| --- | --- | --- |
| `submission_reference` | `UUID` | `REQUIRED (even if nullable)` |
| `input_fingerprint` | `_Fingerprint` | `REQUIRED (even if nullable)` |
| `evaluated_at` | `AwareDatetime` | `REQUIRED (even if nullable)` |
| `status` | `CompanyOrderLookupStatus` | `REQUIRED (even if nullable)` |
| `company_order_number` | `_Text \| None` | `None` |
| `reason` | `_Text \| None` | `None` |

#### _not_blank — helper

`WASEL/src/wasel_core/domain/lookup.py:24`

```python
def _not_blank(value: str) -> str
```

Reusable annotation callback: reject whitespace-only text.

Static call expressions: `ValueError`, `value.strip`.

Explicit raised messages: `"text must not be blank"`.


#### CompanyOrderLookupRequest.check_merchant — validator

`WASEL/src/wasel_core/domain/lookup.py:52`

```python
@model_validator(mode='after')
def check_merchant(self) -> Self
```

Require lookup account merchant to equal the original creation order's merchant. Does not require the original actor or grant access.

Static call expressions: `ValueError`, `model_validator`.

Explicit raised messages: `"lookup merchant must match the original creation request"`.


#### CompanyOrderLookupRequest.fingerprint — helper

`WASEL/src/wasel_core/domain/lookup.py:57`

```python
def fingerprint(self) -> str
```

Bind all exact lookup inputs, not company identity or external truth.

Static call expressions: `encoded.encode`, `hashlib.sha256`, `hashlib.sha256(encoded.encode('utf-8')).hexdigest`, `json.dumps`, `self.model_dump`.


#### CompanyOrderLookupResult.normalize_timestamp — validator

`WASEL/src/wasel_core/domain/lookup.py:83`

```python
@field_validator('evaluated_at')
@classmethod
def normalize_timestamp(cls, value: datetime) -> datetime
```

Convert the timezone-aware datetime to UTC. AwareDatetime rejects a missing timezone.

Static call expressions: `field_validator`, `value.astimezone`.


#### CompanyOrderLookupResult.check_outcome — validator

`WASEL/src/wasel_core/domain/lookup.py:87`

```python
@model_validator(mode='after')
def check_outcome(self) -> Self
```

Found requires an official number and no reason. Every non-found outcome requires a reason and forbids the number. Evidence truth remains external.

Static call expressions: `ValueError`, `model_validator`.

Explicit raised messages: `"found requires company_order_number only, without a reason"`; `"non-found outcome requires a reason and no company order number"`.


#### CompanyOrderLookupResult.matches_request — helper

`WASEL/src/wasel_core/domain/lookup.py:95`

```python
def matches_request(self, request: CompanyOrderLookupRequest) -> bool
```

Check request reference, exact inputs and possible evaluation ordering.

Static call expressions: `request.fingerprint`.


#### Module value `_Text`

`WASEL/src/wasel_core/domain/lookup.py:30`

```python
_Text = Annotated[str, Field(min_length=1), AfterValidator(_not_blank)]
```


#### Module value `_Fingerprint`

`WASEL/src/wasel_core/domain/lookup.py:31`

```python
_Fingerprint = Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]
```


### wasel_core.domain.models

Source: `WASEL/src/wasel_core/domain/models.py`. SHA-256: `1ab8bb0b8732591a0a7a072012671c4466923e6c0dca7a420b6e71dcd4c26d2b`.

Validated pre-confirmation order data; construction has no external effects.

```mermaid
flowchart LR
  n0["Currency"]
  n1["EntryMode"]
  n2["SourceChannel"]
  n3["CanonicalOrderDraft"]
  n3 -->|"entry_mode"| n1
  n3 -->|"source_channel"| n2
  n3 -->|"currency"| n0
```


#### CanonicalOrderDraft — record

`WASEL/src/wasel_core/domain/models.py:27`

Complete order details before confirmation. Local validation only; no company order is created.

A complete intake snapshot awaiting confirmation and company submission.

Authentication supplies merchant_id, created_by, and entry_mode. This model
records that context; it does not authenticate or authorize the caller.
Local phones require context={"phone_region": "LB"}, for example. A known
currency default may be supplied as context={"default_currency": "USD"}.

| Field | Type | Default |
| --- | --- | --- |
| `draft_id` | `UUID` | `Field(default_factory=uuid4)` |
| `merchant_id` | `NonEmptyText` | `REQUIRED (even if nullable)` |
| `created_by` | `NonEmptyText` | `REQUIRED (even if nullable)` |
| `entry_mode` | `EntryMode` | `REQUIRED (even if nullable)` |
| `source_channel` | `SourceChannel` | `REQUIRED (even if nullable)` |
| `customer_name` | `NonEmptyText` | `REQUIRED (even if nullable)` |
| `customer_phone` | `NonEmptyText` | `REQUIRED (even if nullable)` |
| `alternative_phone` | `NonEmptyText \| None` | `None` |
| `original_address` | `NonEmptyText` | `REQUIRED (even if nullable)` |
| `clarified_address` | `NonEmptyText \| None` | `None` |
| `map_link` | `HttpUrl \| None` | `None` |
| `order_price` | `Annotated[Decimal, Field(ge=0, allow_inf_nan=False)]` | `REQUIRED (even if nullable)` |
| `currency` | `Currency \| None` | `None` |
| `parcel_count` | `Annotated[int, Field(strict=True, gt=0)]` | `1` |
| `parcel_description` | `NonEmptyText \| None` | `None` |
| `weight_kg` | `Annotated[Decimal, Field(gt=0, allow_inf_nan=False)] \| None` | `None` |
| `fragile` | `StrictBool \| None` | `None` |
| `preferred_delivery_date` | `date \| None` | `None` |
| `preferred_time_window` | `NonEmptyText \| None` | `None` |
| `source_references` | `tuple[NonEmptyText, ...]` | `()` |
| `created_at` | `AwareDatetime` | `Field(default_factory=lambda: datetime.now(UTC))` |
| `updated_at` | `AwareDatetime` | `Field(default_factory=lambda: datetime.now(UTC))` |
- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### CanonicalOrderDraft.<lambda@58> — factory

`WASEL/src/wasel_core/domain/models.py:58`

```python
lambda: datetime.now(UTC)
```

Generate a local UTC default timestamp.

Static call expressions: `datetime.now`.


#### CanonicalOrderDraft.<lambda@59> — factory

`WASEL/src/wasel_core/domain/models.py:59`

```python
lambda: datetime.now(UTC)
```

Generate a local UTC default timestamp.

Static call expressions: `datetime.now`.


#### CanonicalOrderDraft.trim_identity_text — validator

`WASEL/src/wasel_core/domain/models.py:63`

```python
@field_validator('merchant_id', 'created_by', 'customer_name', mode='before')
@classmethod
def trim_identity_text(cls, value: object) -> object
```

Strip outer whitespace from merchant ID, creator ID and customer name before field validation.

Static call expressions: `field_validator`, `isinstance`, `value.strip`.


#### CanonicalOrderDraft.reject_numeric_name — validator

`WASEL/src/wasel_core/domain/models.py:68`

```python
@field_validator('customer_name')
@classmethod
def reject_numeric_name(cls, value: str) -> str
```

Reject customer names made only of digits and whitespace.

Static call expressions: `ValueError`, `all`, `char.isdigit`, `char.isspace`, `field_validator`.

Explicit raised messages: `"customer name cannot contain only digits"`.


#### CanonicalOrderDraft.reject_blank_text — validator

`WASEL/src/wasel_core/domain/models.py:77`

```python
@field_validator('original_address', 'clarified_address', 'parcel_description', 'preferred_time_window')
@classmethod
def reject_blank_text(cls, value: str | None) -> str | None
```

Reject whitespace-only optional text while preserving nonblank stored text.

Static call expressions: `ValueError`, `field_validator`, `value.strip`.

Explicit raised messages: `"text must not be blank"`.


#### CanonicalOrderDraft.reject_blank_references — validator

`WASEL/src/wasel_core/domain/models.py:84`

```python
@field_validator('source_references')
@classmethod
def reject_blank_references(cls, value: tuple[str, ...]) -> tuple[str, ...]
```

Reject whitespace-only entries in the reference tuple.

Static call expressions: `ValueError`, `any`, `field_validator`, `reference.strip`.

Explicit raised messages: `"source references must not be blank"`.


#### CanonicalOrderDraft.normalize_phone — validator

`WASEL/src/wasel_core/domain/models.py:91`

```python
@field_validator('customer_phone', 'alternative_phone')
@classmethod
def normalize_phone(cls, value: str | None, info: ValidationInfo) -> str | None
```

Validate phone punctuation and numbering metadata, normalize 00 to +, require context for national numbers, store E.164. Does not prove reachability.

Static call expressions: `(info.context or {}).get`, `ValueError`, `field_validator`, `phonenumbers.format_number`, `phonenumbers.is_valid_number`, `phonenumbers.parse`, `re.fullmatch`, `value.startswith`, `value.strip`.

Explicit raised messages: `"national phone numbers require a known phone_region"`; `"phone number cannot be parsed"`; `"phone number does not match a valid numbering pattern"`; `"phone_region must be a supported uppercase country code"`; `"provide one phone number using digits and phone punctuation"`.


#### CanonicalOrderDraft.require_exact_amount — validator

`WASEL/src/wasel_core/domain/models.py:114`

```python
@field_validator('order_price', 'weight_kg', mode='before')
@classmethod
def require_exact_amount(cls, value: object) -> object
```

Reject float and bool before Decimal conversion. Bounds and finite-value rules come from field annotations.

Static call expressions: `ValueError`, `field_validator`, `isinstance`.

Explicit raised messages: `"use a decimal string, Decimal, or integer to preserve exact values"`.


#### CanonicalOrderDraft.resolve_currency — validator

`WASEL/src/wasel_core/domain/models.py:121`

```python
@field_validator('currency', mode='before')
@classmethod
def resolve_currency(cls, value: object, info: ValidationInfo) -> object
```

Use explicit currency if present, otherwise the caller's default_currency validation context.

Static call expressions: `(info.context or {}).get`, `field_validator`.


#### CanonicalOrderDraft.normalize_timestamp — validator

`WASEL/src/wasel_core/domain/models.py:126`

```python
@field_validator('created_at', 'updated_at')
@classmethod
def normalize_timestamp(cls, value: datetime) -> datetime
```

Convert the timezone-aware datetime to UTC. AwareDatetime rejects a missing timezone.

Static call expressions: `field_validator`, `value.astimezone`.


#### CanonicalOrderDraft.check_consistency — validator

`WASEL/src/wasel_core/domain/models.py:130`

```python
@model_validator(mode='after')
def check_consistency(self) -> Self
```

Require currency for nonzero price and updated_at at or after created_at.

Static call expressions: `ValueError`, `model_validator`.

Explicit raised messages: `"nonzero order price requires explicit or known default currency"`; `"updated_at cannot precede created_at"`.


#### Module value `NonEmptyText`

`WASEL/src/wasel_core/domain/models.py:24`

```python
NonEmptyText = Annotated[str, Field(min_length=1)]
```


### wasel_core.domain.validation

Source: `WASEL/src/wasel_core/domain/validation.py`. SHA-256: `579d870477232270120a7ed75600b0f2d56a299721c86bb2eb94a59fc8520a47`.

Company order-checking records; no company rules or external calls.

```mermaid
flowchart LR
  n0["AccountContext"]
  n1["CompanyValidationSeverity"]
  n2["CompanyValidationStatus"]
  n3["GeoResolution"]
  n4["CanonicalOrderDraft"]
  n5["CompanyOrderValidationRequest"]
  n6["CompanyOrderValidationResult"]
  n7["CompanyValidationIssue"]
  n8["UnavailableCompanyCheck"]
  n9["_Record"]
  n5 -->|"order"| n4
  n5 -->|"account_context"| n0
  n5 -->|"geo_resolution"| n3
  n5 -->|"inherits"| n9
  n7 -->|"severity"| n1
  n7 -->|"inherits"| n9
  n8 -->|"inherits"| n9
  n6 -->|"status"| n2
  n6 -->|"issues"| n7
  n6 -->|"unavailable_checks"| n8
  n6 -->|"inherits"| n9
```


#### _Record — base

`WASEL/src/wasel_core/domain/validation.py:36`

Module-local base record: frozen, unknown fields forbidden, defaults validated. Repeated names are separate classes.

- `model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)`

#### CompanyOrderValidationRequest — record

`WASEL/src/wasel_core/domain/validation.py:40`

Complete order plus matching actor/merchant/entry context and optional matching geography.

Complete inputs from a trusted workflow, without credentials.

Reuse operation-start account context. Explicit country context may be
unknown; do not substitute a default here. Geography is optional, including
unresolved/failed results, but supplied results must match the order.
Consistency checks do not establish identity or current company access.

| Field | Type | Default |
| --- | --- | --- |
| `order` | `CanonicalOrderDraft` | `REQUIRED (even if nullable)` |
| `account_context` | `AccountContext` | `REQUIRED (even if nullable)` |
| `country_context` | `CountryCode \| None` | `REQUIRED (even if nullable)` |
| `geo_resolution` | `GeoResolution \| None` | `None` |

#### CompanyValidationIssue — record

`WASEL/src/wasel_core/domain/validation.py:80`

Mapped company error or warning with canonical affected fields. No replacement values.

Adapter-mapped problem with a safe explanation, never replacement values.

Fields use canonical order names, country_context, or geo_resolution.<name>.
Empty fields means an order-wide problem or no reliable field mapping.
Codes are adapter-defined text, not a hardcoded company rule catalogue.

| Field | Type | Default |
| --- | --- | --- |
| `code` | `_Text` | `REQUIRED (even if nullable)` |
| `message` | `_Text` | `REQUIRED (even if nullable)` |
| `severity` | `CompanyValidationSeverity` | `REQUIRED (even if nullable)` |
| `fields` | `tuple[_Text, ...]` | `()` |

#### UnavailableCompanyCheck — record

`WASEL/src/wasel_core/domain/validation.py:106`

A named company check that could not run; required is an explicit strict boolean.

A check that could not run; its requirement comes from verified company rules.

| Field | Type | Default |
| --- | --- | --- |
| `code` | `_Text` | `REQUIRED (even if nullable)` |
| `message` | `_Text` | `REQUIRED (even if nullable)` |
| `required` | `StrictBool` | `REQUIRED (even if nullable)` |

#### CompanyOrderValidationResult — record

`WASEL/src/wasel_core/domain/validation.py:114`

Separate report of completed checks, partial coverage or failure. A completed report may still contain blocking errors.

Immutable report beside the order, not company acceptance or a case update.

Completed describes execution, not validity: errors still block. Incomplete
requires named unavailable checks, preserving findings from completed checks.
Whole-operation failures need a safe reason. Known partial findings may be
retained on technical failure, but denied access must not disclose findings.
Text validation cannot prove safe content or the truth/completeness of checks.

| Field | Type | Default |
| --- | --- | --- |
| `draft_id` | `UUID` | `REQUIRED (even if nullable)` |
| `input_fingerprint` | `_Fingerprint` | `REQUIRED (even if nullable)` |
| `evaluated_at` | `AwareDatetime` | `REQUIRED (even if nullable)` |
| `status` | `CompanyValidationStatus` | `REQUIRED (even if nullable)` |
| `issues` | `tuple[CompanyValidationIssue, ...]` | `()` |
| `unavailable_checks` | `tuple[UnavailableCompanyCheck, ...]` | `()` |
| `reason` | `_Text \| None` | `None` |

#### _not_blank — helper

`WASEL/src/wasel_core/domain/validation.py:26`

```python
def _not_blank(value: str) -> str
```

Reusable annotation callback: reject whitespace-only text.

Static call expressions: `ValueError`, `value.strip`.

Explicit raised messages: `"text must not be blank"`.


#### CompanyOrderValidationRequest.check_inputs — validator

`WASEL/src/wasel_core/domain/validation.py:55`

```python
@model_validator(mode='after')
def check_inputs(self) -> Self
```

Validate the actor/merchant/entry relationships and optional geography; creation also requires matching confirmer and approved content.

Static call expressions: `ValueError`, `model_validator`, `self.geo_resolution.matches_order`.

Explicit raised messages: `"geography must match order and country context"`; `"order actor must match account context"`; `"order entry mode must match account context"`; `"order merchant must match account context"`.


#### CompanyOrderValidationRequest.fingerprint — helper

`WASEL/src/wasel_core/domain/validation.py:69`

```python
def fingerprint(self) -> str
```

Bind all exact stored inputs, including account and geographic snapshots.

Static call expressions: `encoded.encode`, `hashlib.sha256`, `hashlib.sha256(encoded.encode('utf-8')).hexdigest`, `json.dumps`, `self.model_dump`.


#### CompanyValidationIssue.require_known_fields — validator

`WASEL/src/wasel_core/domain/validation.py:95`

```python
@field_validator('fields')
@classmethod
def require_known_fields(cls, value: tuple[str, ...]) -> tuple[str, ...]
```

Accept only canonical order fields, country_context, or geo_resolution.<field> as affected-field names.

Static call expressions: `ValueError`, `any`, `field_validator`, `set`.

Explicit raised messages: `"affected fields must use canonical order or geographic field names"`.


#### CompanyOrderValidationResult.normalize_timestamp — validator

`WASEL/src/wasel_core/domain/validation.py:134`

```python
@field_validator('evaluated_at')
@classmethod
def normalize_timestamp(cls, value: datetime) -> datetime
```

Convert the timezone-aware datetime to UTC. AwareDatetime rejects a missing timezone.

Static call expressions: `field_validator`, `value.astimezone`.


#### CompanyOrderValidationResult.check_outcome — validator

`WASEL/src/wasel_core/domain/validation.py:138`

```python
@model_validator(mode='after')
def check_outcome(self) -> Self
```

Enforce completed/incomplete/failure shapes. Incomplete needs unavailable checks; failures need a reason. Access denied cannot expose issues.

Static call expressions: `ValueError`, `model_validator`.

Explicit raised messages: `"access denied cannot disclose order findings"`; `"completed cannot contain unavailable checks or a failure reason"`; `"failure requires a reason; use incomplete for unavailable checks"`; `"incomplete requires unavailable checks and no failure reason"`.


#### CompanyOrderValidationResult.blocks_submission — property

`WASEL/src/wasel_core/domain/validation.py:153`

```python
@property
def blocks_submission(self) -> bool
```

Company-check gate only; does not authorize confirmation or creation.

Static call expressions: `any`.


#### CompanyOrderValidationResult.matches_request — helper

`WASEL/src/wasel_core/domain/validation.py:162`

```python
def matches_request(self, request: CompanyOrderValidationRequest) -> bool
```

See exact implementation and validation errors below.

Static call expressions: `request.fingerprint`.


#### Module value `_Text`

`WASEL/src/wasel_core/domain/validation.py:32`

```python
_Text = Annotated[str, Field(min_length=1), AfterValidator(_not_blank)]
```


#### Module value `_Fingerprint`

`WASEL/src/wasel_core/domain/validation.py:33`

```python
_Fingerprint = Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]
```


### wasel_core.ports.__init__

Source: `WASEL/src/wasel_core/ports/__init__.py`. SHA-256: `30b9d3ab7755a1c215d60d6d8c438ffe66697e9d556ebf6a1214f4c00bf28733`.

Company-independent integration interfaces.


#### Module value `__all__`

`WASEL/src/wasel_core/ports/__init__.py:8`

```python
__all__ = [
    "AccountContextPort",
    "CompanyOrderCreationPort",
    "CompanyOrderLookupPort",
    "CompanyOrderValidationPort",
]
```


### wasel_core.ports.accounts

Source: `WASEL/src/wasel_core/ports/accounts.py`. SHA-256: `14b16f88b9efe1106601008e76837d3e0e944d807494bf99a67c7e27df590711`.

The account-context slice of the company integration, without an adapter.


#### AccountContextPort — port

`WASEL/src/wasel_core/ports/accounts.py:8`

Interface only: resolve operation-start company context. No adapter or authentication runs.


#### AccountContextPort.resolve_account_context — port declaration

`WASEL/src/wasel_core/ports/accounts.py:9`

```python
async def resolve_account_context(self, request: AccountContextRequest) -> AccountContextResult
```

Establish operation-start context through this deployment's integration.


### wasel_core.ports.creation

Source: `WASEL/src/wasel_core/ports/creation.py`. SHA-256: `f6b835bbcbf79c2e2b54acf7fcdeac019306d0beeaa25056e66d37b452f972a2`.

Only company order creation; no adapter, retry loop, lookup, or agent tool.


#### CompanyOrderCreationPort — port

`WASEL/src/wasel_core/ports/creation.py:8`

Interface only: ask the company to create one confirmed order. No adapter, retry or lookup runs.


#### CompanyOrderCreationPort.create_order — port declaration

`WASEL/src/wasel_core/ports/creation.py:9`

```python
async def create_order(self, request: CompanyOrderCreationRequest) -> CompanyOrderCreationResult
```

Ask this deployment's company to create one confirmed order.


### wasel_core.ports.lookup

Source: `WASEL/src/wasel_core/ports/lookup.py`. SHA-256: `a7c6d1b95243467c6223647cdf59c32f74419fae28669a91792ae1ee3087d01d`.

Lookup for one WASEL creation request; no adapter, tool, or recovery loop.


#### CompanyOrderLookupPort — port

`WASEL/src/wasel_core/ports/lookup.py:8`

Interface only: read the outcome of one saved creation request. No search, polling or create runs.


#### CompanyOrderLookupPort.lookup_order — port declaration

`WASEL/src/wasel_core/ports/lookup.py:9`

```python
async def lookup_order(self, request: CompanyOrderLookupRequest) -> CompanyOrderLookupResult
```

Establish whether this specific saved creation request produced an order.


### wasel_core.ports.validation

Source: `WASEL/src/wasel_core/ports/validation.py`. SHA-256: `28ca5617ffd046c5b086fddf771323f6c62fa27170bc9063841322a38bf268b8`.

Only the company order-validation operation, without an adapter.


#### CompanyOrderValidationPort — port

`WASEL/src/wasel_core/ports/validation.py:11`

Interface only: validate without creating or reserving an order. No actual company checks run.


#### CompanyOrderValidationPort.validate_order — port declaration

`WASEL/src/wasel_core/ports/validation.py:12`

```python
async def validate_order(self, request: CompanyOrderValidationRequest) -> CompanyOrderValidationResult
```

Check supplied details for the selected merchant without creating an order.


## Test evidence index

Test names are evidence locations, not proof of live company or LLM behavior. Parametrization means function counts differ from collected test-case counts.


### `tests/unit/test_account_context.py`

- `test_whatsapp_single_merchant_is_selected_automatically`
- `test_staff_selects_from_authorized_merchants_and_uses_selected_defaults`
- `test_explicit_unauthorized_identifier_does_not_fall_back_to_only_permitted_merchant`
- `test_access_is_checked_again_after_menu_selection`
- `test_company_selected_website_merchant_is_used_without_another_selection`
- `test_no_permitted_merchant_is_access_denied`
- `test_unknown_sender_and_lookup_failures_are_distinct_results`
- `test_website_request_requires_company_selected_merchant`
- `test_invalid_requests_and_unapproved_fields_are_rejected`
- `test_request_needs_explicit_identity_reference_and_channel`
- `test_absent_defaults_are_explicitly_unknown_without_hardcoded_fallbacks`
- `test_each_default_and_its_source_must_be_supplied_together`
- `test_invalid_defaults_do_not_silently_become_missing_or_company_fallbacks`
- `test_context_maps_to_existing_order_contract_and_explicit_currency_wins`
- `test_ready_context_requires_all_minimum_fields`
- `test_context_rejects_bad_fields_credentials_and_local_permission_lists`
- `test_checked_time_is_supplied_and_normalized_to_utc`
- `test_incomplete_or_invalid_results_are_rejected`
- `test_failure_results_cannot_expose_context_or_merchant_choices`
- `test_selection_requires_distinct_identifiers_and_at_least_two_choices`
- `test_ready_result_cannot_also_request_selection_or_claim_failure`
- `test_ready_results_and_nested_records_are_immutable_and_round_trip`
- `test_results_exclude_adapter_details_and_unapproved_cache_policy`

### `tests/unit/test_company_creation.py`

- `test_confirmed_request_and_result_round_trip_without_external_effects`
- `test_request_requires_complete_confirmed_inputs`
- `test_request_rejects_inconsistent_account_identity`
- `test_confirmation_must_match_acting_account_and_exact_business_details`
- `test_merchant_entry_keeps_actor_and_merchant_identifiers_distinct`
- `test_geography_is_optional_and_uncertainty_nonblocking`
- `test_request_rejects_stale_geography`
- `test_unknown_country_has_no_core_fallback`
- `test_all_return_outcomes_match_and_fit_existing_case`
- `test_creation_cannot_return_nonoutcome_states`
- `test_acceptance_requires_usable_official_number`
- `test_other_outcomes_cannot_claim_official_number`
- `test_input_rejection_reuses_structured_errors_including_unmapped_fields`
- `test_input_rejection_requires_blocking_errors_only`
- `test_access_denial_has_safe_reason_and_no_findings`
- `test_unclassified_definitive_refusal_does_not_invent_input_errors`
- `test_other_outcomes_cannot_carry_rejection_details`
- `test_definitive_refusal_and_technical_failure_require_reason`
- `test_unknown_preserves_inputs_without_claiming_creation_or_retry_safety`
- `test_copied_fingerprint_does_not_hide_inconsistent_submission`
- `test_exact_decimal_representation_is_part_of_request_matching`
- `test_result_rejects_another_order_and_unrequested_geography_when_matching`
- `test_full_request_fingerprint_detects_changed_inputs`
- `test_result_time_normalizes_to_utc_and_rejects_naive_time`
- `test_request_excludes_credentials_validation_reports_and_recovery_configuration`
- `test_result_excludes_unverified_retry_advice_and_raw_responses`
- `test_request_result_and_nested_records_are_immutable`
- `test_async_port_with_synthetic_adapter_reports_one_outcome_without_mutating_request`

### `tests/unit/test_company_lookup.py`

- `test_original_request_survives_later_context_without_reconstruction`
- `test_same_operation_can_reuse_original_account_context`
- `test_later_lookup_actor_is_not_forced_to_be_original_creator`
- `test_lookup_rejects_a_different_selected_merchant`
- `test_lookup_requires_original_request_and_operation_context`
- `test_no_creation_result_is_required_or_invented_after_interruption`
- `test_lookup_preserves_original_geography_and_explicit_country`
- `test_all_outcomes_are_separate_immutable_reports_and_round_trip`
- `test_found_requires_a_usable_official_number`
- `test_found_cannot_also_claim_a_failure_reason`
- `test_non_found_outcomes_cannot_disclose_a_company_number`
- `test_non_found_outcomes_require_a_safe_explanation_field`
- `test_inconclusive_is_distinct_from_claimed_definitive_noncreation`
- `test_matching_rejects_wrong_request_or_impossible_result_time`
- `test_matching_binds_all_exact_original_and_lookup_inputs`
- `test_result_requires_reference_inputs_time_and_status`
- `test_invalid_fields_and_creation_statuses_are_rejected`
- `test_evaluation_time_normalizes_to_utc`
- `test_lookup_request_excludes_payloads_results_retries_and_search`
- `test_lookup_result_excludes_raw_data_retry_advice_and_other_order_details`
- `test_request_result_and_original_nested_records_are_immutable`
- `test_found_can_supply_existing_case_without_changing_prior_unknown_result`
- `test_async_port_accepts_request_without_creation_result_and_performs_no_creation`

### `tests/unit/test_company_validation.py`

- `test_complete_request_and_report_round_trip_without_modifying_inputs`
- `test_request_requires_complete_order_trusted_context_and_explicit_country`
- `test_incomplete_order_is_not_a_validation_request`
- `test_request_rejects_mismatched_account_identity`
- `test_unknown_country_is_explicit_and_has_no_hardcoded_default`
- `test_matching_geography_is_optional_and_uncertainty_alone_is_nonblocking`
- `test_request_rejects_geography_for_different_inputs`
- `test_completed_checks_do_not_mean_valid_order`
- `test_incomplete_checks_preserve_findings_and_distinguish_required_checks`
- `test_detected_error_still_blocks_when_only_optional_check_is_unavailable`
- `test_whole_operation_failures_are_not_order_errors_and_block`
- `test_technical_failures_can_retain_reliable_partial_findings`
- `test_contradictory_reports_are_rejected`
- `test_report_requires_reference_inputs_actual_time_and_execution_status`
- `test_issues_reject_bad_text_severity_fields_and_replacement_values`
- `test_order_wide_and_geographic_issues_have_supported_field_locations`
- `test_unavailable_check_needs_explicit_boolean_requirement`
- `test_report_time_is_actual_aware_time_normalized_to_utc`
- `test_changed_inputs_invalidate_report_including_metadata_and_account_snapshot`
- `test_country_and_draft_identity_changes_invalidate_reports`
- `test_records_and_nested_inputs_are_immutable`
- `test_records_exclude_unapproved_adapter_and_creation_fields`
- `test_async_port_with_synthetic_adapter_preserves_inputs_and_reports_multiple_problems`

### `tests/unit/test_geo_resolution.py`

- `test_resolved_result_round_trips_without_changing_order`
- `test_evaluation_requires_identity_inputs_outcome_and_time`
- `test_resolved_requires_locality_branch_and_route`
- `test_unresolved_preserves_supported_partial_information`
- `test_outside_coverage_can_retain_destination_and_assignments`
- `test_failed_lookup_needs_only_technical_reason_and_can_preserve_partial_data`
- `test_contradictory_outcomes_and_unknown_codes_are_rejected`
- `test_invalid_values_are_rejected`
- `test_result_excludes_order_inputs_and_unapproved_fields`
- `test_snapshot_and_collections_are_immutable`
- `test_address_changes_make_result_stale`
- `test_country_context_changes_make_result_stale`
- `test_same_address_on_another_draft_does_not_match`
- `test_unrelated_order_edits_leave_result_current`
- `test_fingerprint_is_stable_across_json_round_trips`
- `test_country_has_no_core_default_and_fingerprint_validates_context`
- `test_evaluation_accepts_any_aware_timezone_and_requires_actual_time`
- `test_missing_result_does_not_require_new_order_fields`

### `tests/unit/test_order_case_file.py`

- `test_case_before_evaluation_or_confirmation_reuses_draft_identity`
- `test_website_company_number_does_not_invent_wasel_history`
- `test_uncertain_geography_does_not_block_confirmed_submission`
- `test_missing_geography_is_nonblocking_for_submission`
- `test_case_rejects_geography_from_another_country_context`
- `test_case_rejects_geography_for_another_order_or_address`
- `test_changed_business_details_or_order_identity_invalidate_confirmation`
- `test_metadata_does_not_change_approved_content`
- `test_current_routing_can_change_without_changing_confirmation_or_submitted_snapshot`
- `test_attempted_wasel_submission_requires_confirmation`
- `test_valid_submission_outcomes_round_trip`
- `test_accepted_wasel_submission_requires_company_number`
- `test_company_number_cannot_contradict_wasel_outcome`
- `test_attempted_submission_requires_reference_snapshot_and_time`
- `test_definitive_rejection_or_failure_needs_reason`
- `test_success_or_in_progress_cannot_have_failure_reason`
- `test_not_attempted_record_is_empty_and_optional`
- `test_submitted_business_details_must_match_confirmation`
- `test_submitted_geography_is_checked_against_submitted_inputs`
- `test_reference_is_for_request_not_logical_order`
- `test_invalid_case_fields_and_out_of_scope_state_are_rejected`
- `test_confirmation_requires_usable_evidence_identity_and_time`
- `test_submission_rejects_invalid_or_adapter_specific_data`
- `test_confirmation_fields_cannot_be_omitted`
- `test_case_requires_complete_order_and_explicit_country_context`
- `test_event_ordering_and_utc_normalization`
- `test_case_and_nested_submission_inputs_are_immutable`
- `test_fingerprints_and_exact_prices_survive_json`

### `tests/unit/test_order_draft.py`

- `test_complete_order_preserves_price_address_and_name_spacing`
- `test_required_fields_cannot_be_omitted`
- `test_invalid_field_values_are_rejected`
- `test_zero_price_does_not_require_currency`
- `test_nonzero_price_requires_known_currency`
- `test_phone_normalization_is_country_aware`
- `test_valid_alternative_does_not_rescue_invalid_primary`
- `test_national_phone_requires_country_context`
- `test_multiple_field_errors_are_returned_together`
- `test_staff_entry_and_optional_details_round_trip`
- `test_timestamps_require_timezones_and_normalize_to_utc`
- `test_snapshot_cannot_be_mutated_without_validation`
- `test_draft_does_not_accept_submission_or_receipt_state`
