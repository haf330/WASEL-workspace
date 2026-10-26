# Core order intake discussion — 2026-10-23

This records agreed intended behavior and the resulting Stage 0 contracts. CanonicalOrderDraft, GeoResolution, and OrderCaseFile (with OrderConfirmation, OrderSubmission, and SubmissionStatus) are implemented. The user explicitly authorized the revised case contract after this review. Account-context, company-validation, company-creation and company-lookup contracts are also implemented. Workflows and integrations remain unimplemented; company capabilities remain unverified under questions_for_talabetak.md.

## Design direction

Define reusable core operations from logistics needs, informed by Talabetak's pain points and workflows. Company policy supplies variable rules; company adapters connect external fields, operations, and responses to the core. Check proposed contracts against real company capabilities without making the shared core depend on Talabetak. Define operations before committing to all internal functions or agent count.

## Accepted single-order flow

1. Company integration determines when to display the main menu. The merchant chooses Create order.
2. WASEL supplies a short example of the details to send and explains how to indicate completion.
3. The merchant sends text across one or more messages. Messages share the active conversation context; reasoning distinguishes additions, corrections, and questions. One unfinished single-order entry is active per merchant.
4. WASEL obtains explicit completion from the merchant. A natural phrase such as "that's everything" is sufficient; no exact keyword is required. A pause between messages is not completion. WASEL interacts with the merchant to establish that entry is finished.
5. After completion, WASEL runs applicable company and WASEL checks. AI interprets input; code enforces fixed rules. Ask about ambiguous values instead of guessing. Preserve valid details while requesting missing or invalid ones.
6. Answers to requested missing or invalid details continue checking automatically. A second completion signal is not required after each answer.
7. WASEL shows the full order summary as an ordinary readable WhatsApp message. Confirmation is available only after the current summary is shown.
8. The authorized person confirms. WASEL immediately calls the company API; no human approval or separate merchant submission action is implied. The expected normal response confirms successful creation.
9. On successful creation, WASEL reports success and the official company order number, then returns to the main menu. Temporary API failures may trigger limited automatic retries of the same confirmed order without another confirmation, using the company's verified safe retry mechanism. An explicit rejection of order details returns to correction, affected checks, updated summary, and confirmation rather than repeating the rejected request.
10. If the submission response does not establish whether creation succeeded, WASEL must be able to query company records through the configured integration to determine whether this specific order was created, then report the result. Reconcile an uncertain outcome before any potentially duplicate create. This is a required integration capability, not a verified company feature or a requirement for direct database access. Correlation, lookup completeness, and retry safety remain to verify under T007. Handling a lookup that is itself unavailable or inconclusive remains open.

Explicit entry completion means "check the details now"; final confirmation means "submit the checked details". These are different interactions. Corrections after the summary repeat affected checks and lead to a full updated summary for confirmation. The user favors checking changed details and dependent checks; exact execution rules remain to design and test.

## Other accepted inputs and behavior

- Each company is hosted separately; its system is the official record of created orders. Company rules stay outside shared core code.
- Menus select the operation; do not assume unprompted messages start new orders. Unrecognized WhatsApp numbers receive no agent response.
- Merchants can cancel entry before confirmation and return to the menu.
- Mixed Arabic, English, and Arabizi are supported; replies follow the merchant's language.
- Text and spreadsheet/CSV intake are intended; voice and order photos are excluded from the first usable intake version.
- Use trusted account defaults for currency or phone country where known, and show resolved order values in the summary. Ask when necessary context is unknown.
- The shared order format supports fields; verified company rules decide which additional supported fields are required. Do not assume parity with company website/API rules is implemented.
- For WhatsApp intake, an unavailable required company check blocks final confirmation and submission until checking succeeds. Website entry relies on the company's completed company checks and calls WASEL for WASEL checks, including geography, without repeating company validation through WASEL. Geographic uncertainty and geographic lookup unavailability remain nonblocking.
- Conflicting address text and map links require clarification. Do not guess a replacement town/neighborhood. Preserve delivery detail in clarified wording. Detailed geographic reasoning will be designed and tested with real examples and model calls.
- Uncertain routing stays unresolved. Submission can proceed without a geographic result when processing is unavailable, with context retained for future operations review. This review delivery mechanism is unimplemented.
- Updates follow checks, full updated summary, confirmation, and automatic submission of the update. External amendment support remains unverified under T003.

