# Core order intake discussion — 2026-10-23

## Accepted revision — explicit parcel classification, 2026-10-31

Source: the owner's classification-increment request. **Supersedes** the 2026-10-29
mandatory exact-weight intake requirement and provisional 10 kg test selector.
Exact weight is optional and validated if supplied. Use evidence-supported normal /
bulky_heavy / unknown; absent is unclassified. Ask “Is the parcel bulky or heavy?”
where needed. A sole assignment covers both categories; unknown dual-service routing
retains supported locality and stays unresolved/nonblocking for operations. Preserve
exact-summary confirmation and automatic synthetic submission guards. No category
inference from size/1X, fragility, price, merchant identity or numeric weight; never
manufacture kilograms. Older numeric evidence is retained, not reclassified. Old
require_weight is a no-op and old threshold settings are ignored. Company criteria,
size codes and API fields remain unverified. No paid/model/Google calls are authorized;
changed prompt/tool language acceptance remains pending. Earlier dated answers below
are history, not current policy. [Complete decision](parcel_service_classification.md).

## Owner-approved bounded explicit price conflict — 2026-10-31

Owner authorizes implementing the proposed uncited cross-field price-conflict
increment: compare explicit merchant prices, hold on conflicting amounts/units,
preserve independent fields/raw sources, and require clarification absent an
explicit correction. The finite implementation reuses the existing full-clause
price parser. Plain supported `تصحيح السعر ...` follows transcript order; final-
price wording/model flags alone are insufficient. Unsupported prose and general
old/new interpretation stay semantic-review concerns. The guard neither writes
price nor clears holds; valid cited repair and fresh summary/confirmation remain.
The historical pure-citation baseline is retained while current SYN-ORD-064
explicitly measures supplied context. [Evidence and limits](talabetak_candidate_baseline.md).

## PE1 price corrections are refused — finding, owner choice pending, 2026-11-16

Found after the MB1 live run ("wait, make the price 25 USD" refused). Checked directly
against `intake/grounding.py`; no code changed yet.

- **Fact.** Under the 2026-10-31 decision above, once a merchant message holds a clean price
  clause (for example "price 20 USD"), any later different price is held as "conflicting
  explicit price statements". Only a message starting with `تصحيح السعر` supersedes the
  earlier one. "make it 25", "price 25 USD" and "change price to 25 USD" are all refused, with
  a tight excerpt or a loose one. Answering the agent's follow-up question does not help,
  so the merchant cannot change a price in ordinary English or Arabic wording.
- **Second, smaller cause.** A cited excerpt with a comma between words ("wait, make…") is
  read as a number separator.
- **Proposed revision (PE1).** A price the merchant states in a later message, which the
  model cites as a correction, supersedes prices from earlier messages. Two different prices
  inside one message still need clarification. Currency conflicts, ambiguous separators and
  multiple amounts in one excerpt stay refused. Every change still produces a new full
  summary that the merchant must confirm. This supersedes "only `تصحيح السعر` follows
  transcript order" and "model flags alone are insufficient" for the cross-message case only.
- **Risk.** The model could label an unrelated later amount as a price correction; the
  merchant would see the new price in the summary before anything is sent.

**Accepted by the owner, 2026-11-16 ("Yes, change the rule").** PE1 revises the 2026-10-31
decision for the cross-message case as written above. Implementation authorized.

## PE2 — two amounts in one price clause: the model decides — accepted 2026-11-24

**Owner, 2026-11-24:** "Remove the rule that refuses two amounts in a 'price' clause. Keep the
checks that the number is in her words and the currency matches. The model decides what she
meant and asks if unsure." Found by the order-change live check: "السعر صار 35 دولار مش 20" and
"price 35 dollars, not 20" were refused by code although the model read 35 correctly
(`experiments/order-being-sent/results.md`).

- **Supersedes** PE1's "Two different prices inside one message still need clarification" and
  the 2026-10-31 hold, for amounts inside one price clause only: such a clause no longer makes
  the price unclear. The model's reading and its own question decide.
- **Kept:** the cited quote must be a bare price in her words (a quote with two numbers goes
  back to the model for a tighter one); currency conflicts and number separators ("1,000")
  inside a clause; different amounts in separate price clauses or messages without a cited
  correction (PE1); a new full summary and fresh confirmation for every price.
- **Risk:** a genuinely unclear clause ("price 21 or 25") is now caught only by the model and
  the second-model review, then by the merchant reading the summary.

## Owner-approved bounded foreign phone repair — 2026-10-31

Owner says go ahead on the five sanitized P2 bare country-prefixed formats, with
existing national handling preserved and ambiguity rejected. Keep a known region
required for unprefixed input; compare the regional parse with an exact valid
international interpretation of bare ASCII digits. Different valid E.164 values
require explicit `+`/`00`; no country inference from customer/address, new digit
repair or policy about ownership/reachability. Both phone fields share validation;
raw evidence remains unchanged. [Tests and baseline progression](talabetak_candidate_baseline.md)
record the bounded implementation, leaving phone requirements/company capability,
uncited price/routing misses, T006 and general intake acceptance open.

## Owner decision: compare geographic and company candidates — 2026-10-31

The owner directs the resolver to compare multiple company-area candidates against
Google evidence and permit follow-up Google searches about company candidates using
the full useful address context. A similar name or nearby landmark does not alone
establish identity; unresolved conflicts and supported partial information remain.
See geographic_search_investigation.md for implementation evidence and limitations.


## Owner decision: geographic relationships — 2026-10-31

The owner approves considering landmark location and relationships among clues,
with an applicable company assignment filled when its area is supported. Preserve
independently supported partial fields and keep genuine conflicts unresolved. The
implementation and validation limits are in geographic_search_investigation.md.


## Clue-based background resolver — owner direction, 2026-10-30

The owner accepts source-bound model extraction for company searches and clarifies
that Google receives relevant geographic context together, while details such as
floors should be omitted when not useful. This supersedes the earlier literal
full-address Google query description; the saved address remains unchanged. The
subsequent implementation and its live/controlled limits are recorded in
[geographic search investigation](geographic_search_investigation.md).


## Confirmed background increment verified — 2026-10-30

Reservation `1c9777a` closes for the bounded local/synthetic increment. Application
main `71a2f029250e9d0ab98b4792b6280e91c0b6d139` implements deferred intake/checking,
collection prompt, revision-protected geographic attachment, evaluation_incomplete
reason and durable synthetic jobs using existing submission claims. Workspace main
contains host composition, paid probe, regressions and paired evidence. Same intake
owner; sequential main, no branch/delegation/deployment. Original workbook preserved.

Verified: 1,497 application tests, eleven README Python examples, application Ruff,
55 host tests, 54 fixture assertions and changed-host-file Ruff/format pass. Offline
sdist/wheel build includes new runtime and prompt. Dashboard source/export embedding,
JavaScript syntax and 32/64 totals pass. Broader host-directory lint exposes existing
import-order errors in untouched historical probes/tests; no unrelated fixes included.
Initial full-suite failures were sandbox loopback restrictions; permitted rerun passed.

Focused real Luna collection/summary/confirmation accepts the supplied broad
Tripoli/جبل محسن address with invented host identity/phone and no pre-confirmation
geographic calls/questions. The queued job then uses real geographic reasoning to
resolve جبل محسن، طرابلس / TRI-WH1 / TR05 and completes one simulated company creation
and recording notification. Original intake ledger US$1.121221920 reserved; no new
allowance/provider. Full transcripts and runtime databases stay ignored. This is one
live model example, not general acceptance or real company/channel delivery.

Fresh explicit mode preview http://127.0.0.1:8780/ uses ignored persistent background
files; root/config HTTP 200, no new model call from HTTP inspection, no visual browser
QA. Old previews/sessions preserved. Unexpected job errors block; automatic blocked-job
and notification recovery, real adapters, safe creation retry orchestration and
amendments remain later work. See [complete evidence and later items](confirmed_background_increment.md).
Both real storage permission and Talabetak payload/mapping/creation guarantees remain
unverified. Read actual workspace publication SHA from Git; no self-reference invented.

## Confirmed-order background processing — reserved, 2026-10-30

Owner authorizes implementation after accepting required-field intake, immediate
WASEL-save acknowledgment, later company-outcome notification, and separate
post-confirmation amendments. Geographic technical failure exhausts bounded
recovery then travels as unresolved with supported partial fields and an internal
failure reason. Preserve approved retry/fallback bounds; never blindly recreate
an uncertain company submission. No automatic cancellation/replacement.

Owner: this intake chat, sequential main in both repositories. Bases workspace
`7c43ee3`, application `287a5f2`. Implement in coherent verified increments: intake
without geographic questioning/wait; durable confirmed-order handoff; internal
geography and combined synthetic company submission/outcome. Validate code guards,
restart/concurrency/failure paths and real model behavior within existing ledgers.
No deployment, new budget/provider, real-company capability claim or raw export
publication. Preserve source workbook and older running sessions. Record external
payload/storage/mapping and amendment gaps for later.

## Revised intake and background geography direction — owner, 2026-10-30

The owner revises the earlier model-led geographic conversation, address challenge
and immediate post-confirmation submission direction. This is accepted product
direction, not implemented behavior or authorization to begin a product increment.

- Intake interprets merchant input into order fields, invokes deterministic checks,
  asks only for missing or invalid required fields, presents a summary and waits for
  confirmation. Valid positive weight remains required for every order. The address
  must be present and valid text; preserve it as supplied, without asking for extra
  geographic detail or waiting for geographic resolution before confirmation.
- After confirmation, save the order in WASEL. Run geographic resolution internally
  in the background, then send the order and geographic result to Talabetak in the
  background in one handoff. Resolved results include the supported geographic
  fields; unresolved results include the unresolved status and all supported partial
  fields, leaving the rest unset. Talabetak operations handle unresolved orders within
  Talabetak. WASEL sends no separate operations message. Owner clarification,
  2026-10-30, supersedes wording that implied a separate WASEL review delivery.
  The external handoff and company creation capabilities remain unverified.
- Both inside and outside Beirut, identify the supported company area, branch and
  route. Beirut requires enough evidence to identify the applicable area and route;
  apply the normal/bulky distinction there. Outside Beirut, a town/area can be enough
  and the same route handles both package types. Use the most specific area supported
  by the complete address, geographic evidence and company reference; a broader place
  can be context for a distinct narrower area. Do not guess a route from similarity.
- This supersedes the earlier merchant-facing geographic challenge, pre-summary
  geographic dependency and automatic submission immediately on confirmation as
  target behavior. Existing code and synthetic tests still implement the earlier
  flow. Earlier accepted required-weight policy is unchanged. Test mappings and the
  provisional 10 kg threshold do not become verified company rules.

Open design questions include handling technical failures and incomplete outcomes,
the external payload contract and Talabetak handling of unresolved orders,
background persistence/recovery and merchant-facing status. T001 still governs
incomplete-input retention; permission to save confirmed real orders and company
API, review, mapping and safety capabilities must be established separately.
No completeness or implementation claim follows from these decisions.

## Search before further locating questions — 2026-10-30

Owner asks that the agent investigate the supplied place rather than repeatedly
request details. Export inspection confirms zero lookups across three turns; this
was skipped model tool choice, not a Google failure. The host now previews an
unresolved-address proposal and requires one read-only lookup when source clues
exist and their locating context has no attempt. Luna forms the query. It then
returns the final proposal from actual evidence; no automatic place selection or
completion. This supersedes optional search before another generic locating ask.

The existing three planning/six model-start bounds remain. A prior correction that
leaves insufficient planning space fails visibly, without an extra call. Context
fingerprints include country/address/map/distinct locating observations, not
unrelated fields or repeated source IDs. Empty/unavailable attempts do not cause
an unchanged automatic retry. Cancellation and already selected supported places
skip the handoff. No message taxonomy, budget/provider/transport-policy change or
new runtime module. The application prompt and experimental host/tests changed.

1,388 app tests, 29 host tests and 54 assertions verify bounded wiring. A focused
real address-only replay searched and returned one candidate without selection or
completion; full intake acceptance remains incomplete. Initial extraction,
question/selection meaning, saved-change wording and long-context completion gaps
from the prior increment are not closed by this fix. See
[exact evidence and limits](search_before_clarification_increment.md). Dashboard
scope remains 30/62; broad language/geographic items stay incomplete.


## Model-led contextual intake — 2026-10-30

The owner explicitly approved sending the existing invented fixture name/phone to
Luna for completion/approval verification; Google receives only necessary place
queries. Non-address facts in the bounded probe are locally validated fixture
preconditions, not an initial extraction claim. This narrower authorization
resolved an earlier automatic review rejection; no bypass or new allowance.


The owner authorized this redesign with “ok, let’s go”. This supersedes active
fixed collection replies and narrow dialogue classification. Luna reads the
visible conversation, chooses read-only geography or source-evidenced changes,
and writes the reply from actual accepted results. `intake/tools.py` defines
lookup arguments and the active decoder. Code retains source/value/country,
completion and exact-summary approval checks. Model wording remains probabilistic.

At most three planning calls/two lookups run, with one local validation correction
inside that limit and the existing six-model-start ceiling. No transport retry,
model/provider, budget or company policy changed. Prior presented findings require
matching presentation IDs and current merchant evidence for selection. Selection
stores the supported map link but cannot finish an order or approve a summary.
Repeated references add no address text. Address changes clear selection metadata.
Legacy typed assessor/dialogue fields and reply helpers remain compatible but are
not active host dependencies. Final complete-order checking and integrated optional
submission/reconciliation remain; preview has no submitter and simulated company.

The 48 KB ceiling remains. Replies use full visible conversation and settled
state without duplicate planning exchanges or derived check-request/draft copies.
Semantic review factors repeated structures into lossless shared-value references,
retaining every source/history entry and the original input fingerprint. No silent
message truncation is used. Original ledgers, privacy/evidence/time/output limits
and the geographic final-reply guard remain.

See [implementation, actual live failures and limits](contextual_intake_increment.md).
Current offline result: 1,388 app tests, 21 host tests and 54 fixture assertions
pass, along with Ruff, eleven README examples, packages and dashboard structural
checks. The latest authorized seven-turn real replay **fails** initial retention,
question/selection semantics and completion/approval context size (57,110/66,274
bytes). No full live pass or reliable contextual intake release is claimed.
Conversational state exposes latest audit plus outstanding-field evidence; full
history stays with semantic review. Offline guards do not establish broad accuracy. Initial extraction, completion
interpretation and natural wording have failed in real attempts and stay recorded.
Broad language/geographic acceptance, production mapping authority, T001/T007 and
real channels/company remain open. Dashboard scope stays **30/62**.


## Intake-to-submission connection accepted — 2026-10-30

Owner approved execution of the consolidation prompt with the eight review revisions.
This supersedes the earlier intake-only exclusion of an optional submission handoff
and the requirement to keep completed intake/reconciliation on separate task branches.
Reuse the full conversation confirmation/readiness gate and a shared existing SQLite
review/submission database. Keep incomplete inputs/transcripts transient and real-data
storage disabled. Submit automatically after trusted confirmation with no second
merchant command. Close intake when submission starts; later instructions/amendments
remain deferred. Use one pure en/ar outcome formatter plus minimal existing-conversation
wiring, without new services/ports/tables/schema versions. Distinguish company evidence
from local persistence/application and messaging acknowledgment. Never infer creation
retry authority or real channel/model/company acceptance from offline verification.
Per-instance reporting attempts are not a durable outbox or restart delivery guarantee.


## Bounded reconciliation implementation — 2026-10-29

