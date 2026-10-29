# Bounded intake grounding — 2026-10-30

This increment closes the supplied deterministic c06/r06 regressions inside the
existing intake pipeline. It does not establish general semantic correctness,
extractor accuracy or production readiness. Product behavior and complete bounded
vocabularies are documented in `WASEL/docs/intake-grounding.md`.

## Ownership and preserved bases

User explicitly authorized checking progress and a bounded handoff, then one
pause-only message. All registered local worktrees were clean. The interrupted
source-price chat acknowledged pause and no ongoing/uncommitted overlap; its
`c600e57` / `446180d` checkouts remain intact. The other intake owner's latest
address repair is published and closed at main `8b57cff`; no acknowledgement from
an inaccessible teammate chat is claimed. No other active overlapping reservation
was found. Intention `4a08144` and shared-main reservation `4824ea7` preceded product
edits. Reuse cumulative application `codex/single-order-intake`, base
`1c98ce216fbd60680571775059491829f3e198f4`, and workspace
`codex/single-order-intake-discussion`, base
`13825cc2ac98b18602b5f67a561e27403b9ce912`. Linked local checkouts preserve all existing
checkouts; no new remote task branch, unrelated integration or history rewrite.

## Accepted deterministic behavior

The task authorizes bounded exact Decimal attribution for price, supported boolean
fragility attribution, raw-occurrence negation checks and conservative clarification.
`18.45` citing `18.4500` passes; implementation retains the first cited source scale.
This settles the prior review pack's preserve-or-hold choice. Numeric token clipping
now holds rather than selecting part of another token. No rounding, monetary
threshold, currency conversion, company default or phone-role assumption is added.

Source quotes remain exact, with unique merchant-message identity and existing
trusted conversation/account/turn scope. Word normalization interprets copies only.
Conflicting repeated contexts cannot select a convenient occurrence. Instruction
text stays in the existing original/clarified address fields; `address_statements`
also receives the bounded guard. No experiment-only `delivery_instructions` field,
flat extraction record or parallel service is introduced.

Field evidence failures now use the reducer's existing `invalid`/`rejected` path,
allowing independent valid fields while preserving holds over older values/defaults.
Reasons distinguish invalid evidence and ambiguity; missing-input behavior stays.
Shared intent/review/address-judgment references remain atomically prevalidated.
Semantic review, explicit completion, original-address preservation, revisions,
checker/summary/confirmation and ordinary correction/restoration remain in place.
No model prompt or retry policy changes.

## Actual verification

The unchanged tracked alignment script (preserved review history, not a scratch
replacement) reproduces c06 `999`/`18.4500` and r06 clipped `قابل للكسر` as unsafe-ready
at exact baseline `1c98ce2`. Both new exact-probe regressions fail against that
isolated baseline export. On the hardened source, the unchanged positive control
remains ready, both mutations need details and the script reports zero unsafe-ready.

Final application suite: **1,153 pass**, including **63 new grounding cases**, with
no warnings. `uv run ruff check .`, required `uv run ruff format --check src tests
scripts`, and all eleven README Python examples pass. Existing downstream checking,
semantic review, completion, revision, interruption and confirmation coverage runs
with synthetic dependencies. Three older application tests now provide actual
source-supported price corrections while retaining their behavior assertions.

Exact committed application is `8291b2b63b50f9252ab4da8c5f66555cb2cbab81`.
The unchanged historical alignment probe reports zero unsafe-ready against its
isolated Git export, and all 63 exported grounding tests pass there. Original
checkouts are unchanged. Paired workspace publication is identified by the final
handoff and remote refs; no main product integration is implied.

Host: **14 scripted tests and 54 fixture assertions pass**; host Ruff lint/format
passes. The structured seed now cites the actual full source record, positive price
corrections cite their own fixture values, and foreign evidence asserts a persistent
field hold followed by an evidenced repair. Windows fixture cleanup explicitly
collects unreachable SQLite connections. No live probe main function runs.

All verification uses offline uv execution with external connect/connect_ex/DNS
blocked. Existing full-suite synthetic HTTP tests and Windows asyncio setup use only
loopback; no actual LLM, Google or company request. The missing uv runner was
bootstrapped into ignored tooling at repository CI version 0.11.24; no application
dependency/lock change. Python 3.12.10, Pydantic 2.14.1, pytest 9.1.1, Ruff 0.16.9.

Initial failures are not hidden: one Arabic grouping parsing-order defect and three
old ungrounded application fixtures were corrected; the first broad red run was
interrupted during restricted Windows event-loop setup. Host assertions first
exposed stale price/completion citations, then sandbox temp-directory permissions
and SQLite fixture-handle cleanup. Corrected offline runs pass; no unrelated test
was weakened or disabled. No new remote CI or browser visual QA success is claimed.

Dashboard evidence changes only for affected intake/checking items; inventory stays
**27/59**. The renderer regenerates the standalone view; source embedding, JavaScript,
inventory and graph checks are structural. The final handoff records exact paired
commits, export replay and publication refs after those steps complete.

The renderer emits its existing `window.openai` warning; inspection finds only
supported widget-state APIs. Existing wrapper styles are preserved to avoid an
unrelated style change from the local renderer bundle. No new visual-layout or
hosting claim is made.

## Remaining limits and smallest next increment

The vocabulary and negation patterns are finite. Arbitrary orthography, quotation,
negation scope, old/new correction chains, omitted conflicts, native reply metadata
and broad extraction accuracy remain open. Non-verbatim matching and reconstructed
offsets are deferred. Only supported price/fragility attribution is deterministic;
general field meaning still needs semantic review and broader acceptance.

Smallest next increment: bounded old/new/signal evidence for explicit price
corrections within the same existing Proposal/Change reducer, with offline source
ordering/conflict probes before any broader language evaluation. It is proposed,
not reserved or implemented here. T001/T007, real company/channel guarantees,
retention, submission/reconciliation, geographic campaign and production acceptance
remain unresolved. No spending, further chat message, PR, merge or deployment.