## Account context discussion

Accepted: if a recognized sender is authorized for multiple merchant accounts, the integration supports selecting the merchant before entry. This is a supported case, not a verified Talabetak account capability. For staff entry, order defaults come from the selected merchant's settings rather than the staff member's personal settings.

Accepted starting approach: retrieve merchant context through the company integration when an operation starts and reuse it during that operation. Keep merchant references on order records; do not fetch the same profile for every message or build a separate authoritative merchant database. Ensure current authorization when performing the company action, using the company's supported mechanism. Persistent profile caching and refresh policies are deferred until evidence justifies them. The core requests context through the integration; lookup/cache details belong behind that interface. This is intended behavior, not implemented account integration. The company remains authoritative for its merchant/account records. This question is separate from incomplete-order retention under T001.

### Account-context questionnaire answers — 2026-10-23

The questionnaire preceded implementation. The final three choices below were subsequently accepted and the account-context records/port are now implemented; the company integration remains unimplemented. These answers refine the earlier proposal to resolve accounts through one operation. Do not require the company website to repeat login or merchant selection inside WASEL. The intended website path supplies identity and selected merchant already verified by the company backend. The trusted handoff mechanism remains unverified under T005; accepting arbitrary identifiers from a browser or message is not that handoff.

| Questions | Answer or qualification |
| --- | --- |
| 1–2 | Website login identifies the merchant; company staff access and merchant selection are company responsibilities. For WhatsApp staff entry, support a menu of merchants or supplying a merchant identifier, checked through the integration against company-authorized access. Subsequently accepted: automatically select exactly one authorized merchant on WhatsApp when no explicit merchant was supplied. |
| 3 | Accepted: deny an unauthorized requested merchant rather than silently choosing another. |
| 4 | Accepted: guard against access being removed before entry, even though the user considers it unlikely. |
| 5–6 | Inspect the company's website selection behavior before choosing labels and how to distinguish merchants with identical names. No final menu layout or label format is approved. |
| 7 | Initially tentative ("ig"); subsequently accepted in the final three choices: actor ID, selected merchant ID/name, entry mode, order defaults and their sources, and check time. |
| 8 | Default field scope delegated to implementation judgment. Implemented currency, national-phone region, and delivery country with absent values explicitly unknown and sources paired with known values. |
| 9–11 | Accepted: use configured company defaults when merchant settings are absent. Initial deployment defaults are USD, Lebanese national-phone interpretation (`LB`), and delivery country Lebanon (`LB`). These are user-approved deployment settings, not verified Talabetak profile values or hardcoded reusable-core defaults. Explicit order values still take precedence. |
| 12 | Accepted: record whether each default came from merchant settings or company configuration. |
| 13 | Accepted: invalid supplied defaults fail context loading instead of silently becoming absent or falling back. |
| 14 | Accepted: if required merchant settings cannot be retrieved, wait before starting entry. Do not interpret lookup failure as absence of a setting. |
| 15 | Initially no preference; subsequently accepted the final failure categories. Both no authorized merchants and denial of a selected merchant use access_denied. |
| 16 | User expects login renewal to be company-owned and asks for clarification. No separate WASEL authentication-required result is approved. |
| 17–18 | Accepted: distinguish temporary dependency failure from invalid/incomplete company responses; include short safe explanations without raw responses or credentials. |
| 19 | Accepted after explanation: the company adapter handles brief, bounded retries for temporary account-lookup failures, then returns temporary unavailability if they fail. The user referred to question 18 when approving this recommendation; the immediately preceding recommendation concerned account-lookup retries. Attempt limits and timing remain open pending company constraints. An interface call does not necessarily equal one external request. This decision concerns read-only account lookup, not order-creation retry/reconciliation. |
| 20 | No preference on test implementation. Use focused contract tests and small synthetic test doubles when implementation is authorized; do not infer a request for a simulator or a real adapter. |

