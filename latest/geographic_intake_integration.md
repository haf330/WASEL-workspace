# Geographic resolver and current intake connection — assessment, 2026-10-29

> **Superseded 2026-11-01.** This describes the previous geographic resolver, replaced by the tool-loop resolver (application `25ccb09`) and deleted (`0653235`). Kept as history; current behavior is in `WASEL/docs/routing-intake.md` and `WASEL/docs/geography.md`.

**Historical checkpoint:** its mandatory-weight and 10 kg test rules are superseded
by the 2026-10-31 [explicit parcel-service decision](parcel_service_classification.md).
Exact weight is optional; categories need source evidence, and unknown dual-service
routing remains unresolved/nonblocking. The dated live evidence below is historical
and does not establish acceptance of the changed classification prompts/tools.

## Verified bounded integration and remaining gaps — 2026-10-29

The accepted answers are in `core_order_intake_discussion.md`: legacy Beirut test scope, owner-reported company-reference external-processing approval, sole assignment at all weights and dual-service >10 kg rule. They supersede the pending choices in the dated assessment below. Intention `90a0d61` / main reservation `f621898` preceded implementation; completed geographic code merged cleanly at `831d3ea`. The independent reference and original workbook remain unchanged and private.

Implemented product files are `wasel_core/intake/state.py`, runtime instructions, `wasel_runtime/routing_reference.py`, `intake_geography.py`, the HTTP parent-limit hook and `examples/routing-intake.toml`. Shared workspace host/probes remain in `experiments/intake-playground/`. Required weight is configured in that host; the generic draft field remains optional. Local reference retrieval exposes only eligible assignments with source-row references and content/policy version binding. Bilingual normalization, optional written articles and bounded spelling similarity improve recall but do not establish geographic truth. Exact local name hits can exclude other alternatives; landmark-only/map-only and unseen transliterations can miss the correct area. Empty/partial candidates remain explicit; full-catalogue model context is not used.

Offline checks include the unchanged original workbook hash and local Achrafiye BM01/WH3 versus BC12/WH2 service policy. Suite evidence: 1,050 app tests; 11 host tests including shared six-start retry/reply bounds and stale-source hiding; 51 preserved fixture assertions; lint/format, eleven README examples, source/wheel build and installed-wheel imports/prompt/local-loader verification. Config/provider failures remain explicit. Synthetic tests validate contracts and policy, not actual reasoning.

Live checks use preserved `examples/geography/development.json` dev-01/dev-19 address texts, existing invented structured order fields, controlled total weights and the owner's existing `perfect`/`proceed` wording. No replacement merchant conversation set or transcript file was authored. Initial intake balance was already US$0.539006450 reserved, reflecting earlier owner activity; use actual ledger reads rather than the older US$0.477428450 checkpoint.

| Probe | Observed result |
| --- | --- |
| dev-01 at 10 kg, then actual intake/audit/reply | Resolved BM12 / BEY-WH3; semantic audit passed; three intake starts after structured setup |
| Same address, structured correction to 11 kg | New request/summary and resolved BC13 / BEY-WH2; subsequent semantic audit passed |
| dev-19 at 11 kg | Resolved BC12 / BEY-WH2; this area has two assignments, not a sole route |
| Missing weight, otherwise complete structured fixture | Actual reply asks for total kilograms; no geographic request while weight missing |
| Structured weight answer after that question | Actual automatic proposal/audit/geography/summary/reply path passed within four model starts; BM12 / BEY-WH3 |

Two initial probe assertions were wrong and corrected without changing product behavior: checking for absent confirmation after a later valid approval, and expecting dev-19 to be a sole-route area. The live outputs were correct. Those runs stopped at the bad assertions; only remaining checks were then run. Sole-route all-weight behavior is verified offline, not claimed as a separate live sole-route probe.

There were twelve new intake model calls, US$0.100892250 reported, and four geographic model calls, US$0.016626750 reported. Geographic allowance conservatively reserves upper bounds: +US$0.06624750, now US$5.41946733 reserved / US$4.58053267 remaining. Intake now US$0.639898700 reserved, US$0.399898700 reported, US$1.360101300 remaining; 76 total calls, four unchanged unknown-cost holds. No ledger reset, new allowance, Google evidence request or final30/full campaign occurred. Geographic calls took 5.47–7.85 seconds in this sample; no latency guarantee follows.

