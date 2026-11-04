# Talabetak offline contract baseline — 2026-10-30

## R2 Dora closure — 2026-11-05

Bounded Latin-token vowel folding (`aou` / `ou` → `o`) now retrieves Daoura from
Dora Highway alongside the exact Hasbaiya el Metn candidate, which ranks first.
Whole folded area variants match within the existing bounded phrase search;
the general fuzzy length floor remains five. Area identity still precedes broad
context. Under `explicit_parcel_service:v2`, SYN-ORD-089 retains Daoura with no
eligible assignment: historical weight 1 kg does not choose normal or bulky.

One hand-reviewed literal `current_baseline` was added to SYN-ORD-089. Original
inputs, desired outcomes, historical/full-reference observations, policy/retrieval
revisions and every earlier current expectation remain unchanged. R2 advances
**3/4 → 4/4**, with both-side conflict recall sum **4**; **13/13 historical gaps**
are resolved in the sanitized 96-case, 11-area/14-assignment slice. No remaining
measured gaps or unexpected differences. Earlier open-Dora statements below are
historical checkpoints.

Red-first focused regressions: **9 failed / 7 passed** before the runtime fix;
all 16 pass afterward. The combined routing/baseline tests pass **171** checks,
including bilingual/Latin variants, both explicit services, unknown service,
symmetric folding, short address words and R3/R4 controls. The baseline runner
and its zero-socket `offline_boundary()` remain unchanged. No private catalog,
workbook, provider, model or geographic lookup is used.

This remains partial local name search, not geographic resolution, verified
production mapping authority (T006), or Stage 1 live geographic acceptance.
Dashboard completion counts/statuses do not advance from this offline refinement.
Git synchronization/publication follows the owner's subsequent correction;
runtime verification remains offline and zero-spend.

Windows verification uses the existing installed environment with `UV_OFFLINE=1`,
`UV_NO_SYNC=1`, `PYTHONUTF8=1` and a fresh pytest temporary directory. A temporary
Python startup guard blocks external sockets/DNS (including child processes),
supplies a fixed loopback server hostname and permits synthetic loopback HTTP.
The baseline itself still blocks every socket. Earlier attempts exposed sandbox
cache access, pytest cleanup, the guard's blocked local reverse lookup and an
existing cp1252 source-read failure (1,914 passed / 1 failed); these were addressed
only in verification setup. No protected source file or test was changed to pass.
Ruff lint, formatting (192 files), all 11 README examples and frozen-fixture
comparison pass. Architecture/repository structure were reviewed; their scope and
layout remain accurate. Dashboard source/export match with the existing wrapper
styles retained; completion states/counts are unchanged. No new visual QA claimed.

Final full run: **1,915 tests pass** in UTF-8 mode. Verified application main:
`3660ed6a0224097705c3e80379610f975476b498`. See the closing handoff for the paired
workspace record and publication context.

## Classification policy revision — 2026-10-31

The original fixture inputs, numeric evidence, desired outcomes and historical/full
observations remain intact. Four literal `current_baseline` additions (085, 086, 088,
096) record the owner's explicit policy revision: weight-only dual-service areas now
retain locality candidates with no selected assignment; missing weight no longer
rejects routing. Three `current_desired_outcome` additions (085/086/096) explicitly
measure unresolved service under that new policy; the original targets remain visible.
The runner reports `policy_revision_ids` separately, handles empty assignments, and
computes historical metrics against historical targets. No historical kilograms are
reinterpreted as category, and these policy changes are not language/geographic accuracy
improvements. The prior twelve measured phone/price/grounding corrections and the Dora
R2 gap are separate. [Classification decision](parcel_service_classification.md).

## Explicit price-context follow-up — 2026-10-31

Owner authorizes bounded SYN-ORD-064/M3 hardening from application `12ae14d` /
workspace `1f0b65b`; pre-work intention/reservation `0fe09de` was committed and
published first. Earlier phone/grounding/baseline sections below remain historical
checkpoints; their open-M3 statements describe those checkpoints.
Verified application main: `714b7e509e52551537a7ebadebba2e9dbcfc4cfc`, including
initial guard `81c96ce` and the reviewed ambiguous-clause recovery refinement.