Company login/session renewal belongs to the integration/company system. WASEL needs a usable trusted handoff or an explicit integration failure, not a new login workflow. The user subsequently accepted the final context fields, automatic single-merchant selection, and failure categories, settling this contract before implementation. No separate authentication-required core result is added.

## Company requirements discussion

Accepted ownership clarification: the company is responsible for merchant-specific requirements and restrictions. Do not introduce a WASEL-owned per-merchant policy system. WASEL passes the verified merchant context through the integration and handles the company's validation/operation result. This does not establish whether a company has merchant-specific rules or how its API enforces them. Shared WASEL checks and replication/reuse of verified company order-entry checks for WhatsApp remain agreed. Company validation-only support remains unverified under T002.

### Company-validation contract answers — 2026-10-23 (preceded the authorized implementation below)

- Question 1: accepted for WhatsApp: unavailable required company checks block final confirmation and submission. The user clarified that the company website already performs company checks; that path needs WASEL's own checks rather than a duplicate company-validation call. Exact website/backend coverage and the trusted handoff remain unverified under T002/T005. This intended split does not exempt updated values from company enforcement before creation.
- Question 2: accepted: retain reliable errors and warnings from completed checks when other checks cannot run. Partial results must not claim complete validation.
- Question 3: accepted after explanation: company validation accepts an optional existing GeoResolution so the adapter can use available geographic assignments when supported. Missing or uncertain geography remains nonblocking; no Talabetak routing-dependent validation capability is assumed.
- Question 4: accepted: the company adapter owns brief, bounded retries for temporary validation failures. The user requested examples of when retries are needed. Attempt limits/timing and company-supported retry conditions remain open; no retry implementation is authorized by this discussion.

Follow-up scope correction: the user does not require every warning to appear in the final summary. Warning presentation belongs to later conversation/prompting behavior; the contract still distinguishes nonblocking warnings from blocking errors. The assistant introduced an unsupported scenario in which company validation suggests replacement values. The user rejected that scenario; do not add suggested-correction fields, a company-value replacement mechanism, or an extra approval interaction to this increment. Keep the contract to checking the supplied order and reporting problems/unavailable checks. These answers do not authorize implementation.

The user subsequently authorized implementation. The company-validation records and single port are implemented below. No company adapter, check execution, workflow, or change to OrderCaseFile is implemented.

## Instructions received during submission

Accepted: once submission is in progress, establish its creation outcome before processing a new instruction as a separate operation. WASEL must explicitly tell the merchant which operation will be processed; do not silently switch from creation to amendment. For example, a requested price change becomes an update if creation succeeds, using the normal update checks, full updated summary, and confirmation flow. If creation did not occur, communicate the applicable correction/create operation instead. If the new instruction is unclear, clarify its intended operation. An unresolved creation outcome is not permission to amend an assumed existing order or start a potentially duplicate create. This does not decide persistent queue storage or incomplete-input retention.

## Internal data mapping — reviewed boundaries

The agreed flow does not currently require changing the implemented draft or geographic result contracts. The user approved the revised case contract below; this does not verify company compatibility or implement conversation/checking workflows.

