# Natural-language WhatsApp integration plan — 28 October 2026

Status: workspace review and offline integration evidence only. Application files
are unchanged. `wa-intake` and `wa-summary` remain incomplete. This plan does not
authorize calls, resolve T001, reserve product ownership, or integrate a branch.

Current reconciliation: the implementation owner's criterion comparison is
published at workspace `dcfd205`; the [independent acceptance matrix](INTAKE_RECONCILIATION_REVIEW.md)
reviews application `446180d`. Both original grounding findings remain open.
The newer owner-approved contextual natural confirmation scope supersedes this
plan's older approval deferral; its other proposed mechanisms are not automatically
accepted product requirements. Historical baselines and proposal wording below
remain identifiable; the matrix records current code, evidence and gaps.

## Recommendation and checked baseline

Use the experiment as a source-grounded proposal/validation design, not as a
parser to copy into production. Integration foundation: **7/10**. Its dual
representation, conservative gates and reference evaluator are useful. The main
gaps are incremental partial updates, invalid-correction state, address adequacy,
real summary association, bounded model execution and independent extraction
evaluation. Those gaps prevent calling it a working natural-language workflow.

Two implementation details also need adaptation. The prototype orders corrections
by message position and rejects old/new spans in the same message; the product
must accept a clear within-message correction when unique source spans establish
its meaning/order, or ask when that cannot be established. Decimal normalization
compares numeric equality, which does not enforce stored decimal scale. Derive
the stored exact representation deterministically from supported source
normalization rather than accepting arbitrary equivalent model representations;
existing approval/check fingerprints distinguish stored decimal strings. Current
passing reference records do not establish either extension.

Both established origins were fetched. Neither checkout was switched or merged.
The starting workspace checkout was `9767a78d1c030a30fd2e05f1596e85b3c9344677`
on `codex/order-review-confirmation`; fetched workspace main is
`b91d9d0403585a8bed9f3cd13257f4a9001ad854`. Their tracked trees matched before
this increment. Local workspace `main` is older (`30092d1`), so comparisons use
`origin/main`, not that stale local branch. Intention commit `c63470c` precedes
this plan and harness.

Application main is `03fb2e61510b744e8efb06b73d97ce790b79d8c0` (shared checking).
The unchanged application checkout is
`ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`, one commit ahead, on
`codex/order-review-confirmation`. Its 13-file addition supplies `OrderReviewer`,
`SummaryReply`, summary rendering, durable review state and schema v3. **It has
not reached application main.** This harness imports only main-available core
contracts; future reviewer wiring requires that separate dependency first.

## The two remaining workspace branches

Compared committed changes with `git diff origin/main...origin/<branch>` and
read the relevant decision/specification/handoff/intention additions. Both fork
from `820d552`; a three-dot comparison isolates branch work and avoids treating
main's newer experiment/review records as branch deletions. No branch was merged.

| Workspace branch / checked head | Relevant differences from main | Consequence for this plan |
| --- | --- | --- |
| `codex/single-order-intake-discussion` / `f63fb2a809947f33edf6417179e9912af5121c7a` | Seven documentation files, +235/-1 lines; `single_order_intake_spec.md`, 82 decision-ledger lines, living documents/handoff and intentions. Latest commit reserves a local `experiments/intake-playground` experiment; no playground source is in this checked branch. | Preserve one `propose_order_changes` tool, automatic code readiness, partial independent acceptance, invalid-replacement holds, source references and owner-authored messages. Coordinate with that owner before product work; do not create a competing agent loop or copy its unimplemented intention as a capability. |
| `codex/stage1-live-verification` / `6488c774164eea0436a2a0de3a9bce04bb0dbb65` | Sixteen documentation/dashboard/research/reference files, +1027/-23 lines. Records application geography task `6f2d275`, actual development pilot outcomes, unverified final candidates and the owner-directed hold. | Preserve paused resolver/provider/prompt/evaluation ownership and the existing ledger. Use supplied geographic results behind the existing port. Stage 1 acceptance, real company mappings and operational claims remain incomplete. |

The intake branch's later accepted address guidance qualifies older blanket
no-clarification wording: ask about an unclear intended destination; absent
internal branch/route assignments alone do not require merchant questioning.
Expect identifiable city/town/area and useful destination detail contextually;
landmark/building/directions can substitute for a named street. After a question,
an explicit statement that the merchant cannot supply more useful detail allows
progression with insufficiency communicated and unresolved-address review kept.
Silence, a fixed attempt count and component presence do not establish that state.
This is accepted future intake behavior, not a new rule invented by this review.

