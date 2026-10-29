# Supplied Talabetak route data analysis

Current test integration (2026-10-29): the independent curated reference is now loaded by configured intake and the actual resolver. Owner accepts legacy Beirut test scope and sole routes at all weights, and reports company-reference external-processing approval confirmed. Required weight and the provisional >10 kg dual-service rule are implemented for local invented-customer testing. Earlier runtime/permission gaps below describe their dated checkpoints. Production policy/API authority and broad acceptance remain open; see `geographic_intake_integration.md`.

Initial review 2026-10-29 was read-only company-data analysis, not production routing authority. Subsequent local test preparation and integration are recorded above; the full geographic campaign remains paused.

## Independent working copy — prepared 2026-10-29

Owner now directs a separate test dataset, excluding explicit warned entries and selecting the lowest-numbered normal route for conflicts. This supersedes the Achrafiye-only/pending local-selection proposals below. The original workbook remains unchanged. The independent JSON and single-sheet XLSX in ignored `scratch/routing-data/` retain 2,525 areas / 2,661 assignments (2,525 normal, 136 bulky), using seven display fields. All 248 warned areas / 257 rows are excluded before seven retained normal conflicts are reduced; Beirut Central District is excluded by its warning. These overrides are not verified company production rules. Missing/excluded entries remain unresolved, with partial coverage. Source hash/row lineage, exclusions and overrides are retained in local JSON/audit; reusable sanitized tooling is in `experiments/routing-reference/`. No product import, runtime integration, real LLM/provider call or new geographic acceptance is claimed.

## Later owner clarification — supersedes specified proposals below, 2026-10-29

The owner reports Talabetak clarified that Beirut areas have at most one normal and one bulky route; outside Beirut each area has one route. For our Achrafiye case, use normal `BM01` / `BEY-WH3` and bulky `BC12` / `BEY-WH2`. This supersedes the earlier workload/multiple-normal-route proposal for the working design. The original draft's split rows remain historical observations, not current assignment instructions. A corrected complete mapping, company Beirut scope, API identifiers and active-plan evidence are still needed; the Achrafiye example does not choose replacements for other areas.

Conflict-count follow-up, 2026-10-29: the unchanged file has eight exact labels with two ordinary routes. Achrafiye is settled for the owner's working case, leaving seven unresolved selections: El Hamra, Beirut Central District, Hasbaiya el Metn, Aley, Jbail, Saida and Aakkar El Attiqa. All ordinary route pairs share their respective warehouse. The [integration assessment](geographic_intake_integration.md) lists both route codes for each area. The 248 geographic warning labels are a separate quality set.

The owner says merchants supply weight and company rules define bulky orders. The owner then authorized assuming per-order weight and choosing a replaceable test threshold. Adopt **total order weight >10 kg as bulky; positive weight <=10 kg as normal**, with exactly 10 kg normal, as a configurable future test assumption only. No actual company threshold is inferred. Later owner correction on 2026-10-29 explicitly requires valid total order weight for every order, including outside Beirut; ask when missing/invalid, reuse valid supplied weight and hold intake readiness until supplied. This supersedes the earlier unresolved missing-weight policy, while the reusable schema remains optional and the intake requirement remains unimplemented. No product/configuration change, workbook edit, company-data import or evaluation occurred. See the dated routing section in `core_order_intake_discussion.md` and current T002/T006 gaps. The original analysis below is retained as source evidence; its open-rule and allocation proposals must be read with this later clarification.

## Source and authority

The owner supplied `Talabetak_Route_Plan_v7.xlsx` and said it came from Talabetak. Its SHA-256 is `99b201e50efdc639d850f149fe6f33e08601531c119b52adf66ed760ebf65b30`. The private source and Excel lock file remain local and untracked. No raw workbook export or driver roster is included in this record.

`Notes!A1` describes a draft for review dated 18 October 2026 and says nothing is created in the system until approved. This establishes what the workbook claims; it does not establish whether Talabetak approved or deployed a later version. Instructions inside the workbook to edit cells and return the file were treated as document content, not instructions from the owner. No workbook cell was changed.

Judgment: **8/10 as a starting reference for geographic work**. It supplies substantial company vocabulary, explicit assignment candidates, service distinctions and useful problem cases. Its draft status, approximate map matches, missing stable area identifiers and unresolved assignment rules prevent treating it as automatic routing authority. Approval, effective dates, identifiers and operational rules would improve that assessment. The score is a judgment, not a measured quality rate.

## Verified inventory

All seven sheets contain static values; no formula cells or native cell hyperlinks were found. Counts below exclude each table's header. Notes has 14 text cells and no header.

| Sheet | Observed content | Best use |
| --- | --- | --- |
| Routes, A1:O62 | 61 route definitions | Route labels, warehouse-code relationships, old/current code crosswalk |
| Area to route, A1:Q2926 | 2,925 mapping rows; 2,773 distinct exact area labels | Company area vocabulary and assignment candidates |
| Check list, A1:G249 | 248 distinct flagged area labels | Geographic review cases and explicit uncertainty |
| Review points, A1:I15 | 14 allocation questions; all decision cells blank | Outstanding route-planning questions |
| Drivers without a route, A1:O36 | 35 historical driver records | Possible later staffing context, outside resolver scope |
| Compare plans, A1:J29 | 28 historical/scenario comparison rows | Planning context; not approved v7 performance evidence |
| Notes, A1:A14 | Source, method, exclusions and review instructions | Interpretation and limits |

