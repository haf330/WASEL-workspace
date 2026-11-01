# Intake repair and resolver retrieval discussion — 2026-10-30

> **Superseded 2026-11-01.** This describes the previous geographic resolver, replaced by the tool-loop resolver (application `25ccb09`) and deleted (`0653235`). Kept as history; current behavior is in `WASEL/docs/routing-intake.md` and `WASEL/docs/geography.md`.

## Google-assisted company search — 2026-10-30

The confirmed-order background composition can now re-search the local company
reference using actual returned geographic findings. It keeps the original candidates,
adds bounded evidence-matched entries with trusted weight-selected assignments, and
passes the expanded snapshot through the existing checker and durable review before
synthetic submission. Google findings are clues, not company assignments. Existing
country/source validation, limits, budgets and unresolved fallback remain. No vector
search or production mapping authority is added. The model is instructed to request
Google when a more-specific named place is missing, but its choice is not deterministic.

Controlled tests verify the re-search and persisted snapshot. In real synthetic-place
probes, the model requested Google twice but the provider returned `invalid_provider_data`
with no usable findings; a direct repeat identified `ambiguous_or_invalid_grounding`.
Another model attempt exhausted its correction without a lookup. One earlier attempt
resolved the broad candidate without looking up the more-specific clue. The revised
prompt encouraged lookup in two probes but does not prove reliable enforcement.
Direct provider inspection found an empty structured response and empty text JSON.
A live successful evidence-to-new-company-area result and broad geographic accuracy remain open.
The existing partial owner-curated test reference, T006, real company/channel and
recovery limitations remain. Geographic ledger reserved $8.67564643 of $10 after probes.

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

## Owner-accepted geographic search direction — 2026-10-30

Owner accepts the proposed sequence and explicitly answers yes: seek Google
geographic evidence if the initial match is implausible, ambiguous, incomplete,
or plausible but leaves a more-specific address clue unexplained. Search the
company reference again using supported new place clues. Preserve actual company
assignments and return unresolved/partial rather than guess. This is accepted
product direction, not implemented behavior, a settled detailed tool contract,
or evidence of company mapping authority. Existing company/reference and provider
limits remain; exact stop/retry criteria, cost, privacy and quality checks require
further design. No vector-search decision has been accepted by the owner.

Recommendation: first evaluate local exact/alias and approximate name search, plus
bounded Google-evidence-assisted re-search; compare missing and extra candidates.
Consider vector embeddings only if measured multilingual/transliteration retrieval
improves without unacceptable false matches. An embedding score is candidate
ranking, never evidence that a route or geographic location is correct. A vector
database is not needed merely because the reference has 2,525 local test areas.

Export 06483c1f reveals a separate remaining intake defect. The model proposed the
correct numeric 20 but cited the full order message, which also contains weight and
phone digits. The price grounding parser rejected the broad excerpt as ambiguous.
After “yes”, the model reused the same broad excerpt and WASEL repeated the same
question. No order summary, resolver or submission followed. The earlier 20$-in-
proposal repair did not solve source-span selection or follow-up interpretation.
Do not weaken conflicting-price/currency or exact-source safeguards. This finding is
unfixed and needs a scoped investigation and realistic, privacy-preserving validation.

## Export 57dd4ab0

The first turn stopped with `intent_evidence requires exact merchant quotes`.
The export records two model starts and one local proposal-validation correction;
both attempts exhausted the existing limit without a valid action. No proposal was
applied and no order, geographic resolution or company submission occurred. The raw
invalid proposals are not retained; the precise omission in each cannot be determined
from this export. No personal details or raw transcript are published.

## Bounded intake repair

The collection prompt now explicitly teaches “perfect” in the context of the actual
previous confirmation request, and requires exact current merchant evidence and summary
reference. Existing correction, source, actor and summary guards are unchanged.
Currency-bearing numeric proposals are parsed and checked against cited amount and
currency, preserving precision and holding mismatches. This fixes a supplied `20$`
proposal without weakening grounding. A deterministic regression failed before and
passes after; conflicting amount and currency negative controls remain blocked.

A single real-model probe using existing invented fixture identity/contact, 20$,
Beirut Hotel Dieu and the owner's “perfect” produced a valid first-turn summary and
confirmed it. It did not execute background/company work. Intake reserved amount
was US$1.126573855 of US$2; no new allowance. This is focused evidence, not broad
language acceptance or a guarantee against malformed output. Two invalid proposals
can still fail visibly, within the existing retry bound; no evidence is fabricated.

## Resolver retrieval: current behavior and decision to discuss

After confirmation, `RoutingReference.snapshot_for` normalizes original/clarified
address text, finds whole-token exact aliases and ranks by score/name length. Only
if no exact alias exists does it consider fuzzy matches, comparing up to 60 words
and one-to-four-word phrases against aliases using a 0.76 threshold and top three
per phrase. At most eight candidates enter a partial company snapshot. Trusted code
chooses eligible weight-specific assignment before the model reasons. The model can
query Google evidence but has no tool to retrieve additional company areas after the
initial snapshot. It must cite actual company definitions for assignment; no match
in a partial snapshot proves neither outside coverage nor geographic truth.

The frozen synthetic baseline demonstrates Tripoli + Dam w Farez returns the broad
Tripoli candidate and omits Dam Wal Farz because an exact hit suppresses fuzzy search.
The separate Dora conflict also misses Dora; full-reference retrieval can introduce
extra candidates. These are test-reference observations, not production company facts.

Proposal for owner discussion, not an accepted change: allow exact and fuzzy signals
in parallel and provide a bounded read-only company-area search tool that the model can
call again using the original address or evidence. Keep candidate provenance, partial
coverage, valid company assignments, country scope and limits visible. Return ambiguity
or unresolved rather than guessing; evaluate missing and extra candidates separately.
This changes the retrieval seam and cost/latency profile and requires an agreed bounded
contract before implementation. Existing external T006 mapping authority remains open.

Verification: 1,545 app tests, 63 host tests, 54 fixture assertions, Ruff/format,
eleven README examples, offline package builds and dashboard source/export/JS/32-of-64
checks passed. Preview 8782 root/config served successfully; no visual browser QA.
Application commit `12a64a1`; current workspace commit is obtained from Git.