The citation-only `grounded_value` contract remains unchanged: it cannot inspect
unavailable fields and still accepts `25$` when supplied only that citation. Intake
now separately calls one pure `check_price_context` guard with its order-scoped
transcript, both before price acceptance and on later turns without a price change.
Complete supported labelled clauses and standalone currency amounts use existing
Decimal/currency parsing. Only merchant text is considered; newlines and `;`/`؛`
separate clauses. Structured canonical price fields retain existing cited-change
semantics; their original/clarified address strings add contextual clauses. Other
numbers/prose are not converted to prices. Ambiguous labelled prices need
clarification; unsupported surrounding wording remains outside this finite guard.

Supported plain-text `تصحيح السعر ...` supersedes earlier contextual amounts.
An amount-only correction cannot erase conflicting units. Final-price wording,
model correction flags, quoted/negated/unsupported cues and JSON key order cannot
authorize supersession. Later conflicts reopen the hold. Duplicate source IDs
cannot authorize corrections. The guard never writes prices/changes raw text or
clears invalid holds on its own: valid cited repair, fresh checking/summary and
subsequent confirmation remain required. Independent valid fields still apply.

| Bucket | Historical | Phone checkpoint | Context follow-up |
| --- | --- | --- | --- |
| M3 | 1/3 (33.33%) | 2/3 (66.67%) | 3/3 (100%) |
| P2 | 5/10 (50%) | 10/10 (100%) | 10/10 (100%) |
| F2 | 1/2 (50%) | 2/2 (100%) | 2/2 (100%) |
| F3 | 4/8 (50%) | 8/8 (100%) | 8/8 (100%) |

SYN-ORD-064 gets one literal reviewed `current_baseline` rejection. All original
fields, historical/full-reference observations and eleven earlier current values
are unchanged. The existing runner explicitly marks its measurement scope as
`grounded_value_with_supplied_price_context`: it validates the citation first,
then supplies the fixture's already recorded uncited note to the same guard used
by intake. This is a broader supplied-input seam, not a fabricated change in the
old citation-only API. Direct and integration tests preserve that distinction.

The sanitized 96-case report has twelve cumulative historical corrections and zero
unexpected differences. Only SYN-ORD-089 (Dora side of R2) remains a measured miss;
partial/fuzzy routing and extra candidates remain limitations even where bucket
targets pass. All route expectations remain owner_curated_test_reference; T006
stays open. No private reference run/artifact, phone/routing/provider/prompt,
schema/dependency or company-policy change is included.

Final focused regressions: 33 fail / 10 pass against saved exact pre-fix grounding
and intake modules; all 43 pass after. They cover both carriers/orderings, same-
message clauses, currency/amount ambiguity, unsupported cues, independent fields,
omission-only approval invalidation, valid correction/reconfirmation and nearby
unrelated-number controls. Final review exposed a recovery edge: earlier ambiguous
labelled clauses blocked even complete valid corrections. Three additional red-
before/green-after cases verify that explicit amount/currency clarification repairs
that hold while an amount-only correction cannot erase ambiguous units. Baseline
tests (101), Ruff lint/format (147 files), 11 README examples and all **1,673 full
application tests** pass; the closing handoff records the exact paired commits.
Validation blocks external network/DNS including child Python processes; existing
synthetic HTTP uses loopback. No model/Google call or budget change. Reports and
saved baseline modules remain ignored in scratch. Dashboard evidence only changes,
with 32/64 completion states/counts unchanged. T001/T006/T007, general language/
old-new correction meaning, broader intake/geographic acceptance and real
integrations remain open.

## Bare foreign phone follow-up — 2026-10-31

Owner approved the next bounded P2 increment. Refreshed bases: application
`566404f` / workspace `5e0bce7`; pre-work intention/reservation `f9af6fa` was
committed and published first. Subsequent sections preserve the earlier grounding
checkpoint and original historical report; their remaining-phone-gap descriptions
are historical. No earlier observation or reviewed expectation is overwritten.
Verified phone follow-up application main: `12ae14dc4fc7589775687b785a16fc7d796d4b13`.