Accepted eligibility/ownership answers below were recorded before product edits in `9dc5afe`. Application `a6457100d38283cba47571f1814a358ac36608b0` now implements the [bounded contract](confirmed_order_reconciliation_increment.md): saved-unknown-only eligibility; one durable claim with concurrent-state reads; separate established lookup context and exact prepared request; one lookup with full binding/chronology validation; found case application with explicit provenance while preserving original creation evidence; authoritative noncreation separate from rejected/failed and retry authority. Failed/uncertain saving preserves valid observed official numbers; case conflicts retain evidence without overwriting another revision.

All 1,077 tests (67 new), lint/format, README examples, offline packages and built-wheel loopback demonstrations pass. Local synthetic verification does not establish company guarantees under T007. Interrupted/denied/inconclusive investigations stay blocked **temporarily**, as the owner explicitly directed; safe recovery through a separate protocol remains future required work. Unfinished creation, repeat investigations/result reapplication, safe retries, later instructions/amendments, real integrations and T001/T007 are not completed. Earlier pending-policy text describes historical checkpoints and is superseded by explicit accepted answers and this result.


## Bounded reconciliation execution accepted — 2026-10-29

Owner explicitly accepts one durable reconciliation claim per submission; concurrent callers read existing state. Interrupted, denied and inconclusive investigations remain blocked for this increment. The owner emphasizes this is a temporary safety restriction: a separately agreed safe-recovery protocol is required later. Together with the accepted saved-unknown-only eligibility, the [inspected execution contract](confirmed_order_reconciliation_increment.md) is ready for implementation. No timeout/liveness assertion, takeover, automatic repeated lookup, creation retry or T007 guarantee is inferred. Earlier pending notes are superseded by these answers.


## Bounded reconciliation — eligibility accepted, ownership pending, 2026-10-29

The new owner inspected the completed submission implementation and proposed [one bounded reconciliation operation](confirmed_order_reconciliation_increment.md). The owner answered “Yes — saved unknown only (recommended)” on 2026-10-29: this slice is restricted to durably saved unknown creation results, leaving all unfinished claims blocked. The second question remains pending: one durable lookup claim per submission without replay after interruption/restart or failure. No acceptance of that ownership policy is recorded. These scope proposals preserve eventual interrupted recovery and existing lookup authority/finality semantics; they do not supersede that requirement or establish company guarantees. Proposed found application preserves the original creation report/history with lookup provenance; authoritative noncreation remains separate from rejected/failed and grants no retry authority. No product edit has occurred.

## Confirmed-order submission execution decision — 2026-10-28

Successor owner accepted the [first-attempt execution contract](confirmed_order_submission_increment.md#accepted-execution-slice--owner-answers-2026-10-28): one initial call after confirmed durable ownership and exact frozen inputs; no resend of unfinished claims; preserve unknown/interrupted outcomes; return observed acceptance/official number with an explicit nondurable-result/reconciliation warning if saving fails. Owner explicitly deferred lookup execution to the next increment. Eventual reconciliation remains required; no retry/polling policy, company guarantees or T001/T007 answers are inferred. Existing reviewer evidence remains gated on current noninvalidated checks with no invented expiry. Intake ownership and in-flight instruction/amendment separation remain unchanged. The accepted slice is implemented at application `2b5b182cc5e1a1a87e67841e33115112f022546c`: 53 new integration cases and all 1,010 tests pass, with Ruff, README examples, offline builds and built-wheel demonstrations. The current handoff records exact scope, durability limits and deferred reconciliation.

This records agreed intended behavior and the resulting Stage 0 contracts. CanonicalOrderDraft, GeoResolution, and OrderCaseFile (with OrderConfirmation, OrderSubmission, and SubmissionStatus) are implemented. The user explicitly authorized the revised case contract after this review. Account-context, company-validation, company-creation, company-lookup and geographic-operation input/interface and complete-case storage contracts are also implemented. Small complete-order checking, structured single-order review/confirmation and bounded synthetic initial submission workflows are implemented; lookup/reconciliation execution and live integrations remain incomplete. Company capabilities remain unverified under questions_for_talabetak.md.

## Accepted bounded source grounding — 2026-10-30

The user's grounding task authorizes the finite deterministic c06/r06 fix within existing intake, with unsupported/ambiguous evidence held for clarification and exact raw provenance preserved. Decimal numeric equality is accepted: 18.45 citing 18.4500 passes; implementation preserves the first cited scale. No monetary thresholds, inferred company rules, currency conversion or sender-phone assumptions. Delivery instructions retain the existing address carrier rather than adding the experiment's flat slot. Per-field evidence refusal retains an invalid hold and independent valid updates; shared interpretation references remain atomic. User later authorizes the bounded handoff after progress checks and one explicit pause-only message; the interrupted source-price chat acknowledged pause, while completed separate repair remains preserved. See [actual implementation, evidence and remaining limits](intake_grounding_increment.md). General linguistic/semantic acceptance and T001/T007 remain unresolved.

## Accepted repair: questions are not delivery facts — 2026-10-29

Owner authorized “let’s work on a fix” after reviewing the captured clarification loop. This supersedes automatic promotion of generic address_evidence into clarified_address. Evidence observations remain chronological context; accepted field changes and explicit address_statements retain source-evidenced locating facts/uncertainty. An ordinary question is not an address addition, correction, confirmation or statement that no further detail is available. Current-message evidenced dialogue classification uses the existing proposal call; no new classifier call or phrase list.

A location question about a suggested place receives available source-derived candidate information/map links, or an explicit inability to retrieve it. “I do not know whether that is the place” asks for another useful locating clue instead of repeating the candidate question. Candidate information never silently becomes the delivery destination. Completion, explicit-no-more-detail fallback, final routing/checking/summary/approval, budgets/provider/retry limits remain unchanged. See address_dialogue_repair.md for verified scope and remaining model-quality limits.

## Accepted revision: address assessment during collection — 2026-10-29

Owner said “ok implement” after accepting all four improvements: retain every source-evidenced clarification (including uncertainty), derive save acknowledgements from accepted state changes, investigate named places during collection through a separate bounded address-only operation, and ask naturally whether anything remains before explicit completion. This revises the previous collection-only adequacy bottleneck and deferral of this narrow landmark fix. It does not authorize early routing, automatic completion, summary approval or company creation. Original address, full-order gates, explicit-no-more-detail fallback and existing routing/weight rules remain.

The immutable partial request carries original/clarified address, map, trusted country and chronological source observations, including grounded question options when answering a place question. Sufficient/needs_detail/ambiguous/unavailable results bind the whole request. Evidence failure does not label an address invalid. Current sufficient results can satisfy address adequacy; unavailable leaves an existing intake judgment intact and can retry on a later turn. Source observations and acknowledgements still depend on the model identifying relevant source excerpts; broader semantic extraction accuracy is unresolved.

Implemented/verified boundaries and actual failures are in address_collection_increment.md. The user explicitly approved replaying the attached synthetic conversation through Luna and Google after automatic review requested that narrower permission. No real-customer retention or new usage allowance is inferred.

## Model selection revision — 2026-10-29

Owner explicitly requests Luna instead of Gemini across current flows, superseding the Gemini primary/geographic selection and earlier intake-only experiment. Active endpoint is GPT-6 Luna/Azure for intake/reply/audit and geography. Original budgets, guards, company/reference rules and limited test scope remain. Requested-field answers retain completion using no_change; current-message intent evidence is still required for actual intent changes. The runtime instruction now states that rule explicitly after a real Luna violation. See current handoff for actual verification and remaining context/quality limits.

This records agreed intended behavior and the resulting Stage 0 contracts. CanonicalOrderDraft, GeoResolution, and OrderCaseFile (with OrderConfirmation, OrderSubmission, and SubmissionStatus) are implemented. The user explicitly authorized the revised case contract after this review. Account-context, company-validation, company-creation, company-lookup and geographic-operation input/interface and complete-case storage contracts are also implemented. Small complete-order checking and structured single-order review/confirmation workflows are implemented below; other workflows and live integrations remain incomplete. Company capabilities remain unverified under questions_for_talabetak.md.

## Geographic/intake implementation evidence — 2026-10-29

The accepted routing/weight choices below are now implemented in the configured local intake host and actual geographic composition. See [verification, budgets and limitations](geographic_intake_integration.md). Generic order weight stays optional; configured intake requires it. This supersedes older unimplemented-policy and unresolved-permission descriptions. Production authority, broad acceptance, T001 and real company/channel integration remain open.

## Geographic/intake composition — accepted answers, 2026-10-29

Owner authorizes the implementation direction after asking for remaining blockers. Answers in this chat: **yes**, use legacy group Beirut as the Beirut test scope; **yes**, Talabetak external-processing approval is confirmed (owner report, dated 2026-10-29). Preserve minimal provider inputs and existing configured providers/data restrictions. This covers the company area/route reference; it does not settle T001 or authorize retaining real customer conversations. Use invented/nonprivate customer inputs for development.

After the owner requests explanation of 27 normal-only Beirut-group areas, further inspection finds all 27 already use Cars/WH2. Owner then explicitly accepts: **an area with one listed assignment uses that route for all weights**. This supersedes the proposed heavy-order unresolved fallback for those areas. Where both normal/bulky assignments exist, total weight >10 kg selects bulky and positive <=10 kg selects normal. Weight remains required for every order. Legacy grouping and threshold remain explicit replaceable test assumptions, not verified production boundaries/rules.

The scoped increment is configured intake weight enforcement, trusted curated reference loading/service selection, actual geographic/checker/review composition and local host wiring. Preserve original/clarified inputs, source/version binding, meaningful destination clarification, partial/unresolved nonblocking geographic results, correction invalidation and exact-summary confirmation. A bounded local candidate shortlist is partial evidence; no-match cannot establish outside coverage. Reconcile completed published geographic implementation with intake under a shared-main reservation; no automatic main product merge, company submission, live WhatsApp, model swap, new budget, final30 or full benchmark rerun. Real model wiring tests are required under the existing ledgers before claiming the connection works. The owner has answered the material behavior questions; do not add another general implementation approval step.

## Owner-curated routing test reference — accepted and prepared, 2026-10-29

Source: owner directs an independent working copy, removal of warned entries, lowest-numbered route for conflicts, and removal of unnecessary columns. This supersedes the earlier Achrafiye-only proposal and restriction on choosing other draft routes for local testing. It does not establish Talabetak's production policy. Apply warnings first: exclude all assignments for any area/context with a nonblank Check cell; then choose the lowest numeric ordinary-route suffix within its family/warehouse, keeping bulky assignments separate. No arbitrary name merging or geographic boundary inference is accepted.

Prepared local `wasel-routing-test-v1`: 248 warned areas / 257 rows excluded; seven retained conflicts reduced by seven rows; 2,525 areas / 2,661 assignments remain, including 136 bulky rows. Beirut Central District is excluded by its warning. The compact sheet keeps area, legacy group, service, warehouse code/name and route ID/name; JSON/audit retain source hash/row lineage and partial-coverage/test-override labels. Working data and export stay ignored under `scratch/routing-data/`, with reusable sanitized tools in `experiments/routing-reference/`. Use the curated JSON for subsequent test integration, not the original source; a missing/excluded match remains unresolved, never outside coverage. At that preparation checkpoint the all-order weight and >10 kg test rules were still unimplemented. The data preparation itself made no product/provider call; subsequent implementation evidence is recorded above. Full integration scope now uses this curated test reference; implementation/provider/data-processing boundaries still require the scoped increment described in `geographic_intake_integration.md`.

## Routing clarification and provisional test rule — 2026-10-29

Source: the owner reports new Talabetak clarification in this chat. Record this as owner-reported company information, not direct API evidence. Beirut areas have at most two routes: one normal and one bulky. Areas outside Beirut have one route. Merchants supply weight during order entry, and company rules determine bulky eligibility. This supersedes the earlier proposal to choose between multiple normal routes by workload for the working design; it does not rewrite the observed draft workbook or verify its active version.

Owner's bounded Achrafiye example: normal uses `BM01` / `BEY-WH3`; bulky uses `BC12` / `BEY-WH2`. The owner said to use these for our case; this is not a corrected full company mapping. Do not retain BM03 as an alternative normal route in this working example, and do not choose routes for other conflicting draft rows without corrected mappings.

Follow-up source: the owner explicitly permits assuming weight per order and choosing a replaceable number for testing. Agent-selected provisional rule under that authorization: total order weight **greater than 10 kg is bulky**; a positive weight **at or below 10 kg is normal**. Exactly 10 kg is normal. Both per-order interpretation and 10 kg are test assumptions, not confirmed company rules. Keep the threshold and rule ownership in company configuration/policy when implemented, not in the reusable geographic model or LLM judgment. No product configuration or behavior is implemented by this note.

Intended responsibility: resolve the destination area from address/evidence, then use applicable company mappings and company parcel rules to determine route/branch. The geographic model must not invent eligibility or choose by historical volume. Outside Beirut, the reported single route does not change merely because the test weight exceeds the bulky threshold; the actual route/branch still needs an applicable mapping.

Existing code fact: `CanonicalOrderDraft.weight_kg` is optional and, when supplied, must be positive. The current geographic model input excludes parcel weight. Later owner correction, 2026-10-29: "no, always ask for the weight". Accepted intended intake policy now requires valid positive total order weight for every order, including outside Beirut. Ask for missing/invalid weight; do not ask again when valid weight is already supplied. Missing/invalid weight prevents intake readiness for checking/full summary/confirmation; do not silently classify it as normal. This supersedes the earlier optional-intake/missing-weight policy gap. The reusable draft schema remains optional in current code; no schema, runtime guard or geographic input contract changed. Before product work, company-defined Beirut membership, the corrected full mapping and integration IDs still need resolution. Tests may use supplied valid total weights meanwhile; no tests/model calls ran for this record. Existing nonblocking geography and geographic implementation/evaluation pause remain unchanged. T002/T006 retain actual company-rule and API gaps.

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

These choices refine the existing accepted joint reasoning direction. They do not supersede nonblocking geographic uncertainty/failure, preserved original/clarified address text and supplied map links, company authority over mappings, or the existing result/fingerprint semantics. At the initial discussion no geographic operation, company snapshot record, provider interface or reasoning execution was implemented; the subsequent Stage 0 implementation is recorded below. Real LLM calls remain required when reasoning behavior is implemented/tested.

The remaining discussion must settle material input, authority, uncertainty/failure, execution-limit, and verification choices before the contract is ready for implementation. Company evidence gaps remain under T002/T006; accepting an interface cannot answer them. The questionnaire answers below settled intended behavior. The user subsequently authorized implementation after choosing to continue the existing staged plan; the completed Stage 0 scope is recorded below. Execution/provider choices and company evidence remain open.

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

The questionnaire's answers alone did not finalize schemas or authorize implementation. Subsequent explicit authorization and the implemented request/snapshot representation are recorded below; the separate provider contract remains open. Model/provider selection, credentials, numeric limits, empirical test cases and external company evidence remain undecided/unverified. Existing nonblocking geography, result fields/fingerprints, preserved address/link inputs, company authority and real LLM testing requirements are unchanged. Destination clarification belongs to intake; uncertain company routing alone does not require the merchant to supply a branch/route or create a submission block.

## Implemented increment — geographic operation contract, 2026-10-26

Source of authorization: after accepting the geographic essentials and clarifying case-by-case LLM judgment, the user said "ok implement what needs to be implemented if any". The user had directed continuing the existing staged plan. This increment therefore completes Stage 0 request/company-snapshot records, deterministic result checks and one interface; it does not complete Stage 1 reasoning. Published workspace task reservation `e109047` before application edits; bases were application `51a9afb` and workspace `2d44945`.

Added `domain/geographic_resolution.py`: `CompanyGeoAssignment` has optional branch/route/zone IDs with at least one supplied value; `CompanyGeoArea` has a unique source-entry reference, name, optional description/aliases and assignment combinations; `CompanyGeoSnapshot` has nonempty source references, scope description, explicit strict `coverage_complete`, optional version and areas; `GeoResolutionRequest` reuses complete order, explicit nullable country context and optional snapshot. These are routine representations of accepted inputs, not company rules. Empty available data and genuinely absent mappings are permitted; failed retrieval is reported before invocation rather than encoded as an empty successful input. No loader, arbitrary policy dictionary or per-merchant rule system is added.

`GeoResolutionRequest.accepts_result` checks existing address/context binding, supplied mapping version, resolved-country consistency, routing supported together by a referenced assignment, and complete scoped coverage/source reference prerequisites for outside-coverage claims. It does not interpret locality text or prove geography, authority, applicability, exclusion, actual evidence use or freshness. Matching still does not bind company definitions; reevaluate after relevant changes. `CompanyGeoAssignment.supports` treats absent mapping IDs as unknown, never as permission to invent them. Both helpers enforce supplied consistency only; failed checks do not invalidate the order or authorize submission.

Added one async `GeographicResolutionPort.resolve_geography(request) -> GeoResolution` Protocol and package exports. Its obligations preserve accepted joint reasoning, original/current clarified text and links, optional maps evidence, case-by-case LLM evidence judgment, caller-owned clarification/edits, nonblocking missing/uncertain geography, company mapping authority, necessary-only dependency input and bounded evaluation. Exact provider interface, execution limits/retries, model/provider choice, real LLM evidence, configuration loading, conversation/persistence and company/operations integration remain incomplete. Existing domain schemas and dependencies are unchanged.

Verification: 524 tests pass (59 new geographic-operation cases), Ruff lint/formatting and nine README Python examples pass. Synthetic facts and an interface test double only. Existing case, company validation/creation and specific-creation lookup records accept supported results across all three entry channels. No LLM-powered behavior executes, so no LLM calls were used to claim reasoning success. All three living documents/product README reviewed and updated; a separate verified contract item makes the progress dashboard 9 of 45 while reasoning/provider execution remain incomplete. T001 and external T002/T006 gaps remain unchanged.

## Geographic evidence-provider discussion — settled, 2026-10-26

Source: the workspace owner's six numbered responses to the evidence request/results proposal. The follow-up answers "3)yes" and "6)ok" settle the final choices. The earlier request to implement geographic evidence request/results authorizes this Stage 0 increment. These decisions establish no external provider capabilities.

| Question | Answer / qualification |
| --- | --- |
| 1 | Conditional yes: when address and map link are both supplied, consider both. Clarification: this is the resolver's combined assessment, not a restriction to only one source. Individual evidence requests can each search text or inspect one link. Existing accepted behavior still permits proceeding from sufficient other information when a link is absent/unusable; do not claim an unread link was inspected successfully. |
| 2 | Rejected the proposed country-hint-only behavior. Accepted user direction: a supplied country restricts the geographic lookup; a Lebanon-scoped lookup must not search/return another country as an ordinary matching result. The earlier hint-only proposal was not an accepted decision. Defaults remain caller/deployment-owned, and previously accepted unknown-country inference and country-conflict handling are unchanged. Actual adapter ability to enforce scope is unverified; unsupported scoping must not be presented as a successful scoped lookup. |
| 3 | Accepted after explanation: return multiple relevant intermediate findings up to a caller-supplied limit. They expose ambiguity for reasoning/clarification, not multiple final destinations. GeoResolution remains one conclusion with no candidate list. |
| 4 | Accepted: distinguish completed lookup (possibly zero matches), unsupported lookup/input, temporary unavailability and unusable provider data. Empty search is not proof of nonexistence or outside company coverage. Exact enum/field names remain routine representation choices. |
| 5 | Accepted: preserve reliable findings from a partial failure and mark the report incomplete with a safe explanation. No completed-lookup claim when part failed. |
| 6 | Accepted after explanation: provider means the external geographic source; adapter means the WASEL connector. The adapter owns brief bounded retries of the same temporary read-only transport failure, inside the resolver overall budget. The resolver chooses different/additional evidence searches; its caller owns full geographic reevaluation. This supersedes the unaccepted resolver-owned transport retry proposal. |

Contract scope: immutable minimal text-or-link request with explicit nullable country scope and positive result limit; source-referenced findings; UTC report timestamp; completed/incomplete/unsupported/unavailable/invalid-data outcomes; request binding and deterministic country/count checks; one async evidence interface. Known-country findings must have supported matching country information, never a country copied merely from the request. A conflicting link cannot be silently retargeted. Provider evidence does not supply company routing assignments. Both entry channels use the shared resolver; intake retains clarification and editing. No live provider/model, retries, orchestration, storage or company mapping is implemented in this increment. Numeric budgets, actual APIs and real reasoning evaluation remain later work. Records cannot prove geographic truth, source safety or freshness.

## Geographic evidence contract — implemented 2026-10-26

Implemented the settled Stage 0 records/interface in `domain/geographic_evidence.py` and `ports/geographic_evidence.py`, exported with `GeoEvidenceStatus`. Exactly-one text/link input, explicit country restriction and positive limit, immutable referenced findings, UTC reports, outcome/partial-failure consistency and full request/country/count matching are covered by 61 new synthetic cases. All 585 tests, ten README examples and Ruff checks pass. Dashboard source/export track 10 of 46, keeping real retrieval and reasoning incomplete. No old order/case/GeoResolution schema or dependency changes; no network, retries or LLM executes. Numeric budgets/propagation, source choice/capabilities and live evaluation remain open; T001 and external company questions are unchanged. Living documents and product README record the boundary; source/time/fingerprint validation is not proof of geographic truth or freshness.

## Complete-case storage discussion — accepted scope, 2026-10-26

Source: the owner replied "ok" to the three numbered scope questions in the next-Stage-0 discussion. The proposal explicitly separated design acceptance from implementation authorization. At that point no product implementation was authorized or reserved.

Subsequent authorization — 2026-10-26: the owner explicitly said "implement" after the scope was recorded. This authorizes the contract/test increment above, not a durable adapter, history or recovery execution. The task reservation records the base commits before product edits.

| Choice | Accepted decision |
| --- | --- |
| 1 | Define the complete-case storage contract and focused tests first; implement a durable adapter separately. |
| 2 | Replacement requires the previously read storage revision; reject stale writes. Storage revision is separate from order identity, confirmation fingerprints and submission references. |
| 3 | Expose the latest case snapshot only. Prior-version history has a separate future contract. This does not decide physical deletion, retention duration or audit policy. |

Proposed operations: create a validated existing `OrderCaseFile` only if its draft UUID is absent; load by UUID within trusted merchant scope; replace a validated case with the expected storage revision. Reuse nested records and keep storage metadata in a small wrapper. Distinguish success, scoped not-found, duplicate creation, revision conflict, unavailable storage, invalid stored data and uncertain write acknowledgment. Uncertain acknowledgment is not proof of failure or permission for a blind repeat. Malformed caller input fails validation; cancellation and programming errors remain visible. Exact type/method names remain implementation details, not company capabilities.

Storage preserves snapshots and checks supplied identity, merchant scope and revisions. Trusted workflows establish authorization, business transitions and save timing. The company remains authoritative for official creation. Completion criteria: explicit interface/results; labelled test-double checks for duplicates, merchant isolation and revision conflicts; exact serialization of prices/times/fingerprints/submitted inputs; website cases without invented WASEL history; nonblocking absent/uncertain geography. Contract tests prove no real database atomicity or durability. Review/update the living documents, README and dashboard when implementation is authorized.

Excluded: incomplete intake (T001), conversations, audit/history storage, retention/deletion, database/ORM selection, company calls, retries and recovery execution. A latest case does not preserve the full original `CompanyOrderCreationRequest`, exact translated parameters or dispatch evidence. Later request journaling is needed before claiming safe restart recovery. Durable storage and retention remain future design work. No LLM behavior is proposed here; later reasoning still needs real LLM tests. All geographic decisions and open numeric budgets/propagation remain unchanged.

## Implemented increment — complete-case storage contract, 2026-10-26

Explicit authorization: "implement", after all three scope choices were accepted. Published ownership reservation `ac5800a` before product edits, using application `8c639f4` and workspace `8711fb8` as bases. Added five frozen records and two enums, exports, and `OrderCaseStoragePort` with async create/load/replace. Reused existing `OrderCaseFile` and dependencies unchanged. Exact-input write fingerprints include operation, case and expected revision; matching verifies allowed outcomes and successful saved content/revision. Read results match supplied merchant/draft scope. Revision integers begin at one and advance by one on replacement; a future adapter must make comparison/replacement atomic.

Results distinguish found/saved from scoped absence, duplicate create, revision conflict, temporary unavailability, invalid stored data and unknown write commitment. Only success exposes a stored case/revision. Safe reason fields cannot prove text safety; unknown commitment authorizes no blind retry. Interface obligations preserve merchant isolation, latest-only access, validated exact records and nonblocking geography; workflow authorization/transitions and durable execution remain excluded. The numeric revision and result/type names are routine representations of the accepted contract, not company rules.

Verification: 653 tests (68 new), Ruff lint/formatting and eleven README examples pass. Synthetic test double demonstrates duplicate/stale-write rejection, scoped reads/replacements, unchanged foreign records, invalid stored data and lost acknowledgments without claiming durability or recovery. Serialization preserves exact prices, confirmation/submission records and timestamps; website cases need no fabricated WASEL history. No LLM-powered behavior executes, so no LLM call is required. Updated all living documents, README and dashboard source/export; 11 of 47 items complete, keeping durable persistence white. T001, retention/deletion, history, exact request/dispatch journaling, real company evidence, geographic reasoning/providers/retries and numeric geographic budgets remain open. Historical system map remains pinned to `51a9afb`.

## Stage 1 address-resolver discussion — opened 2026-10-27

Source: the workspace owner explicitly requested discussion only, with no product implementation until a later instruction. Starting synchronized checkpoints: workspace `14e941238610e851a7346ac9653f627d7d1f75db`, application `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f`. No product task reservation is needed for this discussion.

Reaffirmed accepted scope: use original/current caller-established clarified address, supplied map link, explicit country context and supplied applicable company geography together; preserve the original address and intended destination; return only the existing `GeoResolution` through `GeographicResolutionPort`. Resolved requires locality, branch and route. Preserve supported partial information otherwise. Unclear/failed geography requires operations review and remains nonblocking. Company assignments require verified company data; synthetic fixtures establish no company rules. Real LLM calls are required when reasoning implementation/testing begins. Earlier accepted evidence, clarification and retry-ownership decisions above remain in force and are not new questions.

Inspected implementation: immutable request/company-snapshot, result and evidence records; async resolution/evidence interfaces; deterministic result/request checks; synthetic contract tests; startup file policy loading and labelled synthetic geography. No concrete resolver, live geographic evidence adapter, LLM execution, geographic budget propagation or geographic retry executor exists. Existing runtime timeout/read-retry settings are not an accepted geographic budget. The recorded Stage 0 verification is not evidence of geographic reasoning.

Open WASEL decisions for small-group discussion: exact first Stage 1 execution scope (including live evidence integration), model/provider selection, numeric time/call/attempt/finding limits and propagation, bounded handling of invalid model output, detailed expected-failure classification within existing reasons, evaluation cases/repeats/pass criteria, and any reuse/caching scope. Recommendations are proposals until answered. Final scope/completion criteria are pending; this opening records no new acceptance or implementation authorization.

### First Stage 1 scope answers — 2026-10-27

Source: the owner answered “1) yes” and requested an explanation of question 2 (“how exactly?”).