The same branch records owner-led prompt/loop review, model/evaluation choices and
an initial separate US$2 intake ceiling; its latest intention additionally records
approval of a selected endpoint for the playground. This task's explicit no-call
instruction controls here. No endpoint metadata, credentials or budget ledger was
read or used. Recheck latest decisions and ownership before later paid work.

## Smallest useful following application slice

Implement **one merchant-entered order, memory-only proposals and readiness**, plus
a conservative summary-correction handoff seam. Input is actual scoped text
messages and trusted operation-start context; output is accepted/pending/rejected
changes, current state/issues and, only when eligible, the existing
`OrderCheckRequest`. Preserve the canonical schema and shared checker.

Deliver the deterministic reducer/contracts first and label that result contract
integration only. A later approved extractor adapter and actual owner-supplied
conversations must establish language behavior before marking `wa-intake` done.
Pure approval interpretation and trusted channel confirmation wiring remain a
separate `wa-summary` step; do not expand the intake branch's exclusion of
confirmation interpretation silently. The following slice may route an annotated
approval to `review_required`, but must never mint confirmation from that label.

No live WhatsApp endpoint, staff-entry extension, durable incomplete intake,
company creation/lookup/recovery, batch, new orchestration framework, geographic
tuning or company policy invention is needed. T001 stays open. Local incomplete
state disappears at session reset; do not add a database table or automatic raw
conversation export. Reuse owner-entered playground conversations when explicitly
exported/reviewed; do not generate replacement merchant datasets.

## Extraction interface and authority

Proposed internal interface: `IntakeExtractionPort.propose(IntakeExtractionRequest)
-> IntakeProposal`. It drives the already agreed single model-facing operation
`propose_order_changes`; it is not a second intent or readiness tool.

| Surface | Required contents / ownership |
| --- | --- |
| Request, built by code | Schema version; operation (`wa-intake` / `wa-summary`); conversation/draft identity; revision and full-input fingerprint; ordered actual `ConversationMessage` records with direction, time and real reply metadata; current accepted slots/provenance; pending issues and code readiness; trusted account/default provenance. Include only available prefix messages. |
| Summary context, built by code | Current complete reviewed order, review revision, summary internal reference/fingerprint and trusted association to channel message ID, recipient/conversation and actor. Missing association means hold. Do not let the model designate the active summary. |
| One proposal, untrusted | Schema version, expected revision/fingerprint, proposal ID; zero or more independent field operations; addition/explicit correction/optional clear semantics; verbatim evidence and typed normalized values; correction old/new/signal references; unresolved conflicts/references/ambiguities; whole-message intent with evidence. Intent-only proposals are valid. |
| Reducer result, built by code | Accepted/refused/pending operation IDs with stable reasons; latest accepted details and provenance; persistent pending invalid replacements; outstanding issues; completion/cancellation; address clarification state; new revision and readiness. Model-authored `ready`, context replacement or check results are forbidden. |

For this first slice, retain the experiment's 15 typed business slots and its
source-message/excerpt/normalized-value triples as the **materialized internal
snapshot**. `floor` and `delivery_instructions` are intermediate slots mapped to
preserved original/current clarified address, not new canonical columns. Omitted
proposal fields mean unchanged, not absent. An explicit optional clear must cite
the merchant request; required-field removal creates a missing-field gate.

Make each accepted proposal conditional on its exact current revision and input
fingerprint, including message text/reply links, accepted state/issues, defaults
and active summary. Reject stale results before mutation or draft construction.
Replay the same proposal ID/fingerprint as an idempotent no-op; changed content
under an existing ID is refused. This is concurrency/duplicate protection, not
proof of actor authority or semantic accuracy. Keep it in memory in this slice.

## Validation boundary and clarification behavior

1. **Trusted request first.** Validate account/merchant/actor/entry/channel scope,
   applicable defaults and conversation membership. The extractor cannot change
   identities, country, UUIDs, timestamps, defaults, summary identity or routing.
   The prototype hardcodes merchant entry; staff support needs an explicit later
   mapping rather than silently relabelling staff as merchants.
2. **Schema and binding.** Revalidate nested/copied model instances, unknown fields,
   exact decimals and all-or-none triples. Reject malformed or stale proposals
   without changing state. Contract/transport failures belong to the adapter loop;
   do not ask the merchant to fix malformed model JSON or invent a fallback value.
