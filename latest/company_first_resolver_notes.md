# Company-first resolver: current behavior and open work

> **Superseded 2026-11-01.** This describes the previous geographic resolver, replaced by the tool-loop resolver (application `25ccb09`) and deleted (`0653235`). Kept as history; current behavior is in `WASEL/docs/routing-intake.md` and `WASEL/docs/geography.md`.

## Company-first resolver integration — 2026-10-31

Implemented: company retrieval compares area names, legacy city context and route
labels; fuzzy area candidates remain available beside exact broad matches. Model
clues retain exact source excerpts and may carry up to four bounded search variants.
Variants are unverified search hypotheses and do not edit the saved address. The model
compares combined company context before choosing a Google lookup; clue labels alone
no longer force an initial lookup. Focused model lookup questions are preserved with
useful address context. Existing source, country, assignment, clue-relationship,
parcel-service eligibility and partial/unresolved gates remain in force.

Open work: Google fallback has not demonstrated an independently verified successful
company-area disambiguation. Existing Google grounded evidence adapter remains; the
experimental direct Places and nearby search programs are not production adapters.
Do not interpret a place address as company coverage. Candidate noise, model action
reliability, shortlist completeness and weak-spelling stability need further work.
Unknown parcel category still cannot select a normal route in a dual-service area.
An integrated synthetic Marj probe returned unresolved, retaining locality and Bekaa
branch with route omitted. This is integration evidence, not geographic acceptance.
Verification: application suite 1,756 tests passed; routing baseline keeps historical
observations and records one current retrieval change (092 adds the specific fuzzy district). General geography acceptance remains incomplete.

Resume with the unresolved live trace, compare original exact area support against
context-only and fuzzy matches, and validate any proposed Google adapter against real
useful findings before changing production evidence contracts. Preserve company and
merchant data handling; never turn a similarity score into geographic proof.

Final integration verification: 1,756 full application tests, 121 focused resolver/
reference/runtime checks and 64 intake/submission host tests pass; Ruff passes.
Four real synthetic integrated evaluations were run under separate temporary usage
accounting (reservation total $0.1395660, not billing; existing ledger unchanged).
Marj retained locality and Bekaa branch with unresolved route in both trials. Tripoli
resolved to TR05 in one trial and failed after invalid model actions in another.
These observations keep general reasoning and Google effectiveness explicitly open.