1. Accepted: Stage 1 includes one working live geographic evidence connector alongside the real LLM resolver. Provider/model selection, supported map-link capabilities, credentials and live verification remain unsettled; accepting this scope establishes no provider capability or implementation authorization.
2. Accepted after explanation: no reuse of earlier evaluations' conclusions or retrieved evidence in the first version. Source: the owner replied “2) yes” and asked to retain caching in system notes and keep later addition possible. Evidence already gathered within one evaluation remains usable; stored case results are not deleted and orders are not automatically reevaluated. Each new invocation reasons from its supplied inputs and retrieves evidence when needed; external lookup remains optional when existing inputs suffice. Keep reasoning, evidence acquisition and model access separate so future reuse can be added around these boundaries without changing the public geographic result contract. Do not implement a dormant cache, storage policy, key format or expiry duration now. Future caching must settle full-input binding, company snapshot/applicability/evidence freshness, invalidation and retention first; current address fingerprints are insufficient cache keys. This readiness approach is an implementation interpretation of the request, not acceptance of a particular cache design.

### OpenRouter answers — accepted 2026-10-27

Source: the owner answered “3)yes”, “4)yes” and “5)yes” to the explained recommendations.

3. Use OpenRouter as the initial LLM gateway behind a replaceable connector. Model/provider API formats must not become geographic domain contracts. The particular model and provider remain to select through real evaluation.
4. Use an explicitly selected model and provider, with automatic model/provider fallback disabled initially. Configuration may select the evaluated endpoint; endpoint failure does not authorize silently switching to an untested alternative. Application-owned retry limits remain to settle. This supersedes the earlier OpenRouter-candidate-only status.
5. Allow provider prompt caching, subject to the selected provider's data policy, while disabling full-response caching. Prompt caching reuses processing of input prefixes but still generates a fresh response. WASEL still must not reuse earlier evaluations' conclusions or retrieved evidence. Check request and preset configuration so OpenRouter response caching is not enabled indirectly.

See `openrouter_research.md` for primary-source findings. These accepted design choices do not verify account settings, endpoint capabilities, privacy configuration, model quality or company permission to process real customer data, and do not authorize implementation. Subsequent answers 6–8 below settle initial configurable time, LLM retry and output-correction defaults; total call caps and endpoint selection remain open.

### Initial execution limits — accepted 2026-10-27

Source: the owner answered “6)yes”, “7)yes and keep it configurable” and “8)ys and again keep it configurable”.

6. Initial configurable total evaluation deadline: 60 seconds, including model/evidence calls, retries and waits. Finish sooner when possible. Stop dependency work at the deadline and return supported partial information with the applicable existing failure classification. This is a provisional operating limit, not a measured latency claim or permission for work after return. External service computation may not be cancellable; WASEL must cancel/close its local outstanding work and must not apply late results.
7. Initial configurable model-output correction limit: one attempt per evaluation. Supply validation errors after an unusable response or invalid identifiers, with the available inputs/evidence; no invented support is permitted. This consumes the overall time and model-call budgets. A structurally valid ambiguous/unresolved conclusion does not trigger output correction. Exhausted unusable output retains the accepted `failed / lookup_error` handling and supported partial information.
8. Initial configurable temporary LLM transport/service retry limit: one retry across the whole evaluation, owned by the LLM connector, using the same selected model/provider and remaining budget. Do not retry invalid credentials, unsupported requests or model refusals as temporary transport failures. This allowance is separate from output correction and evidence-connector retries; attempts still consume the overall model-call budget. Exact retryable responses/waits must follow the selected API contract when implemented.

### Call and finding limits — accepted 2026-10-27

Source: the owner answered “9)yes”, “10)yes” and “11)yes”. All limits below are configurable initial defaults, not measured optimal values or targets to exhaust.