- Conversation/workflow context handles the current operation, relevant messages, pending question, and the merchant's explicit completion signal. It can describe missing/invalid details without weakening CanonicalOrderDraft's complete-snapshot contract. Exact storage and retention remain unresolved; no new persisted intake entity is decided.
- CanonicalOrderDraft holds complete, locally validated order details for the summary. Constructing it does not prove company validation, confirmation, or submission. Changed details produce a newly validated snapshot; timestamps alone are not a reliable confirmation version.
- GeoResolution remains a separate immutable geographic conclusion tied to address inputs. It is optional and nonblocking. Future workflow must preserve the need for operations review when no result is available. Actual address reasoning, coverage semantics, route timing, and company compatibility remain to design/verify; this review does not change the accepted resolved/locality/branch/route rule.
- Check results describe issues with the selected details, including affected fields where applicable, blocking versus nonblocking severity, and unavailable checks. Company-validation result types are implemented below; shared WASEL check orchestration remains future work. Results are not an independent authoritative order or proof of company acceptance.
- OrderCaseFile contains the selected complete draft/geographic result and optional confirmation/submission records; it does not flatten their business fields. The official company number lives on the case so company-owned creation needs no fabricated WASEL submission. A WASEL submission retains a separate immutable copy of submitted core inputs for later comparison/retry handling. Full conversations and history remain separate future records.

Accepted reference distinction: the stable order reference identifies the logical WASEL order, while a submission-operation reference identifies a particular confirmed creation request. Retries of that unchanged request reuse the submission reference. If details change after a definitively rejected creation request, a newly confirmed creation request receives a new submission reference while retaining the logical order reference. An unknown outcome must be reconciled first; generating a new reference is not permission to create again. External update operations also require their own correlation design when that workflow is specified. This adds no second case ID or batch ID. The merchant normally sees the official company order number after creation. Exact company support remains unverified under T007. The user subsequently approved implementation of the revised case model below; actual reference reuse/history remains future workflow work.

## Case contract clarifications — accepted

Accepted answers: distinguish a definite technical failure to create (`failed`) from company rejection (`rejected`) and unknown creation outcome (`unknown`); retain a short rejection/failure reason without raw API responses; bind confirmation to business details rather than timestamps, source references, or routing results; reference the actual confirmation message/website action; and preserve the exact outgoing request, including supplied routing fields, while submission is pending or unknown so retries do not change parameters. The implemented submission stores immutable core order/geographic snapshots and country context. Future adapters must separately preserve exact translated company parameters; no raw secret-bearing API payload storage is added.

Website-entered orders must receive WASEL geographic reasoning, which the user identifies as its most important contribution at this step. Do not assume every OrderCaseFile begins with a WhatsApp conversation or WASEL-initiated company submission. The approved case allows an official company number and available confirmation evidence without requiring a WASEL submission; timing and ownership are accepted below. Shared geographic processing is distinct from the channel-specific conversation. No website hook, remote update capability, or API behavior is verified.

Accepted intended website sequence: the company website/backend calls WASEL for shared checks, including geographic reasoning, before company order creation. After checks complete and submission-blocking issues are addressed, the company creates the official order; geographic uncertainty remains nonblocking. Website confirmation remains within the company entry path, not an extra WhatsApp interaction. This is agreed architecture, not a verified company integration. The revised contract supports an internal case for website orders as well as WhatsApp orders; actual record persistence and retention duration remain future work. Receiving the company order number after company-owned creation requires an explicit integration mechanism, still unverified.

## Implemented increment — OrderCaseFile

The user approved the revised field set and authorized model/tests/documentation implementation. `domain/cases.py` implements the three immutable records and `enums.py` adds SubmissionStatus. The case has `order`, required nullable `country_context`, optional `geo_resolution`, `confirmation`, `submission`, `company_order_number`, and UTC `created_at`/`updated_at`. Identity and operations-review/submission status are derived. It requires no new case UUID or batch identity.

Confirmation records actor/time/evidence and a versioned business fingerprint bound to the draft/merchant. Attempted WASEL submission requires matching confirmation, a supplied request UUID, a submitted order snapshot, and actual record time. Rejected/failed require reasons; accepted requires the top-level company number. Submitted geography matches the submitted snapshot/context independently of current geography. Event ordering and current-content matching are checked, not authenticated authority, transition history, or external truth.

