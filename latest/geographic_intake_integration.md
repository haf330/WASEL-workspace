# Geographic resolver and current intake connection — assessment, 2026-10-29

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