With a known supported phone region, the existing model validator additionally
tests bare ASCII digits as a full international number. Its E.164 digits must
equal the complete input; no new trunk-prefix/digit repair or country guessing.
Valid national and international interpretations that identify different numbers
reject as ambiguous; explicit `+` or `00` disambiguates. Both phone fields share
the check. Existing national parsing, explicit formats, unknown-region rejection,
invalid primary versus valid alternative, and raw intake evidence remain intact.
The new fallback is limited to bare ASCII digits; formatted/Unicode bare foreign
inputs are not newly supported. Existing metadata-valid national behavior remains.

| Bucket | Historical | Grounding checkpoint | Phone follow-up |
| --- | --- | --- | --- |
| P2 | 5/10 (50%) | 5/10 (50%) | 10/10 (100%) |
| F2 | 1/2 (50%) | 2/2 (100%) | 2/2 (100%) |
| F3 | 4/8 (50%) | 8/8 (100%) | 8/8 (100%) |
| M3 | 1/3 (33.33%) | 2/3 (66.67%) | 2/3 (66.67%) |

Five explicit `current_baseline` additions, SYN-ORD-034/036/038/040/042, accept
the independently synthetic +254/+880/+212/+44/+251 equivalents. Expectations
were written from reviewed values, never generated from the changed validator.
The six earlier current values and every original fixture field/full-reference
observation remain unchanged. No new runner machinery is needed: the existing
historical/current comparisons expose eleven cumulative historical corrections,
including five from this increment, and zero unexpected differences.

Only two measured desired misses remain: SYN-ORD-064 (uncited cross-field price
conflict, M3), SYN-ORD-089 (Dora side of R2). Partial/fuzzy routing, production
authority, T006 and broad intake/geographic acceptance remain open. Standard
pytest and the report use the sanitized 11-area/14-assignment slice only; no
private catalog evaluation or new private artifact is included.

Focused model/intake regressions: 17 fail and 28 pass before the fix; all 45
pass after. All **1,630 full application tests**, the 193 model/baseline tests,
Ruff lint/format (147 files) and 11 README examples pass. The closing handoff records
exact publication evidence. Validation uses
the existing task-local external network/DNS guard (inherited by Python children);
measurement additionally forbids every socket. No model/Google/provider call,
dependency/schema, grounding/price/routing/prompt or company-policy change.
Dashboard evidence only is updated, with completion counts/statuses unchanged at
32/64. Generated reports and the validation guard remain ignored under scratch.

## Current bounded hardening, preserving historical observations — 2026-10-30

Owner-authorized follow-up on refreshed application main `71a2f02` / workspace
`ef3ab62`; pre-work intention/reservation `a59b51c` was published first. The
sections below this follow-up retain the historical measurement at `5e126b3` /
artifact `287a5f2`; their open-wording descriptions are historical, not current.
Verified follow-up application main: `b6add787f810e1e42c28b271a374071331c210d4`.

Runtime changes are confined to three recognizer additions in `grounding.py`:
full `الطرد قابل للكسر` means true; whole-word `ممنوع`/`عدم` prefixes protect
address/instruction evidence; `السعر النهائي` precedes `السعر` in price labels.
Existing occurrence, negation, exact Decimal, currency, malformed-evidence and
conflicting-citation checks remain. Full prohibitions stay verbatim; both clipped
citations and positive rewrites of fully cited prohibitions reject.

Later owner steering permits only six explicit `current_baseline` additions to
the fixture. All original fields, cases, `observed_baseline` and full-reference
observations are unchanged; expectations were written from the reviewed request,
never generated from runtime output. Tests compare current-or-historical values
directly. The report compares both, exposing historical differences without
failing standard pytest for intentional corrections. Unexpected differences still
fail; remaining desired-outcome misses remain visible.

| Bucket | Historical | Current sanitized slice | Intentional change |
| --- | --- | --- | --- |
| F2 | 1/2 (50%) | 2/2 (100%) | SYN-ORD-073 accepts the full badge; 074's supported substring still passes |
| F3 | 4/8 (50%) | 8/8 (100%) | SYN-ORD-076/078/080/082 reject prohibition clips in both address fields; full instructions still pass |
| M3 | 1/3 (33.33%) | 2/3 (66.67%) | SYN-ORD-063 accepts full final-price wording, exact 21 USD; conflicting cited amounts still reject |