9. At most six model-call attempts per evaluation, including transport/service retries and output-correction attempts. The overall 60-second deadline also applies.
10. At most four logical evidence lookups per evaluation, each returning at most five findings. A logical lookup is one text search or one supplied-map-link inspection; transport retries do not create another logical lookup. Findings remain intermediate evidence. Provider-specific multi-request link inspection, redirects and any additional network subrequest caps still need bounded implementation settings; this logical limit is not proof of an eight-HTTP-request ceiling for every future provider.
11. At most one temporary transport/service retry per evidence lookup, owned by the evidence connector and within the overall deadline. Four logical lookups therefore permit at most eight lookup attempts. Do not transport-retry completed empty results or unsupported inputs. Exact retryable responses and waits must follow the chosen provider's supported contract.

These defaults may be tuned from real evaluation evidence. Remaining decisions include mixed uncertainty/failure classification, preservation of shared partial assignments across ambiguous destinations, provider/model selection, per-dependency timeouts/subrequest limits and measurable live evaluation criteria. No implementation is authorized.

### Partial assignments and mixed failures — accepted 2026-10-27

Source: the owner answered “12) yes” and “13)yes”.

12. With an ambiguous destination, retain branch/route/zone information only when supported independently of the unresolved choice by applicable company data. Shared supported information may remain while uncertain fields stay absent; the result remains unresolved. Do not take assignments from the first candidate. A limited result list does not establish exhaustive alternatives, and matching identifiers alone do not establish a shared assignment for every plausible destination. Retained combinations must still satisfy existing company-assignment checks.
13. Classify mixed uncertainty/technical failure by whether a usable geographic assessment completed. A completed assessment establishing ambiguity or missing mappings stays unresolved when an optional additional lookup fails; retain applicable existing reasons. Failure of a necessary model/evidence step before a usable assessment completes uses failed with an existing technical reason and supported partial data. Independently sufficient remaining evidence can still support resolved despite optional lookup failure, as previously accepted. Failed does not imply that reliable partial information must be discarded; resolved must not contain failure reasons or outstanding uncertainty. Programming errors/cancellation remain distinct as already accepted.

Remaining decisions include representative evaluation cases/repeats/pass criteria, model/provider and geographic source selection, dependency-specific timeouts/subrequest limits and remaining operational details. Discussion remains open; product implementation is not authorized.

### Evaluation criteria — accepted 2026-10-27

Source: the owner answered “14) why not”, “15)ok” and “16)yes”. “Why not” is recorded as conversational acceptance of the proposed minimum, not a request for a different evaluation size.

14. At least 30 reference cases, with expected outcomes defined before the final run. Cover clear addresses, Arabic/English/Arabizi variants, duplicate names, conflicting map links, missing mappings, partial company coverage and dependency failures. Source geographic facts; label invented company mappings as synthetic. Reference expectations must be independently justified, not copied from the model being evaluated. Controlled failure tests complement live retrieval; do not rely on a real service happening to fail to test failure handling.
15. Run every reasoning case three times using the selected model/provider, as fresh evaluations under the accepted limits. Report actual case/run counts; deterministic checks and deliberately injected failure tests are distinct from live reasoning evaluations.
16. Initial acceptance requires zero observed critical errors across evaluation runs: unsupported resolved results, invented company assignments, silently changed destinations or fabricated evidence references. Correct resolved results must reach at least 90% of runs for reference cases explicitly designated resolvable. Ambiguous and failure cases must meet their expected statuses and supported-partial-information requirements; exclude them from the resolvable denominator rather than using them to inflate its score. Report exact numerators/denominators and every failure. If the sample is below a threshold, do not claim completion. Passing the fixed sample is a development checkpoint, not proof of production accuracy or verified company capability.

Final model/geographic-source selection, individual dependency timeouts, evaluation spending limits and any remaining provider-specific bounds remain open. These decisions authorize no implementation or paid test execution now.

### Selection, attempt timeouts and evaluation spend — accepted 2026-10-27

Source: the owner answered “17)yes, we should monitor all types of metrics too”, “18)ok” and “19)yes”.

17. Screen up to three explicitly selected OpenRouter model/provider combinations on the same small case set before choosing one for the full evaluation. Automatic fallback stays disabled. Monitor multiple metric categories, not only resolution accuracy: outcome/status and partial-field correctness, unsupported resolution/assignment/reference/destination changes, repeat consistency, input preservation and country/company constraint adherence; total and dependency timings/deadline exhaustion; model/evidence attempts, retries/corrections, errors/refusals and evidence outcomes; token usage and cache usage where reported; model/evidence usage cost, estimated-versus-reported cost and budget consumption. Record requested/actual model/provider where exposed plus prompt/config/case-set identity so results can be interpreted. Separate per-run and aggregate measurements. Unsupported/missing measurements stay unknown, not zero; no production delivery-outcome, production-scale throughput or universal accuracy claims follow from local evaluation. Exact report storage/privacy and held-out-case policy remain open below.
18. Initial configurable attempt timeouts: 30 seconds per LLM attempt and 10 seconds per evidence-lookup attempt, each capped by the remaining 60-second evaluation budget. Retries do not reset that overall budget. These are proposed operating defaults accepted for testing, not measured service guarantees. Provider-specific bounded map-link network subrequests remain to determine.
19. Initial total live-evaluation usage budget: US$10, covering screening, development checks and final evaluation, including model and geographic evidence usage. Estimate before starting, track usage, and do not start calls whose bounded projected cost would exceed the unreserved remainder, accounting for outstanding requests. Price/usage unknowns must be surfaced rather than treated as free; no unapproved paid subscription/setup purchase is included. Budget exhaustion leaves evaluation incomplete and does not silently reduce agreed cases/repetitions. Selected-service pricing and billing controls must be verified before execution; local estimates cannot independently guarantee the external invoice. This is acceptance of the future evaluation budget, not current implementation or paid-call authorization.

Remaining choices: metric report storage/content, held-out final cases, inference-endpoint retention requirements, and geographic-provider/map-link scope. Exact model/provider selection is the accepted later screening task; missing company evidence remains separate from model selection.

Geographic-provider research (not a selection) is in `geographic_provider_research.md`. It identifies documented Google Grounding Lite/Maps-link capabilities and unresolved country-scoping and content-handling fit, including interaction with LLM prompt caching. Public Nominatim's service constraints do not fit the proposed customer-address use. These findings do not authorize calls, settle provider permission or change the accepted evidence contract. Resolve actual source compatibility before recommending a concrete connector; do not ask the owner to waive provider requirements.

### Final-case separation, diagnostics and inference retention — accepted 2026-10-27

Source: the owner answered “20)yes”, “21)yes” and “22)yes”.

20. Keep the final minimum 30-case evaluation separate from screening/prompt-tuning cases. Define independently supported expected outcomes, but do not use final-case results to tune before the final evaluation. Report later changes/reruns honestly; once exposed through tuning, a case set cannot still be claimed as untouched hold-out evidence. This requirement is additional to three fresh reasoning runs and the accepted accuracy/critical-error criteria.
21. Produce lightweight per-evaluation diagnostics and aggregate evaluation reports, separate from `GeoResolution`. Include requested/actual model/provider where exposed, configuration/prompt version, timings, attempts/retries/corrections, usage/cache usage, known/estimated costs, outcome and safe failure codes. Keep raw addresses, prompts, responses and credentials out of routine diagnostic records. Missing measurements remain unknown. This does not establish permission/retention for real customer data; T001 and real retention remain unresolved. Diagnostic-write failure handling remains to settle.
22. Require OpenRouter endpoints marked zero data retention for the initial implementation. Verify endpoint eligibility and actual request/account settings rather than assuming a model name proves retention behavior. This does not cover WASEL logs, separate geographic tools or every transient provider cache; allowed prompt caching still must satisfy the chosen geographic source's content-handling requirements. Do not silently relax retention or fallback rules when no eligible endpoint is available.

Remaining scope choices include geographic source and supported map-link families, bounded connector subrequests, diagnostic failure handling and local execution/evaluation entry points. Model/provider selection remains the accepted later screening task. Product implementation and paid calls remain on hold.

Provider research follow-up (proposal only): `geographic_provider_research.md` now identifies Geoapify as a stronger initial sanitized-evaluation candidate, with documented forward-country filtering, finding limits, result storage/attribution and AI evidence use. Its geographic-service retention is distinct from the accepted inference-endpoint ZDR requirement. Reverse-lookup scoping and Google share-link support must not be assumed from forward-geocoding documentation. Candidate selection and exact supported link formats remain unanswered.

### Source choice, initial map scope and diagnostic failures — 2026-10-27

Source: the owner requested an explanation of Google's fit for question 23, then answered “24)yes” and “25)yes”.

23. Still open. The owner neither selected Geoapify nor rejected Google. Google's suitability has not been disproved; the earlier recommendation overstated the comparative conclusion. Documented concerns are exact-service LLM/content-storage requirements, attribution and country-scoping compatibility, not measured inferior geographic quality. Rechecked official Google documentation: Grounding Lite explicitly supports LLM grounding and official resolution of supported unique-place URLs, but requires compatible model data handling; its search schema documents bias/region formatting rather than a hard country filter. Google's separate Geocoding v3 does document country filtering. Exact permitted use for WASEL's persisted structured conclusions and evaluation remains unverified; do not assert Google forbids WASEL or that a user vote establishes provider permission. See the research clarification.
24. Accepted initial map-link scope: verified explicit-coordinate Google Maps destination-link forms. Viewing-centre coordinates are not destination pins. Short-link expansion is supported only where bounded approved-host redirects demonstrably expose a supported destination URL; no generic guarantee or page scraping. Preserve unsupported links and report the evidence limitation, while sufficient independent address evidence may still support resolution. Exact verified URL families and country-enforced coordinate interpretation require implementation evidence; accepting this scope proves neither capability.
25. An expected diagnostic-write failure must not invalidate an otherwise valid geographic result. Report the diagnostic failure separately without altering the public GeoResolution contract or concealing programming errors/cancellation. An evaluation run lacking required verification evidence cannot count toward completion. Missing optional provider measurements remain explicitly unknown as already accepted, not automatically a failed run.

Remaining material choices are source selection, bounded connector subrequests and local execution/evaluation entry points. Accepted map scope and diagnostic-failure behavior above supersede their earlier open status. No product implementation or paid testing is authorized.

### Google selected — accepted 2026-10-27

Source: the owner explicitly said “we will be using google, it is the optimal choice for us”. This settles provider choice in favor of Google and supersedes question 23's earlier open status and the unaccepted Geoapify recommendation. Exact Google services/endpoints remain an implementation-design task; selection is not proof of measured optimality or verified provider permissions. Do not revisit the provider preference as a new approval question.

The owner described intended noncommercial use, no model training, and evidence retention for transparency. Preserve these intentions without recording their sufficiency under external terms as verified. WASEL's application cache differs from an upstream LLM prompt cache; the chosen endpoint's Google-content handling still needs verification. Saving provider content as evidence is still storage, distinct from saving permitted source IDs/links. Google-specific permissions, attribution, permitted saved fields/durations and compatibility with the evaluation workflow must be established from the applicable service documentation/settings, not inferred from noncommercial use or transparency purpose. The accepted existing GeoResolution stores evidence references, not raw provider responses; no evidence-content archive or result-schema extension is accepted here. Allowed prompt caching remains subject to source requirements, as already agreed.

Country restriction remains a required contract constraint to implement with suitable Google endpoints; no weakening to a mere geographic bias is accepted. Google selection does not automatically expand the accepted map-link scope from answer 24. Bounded connector subrequests and local execution/evaluation entry points remain open. Product code and paid calls remain on hold until the owner's later instruction.

### Final scope answers — accepted 2026-10-27

Source: the owner answered “26) yes”, “27)yes” and “28)yes”.

26. Include local commands for resolving one supplied complete request and running the evaluation suite. Command names and file layout are implementation details; no commands exist yet. This does not add a website/WhatsApp endpoint or intake workflow.
27. Initial configurable maximum: four outbound HTTP request starts per evidence-lookup attempt, including redirects and follow-up calls. All subrequests share that attempt's ten-second timeout and the remaining overall deadline. Retrying a lookup consumes its accepted retry allowance; it cannot reset the overall deadline or create unbounded subrequests. Keep completed useful evidence within the evaluation rather than repeating successful work unnecessarily.
28. Expand answer 24's coordinate-only initial scope to include Google's officially supported unique-place Maps URLs even when the URL has no coordinates. Use supported official resolution and follow-up evidence, not invented URL interpretations. Unsupported or ambiguous links remain explicit limitations; no promise covers every Google Maps URL. Country restriction and all lookup/subrequest/time limits still apply. This is the explicit revision to answer 24.

### Stage 1 implementation authorization — 2026-10-27

After the final agreed scope was published as workspace `c9a90b7`, the owner explicitly said “implement”. This authorizes the consolidated Stage 1 increment and its live verification within the accepted US$10 usage budget; do not repeat accepted scope questions. Base application: `f800d39`; base workspace: `c9a90b7`. Product work begins after the ownership reservation is published. Initial environment check found no OpenRouter/Google API keys; work can proceed on code and deterministic verification, but missing live evidence must remain incomplete.

### Consolidated agreed Stage 1 scope — 2026-10-27

**Status:** behavior/scope settled; the owner subsequently said “implement”. Product execution code is now present and checked offline. Live LLM/Google verification and Stage 1 acceptance remain incomplete; see the implementation checkpoint below. The earlier `f800d39` checkpoint had no Stage 1 execution.

**Operation and ownership.** Implement one shared resolver through the existing `GeographicResolutionPort`, accepting the existing `GeoResolutionRequest` and returning only the existing `GeoResolution`. Use original/current caller-established clarified address, supplied map link, explicit country context and applicable supplied company snapshot together. Keep model access and evidence acquisition replaceable. Intake owns questions, edits, confirmation and submission; the integration owns company-data authority/applicability/defaults. The caller owns full reevaluation. Evidence connectors own their bounded temporary transport retries; the LLM connector owns its one shared evaluation retry. The resolver owns evidence-search strategy and bounded output correction.

**Evidence and outcomes.** Use OpenRouter with an explicit evaluated model/provider, ZDR eligibility and automatic fallback disabled, plus one Google geographic evidence connector. Consider address wording, actual evidence and company area definitions jointly. External lookup is optional when supplied information suffices. Preserve the entire order and intended destination; do not invent references, country support, company identifiers, nearest-branch rules or mappings. Landmark claims that decide among destinations need support beyond model memory. Known country restricts lookup; unknown context can permit supported inference. Retain original links, distinguish unread/unsupported links from checked evidence and use only verified destination pins/officially supported unique-place links. A partial search cannot prove outside coverage. Final assignments must pass code checks and be supported together by applicable company data; passing checks alone proves no geographic truth.

Resolved requires supported locality, branch and route with no outstanding uncertainty; zone/country remain optional under the existing contract. Otherwise keep supported partial data and review reasons. Ambiguous choices retain only independently supported shared assignments. Completed uncertain assessment stays unresolved despite optional lookup failure; failure of a necessary step before a usable assessment uses failed. Optional failure alone does not defeat independently sufficient resolution. Unusable model output after bounded correction uses failed/lookup_error. Caller/input validation errors, programming errors and cancellation are not all geographic failures. Unclear/failed geography remains nonblocking; delivering its review flag and submitting an order are separate future workflows.

**Configurable initial limits.** All numeric execution limits are ceilings, not targets or measured performance claims:

| Limit | Accepted initial value |
| --- | --- |
| Total evaluation deadline, including waits/retries | 60 seconds |
| Timeout per LLM attempt | 30 seconds, capped by remaining deadline |
| Timeout per evidence attempt, including subrequests | 10 seconds, capped by remaining deadline |
| Total model attempts, including retries/corrections | 6 |
| Model-output correction attempts per evaluation | 1 |
| Temporary LLM transport/service retries across evaluation | 1 |
| Logical evidence lookups per evaluation | 4 |
| Findings returned per evidence lookup | 5 |
| Temporary retries per evidence lookup | 1 |
| Outbound HTTP request starts per evidence attempt | 4, including redirects/follow-ups |