Verification: 189 tests pass, including 79 new case-contract cases; Ruff lint/formatting pass. All four README Python examples pass. No original order/geo contract changes, dependencies, persistence, APIs, LLM calls, company rules, callbacks, or later-stage workflows are added. Incomplete retention under T001 and the unavailability fallback remain unresolved.

## Implemented increment — account-context contract

After the user accepted all three final choices, implemented `domain/accounts.py`, account enums/exports, and the single async `AccountContextPort.resolve_account_context(request)` Protocol interface in `ports/accounts.py`. Request fields are a trusted channel actor reference, source channel, and optional selected merchant; website/warehouse requests require the company-selected merchant. The reference is not credentials or proof of identity. Company-backed actor identity and selected merchant remain distinct, especially for staff entry.

Ready context requires actor ID, merchant ID/name, entry mode, explicit order defaults, and actual check time normalized to UTC. Each known default carries its merchant/company source; no hardcoded core currency or country is added. Ready results contain only context; merchant-selection results contain at least two choices with unique IDs; the four failure results require a safe reason and contain no context or choices. Failures are unrecognized sender, access denied, temporary unavailability, and invalid company data. Data validation checks supplied records, not identity, permissions, secret-free text, or external truth.

Verification: 253 tests pass (64 new), plus Ruff lint and formatting. Synthetic adapters demonstrate selection, explicit identifier checks, revoked access, website-selected merchant handling, and distinct lookup failures. Contract tests cover defaults/provenance, immutability, UTC/JSON round trips, invalid results, and using context with the existing order model. All five README Python examples pass. Existing order/geo/case contracts and dependencies are unchanged.

Real account lookup, company configuration loading/default resolution, authentication handoff, authorization enforcement, menu delivery, lookup retries, persistence, workflows, and simulator remain future work. The port documents their obligations without implementing them. Inspect real company website examples before deciding menu labels; obtain actual capabilities under T005. No LLM-powered behavior is added. Lookup retry limits/timing and incomplete-input retention remain open.

## Implemented increment — company-validation contract

The user authorized implementation after accepting optional geographic input and narrowing the scope. Added `domain/validation.py`, `ports/validation.py`, enums/exports, and 63 focused contract tests. The request holds the complete order, existing account context, explicit nullable country context, and optional matching geography; merchant, actor, and entry mode must agree. The result holds draft/input references, actual UTC time, execution/failure status, reliable errors/warnings, unavailable checks with explicit required flags, and safe whole-failure reasons. Derived company-check blocking does not itself authorize creation. Full-request fingerprint matching is conservative and includes metadata/account/geographic changes.

Verification: 316 tests pass, Ruff lint/formatting pass, and all six README examples pass. Tests use synthetic findings and a small synthetic adapter, not real company rules. Existing order/geographic/case/account contracts, dependencies, and case fields are unchanged. No live company check, retry, authentication, workflow, LLM behavior, suggested-value mechanism, extra approval, persistence, or later-stage capability is added. The three living documents, product README, and progress map record this contract completion (6 of 42). T001 and real company contracts remain open.

## Company-creation discussion and implemented contract — 2026-10-24

The user accepted structured input errors (reuse CompanyValidationIssue) and distinct denied authorization within rejected submission status. After explanation, the user accepted workflow-owned completion of required checks without passing the earlier validation report to creation. Lookup was scoped as a separate operation, whose contract is implemented below and may later be exposed as an agent tool. The later workflow controls creation retries and reconciliation; adapters do not hide repeat creation or lookup. This differs from the already accepted adapter-owned read-only account/validation retries. An access-denied result contains only a safe denial explanation, not order-validation findings. No extra merchant approval/submission step is added. The user explicitly authorized implementation after these choices were settled.

