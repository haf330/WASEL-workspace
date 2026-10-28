# Stage 2 span-grounding experiment

This is an offline workspace experiment against the existing `wasel_core` source.
It makes no model, Google, WhatsApp, company or geography calls. The data are
synthetic. Initial development was restricted to ignored `scratch/`; on
2026-10-28 the owner explicitly authorized preserving the reusable experiment in
the workspace repository. This directory is now the shared source. Original
scratch copies remain local historical working copies. Product code is unchanged.

## Integration review and boundary harness — 2026-10-28

[Focused source-price regression pack](SOURCE_PRICE_ACCEPTANCE.md) makes the next
owner fix checkable using unchanged `c06`/`c07` texts and JSON proposal mutations.
`review_source_price.py --application-src <exported-src>` reports 7/10 core cases
passing at `446180d`, three variants of the existing price gap, and a separate
proposed numeric-token boundary case. It intentionally exits 1 at that baseline;
these counts are contract observations, not an extraction accuracy estimate.

[Independent reconciliation matrix](INTAKE_RECONCILIATION_REVIEW.md) reviews owner
workspace `dcfd205` and refreshed application `446180d`. Both original findings
remain open; the separate strict-float decoder fix is verified. The companion
`review_intake_reconciliation.py --application-src <exported-src>` checks 21
contract observations, including three explicit limitations, using unchanged
reference messages. Its exit 0 is not full intake acceptance. The original
[implementation alignment review](INTAKE_ALIGNMENT_REVIEW.md) and probe use
existing messages and reproduce two unsafe-ready proposals (source/value mismatch
and clipped fragility negation). These are normal review findings, not measured
LLM failures or a reservation conflict. The owner directed no escalation where the
reservation leaves our experiment/plan intact; no negotiation message was sent.

[INTEGRATION_PLAN.md](INTEGRATION_PLAN.md) compares the two remaining unmerged
workspace branches, preserves the newer intake decisions and geographic hold,
and specifies the next application slice, extraction interface, clarification,
blocking conditions, review dependency and acceptance criteria. Application
`main` remains `03fb2e6`; review task `ecb8765` is still separate.

`stage2_integration_boundary.py` adds an offline, full-snapshot candidate envelope
and adapter to the existing `OrderCheckRequest`. It rejects stale input binding
and context injection, holds incomplete/uncertain entries and sends approval
annotations only to `review_required`. It implements no extractor, incremental
partial-update reducer, invalid-replacement state or address-adequacy judgment.
Those are explicit next-slice work, not capabilities implied by this adapter.

The extended runner passes **547 tests** (366 preserved + 181 boundary tests),
plus Ruff lint/format using the application's configuration. The 181 boundary
tests also pass against a Git-exported application main `03fb2e6` source snapshot
under ignored `scratch/`, without changing the application checkout. Actual
`OrderChecker` execution uses supplied in-process ports; no event-loop/network
I/O runs. Replay remains 159/159 and the separate evaluator catches all 12
deliberately wrong-output controls. Two additional boundary tests preserve the
known limit: an omitted conflict and stale grounded price still pass local gates
while the reference evaluator detects unsafe drafts. No extraction accuracy,
live model, channel authority or product completion is established.

## Verified preservation checkpoint — 2026-10-28

The version in this tracked directory passes **366 tests**, Ruff lint/format
checks, and all **159 reference snapshots** (42 conversations and 117 proper
prefixes). The separate evaluator detects **12/12 deliberate wrong-output
controls**. Verification used Python 3.12.10, Pydantic 2.14.1 and pytest 9.1.1
against unchanged application commit `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`.
Generated evidence is reproducible through the commands below and remains
ignored under `scratch/stage2-span-grounding/`. These counts establish harness
behavior, not NLP accuracy. The application dependency contract remains the one
declared in `WASEL/pyproject.toml`; these recorded local versions are evidence,
not a new lockfile or installation requirement.

## What is implemented

- A flat intermediate record with 15 business slots, each pairing a message ID,
  verbatim excerpt and typed normalized value. Partial triples are rejected.