Limits propagate through dependency calls without resetting the overall budget. Cancel/close local outstanding work and ignore late results; external computation may not be cancellable. No intentional background work continues after return.

**Reuse and diagnostics.** No reuse of prior evaluations' conclusions or retrieved evidence, and no upstream full-response caching. Preserve useful evidence within an evaluation. Keep the boundaries ready for later caching without implementing a dormant cache; future reuse needs full input/company/evidence identity, freshness, invalidation and retention decisions. Provider prompt caching is allowed only when compatible with the selected source/endpoint requirements. Keep per-evaluation diagnostics and aggregate reports separate from GeoResolution. Measure quality, repeat consistency, timing, failures/retries/corrections, evidence use, tokens/cache usage and cost; record model/provider and prompt/config/case-set identity where available. Unknown metrics stay unknown. Routine diagnostics exclude raw addresses/prompts/responses/credentials. Expected diagnostic-write failure does not alter a valid result; losing required evaluation evidence prevents counting a run.

**Execution and evaluation.** Include the resolver, OpenRouter/Google connectors, configuration/budget propagation, local one-request/evaluation commands, appropriate deterministic tests and real LLM/Google evaluation. Screen up to three explicit model/provider combinations on a separate common screening set. Choose one for the final held-out minimum 30 reference cases, with independently justified expected outcomes, three fresh runs per reasoning case and exact reported denominators. Initial combined live usage budget: US$10 for screening, development checks and final evaluation. Check prices/quotas and reserve bounded projected spend before calls; exhausted/unknown budget leaves evaluation incomplete rather than silently shrinking the sample. No subscription/setup purchase is authorized. Label synthetic company mappings and distinguish them from sourced real geographic evidence. This can verify the engine against supplied fixtures without claiming Talabetak mapping or production readiness.

**Checkable completion criteria.** Every criterion below must have actual evidence before the corresponding Stage 1 scope is marked complete:

1. The resolver returns the existing result, preserves all order inputs, passes result/request consistency checks, and assigns only supported company combinations with real references to evidence actually used.
2. Deterministic checks cover supported/unsupported links, hard/unknown country, conflicting evidence, ambiguity/shared partial assignments, absent versus invalid company data, partial versus complete coverage, optional/necessary dependency failures, refusals, invalid output/correction, all configured limits, retries, cancellation and late-result handling. Failure injection does not substitute for live reasoning evidence.
3. Real calls exercise the selected OpenRouter endpoint and Google connector. Verify endpoint/parameter support, country enforcement, source references/attribution, permitted data handling and every claimed URL family; unsupported capabilities stay explicit and incomplete rather than being simulated as real.
4. The selected model/provider meets zero observed critical errors and at least 90% correct resolutions on resolvable-case runs. Ambiguous/failure cases meet expected statuses and partial-field requirements. Report every failure and repeat inconsistency. Passing demonstrates only this development checkpoint, not a universal accuracy guarantee.
5. Local one-request/evaluation commands execute with documented settings; budget/usage diagnostics and aggregate reports contain required evidence without routine raw customer content. Existing affected package checks pass. No fake fallback is presented as a live integration.
6. Review/update all living documents, product README, dashboard and handoff against actual code/results; keep deployment/company unknowns separate. Commit/push the reviewed application/workspace pairing under the shared workflow only after the future implementation is authorized and verified.

**Exclusions.** No intake conversation, merchant clarification execution, address rewriting, website/WhatsApp integration, confirmation/company submission, operations notification, production rollout, company mapping-rule invention, live company-data loader, cross-evaluation cache or raw evidence-content archive is added by this increment. Existing complete request and result contracts are retained; new internal connector/settings/diagnostic representations remain implementation details.

**Remaining external evidence/setup gaps.** Obtain credentials and eligible endpoint/settings; verify exact Google endpoint country/URL/content-handling/attribution compatibility and billing limits; select the LLM endpoint through the agreed screening; source independent geographic expectations. T002/T006 retain company mappings/applicability, fixed versus dispatch-time routes, unresolved-geography API compatibility, external data processing permission and operations review delivery. T001/real retention remain unresolved. These are not unanswered policy votes, implementation permission or grounds to reopen the selected Google preference. If a required capability cannot be verified, report that exact gap and leave its scope incomplete.

External gaps remain in `questions_for_talabetak.md`, especially T002/T006: authoritative applicable mappings/coverage, fixed versus dispatch-time routes, unresolved-geography API compatibility and operations review delivery. T001/real retention remain unresolved. User design acceptance cannot establish these company capabilities.

### Stage 1 implementation checkpoint — 2026-10-27

Authorization source: the owner said “implement”. Reservation `1a6c3bd` preceded product edits. The owner later confirmed no API keys are available and asked for exact requirements after implementation. This revises the earlier implementation hold, not the accepted behavior or provider preference.

Implemented code: bounded resolver returning existing GeoResolution, minimized geographic model input, supplied-assignment/reference validation, partial checkpoints and expected failure classification; explicit OpenRouter ZDR/schema endpoint with no fallback; Google country-scoped autocomplete/details, coordinate reverse lookup and official unique-place URL resolution; configurable time/call/retry limits; no cross-evaluation cache; safe diagnostics and aggregate evaluation metrics; durable atomic shared campaign ledger and local commands. Four HTTP starts can truncate candidate details, which is reported as incomplete. Google URL input is submitted to a fixed official endpoint, never fetched directly or scraped. Provider routing slug and a separately configured verified response display label can differ without permitting fallback.

Verification: 830 tests and Ruff lint/formatting, eleven README examples and offline package build pass. All new provider responses are controlled test data. No live call or model selection occurred. Final acceptance is explicitly **not** claimed. Three screening and 32 held-out starter cases are versioned, with independent review flags false. Expected facts and synthetic company rules need independent review/expanded edge-case coverage before live acceptance; no tested-model output defines ground truth.

Remaining gaps: two keys; eligible endpoint screening; actual Google/LLM parameter, country, link, privacy/content-handling and attribution checks; verified prices/quotas; independently reviewed final references; real evaluation meeting the existing thresholds within the shared US$10 allowance. Exact setup is in `WASEL/docs/geography.md`. No new unresolved product-policy votes were introduced. External company questions remain in `questions_for_talabetak.md`; T001 and verified mappings/routes/API/review delivery remain unresolved. Dashboard stays 24/56 with engine/providers white. Future caching remains an option through the replaceable dependencies; no dormant cache was implemented.

## Stage 2 shared order-checking increment — 2026-10-27

Source: the owner requested a runnable complete-order checking increment and clarification of assumptions. This applies existing accepted decisions, with no new company capability or policy assumption. One immutable request contains the complete draft, established account context, explicit nullable country context and optional applicable company geographic snapshot. Caller-owned trust/default resolution and snapshot loading occur upstream; absent mapping is not failed retrieval. Merchant/actor/entry consistency is validated. Portal and warehouse entry use the company-owned checking path; WhatsApp calls company validation.

Run geography first through the existing port and validate its report before passing usable geography to company validation. Return exact-input-bound findings, preserving supported partial geography and company findings, separating company blocking from geographic operations review. The complete request fingerprint includes account, country, exact order/decimal representation and company snapshot; changes require reevaluation. Website results say company checks were not run by WASEL, never that they passed. Company errors, required unavailable checks and operation failures block; warnings/optional unavailable checks do not. Geographic uncertainty/failure alone remains nonblocking.

Malformed caller input fails validation. Unusable/mismatched adapter reports become safe bound failure reports without consuming their findings; independently usable results survive. Cancellation/programming exceptions propagate, with no hidden coordinator retries or background work. No order edits or new LLM behavior. Synthetic demonstrations/integration checks prove composition only, not live reasoning, company parity, authentication, creation authority or production readiness. Exclusions: account lookup/default selection, collection/parsing/incomplete retention, confirmation, creation/recovery/search, new frameworks and resolver/provider work reserved elsewhere. Remaining external questions and T001 stay open. Completion requires runnable synthetic demonstration, existing-port integration checks, project verification, matching documents/dashboard and paired publication.

## Remaining open decisions

Suggested fallback only: if submission and company lookup both remain unavailable after limited attempts, notify the merchant of the issue and send it to operations for follow-up. The user asked to retain this as a suggestion, not a finalized workflow requirement. Retry limits, follow-up ownership, and resumption behavior remain undecided.

- Company correlation/lookup and safe retry guarantees under T007; fallback if lookup itself is unavailable or inconclusive. The intended rejection/retry/reconciliation flow is accepted above.
- Incomplete-input retention under T001. Active conversation handling does not settle retention duration or persistence policy.
- Exact geographic logic, company validation contracts, authorization integration, and connection of website entry to WASEL before creation.
- Remaining whole-system questionnaire answers, including pickup and exception workflows.
- Remaining workflow/port/function contracts and any later model revisions. The case records and account-context, company-validation, company-creation and company-lookup records/ports are implemented; no later workflow is implied.


## Stage 2 checked WhatsApp order review/confirmation — 2026-10-27

Source: owner requested this small runnable increment, challenged mandatory separate presentation evidence/read receipts, approved explicit check invalidation, and asked whether invalidation survives restart. Implementation interpretation explained in chat: a trusted, unambiguously approving structured event correlated to the exact stored summary may establish presentation and approval together. No separate delivery/read receipt is mandatory. Read/delivery events may be associated by the integration, but no separate presentation record is required or added; delivery alone never grants approval. Integration establishes actor identity, recipient/conversation association and actual event provenance. Structured synthetic events prove neither interpretation nor delivery/human viewing. Real integration mechanisms remain unverified.

Preserve actor/merchant/entry and existing business fingerprint rules. Summary contains full business details, exact price/currency and supplied options, without internal routing or a guessed receipt total. Business corrections require checker execution, a new full summary and approval. Geography/context/check refresh is distinct from business approval. Exact-input mismatches and blocking reports gate confirmation. No invented report expiry/checks_valid_from timestamp. Trusted caller explicitly reports external staleness.

Persist complete review state, summary association and explicit invalidation in the existing synthetic SQLite database using atomic revision checks and an explicit schema migration. Reopening never clears invalidation. Only a new checker execution in the current review revision can install checks after invalidation; loading a previously supplied report cannot do so. Preserve unchanged business approval while keeping its use gated on current checks. Persist invalidation before executing correction/rechecking, so failure or interruption stays gated. No incomplete-input retention, automatic restart recovery/submission or real-data saving.

Inputs: complete OrderCheckRequest/matching OrderCheckResult at initial review, trusted WhatsApp recipient/conversation, optional presentation assertion, structured approval/correction events. Results expose current review state, safe explicit refusal codes and matching OrderConfirmation evidence for later automatic submission. No company creation or additional merchant submission step. Expected messaging/storage failures stay distinct; uncertain sends are not silently repeated. Completion: runnable synthetic demo, integration tests including restart/concurrent revisions/failure paths, existing project checks, updated three living documents/README/dashboard and paired task-branch publication. Stage 1 remains separately reserved; reconciliation remains cancelled.

## Geographic development paused by owner — 2026-10-28

Source: “would we be able to halt the development of this geographic thing while waiting for the company's sample data and work on something else in the system?” Treat this as an owner-directed pause. Preserve application task checkpoint `6f2d275` and workspace `9d07939`; no geographic tuning, new tests/evaluations or provider calls while paused. Stage 1 remains incomplete. Company samples and applicable mapping/permission questions stay in T006, not guessed answers. Preserve the existing US$10 campaign ledger and its US$4.64678017 remaining allowance. Resumption needs relevant company data and owner direction; no automated follow-up is created.

Single-order free-text intake is a proposed alternative increment, not an accepted new scope. It can depend on the existing geographic interface with labelled supplied reports rather than modifying the paused resolver. Teammate structured review/confirmation work remains separate. Missing-field handling, incomplete-input retention under T001, extraction/correction behavior and verification scope need review before implementation.

## Single-order intake scope answers and loop discussion — 2026-10-28

This supersedes the preceding proposal-only status for the following scope. It does not mark the increment ready to implement. Source: the owner answered scope question 1 with "ok" and budget question 2 with "yes", qualified by "making the synthetic text messages should go back to me" and "i want to be dicussing the agent loop with you myself".

Accepted: one-order text intake with supplied trusted account context; extract supported details with source-message references; distinguish additions, clear corrections, questions and explicit completion; preserve unaffected details and return missing/invalid/conflicting fields with concise clarification questions. Construct the existing complete draft and OrderCheckRequest only after completion and resolution of blocking intake issues. Demonstrate existing checking with labelled supplied geography and simulated company validation. Use invented data and memory-only incomplete state. T001 and permission for real-data processing/retention remain unresolved.

The owner supplies the synthetic message texts. Do not independently generate or substitute the intake conversation dataset. Reference outcomes and evaluation criteria remain to discuss with the owner. Accepted initial intake LLM-testing ceiling: US$2, separate from geography. Verify prices and bounded projected spend before calls and keep intake accounting separate. The ceiling does not guarantee acceptance fits within it. No intake paid calls, spending reservations or usage have occurred; the geographic ledger stays untouched.

Next intention: discuss the agent loop with the owner before product implementation or paid calls. Loop design, model/provider/settings, execution failures/limits, reference outcomes and real-LLM acceptance criteria remain unsettled. Preserve already accepted completion/default/clarification behavior. Exclude live WhatsApp, review/confirmation interpretation, creation/recovery, durable incomplete-input storage, batches/spreadsheets and geographic changes/evaluations. The separate structured-review branch and offline span-grounding experiment are references; these answers authorize no copying, modification or merge of that work. Publish the required product reservation before implementation.

Discussion baseline: application checkout 6f2d2757c8c1449e45975b6e225e651d7f9f232b; workspace discussion branch codex/single-order-intake-discussion from fetched main 820d55264d7f1f93b8179ed32fa8e1577c6703a4. Both origins fetched. Latest separate-review workspace handoff 9767a78 records workspace PR #1 integration work; verify its actual remote-main integration before dependent changes. Review application ecb8765 remains separate from fetched application main 03fb2e6. No product edits, tests or dashboard-completion changes in this decision checkpoint.

### Order-change evidence and corrections — accepted 2026-10-28

Source: the owner answered "1) ok" to requiring a supporting message reference for every extracted value/correction, and "2) yes" to allowing a clear merchant correction to replace an earlier value without another question. Known trusted defaults remain separate code-applied inputs. Ambiguous corrections require clarification; later conflicting values alone do not establish replacement intent. A valid source reference establishes traceability, not correct semantic interpretation; real LLM verification remains required.

The preceding discussion accepted the general division between natural conversation and code-controlled state changes, while the owner explicitly required agreement on exact boundaries, agent instructions and allowed tools. Merchant-facing text remains natural language; structured tool calls propose state changes. The names propose_order_changes and check_order_readiness, their full contracts, atomic/partial update behavior, readiness/completion recording, tool exposure, exact instructions and execution limits remain proposals. Do not treat these two answers as acceptance of the entire tool design or implementation authorization.

Next intention: discuss the readiness tool and its limits, then complete the remaining tool boundaries and exact agent instructions with the owner. No product edits, generated synthetic messages, tests or paid calls in this checkpoint. Workspace main was freshly fetched at b91d9d0 and now contains the separate workspace PR integration record; this discussion branch has not merged it. Application checkout remains 6f2d275 and review application main integration remains separate.

### Readiness boundaries — accepted 2026-10-28

Source: owner answered "1) yes" to keeping check_order_readiness read-only and "2) yes" to automatically running the same readiness check after every accepted data change and returning its findings to the agent. Explicit readiness requests remain available. The intended report identifies missing required details, existing local-validation failures, agent-recorded conflicts/ambiguities, recorded completion, and whether a complete draft can be constructed. Ready means ready for checking, not company validation/acceptance or approval.

