# Intake repair and resolver retrieval discussion — 2026-10-30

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