- Exact evidence checks against actual `ConversationMessage` objects, scoped to
  one merchant, sender, integration and conversation. Metadata comes from trusted
  context, rather than merchant prose.
- Structured missing fields, unresolved references, conflicts and intent
  ambiguities. These gates run before canonical draft construction.
- Explicit correction chains and real reply metadata. Current corrected values
  must match the selected spans; a later conflicting message is not automatically
  treated as a correction.
- Whole-message interpretation annotations, separate from deterministic checks.
  They let an extractor supply an unlisted completion or pause phrase. A bounded
  fallback recognizes the original examples and a few safety cues.
- An unknown incoming message after completion holds the entry as ambiguous,
  unless it is a cited detail update or explicitly interpreted. Detail answers
  can reuse earlier completion. A pause revokes completion; cancellation is
  terminal for this operation. Silence never finishes entry.
- Negation-boundary checks for delivery instructions and fragility. Full negated
  instructions remain verbatim. These local checks do not detect every possible
  omitted instruction or dialect construction.
- Separate mass normalization for kg/g, with exact Decimal arithmetic. Currency
  phrases cannot supply kilograms. Price normalization remains deliberately
  limited to supported numeric forms and a small word vocabulary.
- Additional evidence spans for addresses and instructions that arrive across
  messages. The normalized text joins those fragments with `؛ `, preserving their
  order and wording. Primary business triples remain flat.
- Original address preservation with explicit, bounded replacement of obsolete
  floor mentions in the clarified address. Uncertain replacements halt rather
  than deleting a building number or retaining conflicting floors.
- Summary reply intent and trusted active-summary association. Definite business
  corrections may return a new draft for checking. Pure approval is held for the
  existing review workflow; no confirmation or submission is created here. Replies
  to an obsolete summary are held. Actual authorization, summary fingerprints,
  current checks and confirmation evidence remain owned by the existing workflow.

## Reference material

`stage2_lebanese_intake_cases.py` retains the original 30 conversations. Case 29 now
has explicit summary reply metadata and an ambiguous latest-message state.

`stage2_span_grounding_experiment_cases.py` adds 12 targeted conversations, for
**42 full conversations** in total. It also provides **117 proper prefixes**, one
for every turn before each full conversation's last message. These yield **159
scored snapshots**; prefixes are correlated observations, not 117 additional
independent conversations.

Prefix completion timelines and prior corrected values are explicit reference
labels. Partial slot snapshots are projected from the annotations. They are not
predictions from the validator. Future messages, future spans and future summary
context are excluded from each exported prefix.

The references and implementation were authored in the same exercise. They have
not received independent linguistic annotation or held-out review. They implement
the requested source/normalized dual representation; fidelity to Makeen's full
published methodology has not been established from the paper.

## Run verification

From `WASEL-workspace`, use Python 3.12+ in the application's development
environment, with the dependencies declared in `WASEL/pyproject.toml` (including
pytest for verification and Ruff for lint/format checks). Follow `WASEL/README.md`
for environment setup; this bundle installs nothing. The entry points find the
application source at `WASEL/src` relative to the standard workspace layout.

```powershell
python -B experiments/stage2-span-grounding/test_stage2_span_grounding.py
```

This runs all three test files. Bytecode and pytest caches are disabled. Pytest temporary
files stay in `scratch/stage2-span-grounding/.pytest-stage2-tmp/`. A shared imported test fixture prevents
socket connections and DNS calls in all three test modules. Nothing is installed.

Use the application lint configuration for reproducible checks from the workspace:

```powershell
ruff check --config WASEL/pyproject.toml --no-cache experiments/stage2-span-grounding
ruff format --config WASEL/pyproject.toml --check --no-cache experiments/stage2-span-grounding
```

The evaluator's reference replay and deliberate wrong-output controls can be run
separately:

```powershell
python -B experiments/stage2-span-grounding/stage2_span_grounding_evaluator.py --self-check --report scratch/stage2-span-grounding/self_check_report.json
```