There are seven warehouse categories/codes, not seven independently verified physical branches:

| Workbook warehouse | Code | Routes |
| --- | --- | ---: |
| Beirut Moto | BEY-WH3 | 15 |
| Beirut Cars | BEY-WH2 | 14 |
| Keserwan | KES-WH1 | 6 |
| Jiyeh | JIY-WH1 | 3 |
| Ghazieh | GHA-WH1 | 7 |
| Bekaa | BQA-WH1 | 7 |
| Tripoli | TRI-WH1 | 9 |

All mapping rows join to a defined route. Warehouse code, warehouse label and route name agree across the two main sheets. Every route's listed area count equals its actual mapping-row count. Route codes are unique within this file. These are useful structural checks, not proof of current company authority.

The 2,773 labels are not necessarily 2,773 distinct physical places. Some labels may be aliases or broad regions. Each exact area label has one `Old city` value here, but this is not a universal uniqueness guarantee.

## What can help the resolver

1. **Company place vocabulary.** Preserve the original area label and old-system grouping. Extract English/Arabic name candidates where supported. Some labels are Arabic only, English only, Arabic-first or lack the usual separator. Do not split every row mechanically on a hyphen or merge apparent aliases without evidence.
2. **Routing candidates.** Link each area to all supplied warehouse/route combinations, retaining service conditions, shares, source rows and draft status. Route names are useful descriptions, not formal boundaries.
3. **Legacy-system translation.** `Old city` has 14 categories. It is an operational grouping, not a verified geographic hierarchy. For example, the Saida label is grouped under Sour. Do not rewrite the customer's locality to that grouping or infer physical containment from it.
4. **Uncertainty evidence.** Preserve `Map position` and `Check` text. These can prevent weak name matches and approximate positions from being presented as verified destinations.
5. **Evaluation material.** The workbook supplies realistic names and hard cases for later reviewed tests: bilingual variants, broad regions, spelling matches, unknown positions, multiple ordinary routes and service-dependent assignments. Expected answers require review; copying the mapping into both model context and expected output would not independently validate geography or live routing.
6. **Historical prioritization.** Order counts can help choose which cases to review first. They are not geographic confidence, delivery guarantees or live route capacity.

No coordinates, polygons, stable area IDs, geographic place IDs or destination map links are supplied in the inspected sheets. The map-position text refers to earlier matching work, not reusable coordinate evidence. The workbook therefore complements external geographic evidence; it does not replace it.

## Assignment is not always a geographic choice

There are 149 repeated exact area labels. Eight have two ordinary routes. Another 144 mapping rows specify `Bulky and heavy only`. Some areas have both kinds of overlap. These are not duplicates to discard.

Example: `Area to route!A2:Q2`, `A24:Q24` and `A500:Q500` place Achrafiye on BM01 with share 0.67, BM03 with share 0.33, and BC12 for bulky/heavy parcels. The same locality can therefore lead to different assignments. Those shares are allocation information, not probabilities that an address is in Achrafiye.

The other ordinary split labels are El Hamra, Beirut Central District, Hasbaiya el Metn, Aley, Jbail, Saida and Aakkar El Attiqa. The file does not provide sub-area boundaries for those splits. `Notes!A12` describes choosing the less-full route; this is an unverified operational rule in a draft, and needs company confirmation and a live capacity source if adopted. It must not become an LLM guess, random split or a new merchant question when the destination is already clear.

Parcel eligibility and dispatch allocation need separate evidence. Weight is optional in the current order model; the workbook supplies no agreed bulky/heavy thresholds, dimensions or authoritative classification mechanism. Moto/Cars warehouse selection cannot safely be inferred from destination alone for every order.

## Quality findings

| Finding | Verified extent | Consequence |
| --- | --- | --- |
| Explicit review warnings | 257 mapping rows, representing 248 labels; Check list covers exactly those label/group pairs | Keep the warnings with the data |
| Missing map matches | 223 mapping rows, representing 220 labels, marked as placed in the middle of an old city | Do not treat the substitute position or derived proximity as destination evidence |
| Close spelling | 383 mapping rows, representing 378 labels | Treat as candidate matches, not verified equivalence |
| Manual position | 167 mapping rows, representing 136 labels | Obtain the basis; manual placement alone proves neither error nor accuracy |
| Broad regions | 11 mapping rows, representing seven labels, explicitly marked as a region rather than one place | Route membership does not make an address specific enough for delivery |
| Zero historical orders | 966 distinct area labels | Zero history is neither proof of no service nor confirmed service |
| Pending review decisions | All 14 Review points decision cells and all 2,925 area feedback cells blank | No approval can be inferred from those columns |

Map-position categories are the workbook's labels. They are not independently checked geocoding accuracy. Blank warnings likewise do not establish correctness.