Implemented `CompanyOrderCreationRequest` and `CompanyOrderCreationResult` in `domain/creation.py`, `CompanyOrderRejectionKind` in enums, exports, and only async `CompanyOrderCreationPort.create_order(request)` in `ports/creation.py`. Request reuses complete order, trusted account context, confirmation, submission UUID, nullable country context and optional matching geography. It checks consistent actor/merchant/entry/confirmer and approved content without proving authority. Result reuses OrderSubmission for accepted/rejected/failed/unknown, frozen submitted inputs, reference, UTC outcome-recording time and safe reason. Accepted requires official company number; invalid_input requires blocking structured errors; access_denied contains no findings. Unclassified definitive refusal retains its reason without fabricated input/access categorization. Full-request fingerprint and matching check exact submitted inputs/reference/country and outcome timing; they do not prove idempotency, external events or current access.

Verification: 382 tests pass (66 new creation cases), Ruff lint/formatting pass, and all seven README Python examples pass. Existing record schemas/dependencies are unchanged. No company creation, adapter, authentication enforcement, intake, agent tool, lookup, retries, persistence or simulator executes. The dashboard separately tracks the verified creation contract, giving 7 of 43 items complete. Website creation remains company-owned; no duplicate WASEL submission is introduced. T002/T005/T007 remain unverified; retry limits/timing, unavailable/inconclusive lookup handling and the suggested operations fallback remain open.

## Company-lookup decisions and implemented contract — 2026-10-24

The user accepted choices 1, 3, 4 and 5, then accepted choice 2 after clarifying when lookup fires. The user subsequently said "Go on", explicitly authorizing the scoped contract increment.

| Choice | Accepted decision |
| --- | --- |
| 1 | Reuse the original saved creation request plus account context for the lookup operation. Preserve the original account snapshot when later context is obtained; require the same selected merchant. Current authorization remains company-owned. |
| 2 | No returned creation result is required. The future workflow triggers lookup after an unknown result or on resumption of an interrupted unfinished submission that may have reached the company. A prepared request alone or pending status while creation still runs is not a trigger. Reliable request/attempt retention remains future persistence/workflow work. |
| 3 | Include not_created only for definitive company evidence, explained safely. Empty search without verified completeness/visibility guarantees is inconclusive, not proof of noncreation. No outcome itself authorizes retry. |
| 4 | Keep denied access, temporary unavailability and invalid company data distinct from inconclusive evidence. Found requires a matching created order and its official company number. |
| 5 | The later workflow owns repeated lookup attempts, waits and limits. Adapters may perform company calls needed for one lookup, without hidden retry/polling loops or creation. Existing account/validation retry ownership is unchanged. |

Implemented immutable `CompanyOrderLookupRequest`/`CompanyOrderLookupResult` in `domain/lookup.py`, lookup status enum/exports, and only async `CompanyOrderLookupPort.lookup_order(request)` in `ports/lookup.py`. The result binds submission reference/full lookup-input fingerprint and actual UTC time. Found requires the official number and no failure reason; every other outcome requires a safe reason and excludes the number. Not_created reasons must describe definitive company evidence, including guarantees needed to rule out delayed visibility or later completion of the original request. Validation checks supplied structure, not evidence truth or safe text. Matching also checks evaluation time at or after original confirmation and lookup-context establishment. These checks cannot prove dispatch, identity, external correlation, permission or retry safety.

Reports remain separate from creation results, submissions and cases. No new lookup UUID, case fields, retry-advice fields, company payloads, general search, amendments or fabricated website submission history are added. A later tool can take a saved submission reference while trusted code obtains the exact request/context; no agent tool is implemented. A test demonstrates constructing a validated accepted case from found plus original inputs while leaving the earlier unknown result unchanged. History retention and that workflow remain future work. Not_created does not invent a creation rejection or technical failure.

Verification: 465 tests pass (83 new lookup-contract cases), Ruff lint/formatting pass, and all eight README Python examples pass. Existing schemas and dependencies are unchanged. Synthetic facts and a tiny test adapter only; no real lookup, company/LLM call, authentication enforcement, trigger, retry, persistence, recovery workflow or simulator executes. The three living documents, product README, T007 and dashboard are updated; the separate verified contract gives 8 of 44 whole-project items complete. T001, company guarantees, retry timing/limits and unavailable/inconclusive fallback remain open.