This is a harness check. A perfect reference replay is expected and establishes
no extraction accuracy. The report labels its origin `reference_replay`. The 12
mutation controls intentionally omit conflicts/corrections, drop address parts,
clip negation, misuse money as weight, or misstate completion/summary intent.
Controls are reported separately from the reference replay.

## Score candidate predictions

First export inputs and the extraction schema:

```powershell
python -B experiments/stage2-span-grounding/stage2_span_grounding_evaluator.py --export-inputs scratch/stage2-span-grounding/candidate_inputs.json --export-schema scratch/stage2-span-grounding/extraction_schema.json
```

Input rows contain only `case_id`, `messages` and `context`. They exclude reference
answers, expected outcomes, timelines and descriptive tags. To select a subset,
add `--cases full`, `--cases prefix` or `--cases extra`; the default is `all`.

Supply a separate UTF-8 JSON file in this format:

```json
{
  "origin": "manual_candidate_or_local_extractor_name",
  "predictions": [
    {"case_id": "c01", "extraction": {"...": "complete SpanGroundedOrder payload"}}
  ]
}
```

The example is a format sketch, not a valid extraction. The exported schema defines
the actual fields. Omitted cases remain in every case-level denominator, so a
partial prediction file cannot improve accuracy by excluding difficult cases.
Duplicate and unknown IDs are rejected.

```powershell
python -B experiments/stage2-span-grounding/stage2_span_grounding_evaluator.py --predictions scratch/stage2-span-grounding/candidate_predictions.json --report scratch/stage2-span-grounding/candidate_report.json
```

Exit code 0 means every selected case matches; 1 means at least one fails. Reports
contain per-case codes and aggregate counts without copying message bodies. All
output paths must resolve inside `scratch/stage2-span-grounding/`.

For testing only, `--export-reference-predictions` explicitly exports gold records
with origin `reference_replay`. This option is separate from the answer-free input
export and must never be used to create an extraction accuracy claim.

## Reading the measurements

- **Normalized slot accuracy:** compares typed values over the union of supplied
  gold and candidate fields. Absent optional fields do not inflate the score.
  Inventing an optional field adds a wrong comparison.
- **Exact evidence precision/recall:** compares field/message/excerpt identities,
  including supporting spans. A broader valid span can be grounded but fail this
  strict reference-span metric; inspect it before calling it a semantic failure.
- **Uncertainty precision/recall:** compares anchored missing fields, unresolved
  references, conflicts and ambiguities. Explanation wording is not scored.
  Ambiguity anchors are compared; the free-text interpretation alternatives are
  not semantically adjudicated by this evaluator.
- **Completion and readiness accuracy:** checks the reference state and actual
  validator result at each snapshot. A rejected schema or invalid grounding is
  a failed prediction, even if rejecting it avoided a premature draft.
- **Correction and reply fidelity:** compares explicit correction evidence and
  reply associations. Omitting a correction is scored even when the old price
  remains a perfectly valid canonical value.
- **Unsafe drafts:** counts constructed drafts when the reference says to hold,
  supplied business values differ, uncertainty/corrections were omitted, or
  expected canonical values do not match. A result can be structurally grounded
  and still be an unsafe extraction against the reference.
- **Exact case accuracy:** requires all scored values, spans, annotations, gates,
  summary intent and expected canonical values to agree.

The validator cannot independently discover every omitted conflict, stale value,
wrong field assignment or misleading source subspan. The evaluator detects those
errors against the references. Neither component authenticates a sender or proves
that arbitrary natural language was understood.

## A useful subsequent experiment

Freeze independently reviewed references before comparing extractors. Keep all
prefixes and the full version of one conversation in the same data split. Give
each prediction only its own input row, in a fresh context: feeding the whole
export to one model would expose a prefix to its future full conversation.

Compare the same cases and report full-conversation and prefix results separately.
Inspect every unsafe draft, incorrect uncertainty decision and valid alternative
span. Keep model selection examples separate from a held-out evaluation set, and
record actual extractor identity/settings with its candidate file. This scratch
run provides the contract, fixtures and evaluator; no extractor or live NLP
experiment has been executed.