Readiness does not modify details or call geography/company validation, confirmation or submission. It cannot independently discover every omitted conflict or semantic misunderstanding; the agent must expose uncertainty and real LLM verification must assess it. These decisions settle read-only behavior and automatic feedback, not the remaining exact tool contracts or agent instructions.

Next intention: agree how completion/cancellation intent is recorded and how code hands a ready order to existing checking. Already accepted explicit natural-language completion and automatic continuation after clarification answers remain in force. Tool inputs, intent ambiguity handling, update failure semantics, exact instructions and execution/evaluation limits remain under discussion. No implementation, synthetic conversation generation, tests or paid calls occurred. Application stays 6f2d275; both repositories remain on their existing branches.

### No separate intent tool — accepted revision, 2026-10-28

Source: after discussing how the model interprets intent and the tool would only record it, the owner said "ok no separate tool". This supersedes the earlier conditional agreement to a separate record_intake_intent tool. Do not implement a dedicated intent tool or a separate intent-classifier model call. The model interprets order details and completion/continuation/cancellation/uncertainty together; code controls accepted state changes. Intent information can accompany the proposed order changes, including turns with no field changes. Exact combined input and execution behavior remain to agree; this answer does not settle the full tool contract or instructions.

Preserve the accepted source-reference, correction and readiness boundaries, explicit completion and no repeated completion requirement for clarification answers. Code checks cannot prove semantic intent. Next intention: keep the loop explanation simple and agree the remaining combined-proposal boundary and agent instructions with the owner before implementation. No product edits, tests, generated synthetic messages or paid calls. T001, the owner-supplied dataset, separate US$2 ceiling, geographic pause and separate review ownership remain unchanged.

### Partial acceptance of message details — accepted 2026-10-28

Source: following the first complete draft of agent instructions, the owner answered "yes" to accepting valid details from a message while returning an invalid detail for clarification. Apply independent valid changes and preserve unaffected valid information; changes depending on an unresolved value remain pending. Automatic readiness feedback still applies after accepted data changes. This answer settles partial-update behavior, not blanket acceptance of every word in the draft instructions.

Remaining boundary: when an explicit correction is invalid, determine whether the earlier valid value remains only as prior information while the correction blocks readiness. Do not silently assume the old value still reflects the merchant's intent. Exact handling is a proposal for the next owner discussion. Full instructions/tool contracts and execution/evaluation limits remain under discussion; no product edits, tests, generated synthetic conversations or paid calls in this checkpoint.

### Invalid explicit correction — accepted 2026-10-28

Source: the owner answered "yes in that case the agent needs to resolve the issue with the merchant" to retaining the previous value only for reference while an invalid explicit correction blocks readiness. This settles the boundary left open above. The agent must ask the merchant to resolve the invalid replacement; it cannot silently fall back to the earlier valid value or mark the order ready. Independent valid details remain preserved. A merchant may resolve the issue by providing a valid intended value or explicitly restoring the earlier value; this is clarification, not a new completion requirement.

Next intention: consolidate these accepted boundaries into a reviewable initial instruction draft and tool outline with the owner. Full wording, remaining tool contracts, model/provider/settings and bounded execution/evaluation remain to settle before implementation/calls. No product edits, tests, generated synthetic messages or paid calls; no change to T001, the US$2 intake ceiling, geographic pause or separate review ownership.

### Remove exposed readiness tool — accepted revision, 2026-10-28

Source: the owner questioned check_order_readiness's usefulness, then answered "yes" to removing the exposed tool while keeping automatic code checks. This supersedes the earlier acceptance of explicit readiness requests as an agent tool. Keep readiness logic in code; do not expose check_order_readiness to the model. Recompute readiness after accepted data changes and intent changes even when no field changes. Supply current state and readiness findings to the agent on each turn and after processing its proposal so it need not request them separately.

Readiness retains its existing boundaries: check missing required details, existing local validation, recorded unresolved issues and completion; do not change details or invoke external checks. Ready still means ready for checking, not accepted/confirmed. Semantic omissions and intent mistakes remain LLM verification concerns. The current proposed exposed operation is propose_order_changes carrying details/corrections/conflicts/intent and source references; its exact contract and full instruction wording remain to settle. No separate intent tool/classifier call.

Next intention: present the simplified loop and review the remaining proposal operation/instructions with the owner before implementation. No product edits, tests, generated synthetic messages or paid calls. Application remains 6f2d275; T001, geographic pause, separate review ownership, owner-supplied messages and separate US$2 budget remain unchanged.

### Proposal tool details delegated — 2026-10-28

Source: after the single-operation contract was presented, the owner said "do what you see fit with this tool". Treat field/schema naming, validated update processing and result shape as delegated implementation decisions within accepted behavior. Stop asking approval for routine tool mechanics. This is not permission to add separate intent/readiness tools, expand external permissions, change accepted policy, generate the owner's test messages or spend beyond the separate intake ceiling.

The consolidated working specification is single_order_intake_spec.md. It records the proposed operation and full instruction review draft without introducing product code or claiming readiness to implement. Remaining material inputs: review of final instruction wording, model/provider/settings, bounded execution and real-LLM evaluation criteria, and the owner's synthetic messages/expected outcomes. Product reservation/integration coordination remains required. No product edits, tests, generated conversations or paid calls in this checkpoint.

### Challenge unclear addresses before unresolved fallback — owner clarification, 2026-10-28

Source: "yes it is nonblocking if we could not reach a solution, but an unclear address should not pass in the first place. meaning a merchant entering \"Beirut\" should be questioned and not just not resolving silently". Intake must challenge an address too broad/ambiguous to identify the intended delivery destination. Intake owns merchant questions; the resolver only returns findings. Nonempty address text and nonblocking geography do not justify silent readiness. Missing internal routing alone does not require merchant clarification.

This revises the blanket interpretation that nonblocking geographic uncertainty exempts unclear merchant addresses from clarification. Residual uncertainty remains nonblocking in principle after clarification cannot reach a solution, but the stopping/progression condition remains open. Do not invent an attempt count, merchant waiver, automatic fallback or company rule. Next intention: agree that condition with the owner before implementation. Preserve original details and process answers through intake/checking. No geographic contract/code/provider/prompt/evaluation changes; use supplied/simulated findings. The owner's example is not an agent-generated evaluation dataset.

Working spec and all three living documents updated. No product behavior/README capability, tracked item inventory or dashboard completion changed. No product edits, tests or paid calls. T001 and the separate US$2 budget remain unchanged.

### Unsuccessful clarification fallback accepted; address minimum proposed — 2026-10-28

Source: owner answered "yes" to proceeding with an unresolved address and operations-review flag when the merchant explicitly cannot provide more useful detail after questioning, with the insufficiency communicated. This settles the previously open stopping/progression condition for that case. Silence or an arbitrary question count is not a fallback trigger. This does not establish company acceptance or actual operations delivery. Do not add a separate confirmation/submission step.

The owner then proposed intake expectations "like city/town and a street" before geographic checking. This needs clarification before becoming a fixed rule: a named-street requirement could exclude useful landmark/building/direction-based addresses without company evidence. Recommended alternative: identifiable city/town/area plus useful destination detail, allowing a specific landmark/building or directions instead of a named street. This alternative and precise adequacy criteria are not accepted yet. Do not require new separate canonical address fields or claim address truth/deliverability from component presence.

Next intention: ask whether useful alternatives to a named street are allowed, then incorporate accepted minimum guidance into agent instructions and owner-supplied real-LLM cases. No generated conversations, product/geographic code, tests or paid calls. Living documents and working spec reflect the accepted fallback, with the minimum proposal explicitly unsettled. T001 and US$2 ceiling unchanged; tracked item scope/completion unchanged.

### Address-detail alternatives — accepted 2026-10-28

Source: owner answered "yes" to allowing a specific landmark, building or useful directions instead of a named street. This settles the preceding address-minimum proposal: expect an identifiable city/town/area and useful detail locating the destination within it, with contextual judgment rather than a fixed component checklist. No mandatory named street, new separate canonical address fields or universal exact-building requirement. Mere component presence does not establish adequacy, geographic truth or deliverability. Challenge insufficient/ambiguous detail; the explicit merchant-cannot-add-detail fallback remains as accepted.

Updated working instructions and all three living documents. Full consolidated prompt review, model/provider/settings, execution/evaluation limits and the owner-supplied conversations remain outstanding. Next intention: receive the owner's conversations and review expected intake behavior before freezing real-LLM cases. No product edits, tests, generated synthetic messages or paid calls; T001 and separate US$2 ceiling unchanged. Dashboard inventory/completion and existing product capabilities unchanged.

### Owner-authored interactive cases — authorized and experimental harness built, 2026-10-28

The owner requested "a conversation interface for me to try test multiple combinations with the working workflow" rather than supply a prewritten synthetic conversation set. The owner then approved the existing selected OpenRouter model/provider with ZDR/no fallback under the separate US$2 intake budget. This revises the case-authoring process: the owner types messages interactively and explicitly exports chosen observations; do not generate a replacement dataset or treat unreviewed exports as expected answers.

experiments/intake-playground implements that workspace-only test harness, with the consolidated instructions as a versioned experimental prompt. Tool mechanics and bounded defaults use delegated implementation judgment: one forced proposal call and one reply call, no retries/fallback, 35 seconds each, 2400 output tokens each, bounded context, conservative US$0.06/request reservation with known-cost reconciliation and unknown-cost holds. No new production policy is inferred. Future selection/acceptance beyond this endpoint is not established. UI exposes the actual instructions, state, tool activity, failures and ledger. Conversation text stays in memory until explicit owner export. This neither answers T001 nor grants real-data permission.

41 offline assertions and two completed live wiring probes on the same owner text establish wiring/contracts only; broader real-LLM acceptance and independently reviewed references remain incomplete. Two preceding provider 400s retain their cost holds. Known returned usage US$0.00629325; committed/reserved US$0.12629325 of US$2, remaining US$1.87370675 at verification. Narrow UI review passed after budget/status fixes; desktop and actual assistive-technology QA remain unverified. Actual app files and separately owned work are untouched. Intention f63fb2a preceded edits. No product reservation claimed for this workspace-only experiment. Production integration still requires the team-workflow reservation and relevant remaining decisions/evidence. Next: owner tries cases, exports chosen observations, and we review expectations/failures before treating them as evaluation references.

## Acknowledgement correction — 2026-10-28

The workspace intake experiment now compares settled order state before advancing its revision/timestamp. Successful acknowledgements and unchanged details retain accepted provenance and the exact checking request; every proposal still appears in the trace. Real corrections, completion changes and unresolved holds still update state. Temporary interpretation-pending gates remain separate: an unprocessed/failed turn blocks readiness, and successful processing recomputes it. 51 offline assertions and Ruff checks pass; the new fingerprint regression failed before the fix. No prompt change, paid call, geographic evaluation or application edit. Application remains 6f2d275; production intake remains incomplete. The old in-memory preview is preserved; corrected source needs a fresh server process.

Owner accepted the next product scope: intake → automatic checks with labelled simulated services → existing full-order review/confirmation, without company submission. Submission/recovery is a separate increment requiring agreed failure behavior. Company access/capability requests will be derived from tested contracts; actual company support remains unverified. Confirmation interpretation/authority is being clarified before product edits. T001 and real incomplete-input retention remain pending. This acceptance does not declare integration implemented.
## Single-order integration and natural confirmation — accepted 2026-10-28

Owner accepted intake → automatic checking with labelled simulated integrations → existing full-order review and confirmation; company submission/recovery remains separate. Owner rejected exact wording as impractical and then accepted ordinary contextual chat approval, code correlation to the latest summary/current checks, corrections taking precedence with a new summary/new approval, and clarification when approval is unclear. This supersedes the earlier prohibition on confirmation interpretation for this increment; it does not grant company creation or external messaging tools. No required keyword/button. One proposal operation carries interpretation; code establishes trusted actor/conversation and binds the proposal to the summary shown before this turn. Partial-input retention T001 stays unresolved; invented-data memory only, explicit export. Batch/channel/company integrations remain excluded.

Completion criteria: application-owned intake/proposal/instructions and connected checking/review coordinator; trusted supplied account defaults; independent partial updates and invalid-correction gates; address challenge/fallback; stable acknowledgements; automatic supplied checking and full summary; natural approval evidence bound to the current pre-turn summary; ambiguous/mixed correction replies cannot approve; stale/failed interpretations gate confirmation; no create call; meaningful offline checks and actual LLM probes using owner-supplied wording within the separate existing US$2 intake ledger. Broader held-out Arabic/Arabizi/English accuracy and live integration stay incomplete without evidence.

## Saved found/conflict application decision — 2026-10-30

Owner requests explicit application of an already saved validated found result after a revision conflict, with no further company call. This narrows the prior deferred reapplication boundary: only completed durable found/conflict evidence qualifies for a new local transition. Exact saved request/reference/submission/merchant/case binding, established trusted account context and current-case compatibility remain mandatory. Unknown creation evidence and original conflict remain history. Atomic expected revision plus case/receipt/audit uses existing SQLite; matching accepted evidence returns harmlessly, a new race conflicts, incompatible state/number refuses, uncertain writes preserve the saved number and warn. Explicit later calls inspect durable state; startup performs nothing. No retry/dispatch ownership or unsuccessful-investigation recovery is granted. See [inspected contract and final evidence](saved_found_application_increment.md).

Owner follow-up asks for a minimal implementation appropriate to WASEL's initial scale, no scope expansion or broader refactor. Implement as one function in the existing reconciliation coordinator/store contract, removing the draft separate service class/protocol. Retain only the receipt and outcome records needed for provenance and honest results. No new table/schema version, custom infrastructure or recovery mechanism. Broad recovery remains temporarily blocked and incomplete; T001/T007, intake ownership and geography pause remain unchanged.

## Single-order connected implementation checkpoint — 2026-10-28

Reservation `891d4e5` preceded product edits. Application `6c8c784` reuses the completed review branch `ecb8765`; paused geographic branch `6f2d275` remains separate. The accepted natural-approval revision is implemented through the same proposal operation, using current-source evidence and code-owned summary/event/context binding. Existing exact-input checks are preserved. Acknowledgements do not churn state; mixed/refused edits cannot establish new approval. Source quotation establishes traceability, not interpretation truth. Unknown/interrupted summary sends are retained without automatic resend. No company creation, live messaging or incomplete persistence was added.

Verification and limits: 22 new connected tests, 315 affected application tests (one geographic executor test deselected), 51 host assertions, Ruff, eleven README Python examples and source/wheel build. Three actual model proposal/reply probes use owner `proceed`, `perfect` and `Beirut` wording; complete-order approval probes seed an existing structured fixture directly, so this is not complete-conversation extraction accuracy. US$0.02953950 new reported usage; ledger checkpoint US$0.176289 committed/reserved, US$1.823711 remaining of the separate US$2, two historical unknown calls still retain US$0.12. No geographic evaluation/budget/call. Broader Arabic/Arabizi/English accuracy, optional-field deletion through the portable string-valued tool schema, live-channel authority and T001 remain gaps. No new merchant conversation dataset was authored or transcript saved. Company access requests will follow tested submission/recovery contracts; no company guarantee is assumed.

## Independent plan reconciliation — 2026-10-28

New shared coordination `c3ab2a4` assigns the plan chat independent review and identifies plan `16d2613`, missing from our recorded pre-implementation reconciliation. Application target `6c8c784` and paired workspace checkpoint `88c6cfe` are now published. See [criterion comparison](single_order_intake_plan_reconciliation.md). This is the implementation owner's assessment; independent review remains pending. Shared-main coordination is preserved; the separate plan/experiment branch is not merged.