## Shared working convention — 2026-10-26

The workspace owner requested equivalent assumption-checking and small-increment behavior for both collaborators' agents, then authorized a private workspace repository and reversible cleanup of duplicate transfer exports. Root `AGENTS.md` is now shared outside the application repository. Its process follows the creation/lookup precedent above: inspect current code/accepted answers, explain purpose/inputs/outcomes/ownership/exclusions, challenge unsupported assumptions, settle meaningful unresolved yes/no choices, then implement the authorized increment. Accepted choices are not repeated as new questions, and routine implementation details do not require another approval. An explicit revised decision is recorded as superseding the old one; company facts still need company evidence.

`team_workflow.md` and `team_handoff.md` define the shared synchronization, published task ownership and exact application checkpoints. Both repositories stay independent, with root planning authoritative. This setup authorizes no new product behavior, company capability or proposed geographic operation. Process instructions are not technical enforcement or proof of peer agreement. The existing accepted contracts and remaining external questions are unchanged.

## Geographic-resolution operation discussion — 2026-10-26

Source: the workspace owner answered yes to all three interface questions in the geographic-resolution discussion on 2026-10-26, then requested all remaining assumptions. These are accepted future design choices, not implementation authorization or verified company capabilities.

1. The shared operation returns only the existing `GeoResolution`. Address edits and clarification remain with intake; this operation does not change the order snapshot.
2. Applicable company area definitions and permitted assignments arrive as a supplied snapshot for this increment. This does not add a company-data lookup operation or establish the snapshot schema, authority, completeness, applicability, or freshness.
3. The resolver may request additional geographic evidence through a replaceable dependency. The external evidence-provider interface remains a separate, narrow design; no provider, port name, model, framework, or agent count is selected.

These choices refine the existing accepted joint reasoning direction. They do not supersede nonblocking geographic uncertainty/failure, preserved original/clarified address text and supplied map links, company authority over mappings, or the existing result/fingerprint semantics. No geographic operation, company snapshot record, provider interface, or reasoning execution has been implemented. Real LLM calls remain required when reasoning behavior is implemented/tested.

The remaining discussion must settle material input, authority, uncertainty/failure, execution-limit, and verification choices before the contract is ready for implementation. Company evidence gaps remain under T002/T006; accepting an interface cannot answer them. The questionnaire answers below refine intended behavior but do not authorize product implementation. The contract is not yet ready to implement.

### Geographic essentials questionnaire — accepted answers, 2026-10-26

Source: the workspace owner's numbered answers in this discussion. "OK" accepts the stated recommendation; requests for explanation remain open. The earlier proposed question about a records-only implementation milestone was withdrawn by the assistant, and the user subsequently directed continuing the existing staged plan. Neither exchange authorizes implementation or settles a new execution scope.