3. **Evidence before normalization.** Every supplied value/correction must cite an
   incoming message in this conversation and an exact code-point substring. Keep
   original text unchanged; do not translate, trim or normalize it before checking
   the quote. Outgoing questions/summaries may be reference targets, never business
   evidence. Quote a complete clause when repeated text makes the intended span
   uncertain. A substring establishes traceability, not the field's meaning.
4. **Typed business values.** Normalize phones using the supplied region and
   exact numeric mass/price using Decimal strings. Preserve `18.4500`; never use
   float or confuse delivery fee, COD, currency and mass. Explicit supported
   currency wins over trusted defaults. Defaults have code provenance, not fake
   merchant spans; parcel count one remains the existing canonical default.
   Preserve instruction/address wording and ordered fragments. The experiment's
   tiny price/date/currency vocabulary is deliberately incomplete; unsupported
   normalization is a pending field, not permission to guess. Relative dates need
   an explicit trusted date/timezone policy or clarification; none exists here.
5. **Corrections and independent updates.** A clear replacement needs old evidence,
   new evidence and an explicit correction signal, with a continuous chain and
   current selection equal to its last valid replacement. Recency alone never
   resolves a conflict. Accept independent valid operations; hold dependent ones.
   If a replacement is invalid, retain the old value only as history, set a
   blocking pending correction, and ask for a valid replacement or explicit
   restoration. Do not silently use the old value. A model's empty issue list or
   a later unrelated valid change cannot erase that code-owned gate.
   For same-message corrections, use unique verbatim span positions and the
   correction clause; do not reuse the prototype's strictly-later-message rule.
   Repeated/unclear spans need a broader quote or clarification.
6. **Reply references and negation.** Check actual `reply_to_message_id`, prior
   target existence/direction and chronology; do not infer a target from proximity
   or quoted prose. An unresolved pronoun/reply stays unresolved. Preserve full
   Arabic/Arabizi/English negated instructions and fragility values. Existing
   bounded checks catch `span_cuts_negation`, but do not prove clause meaning,
   negation scope, attachment, double negation or omitted instructions. Ambiguous
   meaning requires a focused merchant question and semantic evaluation.
7. **Intent and completion.** Interpret details and intent together; one combined
   proposal, no separate classifier call. Explicit natural-language completion is
   required; elapsed time, inactivity, a bare acknowledgment or an extractor
   `ready=true` is insufficient. Pause revokes completion. Cancellation closes
   this operation. An unknown later message holds readiness pending interpretation.
   A supported answer to a requested clarification may reuse prior completion;
   do not demand another completion signal. A subsequent genuine pause requires
   new completion. Completion is never approval.
8. **Address clarification before handoff.** Track `adequate`, `needs_detail`, or
   `explicit_no_more_detail_after_question` as interpreted, evidenced state, not
   word-count or mandatory-component rules. Retain the question and explicit
   inability references and communicate insufficiency before fallback progression.
   The experiment has no such state yet. Its nonempty canonical address alone
   cannot satisfy this accepted behavior. Keep unresolved-address review through
   the handoff even if a later geographic result appears resolved; the existing
   check result derives review only from geography, so this intake advisory must
   remain separate in workflow state. Actual operations delivery is later work.
9. **Automatic readiness and errors.** Recompute after accepted data or intent
   changes, and supply state/findings on every turn. Before completion, collect
   naturally; after completion, ask concise questions only about blocking details.
   Never discard independent valid details. Expose canonical validation failures
   as field issues; malformed evidence is an extractor-contract rejection. Only
   then attempt existing canonical construction with trusted metadata/defaults.
   Its validation failure yields no usable draft. Never substitute placeholders.

### Conditions that must prevent a usable canonical draft

| Condition | Boundary response |
| --- | --- |
| Invalid request/account/default scope; stale revision/fingerprint; duplicate/foreign/out-of-order messages | Refuse request/proposal before canonical construction; preserve prior state. |
| Invalid schema/triples, unknown source, nonverbatim excerpt, unsupported/mismatched normalization, clipped negation | Refuse the proposal or hold the affected operation; no ready handoff. |
| Missing required detail or nonzero price without explicit/known default currency | Clarify after completion; keep independent accepted fields. |
| Unresolved source conflicts, correction chains, reply/pronoun targets or intent ambiguity | Clarify; do not choose the latest value automatically. |
| Invalid explicit correction, including an optional field with an old valid value | Keep prior value as history and the pending replacement as a blocker until merchant resolution. |
| Collecting, paused, cancelled or uncertain completion; unclassified later message | Hold/cancel; silence cannot clear the gate. |
| Unclear address before question, or no evidenced explicit inability after question | Ask for useful destination detail; the accepted communicated fallback is the only exception here. |
| Summary missing/stale association, ambiguous/cancel reply, pure approval, or correction without usable replacement details | No new draft from that reply. Route pure correlated approval only toward the existing review workflow, subject to its own trusted evidence and current checks. |
| Invalid canonical phone, money/count/weight, URL, name or timestamp consistency | Canonical validation refuses construction; translate to field feedback, not default repair. |

