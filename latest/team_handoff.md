# Team handoff

## Active: Stage 3 pickup scope discussion — haf330, 2026-11-01

Owner haf330 (with coding agent) holds Stage 3 pickup-coordination scope and contract
design. Planning only so far: no product code. Base application `0653235`, workspace
`75af24f`, both on `main`. Decisions will be recorded in
`latest/pickup_coordination_discussion.md`. Please coordinate before starting
competing pickup work.

## Next: Stage 3 (pickup coordination); Stage 3 with geographic acceptance deferred — 2026-11-01

Owner decision: the tool-loop resolver (application `0653235`) is a working demo
with decent accuracy; move to Stage 3 and return to geographic acceptance later.
This is sequencing, not Stage 1 acceptance. Against the Stage 1 bar on the 30
held-out answer-key addresses × 3 runs: 4 critical wrong routes (final-14 ×3,
final-15 ×1; bar is zero), 75/84 = 89.3% correct on resolvable runs (bar 90%),
6/6 expected unresolved; only 11 of 30 held-out answers are owner-reviewed, so the
key is not yet independent. Deferred: owner review of 33 pending answer-key cases;
general fixes for the Serail/landmark-over-city and Google-city-over-neighbourhood
patterns, then a fresh held-out set; the Google-off measurement. The shared
geographic usage ledger stands at $9.99190063 of its $10 cap, so live geography in
the playground could not run; the owner then removed the cap (application
`40db27a`): the ledger keeps recording reservations ($9.99190063 so far) with no limit. Earlier Stage 2
deferrals (2026-10-28) remain open.

## Tool-loop resolver is now the product resolver — 2026-11-01

`IntakeGeography.resolve`/`resolve_with_context` run
`wasel_core.geography.tool_loop.ToolLoopResolver` (company search, Lebanon-only
Google Places tool, finish accepted only for a searched area; route from the
reference). See WASEL `docs/routing-intake.md`. The old `GeographicResolver` is still
in the code but unwired. `OrderChecker` uses the snapshot returned by
`resolve_with_context`; reviews keep the checked request. `geography-luna.toml`
limits raised (180 s, 12 model attempts, 3 Google searches); model retries now pause.
The playground gives geography its own 12 model calls per turn. Live answer-key
check: 138/150 correct (held-out 81/90), $0.06. Open: final-14 Serail and
final-26 Mar Elias patterns, 33 answer-key cases awaiting owner review, the
Google-off measurement (deferred by owner).

Update, application `0653235`: the old resolver, its prompt and the
resolve/screen/pilot/evaluate commands are deleted (last in `25ccb09`). Setup and
ledger commands remain under `python -m wasel_runtime.geography`. Older experiment
scripts in candidate-first, spelling-candidates and company-first need an
application checkout at or before `25ccb09` to run.

## Tool-loop geographic resolver experiment — 2026-10-31

Intention `015a9fb`; application unchanged at `5fda126`. Isolated
`experiments/agentic-resolver/` gives the model company-search and Google tools in a
short loop; code accepts only searched areas and takes routes from the list. On the
answer key (50 × 3, GPT-6 Luna): tool loop 138/150 correct, held-out 79/90, 3 wrong
routes; current product resolver 24/150, 63 of its own invalid-output failures.
Open: final-14/final-26 patterns, Google contribution (no-Google run), 33 unreviewed
key cases, other models. Product integration is not decided or started.

## Draft geographic answer key — 2026-10-31

Intention `eaa079b`; application unchanged at `5fda126`. The 50 Gemini addresses,
previously only on unmerged `codex/stage1-live-verification`, now live in
`experiments/geography-answer-key/` with drafted expected areas/routes, forbidden
areas, confidence and rationale. Owner reviewed the 17 low/medium cases the same
day (11 confirmed, 6 corrected, recorded in `owner_note`); 33
high-confidence cases remain pending. Key: 44 resolved, 6 unresolved. Company-search
baseline: expected area retrieved for 40/44 resolved cases; 17/50 retrieve a
forbidden area. Next: owner review, then a repeated resolver
baseline scored separately for correct, unresolved and wrong-route results, before
changing name matching or guards. No model/Google call; dashboard unchanged.

## Company-first resolver integration — 2026-10-31

Reservation `e39b90a` precedes application `5fda126` integration of combined area/context/route
retrieval, fuzzy candidates alongside exact broad context, bounded model spelling
variants, company-first comparison and focused lookup questions. Original address and
teammate parcel-service eligibility remain unchanged; source/assignment/relationship
and partial-result gates are retained. Existing grounded Google adapter remains.

Final integration verification: 1,756 full application tests, 121 focused resolver/
reference/runtime checks and 64 intake/submission host tests pass; Ruff passes.
Four real synthetic integrated evaluations were run under separate temporary usage
accounting (reservation total $0.1395660, not billing; existing ledger unchanged).
Marj retained locality and Bekaa branch with unresolved route in both trials. Tripoli
resolved to TR05 in one trial and failed after invalid model actions in another.
These observations keep general reasoning and Google effectiveness explicitly open.

Resume from latest/company_first_resolver_notes.md. Do not claim Google success or
full geography acceptance. No external deployment or production-order submission.

## Geographic flow failure diagnosis and repair — 2026-10-31

Intention `df0037a` preceded isolated experiment repairs. Two synthetic red-capable
replays (unexplained exact area; same-context competing fuzzy areas) now pass; checks
include all retrieved matches rather than only the displayed shortlist and ignore
model suggestions as independent original clues. Added one bounded format correction,
with deterministic success/failure tests; live retests did not trigger it. Eight
synthetic live reruns made 22 model and six Google requests; separate model reservations
$0.0382094 are not invoice and shared ledger unchanged. Clear Marj/Dam Wal Farz selected
candidates, conflict/unlisted stayed unresolved. Typo-only chose El Marj in two retests,
but lacks independent truth and model variability remains. Twenty offline tests and
Ruff pass. No product resolver, service-specific assignment, real coverage, provider
retry or end-to-end order integration is verified. Preserve the original company data.

## Full company-first geographic strategy test — 2026-10-31

Intention `34e0cdb` precedes isolated `experiments/spelling-candidates/end_to_end.py`.
Seventeen paid synthetic model calls and five Google Places searches ran outside the
unchanged WASEL ledger; model reservations $0.0298911 are not invoice. Marj and Dam
Wal Farz clear cases selected test candidates without Google; unlisted Tripoli looked
up Google and remained unresolved. Typo-only chose Marj, unlike earlier uncertain runs.
In conflicting Tripoli/Marj, the model chose Marj despite unresolved conflict after two
searches. An experimental exact-original-area consistency check added afterward held a
repeat unresolved when the model chose Taanayel. It is limited to the candidate
shortlist and is not production protection. Thirteen offline tests and Ruff pass. No
service-specific selection, real assignment, retries, confirmed-order integration or
production behavior is verified; partial reference and model variability remain.

## Model comparison of geographic spelling candidates — 2026-10-31

Intention `57a0a7f` precedes `experiments/spelling-candidates/compare_model.py`, a
synthetic experiment, not the product resolver. Two four-case model trials made 16
calls with separate in-memory reservations totaling $0.0266326, not invoice. The
initial prompt overrequired the landmark for corroborated Marj. After a general
instruction that an absent landmark alone is not a conflict, the model selected El
Marj/Riyaq and Dam Wal Farz and asked for evidence on typo-only and conflicting cases.
These are single runs, not accuracy or company-route proof; partial reference, capped
shortlist, label quality, model variability and untested Google/service paths remain.
Seven offline tests and Ruff pass. Shared ledger and product behavior unchanged.

## Geographic spelling candidate experiment — 2026-10-31

Intention `b1c4538` preceded isolated `experiments/spelling-candidates/`; no product
change. Six paid synthetic model calls across two trials used separate in-memory
reservations totaling $0.0092032, not invoice; shared WASEL ledger unchanged. For the
full address the model suggested El Marj for El Marf, supported by original Arabic
and Riyaq matches. Fuzzy retrieval also found unrelated similar names. In the shorter
address the model labeled El Marf other; the revised sketch retained it for local
search and fuzzy retrieval returned El Marj and alternatives. Four offline tests and
Ruff pass. Floor filtering is partial, no candidate ranking/model decision/Google
fallback or geographic correctness is established, and source provenance is retained.
Raw provider outputs are not committed.

## Company-first Google fallback experiment — 2026-10-31

Intention `7b6a87f` precedes `experiments/company-first/google_fallback.py`; no product
or shared ledger changes. Three direct paid Google Places text requests and four paid
synthetic model calls used separate experimental accounting. Riyaq/El Marf returned
Riyaq landmarks, not support for El Marf; model's broad resolution was structurally
invalid. Tripoli/Dam Wal Farz returned a dessert shop named Dam w Farez; exact matching
picked only broad Tripoli, and the sketch did not distinguish broad from specific
company matches. The model favored Dam Wal Farz but returned invalid actions even on
one correction. No valid follow-up or final route was established. Seventeen offline
tests and Ruff pass. Need stronger candidate comparison and action reliability before
any end-to-end or product claim; continue preserving the parcel-service work.

## Cross-field company clue experiment — 2026-10-31

Intention `ce28768` precedes an isolated extension to `experiments/company-first/`.
Non-other clues are compared with all three company fields, with model labels still
used to flag unmatched specific clues. In a replay of real extracted clues against
the partial private test reference, the Marj clue matched El Marj/Riyaq and El
Marji/Keserwan; matching Riyaq old-city context selected the former as a candidate.
A fresh three-case paid synthetic model probe also selected a Marj candidate and
requested the placeholder fallback for unknown-quarter and typo-only cases. Separate
in-memory reservation was $0.0055105, not invoice; WASEL ledger unchanged. Fifteen
offline tests and Ruff pass. No Google fallback, production resolver, coverage,
service-selection or broader correctness is established. Preserve teammate parcel work.

## Company-first clue experiment — 2026-10-31

Intention `8d426ba` preceded an isolated `experiments/company-first/` sketch; no
product behavior or active parcel-service work was changed. Seven offline synthetic
tests pass. Three paid model-clue calls used a separate in-memory allowance with
$0.0055105 reserved (not invoice); the original WASEL ledger was not changed. The
model labeled Riyaq specific and Bekaa broad in the Marj address, causing the simple
sketch to request Google. Unknown-quarter and typo-only inputs also requested fallback.
This exposes a need to compare clue labels with company context, not treat them as
infallible. The broad-only sketch behavior is not policy: an outside-Beirut town can
be sufficient. No Google fallback is implemented or end-to-end correctness established.

## Explicit parcel-service classification — verified, 2026-10-31

Owner requests replacing mandatory exact-weight intake with evidence-supported
normal / bulky_heavy / unknown classification; exact weight stays optional and
validated. Bases: workspace `4155bdcdbd265aefa4c62a99cc31c7cfba20f536`, application
`714b7e509e52551537a7ebadebba2e9dbcfc4cfc`. Both origins refreshed; clean main
checkouts, unrelated nearby-search experiments and paused geography preserved.
This chat owns only this classification increment on existing main in both repos.
Inspect existing models/intake/grounding/review/routing/fingerprints/translation,
simulator and playground, then reuse those seams with no new service/schema or
provider/budget/retry changes. Supersede required-weight policy explicitly; never
infer category from 1X, fragility, price or numeric thresholds. Unknown dual-service
routing retains partial locality and existing nonblocking operations review.
Preserve rechecking, trusted exact-summary confirmation, submission-start guards,
review-only mode and connected synthetic submission. Verify full offline suite,
Ruff, README/playground checks with outbound calls blocked and loopback allowed;
update living docs, decision/questions, dashboard and handoff. No paid/model/Google
calls or real customer data leave this machine. Changed prompt/tool language
acceptance remains pending. Publish this reservation before product implementation.

### Closure — 2026-10-31

Published reservation `efcc6525372a82d21501d3bdf8f2a036be4791c9` preceded product
work. Application **`1642f4e210b41992fb036683800001d29216b137`** is committed, pushed and exact
remote-main verified. This paired workspace record closes only the classification
increment; workspace refresh fast-forwarded independent company-first experiments
through `13fe565`, then merged the later published `ce28768` / `41b8a8a` records
intact before publication. Existing main in both repos; no branch/worktree/delegation.

Offline verified: **1,753 full application tests**, **358 final focused tests**,
**78 playground host tests**, **54 playground assertions**, **11 README Python examples**,
application Ruff lint/format (147 files) and changed playground Python lint/format
(six files). UTF-8 Windows execution blocks outbound network/DNS, including child
Python, while permitting loopback simulator/internal asyncio sockets. Browser QA
used a fresh isolated scripted invented-data preview: human parcel-service labels,
source attribution, exact summary and no weight for weight-free intake render.
The preview was not a live-model test. The dashboard renderer regenerated the export
with existing wrapper styles retained; exact embedding, JS/graph and unchanged
**32/64** scope/status checks pass. No broader visual/geographic acceptance is claimed.

Source-bound normal/bulky_heavy/unknown replaces mandatory kilograms. Sole assignments
cover both categories; unknown dual-service retains locality without an eligible
route and remains nonblocking for submission. Existing check/summary/confirmation/
submission-start gates, review-only and synthetic submission are verified. Weight-only
records retain exact evidence and legacy serialization; no numeric category inference,
and old threshold inputs are ignored. Four explicit measurement policy revisions
retain all history and twelve prior expectations, with no unexpected differences.

Production runtime Python: **201 added / 35 removed / +166 net**; runtime instructions
20/2/+18. Playground runtime/UI: **5 added / 6 removed / -1 net**. Tests, helpers and
documentation are counted separately in [the decision/evidence record](parcel_service_classification.md).
Changed prompt/tool **live-language acceptance remains pending**; no model/Google/paid
call, customer-data transmission, provider/budget/retry/dependency/schema change or
broader production/geographic/language acceptance. Size codes, actual bulky/heavy
criteria and API representation remain unresolved company questions. Paused work,
prior previews and the untracked playground uv.lock are preserved; that lockfile is
excluded because ownership is unestablished. The enclosing workspace commit is the
paired publication record; verify actual remote refs at handoff.


## Nearby Search capability investigation — 2026-10-31

Intention `f56e1b3` records the owner's authorization to exceed the old limit. A
separate Google Places probe (`experiments/candidate-first/places_nearby.py`) made
seven paid requests outside the unchanged WASEL ledger: three Place Details, three
Nearby Search, one Text Search. Cascada and Tripoli Castle each returned 20 nearby
places (500 m, distance-ranked), largely businesses. Location-biased Text Search for
Marj returned a locality point about 2.07 km straight-line from Cascada; this is no
company-boundary or route proof. No model, end-to-end resolver or product code was
changed. Raw output was not committed. Google describes address descriptors as
experimental outside India. Three existing retrieval tests and Ruff pass. Preserve the
existing ledger and account for the seven separate calls; actual billing is unknown.

## Nearby geographic context experiment — 2026-10-31

Intention `044c37a` preceded `experiments/candidate-first/nearby_context.py`, a
Google-only synthetic probe with application `714b7e5`. Both Marj and Tripoli
requests returned empty structured payloads; the adapter returned
`invalid_provider_data / ambiguous_or_invalid_grounding`, no findings or attribution.
Do not infer Google Maps lacks the information. No model or product change was made.
Ledger reservations now $9.99190063 of $10, not the bill; a single request requires
$0.017 reservation. Raw outputs remain in ignored scratch. Further live research needs
the existing cap reviewed without resetting the ledger or bypassing its limits.

## General address-led evidence experiment — 2026-10-31

Intention `7320a58` preceded the separate `experiments/candidate-first/address_led.py`
probe, based on application `12ae14d`. It does not change product behavior. The
Marj location query returned a Cascada finding naming the address clues, but its
summary could echo the request; the model concluded unresolved. A generic-school
Tripoli query returned Tripoli Castle; the model emitted an invalid lookup action
and the probe rejected it. These two cases do not validate geographic relationships,
company routes, or named unlisted-neighborhood handling. Preserve raw outputs in
ignored scratch. Ledger reservations are $9.95790063 of $10, not actual cost; respect
this cap. The active price task remains independent and must not be overwritten.

## Explicit cross-field price conflict — verified, 2026-10-31

Narrow intention/reservation `0fe09de` closes with application main
**`714b7e509e52551537a7ebadebba2e9dbcfc4cfc`** and this paired workspace record.
Application committed/pushed/remote-main verified first. Starting main bases:
workspace `1f0b65b2877c5c03a9086cdece7673fcef9db618`, application
`12ae14dc4fc7589775687b785a16fc7d796d4b13`, both freshly synchronized/clean. No
overlapping active price reservation was found; pre-work intention was published
before implementation. Final refresh found independent workspace experiments
`7320a58`/`80549f5`; their four-file diff was reviewed and fast-forwarded intact.
No application change came with them. The final refresh before refinement publication
found no newer refs. Sequential main, no delegation, branch or broader ownership transfer.

The existing exact parser now supports a separate intake-context guard, called before
price acceptance and on later turns without price changes. Supported whole merchant
price clauses, including address notes, hold conflicting amounts/units. Independent
valid changes/raw evidence and existing invalid/check/summary/confirmation gates
remain. Plain supported `تصحيح السعر ...` supersedes older contextual amounts;
model flags/final-price wording alone do not. Amount-only corrections cannot erase
conflicting units. Initial guard `81c96ce` passed 1,670 tests; final review exposed
ambiguous labelled clauses blocking later complete corrections. Three red-first
recovery cases and a small refinement fix that hold without dropping currency safety.

Final checks: **1,673 full application tests**, **43 focused cases** (33 fail / 10
pass against saved exact pre-increment grounding/intake modules; all 43 pass after),
**101 baseline tests**, Ruff lint/format (**147 files**), **11 README examples** and
sanitized 96-case report pass. M3 **2/3 (66.67%) → 3/3 (100%)**. One literal reviewed
current expectation preserves every original fixture field/historical/full-reference
observation and eleven prior current values. Twelve cumulative historical corrections,
zero unexpected differences; only measured miss is SYN-ORD-089 (Dora R2).

The citation-only `grounded_value` API stays narrow and unchanged. The runner labels
SYN-ORD-064 `grounded_value_with_supplied_price_context`: validate the citation then
provide the already recorded note to the same guard used by intake. Its historical
accepted value remains visible; this is an explicitly broader supplied-input seam.
No new framework/schema/dependency, phone/routing/provider/prompt/company-policy
change or private artifact/catalog. All validation blocks external network/DNS,
including child Python; synthetic HTTP uses loopback. No LLM/Google/provider call,
budget change or old-preview/session reset from this increment. Reports and saved
baseline modules stay ignored under scratch.

All three living docs, decision ledger, product README/grounding guide, baseline,
intentions and dashboard evidence updated. Exact staged privacy/scope/whitespace
and historical-fixture comparisons pass. Renderer used with existing wrapper styles
retained; source/export embedding, JS/graph and unchanged **32/64 tracked** scope/
completion states pass. No new visual QA or broader intake/geographic acceptance.
Unsupported wording/general old-new chains, R2/fuzzy/partial routing, production
authority and T001/T006/T007 remain open; routes stay owner_curated_test_reference.
[Exact progression, finite recognizer and limitations](talabetak_candidate_baseline.md).
The enclosing workspace commit is the paired record; verify actual remote main refs
and clean trees rather than inventing a self-reference here.

## Bare foreign phone formats — verified, 2026-10-31

Narrow reservation/intention `f9af6fa` is closed by application
**`12ae14dc4fc7589775687b785a16fc7d796d4b13`** and this paired workspace record.
Application main was committed, pushed and remote-ref verified first. Bases:
workspace `5e0bce75047f7d20cdf453a60ec73fdd7737dd8c`, application
`566404fecaafbe64417902ec5d60128602b34959`; no overlapping active phone reservation
was found. Pre-work intention was committed/published before implementation; both
origins refreshed again before publication with no newer main. Sequential main,
no delegation/branch; newer geography/background/experimental work is preserved.

The existing model validator adds an exact international interpretation for bare
ASCII country-prefixed digits with a known supported region. Different valid regional
and international E.164 numbers reject as ambiguous; `+`/`00` disambiguates. Existing
national parsing/explicit formats and unknown-region/invalid-primary guards remain.
Both phone fields share it; intake source/evidence stays verbatim and rejected
corrections keep the invalid hold until repaired. No country inference/digit repair
or formatted/Unicode bare foreign expansion is added by this fallback.

Verification: **1,630 full application tests**, **45 focused model/intake regressions**
(17 fail / 28 pass before; 45 pass after), **193 model/baseline tests**, Ruff lint/
format (**147 files**), **11 README examples** and sanitized 96-case report pass.
P2 **5/10 (50%) → 10/10 (100%)**. Five explicit `current_baseline` additions preserve
every original fixture field/historical/full-reference observation and six previous
current values. Eleven cumulative historical corrections, zero unexpected differences.
Only measured misses: SYN-ORD-064 (uncited M3 conflict) and SYN-ORD-089 (Dora R2).
The existing runner is unchanged; no separate expectation registry/harness was added.

All validation was offline with external network/DNS blocked (including child Python
processes); existing synthetic HTTP uses loopback. No LLM/Google/provider call, private
artifact/full catalog, dependency/schema, grounding/price/routing/prompt/provider/
workflow/company-policy change. Old previews, ledgers and paused work remain intact.
Ruff/README, all three living documents, decision ledger, baseline record, intentions
and dashboard evidence were reviewed/updated. Exact staged privacy/scope/whitespace
and original-fixture comparisons pass. Dashboard renderer used with existing wrapper
styles retained; exact source/export embedding, JS/graph and unchanged **32/64 tracked**
scope/statuses pass. No new visual QA or broader intake/geographic acceptance claim.
T001/T006/T007, partial/fuzzy routing, real company/phone ownership/reachability and
production authority remain open; route reference stays owner_curated_test_reference.
See [full progression and limitations](talabetak_candidate_baseline.md). The enclosing
workspace commit is the paired record; verify actual remote main refs and clean trees.

## Candidate-first experiment — 2026-10-31

Reservation `57507c3` precedes a separate offline retrieval and live Google/model
probe under `experiments/candidate-first/`. It changes no application behavior.
A three-field exact-phrase search produced 168 Marj, 389 Tripoli and 163 Hamra
matches before the five-candidate cutoff; broad company context creates noise. Two
live Marj comparison requests produced no usable Google evidence. The repeat's
structured payload was empty. One model follow-up found Cascada in Taanayel, then
concluded unresolved; another emitted multiple actions and was rejected. Three
retrieval tests passed. These synthetic probes do not verify geography or company
mappings. Raw outputs remain ignored. The existing ledger reserved $9.88577243 of
its $10 cap (reservations, not invoice); retain the cap and ledger. Further work
should test targeted Google queries and stronger candidate selection before any
architecture change.

## Resolver operation explanation — completed 2026-10-31

The owner requested an explanation before further product work. Inspected application
`566404fecaafbe64417902ec5d60128602b34959`, current background and resolver code,
provider handling and the recent synthetic run. A conversation-scoped interactive
explanation covers confirmation/storage, candidate retrieval, model clues, Google,
comparison, deterministic gates, background submission and current limits. It notes
that cited evidence is not semantic proof and that company/channel integrations are
simulated. Verified rendering and step selection in a local preview. No application
code, product behavior, provider calls or geographic outcomes were changed.

## Candidate-focused geographic evidence — implementation and limits, 2026-10-31

Reservation `72a7249` precedes application `566404fecaafbe64417902ec5d60128602b34959`. Candidate-specific
lookups bind a supplied company reference and its name to the useful address context;
unknown references and duplicate searches are rejected. The model can compare
candidates with cited evidence. An unresolved model conclusion with an uninvestigated
uncertain candidate can trigger one bounded follow-up; a validated partial checkpoint
survives optional technical failure. Model explanations appear live and in exports;
Google finding summaries are omitted from exports.

Checks: 1,585 application tests, 67 playground host tests, Ruff/format, dashboard
32/64 source/export checks. A real synthetic Marj probe searched the address and the
El Marj company candidate, then compared El Marj and Taanayel and returned unresolved
with a proposed partial test assignment. This does not prove geographic correctness or
verify company mappings. The unresolved landmark-versus-destination partial-locality
risk and old port 8786 hang remain open. Final preview http://127.0.0.1:8794/ uses
current code and preserves earlier sessions. Geographic reservations at preview start
were about $9.708 of the configured $10 ceiling; not invoice. No real Talabetak or
WhatsApp integration is claimed.

## Evidence-based company candidate comparison — reservation closed 2026-10-31

Owner authorizes comparing multiple company-area candidates against geographic
findings and allowing follow-up Google searches for candidate areas using full useful
address context. Bases: workspace `ddf6c61e57b5b68fdc46f01540221b3da697755f`,
application `b361bf93e14fcddf12c1175cb6b89ab2dc6c1b3c`. Sequential main; this chat
owns geographic reasoning, candidate lookup and tracing, tests and documentation.
Preserve source binding, non-geographic filtering, country/attribution checks,
company assignment validation, unresolved/partial handling and existing sessions.
A name match is not company identity proof, a landmark is not the destination,
and proximity alone is insufficient. Keep failure/retry limits and report incomplete
real evidence honestly; do not infer company policy or modify customer intake.
Verify multi-candidate/follow-up/duplicate/failure cases and use real synthetic model
and Google probes when supported by existing budget. Update living documents, README,
dashboard and publish paired commits. The prior playground hang remains separate.

## Geographic response reliability — verified increment, 2026-10-31

Reservation `a49edd5` precedes application `b361bf9`. A captured synthetic model
response contained a valid initial clues object plus premature lookup and finish
objects. The resolver now keeps only the validated initial action for the specific
observed sequence, with later actions discarded and normal evidence checks retained.
Conflicting and malformed actions remain invalid. In two real model/Google probes,
the recovery triggered and both runs reached Google and remained unresolved. A real
playground test also discarded a premature plan, rejected one non-source clue and
recovered through correction; the result remained unresolved, with Taanayel locality
potentially reflecting the landmark instead of the delivery destination. That partial
locality problem requires investigation and is not fixed by this increment.

The intake-only host emits a fixed English/Arabic summary confirmation request before
approval. The application prompt also avoids premature saved claims. Actual playground
confirmation and simulated submission completed. Checks: 1,577 application tests,
66 host tests, Ruff/format and dashboard source/export checks. Preview 8791 uses the
new code; older sessions remain. Geographic reservations at preview start were about
$9.496 of the existing $10 ceiling. The old port 8786 hang and broader model reliability
remain open; no real company integration is claimed.

## Geographic response reliability and intake wording — reservation closed 2026-10-31