The comparison identifies substantive open source-to-normalized-value/decimal-scale validation, old/new correction chains, same-message ordering evidence, reply/negation checks, omitted semantic conflicts, full extraction-input/proposal binding and optional model-field clearing. Current substring evidence proves traceability only; preserving the model's exact decimal text does not prove it preserved the merchant's representation. The local serialized turn/check/review guards and narrow wiring tests do not establish these broader guarantees. The newer owner-approved natural confirmation behavior supersedes the plan's older approval deferral. No new product code, paid calls, company rules or geographic work is included in this reconciliation. T001 and broad language acceptance remain incomplete; dashboard 27/59 continues to mark only the narrow composition complete.

## Strict proposal decoder follow-up — 2026-10-28

Application `446180d` on `codex/single-order-intake` supersedes `6c8c784` as the current independent-review target. Strict scalar proposal types now reject floating-point tool arguments before integral coercion can bypass exact-amount checks. Three real decoder regressions fail before the fix and pass afterward. Current local evidence: 25 connected/318 affected application tests, 51 host assertions, Ruff, eleven README examples and source/wheel build pass. No prompt or supported string-valued tool-schema change and no new paid/geographic call. Earlier CI evidence belongs to `6c8c784` unless a newer run is cited.

This repairs the reproduced decoder bug, not the wider source-normalization, decimal-scale derivation, correction/reference/negation or full extraction-binding gaps documented in single_order_intake_plan_reconciliation.md. Independent review remains pending; broad language intake and T001 are not complete. The local preview is for invented-data testing, not company submission. Dashboard 27/59 remains a narrow composition checkpoint.

## Bounded independent review: two open readiness findings — 2026-10-28

The independent plan chat published a bounded alignment review at workspace branch `eced926`, reviewing original application `6c8c784`. Its existing offline probe was read and rerun against current application `446180d` without modifying source or invoking a model/network. One unchanged reference control passes; **two deliberately bad proposals still reach ready state**: price `999` cites source `18.4500`, and a clipped negated fragility phrase permits `fragile=true` although the reference is false. Expected probe exit 1 confirms these findings remain open. These are validation negative controls, not observed LLM failures or an error rate. The copied probe stays in ignored scratch; the separate plan branch/experiment is not merged.

Current status is local invented-data wiring, not source-grounded intake acceptance. The published type/coercion fix does not address these mismatches. A proposed next hardening step would check supported numeric/negated-fragility interpretations against source and hold unsupported/ambiguous forms for clarification. The owner answered “did not get it”; this is a request for explanation, **not approval**. No such hardening is implemented or new normalization policy assumed. Exact source checks and their language/clarification limits need agreement. Final independent review/acceptance remains open; T001 and geographic pause remain unchanged. See single_order_intake_plan_reconciliation.md for evidence and scope.

## Final semantic review call — owner proposal, 2026-10-28

Source: the owner proposes “a reflection model call to verify all the fields at the end after the model finishes everything”, using the whole conversation, tools and evidence. This is a proposal under discussion, not approval to implement or run paid calls. The earlier strict-unsupported and softer deterministic source-check alternatives were not accepted. The owner correctly raised the risk of rigid rejections when language coverage is incomplete.

Assessment: 8/10 as a proposed semantic review layer. A separate call could audit contextual meaning, correction history, negation and omitted details without requiring an exhaustive phrase rulebook. Its benefit for WASEL is unmeasured. A second invocation, even with a separate reviewer role, is not independent truth and may repeat or introduce mistakes. Keep existing code validation, trusted identity/defaults, source membership, state/check/summary binding and confirmation permissions; company/geographic truth remains outside a conversation reviewer.

Recommended starting shape, not accepted: a fresh read-only reviewer invocation when intake appears complete, before final summary/approval. Inputs contain the original full relevant conversation in order, candidate order, trusted supplied context/default provenance, unresolved issues and relevant structured tool results/evidence. Label model proposals as claims rather than facts; prioritize the merchant's original wording. Review every candidate field AND scan for omitted information, superseded values, conflicts, negation, missing details and completion/address-clarification state. Return per-field supported/contradicted/uncertain findings with source references and concise explanations, not private reasoning. The reviewer has no tools to edit, confirm, create, send or independently run company/geographic services. Findings return to the existing intake agent for correction from clear existing information or merchant clarification. A later business correction needs a current review; harmless acknowledgements must not churn order revision/timestamp. Cache/review timing for later messages needs explicit design so a missed correction is not hidden by a first-model no-change classification.

Open choices before product changes: whether review is a required gate; exact position relative to checking/summary and final approval; reviewer instructions and read-only authority; whether/when intake can repair from existing unambiguous evidence versus ask; disagreement/uncertainty/failure behavior and bounded repair attempts; same selected model versus another verified endpoint; review freshness and later-message triggers; full-context size/failure policy; added latency/call ceiling and separate intake budget; owner-reviewed real-LLM comparisons measuring missed errors and false alarms. No numeric acceptance target or extra allowance is assumed. Existing US$2 intake authorization is not an authorization to reset it or use geographic allowance. Current application remains `446180d`; no source-check or reflection gate exists.

Primary research checked for scope only: [Self-Refine](https://arxiv.org/abs/2303.17651) reports improvements on its evaluated tasks, while [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) finds intrinsic reasoning self-correction can fail or degrade results. Their abstracts do not establish WASEL extraction/review accuracy, Gemini performance or the proposed architecture's efficacy. No full-method replication is claimed; actual owner-authored/reviewed cases and real model predictions are required.

## Semantic reviewer boundary — accepted revision, 2026-10-28

Source: owner “yes exactly the way i want it” in response to the recommended read-only reviewer and intake-owned corrections/conversation. Accept the required semantic review before the final summary. Supply the original full conversation, candidate, trusted defaults and structured tool evidence. Review each field and omitted information, corrections, negation and conflicts. Return findings to the existing intake agent, which corrects from clear existing evidence or asks the merchant. No reviewer authority to edit state, approve, send, create or invoke geographic/company services. Existing code guards stay. This supersedes the preceding proposal's unaccepted status for this boundary only.

[Reviewer instructions draft](semantic_review_instructions_draft.md) makes the intended role reviewable; detailed wording/output schema is not yet an accepted runtime prompt. Proposed next choices, not yet answered: one automatic repair plus one re-review before merchant clarification for unresolved issues; and failed review leaves the draft pending without an automatic retry or final summary/approval. Later-message freshness, context limits, call/latency ceilings, endpoint choice and real-LLM evaluation criteria still need resolution. No extra budget is granted; use the existing separate US$2 ledger only after checking it and settling call bounds. No paid call or product edit in this discussion. Known bad-proposal controls remain open; a proposed reviewer is not evidence of a fix. T001, simulated service labels, geographic pause and separate submission ownership remain unchanged.

## Repair limit accepted; reviewer fallback requested — 2026-10-28

Source: owner answered “Yes, one repair and re-review”. Accept at most one automatic evidence-backed correction attempt by the intake agent and one semantic re-review. If intended meaning remains unclear, ask the merchant; do not loop. This settles the repair-count question from the preceding entry.

Owner did not accept the proposed no-automatic-retry failure policy. They request a different-model fallback if the reviewer model is unavailable, observing that an OpenRouter outage can affect both roles. Treat this as a requested revision of the earlier no-fallback direction for the reviewer, not a selected backup endpoint or an implemented change. Existing runtime still has no fallback. The assumption that a working intake implies a working reviewer is insufficient: separate requests can fail at different times, and rate limits, timeouts or invalid responses can affect one call. A different model on the same gateway does not eliminate the gateway dependency.

Recommendation, awaiting answers: one explicitly approved backup attempt on technical review failure, never on semantic disagreement/uncertainty; same read-only instructions, source context, data restrictions and bounded existing intake budget. If neither returns a valid review, leave the draft pending with an interruption message and hold final summary/approval. Exact eligible failure classes, backup endpoint/price/data-policy verification, freshness/context bounds and total turn ceilings remain to settle before product changes or paid calls. Do not infer authority to bypass review, relax routing safeguards, add direct-provider integration or use geographic allowance.

Official [OpenRouter model-fallback documentation](https://openrouter.ai/docs/guides/routing/model-fallbacks) describes ordered model alternatives after request errors; its automatic fallback triggers are broader than this proposed availability-only policy. The application must control the agreed triggers rather than assume default routing matches them. [ZDR documentation](https://openrouter.ai/docs/guides/features/zdr) describes endpoint routing restrictions; backup suitability still requires endpoint-specific verification. No backup model selected or tested. No product, geographic, submission, transcript or paid-call change.

## Technical-failure fallback and merchant review — accepted revision, 2026-10-28

Source: owner answered “Yes, one backup attempt” to one backup-model attempt for technical reviewer failure with unchanged instructions/data restrictions/budget, and requested “give the output in that case without review since it will be checked by the merchant and confirmed” if neither reviewer returns a valid review. Accept one backup attempt. If both attempts fail technically, show the full summary as automatically unreviewed and allow ordinary merchant confirmation under the existing code-owned checks, current-summary binding and correction rules. Record the unavailable semantic-review status alongside that summary/confirmation; never report a passed review. This revises the earlier required-successful-review boundary and supersedes the proposed hold-summary/approval-on-exhausted-failure policy, which the owner did not accept. Review is required to be attempted under agreed bounds, but successful review is not mandatory during an exhausted technical outage.

The exception does not waive a returned semantic finding, unresolved intake issue, missing required input, invalid correction, blocking check, stale summary or failed intake interpretation. A reviewer finding an error or uncertainty goes back to intake for the already accepted one evidence-backed repair and re-review or merchant clarification. A technical failure after a finding must not erase that finding. No model switching to escape disagreement. Merchant confirmation remains confirmation, not automatic semantic verification or company acceptance. Company submission is outside this increment and its owner must consider the explicit unreviewed status before future integration; no submission policy is inferred here.

Assessment: 6/10 for this availability/risk tradeoff. Merchant review adds an opportunity to catch mistakes, but there is no measured WASEL evidence that it reliably catches extraction errors. A visible unavailable-review label and retained status make the limitation explicit; they do not establish accuracy. No success guarantee is claimed.

Remaining before implementation: exact technical-failure classes (including malformed/truncated output versus local context/budget/configuration gates), freshness on later merchant turns, selected primary/backup endpoints with data-policy/price checks, total bounded attempts/cost/latency and owner-reviewed real-LLM evaluation. Do not turn an intentional local guard into a reason to bypass review. Existing separate US$2 intake ledger is unchanged; geographic work/allowance and T001 remain paused/unresolved. This is an accepted behavior revision, not implemented product code or paid-test evidence.

Next freshness question is pending: review every later merchant reply once a summary exists, including apparent approval/acknowledgement, so a first-model no-change classification cannot hide a correction. Recommendation adds a review call but preserves order revision/timestamps for genuine no-op replies. This has not yet been accepted.

## Later-reply review — accepted, 2026-10-28

Source: owner “Yes, review later replies too” accepts review of every later merchant reply after a summary exists, including apparent approval or acknowledgement. The review must not be skipped solely because intake classified the message as no-change. Include the latest message and full prior conversation with current candidate/evidence. Code must not finalize a new confirmation before this review attempt and the agreed technical-failure outcome are known. Genuine no-op replies preserve order revision/timestamps and existing exact-order checks; trace/review-attempt metadata may change. Business corrections still invalidate the old summary/approval through existing guards. This settles freshness at the merchant-turn level; exact input/result binding remains an implementation requirement, not a claim of existing code.

Next proposed execution bound, awaiting answer: at most six paid model calls per reviewed turn, with at most one backup attempt total in that turn. Count: initial intake proposal, first review, optional intake repair, optional re-review, one technical-failure backup shared across those review passes, final merchant-facing reply. A normal reviewed turn uses three calls. No automatic retry of the intake/reply call. With current US$0.06 per-call conservative reservation, require up to US$0.36 headroom for a reviewed turn; this is reservation accounting, not a quoted invoice. Keep the existing total US$2 ceiling, do not reset it, and recheck live ledger before any paid call. This six-call bound and shared-backup interpretation are proposals, not inferred acceptance. Primary/backup endpoint, exact technical failure/context limits, latency bounds and owner-reviewed real-model acceptance remain pending.

## Reviewed-turn call ceiling — accepted, 2026-10-28

Source: owner “Yes, use this call limit” accepts at most six paid model calls per reviewed turn: initial intake, review, optional repair, optional re-review, one backup attempt shared across review passes, final reply. Normal reviewed turns use three. No additional automatic intake/reply retry. Require US$0.36 reservation headroom at the existing US$0.06 rate before starting a reviewed turn; actual accounting remains conservative reservation, not invoice guarantee. Existing US$2 total is unchanged and must be checked before paid calls. This supersedes the immediately preceding proposed/unanswered status of the execution bound. It does not select a backup endpoint, extend latency/context limits or accept a numerical accuracy target.

## Review visibility and failure classes — accepted revision, 2026-10-28

Source: owner answered “1)ok”, “3)yes”, “4)ok” to the proposed failure rules, rejected merchant-facing internal-review disclosure under point 2, then answered “yes” to the clarification that the merchant sees normal summary/confirmation while review status remains internal and intake still receives findings. This supersedes the earlier merchant-visible “Automatic review unavailable” label. The semantic review process, backup choice and technical review outcome stay internal. On exhausted technical review failure, show the normal full order summary and allow ordinary contextual confirmation under current code guards. Retain internal outcome alongside the exact candidate/summary/confirmation; do not manufacture a passed semantic review or claim verification that did not occur. Supplied/simulated integration labels in the local test interface remain required; hiding internal review mechanics does not turn simulated services into company facts.

Accepted failure classes: reviewer timeout, service failure or unusable response permits the one shared backup attempt. If both fail, use the agreed merchant-summary continuation. Missing credentials, insufficient budget or oversized full conversation instead stop processing with a clear explanation; do not silently shorten context or bypass the guard. Returned semantic errors/ambiguities go to intake for correction/clarification; model switching cannot bypass them. All earlier code-owned required-field, invalid-correction, check, current-summary and actor/event guards remain. No new company submission authority.

This settles the failure-class distinction and merchant visibility question. Primary/backup endpoint selection and verification, exact latency bounds, detailed reviewer schema/instructions and owner-reviewed real-LLM evaluation still need completion. The call ceiling remains six (three normally), one shared backup, US$0.36 reservation headroom within the unchanged US$2 intake total. T001 and geographic pause remain unchanged. Application is still 446180d; no reviewer implementation or paid-test evidence is claimed.

## Reviewer backup comparison — proposal, 2026-10-28