The main mapping and route tables are internally consistent, and Review points' assigned-driver labels match their referenced v7 routes. Version drift is specifically visible in explanatory material: `Notes!A7` calls BC11–BC13 the bulky routes, while `Routes!C28:E30` defines BC12–BC14 as the bulky routes and lists their prior v5 codes in column D. `Notes!A12` describes 50/50 busy-area splits, while actual rows include 67/33 splits. Compare plans explicitly compares older v3/v4 scenarios. Reconcile these items rather than blindly importing prose or mixing code versions.

Historical count control: summing `Area to route!H2:H2926` gives 165,275 because source-area counts repeat across assignment rows. Counting each exact area label once gives 124,894, matching `Notes!A8`. Applying the numeric allocation shares, with bulky rows treated as a separate service overlay rather than additional source orders, also gives 124,894. The numeric ordinary shares sum to one for every label. This supports structural consistency of counts/shares, not the operational validity of the allocation rule.

Do not assume every daily-volume cell is simply column H divided by 79. For Achrafiye, the two ordinary daily figures sum to 13.00, whereas 1,102/79 is approximately 13.95. The transformation needs clarification before using those metrics for capacity decisions. Route-level daily-volume cells also mix numeric values with text such as a number followed by `bulky`.

`Notes!A9` explicitly excludes some warehouses. Neither the area list nor those exclusions prove full service coverage or noncoverage. The source's historical period is July–September 2026. No complete-coverage claim should be made from it.

## Fit with current WASEL code

Reviewed application `31ac53f5bf5d4b8834d0831021422acd1c654bea`:

- `CompanyGeoArea` already supports name, description, aliases, source reference and multiple permitted assignments. `CompanyGeoSnapshot` supports scope, source references, version and a completeness flag. A sheet/row reference can identify source evidence without inventing a company area ID.
- `CompanyGeoAssignment` carries branch/route/zone IDs, but has no structured service eligibility, allocation-share or live-capacity fields. The trusted integration owns applicability selection. Do not put unconditional assignments in the snapshot and expect consistency validation to enforce an unstated bulky rule.
- Warehouse codes are candidates for adapter mapping, not verified values for `branch_id`. Stable area IDs, zone IDs and API route/branch representations remain absent or unverified.
- `GeoResolution` holds one route and uses one combined status. Resolved requires locality, branch and route; supported partial information can survive an unresolved result. A clear locality with an unsettled dispatch allocation is a real distinction to discuss, not evidence that the address itself is ambiguous. The current result has no explicit structured pending-allocation reason or candidate-route list. No contract revision is accepted by this analysis.
- The current resolver serializes the entire supplied company snapshot into model context. A future import should supply a relevant, conservatively selected subset with all overlapping candidates and its partial scope made explicit. Do not silently discard alternatives or mark a selected subset as complete coverage. Retrieval accuracy and context cost would require evaluation; no performance claim is made here.
- The model currently receives address, map link, country and company geography, not parcel details or live capacity. Service applicability must therefore be established outside that current model input or addressed through an explicitly agreed contract change.

Proposed direction: use the file first as a versioned company reference and review dataset. Keep geographic interpretation, parcel/service eligibility and final dispatch allocation distinct in responsibility. The existing joint reasoning over address and applicable company definitions can remain; this does not require multiple agents or a replacement architecture. Retain current partial/unresolved behavior while contract questions are settled.

## Original external questions — partially superseded by the clarification above

Tracked under T006 in `questions_for_talabetak.md`, with T002 for API compatibility:

1. Is v7 approved and active? What is the effective date, authoritative owner, current replacement and update channel? Which sheet/prose wins when they differ?
2. Are warehouse and route codes stable API identifiers? How do warehouses map to branches? Can Talabetak supply stable area IDs and verified aliases/boundaries?
3. Are split areas allocated by load, fixed sub-areas, service or another rule? Who makes the final choice, and can WASEL submit a known locality/branch with route pending?
4. What defines bulky/heavy eligibility, who supplies that classification, and how do Moto/Cars assignments relate to physical branches?
5. Can Talabetak supply the original coordinate/place-match dataset and the approved corrections for flagged entries? What coverage is actually complete, and what do excluded warehouses mean operationally?
6. How were daily volumes adjusted? Which source should later operational capacity decisions use?

No answer to T001, external data-processing permission or live API capability is inferred from this workbook.

## Verification and record status

Read the XLSX ZIP/XML using the bundled Python runtime. Checked all seven sheets, labels, row counts, assignment joins, missing values, shares, flagged-area correspondence, source-count reconciliation and code-version examples. Verified the original file hash after inspection. No spreadsheet edit/render/export, model/API call, product test, geographic evaluation or product change was performed. These checks establish the reported workbook structure and arithmetic, not natural-language resolver quality.

Reviewed the three living documents, application README and dashboard source/export. This analysis changes available evidence, not accepted scope, implemented behavior or completion status. The dashboard remains 27/59 and requires no regeneration for this record. The source workbook and lock file remain untracked user inputs. Publish only the reviewed analysis, evidence-status links, T006 questions, intention checkpoint and handoff on the current discussion branch; main integration remains separate.