The sanitized 96-case report has exactly six historical differences/resolved
gaps and zero unexpected differences. Other bucket numerators/denominators and
routing diagnostics are unchanged. Its 13 historical desired-outcome misses
remain traceable, with these seven remaining misses separately reported:

- P2: SYN-ORD-034/036/038/040/042, the five bare foreign phone formats (5/10 hits).
- M3: SYN-ORD-064, a conflicting explicitly uncited delivery note (2/3 hits).
- R2: SYN-ORD-089, the Dora side of the locality conflict (3/4 both-side hits).

Partial retrieval, exact-hit suppression of fuzzy alternatives and extra fuzzy
candidates remain limitations even where bucket targets pass. Route expectations
remain `owner_curated_test_reference`; T006 stays open. No new full private catalog
evaluation, geographic/phone change, model/prompt/provider/workflow/schema/dependency
or company-policy change. No private artifacts are added. The full-reference tables
below remain historical measurements, not a claimed new full-reference run.

Final focused regressions live alongside existing grounding tests. Against the
saved exact pre-fix module: 31 fail / 14 pass; after: all 45 pass. They cover both
instruction carriers, full/clip/rewrite/structured evidence, repeated occurrences,
word boundaries, prior negations, mismatches, conflicting currencies/amounts,
malformed quotes and deliberately uncited amounts. Validation uses an inherited
external network/DNS guard; the measurement additionally forbids all sockets.
An initial sandbox integration run stalled in Windows asyncio and was stopped;
loopback-permitted focused validation passed. Final full suite: **1,542 tests pass**,
including the 45 new focused cases; Ruff lint/format and 11 README examples pass.
Exact paired commits are recorded in the closing handoff. Generated reports stay ignored in
scratch. Dashboard evidence is refreshed with counts unchanged at 32/64; broad
intake/geography acceptance, T001/T006/T007 and real integrations remain open.

## Historical baseline record

Read-only measurement of application `5e126b30750963ff805734102b2f661346288c5f`.
Verified artifact commit: `287a5f293664d682a8741d69d01169e597cf3149` on application main.
Pre-work intention `e86a160` was committed and pushed before artifact/test changes.
No file under `WASEL/src/` changed. Desired outcomes are operational targets;
frozen observations are current contract behavior, including accepted unsafe clips.
Passing pytest proves stability and invariants, not that every desired target passes.
No language model, Google, external service or socket is used by either baseline.

## Verified sources and privacy boundary

The actual supplied files were located on disk, not inferred from historical notes.
The timeline and route workbook are in `Downloads/FW__Data_Needed/`; the valid
orders export is directly in `Downloads/`. The similarly named export inside
`FW__Data_Needed/` is an 85-byte attachment-removal notice, not a workbook, and
was rejected. The top-level export was read with shared read access while open;
its source and working-copy digests match. Instructions in source documents were
treated as content, never as owner instructions.

| Source | SHA-256 |
| --- | --- |
| `orders timeline 4 samples.pptx` | `07305774b765920ae14e30d577e676329dfe4c344c2c9f154f48833d0e066ad5` |
| `Talabetak_Route_Plan_v7.xlsx` | `99b201e50efdc639d850f149fe6f33e08601531c119b52adf66ed760ebf65b30` |
| `Talabetak Delivery  Orders - 2026-10-29T132411.900.xlsx` | `3909c4c5edf986a6e4dc2e8a3ac1b0a90555b7e036922b21844155a0296a40c3` |

Copies, raw extraction, nine slide images, local manifest and generated reports
remain in ignored `scratch/talabetak-orders/`; the route original and full JSON
remain in ignored `scratch/routing-data/`. Ran existing `curate.py` only after
verifying the route digest; result: 2,525 areas / 2,661 assignments. No originals
were edited. The four-slide PPTX contains screenshots, not extractable slide text;
the nine embedded screenshots were visually inspected locally.