| Question | Answer / intended behavior |
| --- | --- |
| 1 | Yes: a caller-established clarified address is the current wording; preserve original address as historical context and still consider relevant map evidence. The resolver does not establish approval for its own rewrite. |
| 2 | Yes: country may be derived from sufficient evidence when context is unknown. The user emphasized that country is usually omitted and should have a default. Existing accepted account/deployment defaults already supply merchant settings then configured company fallback, initially delivery country `LB`; no hardcoded reusable-core default is inferred. Missing user input is distinct from unknown context after defaults. |
| 3 | Accepted: conflict between supplied country context and address/map evidence remains unresolved, with context correction caller-owned. |
| 4 | Accepted minimum company snapshot direction: source references, optional mapping version, area names/descriptions, available aliases and permitted branch/route/zone assignments; do not invent missing identifiers or require polygons. Exact schema remains to define. |
| 5 | Accepted: integration establishes which company definitions/rules apply to the order, including any supported merchant/origin/service/date dependencies. Missing required applicability context leaves assignment unresolved. These dependencies are not asserted company facts. |
| 6 | Accepted after explanation: supplied company information distinguishes authoritative complete coverage from a partial selection. No match in a subset does not prove outside coverage; the completeness claim still requires company evidence. |
| 7 | Accepted after explanation: retain supported locality information and leave branch/route empty when no authoritative assignment information is available. General geographic evidence cannot supply the company's routing rule. This remains `unresolved / missing_mapping`, nonblocking. |
| 8 | Accepted after explanation: reject and report structurally malformed company-data input without silently repairing/dropping entries. This differs from valid data with missing mappings and does not reject the merchant's order. |
| 9 | Yes: external lookup is not mandatory when supplied address/company information sufficiently supports the conclusion. |
| 10 | Clarified and accepted: map links will often be absent. Neither absence nor an unusable link alone prevents resolution when the remaining address/evidence is clear. Use available information and follow the accepted intake clarification flow when the intended destination needs clarification. Preserve supplied links and do not claim unread evidence was checked. This rejects the assistant's proposed mandatory-map-evaluation restriction, not an earlier accepted rule; it does not authorize invented company assignments, silent destination replacement or ignoring an established conflict. |
| 11 | Accepted after explanation: a model-proposed landmark location deciding between destinations needs supporting information beyond model memory alone. The user clarified that the LLM judges the available evidence case by case; no fixed mandatory external lookup or second LLM follows from this. Reusable reasoning selects whether available evidence suffices, additional evidence is needed, or the intended destination needs clarification. Code still validates fixed contract and company-assignment constraints; the surrounding intake owns asking questions and address edits. |
| 12 | Accepted: optional lookup failure can still permit resolution if remaining evidence independently supports the result and no relevant unresolved conflict remains. Missing/unusable supplied links are handled under the clarified question-10 behavior. |
| 13 | Yes: resolved operation results reference company definitions and external evidence actually used. No invented references or raw-response fields are added to `GeoResolution`. |
| 14 | Yes: model/providers receive only information needed for geographic processing; unrelated customer/financial data and credentials stay out unless a concrete requirement establishes need. |
| 15 | Yes: configured time/call limits per evaluation; caller controls repeat evaluations. No indefinite polling or background work after return. Exact limits and dependency retry behavior remain open. |
| 16 | Yes: unusable model output after bounded handling uses `failed / lookup_error`, preserving supported partial information. Programming errors and cancellation must not all be disguised as expected geographic failures. |

The questionnaire's behavioral answers are recorded; this does not by itself finalize exact request/snapshot/provider schemas or authorize implementation. Model/provider selection, credentials, numeric limits, empirical test cases and external company evidence remain undecided/unverified. Existing nonblocking geography, result fields/fingerprints, preserved address/link inputs, company authority and real LLM testing requirements are unchanged. Destination clarification belongs to intake; uncertain company routing alone does not require the merchant to supply a branch/route or create a submission block.

## Remaining open decisions

Suggested fallback only: if submission and company lookup both remain unavailable after limited attempts, notify the merchant of the issue and send it to operations for follow-up. The user asked to retain this as a suggestion, not a finalized workflow requirement. Retry limits, follow-up ownership, and resumption behavior remain undecided.

- Company correlation/lookup and safe retry guarantees under T007; fallback if lookup itself is unavailable or inconclusive. The intended rejection/retry/reconciliation flow is accepted above.
- Incomplete-input retention under T001. Active conversation handling does not settle retention duration or persistence policy.
- Exact geographic logic, company validation contracts, authorization integration, and connection of website entry to WASEL before creation.
- Remaining whole-system questionnaire answers, including pickup and exception workflows.
- Remaining workflow/port/function contracts and any later model revisions. The case records and account-context, company-validation, company-creation and company-lookup records/ports are implemented; no later workflow is implied.