Before calls, exact Gemini 3.7 Flash / google-vertex/global endpoint metadata, required structured-output/tool capabilities, ZDR eligibility and US$0.75/3.75 per-million prices were rechecked. Google official pricing retained the US$0.017 conservative request bound; unused model candidates were not freshly verified. Sources: [OpenRouter endpoint metadata](https://openrouter.ai/api/v1/models/google/gemini-3.7-flash/endpoints), [ZDR](https://openrouter.ai/docs/guides/features/zdr), [Google pricing](https://developers.google.com/maps/billing-and-pricing/pricing). No model/provider swap.

Fresh preview 8770 preserves older owner sessions. Safe current result/diagnostics and returned Google attribution links are available in the inspector; no Google source display was exercised by these zero-evidence live calls. Browser review confirms the empty routing-enabled page and geographic-mode text; broader visual/accessibility QA is not claimed. Full coverage/production IDs, verified aliases/boundaries, actual bulky rules, broad language/geographic acceptance, T001 and live company/channel integration remain incomplete. Publication is paired task branches, not product-main integration or deployment.

## Publication checkpoint

Application `e998bebd426938e5955ddbbfcd51615de73dfe24` with merge `831d3ea` and matching workspace implementation checkpoint `d95cf241cd2e890c06c1e6274aa64a9ddbe973b0` are published and remote-verified. Shared-main reservation closure `06b54170f09180b84179d556eea415265fdd8eaa` preserves the separate reconciliation owner. [CI run 40918808530](https://github.com/haf330/WASEL/actions/runs/40918808530) completed successfully for the exact app commit. This later documentation checkpoint records publication/CI only. Transient GitHub DNS failures recovered; the connected GitHub tool cannot access these private repositories, so established Git/gh transport was used. Task-branch publication remains separate from product-main integration/deployment.

## Historical assessment before implementation

## Implementation readiness questions — 2026-10-29

Owner asks whether to start implementation and what remains blocking. Intention `1b572e1` precedes this readiness check, from workspace `00a780b` / application `31ac53f`. The curated test-data scope, all-order required weight, provisional total-order >10 kg rule, minimum normal-route overrides and nonblocking geographic uncertainty are already settled. Do not ask those again.

Re-read the local JSON: 163 retained area labels have legacy group Beirut; 136 have a bulky assignment and **27 have only a normal assignment**. No bulky rows occur outside that legacy group. A single ordinary row inside that group is not evidence for using the normal branch on a heavy order. Before defining service selection, ask these material questions (answers pending):

1. May the test version explicitly use legacy group Beirut as its Beirut routing scope? Recommendation: yes as a test assumption, not a verified company boundary.
2. For >10 kg orders in those 27 normal-only areas, should supported area information survive while unsupported branch/route fields remain unresolved for operations? Recommendation: yes; no invented bulky assignment or silent normal fallback. Existing geographic nonblocking behavior remains.
3. Has Talabetak approved sending its company reference to the configured external LLM/geographic services? If not confirmed, recommend keeping company data local and using invented mappings for initial real-model wiring tests. Curation and owner test-policy choices do not establish company processing permission. Preserve provider-specific minimal-data boundaries; Google receives necessary geographic queries/links, not the route catalogue.

Read only credential key names/presence and the existing geographic ledger: both required key names are present in the local ignored credential file; environment variables are not loaded in this shell. Presence does not verify usable credentials/provider access. Ledger remains US$10 limit / US$5.35321983 reserved / **US$4.64678017 remaining**, unchanged. No live settings file exists at the geographic branch's tracked template path in the current intake checkout. Reconcile the reviewed geographic code/configuration, verify actual endpoint/data/price settings and current usable budget before live calls. This is agent-owned technical work, as is publishing the shared task reservation before application edits; no extra model choice, new allowance or blind branch merge is inferred.

The intended increment is the local intake/checker/resolver/review connection with curated reference loading, code-owned service policy and freshness after address/weight changes. Keep company checks simulated and submission/live WhatsApp excluded. Existing uncertain-address clarification, original-input preservation, confirmation guards, transient incomplete state and separate usage ledgers remain in force. No provider/model call, product test, product edit, pause-wide benchmark restart, deployment or main merge occurred in this assessment. Three living documents, product README and dashboard reviewed; no accepted scope, implemented status or 27/59 count changes follow merely from asking these questions.

## Superseding test-data scope decision — 2026-10-29

Owner now chooses an independent curated working reference: exclude explicit warned areas, select the lowest-numbered normal route for retained conflicts, and keep only needed fields while preserving separate bulky assignments. This answers the earlier Achrafiye-only versus wider-data question in favor of the curated test dataset. Preparation is complete at 2,525 areas / 2,661 assignments, after 248 warned areas and seven alternative ordinary rows are removed; see `experiments/routing-reference/README.md`. The JSON working copy, audit and XLSX are local ignored files under `scratch/routing-data/`; use this dataset for subsequent test integration. It is a partial, owner-overridden company-derived reference, not verified production routing or permission to send it externally. Intake weight enforcement, actual resolver wiring, branch compatibility, scoped implementation reservation and real-LLM verification remain unimplemented; no product integration or benchmark restart occurs here. Earlier scope-pending statements below are historical and superseded by this decision.

Owner asks to start connecting geographic resolution to the current intake. This record identifies the existing connection and gaps; no product implementation or paid call is included. Bases: workspace `f1c2f230e30a884d0d9dda1ab4efa1c128875a9e`, application `31ac53f5bf5d4b8834d0831021422acd1c654bea`. Intention `3697841` preceded inspection. Both origins fetched; existing branches and user workbook/lock file preserved.

## Existing code and branch facts

- `SingleOrderConversation` already invokes `OrderChecker`, which invokes an injected `GeographicResolutionPort`. There is no need for a replacement intake or checker.
- The playground's `workflow.py` injects `SuppliedGeography`, a labelled simulated result. It does not call the actual resolver.
- Intake constructs `OrderCheckRequest` without `company_geography`. The request type already supports an applicable immutable `CompanyGeoSnapshot` and binds it in the checking fingerprint. Trusted company-context selection/loading remains to implement in this flow.
- Intake's required-field list excludes weight. The newly accepted all-order weight requirement remains unimplemented. Preserve the generic optional draft field unless a separate contract change is agreed; enforce the deployment's requirement in the intake policy/guard when implemented.
- The geographic model receives address, map link, country and company definitions, excluding parcel weight. Company policy must select applicable normal/bulky assignments using valid total weight, or an explicitly agreed input change must be made; the LLM must not guess the threshold.
- Current intake HEAD and `origin/codex/stage1-live-verification` have four unique commits each. Intake has geographic prompt v1; the published geographic checkpoint `6f2d275` has later contextual prompt/provider/grounding work. Do not assume the current checkout includes the latest resolver, or merge separately owned work blindly. Inspect and reserve the chosen compatibility/integration increment before application edits.
- The geographic branch's latest handoff reports paused development/evaluation, incomplete acceptance and remaining original-ledger allowance. This assessment does not restart its campaign, reset a ledger, authorize new spending or establish permission to send private company data externally.

## Proposed smallest checkable increment

1. Apply the accepted valid positive total-weight requirement to all intake orders, retaining completion/correction/confirmation guards. Ask for missing/invalid weight; reuse valid supplied weight.
2. Supply versioned, source-referenced applicable company definitions through trusted context. Use the accepted provisional >10 kg bulky rule as a replaceable test setting; exactly 10 kg remains normal. Preserve mapping ambiguity and partial coverage.
3. Connect the chosen reconciled actual geographic implementation at the existing checker boundary; keep company checks simulated and leave submission/live WhatsApp excluded.
4. Verify normal/bulky Achrafiye results, missing/invalid weight, exactly-10/above-10 boundary, address and weight edits invalidating old checks, map/text conflicts, unknown areas, provider failures and existing summary/confirmation semantics. Preserve nonblocking geographic review and supported partial fields. Real LLM calls are required before claiming the reasoning connection works; offline wiring alone is insufficient.
5. Record actual model/provider, bounded allowance, source-data restrictions and owner-reviewed cases before calls; preserve original separate ledgers and old in-memory sessions. No new budget or reference dataset is inferred.

Scope question presented: begin with only the agreed Achrafiye mapping, leaving other areas unresolved, or reconcile the wider draft first? The owner responded by asking how many conflicts exist; that is not an answer accepting either scope. Product scope selection remains pending. The route-conflict count below can support a broader proposal that leaves just conflicting routes unresolved, without claiming the remaining data is verified geography or active policy.

## Verified ordinary-route conflicts

Re-read `Area to route` from the unchanged source workbook and grouped exact area labels after excluding `Bulky and heavy only` rows. Eight labels have two distinct ordinary routes. All pairs share their warehouse code. The owner chose Achrafiye's normal BM01 / BEY-WH3 and bulky BC12 / BEY-WH2 for the working case, leaving **seven unresolved ordinary-route selections**; the source workbook still contains all eight split definitions.

| Area | Ordinary routes in draft | State for working case |
| --- | --- | --- |
| Achrafiye | BM01 / BM03 | Owner chose BM01; bulky remains BC12 in WH2 |
| El Hamra | BM12 / BM13 | Unresolved |
| Beirut Central District | BM14 / BM15 | Unresolved |
| Hasbaiya el Metn | BC04 / BC05 | Unresolved |
| Aley | BC07 / BC09 | Unresolved |
| Jbail | KS01 / KS06 | Unresolved |
| Saida | GZ01 / GZ07 | Unresolved |
| Aakkar El Attiqa | TR02 / TR03 | Unresolved |

Three are under the workbook's Beirut grouping; five are under other legacy groupings. This does not settle the company's formal Beirut scope. The 248 flagged geographic labels are a separate map-quality review set, not 248 additional ordinary-route conflicts. A known shared branch can remain supported while the route is unresolved; exact company authority/applicability still matters. See the source analysis and T006 for remaining external gaps.

## Record status

Read source/interfaces/tests and published geographic handoff/history only; no product tests, provider/model calls, credential access, branch merge, source workbook edit or product change. Reviewed all three living documents, product README and dashboard: no implementation, accepted scope or completion status changed, so no capability update or dashboard regeneration is required. Source/export continue to describe the unchanged 27/59 status. Publish this assessment, route-count clarification and matching intention/handoff on the existing discussion branch; do not claim integration is implemented.