Company rejection/unavailability and geographic review occur **after** a complete
draft exists. They are not missing-field gates. Company blocking prevents the
review/submission flow; unresolved/failed geography alone remains nonblocking.
Do not call successful canonical construction, `ready_for_checking`, or a passing
company report approval or creation authority.

## `wa-summary` handoff

Load actual current review state from the separate reviewer dependency. For a
business correction (even with approval words), invalidate review/checks through
the existing correction path immediately, retain incomplete corrected details in
memory, and run the same reducer/clarification boundary. Do not leave old approval
usable while an invalid replacement is pending. Once a complete corrected request
exists, use `OrderReviewer.recheck(key, checker, request=...)`, then
`send_summary(key)` and require new approval. Inspect the current exact method
signature when implementing; no direct review-store rewrite is proposed.

For pure approval, keep the classification separate from authorization. The
trusted integration must establish actor, recipient/conversation, current summary
reference/fingerprint and event evidence before making `SummaryReply(decision=
"confirm")` and invoking `apply_reply`. A channel message ID string alone cannot
stand in for the review's UUID/fingerprint; maintain a trusted association. Missing
or obsolete association holds. No mandatory read receipt or extra merchant
submission step is introduced. Ambiguous/mixed replies must not confirm. This
task implements neither that interpretation nor that trusted association.

## Offline integration evidence added here

`stage2_integration_boundary.py` supplies a **full-snapshot experimental seam**:
`ExtractionSnapshot`, `ExtractionEnvelope`, a protocol without implementation,
and `evaluate_candidate`. It binds schema/version and full inputs, validates
account/default agreement, runs existing grounding and canonical checks, and
constructs a real `OrderCheckRequest` only when eligible. Approval returns
`review_required` without a draft or confirmation. It has no reducer, persistent
pending corrections, address-adequacy state, trusted summary adapter, model,
outbound messages, storage or port calls.

The added tests replay the 159 preserved records (42 full + 117 correlated
prefixes), test stale revisions/message bodies/reply links/draft IDs/defaults and
context injection, and spy on blocked canonical construction. They execute the
actual `OrderChecker` with supplied in-process geography and company ports, proving
nonblocking geographic review stays distinct from company unavailability. Exact
money and changed-input report binding are checked. Network/DNS are disabled by
the shared autouse fixture. No new merchant conversations were generated.

Two negative controls deliberately demonstrate the semantic limit: an omitted
conflict and stale-but-grounded price can still reach checking, while the separate
reference evaluator flags them as unsafe drafts. Preserve this evidence; do not
advertise the boundary as eliminating semantic mistakes. The original 12 mutation
controls remain evaluator checks, not 12 extraction successes.

Verified on Python 3.12.10 / Pydantic 2.14.1 / pytest 9.1.1: **547 tests**
(366 preserved + 181 boundary), Ruff lint/format with `WASEL/pyproject.toml`,
159/159 reference replays and 12/12 detected wrong-output controls. Separately,
all 181 boundary tests pass using source exported from application main
`03fb2e6` into ignored `scratch/stage2-span-grounding/application-main/`;
the checkout stays at `ecb8765`. This verifies the adapter's main-compatible
contract seam, not reviewer availability on main or model extraction quality.

## Exact proposed application edits for the following increment

These paths are proposals only; no application edit is included in this task.