No inference or credential access. Public [model inventory](https://openrouter.ai/api/v1/models), candidate endpoint metadata and [ZDR endpoint list](https://openrouter.ai/api/v1/endpoints/zdr) were checked on 2026-10-28. Public metadata is time-sensitive eligibility/capability evidence, not a guarantee of routing availability, policy compliance or WASEL reasoning accuracy. Runtime must enforce data_collection=deny, zdr=true, exact selected route, required parameters, bounded prices/tokens and no unapproved route fallback. No native/server tool is enabled merely because endpoint metadata advertises one.

| Candidate and serving route | Advertised input / output per million tokens | Public ZDR listing | Advertised structured outputs | Assessment |
| --- | --- | --- | --- | --- |
| Cohere Command A+, cohere/command-a-plus, route cohere | US$0.30 / US$1.50 | Listed | Yes; response_format also listed | Recommended backup candidate; different model and serving provider from current Gemini/Google. 192,000 context, 128,000 max prompt tokens in endpoint metadata. |
| Claude Haiku 5.5, anthropic/claude-haiku-5.5, route google-vertex/global | US$0.10 / US$0.50 base; US$0.50 / US$2.50 above 100,000 prompt tokens | Listed | Yes | Lower advertised price but shares the primary Google serving route; less provider separation for outages. |
| Claude Haiku 5.5, route amazon-bedrock | US$0.10 / US$0.50 base; same higher-context tier | Listed | structured_outputs absent; response_format listed | Different provider, but strict structured-output compatibility needs additional verification; do not infer JSON-schema support from response_format alone. |

Primary checkpoint: google/gemini-3.7-flash on google-vertex/global remains listed in ZDR metadata, status 0, structured_outputs/response_format advertised, US$0.75 / US$3.75 per million, matching current caps. Do not change primary or use flex/priority routes automatically. Status 0 is a metadata checkpoint, not a live generation result.

Recommendation: 8/10 as an endpoint-selection candidate for Cohere Command A+ on route cohere. It meets advertised structured-output/price/ZDR constraints and removes the primary Google serving-provider dependency, while retaining the shared OpenRouter gateway dependency. No comparative extraction/review quality or Arabic/Arabizi accuracy has been measured for either candidate. Owner selection is pending; the existing budget does not expand. Before implementation acceptance: validate actual response schema, route/data restrictions, token/latency behavior and source-grounding negative/positive controls with real calls within the remaining separate intake allowance. Model metadata alone does not close known readiness findings. No product or geographic edits, paid call, transcript persistence or submission integration.

## Provisional backup selection and replaceable models — accepted, 2026-10-28

Source: owner “yes, we are still testing models” accepts cohere/command-a-plus on route cohere for reviewer-backup testing, subject to real reviewer tests and existing data/budget guards. They explicitly expect continued model experiments after the system works. Retain google/gemini-3.7-flash on google-vertex/global as the current primary; this is not a permanent production model choice or comparative quality result. Supersedes the preceding proposal's pending-selection status.

Model/provider choices belong in explicit test configuration, separate from intake rules, reviewer instructions, tool authority, call ceilings and failure behavior. Record selected model/route/instruction version in internal test evidence so a comparison identifies what actually ran. A model swap does not silently authorize extra calls, geographic allowance, relaxed data restrictions, new tools or a different order policy. Recheck endpoint capability/data-routing/price eligibility and the actual remaining separate intake ledger before paid calls; model compatibility and quality require real evidence. No fallback route should be auto-expanded beyond the explicitly configured selection.

The current application/host still has no semantic reviewer; configurability described here is an accepted implementation requirement, not a shipped capability. Detailed reviewer wording/schema, latency handling and owner-reviewed real-model acceptance remain to complete. The instruction draft remains reviewable in semantic_review_instructions_draft.md; it introduces no new reviewer tools. No paid call, credential access, transcript or geographic work in this decision-record task.

## Reviewer instructions accepted; implementation authorized — 2026-10-28

Source: owner “all agreed” accepts the consolidated instruction review and the referenced detailed draft. Implement the read-only field/omission/context audit with no tools, evidence-backed findings to intake, accepted bounded repair/fallback/visibility/confirmation behavior and configurable provisional models. Routine execution choices retain existing 35-second call deadline and full-context size guard; no extra model attempts or budget. Completion requires actual model calls on preserved owner/reference controls plus offline transition/failure/binding regressions, and honest reporting of remaining owner-authored language acceptance/T001. No company/geographic truth or broad accuracy is inferred.

## Real reviewer findings and replacement backup — accepted revision, 2026-10-28

During implementation, the initial Gemini structured-output schema was rejected (HTTP 400); inlining its portable subset fixed it. Three preserved controls then passed. Cohere Command A+ exhausted the existing 2,400-output-token cap in all three attempts, including optional reasoning disabled and concise-output instructions; its actual compatibility is not established and it is not a working backup. No output/call/budget cap was raised. A later blanket disabled-reasoning setting was rejected by Gemini, whose live public metadata says reasoning mandatory; per-model metadata handling fixes this. Oversized whole-record fixture evidence caused a legitimate context guard stop; exact per-field quotes and existing owner “proceed” wording now seed the fixture without dropping conversation content. Final primary controls and connected owner approval/acknowledgement/city-only probes pass, with exact costs to be recorded at completion. Failed unknown-cost calls retain their reservations.

Owner questioned sharing Google for a replacement. Public ZDR routes outside Google were compared; DeepSeek V4.1 Flash on Fireworks was proposed but not accepted or called. Owner asked for “gpt 6.1 luna”. Official OpenAI model pages and current OpenRouter inventory list GPT-6 Luna, not that exact requested name. Owner explicitly answered “Yes, test GPT‑6 Luna on Azure”. Select openai/gpt-6-luna / azure provisionally for backup testing, superseding Cohere selection and the unaccepted Haiku/DeepSeek alternatives. Existing metadata lists ZDR and structured_outputs/response_format, US$0.10 input / US$0.50 output per million base tokens and max_completion_tokens (not max_tokens). No GPT call was made before this acceptance. Keep all earlier policy/data/call/budget guards. This selection is an experiment, not accuracy evidence or a permanent choice.

Sources: [official GPT-6 Luna page](https://developers.openai.com/api/docs/models/gpt-6-luna), [official model catalog](https://developers.openai.com/api/docs/models), [OpenRouter model inventory](https://openrouter.ai/api/v1/models), [ZDR routes](https://openrouter.ai/api/v1/endpoints/zdr). Direct OpenAI pricing is distinct from OpenRouter route pricing; runtime must verify its exact route before calls.

## Semantic reviewer local implementation — 2026-10-28

Application `31ac53f5bf5d4b8834d0831021422acd1c654bea` on `codex/single-order-intake` implements the agreed read-only full-context audit before summary/new confirmation, every later reply, exact source/input binding, one intake repair/re-review and persistent semantic holds. Missing backend/local guards stop processing. The host permits one shared technical-failure backup, keeps outage status internal and allows normal merchant confirmation only without unresolved findings and under existing code/check/summary guards. Genuine no-op replies retain business revision/timestamps.

Runtime files: `intake/semantic.py`, `semantic_instructions.md`, updated `review.py`/`instructions.md`, plus `tests/integration/test_semantic_intake.py`. The workspace host maps verified route/token/reasoning capabilities and exposes model/route configuration: current Gemini/Google primary and provisional GPT-6 Luna/Azure backup. Cohere failed three bounded attempts and is superseded; Haiku and DeepSeek were discussed but not selected/called. Six calls maximum, normally three when reviewing, 2,400 output tokens, configured 35-second HTTP timeout and US$0.36 reservation headroom under the existing US$2 total. No new spending allowance.

Evidence: 40 connected intake tests (15 semantic additions), 333 affected application tests with geographic executor composition deselected, 9 host tests, 51 host assertions, Ruff, eleven README examples and source/wheel build pass. Both real reviewers passed the same three preserved unchanged/price/negation controls. Primary connected approval/acknowledgement/city-only probes and actual GPT backup approval with a scripted primary-review outage pass. This is narrow control/wiring evidence, not broad Arabic/English/Arabizi accuracy, live integration or independent acceptance. No transcript saved. Ledger checkpoint: US$0.477428450 committed/reserved, US$0.237428450 reported, US$1.522571550 remaining; 52 calls, four unknown-cost holds (two historical, two new HTTP-400 attempts). Raw Intake still proves traceability rather than semantic truth; future model review can still miss errors or raise false alarms.

Reservation `f7b47a4` was published on shared workspace main before app edits, extending intake ownership without overlapping separate submission. Task branches are published, not merged into application main or deployed. New preview `http://127.0.0.1:8769/` preserves old in-memory previews at 8766/8767/8768. T001, owner-authored broad language acceptance, portable optional-field deletion and real company/channel capabilities remain open. Geographic code/providers/prompts/evaluations and submission/recovery are unchanged. Dashboard stays 27/59 and only the narrow local composition is green.

The first connected backup attempt ended with an unusable final natural reply; it did not establish complete success. Removing tools from the explicit final-reply phase fixed that path, and the rerun passed. Initial failed attempts and narrow fixtures remain labelled as such; no company validation rules or broad model superiority are inferred. The repeated raw bad-proposal probe targets Intake.apply without the configured semantic coordinator; semantic source correctness remains a model judgment, not a deterministic guarantee.

Application [CI run 40766197643](https://github.com/haf330/WASEL/actions/runs/40766197643) passed for exact `31ac53f5bf5d4b8834d0831021422acd1c654bea`. It is the existing offline CI workflow, not a live geographic campaign. Fresh preview/config/empty-session HTTP assertions and browser-script syntax pass on 8769 without a paid call or owner-session reset. Dashboard export matches its renderer; inventory remains 27/59. These are structural checks, not a new visual or screen-reader QA claim.

## Owner conversation inspection and deferred model evaluation — 2026-10-28

Owner defers model selection until later and requires evaluation of latency, cost, accuracy and other relevant metrics. No model/configuration swap is authorized by this deferral. Suggested future measures, not newly accepted thresholds: end-to-end latency distributions, cost per completed order including repairs/fallbacks, field and conversation-decision accuracy, false approvals/holds, schema/tool compliance, technical failure/recovery and merchant clarification burden across supported languages.

Read-only inspection of the current 8769 five-turn owner run found an address-adequacy gap. Initial town-only input was correctly challenged. A subsequent generic unnamed local landmark was then classified adequate; both the pre-summary and approval semantic audits supported it. No specific landmark identity or equivalent useful direction was established, and no explicit merchant inability to provide more was recorded. This does not prove the destination cannot be resolved; it shows premature adequacy without the accepted specificity evidence. Existing accepted guidance already requires useful destination detail, allows a specific landmark/building/directions instead of a street and rejects component-presence-only adequacy. Do not turn this into a mandatory named-street rule or change the geographic resolver.

Expected next behavior under that guidance: ask which landmark or request another useful locator. Only explicit inability to add useful detail after a question permits the accepted insufficient-address review path. A completion/approval phrase alone does not establish that inability. Proposed focused follow-up: reinforce this distinction in intake and reviewer instructions and verify it with this owner-authored case plus positive specific-detail and explicit-no-more-detail controls. This inspection does not implement or claim verification of that fix.

Other observed behavior: source-backed extraction and original/clarified address preservation; explicit completion before summary; natural approval against the current summary; two internal semantic passes, with no repair/fallback; revision and draft timestamp unchanged on approval. Checks remained labelled simulated, geographic result unresolved for missing mapping, no company creation. Two merchant-facing messages repeated the approval request at summary time; minor wording duplication. Twelve calls in this conversation reported US$0.06157800. This is cost metadata, not a latency measurement or broad accuracy result. No raw transcript, customer identifiers or exact address retained in this note; no new model/geographic call, session reset or product edit.

## Accepted sequencing: Stage 3 planning with Stage 2 gaps deferred — 2026-10-28

Owner agrees to move toward Stage 3 while recording and resolving the remaining Stage 2 gaps later. This is a sequencing decision, not Stage 2 completion or production acceptance. Current single-order local workflow remains implemented with hardening/acceptance pending. Defer the generic-landmark clarification/reviewer fix, broader owner-authored incomplete/conflict/correction/language tests, eventual real geographic composition after the pause, T001 incomplete-input retention and later model evaluation (latency, cost, accuracy and other relevant metrics). Minor duplicate summary/approval wording and portable optional-field deletion remain recorded gaps. Broader Stage 2 work, including batch intake and company submission/recovery, is not completed by the single-order slice.

Stage 3 in the current plan means pickup coordination, not company order submission. Begin with scope/contract discussion using explicitly supplied or simulated company orders, pickup context and recipients. A local merchant confirmation is not proof of company creation or pickup readiness. The plan's assumptions about ready-order search, status/time windows, pickup address and branch/CS notification require agreement and external capability verification before implementation; no company rule, API or delivery guarantee is inferred. Keep live WhatsApp/company integration excluded until separately agreed. Preserve the separate confirmed-order submission owner/reservation f3830a9 and geographic pause. No competing product implementation or branch merge is authorized by this note. Deferred acceptance gaps must be revisited before claiming complete/live readiness.

## Semantic review context management — direction accepted, 2026-11-16

The CR-4a live check stopped a three-message order at the playground's 48 KB request guard: the
semantic review request resends every past proposal with a full state copy, every past review
and the whole 15.5 KB intake instructions. Owner: “we need to manage the context instead of
increasing the cost”, then “i like the new proposed design”. Direction: (1) the full merchant
conversation is always sent, never cut; (2) past proposals become a short list of changes
(field, old and new value, source message) instead of full state copies, with the current order
state sent once; (3) only the latest review and anything it left unresolved; (4) the three
definitions the reviewer needs (intent, address quality, review decision) move into its own
instructions instead of sending the intake instructions, keeping a fixed prefix for prompt
caching; (5) the size guard stays as a safety stop. Next: measure sizes offline, then a live
old-versus-new comparison of reviewer verdicts with its own go-ahead. The main intake call's
growing history is to be measured before any change.

Built 2026-11-16 (owner: “Yes, build it”), app `92a2c48`: compact request and definitions in the
reviewer instructions; offline sizes in `experiments/review-context/` (about half). Reviewer
verdict quality on the compact input is not yet checked live.

Comparison approved 2026-11-16 (owner: “Approve and run”): six labelled reference conversations
in `experiments/review-context/cases.json` (SHA-256 `3f769a5597a5b3348525d1688a7ffbe146056ec7810420b66aa38d5501bead0d`), clean and
corrupted, old and compact format, one call each: 24 calls on the playground intake budget
(Luna, Azure). Bar: the compact format gets right every case the old one gets right.

Run 1 result 2026-11-16: 24 calls, USD 0.0199. Real mistakes caught 5 of 6 in both formats; but
the compact format flagged `parcel_service` on 5 of 6 clean orders (old: 2 of 6), so the bar is
not met. Likely the compact reviewer lacks the intake rule that an unknown parcel category is
acceptable. Details: `experiments/review-context/runs/2026-11-16-live-1/review.md`.

Owner 2026-11-16: “Yes, fix and rerun”. Add to the reviewer's instructions, in general terms,
that an unmentioned or unknown parcel category is acceptable and never a finding by itself;
save the reviewer's explanations in the runner; rerun only the compact format on the same six
cases (12 calls, about USD 0.01).

Run 2 result 2026-11-16 (app `7c0509b`, compact only, 12 calls, USD 0.0073): no false alarms,
every usable answer right (9 of 9), 3 of 12 unusable (two unknown field names, one quote not
from the merchant). Unusable answers also occurred in the old format (3 of 12). Proposed next:
restrict the reviewer's field names to the agreed list in its output format.

Owner 2026-11-16: “go on”. The reviewer's structured output (already strict JSON schema) limits
`field` to the agreed audit field names; code keeps its check as a safety net. The runner saves
raw answers; rerun the compact format on the same six cases (12 calls, about USD 0.01).

Run 3 result 2026-11-16 (app `aceb8bb`, 12 calls): 10 of 10 usable answers right, no false alarms,
no unknown field names; 2 unusable, both r11, quoting WASEL's own summary as evidence. Open: how
the reviewer may refer to WASEL's messages.

Owner 2026-11-16: “Yes, do that”. Evidence stays merchant-only: the reviewer's instructions say
evidence quotes come only from the merchant's messages, and WASEL's own messages (such as a
summary) are referred to in the explanation. Rerun the same 12 calls.

Run 4 result 2026-11-16 (app `3384668`, 12 calls, USD 0.0078): 12 of 12 right, no unusable
answers. The compact review request is in use; one call per variant, so not a reliability rate.