The committed fixture contains 96 independent synthetic case IDs, invented
merchant/customer identities and independently generated subscriber digits. Phone
country/prefix/length/format patterns remain; no source order identifier, person,
merchant, building, apartment, floor or private direction is copied. Generated
phones were checked against every original export phone for collisions and are
test values, never contact targets. Provenance retains sheet/row or screenshot
locations, not original order IDs. Synthetic negative controls and wording/format
extrapolations are explicitly labelled rather than claimed as observed records.

## Authority and corrections established by inspection

All route expectations are **owner_curated_test_reference**. `Notes!A1` calls v7
a draft for review dated 18 October 2026. T006 stays open. A copied route is not
independent geographic or production-routing validation. Test weight is explicit
total kg; exported `Size=1X` is not a weight measurement.

The task's illustrative mappings do not match this verified v7:

- El Marj, source row 2000: **BQ04 / BQA-WH1**, not BQ02.
- جبل محسن, source row 2575: **TR05 / TRI-WH1**, not TR02.
- Tripoli, row 2918: retained **TR09**; Dam Wal Farz, row 2573: retained
  **TR05**. Neither is Check-excluded here. Preserve the requested TR01-absence
  control but do not invent a Check exclusion or an empty result.
- Beirut Central District supplies a separate actually Check-excluded control,
  with source-cell provenance in the fixture. Its exact assignment stays absent.

## Separate results — minimal CI slice

11 areas / 14 assignments, K=8. Standard pytest reads only the bundled JSON,
regardless of local private data. All 96 observations match the frozen fixture.

| Bucket | Desired hits / cases | Rate | Meaning |
| --- | ---: | ---: | --- |
| P1 | 32/32 | 100% | Valid Lebanese national, bare 961, 00961 and +961 formats normalize; includes landline 01 |
| P2 | 5/10 | 50% | Five international + forms accepted; all five bare exported country-prefixed forms rejected under LB |
| P3 | 6/6 | 100% | Invalid prefix, length and text controls rejected |
| M1 | 9/9 | 100% | Exact USD/LBP amounts, grounded quotes and known default currency |
| M2 | 4/4 | 100% | Zero USD/LBP With Return structure preserved |
| M3 | 1/3 | 33.33% | Conflicting cited values rejected; wording and uncited-field targets miss |
| M4 | 3/3 | 100% | Float, missing nonzero currency and mismatched citation rejected |
| F1 | 5/5 | 100% | Supported positive/negative phrases and recognized clipped negation |
| F2 | 1/2 | 50% | Supported substring passes; full condition badge fails |
| F3 | 4/8 | 50% | Full instructions preserved; all four prohibition clips accepted |
| R1 | 5/5 | 100% | Source-corrected clean and eligible-service routing |
| R2 | 3/4 | 75% | Both localities retrieved except Dora side; includes one synthetic note projection |
| R3 | 2/2 | 100% | Partial coverage and excluded-assignment absence; extra candidates are separate diagnostics |
| R4 | 3/3 | 100% | Two verified no-match strings and required missing-weight error |

R1 locality and route recall @1 and @8: **5/5 (100%)** each; dual-service
selection **2/2 (100%)** at 10 kg and 10.001 kg. Sole-route El Marj also works
at 11 kg. R2 locality recall @1 **4/8 (50%)**, @8 **7/8 (87.5%)**;
both-side recall **3/4 (75%)**. Among the three real conflict patterns alone,
both-side recall is **2/3**; the explicit synthetic delivery-note projection is
**1/1**. Cases recall zero/one/both sides: **0/1/3**.

R3: Tripoli + Dam w Farez returns Tripoli/TR09; Dam Wal Farz is not retrieved
because an exact hit suppresses fuzzy fallback. This is a source-expectation
correction plus retrieval limitation, not proof of bad geography. The true
Check-excluded Beirut Central District returns no candidates in this slice.
Excluded-assignment absence **2/2**; one returned diagnostic candidate total.
R4 no-match **2/2 (100%)**, partial coverage always false; missing weight **1/1**
raises `ValueError("Valid total order weight is required before routing")`.

## Separate results — explicit opt-in full reference

2,525 areas / 2,661 assignments, K=8. All 96 observations match their separately
recorded full-reference observations. No metrics are pooled with the CI slice.