Owner requests tracing El Marj and Taanayel candidates in the exported synthetic run,
and fixing malformed geographic model responses and premature saved wording. Bases:
workspace `76cc4a405706ac8996857749c3292c164473fe87`, application
`27e93768d3d851efca4dd819544bdf1f206d501f`. Sequential main; this chat owns focused
resolver-output reliability and intake reply wording, tests and records. Establish
reproducible evidence before altering parsing; preserve source and assignment checks,
uncertainty, user sessions, cost limits and no raw sensitive content in shared logs.
Use synthetic real model calls where feasible. Update affected docs/dashboard and
publish verified changes; distinguish remaining model reliability from deterministic
fixes. Do not change routing policy or claim a geographic result is correct.

## Geographic relationships — implementation and limits, 2026-10-31

Reservation `acd0cd2` precedes application `27e93768d3d851efca4dd819544bdf1f206d501f`.
The relationship gate records per-clue matches and evidence-linked model assessments;
unknown, conflicting and unsupported relationships prevent resolved status. Code
completes a unique cited company assignment for a resolved area and retains supported
model-proposed partial results. Google natural searches now request location and
relationships. These checks do not establish semantic truth or company authority.

Verification: 1,575 application tests and 64 playground host tests passed, plus Ruff,
format and dashboard 32/64 source/export checks. A real synthetic El Marj probe (before
final selected-area-reference hardening) obtained a location-focused Google finding
and remained unresolved with test locality, branch and route retained. A separate full
synthetic replay and a later real probe failed before Google after malformed model
responses; live reliability is incomplete. No successful final live resolution is
claimed. Preview http://127.0.0.1:8789/ uses final code; old sessions preserved.
The configured geographic ledger held about $9.301 of $10 at preview start. The old
8786 hanging request remains unresolved. No real company integration is claimed.

## Geographic relationships and gate diagnostics — reservation closed 2026-10-31

The owner authorizes the discussed increment: use location and relationships among
address clues and landmark evidence; avoid treating every specific clue as a separate
required company match; explain gate decisions; retain supported partial results and
use an applicable company assignment when an area is established. Bases: workspace
`ccae8513067e446ecce5639537a8d85b0e9736d6`, application
`8fc04345541224595a7711f190ae3246df7e6bc4`. Sequential main; this chat owns resolver,
Google evidence and corresponding tests and documentation. Preserve original addresses,
source binding, company assignment validation, uncertainty, background submission,
existing sessions and the partial test-reference caveat. Do not invent provider or
company facts. Verify representative broad/specific, typo, conflict, provider failure
and partial cases plus real synthetic model/Google behavior when available. Update
living documents, README and dashboard; publish verified paired changes. The 8786
playground hang remains a separate unresolved issue.

## Playground recovery — 2026-10-31

Port 8786 remained live with a request thread sampled waiting on a Python lock;
no active remote network connection was observed. This does not identify the lock
or establish the earlier generic error's cause. Its process and session were not
terminated. An independent preview on 8787 uses a fresh isolated background directory
and rebuilt temporary Python environment after the old temporary environment lacked
required files. HTTP and browser initialization succeeded; no message or live model
call was sent for verification. Existing budget ledgers remain shared; the simulator
is still local. No application code was changed. Root cause and prevention remain open.
The initial read-only inspection and failed startup preceded the intention checkpoint.

## Stronger geographic search — verified increment, 2026-10-30

Reservation `dbe71b3` and subsequent owner corrections precede application
`8fc04345541224595a7711f190ae3246df7e6bc4`. The background resolver validates exact model-proposed address
excerpts, searches individual broad/specific company clues, limits candidate work,
and builds Google queries from relevant excerpts together. Common floor overlaps
are rejected; the saved order remains unchanged. A code-owned specific-clue gate
seeks evidence and holds unsupported broad assignments unresolved. Google text now
uses a direct grounded search with source/country/attribution checks; unique-map-link
identity remains separately enforced. Identical repeated JSON actions are normalized;
conflicting/malformed actions stay invalid. No vector search or verified company
policy is claimed.

Final checks: 1,566 application tests, 65 host tests, 101 frozen-baseline tests,
54 fixture checks, Ruff/format, dashboard 32/64 source/export and JavaScript checks.
A native real model/Google synthetic order in preview 8785 retained floor 3 on the
saved order, sent `Tripoli, Dam w Farez` to Google, received one verified finding,
resolved test area Dam Wal Farz to TRI-WH1/TR05, and sent that result to the
simulator. The model needed one correction; local retrieval included an extra fuzzy
candidate. Earlier live attempts failed or produced malformed model output. One
positive case does not prove broad geographic accuracy or complete floor filtering;
model clue omissions remain possible. T001/T006 and real company/channel remain open.
Fresh final preview http://127.0.0.1:8786/ preserves older sessions. Geographic
reservation at the test was $9.20402073 of the configured $10 (not invoice); the
owner permits more testing but the configured ceiling remains. No raw Google summary,
customer data or credentials were added to shared records.

## Google query excludes non-geographic detail — owner correction, 2026-10-30

The owner clarifies that Google must receive the full useful geographic context,
not necessarily the literal full address: omit non-useful details such as floor
numbers. Preserve relevant city, neighborhood, street and landmarks together; do
not reduce a search to an isolated clue or remove context needed for disambiguation.
This supersedes the immediately preceding literal full-address description. The
original/clarified address remains unchanged in the order. Source-bind extracted
phrases to the supplied address, keep uncertainty visible, and never claim span
checks prove relevance, completeness or geographic truth. The exact handling of
ambiguous or potentially useful details should err toward preserving geographic
context without inventing location facts; country and provider limits remain.

## Full-address Google lookup and clue extraction — owner direction, 2026-10-30

The owner accepts the explained source-bound model clue extraction and clarifies
that Google should receive the full supplied address context, not individual clues.
For background geographic text lookup, retain the original address and any current
clarified address together as supplied; the model may classify exact source spans
for company-reference searches, but cannot replace Google's full-address text with
only one clue. A supplied map link remains a separate supported lookup input. This
revises the earlier minimal landmark-only query direction for this increment. The
full address may contain more geographic detail; current invented-data restriction,
country/source checks and provider-content limits remain. Exact phrase validation
proves source presence, not semantic correctness or completeness. Resume existing
reservation `dbe71b3`; no new company policy, vector search or production data.

## Clue extraction discussion — implementation paused, 2026-10-30

After reservation `dbe71b3`, the owner asks for an explanation of how geographic
clues will be extracted before implementation. No product edits, tests or paid calls
have occurred under this reservation. Discuss a proposed source-bound model
extraction, deterministic source-span validation and bounded company searches;
recognize that valid spans do not prove semantic meaning or completeness. Keep
unsettled details as proposals and preserve accepted geographic policies. Resume
implementation only after addressing the owner's request. Application remains
`ac21e482b560a5e0ba4cd6916867125ba9dd2baa`.

## Stronger geographic search — reservation closed, 2026-10-30

The owner directs us to continue the agreed resolver improvements. Bases: workspace
`2c2d6e27b2d50a93c740781bc558726b4ddb21b9`, application
`ac21e482b560a5e0ba4cd6916867125ba9dd2baa`. Sequential main; this chat owns the
geographic retrieval, Google grounding and conservative evidence-gating increment.
Use minimally necessary geographic clues, source/country checks and actual company
assignments; preserve uncertain partial results, background confirmation flow,
existing traces, invented-only setup, workbook and prior sessions. No vector search
or unverified company policy. Examine current code and accepted constraints, implement
and test bounded local search and Google query improvements plus a demonstrable
host-owned gate for identified unaddressed specific clues. Use real synthetic model
and Google calls where possible under the owner's continued-spending direction;
record conservative reservations separately from reported cost. Verify failure,
false-positive and specific-place cases; report incomplete live evidence honestly.
Update product docs, living records/dashboard and publish paired commits.

## Geographic run tracing — verified, 2026-10-30

Reservation `7939f79` preceded implementation. Application `ac21e482b560a5e0ba4cd6916867125ba9dd2baa` adds an
optional nonblocking resolver trace callback and safe Google response-shape events.
The synthetic background playground binds bounded in-memory traces to each order;
its inspector displays parsed actions, company candidates, lookup status/reason,
validated Google summaries and source links, final result and diagnostics. Explicit
exports keep metadata/references but omit finding summaries; traces are unavailable
after restart or for earlier runs. No hidden model reasoning, raw provider payload,
production integration or routing-policy change is claimed.

Verification: 1,553 application tests, 65 host tests, 54 offline fixture checks,
Ruff/format, dashboard source/export 32/64 and JavaScript checks pass. Fresh preview
http://127.0.0.1:8784/ preserves old processes. A real invented-address run exercised
native model choice and Google; the inspector showed an empty grounding shape,
`ambiguous_or_invalid_grounding`, and an unresolved result sent to the simulator.
A separate scripted-first-action/live-remainder probe also traced that failure.
Successful live Google summary display was not established; controlled tests cover
its event structure, isolation, failed sink and export filtering. No broad geographic
accuracy, company mapping authority or real company/channel is claimed. Geographic
reservation after live run: $8.99346073 of $10 (not invoice). Owner permits continued
spending; existing numeric ceiling was not changed in this increment. Preserve the
workbook and prior sessions. See [geographic search investigation](geographic_search_investigation.md).

## Geographic run tracing — reservation closed, 2026-10-30

Owner requests per-run visibility into Google responses and resolver decisions,
including background processing, and authorizes working freely on testing costs
because prior reservations overestimate actual costs. Bases: workspace
`ed5b21c4f3103b55d72f384af597b88f90dd0494`, application
`de91b44439bcd40eef12f777b7134ad3b3e28aed`. Sequential main; this chat owns the
synthetic playground and geographic diagnostics seam. Inspect existing privacy,
provider-source and retention constraints; preserve real-data restrictions, keys,
prior sessions and workbook. Implement bounded, order-correlated inspectable traces
of actual provider findings/failures and resolver actions/candidates, with honest
missing-data behavior and appropriate synthetic tests and live verification. No
production company integration, geographic routing-policy change or vector search.
Record any budget/configuration change and distinguish reservation from actual cost.
Update affected records and publish paired verified commits.

## Resolver direction and synthetic run review — 2026-10-30

Owner supports stronger clue-based search and requests remaining decisions, plus
review of synthetic export bb733a69. Price 20 USD and contextual confirmation passed;
the 15 kg Hotel Dieu case resolved to the eligible test assignment and the same
result entered simulated creation. Background Google activity and loaded resolver
version are not proven by the export; repeated summary acknowledgement is redundant.
No product change or paid call. The accepted direction and gaps are documented in
[geographic search investigation](geographic_search_investigation.md). Application
remains `de91b44439bcd40eef12f777b7134ad3b3e28aed`; preserve prior sessions/workbook.

## Geographic evidence investigation — 2026-10-30

Investigation only; application remains `de91b44439bcd40eef12f777b7134ad3b3e28aed`.
Three bounded live A/B comparisons found the constructed Google query empty while
the original location wording returned grounded summaries; returned source identity
is not always the initial autocomplete place. Local tests independently reproduced
both a missing mandatory lookup guard and the broad exact-match suppression of fuzzy
specific candidates. Details, Google primary sources, limits and proposed validation
are in [geographic search investigation](geographic_search_investigation.md).
Geographic reserved allowance is $8.88190383 of $10, not an invoice. No product
change, new company fact, or broad live acceptance. Preserve workbook and sessions.

## Google-assisted company search — implemented with live gaps, 2026-10-30

Reservation `5916ea2` preceded edits. Application `de91b44439bcd40eef12f777b7134ad3b3e28aed` adds evidence-based
company re-search and carries the expanded snapshot into confirmed-order background
checking and review; playground composition uses it. Controlled regressions cover
new candidates, exact assignment validation, provider failure and persisted handoff.
The model requests evidence based on its judgment; this is not guaranteed.

Verification: 1,550 application tests, 64 host tests, 54 fixture checks and Ruff pass.
Real calls found lookup selection in two examples but no usable provider findings;
`ambiguous_or_invalid_grounding` was traced to an empty Google response. Another
model attempt failed validation before lookup, and an earlier prompt resolved the
broad candidate without lookup. No live successful new-area retrieval or broad
accuracy is claimed. Geographic ledger reserved $8.67564643 of $10. Original
limits, partial test reference, T006, simulated company and real-channel gaps remain.
No vector search. Preserve existing sessions and workbook. Dashboard remains 32/64.

## Google-assisted company-area retrieval — reservation closed, 2026-10-30

The owner authorizes the accepted Google-evidence and company-reference re-search
increment while the price repair awaits their test. Bases: workspace `924924f96e33e04a6b73d5636590cf8d6071cd98`, application `f8db739a798b95d330de504982c621936709567d`. Sequential main; this chat owns the geographic retrieval seam. Preserve other work, existing budgets, privacy and sessions; no vector search, invented company mapping or production integration. Inspect contracts and implement bounded evidence-assisted retrieval with grounded company assignments and safe partial/unresolved fallback. Verify with focused offline tests and bounded real-model/provider calls if available within the existing ledger; update product and workspace records and publish paired verified commits.

## Broad price evidence repair verified — 2026-10-30

Reservation `82c6842` closes for a bounded intake repair. Owner declined vector
search for now. Application `f8db739` updates the collection prompt and README;
workspace adds targeted feedback in the existing one-correction host loop plus
regression/replay evidence. Source, price, currency, confirmation and conflict guards
remain unchanged. Resolver re-search is accepted in principle but unimplemented.

Verified: 1,545 app tests, 64 host tests, 54 fixture assertions, Ruff/format and
11 README examples; dashboard source/export/JavaScript 32/64 structural checks.
A broad-citation host test failed before and passed after. Two focused real-model
replays injected observed broad-citation shapes; one used real local correction and
one used real “yes” after two broad citations. Both reached a summary with the
price. These are controlled replays, not native model error-rate or broad-language
proof. Intake reserved $1.130445310 at the second replay; no new budget or provider.

Fresh preview http://127.0.0.1:8783/ uses an independent ignored directory. Older
sessions preserved; old processes load the new prompt on subsequent turns but retain
their previously loaded Python code. No visual browser QA, real company/channel,
or geographic call is claimed. Full evidence in [price repair](price_evidence_repair.md).
Repeated invalid actions still fail visibly; T001/T006/T007 and broad acceptance
remain open. Workbook and lock preserved. Publish/verify matching private main refs.

## Broad price evidence and clarification — reserved, 2026-10-30

Owner directs fixing export 06483c1f and chooses no vector search for now.
Workspace base `b9f2091`; application base `12a64a1`. Same intake owner; sequential
main. Reproduce broad price citation and repeated clarification at the real host
seam. Improve source selection/correction without weakening conflict, currency,
exact-source or confirmation guards; keep existing model/provider/budget limits.
Verify synthetic offline regressions and bounded real-model behavior; preserve old
sessions and workbook. Record unresolved retrieval work separately.

## Resolver evidence-assisted re-search direction — 2026-10-30

Owner accepts seeking Google evidence when a plausible initial company-area match
leaves a more-specific address clue unexplained, then re-searching the company
reference. This is accepted direction, not implemented execution; vector search is
an unaccepted option, with local name/alias search recommended first. The new
synthetic export shows a separate unfixed price issue: broad full-message evidence
is rejected and “yes” repeats the same price question. See
[decision and observed failure](intake_retrieval_discussion.md). Existing company
and model limits and external-authority gaps remain.

Intention `5110fa2`; application remains `12a64a1`. Discussion only; no product
change or paid call. Workbook and active sessions preserved.

## Intake confirmation/price repair verified; retrieval discussion open — 2026-10-30

Reservation `196c03c` closes for the bounded intake repair and read-only retrieval
investigation. Application main `12a64a1` retains teammate grounding `b6add78` and
adds source/currency-checked parsing of currency-bearing price proposals plus clearer
collection instructions for contextual “perfect” and exact intent/summary evidence.
No resolver retrieval behavior changed; options remain a discussion, not a decision.

Verification: 1,545 app tests, 63 playground tests, 54 fixture checks, Ruff/format,
eleven README examples, offline package builds and dashboard 32/64 structural checks.
One price regression failed before/passed after; amount/currency mismatch controls
remain blocked. One focused real Luna run with invented fixture data, 20$, supplied
Hotel Dieu clue and “perfect” reached summary and confirmation, no background/company
call. Intake ledger reserved $1.126573855 at that point. No broad acceptance claimed.
Export 57dd4ab0 retained no invalid action payloads: one correction was attempted and
the final action lacked required evidence; no changes or geography were applied.
Repeated malformed actions still fail visibly without invented evidence.

New preview http://127.0.0.1:8782/ responds on root/config, no visual browser QA.
Older process sessions are preserved; they retain loaded Python but dynamically read
collection prompt file, so prompt edits also affect their later turns. No company or
Google run in this repair. See [analysis, evidence and retrieval proposal](intake_retrieval_discussion.md).
T001/T006/T007, real company/channel, retrieval quality, long-context and broad
language acceptance remain open. Workbook and lock preserved. Application SHA
`12a64a1` is the committed checkpoint; publish and verify both private main refs.

## Intake evidence and resolver retrieval — reserved, 2026-10-30

Owner supplies synthetic export 57dd4ab0, asks what happened, authorizes fixing
natural confirmation and valid-price handling, and asks to understand/discuss the
resolver candidate-retrieval limitation together. Same intake owner; sequential main.
Bases workspace `199f6c3`, application `b6add78`. Preserve teammate's grounding
changes, original workbook, live sessions, prior decisions and original budgets.

Build red-capable evidence-bound regressions for natural confirmation, a cited valid
currency-bearing price and repeated malformed intent evidence. Diagnose before fixes;
retain exact summary/actor, source/value/correction, six-start, privacy and no-duplicate
submission gates. Use real model calls for any changed LLM behavior within existing
limits and approved synthetic data; report gaps rather than claiming broad accuracy.
Investigate retrieval read-only and discuss options before changing its architecture.
No new provider, budget, production company behavior or new geographic policy.
Update affected documentation/dashboard and publish focused paired main checkpoints.

## Bounded baseline grounding hardening — verified, 2026-10-30

| Owner | Scope | Application main base | Workspace main base | Status |
| --- | --- | --- | --- | --- |
| Codex (this grounding chat) | Three baseline wording/prohibition fixes; focused offline regressions; explicit historical/current measurement expectations and matching docs | `71a2f029250e9d0ab98b4792b6280e91c0b6d139` | `ef3ab62e6c96b4c7e1c6088723054a4fcd9366d9` | Narrow reservation `a59b51c` closed by verified application `b6add78` and this paired workspace record. Sequential main, no delegation or broader ownership transfer. |

Application **`b6add787f810e1e42c28b271a374071331c210d4`** is committed, pushed and
remote-main verified first. Pre-work intention/reservation `a59b51c` was published
before implementation. Refreshed bases above preserve newer completed background/
inspection work beyond the supplied `d851cf6` / `287a5f2` checkpoints. Both origins
were refreshed again before publication, with no intervening changes.

Runtime logic changes only the three recognizers: full fragility badge, final-price
label and whole-word prohibition markers. Owner steering simplified the fixture/
runner to six explicit `current_baseline` additions; every original fixture field,
historical/full-reference observation and sanitized reference remains unchanged.
No phone/routing/prompt/provider/workflow/schema/dependency/company-policy change.

Verification: **1,542 full application tests**, **45 focused regressions** (31 fail
and 14 pass against the saved exact pre-fix module; all 45 pass afterward), **101
baseline tests**, Ruff lint/format (**147 files**) and **11 README Python examples**
pass. Sanitized 96-case report: exactly six reviewed historical differences/resolved
gaps, zero unexpected differences. F2 **1/2 (50%) → 2/2 (100%)**; F3 **4/8 (50%) →
8/8 (100%)**; M3 **1/3 (33.33%) → 2/3 (66.67%)**. Full instructions, prior phrases,
occurrence/negation checks, exact values, conflicts and malformed evidence stay guarded.

Remaining measured misses: five P2 bare foreign formats (034/036/038/040/042), M3
uncited cross-field conflict (064), R2 Dora side (089), all SYN-ORD IDs. Fuzzy/partial
routing and production authority remain open; route expectations stay
`owner_curated_test_reference`, T006 open. No new private full-reference run, external
network/LLM/Google validation call, private artifact/catalog publication or broader
intake/geography acceptance. External sockets/DNS were blocked; existing synthetic
HTTP uses loopback. Initial sandbox asyncio stall was stopped; final permitted full
run passed. Generated reports and task-local guard stay ignored in scratch.

All three living documents, README/grounding guide, intentions and dashboard evidence
reviewed/updated. Exact staged privacy/scope/whitespace and unchanged historical fixture
checks pass. Dashboard renderer used with existing wrapper styles preserved; source/
export embedding, JavaScript/graph and unchanged **32/64 tracked** totals pass (two
additional untracked visual nodes). No new browser visual QA claim. T001/T006/T007,
real integrations, paused work and old sessions remain open/preserved. Detailed
[before/after progression and reproduction](talabetak_candidate_baseline.md).
The enclosing workspace commit is the paired record; verify both remote main refs
and clean trees rather than inventing a self-reference here.

## Background inspection repair verified — 2026-10-30

Reservation `088c117` closes for a host-only repair. Application remains unchanged
at `71a2f029250e9d0ab98b4792b6280e91c0b6d139`; workspace main contains server projection,
regressions and documentation. Three red-before cases now pass: background creation
attempt, current geography despite company-context enrichment, and completed recording
send. Original bd1c85e5 persisted records also project correctly with zero replay.

63 host tests, 54 existing fixture assertions, changed-file Ruff/format and dashboard
source/export/JavaScript/32-of-64 structural checks pass. Pending/mapping-change/reopen/
read-only/uncertain-send/claim-without-result cases preserve uncertainty. No paid call,
company creation, notification or check replay for this fix. The database investigation
confirmed full order/check/summary/confirmation in order_reviews and background identity/
phase in jobs. Complete review is saved before summary; confirmation updates it and
job saving precedes the WASEL acknowledgment. Actual company validation remains simulated.

Corrected preview 8781 uses a separate ignored directory; 8780 and its sessions/data
remain intact on loaded older code. No browser visual QA or real-delivery claim.
Application README reviewed; no application capability change or empty app commit.
[Storage explanation, exact scope and remaining limits](background_inspection_repair.md).
Original workbook and its lock file preserved. Publish/verify workspace main with
the unchanged paired application reference; obtain workspace SHA from Git.

## Background inspection repair — reserved, 2026-10-30

Owner asks to correct stale creation/geographic/notification indicators seen in
export bd1c85e5 and explain confirmed-order storage/check timing. Same intake owner;
workspace main `3c1fe2c`, application main `71a2f02`. Reproduce through the actual
host with synthetic durable jobs, correct read-only projections from current review,
submission and notification evidence, and cover pending/failed/restarted states.
No new company/geographic/model call, retry authority, budget, raw export publication
or source workbook change. Update relevant docs/dashboard/handoff and publish a
focused verified increment. Existing previews/sessions must be preserved.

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

## Single order and geographic result handoff — 2026-10-30

Owner clarified that WASEL sends the order and geographic result together to
Talabetak. Unresolved results carry supported partial fields, with unknown fields
unset; Talabetak operations handle review internally. No separate WASEL-to-operations
message. This clarifies the entry below; external payload/capability remains open.
Pre-work intention `8b76816`; application remains `287a5f293664d682a8741d69d01169e597cf3149`.
Documentation only; no product change, paid call or company call.

## Intake and background geography revision — 2026-10-30