| Proposed application path | Smallest responsibility |
| --- | --- |
| `src/wasel_core/domain/intake_proposals.py` (new) | Evidence/typed field-operation/proposal/state/issue/readiness records; revision binding; explicit pending invalid replacement and address advisory. Reuse existing message/account/canonical types. |
| `src/wasel_core/ports/intake_extraction.py` (new) | One async request/proposal interface; no provider SDK, readiness tool or separate intent classifier. |
| `src/wasel_core/intake/{__init__,reducer,validation}.py` (new) | Memory-only incremental processing, partial acceptance and dependencies, evidence/normalization checks, code-owned issue resolution/completion/readiness and gated canonical/check-request preparation. Adapt audited experiment logic; do not import workspace modules. |
| `src/wasel_core/intake/review_handoff.py` (new, dependency-gated) | Correction invalidation and ready corrected-request handoff to existing reviewer; approval stays `review_required`. Requires separately integrated `ecb8765` functionality; no merge is authorized here. |
| `src/wasel_core/domain/__init__.py`, `src/wasel_core/ports/__init__.py` | Export only the added stable contracts. Existing models/checker/reviewer/SQLite schemas remain unchanged. |
| `tests/unit/test_intake_proposals.py`, `tests/unit/test_intake_reducer.py`, `tests/integration/test_intake_handoff.py` (new) | Acceptance cases below, recording dependencies and actual core contracts. Keep source/reference replay tests separate from future model prediction tests. |
| `docs/intake.md` (new), `README.md` | Document callable contracts, synthetic memory-only limits, verification and outstanding language-accuracy gate. No nonexistent CLI or live capability claim. |

No application provider adapter/prompt is frozen by this plan. Coordinate the
playground's accepted loop/instructions and owner-authored conversations first;
when that adapter is explicitly included, its runtime prompt/settings and actual
prediction tests belong in the application, with separate bounded intake usage
accounting. They must not be copied from the paused geographic resolver.

## Acceptance criteria and release gates

The following slice is contract-complete only when all applicable checks pass:

- Valid evidence survives verbatim alongside exact normalized values/default
  provenance. Wrong scope, outgoing business evidence, invented quotes, floats,
  false unit conversion and invalid reply targets cannot produce a ready draft.
- Valid independent changes survive a rejected sibling; dependent changes remain
  pending. An invalid correction blocks even when the old value is valid, through
  subsequent unrelated turns, until a valid answer or explicit restoration.
- Correction chains, unresolved conflicting values, split address/instructions,
  bounded floor replacement and full negation are preserved. Unsupported language
  is held, never silently repaired. Required-field clears hold; optional clears
  require explicit supported intent. Clear same-message corrections must work;
  deterministic numeric normalization must preserve the chosen exact representation
  instead of trusting equal model output with arbitrary scale.
- No canonical construction attempt for known provenance/readiness blockers;
  canonical validation failures return field issues and no usable draft. Check
  zero/nonzero price, absent currency/default, national-phone region, count/weight
  bounds, URL and timestamp failures. Stale/duplicate proposals cannot overwrite
  state or repeat the downstream handoff for the same ready revision.
- Explicit completion, pause revocation, cancellation, ambiguous latest messages
  and clarification continuation behave as specified. A broad address is challenged;
  explicit inability after a question permits only the communicated review path.
- Ready output produces the existing exact `OrderCheckRequest`; check failures stay
  bound to its inputs. Supplied unresolved geography does not block. Company
  blocking does. No creation, confirmation or external service is called by intake.
- With the review dependency available, correction invalidates old checks/approval
  before incomplete work and rechecks/re-summarizes only a complete corrected order.
  Stale/mixed/ambiguous/approval-only annotations never mint new confirmation.
- No durable incomplete data or raw-content logs/automatic export; all demonstrations
  use existing sanitized or owner-supplied invented inputs, without new generated
  replacement conversations. Preserve paused geography files, ledgers and tests.

Language acceptance is a separate incomplete gate. Freeze independently reviewed
owner-supplied inputs/expected values, uncertainty, intent and safe handoffs before
observing model results; keep all versions/prefixes of one conversation in one
split and run each input without future conversation text or gold answers. Report
full-conversation and prefix results separately, with all cases in denominators,
actual model/provider/prompt/settings, invalid outputs, unsupported normalizations,
unsafe drafts/readiness, correction/reference/negation/completion errors, latency
and actual cost. Review broader valid evidence spans rather than automatically
equating strict span mismatch with wrong meaning. Require zero observed unsafe
handoffs on the frozen acceptance set; sample size, noncritical accuracy targets,
repeats and bounded execution/cost limits must be settled before calls. Zero
observed errors is not a guarantee on unseen conversations.

Reference-record replay proves wiring, invariants and evaluator behavior. Actual
natural-language extraction requires real extractor-produced predictions and
reviewed expected outcomes. None ran here. Before application implementation,
refresh refs, resolve ownership with the intake/playground work, establish the
review dependency where needed and publish the required product reservation.