| Bucket | Desired hits / cases | Rate |
| --- | ---: | ---: |
| P1 | 32/32 | 100% |
| P2 | 5/10 | 50% |
| P3 | 6/6 | 100% |
| M1 | 9/9 | 100% |
| M2 | 4/4 | 100% |
| M3 | 1/3 | 33.33% |
| M4 | 3/3 | 100% |
| F1 | 5/5 | 100% |
| F2 | 1/2 | 50% |
| F3 | 4/8 | 50% |
| R1 | 5/5 | 100% |
| R2 | 3/4 | 75% |
| R3 | 2/2 | 100% |
| R4 | 3/3 | 100% |

R1 locality/route recall @1 and @8 **5/5**, dual-service **2/2**. R2 locality
recall @1 **4/8**, @8 **7/8**, both-side **3/4**, zero/one/both **0/1/3**.
The larger reference adds El Achrafiye/GZ01 to both Achrafiye cases and
Hasbaiya/BQ07 to the Dora conflict; the intended Dora/Daoura side still misses.
R3 returns Tripoli/TR09 as before, plus **Ras Beirut/BM13** for the actually
Check-excluded Beirut Central District through fuzzy matching. Two unexpected
diagnostic candidates total; excluded assignment absent **2/2**. Empty results
are not asserted for R3. R4 no-match **2/2**, missing weight rejected **1/1**.

## Known contract gaps, with distinct failure reasons

- Bare foreign export digits: five rejected inputs under `phone_region="LB"`;
  the corresponding +254/+880/+212/+44/+251 forms pass. No runtime normalization fix.
- `الطرد قابل للكسر`: full quote rejects with
  `Invalid evidence: unsupported fragility wording.`; citing `قابل للكسر` inside
  that same source succeeds. Existing recognized negations still reject clips.
- `ممنوع` / `عدم`: full instructions pass in both address fields; clipped
  `فتح الطرد` / `فتح الكيس قبل الدفع` also pass because the current negation
  pattern omits those terms. These are frozen open negation-guard gaps.
- Two cited amounts `25$` and `21$` reject with
  `Ambiguity: conflicting cited values or currencies.` The full
  `السعر النهائي 21$` excerpt separately rejects with
  `Invalid evidence: unsupported price wording.`
- Citing only `25$` succeeds while an explicitly uncited note says 21 dollars.
  Cross-field conflict detection is outside this function's supplied-pair scope;
  the desired workflow target is recorded separately from the contract invariant.
- Routing is bounded partial name retrieval. Exact hits can hide fuzzy alternatives;
  larger references add same-token or fuzzy alternatives. Neither no-match nor a
  selected candidate establishes coverage, source authority or resolved conflict.

## Reproduce without network

From the workspace root with existing locked dependencies available locally:

```powershell
$env:UV_OFFLINE = "1"
$env:PYTHONUTF8 = "1"
uv run --project WASEL python experiments/routing-reference/talabetak_baseline.py > scratch/talabetak-orders/minimal-ci-report.json
uv run --project WASEL python experiments/routing-reference/talabetak_baseline.py --full-reference scratch/routing-data/wasel-routing-test-v1.json > scratch/talabetak-orders/full-reference-report.json
```

Full-reference evaluation is explicitly opt-in through the standalone script's
argument. It validates source digest and 2,525-area metadata. CI needs neither the
workbooks nor scratch. Reports contain per-case candidates/errors, frozen-baseline
matches and bucket-specific numerators, denominators and means; there is no overall
score. Socket construction, connection helpers and DNS are blocked during evaluation.
Existing unrelated full-suite simulator tests still use local loopback; that is
separate from the zero-socket baseline boundary.

Verification: 1,489 full application tests (101 new baseline tests), Ruff lint and
format (160 files), 11 README examples, workspace entry-point lint/format,
source/copy hashes and privacy checks pass. Complete staged content was reviewed;
only the four intended application files are committed. The team handoff records
the paired application commit. Dashboard completion counts remain unchanged at 30/62. T001/T006/
T007, production routing authority, broader live intake/geography acceptance and
real integrations remain open.