Owner revised the target: collect/validate required fields including weight and
present/confirm the supplied address without geographic questions; save confirmed
orders in WASEL, resolve internally in the background, then hand order/result to
Talabetak; unresolved cases go to Talabetak operations. Both inside and outside
Beirut need area, branch and route; only Beirut distinguishes normal/bulky routing.
See [accepted decisions and open questions](core_order_intake_discussion.md#revised-intake-and-background-geography-direction--owner-2026-10-30).
Discussion only: no product changes or implementation authorization. Existing
code still follows the old sequence. T001, confirmed-order storage permission,
company handoff/review, mappings, reliability and merchant status remain open.
Pre-work intention `6f98a9b`; application main `287a5f293664d682a8741d69d01169e597cf3149`.

## Offline Talabetak candidate baseline verified — 2026-10-30

Application main **`287a5f293664d682a8741d69d01169e597cf3149`** adds only the
sanitized fixture, measurement script, tests and README. Workspace intention
**`e86a160`** was committed and pushed before substantive changes. Starting main
commits were workspace `753f3d009be8727dfa544766ffc4d4173e16dbbc` and application
`5e126b30750963ff805734102b2f661346288c5f`; origins were refreshed before work
and before publication. Sequential main workflow; no branches, delegation or
runtime ownership transfer. This bounded baseline intention is closed.

All three supplied originals were located and SHA-256 verified. The valid export
is the top-level Downloads workbook; its same-named sibling in FW__Data_Needed
is an attachment-removal notice and was rejected. Source/copy hashes match;
private originals, extraction/images, full catalog and generated reports remain
ignored in scratch. Existing curate.py generated 2,525 areas / 2,661 assignments
only after verifying v7. No raw record, original identity/phone/order ID or full
catalog is committed. Sanitized identities/subscriber digits were independently
invented and checked against the original export; private directions removed.

96 cases freeze observed behavior separately from desired targets. Standard
pytest uses only 11 areas / 14 assignments. The standalone workspace entry point
explicitly opts into the full reference via --full-reference; default execution
never loads private data. Both offline runs block sockets/DNS, call no model or
provider and report each bucket separately. No WASEL/src file changed.

Verification: **1,489 full application tests**, including **101 new baseline
tests**, Ruff lint/format (**160 files**) and **11 README Python examples** pass.
Workspace entry-point lint/format and both reports pass; all 96 frozen observations
match independently in each report. Privacy review, source/copy hashes, staged
whitespace and unchanged src/dashboard checks pass. An initial check invocation
scanned the parent workspace rather than the application; it was stopped and
corrected without changing archival files. Report-only invariants were tightened
and the final full suite plus final-fixture focused tests passed afterwards.

R1 route recall @1/@8 is 5/5 and dual service 2/2 in each reference. R2 locality
recall @1 is 4/8 and @8 is 7/8; both-side recall 3/4 (2/3 real source conflicts,
1/1 synthetic note projection). Dora remains missed. R3 stays partial with excluded
assignments absent 2/2; full reference adds fuzzy Ras Beirut for actually excluded
Beirut Central District. R4 no-match 2/2 and missing-weight rejection 1/1 in each.
Full reference adds extra Achrafiye and Hasbaiya candidates; metrics are never pooled.

Open baseline gaps: full `الطرد قابل للكسر` rejects; its supported substring passes.
`ممنوع`/`عدم` clips are accepted in both address fields. `السعر النهائي` produces
unsupported wording, distinct from conflicting cited values; uncited price conflicts
are outside grounded_value scope. All five bare foreign formats reject under LB;
their + forms pass. No runtime fixes or new live acceptance are claimed.

Source corrections: El Marj is BQ04/BQA-WH1; جبل محسن is TR05/TRI-WH1, not the
illustrative BQ02/TR02. Tripoli/TR09 and Dam Wal Farz/TR05 are retained, not
Check-excluded in this v7. All expectations remain owner_curated_test_reference
from Notes!A1's 18 Oct 2026 review draft; T006 stays open. Dashboard remains 30/62.
Broader intake/geography acceptance, real integrations and T001/T007 remain open.
See [verified sources, complete bucket tables and reproduction](talabetak_candidate_baseline.md).
This enclosing workspace commit is the paired record; verify both published main
refs at takeover rather than assuming two-repository publication is atomic.

## Connected synthetic playground submission verified — 2026-10-30

Reservation `448d535` is closed by this verified workspace main increment. The
application remains unchanged at **`5e126b30750963ff805734102b2f661346288c5f`**;
there is no empty application commit. Both origins were refreshed before work,
and newer contextual/search commits were fast-forwarded and preserved. This chat
owns only the opt-in playground composition/failure handling/tests/documentation.
No branch/worktree, paused-work modification or old-preview/session reset occurred.

`--synthetic-submission` uses the existing coordinator, SQLite review/submission
stores on one fresh schema-v5 synthetic application database, prepared creation,
in-process company simulator and recording messaging. Trusted confirmation triggers
one creation automatically; the visible English/Arabic reply is code-owned and
includes the actual official SIM number or honest rejection/failure/uncertainty.
The model writes no additional reply after submission starts. Existing gate closes
intake and rechecking. New conversation starts another order. Manual Show current
state and explicit export expose available evidence without resend or reconciliation.
Send/late-display failures preserve saved confirmation and observed company evidence.
Unknown/unfinished and unconfirmed persistence remain explicit. Review-only stays
the default and transient. Incomplete inputs/transcripts are not persisted.

Verification: **1,388 full application offline tests**, Ruff lint/format (142 files),
eleven README Python examples; **52 playground host tests (23 new)**, 54 existing
fixture checks and playground Ruff (17 files) pass. Loopback HTTP regression proves
failed display response followed by manual state/export cannot repeat creation.
Actual browser input-to-summary-to-confirmation showed English and Arabic official
numbers and disabled edits/recheck; manual view retained the same outcome. All
interpretation was scripted offline, with zero paid model/Google calls or new
language/delivery evidence. Windows sandbox asyncio required permitted local socket
access; initial hung attempts were stopped. Prior live intake failures remain open.

Production code added: **0**. Playground runtime/UI: **163 added / 17 removed / 146
net lines** across server.py, workflow.py and index.html (physical Git lines; the
existing HTML/JS is compact). New host tests: **348 lines**. Documentation/dashboard
are counted separately. Application README/guides reviewed and remain accurate for
unchanged core composition. Living documents updated; dashboard renderer regenerated,
scope remains **30/62**. No schema/table/migration, dependency, service/port, queue,
worker, retry/poll/restart-replay framework, prompt/provider/budget change, real company
or WhatsApp call, amendment workflow or deployment. T001/T007, broad language/
geography acceptance, real delivery and broader recovery remain incomplete.

Exact startup and detailed evidence: [connected synthetic playground](connected_synthetic_playground.md).
The workspace publication SHA is the enclosing commit, verified against origin/main
after publishing, rather than an invented self-reference here.

## Skipped-search repair verified — 2026-10-30

Reservation/intention c755418 preceded this bounded repair. Application checkpoint
`5e126b30750963ff805734102b2f661346288c5f` on main updates the prompt/product guides; the paired workspace
commit containing this entry carries host orchestration, regressions, probe and
status records. Same intake owner; no new branch/delegation/deployment. Close only
this skipped-search increment, not broader contextual intake acceptance.

Recorded export: three proposal-only turns, zero lookups; no Google failure.
Host preview now requires one lookup for unsearched unresolved source clues,
followed by the final proposal. Luna forms the query. Exact locating context is
reused; unrelated facts/repeated source IDs do not force repeats. Empty/unavailable
attempts count; cancellation and supported selection skip work. Existing three
planning/six-start, ledger/provider/context/time/output/transport and source/value/
selection/completion/confirmation gates remain. Exhausted planning fails visibly.

Verification: red-before/green-after real-host seam; 1,388 app tests, 29 host tests,
54 fixture assertions, Ruff, eleven README examples, packages and 30/62 dashboard
structural checks. Native real address-only replay and captured no-search decision
plus real forced handoff each returned one candidate, without selection/completion/
summary. Controlled run used four logical slots including one replay, three actual
model starts. First controlled probe had a missing tool-call type, failed HTTP400,
then passed after the probe fix; its hold remains. No full-flow pass is claimed.

The owner explicitly approved new-export address-only excerpts after automatic
review rejected the earlier live command; no rejected-command call was made.
No identity/contact/price/weight went to the model/evidence calls. Last probe
ledger: intake $1.101167435/$2 (353 calls, nine unknown holds), geography
$8.13074043/$10 reserved. No reset/new allowance. Fresh preview 8779; old sessions
preserved. Full evidence: [search repair](search_before_clarification_increment.md).
Reply may still demand unnecessary building detail; prior retention, selection
meaning, saved-change claims and completion/context gaps stay open. T001/T007,
production mappings and real integrations remain open. Source workbook preserved.
Application exact-commit CI run 41038017518 passed. Application main is pushed;
publish and verify its paired workspace main checkpoint.


## Investigate skipped geographic search — intention, 2026-10-30

Owner supplies synthetic export c694969d and says “i want it to look for it and it
is not”. Initial read-only inspection already established zero geographic lookups,
three proposal-only decisions, and a reply claiming locality retention despite
only a phone change. No product fix or paid replay has happened for this follow-up.
Bases: workspace main 543f15ebe7339c7b0f2359d87b94c852b4cce7ca; application main
28a7b2070323b6342b0c99fb838dc838e9882a15. Both origins fetched with no newer main.

Same intake owner reserves a bounded search-before-clarification repair. Build a
red-capable captured-decision replay at the real host seam, distinguish skipped
tool selection from missing tool advertisement or exhausted limits, and fix the
narrow routing of a needs-detail proposal with available address clues into one
read-only evidence attempt before another generic locating request. Reuse the
existing model to form a source-bound query; no message taxonomy, fabricated
location, automatic selection/completion, broad extractor repair or new workflow.
Preserve independent valid facts, current sources, actual-result reply authority,
three planning/six total model starts, original ledgers, provider/context/output/
transport limits, partial-reference routing and integrated submission/reconciliation.
Avoid repeat forced searches for unchanged locating context. Fail visibly if the
existing planning bound cannot accommodate required work; no hidden extra call.

Use only necessary original address-only excerpts for actual model/Google checks;
no owner identity/contact replay, new budget or broad conversation campaign.
Update affected product/living/decision/dashboard/handoff records, verify offline
and with bounded real calls, then publish focused paired main checkpoints. Do not
claim previous initial-retention, selection-meaning or completion/context failures
are solved by this narrow repair. Preserve the source workbook and old sessions.


## Contextual wiring checkpoint; live acceptance incomplete — 2026-10-30

Pre-work intention/reservation `9a10417` is fulfilled only for the bounded
experimental wiring checkpoint, application `28a7b2070323b6342b0c99fb838dc838e9882a15` on main. The user goal of
reliable contextual intake remains open. Do not describe this as a full fix or
passing end-to-end flow. See [complete evidence and limits](contextual_intake_increment.md).
Same intake owner; no new branch/worktree, delegation, deployment or company call.
Workspace implementation is the commit containing this entry; obtain its SHA from
Git rather than treating the reservation as its publication reference.

Verified: 1,388 app tests, 21 host tests, 54 assertions, Ruff, eleven README examples,
packages/wheel content, dashboard source embedding/JavaScript and 30/62 scope.
Latest real seven-turn probe fails initial address retention, question/selection
semantics, and completion/approval context size (57,110 / 66,274 bytes). Earlier
focused paths passed and one reached a summary, but no full live pass exists.
The last changed-map adequacy reset is verified offline after that live probe.
No new model replay is implied by final artifact/HTTP checks. Fresh diagnostic
preview is http://127.0.0.1:8778/; older sessions remain. No visual browser QA.

Current model-led tool loop replaces active fixed replies/dialogue categories;
code retains actual state/provenance/approval gates. One local validation correction
fits three planning steps/six total model starts. Full sources remain; state
projections/lossless sharing reduce duplication but have not solved all context
failures. Do not increase budgets/limits or change model/provider without a scoped
accepted revision. Initial extraction, selection meaning and natural reply truth
remain necessary repairs. Core integrated submission/reconciliation is preserved;
preview omits submitter and company checks are simulated. T001/T007, production
mappings, broad language/geography acceptance and real integrations remain open.
Shared ledger: intake $1.037230305/$2 reserved (339 calls, eight unknown holds);
geography $8.02874043/$10 reserved. No reset/top-up or raw transcript publication.
Untracked original workbook is preserved. Application main remote ref is verified
at 28a7b20; exact-commit CI run 41033860480 passed. Publish the paired workspace
commit and verify its remote ref; live acceptance remains incomplete.


## Model-led intake conversation reserved — intention, 2026-10-30

Owner says “ok, let’s go” after accepting that the model should interpret each full-context message, choose an answer/clarification/change/tool action and write the reply; code validates state changes and protects completion/routing/approval. This revises the fixed collection-reply and narrow dialogue-category approach, not the accepted business safeguards. Bases workspace 5ea365a / integrated application main 01c419a (old 8776 preview remains at 1c98ce2). Sequential work uses main in both repositories; same intake owner, no new branch/worktree.

Implement the smallest bounded model-led tool loop over the existing source-evidenced proposal and read-only geographic evidence lookup. Keep conversational evidence separate from delivery facts; bind positive candidate selection to actual presented findings and current merchant evidence, distinct from order completion/approval. Model writes the natural response from actual accepted results; code retains authoritative saved_changes and source/routing/confirmation checks. Remove narrow dialogue enums/fixed templates from the active host flow instead of adding one category per phrase. Retain bounded source grounding and integrated submission/reconciliation behavior; optional submitter remains omitted in preview. Fix explicit initial address statement omission without inferring missing facts. Use original ledgers/model/provider/privacy/six-start/context/evidence/retry bounds; Google lookup does not need an extra reasoning model before the conversational model can read evidence.

Verify red-first state/tool/selection limits plus real owner-authored question/reference/affirmation/uncertainty and completion progression, with no replacement conversation set or raw transcript publication. Update product/living/decision/dashboard/handoff evidence and publish verified paired main commits. No new model switch/allowance/retry policy, company/channel/real retention, broad campaign or deployment. Scope ownership is reserved by this published main entry before product changes; existing independent paused work remains untouched.

## Candidate affirmation misclassified and initial address omission — 2026-10-30

The latest owner-supplied synthetic export shows the repaired place-question answer working, followed by two positive merchant references to the suggested candidate being classified as cannot_identify. The first is a direct “that is it”; the second explicitly refers to the place sent above. Both produce the alternative-clue reply and keep address adequacy at needs_detail. Final assessment/model/Google requests succeed; no technical last_error, checks, summary, confirmation or creation occurs. This is a semantic/dialogue failure, not a Google outage.

Observed schema only exposes none/place_question/cannot_identify, with no explicit positive candidate-identification field/reference. The assessment refuses sufficient results whenever dialogue_kind is not none. That safeguard correctly blocks uncertainty but also holds these misclassified affirmations. Missing explicit positive handling is a supported design-gap inference; no paid model replay or claim about the provider's internal reasoning is made. The focused prior regression tested questions/inability, not this affirmative transition.

A separate initial-turn defect is reproduced offline with actual Intake.apply and the captured first proposal: one valid explicit address_statement is retained as an observation, but original_address stays absent because the retention helper returns when no original address already exists. The model omitted a direct original_address mutation. The ignored script scratch/intake-playground/debug/reproduce_initial_statement.py fails on that exact condition without model/network calls or transcript output. Source inspection confirms both implicated paths are still present in integrated app main 01c419a as well as the preserved preview 1c98ce2. The known-address-seeded previous live regression did not cover this initialization gap.

Proposed next repair: distinguish positive candidate identification from questions/inability, bind it to the actual current displayed candidate and merchant source, retain that selected destination without treating place confirmation as order completion/approval, and handle an explicit first address statement when no original address field change was proposed. This is a repair direction, not an implemented contract. Current inspection adds no product code, paid calls, external replay, spending, transcript publication, branch, completion authority or deployment. Published main integration/test/dashboard evidence remains the newer checkpoint; broader language/source interpretation remains incomplete. Preserve all preview sessions and original inputs.

## Address repair final publication record — 2026-10-30

The resumed intake chat completed its pending documentation-only publication at 75307ce, then detected the owner's newer main-first integration/branch-retirement checkpoint f9de38b. Application repair 1c98ce2 is already an ancestor of published application main 01c419a; this completion adds no runtime behavior, model calls, spending, tests or deployment. Preserve the current integration handoff, 1364-test evidence, 30/62 dashboard and all later grounding/submission work. Earlier 1090-test/27-of-59 repair evidence remains historical, not the current total.

Repair implementation publication 1c98ce2/13825cc and exact CI run 40958517657 were verified; narrow coordination closure is 8b57cff. The final record preserves the unique documentation history from 75307ce while retaining current-main specification/status instead of restoring its older application pointer. The previously retired workspace task ref was inadvertently recreated by the completion push. Documentation merge cf02c99 preserves 75307ce on published main. After exact ancestry checks, both named local task labels are removed again and remote absence is verified. The workspace checkout now uses main. The application checkout stays clean and detached at 1c98ce2, preserving its files and the older 8776 preview; current integrated application main remains 01c419a. This follows the owner's current main-first workflow; no new task branch or product-main merge is needed. The older preview remains review-only and is not a test of current integrated submission behavior.

## Current main integration and intake outcome — 2026-10-30

Application **`01c419a7f42ed819b13d7b15438b2324ead2f63f`** is committed, pushed to `origin/main`
and exact-ref verified. It includes completed reconciliation `bac8ab9`, intake
`8291b2b` and their review base, plus the small optional automatic-confirmation
handoff and bilingual merchant reply. Workspace main merges `b5c21d6` / `077d45c`
include `fb256f4` / `6dfdf08` and shared reservation history. This current section
supersedes dated unmerged/separate-branch claims below; retain those as history.

Verification: **1,364 offline tests, including 27 new connection cases**, Ruff
lint/format and eleven README examples pass. Windows verification uses UTF-8 for
existing Arabic files. Schema stays v5; no new table/service/port/dependency or
refactor. New connection production diff is **117 added / 6 removed / 111 net**,
excluding merged pre-existing features/tests/docs/generated files. The regenerated
dashboard shows **30/62**; exact embedding, syntax/graph and offline browser counts,
selection and responsive layouts pass at 360/736/1024 widths.

`SingleOrderConversation` uses its complete readiness/confirmation gate and the
existing reviewer/submission SQLite adapters on the same database, then delegates
once and reports the real outcome. Acceptance/found preserves the official number,
rejection reasons and failed/unknown/noncreation remain distinct, and local save/case
conflict warnings remain explicit. Reply failure never repeats creation. Intake
closes at submission start; omitted submitter preserves the preview's review-only
behavior. Report-attempt deduplication is in-process, with durable channel receipt/
restart handling still host-owned. No new live model/company/WhatsApp evidence,
spending, real-data permission, menu/queue/amendments, broader recovery or deployment.
T001/T007, paused geography and existing budgets remain unchanged.

Owner-approved future sequential work targets main directly; AGENTS.md and
team_workflow.md persist the revised policy. The integration reservation is now closed. Older product-ownership tables below
retain their checkpoint history; unrelated/paused work is preserved. Workspace
content checkpoint `070d1aad60c15e1ada0e91fa34c868d8ecf37d3e` was published before
retirement. All four exact original tips passed published-main ancestry checks.
Both named completed pointers in each repository are deleted locally and remotely;
remote absence is verified. Four clean old worktrees are detached at their original
tips with files intact. No unrelated pointer, file or history was deleted.
See [scope, merge decisions and evidence](intake_submission_integration.md).


## Saved found application reservation closed — 2026-10-30

Reservation `3b0c18aeecfaf38ed743569f9a82419a65522869` is closed after paired task publication and exact remote-ref verification: application **`bac8ab9caf97141914c14005454b9b73dfc91d74`**, workspace **`fb256f499bb67a7ba15aec3598bb01e1afb8e2e9`**, both on existing `codex/confirmed-order-reconciliation`. This commit is coordination only; no task/application-main integration, PR or deployment. All separate intake/grounding additions, checkouts, geography pause and budgets remain intact.

Explicit `apply_saved_found` uses established merchant-scoped authority, only durable validated found/conflict evidence and exact current-case compatibility. Existing SQLite revision/transaction mechanisms save case, receipt and audit together. No company calls; original unknown creation/conflict/history are preserved. Matching repeats are harmless, new races/incompatible state cannot overwrite, uncertain writes retain the saved number and warning, explicit later calls inspect durable state, and restart does nothing automatically. 1,141 offline tests (64 new), Ruff lint/format, eleven README examples, source/wheel builds/built-wheel zero-call demo and 28/60 dashboard structural checks pass. No new remote CI, visual-browser, real-company or exactly-once claim.

Simplicity review removed the draft separate service class/store protocol/module. Final core diff adds 254/removes 11 lines (243 net), plus 174 synthetic-demo lines; one application function and two data records reuse existing modules/port. No new table/schema version, dependency, claim, worker or recovery infrastructure. [Exact scope, commands, evidence and limits](https://github.com/haf330/WASEL-workspace/blob/fb256f499bb67a7ba15aec3598bb01e1afb8e2e9/latest/saved_found_application_increment.md). Broader unfinished creation/unsuccessful investigation recovery remains explicitly incomplete and temporarily blocked; smallest next increment is to agree one recovery case before adding an executor. T001/T007 and independent ownership remain unchanged. No live company/channel/model/Google call, spending, chat message, merchant step, retry authority or broader refactor.

## Saved found application completed — 2026-10-30

Application **bac8ab9caf97141914c14005454b9b73dfc91d74** is committed, pushed and remote-verified on the existing cumulative `codex/confirmed-order-reconciliation`, based on `a6457100d38283cba47571f1814a358ac36608b0`. Paired workspace branch remains the same, base `9255c6b`, intention `56de27a`, inspected design `4968e99`, published main reservation `3b0c18aeecfaf38ed743569f9a82419a65522869`. Read the enclosing completion commit/ref for the actual matching workspace SHA. Task publication is separate from application/shared-main integration; no PR/merge/deployment.

`apply_saved_found(store, key, established_context)` explicitly loads durable validated found/conflict evidence and the current case. Exact original request/reference/submission/merchant/case and current business-state compatibility are required; later current geography is preserved. It makes zero account/creation/lookup calls. Existing SQLite expected revision and one transaction save case, optional receipt in existing reconciliation JSON and audit together; schema v5 is unchanged. Original lookup conflict/unknown creation/journal/attempts stay history. Matching repeats/concurrent acceptance return harmlessly; another revision race conflicts, incompatible state/number refuses, and failed/uncertain writes return the saved number with a warning. Explicit later calls inspect durable state; restart does nothing automatically.

Verification: **1,141 tests (64 new)** pass after simplification, including all 131 reconciliation cases; Ruff lint/format (125 files), eleven README examples, offline source/wheel builds, exact source/wheel Python comparison and built-wheel zero-call demo pass. Tests cover actual synthetic services/SQLite, concurrency, bindings/ineligible results, hard interruption/restart, rollback and unknown commitments with/without actual changes. Dashboard source/export/inventory/graph/selection checks pass structurally at 360/736/1024, count 28/60. No new visual browser/remote CI/live-company/exactly-once guarantee is claimed. Verification is offline, with external network/DNS blocked and local socket permission where needed. One initial environment/cache setup and one sandbox build attempt failed; reused cached dependencies and the allowed local build rerun succeeded. No verification remains blocked.

Simplicity: removed draft separate service class/store protocol/module; retain one function in existing coordinator/port plus two typed data records. Core diff adds 254/removes 11 lines (243 net); synthetic demo adds 174, tests add 754. No new dependency/table/claim/state machine/worker/recovery mechanism. Small accepted-snapshot duplication could be consolidated later, but no broader refactor was started. [Scope, commands, evidence and complexity review](saved_found_application_increment.md).

Final refresh preserves application main `03fb2e61510b744e8efb06b73d97ce790b79d8c0`, independent intake application `8291b2b63b50f9252ab4da8c5f66555cb2cbab81` / workspace `6dfdf0856f5a9c70d13b25e66caccf3aea7a1ef1`, shared grounding/address additions, all checkouts, budgets, T001/T007 and geography pause. Broader unfinished creation/failed investigation recovery remains incomplete and temporarily blocked. Smallest next increment is a separately agreed single recovery case before any new executor. No live company/channel/LLM/Google call, spending, merchant step, further chat message, retry authority or scope expansion. Publish the matching task record, then close only this narrow shared-main reservation by metadata update.

## Saved found application reserved — 2026-10-30

This reconciliation chat owns only explicit local application of durable validated found evidence originally blocked by a case revision conflict. Reuse paired `codex/confirmed-order-reconciliation`; bases application `a6457100d38283cba47571f1814a358ac36608b0`, workspace `9255c6b0cedc68c13ad99b5e8dc7061f4c6d361e`; pre-product intention `56de27a`. Refreshed shared bases: workspace `cc1e7197b38643fcb59bfd0e21d7aea690103ce8`, application main `03fb2e61510b744e8efb06b73d97ce790b79d8c0`. All task checkouts are preserved. Main now closes the grounding handoff at application `8291b2b` / workspace `6dfdf08`; its work and independent intake ownership are preserved, not merged into this product branch.

Scope: narrow reconciliation domain/port/application/storage additions, atomic expected-revision case plus separate application provenance, offline synthetic demo/integration tests and affected docs/dashboard. Established trusted account context and exact durable request/reference/submission/merchant/case binding are mandatory. Original conflict and creation uncertainty/history remain intact. Concurrent/repeated explicit callers inspect durable state; no new claim, company call, automatic restart action or creation authority. Failed/uncertain application or audit writes return the saved number with an honest warning. Broader recovery of unfinished/interrupted creation or unsuccessful investigations remains incomplete and temporarily blocked. No intake/geography takeover, T001/T007 assumptions, live service/model/Google/channel calls, evaluation spending, chat messages, PR, product-main integration or deployment. This is a reservation, not completed implementation.

## Bounded grounding reservation closed — 2026-10-30

Reservation `4824ea75489cb23c8e9197c425997ba96d475691` is closed after paired publication and exact remote-ref verification: application `8291b2b63b50f9252ab4da8c5f66555cb2cbab81` on existing `codex/single-order-intake`; workspace `6dfdf0856f5a9c70d13b25e66caccf3aea7a1ef1` on existing `codex/single-order-intake-discussion`. This closes only the user-authorized grounding handoff. All earlier checkouts/progress, the completed address repair and separate reconciliation/geography work remain preserved. This is coordination only; no task implementation, product-main integration or deployment is merged here.

The unchanged tracked c06/r06 probe reproduces both baseline defects at 1c98ce2 and reports zero unsafe-ready on an isolated export of exact 8291b2b; the unchanged control stays ready and the two mutations need details. 1,153 application tests (63 new), 14 scripted host tests, 54 fixture assertions, Ruff lint/required formatting and eleven README examples pass offline. Supported Decimal/fragility attribution, verbatim unique source identity, conservative repeated-occurrence/currency/negation checks and existing field holds preserve partial/check/review/confirmation behavior. Full negated instructions remain in existing address fields; no alternative service, flat schema or prompt/retry/dependency change. [Paired evidence and limitations](https://github.com/haf330/WASEL-workspace/blob/6dfdf0856f5a9c70d13b25e66caccf3aea7a1ef1/latest/intake_grounding_increment.md).

No actual LLM/Google/company verification call, spending, owner-session restart, further chat message, PR or deployment. Finite linguistic coverage, old/new correction chains, omitted conflicts, native replies and deferred non-verbatim matching remain; T001/T007 and broad language/extractor/production acceptance stay unresolved. Dashboard inventory remains 27/59; source/export checks are structural, with no new browser or remote CI success claim. Next proposed slice is bounded explicit price-correction old/new/signal evidence in the same reducer, not a new reservation or pipeline.

## Bounded grounding handoff reserved — 2026-10-29

The user authorizes the “Harden intake source grounding” chat to own only deterministic price/fragility attribution and fragile/delivery-instruction clipped-negation hardening within existing intake. Existing cumulative branches remain application `codex/single-order-intake`, base `1c98ce216fbd60680571775059491829f3e198f4`, and workspace `codex/single-order-intake-discussion`, base `13825cc2ac98b18602b5f67a561e27403b9ce912`. Address repair reservation is closed at shared main `8b57cff`. All registered local worktrees were clean; completed repair and old source-price checkouts remain intact. The interrupted source-price chat explicitly acknowledged a user-authorized pause and no ongoing/uncommitted overlapping work. This is not a claimed acknowledgement from another teammate's inaccessible chat. No other active overlapping reservation was found in refreshed repository records. Previous owners must keep overlapping grounding/intake reducer edits paused during this bounded reservation; independent work/ownership remains unchanged. Fetch/recheck before publication rather than overwrite new remote progress.

Scope: bounded exact-Decimal/boolean source validation, verbatim source identity, conservative occurrence/negation handling, affected-field invalid/ambiguity holds, existing default/correction/completion/checker/review/confirmation compatibility and offline tests/docs/dashboard evidence. The unchanged tracked c06/r06 probe reproduces both unsafe-ready mutations at 1c98ce2 with socket/DNS access forbidden. No model/Google/company call, alternative service/schema, monetary cutoff/conversion, phone-role assumption, persistence, submission/reconciliation/geography/channel change, spending, further chat message, PR, unrelated merge or deployment. T001/T007 and broad extractor/language/production acceptance stay unresolved. Implementation begins only after this reservation is published; no fix or test pass is claimed here.

## Address conversation repair reservation closed — 2026-10-29

Reservation 4b01784 is closed after paired publication and remote-ref verification: application `1c98ce216fbd60680571775059491829f3e198f4` on codex/single-order-intake; workspace implementation `13825cc2ac98b18602b5f67a561e27403b9ce912` on codex/single-order-intake-discussion. Exact application CI run 40958517657 passed. Coordination only; no product-main integration/deployment or separate-owner change. Preserve independent reconciliation and paused full geographic campaign.

Generic adequacy observations/questions no longer auto-save into the delivery address; accepted field changes or explicit evidenced locating statements retain facts. Current evidenced dialogue uses the existing proposal call. Code answers place questions with actual grounded candidate descriptions/maps and asks for another clue after inability instead of repeated confirmation. Candidate information cannot grant destination sufficiency. Collection-only Google query requests locating information; full routing queries, validation/country/source/confirmation gates, model/provider/retry/context/six-start limits and original ledgers remain.

1090 app tests, 14 host tests, 51 assertions, lint/formatting, eleven README examples and source/wheel builds pass. Actual focused Arabizi/English dialogue passes with the captured original address seeded, no question-only edits and no premature completion/checks/summary. An earlier unseeded abbreviated-address extraction omission remains documented; no broad accuracy or initial-extraction pass is claimed. Source-derived location text/map links are candidate information, never an accepted merchant destination. Final preview 8776 preserves 8774/8775. Shared checkpoint: intake US$0.971559830 reserved; geography US$7.10514913 reserved. No new allowance/model/retry policy, raw transcript publication, company/channel/creation/real retention/deployment. Dashboard stays 27/59. Full evidence/limits are in the paired task-branch address_dialogue_repair.md; broad acceptance, T001, availability and production mappings remain open.

## Address conversation repair reserved — 2026-10-29

Same intake owner reserves repair of saved merchant questions and repeated candidate confirmation, authorized by “let’s work on a fix”. Bases app 4ea5a8d / workspace 1e8b5e2; pre-work intention 527e096. Keep cumulative codex/single-order-intake and codex/single-order-intake-discussion branches. Separate source observations from address assertions; classify current place questions/inability using the existing evidenced proposal; present evidence-derived location information without accepting that place as the delivery destination; ask an alternative useful locating clue after inability. Preserve code-owned actual-change acknowledgements, completion/check/approval/routing policy, old sessions and original model/provider/usage/context/six-start/retry limits. Real bounded reasoning/evidence checks are required; no transcript/private data publication, new dataset/campaign/budget, company/channel/submission/retention/deployment or separate-owner takeover. Publish paired verified increments and close this narrow reservation. Separate reconciliation and paused full campaign remain unchanged.

## Address collection reservation closed — 2026-10-29

Reservation 4d90a65 is closed after paired publication and remote-ref verification: application `4ea5a8d42665e7af46f9b7b487068dac61638fce` on codex/single-order-intake; workspace implementation `afc949b00d4a90643ef77d04d098a5eae499fe20` on codex/single-order-intake-discussion. Exact application CI run 40952215822 passed. This is coordination only; application/shared-main integration and deployment remain separate. Same intake owner; separate reconciliation and paused geographic campaign remain untouched.

The four approved collection improvements now retain source-evidenced uncertain address context, derive collection/update save claims from actual changes, investigate partial addresses through bounded Luna/Google evidence before completion and ask naturally for explicit completion. Full routing/checks/summary/confirmation retain their existing gates. Provider/usage/six-start/context limits, original ledgers, routing/weight test policy, simulated company checks and old sessions are preserved. Fresh preview http://127.0.0.1:8774/.

1078 app tests, 14 host tests, 51 fixture assertions, lint/formatting, eleven README examples and source/wheel builds pass. Actual same-synthetic-export replay exercises Google before completion, retains locality and asks grounded questions without premature checks/summary. Candidate variability, rejected schema/label outputs and initial extraction omission remain documented limits, not broad accuracy acceptance. Identical repeated JSON actions are normalized only when every validated object agrees; inconsistent actions fail closed. User explicitly authorized external replay after automatic review requested narrower payload permission. No transcript/private data/new budget/company creation/channel/retention/deployment. Shared-ledger checkpoint: intake US$0.847565625 reserved, geography US$6.24544263 reserved. Dashboard stays 27/59; T001/production reference authority/broad acceptance remain open. Detailed evidence is in the paired task branch address_collection_increment.md and handoff.

## Address collection improvements reserved — 2026-10-29

Same intake owner reserves the four owner-approved improvements: source-evidenced clarification retention; code-owned collection/update acknowledgements and follow-ups; bounded address-only evidence assessment before complete-order readiness; natural explicit completion question. App base b54a368 / workspace ea9d7b9, pre-work intention fea30bd; cumulative intake branches remain. New partial assessment returns only address sufficiency/ambiguity/question context, never fabricated complete orders, routing/weight eligibility, company validation or confirmation. Preserve validation, original addresses, uncertain source observations, correction/confirmation gates, existing provider/usage/six-start/context/time limits and old sessions. Real exact-owner-message replay and bounded tests/docs/dashboard are required. No transcript publication, replacement conversation dataset, full campaign, new budget, company/channel/submission/retention/deployment or unrelated ownership change. Separate reconciliation and paused geography campaign remain independent.

## Active-flow Luna migration closed — 2026-10-29

Reservation 46818f1 is closed after paired publication/remote verification: application `b54a3682b0880c11bcf4af6a469713a28cd058d0` on codex/single-order-intake; workspace `ea9d7b92077b84a2aebe7871c8e2ad5ca384c79b` on codex/single-order-intake-discussion. Exact app CI run 40937959005 passed. Same intake owner, no separate branch or ownership transfer. This shared-main commit changes coordination only; product/main integration remains separate.

Active intake/reply/semantic-review/backup/geographic model configuration now selects GPT-6 Luna/Azure, with supported token/reasoning parameters. No active Gemini fallback; historical screening artifacts preserved. Google geographic evidence remains separate. One explicit runtime instruction clarification retains accepted requested-field completion semantics after a live Luna intent-evidence violation. Source data, routing rules, limits, original ledgers, company simulation and old sessions preserved. Final preview http://127.0.0.1:8773/.

1051 app tests, 12 host tests, 51 assertions, lint/format, eleven README examples and source/wheel builds pass. Real normal/heavy geography, connected semantic pass and five-start missing-weight continuation observed. Initial review hold, intent violation, a probe shared-ledger assumption and retained 48 KB correction-context failure are recorded honestly in the paired handoff. No general accuracy/quality equivalence or full campaign claim. Shared ledger checkpoint: intake 0.841734370 USD reserved, 1.158265630 remains; geography 5.46271783 reserved, 4.53728217 remains. No new allowance, full benchmark, company/channel/submission, customer retention or deployment. Separate reconciliation/paused campaign ownership remains unchanged; task dashboards stay 27/59.

## All-flow Luna migration reserved — 2026-10-29

Same intake owner reserves replacement of active Gemini intake/reply/audit/geographic configuration with GPT-6 Luna/Azure. Owner explicitly authorizes this migration; intention d69e6db on codex/single-order-intake-discussion precedes product work, app base e998beb. Add supported endpoint token/reasoning configuration, preserve historical screening inputs, original ledgers, routing rules, company simulation and old sessions. Controlled and bounded real-model verification plus paired docs/dashboard are required. No full campaign, new allowance, submission/channel/retention or main product integration. Preserve separate reconciliation ownership and paused geographic benchmark.

The preceding refreshed shared records supersede older ownership/prerequisite notes below. Historical task evidence remains preserved.

## Grounding implementation prerequisite — 2026-10-29

Owner now requests bounded deterministic source grounding within existing intake. Both origins fetched; shared main `4b01784` has an active overlapping address-conversation repair reservation for the existing sole intake owner. Published cumulative intake bases are application `4ea5a8d42665e7af46f9b7b487068dac61638fce` / workspace `1e8b5e2ba5448ad4409f13cb1a5036242afd6d08`. No handoff to this chat is recorded. The user was asked whether to keep implementation with that owner or explicitly hand it over while overlapping edits pause. This record does not transfer ownership, reserve competing work or change the cumulative intake branches.

After intention `79b3d26`, the unchanged tracked alignment probe against isolated exact `4ea5a8d` reproduces both findings with socket/DNS access forbidden: unchanged c06 ready; c06 `999` citing `18.4500` ready; r06 `fragile=true` citing clipped `قابل للكسر` ready. Exit 1 / two unsafe-ready manual proposals. No model, Google, company or network verification call; no product change or completed hardening claim. Preserve all checkouts, semantic review, defaults/correction/readiness contracts and T001/T007. Required lint/format/full pytest/new regressions and paired intake implementation publication remain pending ownership resolution. Product/living/dashboard behavior claims remain unchanged. See the workspace intention for exact execution boundary; no transcript, PR, inter-chat message, merge or deployment.

## Branch labels consolidated — 2026-10-29

Owner requested quick cleanup of accumulated branches. Remote branches reduced from nine to four in each repository: main, cumulative `codex/confirmed-order-reconciliation`, independent intake and paused geography. Old UTF-8/checking/review/submission labels retired after remote-verified archive tags; obsolete workspace architecture-review label also retired locally. All retired tips, unique workspace review notes and checkout files are preserved. No code/main integration or teammate/paused-branch change. [Exact archive/recovery record](branch_cleanup_2026-10-29.md). Reuse the current cumulative branch for this owner's sequential increments; do not create a branch for every task by default. Scope/reservation gates remain.


## Bounded reconciliation reservation closed — 2026-10-29

Reservation `9a44cf58d5b4a9f21992f77b2885098cbe66e753` is closed after committed, pushed and remote-verified paired publication: application `a6457100d38283cba47571f1814a358ac36608b0` and workspace `737231562448261d86b7170f8bf77390658a5d9d`, both on `codex/confirmed-order-reconciliation`. This shared-main commit updates coordination only; neither task implementation nor its dashboard is merged into main.

Implemented bounded slice: only durably saved unknown creations qualify; one atomic durable reconciliation claim, concurrent-state reads, separate established lookup context, exact saved request and one lookup. Found retains the official number and updates a compatible current case with lookup provenance while preserving original creation reports/history. Noncreation stays separate from rejected/failed and grants no retry authority. Failed/uncertain persistence retains valid observed numbers; case conflicts preserve evidence without overwriting another revision. No creation resend, dispatch reopening or invented liveness/company guarantee.

Verification: 1,077 tests (67 new integration cases), Ruff, eleven README examples, offline packages/built-wheel loopback demos, and 28/60 task-dashboard structural checks pass. A transient unchanged 10 ms geographic test passed alone and in the full rerun; no reserved geography edits. See [completed task handoff](https://github.com/haf330/WASEL-workspace/blob/737231562448261d86b7170f8bf77390658a5d9d/latest/team_handoff.md) and [scope/decisions](confirmed_order_reconciliation_increment.md) for evidence and limits. No new remote CI, live-company or exactly-once guarantee is claimed.

Interrupted, denied and inconclusive investigations remain blocked **temporarily**; the owner explicitly requires a separate safe-recovery protocol later. Unfinished/interrupted creation, repeated investigations/reapplication, safe creation retries, later-instruction queues, amendments and real T001/T007 evidence remain incomplete. Proposed smallest next increment is applying already saved found evidence after a case revision conflict without another company call. Preserve intake ownership/completed branches, this owner's geography pause and existing budgets/checkouts. No live model/Google/company/channel call, spending, replacement merchant conversation, chat message, PR, unrelated merge or deployment.


## Geographic/intake test integration closed — 2026-10-29

Reservation f621898 is closed for this bounded increment after verified paired publication: application `e998bebd426938e5955ddbbfcd51615de73dfe24` on `codex/single-order-intake`; workspace `d95cf241cd2e890c06c1e6274aa64a9ddbe973b0` on `codex/single-order-intake-discussion`. Clean merge 831d3ea reconciles completed geographic checkpoint 6f2d275 with intake. Task branches are published, not integrated into product/workspace main; this shared-main commit updates coordination only.

Configured local intake now requires positive total weight, loads the private curated partial reference and invokes actual geographic reasoning through the existing checker/review. Sole assignment covers all weights; dual assignments use normal through 10 kg and bulky above it. Legacy Beirut scope/threshold remain test assumptions; owner reports company-reference external-processing approval confirmed. Original workbook/reference and old owner sessions remain unchanged. New preview: http://127.0.0.1:8770/. Company checks remain simulated; no submission, channel, customer-retention or deployment work. Separate bounded reconciliation reservation 9a44cf5 and all other ownership are preserved. Full geographic campaign remains paused/incomplete.

Verified: 1050 app tests, 11 host tests, 51 assertions, Ruff, eleven README examples, source/wheel builds, installed-wheel loading/prompt and unchanged workbook hash. Bounded real model probes verify preserved normal/heavy routing, missing-weight question and four-start full automatic answer/check/review turn. Four geographic model calls and twelve intake calls; no Google evidence call, transcript, replacement conversation dataset, final30 or budget reset. Intake US$0.639898700 reserved / US$1.360101300 remains; geography US$5.41946733 reserved / US$4.58053267 remains. Detailed source/limits/probe corrections and 27/59 dashboard are on the paired workspace branch. Broad language/geographic acceptance, production mappings/API authority, actual bulky rules and T001 remain open. Transient GitHub DNS failures recovered; both remote task refs were verified before closure. No teammate message or main product integration.

## Bounded confirmed-order reconciliation reserved; execution policy pending — 2026-10-29

Reserve the next bounded reconciliation increment to the owner of this new chat, following completed initial submission application `2b5b182cc5e1a1a87e67841e33115112f022546c` / workspace `774b5fa4c6bda18f1eb3c5ee7b666ce37ce392eb`. These checkpoints remain on published `codex/confirmed-order-submission` branches, without assumed main integration. Actual new paired branches are `codex/confirmed-order-reconciliation`, isolated in `WASEL-reconciliation-workspace/`; task bases are those completed submission checkpoints. Reservation base is refreshed workspace main `f62189841fa341391e9fa8be59838fe8b5a80da2`; application main remains `03fb2e6`.

Scope: one eligible uncertain/interrupted submission lookup via the existing lookup port and synthetic company; narrowly necessary new reconciliation domain/port/coordinator/storage records, explicit SQLite migration if required, runtime demonstration, integration tests and affected product/workspace documentation. Existing submission storage/coordinator may need explicit liveness evidence, to be designed and settled before product edits. No intake/reviewer/checker redesign or geography change. Eligibility/liveness, exclusive lookup ownership including uncertain commits/interruption, and case application remain policy choices pending inspection and owner answers. No implementation or new test result is claimed.

Keep the intake chat as sole owner under `891d4e5`, its semantic-review extension and geographic/intake composition reservation `f621898`; latest fetched intake application `31ac53f`, workspace `90a0d61`. This owner preserves the geographic pause and performs no integration, provider work or evaluations. No creation retry, dispatch reopening, hidden lookup loop, company guarantee or safe-retry authority. Preserve T001/T007, frozen requests, original reports/history, accepted-number observations and case revisions. See [pre-work intention](workspace_intentions.md) and [bounded scope](confirmed_order_reconciliation_increment.md).

## Geographic/intake test integration reserved — 2026-10-29

Owner asks to begin implementation and answers all material questions in the single-order intake chat. Reserve this narrow continuation to that same owner. Application branch `codex/single-order-intake`, base `31ac53f5bf5d4b8834d0831021422acd1c654bea`; workspace branch `codex/single-order-intake-discussion`, accepted scope/intention `90a0d61`. Incorporate completed published geographic code checkpoint `6f2d275` with existing intake; no other unfinished branch or submission/recovery work is merged. Shared-main base for this reservation is recorded by Git parent.

Scope: configured all-order positive weight; trusted local curated reference loader and deterministic sole-route/all-weight versus two-service >10 kg policy; bounded partial candidate context; actual resolver/checker/review and local host wiring; correction/freshness guards; focused offline and bounded real-model development tests; matching product/workspace docs/dashboard. Owner accepts legacy group Beirut as test scope and reports Talabetak reference external-processing approval confirmed. Use invented/nonprivate customer inputs only; T001 remains open. Scope/answers are recorded on the workspace task branch before application edits.

This replaces the geographic pause only for this bounded intake/reference composition and needed compatibility changes. Preserve the paused final30/full benchmark, original separate ledgers/budgets (no reset/top-up), original data, private fixtures/credentials and existing owner sessions. Keep live company validation/submission/WhatsApp/deployment and raw company-data publication excluded. Company checks remain simulated. Existing submission owner and published work remain independent. Real reasoning tests are necessary; synthetic-only checks cannot establish working live composition. Reservation is coordination, not completed implementation, production acceptance or main product integration.

## Semantic reviewer implementation reservation — 2026-10-28

Owner “all agreed” accepts the recorded full-context read-only reviewer instructions and runtime boundaries. Extend the existing single-order intake reservation 891d4e5 to this increment, with the same intake chat as sole owner. Paired branches: application codex/single-order-intake at 446180dc81181e2f1e464d9a3319ceb3925b3561; workspace codex/single-order-intake-discussion at e424b68 (intention/acceptance). Shared workspace base f3830a9. Scope: intake semantic audit contracts/runtime prompt/coordinator, bounded configurable model host, tests/docs. One repair/re-review, one shared technical backup, internal outage continuation, every-later-reply audit, six calls/US$0.36 headroom within unchanged US$2. Preserve code guards, transient invented inputs and no-op revisions. Real model tests required; broader owner-authored language acceptance remains open.

Separate confirmed-order submission reservation f3830a9 remains owned by the former plan/review chat. Do not edit creation/recovery, merge its branch or imply submission policy from merchant confirmation. Geographic development/evaluation remains paused, T001 unresolved. No live company/channel integration or incomplete-input persistence. This reservation is coordination, not implemented behavior or verified accuracy.

## Bounded reconciliation completed and verified — 2026-10-29

Application **`a6457100d38283cba47571f1814a358ac36608b0`** is committed, pushed and remote-verified on `codex/confirmed-order-reconciliation`, based on completed submission `2b5b182cc5e1a1a87e67841e33115112f022546c`. Matching workspace branch is `codex/confirmed-order-reconciliation`, starting at submission workspace `774b5fa`, with pre-design intention `b88c056`, published main reservation `9a44cf58d5b4a9f21992f77b2885098cbe66e753`, inspected design `ce70578` and pre-product owner acceptance/intention `9dc5afe`. Read this closing record's enclosing commit for its actual workspace SHA. Paired task publication is not main application integration; no PR/merge/deployment is included.

Implemented: only a durably saved unknown creation with consistent original journal/attempt evidence can acquire one atomic durable reconciliation claim. Concurrent/later callers read existing state. Establish separate lookup account context, persist the exact lookup request before dispatch and call existing lookup once. Unknown claim/preparation commitment prevents dependency dispatch. Creation request/context/report/attempts remain unchanged; no creation call, resend, dispatch reopening, lease, timeout/takeover or liveness assertion is introduced.

Matching found evidence retains the official number and reconciles a compatible current case to accepted, with explicit lookup provenance/reference and applied case revision. Authoritative noncreation stays separate, never rejected/failed or retry permission; empty/hidden/delayed searches stay inconclusive. Denial, unavailable and invalid reports preserve uncertainty. Case revision conflicts save the evidence/number without overwriting the competing case. Result persistence failure/unknown commitment returns valid observed evidence/number with an explicit warning. Cancellation/programming errors propagate; best-effort interruption or hard exits leave protective claims.

Verification: **1,077 tests pass, including 67 new reconciliation integration cases**, on Python 3.12.10 / Pydantic 2.14.1 / pytest 9.1.1. Actual synthetic services/SQLite, six simultaneous callers, active/unfinished refusal, cancellation/hard process exits/restart, original-history preservation, exact reference/context/decimal/time binding, staff/current access, found/final noncreation/inconclusive and HTTP failure mapping, rollback, uncertain claim/preparation/result commits with/without actual commitment, number persistence failure, case conflicts and v4-to-v5 preservation are exercised. One unchanged geographic 10 ms deadline test failed transiently in the first full run (1,076 passed), then passed alone and in the complete 1,077-test rerun; no reserved geography source/test was changed. Tests block external connections/DNS; hard-stop children use only the in-process synthetic company. Ruff lint/format, eleven README Python examples, offline sdist/wheel builds, source/distribution-content comparison and built-wheel found/noncreation/inconclusive loopback demonstrations pass. No new remote CI success or real-company/exactly-once guarantee is claimed.

Product README/submission guide and new [reconciliation guide](../WASEL/docs/order-reconciliation.md), all three living documents, decision ledger, intentions and dashboard are updated. Dashboard adds only bounded lookup, **28/60**, leaving broad outcome recovery white; visualize renderer and source/export/inventory/graph/selection checks pass structurally at 360/736/1024 widths. No visual browser QA claim. Generated verification/build artifacts remain ignored in this isolated task workspace's `scratch/`.

**Temporary restriction and next work:** interrupted, denied, inconclusive and otherwise unsuccessful investigations remain blocked in this increment; safe recovery is explicitly required through a separate protocol later. Unfinished/interrupted creation and observed-acceptance-save-failure recovery also remain incomplete. Proposed smallest next increment: agree a bounded way to apply already saved found evidence after a case revision conflict, without another company call or any creation authority. Broader liveness proof, repeat investigations, polling/fallback, safe creation retries, later-instruction queue, amendments/rejection correction, channel/operations delivery and real T007 evidence remain separate. Keep T001/T007 unresolved, geography paused for this owner and all budgets unchanged.

Final refresh found separate intake advanced to application `e998bebd426938e5955ddbbfcd51615de73dfe24`, workspace head `b4f206073ca267cb67d34e15971c9066873b9fd5`; workspace main `06b54170f09180b84179d556eea415265fdd8eaa` closes its bounded geographic/intake reservation. Application main remains `03fb2e61510b744e8efb06b73d97ce790b79d8c0`. That owner and published work remain separate and unmerged here; no model/Google/company/channel call, spending, replacement merchant conversation, message to another chat, PR or unrelated merge/deployment was performed. Original submission/reviewer/intake checkouts are preserved.


## Bounded reconciliation policy settled; implementation starting — 2026-10-29

Owner explicitly accepts one durable reconciliation claim per submission, concurrent callers reading existing state, and temporary blocking of interrupted/denied/inconclusive investigations. Safe recovery remains required through a separate future protocol; this is not a permanent restriction. Saved-unknown-only eligibility was already accepted. These answers supersede pending-policy text below. Continue existing published reservation `9a44cf5`, isolated paired `codex/confirmed-order-reconciliation` branches from application `2b5b182` / workspace design `ce70578`. No ownership expansion or intake/geography edit. Record implementation/check evidence at closure; no new behavior is claimed by this acceptance checkpoint.


## Bounded confirmed-order reconciliation reserved; execution policy pending — 2026-10-29

**Current design checkpoint:** main reservation `9a44cf58d5b4a9f21992f77b2885098cbe66e753` is published/remote-verified; task intention `b88c056` precedes design. Source inspection and fresh verification confirm the inherited application checkpoint: **1,010 tests pass**, including all 53 submission cases; focused submission/lookup/simulator run passes 161 tests. Python 3.12.10 / Pydantic 2.14.1 / pytest 9.1.1. Two sandbox runs were stopped after stalling in Windows asyncio loopback initialization; loopback-enabled reruns with external connections/DNS blocked pass. All product files remain unchanged. Workspace task branch publishes the inspected proposal, living-document/decision updates and regenerated dashboard; source/export structural checks at 360/736/1024 pass, 27/59. No visual browser QA or new remote CI claim.

**Policy update, 2026-10-29:** owner accepted question 1, “Yes — saved unknown only (recommended)”. This explicitly leaves unfinished/interrupted creation and observed-acceptance-save-failure recovery incomplete. **Next action:** obtain the remaining answer to question 2, one durable reconciliation claim per submission with no replay of a committed claim after interruption/restart/failure. Record that answer before product edits. Recommended found application updates the current case with lookup provenance while preserving original creation reports; noncreation remains separate evidence and grants no retry authority. See the scope document for precise inputs, failure handling, concurrency and completion criteria. Only the explicit eligibility answer is accepted by this record; lookup ownership remains pending; no reconciliation implementation/demo/new tests are claimed.

Reserve the next bounded reconciliation increment to the owner of this new chat, following completed initial submission application `2b5b182cc5e1a1a87e67841e33115112f022546c` / workspace `774b5fa4c6bda18f1eb3c5ee7b666ce37ce392eb`. These checkpoints remain on published `codex/confirmed-order-submission` branches, without assumed main integration. Actual new paired branches are `codex/confirmed-order-reconciliation`, isolated in `WASEL-reconciliation-workspace/`; task bases are those completed submission checkpoints. Reservation base is refreshed workspace main `f62189841fa341391e9fa8be59838fe8b5a80da2`; application main remains `03fb2e6`.

Scope: one eligible uncertain/interrupted submission lookup via the existing lookup port and synthetic company; narrowly necessary new reconciliation domain/port/coordinator/storage records, explicit SQLite migration if required, runtime demonstration, integration tests and affected product/workspace documentation. Existing submission storage/coordinator may need explicit liveness evidence, to be designed and settled before product edits. No intake/reviewer/checker redesign or geography change. Eligibility/liveness, exclusive lookup ownership including uncertain commits/interruption, and case application remain policy choices pending inspection and owner answers. At reservation time no implementation or new test result was claimed; the fresh baseline evidence is recorded above.

Keep the intake chat as sole owner under `891d4e5`, its semantic-review extension and geographic/intake composition reservation `f621898`; latest fetched intake application `31ac53f`, workspace `90a0d61`. This owner preserves the geographic pause and performs no integration, provider work or evaluations. No creation retry, dispatch reopening, hidden lookup loop, company guarantee or safe-retry authority. Preserve T001/T007, frozen requests, original reports/history, accepted-number observations and case revisions. See [pre-work intention](workspace_intentions.md) and [bounded scope](confirmed_order_reconciliation_increment.md).

## Confirmed-order initial submission implemented — 2026-10-28

Application **`2b5b182cc5e1a1a87e67841e33115112f022546c`** is committed, pushed and remote-verified on `codex/confirmed-order-submission`, based on completed reviewer `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`. Matching workspace branch is `codex/confirmed-order-submission`, based on published reservation `f3830a946a97502c8bd64124c5a3b4f94ae66862`; read this closing record's enclosing commit for its actual workspace SHA. No main integration or PR is included. Final refresh confirms workspace main `f3830a9`, application main `03fb2e61510b744e8efb06b73d97ce790b79d8c0` and reserved intake `446180dc81181e2f1e464d9a3319ceb3925b3561` unchanged. Original clean checkouts remain at workspace `8d59e0e` / application `ecb8765`; separate intake/source-price work is preserved.

Owner answered yes to deferring lookup execution and yes to the proposed failure contract; accepted decisions were committed as `3c58ec0`, following intention `2fd2ecf` and successor branch checkpoint `44a36f9`. [Scope/decision/completion record](confirmed_order_submission_increment.md) identifies boundaries. The existing main reservation is continued, not replaced; the intake owner and modules remain unchanged.

Implemented: `OrderSubmitter` loads saved current checked confirmation, atomically claims one draft before possible dispatch, freezes full creation request/reference and actual synthetic translated JSON, and makes one call through the existing company-creation port. SQLite schema v4 adds one execution table; claim/journal/attempts/pending case/audit and later result/case/number/attempt/audit each commit atomically. Review races before claim refuse; changes after claim cannot mutate its inputs. Only a newly confirmed claim may dispatch; uncertain claim commits, repeated/concurrent callers and restart never grant a second create. No expiry, lease or company duplicate guarantee is invented.

Accepted/rejected/definitely-failed/unknown outcomes retain their meanings. Matching acceptance persists/returns its official number; mismatched/malformed reports remain unknown. An accepted result whose save fails still returns the observed number with explicit persistence-unconfirmed/reconciliation-required warning. Cancellation/programming failures propagate; best-effort interruption recording or a hard crash leaves the original no-resend claim. Unfinished may mean still active, so a pending claim alone does not trigger lookup. Case revision conflicts do not overwrite another write.

Verification on Python 3.12.10 / Pydantic 2.14.1 / pytest 9.1.1: **1,010 tests pass, including 53 new submission integration cases**; Ruff lint/format and eleven README Python examples pass. Actual synthetic services/SQLite, six simultaneous callers against unprotected creation, hard child-process stops before/after creation, restart, exact HTTP body/journal comparison, real loopback acknowledgment loss, uncertain claim/result commits both with and without actual commitment, rollback, current access, evidence races, legacy journals, case conflicts, scope/corruption and v3-to-v4 migration are covered. The test runner blocked external connections/DNS; hard-stop children use only the in-process synthetic company. Offline sdist/wheel builds pass using the locally cached configured backend; distribution contents match source, and accepted/unknown loopback demonstrations run from the built wheel. CLI lost-reply output remains unknown with reconciliation required and no lookup. No remote CI success is claimed for this new SHA.

Reviewed/updated product README/guide, all three living documents, decision ledger, workspace guide/intention/scope/handoff and dashboard. Dashboard source/export regenerated through the visualize renderer and structurally verified for inventory, graph and selection at 360/736/1024 widths: **27/59**, adding only `initial-submission`. `wa-submit` now explicitly retains broad live/retry integration, while `outcome`, `wa-intake` and `wa-summary` remain incomplete. No new visual browser QA is claimed. Generated verification/build files stay ignored in the isolated task workspace's `scratch/`.

Remaining gaps: actual lookup/reconciliation execution, explicit known-ended eligibility/liveness boundary, any retry/polling/fallback policy, later-instruction persistent queue, amendments/resubmission, operations delivery and live integrations. Eventual reconciliation remains accepted and required; smallest next increment is one bounded lookup for a known-ended uncertain/interrupted execution, using its exact journal and a new operation's established account context, saving authoritative found/noncreation/inconclusive evidence without creating. T001/T007, geographic pause and evaluation ledgers remain untouched. No real company/channel/model/Google call, evaluation spending, replacement merchant conversation, message to another chat, PR, merge or deployment. Tests establish local behavior, not company idempotency or exactly-once delivery.

## Successor submission owner; execution choices pending — 2026-10-28

The successor chat continues reservation `f3830a946a97502c8bd64124c5a3b4f94ae66862`, after reading matching scope/handoff `8d59e0e` and refreshing both origins. Actual paired branches are now `codex/confirmed-order-submission`, isolated in sibling `WASEL-submission-workspace/` and its independent application worktree. Workspace base is shared main `f3830a9`; application base is reviewer `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`, with application main still `03fb2e6`. Original checkouts and separately owned intake/source-price work remain untouched. Intention `2fd2ecf` was committed before substantive changes.

Owner was asked two concrete choices before product edits: defer actual lookup execution to the next increment (recommended), and accept the proposed failure contract. Proposed contract: atomically claim the merchant/draft and preserve exact creation inputs/translated parameters before dispatch; no dispatch after an uncertain claim commit; one initial call, no resend of unfinished claims; preserve unknown/interrupted/mismatched outcomes; return an observed matching acceptance/official number with an explicit nondurable-result/reconciliation warning if its local persistence fails. Saved current noninvalidated review evidence gates initial dispatch; no expiry policy is invented. These proposals are **pending**, not accepted decisions or implementation. Eventual reconciliation remains required, and no automatic retry/polling policy is settled.

No application edits or new tests yet. Preserve intake owner/modules, geographic pause, unresolved T001/T007, frozen in-flight requests and separate later-instruction workflow. No PR, merge, deployment, live/model/Google call, spending or message to another chat. Next action is to record the owner's answers, then implement and verify the agreed slice under the existing reservation.

## Independent confirmed-order submission reserved — 2026-10-28

Owner directed this chat to stop reviewing and identify work it can reserve/build. Reserve the separate [confirmed-order submission increment](confirmed_order_submission_increment.md) to the former plan/review chat. Intake reservation `891d4e5` explicitly excludes creation/recovery and remains unchanged. This is a new implementation ownership scope, not another intake review pack or a takeover. Previous review work is complete for its recorded checkpoints; unresolved findings stay with the intake owner.

Proposed first runnable slice: one complete checked/confirmed WhatsApp order through the existing creation port and synthetic company, with durable preparation/dispatch/outcome evidence and a runnable demo/tests. It can use completed reviewer application `ecb8765`, independently of the unfinished intake fixes; application main remains `03fb2e6`. Planned task branches are `codex/confirmed-order-submission` in each repository, not yet created by this reservation. Scope and material execution/failure/lookup decisions are recorded in the linked document and must be settled before product edits. No production-ready submission or recovery claim is made.

Pre-work intention `d088191` preceded substantive scoping. Bases: workspace `137c812`, shared main `c3ab2a4`, application checkout `ecb8765`, reserved intake `446180d`, owner comparison `dcfd205`; both origins fetched and both checkouts clean at start. Publish this narrow reservation on shared main before application work, without switching/merging/deleting branches. Keep the intake owner, geographic pause, T001/T007 gaps and existing evaluation ledgers. No live company/channel/model/Google calls, spending, replacement merchant conversation, message to another chat, PR or application edit is included. Reservation is coordination, not implementation or permission to invent company guarantees.

## Bounded source grounding complete — 2026-10-30

Application `8291b2b63b50f9252ab4da8c5f66555cb2cbab81` on existing `codex/single-order-intake` implements the bounded c06/r06 increment from preserved address-repair base `1c98ce2`. Matching workspace records/fixtures are on existing `codex/single-order-intake-discussion`, base `13825cc`; obtain this enclosing workspace commit's exact SHA from Git. Intention `4a08144` and published shared-main reservation `4824ea7` preceded code. User-authorized ownership checks found clean local worktrees and closed repair reservation `8b57cff`; the interrupted overlapping source-price chat explicitly acknowledged pause/no uncommitted work. No acknowledgement from an inaccessible teammate chat is claimed. All old checkouts/progress remain preserved; no new remote branch or unrelated merge.

Implemented inside existing Proposal/Change/Evidence/check_evidence and reducer: exact supported price/boolean attribution, finite documented Arabic/Franco forms, valid zero and equivalent decimals with first cited scale retained, verbatim uniquely identified merchant sources, conservative token/occurrence/currency ambiguity and clipped-negation guards. Instructions retain their existing address fields, including guarded address_statements; no flat delivery-instruction slot or parallel service. Per-field rejections retain invalid holds over older values/defaults while independent valid changes apply. Shared interpretation prevalidation, semantic review, completion, checking, revisions and confirmation remain.

Verification: **1,153 application tests, 63 new grounding cases, 14 scripted host tests and 54 fixture assertions pass**. Full `uv run ruff check .`, required Ruff format check and eleven README Python examples pass. No application test warning remains. The unchanged tracked historical alignment probe and all 63 new tests pass against an isolated export of exact `8291b2b`; unchanged c06 control is ready, both mutations need details, zero unsafe-ready. The exact new c06/r06 regressions fail on exported baseline `1c98ce2`. All verification is offline with external sockets/DNS forbidden; existing local synthetic HTTP/Windows event-loop tests use loopback only. No application LLM/Google/company call, spending or live evaluation. Initial parser/old-fixture/Windows-temp failures and their fixes are recorded in [scope and evidence](intake_grounding_increment.md).

All three living documents, accepted decision/spec, product README/docs and affected host fixture citations are current. Dashboard evidence/export remain **27/59**, with exact source embedding, unchanged inventory/statuses, graph/placement and JavaScript checks; renderer's existing host-state warning was inspected, with no new visual/browser or remote CI claim. No owner preview/session is restarted. Remaining limits: finite language/negation coverage, omitted semantic conflicts, old/new correction chains, reply metadata and deferred non-verbatim matching; T001/T007 and real company/channel/retention/production acceptance remain unresolved. Smallest proposed next increment is bounded old/new/signal evidence for explicit price corrections through the same reducer. No further chat message, dependency/lock/runtime-prompt/retry change, submission/reconciliation/geography/channel work, PR, main product integration or deployment. Final paired remote refs must be verified and the narrow shared-main reservation closed after publication.

## Address conversation repair complete — 2026-10-29

Application `1c98ce216fbd60680571775059491829f3e198f4` implements the authorized saved-question/repeated-confirmation repair. Pre-work intention 527e096 and main reservation 4b01784 preceded edits from app 4ea5a8d / workspace 1e8b5e2. Matching workspace checkpoint is on the cumulative intake discussion branch. See address_dialogue_repair.md for exact contract revision and failed/live probe limits. Separate reconciliation/paused full geographic campaign remain untouched; no product-main integration or deployment.

Generic adequacy evidence now retains context only; explicit source-evidenced address statements/accepted changes add delivery facts. Current-message dialogue classification uses the existing proposal, not another call. Code derives descriptions/map links from known findings and answers place questions or requests another useful locating clue after inability. Questions do not save facts, grant sufficiency or imply explicit-no-more-detail/completion. Collection-only Google query requests locating information; full routing query behavior, original model/provider/ledgers/retry/context/six-start limits and downstream gates remain.

1090 app tests, 14 host tests, 51 fixture assertions, lint/formatting, eleven README examples and source/wheel builds pass. Red-first regressions cover the reproduced mutation and new boundary behavior. Focused actual Luna/Google Arabizi+English dialogue passes with the already-captured address seeded: grounded location information/map links, no question-only field edits and no repeated candidate confirmation after inability. An unseeded initial-extraction omission and the earlier generic non-locating source description are recorded, not counted as broad passes. Fresh final preview 8776 preserves 8774/8775. HTTP controls and dashboard renderer/source/export/script checks pass; no new visual QA. Dashboard stays 27/59.

Last shared ledger sample: intake US$0.971559830 reserved / US$1.028440170 remains, 163 calls/eight unknown holds; geography US$7.10514913 reserved / US$2.89485087 remains. No new allowance/model/retry policy, raw transcript publication, company/channel/creation/retention/deployment. Broader extraction/language/geographic acceptance, source classification, service availability, 48 KB context, T001 and production mappings remain incomplete. Exact application [CI run 40958517657](https://github.com/haf330/WASEL/actions/runs/40958517657) passed. Publish paired branches, verify refs and close only this narrow main reservation.

## Clarification-loop regression confirmed — 2026-10-29

Owner supplied a further invented-data preview export. This incident differs from the previous transport failure: the final assessment has two successful model responses, one evidence lookup/four Google HTTP requests and an ambiguous current result; no last_error. The merchant expresses uncertainty about the suggested place, then asks its location in two languages. Every response repeats the same place-confirmation question; the location questions are saved in clarified_address and acknowledged as new details. No premature completion, summary, company submission or external confirmation occurs.

An ignored offline reproducer at scratch/intake-playground/debug/reproduce_saved_question.py replays the first three captured proposals through actual Intake.apply and collection_reply. It fails deterministically with `BUG: question-only turn mutates clarified_address through address_evidence retention`. The third captured proposal has no changes and intent no_change. Nevertheless, address_evidence is passed into _retain_address_observation, which appends its excerpt to clarified_address. The model did not propose that mutation. Computing saved_changes from actual state then honestly reports a semantically wrong mutation. The code-owned confirm_place reply always emits the candidate-confirmation template and has no path for answering a merchant location question. The assessment also repeats candidate confirmation despite the prior uncertainty. This is a regression/contract limitation in our latest collection changes, not evidence of another Google or transport failure.

Repair direction only: keep conversation/evidence observations separate from asserted delivery facts; permit a grounded answer to a merchant place question without treating it as an address correction or place confirmation; avoid repeating an unchanged question after an explicit inability to identify the candidate. Keep actual-change acknowledgement and full-order completion/check/confirmation gates. Detailed tool/result/reply changes and bounded real-model acceptance need their next scoped increment. Do not invent a place location from this export; it exposes source links but not a validated answer text. No product fix, paid replay, new dataset, model/retry change or transcript publication is performed/claimed here. Application remains 4ea5a8d. Existing narrow-wiring dashboard scope remains 27/59; broad acceptance stays incomplete. Living documents/product README were reviewed against this finding; their wiring/limited-accuracy boundary remains, with this specific regression now recorded here. Prior previews remain intact.

## Failed preview inspection — 2026-10-29

Owner-supplied invented-data export inspected locally; no external replay or product change. Application remains 4ea5a8d. First intake proposal succeeds, followed by code-owned reply. Its early address assessment runs two model attempts: first HTTP attempt reaches the configured 30-second bound, records temporary_transport_failure and retries; the second ends temporarily_unavailable. Total assessment time is 34.27 seconds. No Google lookup or evidence HTTP request starts. Assessment ran and failed before evidence; final routing was never eligible.

Both later merchant messages produce the host's generic connection/unusable-data error before a proposal is applied. Only one applied proposal appears in the trace; corrected phone and new locality are absent from saved details/observations. Pending interpretation gates older readiness; no complete-order request, checks, summary, confirmation or creation occurs. The generic host exception merges HTTP transport errors and JSON decoding errors, so the export cannot establish the exact cause of those later failures or whether the remote provider executed/billed them. Eight unknown-cost holds remain; this inspection makes no usage change. Do not infer a particular Azure outage or poor geographic reasoning from this trace.

Export-only assertions verify these observations. No red-capable live reproduction/provider root-cause diagnosis or fix is claimed; paid replay is unnecessary to explain this captured incident. Debugging workflow stops at the evidence boundary. Next proposed work is content-free operator failure classification (timeout/connection/malformed response), preserving merchant details and existing retry/limit policy. New intake retries, fallback/model changes and broader availability behavior remain unapproved. Existing living-document/product README/dashboard capability statements remain accurate; no scope/status/inventory change or regeneration is needed. Raw export, contacts and address text remain uncommitted. Existing previews are preserved.

## Address collection improvements complete — 2026-10-29

Application `4ea5a8d42665e7af46f9b7b487068dac61638fce` on `codex/single-order-intake` pairs with this workspace checkpoint on `codex/single-order-intake-discussion`. Pre-work intention fea30bd and shared-main reservation 4d90a65 preceded edits from app b54a368 / workspace ea9d7b9. Same owner implements all four approved collection improvements; separate reconciliation and paused full geographic campaign remain independent. Product main is not integrated or deployed.

Implemented: source-evidenced uncertain address observations/clarification retention; code-owned collection/update acknowledgements based on actual stored changes; separate bounded partial-address Luna/Google assessment before completeness; targeted place questions and a natural explicit completion question. Final routing/checks/summary/approval remain gated as before. Existing routing/weight policy, ledgers/provider/privacy/context/six-start limits, explicit-no-more-detail fallback and older sessions are preserved. See address_collection_increment.md for exact boundaries and failed-probe evidence.

Verification: 1078 app tests, 14 host tests, 51 fixture assertions, Ruff, eleven README examples, source/wheel builds, fresh preview HTTP controls, browser-script syntax and exact dashboard source/export embedding pass. Dashboard remains 27/59. No browser visual QA claim. Real same-owner synthetic-message replay retains locality, runs actual Google lookup during collection and asks grounded questions without premature checks/summary. Candidate identity varies; schema/label failures and an initial extraction omission remain known limits. Identical repeated JSON actions are normalized only after every object validates and agrees; inconsistent actions fail closed. A regression failed before that fix. Detailed schema correction feedback remains content-free and within the existing single correction limit.

The user explicitly approved external replay of the attached synthetic payload after automatic review requested that narrower permission. No transcript/export/private mapping is committed or new allowance granted. Last sampled shared ledgers: intake US$0.847565625 reserved / US$1.152434375 remains, 144 calls/six unknown holds; geography US$6.24544263 reserved / US$3.75455737 remains. Fresh preview http://127.0.0.1:8774/ preserves 8773. Broad language/geographic acceptance, 48 KB long-context limit, T001, production mapping authority and live company/channel/submission remain open. Paired branch publication verified: application 4ea5a8d / workspace implementation afc949b. Shared-main coordination closure `0385d7cbb9976084570875ae95217829e1a64c87` closes only reservation 4d90a65. Exact application [CI run 40952215822](https://github.com/haf330/WASEL/actions/runs/40952215822) passed. This follow-up records publication evidence; no application/main merge or deployment.

## Active flows migrated to Luna/Azure — 2026-10-29

Owner explicitly replaces Gemini in current flows. Application `b54a3682b0880c11bcf4af6a469713a28cd058d0` (configuration commit 714f11d) selects GPT-6 Luna/Azure for geographic reasoning and supplies configurable token/reasoning wire parameters. Workspace host defaults now select the same endpoint for intake, natural reply and semantic review/backup. No active Gemini fallback remains. New `geography-luna.toml` preserves original ledger/limits; historical multi-candidate settings/reports remain untouched. Google evidence is a separate unchanged dependency. Routing/service policy, source data, company simulation and original budgets are unchanged. Final preview http://127.0.0.1:8773/ preserves older in-memory sessions/configurations; 8772 is an intermediate preview before the continuation clarification.

Exact application [CI run 40937959005](https://github.com/haf330/WASEL/actions/runs/40937959005) passed for b54a368. The one continuation instruction clarification is a limited departure from the initial preserve-prompts intention; it restates the accepted contract and leaves code guards intact.

Pre-work intention d69e6db and shared-main reservation 46818f1 preceded app edits, from workspace 6989e8d / app e998beb. Scope is authorized model replacement, not a full geographic campaign, main integration or new spending allowance. Inspected refreshed shared history; separate reconciliation/archival work remains independent.

Verification: 1051 full app tests, 12 host tests, 51 fixture assertions, Ruff, eleven README examples and source/wheel builds pass. Controlled geographic regression verifies Azure token name, explicit reasoning none and fixed provider. Fresh metadata/capability/ZDR/price checks run before live calls. Real preserved dev-01 normal resolves BM12/WH3, direct heavy resolves BC13/WH2, dev-19 heavy resolves BC12/WH2. Connected normal replay observed semantic pass. Missing-weight question and structured answer complete actual proposal/audit/geography/summary/reply within five starts after clarifying the already accepted no_change/current-message-evidence rule in runtime instructions. No guard or routing rule was relaxed.

Limits observed and retained: an initial connected run held current checks after review; the repeated normal run passed. A later correction turn reached the existing 48 KB serialized context guard, so long-context continuation is not established. An initial missing-weight answer used earlier completion evidence and was rejected; explicit continuation instruction clarification then passed the live replay. A probe incorrectly assumed exclusive shared-ledger access during concurrent tests; it now checks this session has no geographic diagnostic instead of a global unchanged balance. Failed probes are not reported as passing; no blanket language/geographic accuracy or quality equivalence is claimed. Geographic output correction was needed in sampled Luna runs and stayed within existing bounds. Company checks remain simulated; no order creation/channel/retention/deployment work.

Ledger checkpoint (shared activity, not exclusive attribution): intake US$0.841734370 reserved / US$1.158265630 remains, 121 calls and six unknown holds; geographic US$5.46271783 reserved / US$4.53728217 remains. No reset/top-up or new Google capability claim. Private source/export/ledger/diagnostics stay untracked/ignored; no transcript saved by probes. Dashboard remains 27/59 with updated current-model evidence, broad acceptance/production data incomplete. Publish paired cumulative task branches and close narrow reservation after remote verification; product main remains separate.

## Luna/Azure intake test — 2026-10-29

Owner accepts a bounded Luna intake test after Gemini/Vertex availability failures. Workspace-only host change sets OpenRouter reasoning effort none for GPT-6 Luna proposal/tool requests, as required by official Chat Completions guidance. Existing model/provider CLI flags select Luna/Azure; Gemini defaults and geographic settings are unchanged. No new automatic fallback or product policy is introduced. Fresh preview http://127.0.0.1:8771/ preserves the 8770 conversation; start it with `--model openai/gpt-6-luna --provider azure --routing-settings WASEL/examples/routing-intake.toml --port 8771 --live`.

Live replay of the exact owner-exported message passed: retained supplied weight 15 kg, price USD30, name/address; invalid phone remains blocked, and the Arabic reply asks for a valid Lebanese number plus city/useful destination detail around Geffinor. Two intake model calls reported US$0.000833075. Original intake ledger now US$0.814405075 reserved / US$1.185594925 remains, 89 calls and six unchanged unknown holds. Geographic allowance unchanged by this test at US$5.43599583; geography/checking/audit/confirmation did not run because the order is incomplete. This establishes one extraction/clarification example, not broad language accuracy or Luna geographic reasoning. The geographic model remains Gemini/Vertex and can still return nonblocking failure while that route is unavailable. No transcript or private export is committed.

Checks: 12 host tests including a controlled Luna tool/reasoning/token/provider regression, 51 existing fixture assertions and Ruff pass. Application e998beb and product README remain unchanged; the existing host CLI already supports primary selection. Living documents and 27/59 dashboard reviewed: no tracked scope/completion change; existing integration evidence remains valid and no dashboard regeneration is needed. Refreshed main 00dd5be includes separate reconciliation closure and branch archival conventions, inspected/preserved without merging another owner. Bases are workspace b4f2060 / app e998beb; pre-work intention 1f8e385. Publish this focused cumulative workspace-branch increment; no product/main integration, new budget, replacement conversation set or deployment.

## Geographic/intake integration verified — 2026-10-29

Application `e998bebd426938e5955ddbbfcd51615de73dfe24` on `codex/single-order-intake` pairs with this workspace task-branch checkpoint on `codex/single-order-intake-discussion`. Intention `90a0d61` and shared-main reservation `f62189841fa341391e9fa8be59838fe8b5a80da2` preceded implementation. Clean merge `831d3ea68a82beb3144bb1160ad8a33302472871` includes completed geographic checkpoint `6f2d275`; separate submission work and product main are unchanged.

Implemented configured positive total weight for every order, trusted partial reference loading/service selection, bounded candidates and actual geographic/checker/review host wiring. Sole assignment applies at every weight; dual assignments use normal through 10 kg and bulky above it. Owner accepts legacy Beirut test scope and reports Talabetak external-processing approval confirmed. Those answers supersede the pending readiness questions below. Customer inputs stay invented; company validation stays simulated; production API/mapping authority, T001 and broad language/geographic acceptance remain open. The full geographic campaign stays paused outside this bounded composition.

Verification: 1,050 app tests, 11 host tests, 51 assertions, Ruff, eleven README examples, source/wheel builds and installed-wheel loader/prompt checks pass. Four actual geographic model calls plus twelve intake calls verify preserved normal/heavy examples, weight question and four-start automatic completion. Two probe assertions were corrected; product routes were correct. No Google evidence call or transcript saved. Exact live evidence/limits/costs are in `geographic_intake_integration.md`. Original data remains unchanged/private; source and Excel lock file stay untracked. Existing owner previews are preserved; new routing preview is http://127.0.0.1:8770/. Current intake budget: US$0.639898700 reserved / US$1.360101300 remains; geographic: US$5.41946733 reserved / US$4.58053267 remains. No resets/top-up.

Refreshed shared workspace main `9a44cf58d5b4a9f21992f77b2885098cbe66e753` adds a separate bounded confirmed-order reconciliation reservation, with pending policy and no intake/geographic takeover. Inspected its three-file change; no integration conflict or application-main change. Preserve that owner and its isolated branches.

Paired publication verified: application `e998bebd426938e5955ddbbfcd51615de73dfe24` and workspace implementation checkpoint `d95cf241cd2e890c06c1e6274aa64a9ddbe973b0`. Shared-main coordination closure is `06b54170f09180b84179d556eea415265fdd8eaa`, preserving the new reconciliation reservation. [CI run 40918808530](https://github.com/haf330/WASEL/actions/runs/40918808530) completed successfully for exact application e998beb. This later documentation checkpoint records publication/CI evidence only. Transient GitHub DNS failures recovered; the connected GitHub tool lacks private-repository access, so established Git/gh transport was used. Task branches remain separate from main; no product-main integration, deployment or teammate message occurred. Dashboard remains 27/59 with broad/production work white; source/export agree structurally, without a new dashboard visual QA claim.

## Geographic/intake implementation readiness — 2026-10-29

Intention `1b572e1` precedes assessment from workspace `00a780b` / application `31ac53f5bf5d4b8834d0831021422acd1c654bea`. Settled curation/weight/test-threshold rules are retained. Asked three material questions: test Beirut scope from the legacy group; >10 kg handling for 27 normal-only Beirut-group areas (recommend preserve area/unresolved unsupported routing); and Talabetak external-processing approval (otherwise recommend invented maps for initial real-model wiring). Answers remain pending; recommendations are not accepted decisions. See the current integration assessment/T006.

Both ignored credential key names are present without exposing values; no provider access/capability is established. Read-only geographic ledger: US$5.35321983 reserved / US$4.64678017 remaining under unchanged US$10. Current intake lacks the later geographic live settings/template and prompt/provider changes; branch/configuration reconciliation and published-main reservation are agent-owned technical prerequisites before product edits, not user approval questions. Both origins fetched; no app change, test, model/provider call, reset/new allowance, branch merge or benchmark restart. Reviewed living documents/README/dashboard; no accepted scope/status/count change or regeneration (27/59). Publish this focused workspace readiness record; app and source/curated data remain unchanged.

## Curated routing reference completed locally — 2026-10-29

Intention `e2ec53e` precedes preparation from workspace `4083ad5` / application `31ac53f5bf5d4b8834d0831021422acd1c654bea`. Owner chooses an independent working copy: remove explicit warned areas, choose lowest-numbered ordinary route per retained conflict and drop unrelated columns while preserving separate bulky service. This supersedes the prior Achrafiye-only/pending local-selection scope. Verified 2,525 areas / 2,661 assignments (2,525 normal, 136 bulky), after 248 warned areas / 257 rows and seven alternative ordinary rows are removed. Beirut Central District is excluded by its warning. Source remains unchanged; source hash/row lineage and override/exclusion audit are retained locally.

Working JSON is `scratch/routing-data/wasel-routing-test-v1.json`; XLSX review export is under `scratch/routing-data/outputs/routing-reference-20261029/`; all data/audit/previews remain ignored. Commit only `experiments/routing-reference/` generic tools/sanitized tests/README and workspace decision/evidence/dashboard records. Four tests, full saved-cell/source-choice/normal-uniqueness checks, original hash, native filter/frozen panes, top/longest/bulky/bottom visual QA, Ruff and JS syntax pass. Updated all three living documents, source analysis, T006 and integration/decision ledgers; reviewed unchanged product README. Dashboard evidence stays white and 27/59; export regenerated with exact source embedding, matching totals and valid script syntax; no new browser QA is claimed. No application code/import, required-weight enforcement, real resolver integration, LLM/provider call, benchmark restart or branch merge. Production authority, company boundaries/IDs and actual bulky rule remain open. Use the curated JSON for subsequent test integration, with no-match unresolved and partial coverage; company-derived test data is not synthetic data or permission for external processing.

## Geographic/intake integration assessment and conflict count — 2026-10-29

Intention `3697841` precedes the [read-only assessment](geographic_intake_integration.md), based on application `31ac53f5bf5d4b8834d0831021422acd1c654bea` / workspace `f1c2f23`. Current checker already supports the resolver; playground injects a simulated result, intake omits company definitions and required-weight guard. Current intake/geographic branches have four unique commits each; latest published geographic prompt/provider changes are not present in intake. Preserve separate ownership and inspect/reconcile a chosen increment rather than blindly merging.

Asked whether to start with Achrafiye only; owner asks how many conflicts exist, so integration scope remains pending. Verified eight areas with two ordinary routes in the source file, seven unresolved after the owner's Achrafiye choice; all pairs share warehouses. Route table and T006 list exact choices. This is separate from 248 geographic warning labels. No product/schema/workbook edit, test, paid/provider/model call, credential access, branch merge or geography-campaign restart. Living documents/README/dashboard reviewed; implementation and 27/59 remain unchanged, with no regeneration needed. Publish reviewed assessment/count records on the current discussion branch; app/source inputs unchanged.

## Required weight for every order — 2026-10-29

Intention `331d992` precedes this documentation correction. Owner says "no, always ask for the weight": obtain valid positive total order weight for every order, including outside Beirut; ask when missing/invalid, reuse valid supplied weight and hold intake readiness until supplied. This supersedes the prior missing-weight policy gap and Beirut-only recommendation. Record it as accepted future WASEL intake policy, not implemented runtime behavior or direct company API evidence. The provisional >10 kg bulky / positive <=10 kg normal test assumption remains, as do the bounded Achrafiye assignments and one-route outside-Beirut rule.

Updated intake ledger/spec, T002/T006, route analysis and all three living documents. Current optional weight schema, application `31ac53f5bf5d4b8834d0831021422acd1c654bea`, geographic model inputs and pause remain unchanged. README/dashboard reviewed against unchanged product behavior and tracked scope/status; dashboard stays 27/59 without regeneration. No code/workbook edit, model/provider call, product test or main integration. Publish reviewed records on the existing discussion branch. Remaining source workbook/lock file are untracked user inputs; corrected full mappings, company Beirut scope, IDs and actual bulky rules remain external gaps.

## Routing clarification and test assumptions — 2026-10-29

Intention `76710d6` preceded record updates from workspace `c665f1a` / application `31ac53f5bf5d4b8834d0831021422acd1c654bea`. Owner reports Talabetak's rule: at most one normal and one bulky route per Beirut area; one route per outside-Beirut area. Use normal BM01/BEY-WH3 and bulky BC12/BEY-WH2 only for the bounded Achrafiye example. Supersede earlier workload/multiple-normal-route proposals for the working design, preserving historical workbook findings. Merchant-supplied weight feeds company eligibility. Owner authorizes assuming total-order weight and choosing a changeable number for tests: use >10 kg bulky and positive <=10 kg normal, exactly 10 kg normal. Those are test assumptions, not actual Talabetak thresholds or implemented configuration.

Updated the intake decision ledger, source analysis, T002/T006 and three living documents. Full corrected mapping, company Beirut scope, API IDs, actual eligibility rules and missing-weight handling remain open. Existing optional weight and address-only geographic inputs remain unchanged; no mandatory-field, submission-blocking or silent-normal policy is accepted. Product README/dashboard reviewed: no scope, status, runtime or command change, so neither needs an edit/regeneration; dashboard stays 27/59. No product/workbook edit, data import, model/provider call, evaluation, main merge or geographic-pause change. Publish reviewed workspace records on the existing discussion branch; app remains `31ac53f`, with source workbook/lock file still untracked. One permission-review timeout ran no command; the authorized fetch retry succeeded.

## Supplied Talabetak route workbook analysis — 2026-10-29

Intention `703024a` preceded substantive analysis. Both intended origins fetched; application remains `31ac53f5bf5d4b8834d0831021422acd1c654bea`, workspace remains on `codex/single-order-intake-discussion`. [Findings](talabetak_route_data_analysis.md) verify all seven sheets, 2,773 exact area labels/2,925 mapping rows, 61 routes/seven warehouse categories, internally consistent joins/counts, eight ordinary split areas, 144 bulky overlays, 248 flagged labels and historical source-total reconciliation. Source hash is recorded; private workbook/lock file remain untracked and unchanged. Draft status, incomplete map evidence, old Notes wording and missing authority/API/service/allocation details prevent treating it as active routing policy. T006 now records the supplied evidence and focused follow-ups.

Reviewed/linked all three living documents; application README and dashboard remain accurate for unchanged behavior and scope, so no product edit or dashboard regeneration is needed (27/59). No model/provider call, paid evaluation, raw-data export, company-data import, product implementation, teammate message, main merge or deployment. Geographic pause and existing owners remain unchanged. Publish reviewed workspace records only; main integration remains outstanding under the sync audit. These checks validate workbook structure/arithmetic, not resolver accuracy or live company policy.

## Publication versus integration audit — 2026-10-29

See [repository synchronization audit](repository_sync_audit.md). Both original checkouts clean; completed intake application 31ac53f and separate submission 2b5b182 are published on task branches, while application main remains 03fb2e6. Workspace main reservations were read but not merged into this discussion branch. Prospective merges reveal shared workspace document conflicts and application README conflict between intake/submission. There is no active merge or evidence of lost published intake commits; full main integration and combined verification remain outstanding. Latest submission workspace handoff 774b5fa confirms implementation, superseding older pending-implementation descriptions in historical notes. No branch merged or product/geographic work performed by the audit.


## Accepted sequencing: Stage 3 planning with Stage 2 gaps deferred — 2026-10-28

Owner agrees to move toward Stage 3 while recording and resolving the remaining Stage 2 gaps later. This is a sequencing decision, not Stage 2 completion or production acceptance. Current single-order local workflow remains implemented with hardening/acceptance pending. Defer the generic-landmark clarification/reviewer fix, broader owner-authored incomplete/conflict/correction/language tests, eventual real geographic composition after the pause, T001 incomplete-input retention and later model evaluation (latency, cost, accuracy and other relevant metrics). Minor duplicate summary/approval wording and portable optional-field deletion remain recorded gaps. Broader Stage 2 work, including batch intake and company submission/recovery, is not completed by the single-order slice.

Stage 3 in the current plan means pickup coordination, not company order submission. Begin with scope/contract discussion using explicitly supplied or simulated company orders, pickup context and recipients. A local merchant confirmation is not proof of company creation or pickup readiness. The plan's assumptions about ready-order search, status/time windows, pickup address and branch/CS notification require agreement and external capability verification before implementation; no company rule, API or delivery guarantee is inferred. Keep live WhatsApp/company integration excluded until separately agreed. Preserve the separate confirmed-order submission owner/reservation f3830a9 and geographic pause. No competing product implementation or branch merge is authorized by this note. Deferred acceptance gaps must be revisited before claiming complete/live readiness.


## Latest owner conversation inspection — 2026-10-28

Owner defers model selection; future evaluation must include latency, cost, accuracy and other relevant metrics. Current routes unchanged. Read-only 8769 inspection found premature address adequacy for a generic unnamed landmark; both semantic audits passed it, without explicit inability-to-add-detail fallback evidence. Existing specificity policy calls for another clarification, not a mandatory street or resolver change. Sanitized evidence and proposed focused follow-up are in the intake discussion. Approval preserved revision/timestamp, checks were simulated and no company creation occurred. No raw transcript retained, new paid call, product fix or geographic work.

## Model comparison — 2026-10-28

Read-only audit in `latest/model_comparison.md` distinguishes five actually called models from Haiku/DeepSeek proposals, verifies exact current route prices and compares role evidence with GPT-6 Luna. No WASEL evidence establishes Gemini superiority over Luna for intake; latest three reviewer controls passed on both, at reported totals US$0.031892250 versus US$0.002777275. Recommend a controlled Luna intake/reply/primary-review comparison, not an automatic swap. Geographic history was read from published paused branches without evaluations or modifications. No paid calls, new allowance, transcript export, product change or main integration. All current configurations and scope remain unchanged.

## Semantic reviewer local implementation — 2026-10-28

Application `31ac53f5bf5d4b8834d0831021422acd1c654bea` on `codex/single-order-intake` implements the agreed read-only full-context audit before summary/new confirmation, every later reply, exact source/input binding, one intake repair/re-review and persistent semantic holds. Missing backend/local guards stop processing. The host permits one shared technical-failure backup, keeps outage status internal and allows normal merchant confirmation only without unresolved findings and under existing code/check/summary guards. Genuine no-op replies retain business revision/timestamps.

Runtime files: `intake/semantic.py`, `semantic_instructions.md`, updated `review.py`/`instructions.md`, plus `tests/integration/test_semantic_intake.py`. The workspace host maps verified route/token/reasoning capabilities and exposes model/route configuration: current Gemini/Google primary and provisional GPT-6 Luna/Azure backup. Cohere failed three bounded attempts and is superseded; Haiku and DeepSeek were discussed but not selected/called. Six calls maximum, normally three when reviewing, 2,400 output tokens, configured 35-second HTTP timeout and US$0.36 reservation headroom under the existing US$2 total. No new spending allowance.

Evidence: 40 connected intake tests (15 semantic additions), 333 affected application tests with geographic executor composition deselected, 9 host tests, 51 host assertions, Ruff, eleven README examples and source/wheel build pass. Both real reviewers passed the same three preserved unchanged/price/negation controls. Primary connected approval/acknowledgement/city-only probes and actual GPT backup approval with a scripted primary-review outage pass. This is narrow control/wiring evidence, not broad Arabic/English/Arabizi accuracy, live integration or independent acceptance. No transcript saved. Ledger checkpoint: US$0.477428450 committed/reserved, US$0.237428450 reported, US$1.522571550 remaining; 52 calls, four unknown-cost holds (two historical, two new HTTP-400 attempts). Raw Intake still proves traceability rather than semantic truth; future model review can still miss errors or raise false alarms.

Reservation `f7b47a4` was published on shared workspace main before app edits, extending intake ownership without overlapping separate submission. Task branches are published, not merged into application main or deployed. New preview `http://127.0.0.1:8769/` preserves old in-memory previews at 8766/8767/8768. T001, owner-authored broad language acceptance, portable optional-field deletion and real company/channel capabilities remain open. Geographic code/providers/prompts/evaluations and submission/recovery are unchanged. Dashboard stays 27/59 and only the narrow local composition is green.


## Fresh ownership boundary — 2026-10-28

Shared main `f3830a9` reserves a separate confirmed-order submission increment to the former plan/review chat; its bounded review is complete for the recorded checkpoint, and its unresolved findings remain with this intake owner. Preserve that independent submission scope and intake reservation `891d4e5`. The reflection proposal is intake design only and adds no competing creation/recovery work. No unfinished task branch was merged. Read the shared-main reservation/scope before future product edits; this discussion does not promise an ongoing independent review or authorize another chat message/monitor.

## Historical Cohere backup selection — superseded above, 2026-10-28

Public metadata comparison recommends cohere/command-a-plus on route cohere as reviewer backup: listed ZDR, structured_outputs/response_format, US$0.30 input / US$1.50 output per million tokens. Different serving provider from current Gemini/Google; OpenRouter dependency remains. Owner accepted this selection for testing and continued model experimentation; keep model/provider configuration separate from workflow policy and retain internal run identities. Selection is not production commitment or quality evidence. Claude Haiku 5.5 is the comparison alternative: Google route shares provider, Bedrock route lacks advertised structured_outputs. See dated intake ledger for sources and limitations. No inference/credential access, app edit or endpoint change. Runtime filters and actual model/schema/quality tests remain necessary. Application stays 446180d, workspace branch codex/single-order-intake-discussion; no main integration.

## Semantic reviewer boundary accepted; execution choices open — 2026-10-28

The owner accepted a read-only semantic review attempt before the final summary, using the full conversation, candidate order, trusted context and tool evidence. Findings return to intake for one evidence-backed repair and one re-review, or merchant clarification. One backup-model attempt is accepted for technical failure, with the same instructions/data restrictions/budget. If review and backup fail technically, show the normal full summary and allow merchant confirmation under existing code guards; retain the unavailable-review outcome internally. Review mechanics stay internal, and findings still reach intake. This supersedes the earlier merchant-visible unavailable-review label. This revises the earlier required-successful-review boundary. Actual semantic findings and other blocking issues cannot be waived by an outage. Review every later merchant reply after a summary exists, including approval/acknowledgement; genuine no-op replies retain revision/timestamps. The owner accepted six calls maximum per reviewed turn (three normally), one shared backup and US$0.36 reservation headroom under the unchanged US$2 total. Timeout/service/unusable review responses permit backup; missing credentials, insufficient budget or oversized full context stop processing without silent truncation. Test selection is current Gemini/Google primary and Cohere Command A+ / cohere backup, with replaceable model/provider configuration. Fresh endpoint verification, latency bounds and detailed instructions/schema/evaluation remain pending. See core_order_intake_discussion.md and semantic_review_instructions_draft.md. No reflection call or runtime prompt change is implemented. Known price/negation findings, broader acceptance gaps, T001 and geographic pause remain open. Application stays `446180d`; dashboard remains 27/59.

## Bounded independent review: two open readiness findings — 2026-10-28

The independent plan chat published a bounded alignment review at workspace branch `eced926`, reviewing original application `6c8c784`. Its existing offline probe was read and rerun against current application `446180d` without modifying source or invoking a model/network. One unchanged reference control passes; **two deliberately bad proposals still reach ready state**: price `999` cites source `18.4500`, and a clipped negated fragility phrase permits `fragile=true` although the reference is false. Expected probe exit 1 confirms these findings remain open. These are validation negative controls, not observed LLM failures or an error rate. The copied probe stays in ignored scratch; the separate plan branch/experiment is not merged.

Current status is local invented-data wiring, not source-grounded intake acceptance. The published type/coercion fix does not address these mismatches. A proposed next hardening step would check supported numeric/negated-fragility interpretations against source and hold unsupported/ambiguous forms for clarification. The owner answered “did not get it”; this is a request for explanation, **not approval**. No such hardening is implemented or new normalization policy assumed. Exact source checks and their language/clarification limits need agreement. Final independent review/acceptance remains open; T001 and geographic pause remain unchanged. See single_order_intake_plan_reconciliation.md for evidence and scope.

## Strict proposal decoder follow-up — 2026-10-28

Application `446180dc81181e2f1e464d9a3319ceb3925b3561` on `codex/single-order-intake` supersedes `6c8c784` as the current independent-review target. Strict scalar proposal types now reject floating-point tool arguments before integral coercion can bypass exact-amount checks. Three real decoder regressions fail before the fix and pass afterward. Current local evidence: 25 connected/318 affected application tests, 51 host assertions, Ruff, eleven README examples and source/wheel build pass. No prompt or supported string-valued tool-schema change and no new paid/geographic call. Current [CI run 40733383560](https://github.com/haf330/WASEL/actions/runs/40733383560) passed for exact `446180dc81181e2f1e464d9a3319ceb3925b3561`; earlier run evidence remains historical.

This repairs the reproduced decoder bug, not the wider source-normalization, decimal-scale derivation, correction/reference/negation or full extraction-binding gaps documented in single_order_intake_plan_reconciliation.md. Independent review remains pending; broad language intake and T001 are not complete. The local preview is for invented-data testing, not company submission. Dashboard 27/59 remains a narrow composition checkpoint.

## Independent plan reconciliation — 2026-10-28

New shared coordination `c3ab2a4` assigns the plan chat independent review and identifies plan `16d2613`, missing from our recorded pre-implementation reconciliation. Application target `6c8c784` and paired workspace checkpoint `88c6cfe` are now published. See [criterion comparison](single_order_intake_plan_reconciliation.md). This is the implementation owner's assessment; independent review remains pending. Shared-main coordination is preserved; the separate plan/experiment branch is not merged.

The comparison identifies substantive open source-to-normalized-value/decimal-scale validation, old/new correction chains, same-message ordering evidence, reply/negation checks, omitted semantic conflicts, full extraction-input/proposal binding and optional model-field clearing. Current substring evidence proves traceability only; preserving the model's exact decimal text does not prove it preserved the merchant's representation. The local serialized turn/check/review guards and narrow wiring tests do not establish these broader guarantees. The newer owner-approved natural confirmation behavior supersedes the plan's older approval deferral. No new product code, paid calls, company rules or geographic work is included in this reconciliation. T001 and broad language acceptance remain incomplete; dashboard 27/59 continues to mark only the narrow composition complete.

## Connected single-order intake and contextual confirmation — 2026-10-28

Application `6c8c7846b06d0df1ea87246a90de02e2abeefd29` is published on `codex/single-order-intake`, based on completed review `ecb8765`. Workspace `codex/single-order-intake-discussion` pairs it in this commit; obtain this workspace commit's actual SHA from Git. Reservation `891d4e5` was published on workspace main before product edits. Merge `e2881fe` reconciles shared workspace records without dropping the intake/address decisions, completed review/span experiment or geographic pause. Application main remains `03fb2e6`; no application main merge, paused geographic integration or deployment is included.

Implemented: application-owned transient partial intake/proposal/runtime instructions, trusted supplied account/default context, code-owned readiness and one proposal tool carrying natural approval interpretation. Readiness invokes the existing checker and full summary automatically; ordinary approval is bound to the current pre-turn summary, current checks, trusted actor and captured incoming-event time. A completion turn cannot approve its new summary. Mixed/refused edits, invalid corrections, stale summaries/events and failed interpretation cannot create usable new approval. Unchanged acknowledgements retain revision, exact request, summary and existing evidence. Prepared/unknown summary sends survive failure without automatic resend. Local host uses recording messaging and labelled supplied geography/company reports, no geographic/company network calls or company creation. Incomplete inputs/reviews/transcripts remain in process memory; exports are explicit.

Verification: **22 new connected tests; 315 affected application tests pass**, with the geographic executor test deliberately deselected; 51 host assertions, full app/host Ruff, eleven README Python examples, JS syntax and offline source/wheel build pass. Wheel contains intake modules and runtime instructions. Merged offline span-grounding tests: 366 pass with documented scratch basetemp. Three actual model proposal/reply probes on owner `proceed`, `perfect`, `Beirut` wording pass; complete-order cases seed an existing structured fixture, not full conversational extraction. Six successful calls, US$0.02953950 new reported usage. Final send-failure/event-time/refused-edit guards have offline regressions after these probes; prompt unchanged. No broad/held-out multilingual accuracy, new visual-layout QA, actual screen-reader testing, live sender authority or company parity is claimed. Initial local-HTTP tests failed under the socket sandbox; the authorized socket-enabled run passes. Initial span run needed its documented scratch basetemp; corrected run passes. No geographic evaluation/campaign call ran.

Remote [CI run 40730039449](https://github.com/haf330/WASEL/actions/runs/40730039449) passed both Python 3.12/3.13 jobs for exact application `6c8c7846b06d0df1ea87246a90de02e2abeefd29`, including the existing locked test/lint/README/build workflow. This is offline CI, not a live geographic campaign.

Separate intake ledger checkpoint: US$0.17628900 committed/reserved of US$2, US$1.82371100 remaining, US$0.05628900 total reported, 22 requests with two historical unknown-cost requests retaining US$0.12. This is not a new allowance. Geographic ledger untouched. Local integrated preview port **8768**; earlier in-memory sessions remain at 8766/8767. Host source and application pairing must be updated together; neither session state nor Python source hot-reloads automatically.

Remaining gaps: T001/real incomplete-input retention; broad Arabic/English/Arabizi acceptance using owner-authored/reviewed cases; portable model schema optional-field deletion; real company/account/channel capabilities. Submission and recovery is an agreed separate future increment requiring failure-policy discussion. Batch/spreadsheet/live channel workflows remain excluded. Company capability/access requests will follow those tested contracts, without assuming API support. All three living documents, product README, spec/ledger and host guides updated. Dashboard **27/59** adds a narrow completed transient composition item; broad intake/correction/live-review items remain white. Source/export are regenerated and checked structurally; no new visual QA claim.

## Acknowledgement correction — 2026-10-28

The workspace intake experiment now compares settled order state before advancing its revision/timestamp. Successful acknowledgements and unchanged details retain accepted provenance and the exact checking request; every proposal still appears in the trace. Real corrections, completion changes and unresolved holds still update state. Temporary interpretation-pending gates remain separate: an unprocessed/failed turn blocks readiness, and successful processing recomputes it. 51 offline assertions and Ruff checks pass; the new fingerprint regression failed before the fix. No prompt change, paid call, geographic evaluation or application edit. Application remains 6f2d275; production intake remains incomplete. The old in-memory preview remains at port 8766; corrected source runs separately at port 8767, sharing the existing intake budget ledger. No paid call was made to start it.

Owner accepted the next product scope: intake → automatic checks with labelled simulated services → existing full-order review/confirmation, without company submission. Submission/recovery is a separate increment requiring agreed failure behavior. Company access/capability requests will be derived from tested contracts; actual company support remains unverified. Confirmation interpretation/authority is being clarified before product edits. T001 and real incomplete-input retention remain pending. This acceptance does not declare integration implemented.

## Local intake conversation experiment — 2026-10-28

The owner requested an interface to type invented merchant messages and try combinations instead of prewriting conversations, and approved the existing selected OpenRouter endpoint under the separate US$2 intake ceiling with ZDR/no fallback. experiments/intake-playground now provides a local loopback chat, actual one-tool proposal/reply model loop, code-owned partial updates/readiness, source references, invalid-correction holds, current-state/issues/tool inspection, reset and explicit browser export with owner notes. Incomplete conversation content stays in memory; persistent scratch budget metadata has no transcript. This is a workspace experiment, not application source or a completed production-intake increment. T001 remains unresolved.

CanonicalOrderDraft and OrderCheckRequest are reused unchanged. The optional supplied-check control runs the existing OrderChecker with labelled local invented geography/company results; no geographic/company network request or order creation occurs. No paused resolver/provider/prompt/evaluation file was changed or run. Separately owned structured review and span-grounding work was not copied or merged.

Verification: 41 offline assertions with existing structured fixtures, Ruff checks, browser-script syntax, a narrow-screen UI review and two completed actual model proposal/reply wiring probes using the same owner-supplied Beirut text. Two initial HTTP-400 requests preceded schema/request simplification; four subsequent calls completed two proposal/reply turns and asked for destination detail. Known usage US$0.00629325, two failed calls' usage unknown, US$0.12629325 committed/reserved after reconciliation, US$1.87370675 available at this checkpoint. Separate ledger: ignored scratch/intake-playground/usage.sqlite3; geography ledger untouched. No held-out or broad NLP acceptance, desktop visual QA, real-data permission, company validation parity or production completion is claimed. Actual screen-reader behavior remains untested. Product README reviewed; no application behavior or setup command changed. Dashboard intake/correction items remain white; only their evidence references the experiment.

See experiments/intake-playground/README.md for exact commands, limits and current-source verification scope. Workspace publication is on codex/single-order-intake-discussion, not shared-main integration. Application remains 6f2d2757c8c1449e45975b6e225e651d7f9f232b. Intention f63fb2a preceded implementation; read the final workspace commit SHA from Git.

## Intake address-detail guidance settled — 2026-10-28

Owner accepted a specific landmark/building/useful directions as alternatives to a named street. Guidance is identifiable city/town/area plus useful destination detail, judged contextually; no rigid street/component checklist or universal exact-building requirement. Ordinary adequacy allows attempted geographic checking and proves neither existence nor deliverability. Keep address challenge and accepted explicit-no-more-detail fallback. Ledger/spec/living documents updated. Owner conversations and remaining prompt/model/evaluation decisions still pending. No product edits, tests, generated conversations or paid calls; dashboard completion unchanged.

## Address fallback accepted; minimum guidance open — 2026-10-28

Owner accepted proceeding with unresolved address/review when the merchant explicitly cannot supply more useful detail after questioning, while telling them the address remains insufficient. This settles the prior fallback question for that case; no company-acceptance claim or extra submission step. The subsequent city/town-plus-street proposal needs agreement on useful landmark/building/direction alternatives before a rigid rule is coded. Ledger/spec/living documents updated. No product/geographic edits, tests, generated conversations or paid calls; dashboard completion unchanged.

## Intake address clarification — 2026-10-28

Owner requires intake to question a broad/ambiguous destination (example: "Beirut" alone); nonblocking geography does not justify silent readiness. Intake owns merchant questions; resolver returns findings. Residual uncertainty remains nonblocking in principle after unsuccessful clarification, but its stopping/progression condition is unresolved. Do not invent a cap or waiver. Ledger, working spec and all living documents updated; no product/geographic code, tests, paid calls, README capability or dashboard-completion change. Next: settle the unsuccessful-clarification condition with the owner.

## Single-order intake discussion — 2026-10-28

Tool details delegated: owner said "do what you see fit with this tool" after reviewing the single proposal operation. Resolve routine schema/processing details within accepted boundaries. single_order_intake_spec.md consolidates behavior, one proposed operation, code-owned readiness and full draft instructions. Instructions/model/execution/evaluation inputs still need review; owner supplies messages. No product code, tests or paid calls. This does not authorize implementation beyond the team reservation gate or expand tool permissions.

Latest accepted revision: remove check_order_readiness from model tools; retain automatic readiness in code and return current state/findings on each turn and after proposal processing. Intent-only changes also refresh readiness. This supersedes earlier explicit readiness-tool access, not the underlying checking behavior. No separate intent tool either. Proposal-operation contract and full instructions remain under discussion. Ledger updated; no product edits, tests or paid calls.

Invalid-correction boundary settled: owner requires the agent to resolve an invalid explicit replacement with the merchant. Keep the old valid value only for reference; block readiness and never silently fall back to it. Preserve independent valid details; do not demand another completion signal for the clarification answer. Ledger records the source. Next: consolidated instruction/tool review. Documentation only; no product edits, tests or paid calls.

Partial-update follow-up: owner accepted saving independent valid details while asking about an invalid detail from the same message; dependent changes stay pending. The complete draft agent instructions remain under review. Next unresolved case: an invalid explicit correction must not silently authorize use of the prior value; proposed readiness handling still needs agreement. Ledger updated. Documentation only; no product edits, tests or paid calls.

Latest revision: owner explicitly chose "no separate tool" for intent. This supersedes conditional acceptance of record_intake_intent. Model interpretation of intent accompanies proposed order changes; code controls state. Exact combined contract/instructions remain unsettled; do not add a dedicated intent tool/classifier call. Existing evidence, correction and readiness decisions remain. Ledger records source and remaining gaps. Documentation only; no product edits, tests or paid calls.

Readiness follow-up: owner accepted a read-only readiness tool and automatic readiness feedback after every accepted data change, with explicit requests still available. Ready means ready for checking; no external checks, state edits, confirmation or creation are performed by readiness. Ledger records scope and semantic limits. Next discussion: intent recording and handoff to checking. No product edits/tests/paid calls; application remains 6f2d275. These are accepted design boundaries, not a completed implementation contract.

Follow-up accepted answers: every extracted value/correction needs a supporting message reference; a clear correction can replace the earlier value without another question, while ambiguous changes require clarification. Exact tool contracts and agent instructions remain under owner-led discussion; no product implementation or paid calls authorized by these answers. Next: readiness-tool boundaries. Updated intake ledger records the distinction. Freshly fetched workspace main b91d9d0 contains the separate workspace PR integration record; this branch has not merged it. Application remains unchanged.

Owner accepted the bounded invented-data-only, memory-only intake scope and separate initial US$2 LLM-testing ceiling. The owner supplies synthetic messages and requires direct discussion of the agent loop before implementation/calls. See the final section of core_order_intake_discussion.md for accepted scope and remaining choices. T001 remains open; no real-data permission is inferred. No product reservation, product edits, tests or paid calls occurred. Geography stays paused and its budget untouched.

Workspace discussion branch codex/single-order-intake-discussion starts from fetched main 820d552; application remains unchanged on codex/stage1-live-verification at 6f2d275. Separate review application ecb8765 and workspace experiment/integration remain separately owned. Both origins fetched; review workspace handoff 9767a78 records PR #1 integration work, whose actual main merge must be verified before dependent work. This decision/intention record does not integrate product work or update dashboard completion. Read its actual workspace SHA from Git.

## Intake implementation and independent review coordination — 2026-10-28

Owner directed the **Plan WASEL WhatsApp intake** chat to take the appropriate coordination measure. Keep the single-order intake chat as the sole implementation owner under reservation `891d4e5`; the plan chat owns independent contract/evidence review and testing. It will not implement a competing intake reducer or edit the reserved application modules. Application review awaits a published `codex/single-order-intake` SHA; none is available at this checkpoint. No automatic monitor, external messaging or paid call is authorized by this note.

The reviewed [integration plan at workspace `16d2613`](https://github.com/haf330/WASEL-workspace/blob/16d26130fb926602ed11aba799b04d6a08331eac/experiments/stage2-span-grounding/INTEGRATION_PLAN.md) and its intention `c63470c` were published on `codex/order-review-confirmation` before the new reservation. The recorded push was 17:58:46 +02:00; the reservation commit is dated 18:30:14 +02:00. The reservation's base/tree did not contain or acknowledge those new records. This establishes a missing recorded reconciliation, not proof of what the other agent read. The earlier preserved experiment and completed reviewer were already known shared dependencies.

Reconcile the plan's relevant grounding, normalized-value, invalid-correction, conflict/reply/negation, completion, stale-input and canonical-blocking acceptance criteria in the reserved implementation/handoff. Pay particular attention to same-message corrections, decimal representation, invalid replacements preserving a hold, and the demonstrated inability of substring validation to discover omitted semantic conflicts. Preserve stable acknowledgements and the newer playground decisions. The accepted natural-chat approval scope in `891d4e5` supersedes the older plan's approval deferral for this implementation; no exact keyword, extra submission step or creation call is introduced.

The plan branch's evidence is 547 offline tests (181 boundary checks also passing against exported application main), 159 reference replays and 12 detected deliberately wrong outputs. These establish wiring/contracts only; no extractor accuracy is implied. Independent review must distinguish actual model predictions from replay and use owner-supplied conversations under agreed permissions. Application remains `ecb8765`, main `03fb2e6`; reviewer-dependent combined work does not mean application main is integrated. Geography stays paused, T001 remains unresolved and incomplete invented inputs stay in memory. No task branch is merged by this coordination record. Pre-work coordination intention: `7b58603` on the plan branch.

## Workspace PR integration record — 2026-10-28

The owner authorized comparing the workspace task branch, resolving overlap and merging by pull request. [Workspace PR #1](https://github.com/haf330/WASEL-workspace/pull/1) carries the reviewed result into workspace `main`; its GitHub merged state and merge SHA are the publication authority. Earlier entries below describe their historical pre-integration checkpoints. The committed intention is `209dd35`; reconciliation commit `b5f2029` brings workspace main `820d552` into `codex/order-review-confirmation` without switching branches or rewriting history.

The comparison found overlap only in `latest/team_handoff.md` and `latest/core_order_intake_discussion.md` between main's geographic pause and the completed task records. A clean merge-tree simulation preceded the actual clean merge. Every addition in the owner's pause commit is preserved verbatim; separately owned Stage 1 task code was not merged, resumed, tested or called. The PR includes the completed structured-review documentation, dashboard distinction, intention policy and offline span-grounding experiment, not application source.

Combined-tree verification: **366 experiment tests**, Ruff lint/format, no conflict markers, and exact dashboard source/export, inventory, graph and selection checks at 360/736/1024 widths, with the existing **26/58** count. Dashboard checks are structural; no new browser visual QA is claimed. Existing product CI evidence belongs to the already-published application task SHA; no workspace CI result is invented.

Application comparison remains explicit: application task `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf` is one completed commit ahead of application main `03fb2e61510b744e8efb06b73d97ce790b79d8c0`. Its checkout and branches remain unchanged, and application main integration remains separate. Only the workspace PR is authorized by this continuation of the workspace-commit request. No external LLM or Google calls, force-push, branch deletion or deployment is included.

## Workspace intention policy and Stage 2 experiment preservation — 2026-10-28

Owner instruction: "always at least commit intentions in workspace" and "commit workspace what you think should be committed". Policy and the actual preservation intention were committed first as workspace `61eb158bd451dcd0dc7cdeba8891b69f91ee2307`. `AGENTS.md`, `team_workflow.md` and `workspace_intentions.md` now require a committed intention checkpoint for substantive tasks, including scratch experiments and planning-only work. The earlier scratch-only development was already complete and is not presented as having had a retrospective reservation.

The seven reusable source/test/guide files are preserved under `experiments/stage2-span-grounding/`, now the shared experiment source. Entry points discover the existing sibling `WASEL/src`; generated reports, exports and pytest temporary files remain ignored under `scratch/stage2-span-grounding/`. Original local scratch copies and environments are excluded from commits. See the experiment README for portable commands and exact limits.

Verified the relocated copy on Python 3.12.10 / Pydantic 2.14.1 / pytest 9.1.1: **366 tests**, Ruff lint/format checks, **159/159 reference snapshots** (42 full conversations plus 117 proper prefixes), and **12/12 detected deliberate wrong-output controls**. This is offline contract/evaluator evidence. No extraction model ran; NLP accuracy, independent held-out reference review and Makeen methodology fidelity remain unverified. No external LLM, Google, company or messaging calls were made.

Application remains `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`, with no application file or commit changes. Both branches remain `codex/order-review-confirmation`. Workspace publication belongs to the current task branch; read the enclosing commit SHA from Git and verify the remote ref. No main integration is claimed. Both origins were fetched; separately owned work was not merged, and the fetched workspace-main geographic-development pause at `820d552` is preserved. The three living documents and workspace README identify the experiment; the product README needs no change, and dashboard completion remains unchanged because no product workflow was implemented.

## Checked WhatsApp order review/confirmation — verified task branch, 2026-10-27

Application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf` is published on `codex/order-review-confirmation`, based on integrated main `03fb2e6`. Workspace branch has the same name, based on `d66dea0` plus reservations `70f3b7f` / `6014b2e` published on workspace main before product edits. This workspace commit pairs the exact application SHA; read its own final SHA from Git. Publish it normally, then verify both refs/statuses. These are task branches, not integrated shared main. Stage 1 live-verification/resolver/provider ownership remains unchanged; its separately published branch was fetched but not merged.

Implemented: one complete WhatsApp request/matching check result, trusted recipient/conversation, ordinary full summary through MessagingPort, exact money/currency and all supplied optional details without internal routing, structured correlated approval returning existing OrderConfirmation, and complete business corrections through OrderChecker/new summary/new approval. No company creation call or additional merchant submission step. Company website confirmation remains company-owned. Confirmation and geographic/check freshness are separate: nonblocking geography may need operations review, unchanged business approval survives context/geographic refresh, but matching nonblocking checks remain mandatory before evidence can be used.

Evidence clarification: owner challenged a mandatory separate presentation/read receipt. Explicit approval correlated to the exact stored summary can establish presentation and approval together. Read/display receipts are not required; acceptance/delivery alone never approves. Trusted integration establishes actor, recipient/conversation, clear intent and source event association. The synthetic harness asserts labelled invented events; no natural-language interpretation, message delivery or human-view proof is claimed. Mixed correction/approval intent must take the correction path. No caller-supplied checks_valid_from or invented expiry policy. Owner approved explicit invalidation and asked about restart safety; invalidation is durable.

`SQLiteOrderReviews` stores latest complete review state, summary/evidence and missing-check invalidation under atomic revisions/audit. Schema v3 adds one table; explicit db-upgrade preserves existing databases. Reopening never clears invalidation and initial start cannot overwrite it with an old report. Recheck persists invalidity before invoking the checker, then conditionally saves in the same review revision; later invalidation/correction defeats older in-flight work. Dependencies still must actually evaluate current facts; the caller reports external staleness. Real-data saving stays disabled; incomplete-input retention and real retention remain unresolved. No automatic restart/submission recovery is implemented.

Failure boundaries: company blocking/invalidity and uncorrelated/stale-summary replies refuse approval. Unknown/interrupted sends have no automatic resend; an exact trusted correlated approval can settle missing acknowledgment. Definitive failed send may be explicitly attempted again with a new message. Cancellation/programming errors propagate. Existing storage not-found/conflict/unavailability/corruption/unknown-commit categories remain distinct. No report/record proves external authorization or company acceptance. Collection, free-text/LLM interpretation, live WhatsApp, creation/recovery/search, batches/frameworks and resolver/provider edits are excluded. Reconciliation remains cancelled; archived insights add no scope.

Local Python 3.12.10 verification: **957 tests** (67 new), Ruff lint/formatting, eleven README Python examples and offline source/wheel builds pass; the strengthened v2 migration preservation test additionally passes after the full run. Demo runs checking over actual loopback company HTTP with temporary synthetic state, recording messaging and supplied geography, including durable restart gating and a corrected exact price. One unchanged geographic 10ms deadline test failed transiently during an earlier full run, passed alone, then the full 957-test rerun passed; no reserved geographic code/test was changed. Remote [run 40577362622](https://github.com/haf330/WASEL/actions/runs/40577362622) completed successfully for this exact SHA on Python 3.12/3.13, including locked dependency sync, tests, lint/formatting, eleven README examples and source/wheel builds.

Reviewed/updated all three living documents, intake decision ledger and product README. Dashboard **26/58** separates structured review from unimplemented natural-language conversation; source/export exact renderer agreement, JavaScript syntax, graph inventory and all 60 selections pass DOM-stub checks at 360/736/1024 widths. No visual browser QA claimed. Historical system map remains pinned to `51a9afb`. Task artifacts/environments/package outputs remain ignored; no unrelated work included.

## Shared complete-order checking — integrated, 2026-10-27

Application shared `main` is `03fb2e61510b744e8efb06b73d97ce790b79d8c0`. On 2026-10-27 the owner explicitly asked to finish this increment. Both published `codex/shared-order-checking` branches were integrated by fast-forward: application `03fb2e6` and workspace `a271c295070301fe79bf15ce740462d690294817`. This documentation closure is a subsequent workspace main commit; read its final SHA from Git. Reservation `8c1ba99f239eb4455595f87b454b15a92f5195a6` preceded product edits. No application code changed during integration, no published history was rewritten and no unfinished teammate work was merged. Task branches are retained.

Fresh shared-main [GitHub run 40563370813](https://github.com/haf330/WASEL/actions/runs/40563370813) completed successfully for Python 3.12/3.13, including locked sync, lint/formatting, tests, README examples and offline package builds. The existing 890-test/eleven-example evidence remains applicable to the unchanged application SHA. Reviewed the three living documents and product README; integration status is updated, product instructions require no change, and dashboard scope remains 25/57. Source/export inventory, graph references and selections were rechecked structurally at 360/736/1024 widths. Stage 1 live-verification ownership remains unchanged.

Implemented: `OrderCheckRequest`/`OrderCheckResult`, full-input binding including supplied company definitions, `OrderChecker.check_order` invoking existing geography then WhatsApp company validation, explicit company-owned portal/warehouse path, matching partial findings and independent company-blocking/geographic-review gates. Unusable returned records become safe bound failures; cancellation/programming exceptions propagate. Runnable `python -m wasel_runtime.order_checking` composes supplied synthetic geography with the existing company HTTP client/server in temporary isolated state. See application `docs/order-checking.md` for exact commands and limitations.

Verified locally on Python 3.12.10: **890 tests** (50 new), eleven README Python examples, Ruff lint/formatting, and the actual partial-validation demo command. The final staff-context test adjustment passed all 50 affected tests. [GitHub run 40556437561](https://github.com/haf330/WASEL/actions/runs/40556437561) for this exact application SHA completed successfully on Python 3.12/3.13, including locked dependency sync, lint/formatting, tests, README examples and offline package builds. All three living documents, product README, intake ledger and dashboard are reviewed/updated. Dashboard **25/57** separates completed checking from correction conversation; source/export embedding, JavaScript, inventory, graph references and selection pass structural checks at 360/736/1024 widths. No new visual browser QA is claimed.

No new LLM behavior or live call was added; replayed/scripted geography proves orchestration only. Stage 1 live verification remains reserved to its existing owner and incomplete; latest fetched reservation reports credentials present but no published campaign evidence/new branch. No resolver/provider file or existing contract changed. Collection/parsing, incomplete retention, corrections/confirmation, company creation/recovery/search, channel endpoints, production integration and T001/company unknowns remain outside this increment. Reconciliation remains cancelled; archived insights add no scope.

### Starting scope and integration record

The owner requested the smallest runnable Stage 2 shared order-checking increment. Both completed UTF-8 branches were integrated by fast-forward, preserving published history: application main `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b`, workspace main `9f3b1ef5bae8128f267063aa65c8df244096f63b`. No unfinished Stage 1 work was merged. The latest fetched reservation still assigns live verification and resolver/provider fixes to its existing owner; no new live-verification branch/evidence was published. Reconciliation remains cancelled; archived insights add no scope.

Scope: one complete structured order plus established account/country/applicable company geography; invoke the existing geographic port, then company validation for WhatsApp only; retain matching partial reports with exact-input binding, company blocking and separate nonblocking geographic review. Portal/warehouse company checking remains company-owned and is explicitly not run here. No account lookup, defaults selection, message collection, incomplete retention, confirmation, creation, search, framework, live calls or resolver/provider edits. Malformed caller records fail validation; unusable/mismatched reports become safe bound failure reports without consuming their findings; cancellation/programming exceptions propagate. No coordinator retries. A labelled synthetic demo and existing-interface/simulator integration checks establish orchestration only.

Reservation `8c1ba99` was published on workspace main before product edits; implementation used `codex/shared-order-checking` in both repositories. Accepted boundaries are recorded in the intake ledger. Paired task commits are published and integrated; verify final remote main refs at closure. Stage 1 acceptance remains separate and incomplete.

## Simulator UTF-8 correction — verified task branch, 2026-10-27

Application `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b` on `codex/fix-simulator-utf8`, based on previous geography fix `fff658228075a19a6a8eed8f260cf6f6c3f21e1f`. Workspace branch matches and includes `95be3ff` plus published reservation `0a5dfef`. User explicitly approved the reproduced simulator/settings/admin correction; reservation was published to workspace main before product edits. Publish application then matching workspace branch, verify both remote refs and read the actual workspace SHA from Git. Both fixes await integration into shared main; do not merge the separately owned unfinished live-verification work.

TOML settings and geography/account/scenario JSON files read explicit UTF-8. Administration JSON output uses ASCII escapes, preserving decoded Arabic without reporting successful commands as invalid input solely because the terminal cannot encode their result. Five new regressions fail on the original behavior and pass after correction: four file boundaries and an actual `sim-scenarios` command on cp1252 stdout. All 840 tests, eleven README examples, Ruff lint and formatting pass on Windows Python 3.12.10. The suite includes SQLite/loopback HTTP checks using invented data; no real credentials, provider calls or paid evaluation were used. No new package build or remote CI result is claimed for this commit yet.

Reviewed/updated the three living documents, product README and dashboard configuration/simulator evidence. Scope/status remains 24/56. Source/export, scripts, graph references and unchanged inventory are verified structurally; no visual browser QA is claimed. No architecture, accepted company assumption, retention/permission rule, schema, dependency or staged workflow changed. Archived future insights remain optional reference notes. Older checkpoints below retain their historical evidence and test counts.

Dashboard readability correction — 2026-10-27: the user reported `implementation-progress-source.html` unreadable when opened directly. Added UTF-8/viewport metadata, system-color fallbacks for absent host theme, standalone progress styling and larger SVG labels with matching wrapping/node heights. Regenerated `implementation_progress.html` with the prescribed renderer. Item inventory, statuses and 24/56 totals are unchanged by this presentation correction. Browser security policy blocks local-file preview; verification is structural, not visual browser QA.

## Windows UTF-8 fix — verified task branch, 2026-10-27

Application commit `fff658228075a19a6a8eed8f260cf6f6c3f21e1f`, based on `9e5c02ad6dde4c6ce7edc761e5736eb7202cc0e9`; application/workspace branch `codex/fix-geography-utf8`. Reservation `47e273774fe4f2beb11676d754df7629e2036f82` was published before product edits. On 27 October the user explicitly instructed “commit the work” and preserve useful architecture insights as future notes, superseding the earlier implementation no-commit hold. Publish this paired increment to its task branches; verify remote refs and read the actual workspace SHA from Git. Shared `main` integration is still pending.

Geographic JSON/TOML/credential-file reads and report writes explicitly use UTF-8. Console JSON uses ASCII escapes, retaining decoded values on legacy Windows encodings. Five regressions failed on the original implementation, then passed after the correction; all 835 tests, eleven README Python examples and Ruff checks pass on Windows Python 3.12.10. Runtime/test dependencies match the versions and wheel hashes in `uv.lock`; this task used no real credentials, provider calls or paid evaluation. Lint used locally available Ruff 0.16.9. No package build or remote CI is claimed for this fix.

Reviewed the three living documents and product README; updated encoding/verification statements and dashboard evidence. Dashboard remains 24/56, with geographic execution/provider acceptance incomplete. No architecture, domain schema, external policy, stage scope or accepted company assumption changed. The separate live-verification reservation reports credentials supplied; earlier missing-key statements below describe the previous checkpoint. Preserve that owner's reservation and do not merge unfinished live work.

Reconciliation remains cancelled. Eight selected insights from the supplied blueprint/implementation notes are archived in [future considerations](../archive/future-considerations/2026-10-27-architecture-insights.md), with provenance, future use cases and unresolved prerequisites. They are optional reference material and add no accepted scope, new approval process or implementation queue. Original packet/review files remain unchanged in the ignored local recovery archive; they are not part of this publication.

## Previous application code checkpoint — 2026-10-27

- Application: private `haf330/WASEL`, branch `main`, reviewed commit `9e5c02ad6dde4c6ce7edc761e5736eb7202cc0e9` — bounded Stage 1 geographic resolver and provider tooling. Workspace: private `haf330/WASEL-workspace`, branch `main`; read its actual SHA from Git. This checkpoint must be published to both established remotes and verified after this handoff commit.
- Implemented code: existing-port/result resolver; OpenRouter explicit model/provider/ZDR/schema/no fallback; Google country-scoped text/details, coordinate reverse lookup and official unique-place Maps URL resolution; configurable limits/retries; safe diagnostics/aggregate metrics; atomic persistent shared US$10 campaign allowance; local config/doctor/budget/resolve/screen/evaluate commands. No existing domain/port contracts changed; `httpx` added with locked dependencies.
- Verification: **830 tests**, Ruff lint/formatting, eleven README examples, fresh locked offline installation, sdist/wheel build and installed-wheel geography imports pass. The final metric-only correction passed its 25 affected evaluation-tool tests. Existing HTTP tests needed loopback socket permission. New HTTP responses are controlled; no real LLM or Google call ran. Remote CI for this new commit is not yet claimed.
- **Stage 1 remains incomplete**: owner confirmed neither key is available. Exact setup is in `WASEL/docs/geography.md`: OpenRouter key/credit, Google billing plus Places API (New), Geocoding API and Maps Grounding Lite API; eligible explicit endpoint screening, verified prices/settings/content handling/attribution and independent reference review remain. Three screening and 32 final starter cases are synthetic and review flags remain false. Expand live edge-case coverage before final acceptance. No paid calls were made.
- Preserved original inputs, nonblocking review/partial results, supplied-only company assignments, caller full-reevaluation ownership and configurable accepted limits. No intake/channel/submission/operations workflow, company-data loader, cross-evaluation cache or production rollout. Future caching is recorded without a dormant implementation. T001/real retention and T002/T006 remain open; company answers are not invented.
- Dashboard: **24/56**. Resolver/provider scope stays white until required live verification. Source/export embedding, JavaScript syntax and totals checked structurally; no visual browser QA claimed. Living documents, decision ledger and product README updated against this code checkpoint. Historical Stage 0 evidence below remains valid for its earlier scope.

Stage 0 completion checkpoint 1 — 2026-10-26: application `40cb311` adds complete transient batch/single inputs, delivery-problem snapshots, status/custody and messaging/delivery contracts, operation-memory/journal records and strict TOML settings. 670 tests and Ruff pass. No durable SQLite or simulator execution yet. The completion reservation remains active for those increments and CI. All 100 answers are in `stage_0_completion_discussion.md`; 21–30 were confirmed by answer 100. Dashboard source/export checked structurally at 18/52; no new browser QA is claimed.

Stage 0 completion checkpoint 2 — 2026-10-26: application `12c637833205f46b08b31a3154861a4f671d07a7` implements synthetic SQLite case/operation/audit/journal memory and explicit configuration/setup/upgrade/delete/inspect commands. 682 tests pass. Simulator/HTTP and CI remain in progress under the published completion reservation. T001 and real retention periods remain open.

Stage 0 completion checkpoint 3 — 2026-10-26: application `fddda60492aa263a651b36f39b5e82aff1a45e8d` implements modular persistent fake company operations, loopback HTTP/client, chosen faults, current synthetic permissions, forward clock and isolated reset with a fresh namespace. 708 tests pass, including actual connection loss after commit. CI/package/final documentation checks remain in progress under the completion reservation.

## Final Stage 0 publication — resolved 2026-10-27

All 100 decisions are accepted. The owner refreshed the GitHub CLI credential and replied “done”. Normal push published `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f`; no history rewrite was needed. [GitHub run 40409657037](https://github.com/haf330/WASEL/actions/runs/40409657037) completed successfully for both Python versions. Its logs confirm 710 tests and eleven README examples per job, lint/format and both package builds. The earlier missing-workflow-scope blocker is resolved.

This workspace checkpoint closes the reservation and pairs its documents/dashboard with that exact application SHA. Publish it normally and verify both actual remote refs/statuses; read its actual workspace commit ID from Git. Accepted Stage 0 is a synthetic local foundation. T001, real retention and external company contracts remain open. Stages 1–4 execution and live LLM/integration verification remain future work.

## Historical product increment ownership (pre-consolidation)

### Owner pause — geography, 2026-10-28

Revision 2026-10-29: owner resumes only the bounded curated-reference/intake composition described above under reservation f621898. The historical prohibition below still governs final30/full campaigns and unrelated geographic tuning.

The owner asked to halt geographic development while awaiting company sample data and work on another system part. Geographic development is paused at application task-branch `6f2d2757c8c1449e45975b6e225e651d7f9f232b`, workspace checkpoint `9d079398076680daaa39fb6950b6c5b8b5e9192a`, both on `codex/stage1-live-verification`. Those branches are published, not integrated into main. This owner hold supersedes the earlier geographic reservations' next-action text. No resolver/provider/prompt/fixture tuning or geography test/evaluation/provider calls should continue. No calls are running. Preserve code, original inputs, reports and the shared ledger: US$5.35321983 reserved, US$4.64678017 remains. Stage 1 acceptance is incomplete; no ledger reset or renewed budget is implied. Resume when relevant company samples/mappings are available and the owner directs continuation. External samples, applicable locality/branch/route definitions, and processing permission remain T006; do not invent those facts.

Possible next work: discuss single-order free-text intake into the existing canonical order/checking boundary, using the existing geographic port with labelled supplied reports. This is a recommendation, not a new product reservation or implementation authorization. Collection/interpretation is outside the teammate's published structured review/confirmation branch (`ecb8765`, workspace `812af14`), which remains separately owned and unmerged. Settle the next increment's behavior, failure handling and incomplete-input/T001 boundary before product edits.

Historical Stage 1 address-resolver discussion — settled 2026-10-27; the implementation hold was later superseded by the explicit “implement” instruction and current code checkpoint above. At that discussion checkpoint, the application was `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f`. All design answers, including Google selection and the explicit expansion from coordinate-only links to officially supported unique-place Maps URLs, are in `core_order_intake_discussion.md`, “Consolidated agreed Stage 1 scope”. At that discussion checkpoint, no product task reservation, product edits or paid calls had occurred.

Agreed future increment: resolver behind the existing port/result, replaceable OpenRouter ZDR connector with explicit model/provider/no fallback, Google evidence connector, configurable time/call/retry/subrequest limits, local resolve/evaluate commands and separate safe diagnostics/reports. Preserve original destination/address/links, joint reasoning, authoritative supplied company assignments, nonblocking uncertainty and supported partial information. No cross-evaluation result/evidence reuse; future caching remains an option.

Defaults: 60 seconds total; 30 seconds LLM / 10 seconds evidence per attempt within remaining time; six total model attempts, one output correction, one shared temporary LLM retry; four logical evidence lookups, five findings each, one temporary retry each; four HTTP request starts per evidence attempt. Evaluate up to three screening candidates separately, then a selected endpoint on at least 30 held-out reference cases, three fresh runs per reasoning case. Require zero observed critical errors, at least 90% correct resolutions on resolvable-case runs and expected ambiguous/failure outcomes. Track the accepted metric categories under a US$10 initial total live-evaluation usage budget.

Credentials, exact Google endpoint/use/settings/country/link verification, model screening, independent reference facts and T002/T006/T001 evidence remain pending; selection does not establish external permission or measured optimality. Scope excludes intake/channel/submission/operations execution, production rollout, company mapping loading/invention and evidence-content archival. Reviewed all living documents and the product README; no product documentation update is needed while behavior/commands remain unimplemented. Dashboard stays 24/56 with execution white. Regenerated source/export and checked exact embedding, syntax, totals and graph references structurally; no new visual browser QA or live tests are claimed. Publish this documentation checkpoint normally and read its actual SHA from Git.

Complete-case storage handoff — 2026-10-26: the owner accepted all three choices, then explicitly said "implement". Published reservation `ac5800a` before product edits; bases were application `8c639f4` and workspace `8711fb8`. Completed contract at application `20f7245543705cb45b26c2eda8cce911158a0e70`: five immutable records, two enums, full-input write fingerprints/result checks and async create/load/replace. Revisions and merchant/draft scope remain separate storage metadata; expected-revision replacement must be atomic in a future adapter. Only success exposes a case/revision; duplicate, scoped absence, stale revision, unavailable/corrupt storage and unknown commitment remain distinct. No durable adapter, history, authorization enforcement, business transitions, storage retries or recovery execution exists. A case alone is not a complete creation-request/dispatch journal. T001, retention/deletion, company evidence gaps and all geographic decisions/budgets remain unchanged. All 653 tests, Ruff checks and eleven README examples pass; tests use a labelled non-durable double. Reviewed/updated all three living documents, README, decision ledger and dashboard source/export; 11 of 47 with durable persistence white. Source/export/scripts/totals/graph/selection checks pass structurally at 360/736/1024 widths with a DOM stub; no visual browser QA is claimed. Historical learning map remains pinned to `51a9afb`. Read the workspace commit containing this handoff from Git; no unrelated changes were included.

Geographic evidence-provider discussion — 2026-10-26: all six choices are settled, including multiple intermediate matches, hard known-country scoping, partial findings and adapter-owned bounded transport retries. The resolver owns evidence strategy; its caller owns full reevaluation. The owner requested implementation of the evidence request/results contract. Live providers, reasoning and retry execution remain outside this increment.

Map readability revision — 2026-10-26: replaced the learning map's initial layout with **Order & case**, **Company boundary**, and **Every definition**. Default views are readable diagrams; exact fields/functions/source expand on selection. Full inventory and application checkpoint `51a9afb` are unchanged. Verified desktop/narrow layouts, node navigation, every definition and browser error logs. No product behavior, decisions or dashboard scope changed.

Documentation-only learning map — 2026-10-26: `latest/system-map/wasel-system-map.html` and rendered `preview.html` explain the existing application checkpoint; `reference.md` holds full diagrams/text, and `generate.py` rebuilds the source inventory. Coverage: 15 Python files, 38 classes (18 records, four ports, 12 enums, four private bases), 111 fields, 46 enum members, 58 functions/methods/factories, 17 module values. Static extraction and runtime-schema comparisons pass; 465 existing tests pass; browser interaction and responsive checks pass. Source and future behavior are separated. This documentation task reserves no product increment, needs no application commit, and marks no product feature complete. Existing external gaps and the 8/44 dashboard remain unchanged. Reviewed all three living documents and the product README. Workspace publishing uses the commit containing this handoff; read its actual SHA from Git.

Authorization — 2026-10-26: after settling the geographic essentials and directing that the existing staged plan continue, the workspace owner said "ok implement what needs to be implemented if any". The completed reservation below covered Stage 0 geographic request/company-snapshot records, deterministic result checks and one resolution interface. It does not claim or authorize a particular model/provider, live geographic reasoning, external integration or intake workflow.

Discussion update — 2026-10-26: the workspace owner accepted returning only the existing `GeoResolution`, supplying applicable company definitions/assignments as a snapshot, and allowing evidence gathering through a replaceable dependency. See `core_order_intake_discussion.md`, "Geographic-resolution operation discussion". The subsequent authorized Stage 0 input/interface increment is complete at the checkpoint above; the subsequent evidence-provider contract is now implemented, while actual reasoning/provider execution remains incomplete. See the implemented increments in the ledger.

Geographic essentials follow-up — 2026-10-26: the same ledger records accepted answers to the 16-question questionnaire, including follow-up explanations for 6, 7, 8 and 11. Missing/unusable map links do not prevent resolution when other information is clear; the LLM judges available evidence case by case and intake asks for intended-destination clarification when needed. Routing without authoritative assignments remains unresolved/nonblocking. Country omission uses the already accepted merchant/company deployment defaults (initially delivery country `LB`), without a hardcoded core fallback. Request/company-snapshot schemas are now implemented below. The separate provider schema is now implemented below; execution dependencies/limits/evaluation and company evidence remain open. Actual reasoning is not marked complete.

| Owner | Scope | Application branch/base SHA | Workspace branch/base SHA | State / next action |
| --- | --- | --- | --- | --- |
| Codex (saved found application) | Explicit saved found/conflict application, exact compatibility and existing SQLite case/receipt/audit. | `codex/confirmed-order-reconciliation` / base `a645710`, result `bac8ab9caf97141914c14005454b9b73dfc91d74` | `codex/confirmed-order-reconciliation` / base `9255c6b`, result `fb256f499bb67a7ba15aec3598bb01e1afb8e2e9`; reservation `3b0c18a` | Closed after paired remote verification. 1,141 tests, Ruff, examples/packages/zero-call demo and 28/60 dashboard checks pass. No broader recovery, intake/geography edit or product-main integration. |
| Codex (bounded grounding handoff) | Supported price/fragility attribution and clipped instruction negation within existing intake; no broader takeover. | `codex/single-order-intake` / base `1c98ce2`, result `8291b2b63b50f9252ab4da8c5f66555cb2cbab81` | `codex/single-order-intake-discussion` / base `13825cc`, result `6dfdf0856f5a9c70d13b25e66caccf3aea7a1ef1`; reservation `4824ea7` | Closed after paired remote verification. 1153 app tests, 63 exported grounding regressions, 14 host tests, 54 assertions; bounded language coverage and T001/T007 remain open. Task publication only. |

| Codex (bounded grounding handoff) | Supported price/fragility attribution and clipped instruction negation within existing intake; no broader takeover. | `codex/single-order-intake` / base `1c98ce2`, result `8291b2b63b50f9252ab4da8c5f66555cb2cbab81` | `codex/single-order-intake-discussion` / base `13825cc`, result `6dfdf0856f5a9c70d13b25e66caccf3aea7a1ef1`; reservation `4824ea7` | Closed after paired remote verification. 1153 app tests, 63 exported grounding regressions, 14 host tests, 54 assertions; bounded language coverage and T001/T007 remain open. Task publication only. |
| Codex (saved found application) | Explicit saved found/conflict application; exact compatibility; atomic existing SQLite case/receipt/audit. | `codex/confirmed-order-reconciliation` / base `a645710`, result `bac8ab9caf97141914c14005454b9b73dfc91d74` | `codex/confirmed-order-reconciliation` / base `9255c6b`; intention `56de27a`, reservation `3b0c18a` | Bounded implementation completed; task refs and shared-main closure establish paired publication. 1,141 tests, Ruff, README/examples/packages/zero-call demo and 28/60 dashboard checks pass; no broader recovery. |
| Codex (bounded confirmed-order reconciliation owner) | One saved-unknown lookup, durable exclusive evidence/current-case provenance, synthetic demo and 67 integration cases. No intake/geography takeover. | `codex/confirmed-order-reconciliation` / base `2b5b182`; result `a6457100d38283cba47571f1814a358ac36608b0` | `codex/confirmed-order-reconciliation` / base `774b5fa`; reservation `9a44cf5`, acceptance `9dc5afe` | Closed bounded implementation: 1,077 tests, Ruff, README examples, offline packages/wheel demos and dashboard checks pass. Task publication only. Interrupted/denied/inconclusive investigations blocked temporarily; separate safe recovery remains required. |
| Codex (single-order intake chat) | Existing intake/audit/review owner; bounded required-weight, curated-reference and actual geographic composition increment completed. Company checks simulated; no submission/channel/retention takeover. | `codex/single-order-intake` / published `e998bebd426938e5955ddbbfcd51615de73dfe24` | `codex/single-order-intake-discussion` / published `d95cf241cd2e890c06c1e6274aa64a9ddbe973b0`; reservation f621898 | Narrow reservation closed after paired remote verification. 1050 app tests, 11 host tests, 51 assertions, package and bounded real model checks pass. Broader intake/geographic acceptance, production mappings and T001 remain open. Keep intake ownership and separate reconciliation owner; no main product integration/deployment. |
| Codex (Plan WASEL WhatsApp intake) | Independent intake review/testing completed for published application `446180d`; findings remain open with the existing implementation owner. | Read-only application `446180dc81181e2f1e464d9a3319ceb3925b3561` | `codex/order-review-confirmation` / completed review pack `137c812` | Review role closed for this checkpoint. Owner now requests a separate implementation increment, reserved in the following row. No intake ownership transfer. |
| Codex (confirmed-order submission; successor owner) | One initial checked/confirmed WhatsApp creation attempt with durable ownership/outcomes, synthetic services/demo and integration tests. No reserved intake/geography edits. | `codex/confirmed-order-submission` / `ecb8765`; result `2b5b182cc5e1a1a87e67841e33115112f022546c` | `codex/confirmed-order-submission` / `f3830a946a97502c8bd64124c5a3b4f94ae66862`; intention `2fd2ecf`, accepted contract `3c58ec0` | Closed bounded implementation: 1,010 tests (53 new), Ruff, README examples, offline builds/wheel demos and dashboard structural checks pass. Paired task publication only, no integration/PR. Lookup execution explicitly deferred; eventual reconciliation remains required. Preserve other ownership. |

| Codex (bounded grounding handoff) | Price/fragility attribution and instruction-negation hardening within existing intake only. | `codex/single-order-intake` / base `1c98ce2`, result `8291b2b63b50f9252ab4da8c5f66555cb2cbab81` | `codex/single-order-intake-discussion` / base `13825cc`, intention `4a08144`, reservation `4824ea7` | Verified: 1153 app tests, 63 exact-export regressions, 14 host tests, 54 assertions; publish paired refs and close narrow main reservation. Broader ownership/gaps remain unchanged. |
| Codex (single-order intake chat) | Prior intake/routing plus saved-question and repeated-confirmation repair; no company creation/channel/retention/deployment/full campaign. | `codex/single-order-intake` / base 4ea5a8d, verified `1c98ce2` | `codex/single-order-intake-discussion` / base 1e8b5e2, intention 527e096, reservation 4b01784 | Verified 1090 app tests, 14 host tests, 51 assertions and focused real Luna/Google dialogue. Publish paired branches and close narrow reservation; broad acceptance/T001 remain open. |
| Codex (Plan WASEL WhatsApp intake) | Independent review/testing of the reserved intake/checking/confirmation integration against plan 16d2613 and newer accepted decisions; no overlapping application implementation or paid calls. | Read-only; current published application target `446180d` | codex/order-review-confirmation / 7b58603 | Bounded alignment review published at `eced926` for `6c8c784`; its two bad-proposal controls are also reproduced on `446180d`. Recorded bounded review is complete; its findings remain open with intake owner. Former review chat now owns the separate submission reservation `f3830a9`; no ongoing review/monitor is promised. Preserve implementation owner/reservation `891d4e5`. |
| Codex (Stage 1 contextual development) | Accepted contextual specificity prompt; development-only selected-endpoint pilot with inspectable actual results; five reviewed development cases using labelled synthetic mappings; focused regressions and small real-LLM pilot within the existing ledger. No final30, full rerun, real company rules or Stage 2 modules. | `codex/stage1-live-verification` / `afc45bc36e7aa5578c53608669789a8bd6bca67e` | `codex/stage1-live-verification` / `a122d9e988e299a4f8097348541e8a168bd52115` | Reserved 2026-10-28 after owner said “ok let’s get to work” on synthetic-mapping continuation. Publish reservation on workspace main before product edits. Preserve teammate review/confirmation scope. Task branches remain separate; no main product integration is claimed. |
| Codex (WhatsApp review/confirmation chat) | Small Stage 2 review/confirmation for one complete checked WhatsApp order: readable full summary, existing messaging port, trusted structured presentation/confirmation evidence, fresh checking gate, business correction/reconfirmation, synthetic demo/tests. Review/domain/runtime-demo/test files and small SQLite review-state migration; no resolver/provider edits or creation/recovery. | `codex/order-review-confirmation` / `03fb2e61510b744e8efb06b73d97ce790b79d8c0` | `codex/order-review-confirmation` / `d66dea022a7e3c07ef85c9c4aa707ee9ab63e6f1` | Closed: implemented and verified at application `ecb8765`; publish the matching workspace task branch and verify both refs. Shared main integration pending. 957 tests, 67 new, lint/formatting, eleven README examples and package builds pass. Durable invalidation/restart, exact correlated approval without mandatory read receipts; no expiry timestamp. Reservations `70f3b7f` / `6014b2e` preceded edits. Remote Python 3.12/3.13 CI run 40577362622 passes. Preserve Stage 1 ownership. See current handoff and intake ledger. |
| Codex (shared order-checking chat) | Small Stage 2 complete-order checking coordinator, input/result binding, WhatsApp/company-owned channel split, synthetic demo and integration tests. New checking/domain/runtime-demo/test files only; no resolver/provider changes. | `codex/shared-order-checking` / `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b` | `codex/shared-order-checking` / `9f3b1ef5bae8128f267063aa65c8df244096f63b` | Closed: completed task branches integrated by fast-forward into both main branches on 2026-10-27; application `03fb2e6`, workspace checkpoint `a271c29` plus this closure. 890 tests, eleven README examples, Ruff, synthetic demo and Python 3.12/3.13 package CI pass. Reservation `8c1ba99` preceded product edits. No live reasoning claim. |
| Codex (simulator UTF-8 fix chat) | Explicit UTF-8 for simulator TOML settings and geography/account/scenario JSON fixtures; ASCII-safe administration console JSON; focused offline regressions and matching docs. Files: runtime settings, simulator fixtures and main administration entry point. No geography resolver/provider edits, live evaluation, schema or permission changes. | `codex/fix-simulator-utf8` / `fff658228075a19a6a8eed8f260cf6f6c3f21e1f` | `codex/fix-simulator-utf8` / `95be3ff19597faac24299bcfc047bd3e302dfa97` | Closed: paired completed branch integrated by fast-forward into both remote main branches on 2026-10-27; application `7e3f0ca`, workspace `9f3b1ef`. 840-test/remote CI evidence belongs to that checkpoint. No paid/live calls. |
| Codex (Stage 1 live verification) | Verify supplied keys safely; verify Google/OpenRouter endpoint/settings/prices; screen explicit endpoints; independently review/expand references; run held-out live evaluation within the existing shared US$10 allowance; fix provider/resolver issues and update matching evidence/docs. Excludes the teammate-owned Windows CLI/settings text-I/O fix. | `codex/stage1-live-verification` / `9e5c02ad6dde4c6ce7edc761e5736eb7202cc0e9` | `codex/stage1-live-verification` / `47e273774fe4f2beb11676d754df7629e2036f82` | Reserved 2026-10-27 after owner reported account resolved and keys supplied. Offline doctor confirms both credentials present without disclosure; no campaign ledger or paid calls yet. Publish reservation on workspace main before product edits. Preserve the separate UTF-8 reservation; publish independent task branches and report integration status. |
| Codex (Windows UTF-8 fix chat) | Geographic CLI/settings text I/O and JSON console output: preserve Arabic on non-UTF-8 Windows; focused offline regression tests and affected docs. No resolver-policy, provider, model, live evaluation or scope changes. | `codex/fix-geography-utf8` / `9e5c02ad6dde4c6ce7edc761e5736eb7202cc0e9` | `codex/fix-geography-utf8` / `d63a5ce98bb665363c8f54ce7a1ee48363c79a18` | Closed: included in the completed simulator UTF-8 branch integrated by fast-forward into both remote main branches on 2026-10-27. Earlier 835-test evidence remains historical. No paid/live calls. |
| Codex (Stage 1 resolver implementation) | Implement agreed resolver, OpenRouter/Google connectors, configurable limits, diagnostics, local commands, deterministic tests and live evaluation when credentials permit. No intake/company workflow or production rollout. | `main` / `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f` | `main` / `c9a90b7b893635d751cb03a853ddf33b8866e332` | Code checkpoint complete at `9e5c02ad6dde4c6ce7edc761e5736eb7202cc0e9`; reservation `1a6c3bd` was published before edits. Live Stage 1 acceptance is waiting for API keys, endpoint/reference review and actual evaluation. Owner confirmed no keys yet; exact setup delivered in product docs. No background work or paid calls running; reserve the continuation when setup becomes available. |
| Codex (Stage 0 completion chat) | Remaining Stage 0 contracts/settings; SQLite memory/journaling/commands; modular synthetic simulator + local HTTP/client; integration tests/CI/docs/dashboard. No real adapters, incomplete-order storage, or Stages 1–4 execution. Decisions: `stage_0_completion_discussion.md`, all 100 answered. | `main` / `20f7245543705cb45b26c2eda8cce911158a0e70` | `main` / `12ac37d4395c063d7e91036e8b6fac3e0d93381b` | Closed: accepted Stage 0 implemented and published at `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f`; 710 tests and all checks pass on Python 3.12/3.13 in GitHub run 40409657037. This workspace checkpoint pairs the handoff/dashboard. Real integrations and Stages 1–4 remain outside scope. |
| Codex (complete-case storage chat) | Stage 0 complete-case storage records/results, revision consistency, async create/load/replace contract, focused tests/docs/dashboard; no durable adapter/history/recovery | `main` / `8c639f4fcb6e4c3d3df96f0ba7e10c491ca1375c` | `main` / `8711fb8a80c165e8f40be52b8f026d26a470aaf2` | Closed: verified at application `20f7245`; reservation published as workspace `ac5800a`. Contract/tests only; durable adapter, history and recovery remain incomplete. |
| Codex (geographic discussion chat) | Stage 0 evidence request/findings/results, provider interface, deterministic checks, tests/docs/dashboard; no live integration | `main` / `bbbc20ac051dcc9cf19e04ed48b3e6fb49d83d67` | `main` / `f29b0061c312319b88dbda7c0c81328c4b7d15fb` | Closed: verified at application `8c639f4`; reservation published as workspace `7289509`. No live provider/LLM/retry execution. |
| Codex (geographic discussion chat) | Stage 0 geographic operation contract: supplied company-area snapshot, request, result consistency/assignment checks, async interface, tests/docs/dashboard | `main` / `51a9afb9ed18c7e7c10e5cf6173972de1f86f6e7` | `main` / `2d4494551aeac17c64765f03884e5907a50be767` | Closed: Stage 0 scope verified at application `bbbc20a`; reservation was published as workspace `e109047`. No active geographic implementation remains. Stage 1 reasoning/provider execution is incomplete. |

Geographic contract handoff — 2026-10-26: added four frozen records and one async interface in `domain/geographic_resolution.py` / `ports/geographic_resolution.py`. `accepts_result` rejects mismatched inputs, unsupported/mixed assignments and insufficient supplied coverage/source prerequisites. Existing schemas/dependencies remain unchanged. These are consistency checks, not proof of geography, source authority, applicability, exclusion or freshness; the existing fingerprint does not bind definitions. No resolver/LLM/provider, configuration loader, channel/clarification execution, persistence, timeout/retry executor or operations delivery exists. Missing/broken links remain nonblocking when other information suffices. Real LLM testing belongs to Stage 1 execution. T001/T002/T006 and model/provider, numeric limits and representative live evaluation remain open. The separate learning map remains pinned to its historical application baseline `51a9afb` and has not been regenerated for these declarations. Product README, all living documents, decision ledger, T006 and progress source/export were reviewed/updated. No unrelated changes were included.

Geographic evidence handoff — 2026-10-26: settled questions 3/6 and implemented three immutable evidence records, status enum and one async provider interface, with full request binding and country/count checks. Requests search text OR inspect a supplied link; the resolver considers both sources when present. Known-country scope is a restriction, and multiple matches are intermediate evidence only. Reliable partial results stay incomplete. Adapter transport retries, resolver evidence strategy and caller full reevaluation have separate ownership; no retry or reasoning executor exists. No real provider, API key, source selection, numeric budgets or budget propagation is implemented. All 585 tests, Ruff checks and ten README examples pass; dashboard 10/46 source/export/graph/selection checks pass structurally at 360/736/1024 widths, without visual browser QA. Existing schemas/dependencies, nonblocking geography, company evidence gaps and T001 remain unchanged. Reviewed/updated all three living documents, README, decision ledger and progress source/export; historical learning map remains pinned to `51a9afb`. The current checkpoint supersedes historical test/count/provider-contract status statements in earlier handoffs. No unrelated edits were present or included.

Replace the empty row when reserving work. Keep unrelated active rows intact. Accepted answers belong in the relevant decision ledger; link them here rather than duplicating the full decisions.

## Workspace setup and cleanup

The workspace owner approved the separate private workspace repository, consistent assumption-checking process, teammate sharing and reversible cleanup on 2026-10-26. Root `AGENTS.md` and `latest/` are authoritative. The old `transfer/` contents were compared against the originals: all nine latest files and all 281 archive files matched (ignoring OS metadata). Duplicate transfer material and the ZIP are preserved in excluded local backup `archive/local-only/2026-10-26-workspace-setup/`.

The legacy parent repository's metadata, refs and local diffs are preserved there separately; it had five commits on its historical default branch. The new workspace repository starts with fresh history. The application repository, tracked files and commit were preserved. One historical course PDF was renamed to a portable filename without changing bytes; the backup move manifest records its old path. Local backups, credentials, machine/session files, caches and archived temporary previews are excluded from the shared repository.

Sharing checkpoint — 2026-10-26: GitHub confirms the workspace repository is private. A write-access invitation was issued to `MoustafaJarjour`, whose account was matched to the supplied email and the existing WASEL collaborator list. The invitation is pending acceptance at the latest check. Application access is unchanged. This is not confirmation that the teammate has accepted, cloned or synchronized anything; check GitHub and both checkout refs when taking over. No application permission or branch policy is changed by workspace setup.

## 2026-10-30 — Main consolidation and confirmed intake submission (in progress)

Owner authorized execution of the reviewed consolidation prompt and its eight safety revisions. Bases: application main 03fb2e6; workspace main 0b72e99. Merge completed application bac8ab9 and 8291b2b and corresponding workspace fb256f4 and 6dfdf08 into existing main, without a new branch. Preserve both histories and unrelated/paused work. Connect the full conversation readiness gate to existing durable review/submission storage and a pure bilingual merchant outcome formatter plus minimal sending wiring. No schema beyond v5, new tables/services/protocols, refactor, model/company/channel calls or spending. Verify offline full suite and focused safety cases; update living records/dashboard; publish application then workspace main, verify ancestry before retiring only named completed branch pointers. Offline tests establish wiring, not live reasoning or delivery.

## Future span-grounding graduation assessed — 2026-10-29

Advice only, no product reservation or ownership transfer: compare latest fetched intake application 4ea5a8d42665e7af46f9b7b487068dac61638fce and workspace intake 1e8b5e2ba5448ad4409f13cb1a5036242afd6d08. Recommend a bounded grounding-hardening extension owned by the existing intake workstream, not a second conversation-to-draft pipeline. Preserve raw evidence; treat normalization as separately traceable matching/normalization, not semantic proof. Opaque sender IDs and unapproved currency thresholds cannot establish role or business validity. Prototype readiness already includes draft construction. Replay proves guards/orchestration only; real extractor acceptance remains separate. See the assessment in workspace_intentions.md. Existing cumulative branch reused; no application edits, new branch, model calls, reservation, main merge or recovery scope completion.

Application [CI run 40766197643](https://github.com/haf330/WASEL/actions/runs/40766197643) passed for exact `31ac53f5bf5d4b8834d0831021422acd1c654bea`. It is the existing offline CI workflow, not a live geographic campaign. Fresh preview/config/empty-session HTTP assertions and browser-script syntax pass on 8769 without a paid call or owner-session reset. Dashboard export matches its renderer; inventory remains 27/59. These are structural checks, not a new visual or screen-reader QA claim.

## Connected synthetic playground submission — reserved 2026-10-30

Owner requests explicit opt-in synthetic submission in the existing playground on main, with no branch/worktree. Bases after refreshing origins: application 5e126b30750963ff805734102b2f661346288c5f; workspace 3cd46cf (supersedes supplied older baseline). This chat owns playground composition, failure handling, offline host integration tests and affected documentation/dashboard. Reuse existing reviewer/submitter, SQLite schema v5, recording messaging, formatter and synthetic simulator. Preserve review-only mode, old sessions and unrelated paused work. No model/Google calls, prompt/provider/budget/retry changes, real company/WhatsApp, transcript/incomplete persistence, polling/replay/recovery framework or amendment workflow. Publish this reservation before implementation; verify confirmation-to-one-creation and honest visible bilingual outcomes/failures, full offline application checks and browser UI, then publish verified main changes. Production changes only for a demonstrated integration defect.
