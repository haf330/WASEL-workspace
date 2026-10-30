# Curated routing test reference

## Offline contract baseline (2026-10-30)

`talabetak_baseline.py` delegates to the application's reusable measurement script.
From workspace root, use
`uv run --offline --project WASEL python experiments/routing-reference/talabetak_baseline.py`
for the sanitized CI slice.
Add `--full-reference scratch/routing-data/wasel-routing-test-v1.json` to explicitly
opt into the verified private 2,525-area reference. Redirect reports into ignored
scratch. Standard application pytest always uses the bundled sanitized slice;
no environment variable can silently enable private data. Both executions block
sockets/DNS and compare frozen observations separately from desired targets.
See [verified hashes, source corrections and separate bucket metrics](../../latest/talabetak_candidate_baseline.md).
Neither source originals nor the full catalog belong in Git. T006 stays open.

Workspace-only data preparation authorized by the owner on 2026-10-29. This is not product runtime code, a company adapter or verified geographic reasoning. No model or provider is called.

## Working data and ownership

The original company workbook stays unchanged. The independent local working data is `scratch/routing-data/wasel-routing-test-v1.json`; its audit is alongside it. The single-sheet XLSX is a review/export of that JSON, saved under `scratch/routing-data/outputs/routing-reference-20261029/`. Use the curated JSON for subsequent integration work, not repeated reads of the original. Deliberate future edits should create a new dataset version and refresh its XLSX; do not edit two independent sources of truth. The builder refuses to overwrite changed JSON.

The data still derives from private company information. JSON, audit, XLSX, previews and other generated files remain ignored under `scratch/`; do not commit them or send them to external services merely because they are called test data. The shared repository contains generic conversion/export/verification tools and sanitized unit cases only. The exact source SHA-256 is preserved in the JSON/audit, alongside per-assignment source rows. No driver roster is copied.

## Accepted transformation

1. Read only the `Area to route` fields needed for routing and selection. Preserve exact bilingual area and route labels.
2. A nonblank `Check` cell excludes **all** assignments for that exact area plus legacy-group pair. This uses the previously discussed explicit warning set; `Close spelling` or manual-placement labels without a Check warning are not an additional exclusion rule. Their retention does not verify geography.
3. Separate ordinary rows from `Bulky and heavy only` rows. Within an ordinary conflict, choose the lowest numeric route suffix in the same route family/warehouse. Do not compare BM and BC as interchangeable routes. Reject unexpected cross-warehouse, cross-family, duplicate or multi-bulky conflicts for review.
4. Keep seven display fields: area, legacy group, service, warehouse code, warehouse name, route ID and route name. The legacy group is source context, not a verified geographic boundary. Preserve references/source-row lineage separately in JSON/audit.
5. Mark the dataset as owner-curated test reference and partial coverage. Excluded or missing areas remain unresolved; absence cannot establish outside coverage. The minimum-route rule is an owner-selected override, not an active Talabetak allocation guarantee.

Service labels describe the source rows. Future routing must apply the owner-reported rule that outside-Beirut areas have one assignment regardless of test weight, and select normal/bulky mappings where applicable inside Beirut. The legacy group alone does not establish the company's formal Beirut boundary. Do not manufacture a missing bulky assignment. The dataset records the provisional total-order >10 kg bulky threshold and all-order weight requirement; it does not implement either intake behavior or geographic integration.

## Verified current result

From the supplied 2,925 rows / 2,773 area labels:

- Excluded 257 assignment rows covering 248 warned areas.
- Selected the lowest-numbered ordinary route in seven retained conflicts; removed seven alternative rows.
- Retained **2,525 areas / 2,661 assignments**: 2,525 ordinary and 136 bulky, across 61 route codes / seven warehouse categories.
- Selected BM01, BM12, BC04, BC07, KS01, GZ01 and TR02 for the retained conflicting labels. Beirut Central District is excluded by its warning, so no route is selected for it.

This result replaces the earlier Achrafiye-only proposal and unresolved working-copy route choices for testing. Authoritative production mapping, IDs, company boundaries and actual bulky rules remain separate T002/T006 questions.

## Commands

From the workspace root, using Python 3 (standard library only):

```bash
python3 experiments/routing-reference/curate.py Talabetak_Route_Plan_v7.xlsx --output-dir scratch/routing-data
python3 -m unittest discover -s experiments/routing-reference -p 'test_*.py' -v
python3 experiments/routing-reference/verify.py Talabetak_Route_Plan_v7.xlsx scratch/routing-data/wasel-routing-test-v1.json scratch/routing-data/outputs/routing-reference-20261029/wasel-routing-test-v1.xlsx
```

For XLSX authoring, use the spreadsheets skill and `load_workspace_dependencies` to obtain the bundled Node/package paths. In `scratch/routing-data`, link `node_modules` to the returned package directory; do not install repo-local packages. The authoring tool resolves that working-directory link. Inspect the original first:

```bash
node ../../experiments/routing-reference/export.mjs inspect-source ../../Talabetak_Route_Plan_v7.xlsx previews
```

After the skill's required operation-start marker, export from that same directory:

```bash
node ../../experiments/routing-reference/export.mjs build wasel-routing-test-v1.json outputs/routing-reference-20261029
```

Visual QA reviewed the top, longest bilingual label, bulky rows and final rows of the only sheet. Saved-XLSX verification compares every exported data cell against JSON, verifies every chosen branch/route/name against the source, confirms numeric-minimum selections and warning exclusion, native table/filter/frozen rows, and unchanged original hash. Four sanitized tests cover whole-area exclusion, numeric versus lexical route ordering, separate bulky branch, and refusing unsupported cross-branch/family conflicts. Ruff and JS syntax checks pass. This is structural/data/export evidence, not live resolver, Talabetak API or Microsoft Excel interaction evidence.
