# Single-order intake: plan reconciliation — 2026-10-28

This is the implementation owner's comparison, not the independent review result.
A bounded independent alignment review has been published; final acceptance
remains pending. The current published target is application
`446180dc81181e2f1e464d9a3319ceb3925b3561` on `codex/single-order-intake`
(strict decoder follow-up to `6c8c784`).
The initial paired host/handoff was published at workspace `88c6cfe`. Workspace
coordination itself does not change application code; the separately recorded
strict decoder follow-up supplies the current application target.

Shared-main coordination `c3ab2a4` identifies the
[plan at workspace 16d2613](https://github.com/haf330/WASEL-workspace/blob/16d26130fb926602ed11aba799b04d6a08331eac/experiments/stage2-span-grounding/INTEGRATION_PLAN.md).
That plan was not included in our recorded pre-implementation reconciliation.
The completed reviewer and earlier span experiment were known dependencies;
knowing them did not establish that this newer plan had been reconciled.
Intention `6c7e289` precedes this comparison. Only shared-main coordination records
are being merged. The separate plan/experiment branch is not merged or copied.

## Which decisions control

The owner's newer natural-chat approval agreement in reservation `891d4e5`
supersedes the plan's proposed approval deferral. Existing accepted one-tool,
code-readiness, partial-acceptance, invalid-correction, contextual address challenge,
explicit-no-more-detail fallback and stable-acknowledgement decisions remain.
The plan does not itself establish a new company rule, authorize real data/calls,
or make every proposed mechanism an accepted product contract.

The current artifact is a narrow invented-data local composition. It is not
contract-complete against all the plan's proposed hardening criteria and is not
production-ready natural-language intake. Green dashboard composition status
must not be interpreted as passing those broader gates.

## Code and evidence compared with the plan

| Area | Current application/host evidence | Limit or unresolved work |
| --- | --- | --- |
| Trusted operation context | `Intake(account)` validates supplied account/default records; model fields cannot replace identity/defaults. `SingleOrderConversation` uses trusted recipient/conversation. | No real authentication, account lookup, active-operation router or live channel association. Host must serialize turns. |
| Verbatim evidence | Incoming-message membership and exact excerpt substring are checked before applying changes. Full accepted excerpts and proposed normalized values stay in memory/trace. | Substring membership does not prove field meaning, normalized-value derivation, span uniqueness, omitted details or semantic conflict detection. No claim that it does. |
| Numeric normalization and scale | Existing exact-amount validation refuses an unchanged float, but the proposal union at target `6c8c784` first coerces integral `1.0` to integer `1`. This decoder bug was reproduced during reconciliation and fixed separately at `446180d` with strict scalar types and three decoder regressions. Accepted proposed decimal text, including trailing zeros, survives canonical serialization/check fingerprints. | Code does not derive that text/scale from the quoted merchant numeric token. A wrong but schema-valid model amount or an equivalent value with changed scale can pass. Source-to-normalized validation and its supported language/conversion rules are not implemented; this is a substantive acceptance gap, not company validation evidence. |
| Independent partial updates / invalid correction | Existing host assertions and new connected tests retain valid siblings and block an invalid replacement even with an old valid reference value. Valid resolution/restoration refreshes checking/review. | Correction intent and dependent semantic issues are still interpreted by the model. No independent old/new/signal span chain is validated. |
| Same-message correction | One final selected field change can be represented in a proposal; there is no strictly-later-message rule. Duplicate changes to one field are refused. | No independently verified within-message old/new span ordering or repeated-span disambiguation; no live probe establishes this behavior. Do not claim the separate prototype's tests cover this reducer. |
| Conflicts / reply references / negation | Reported semantic issues hold readiness and cannot disappear by omission. Original address and clarification wording are retained. | The model can omit a conflict or cite a grounded stale value. No actual reply-target metadata API or bounded negation/attachment validator is implemented. Foreign/nonverbatim evidence rejection does not cover those semantic errors. |
| Completion / incomplete input | Code retains completion for requested follow-up details and holds collecting/cancelled/unclear/pending interpretation. Explicit continuation revokes completion. | Interpretation itself needs owner-authored full/prefix evaluation. The three probes are not that acceptance set. Required-field clear is refused/held; optional clear exists for typed direct proposals but not the portable model schema. |
| Stale/duplicate result binding | Unique message IDs and a code-owned monotonic turn token refuse older or already-applied results. The local host serializes requests; review/check fingerprints bind exact complete inputs. | No versioned extraction envelope/full-input fingerprint, proposal ID, or idempotent proposal replay protocol. Duplicate `apply` is a refusal, not an idempotent replay response. Scope is the serialized host, not an arbitrary concurrent extraction service. |
| Address challenge / review advisory | Contextual adequacy and evidenced explicit inability after a question gate readiness; `address_review` remains separate in state. The local supplied geography preserves insufficient-address review. | `address_challenged` records a returned question opportunity, not verified wording or an exact question-reference chain. Geographic truth, general LLM adequacy judgment and operations delivery are unverified. |
| Canonical blocking | Known missing/invalid/semantic/completion/address/processing gates precede construction. Existing canonical validators check the proposed complete values and surface errors. | Canonical validation cannot discover an omitted source conflict or wrong normalized amount that otherwise meets its schema. A valid draft is not proof of interpretation correctness. |
| Checking / review / approval | Actual checker/reviewer composition, exact summary, code-owned actor/event context, pre-turn summary binding, stale/refused/mixed-edit guards and correction/reconfirmation tests. Unknown sends are not silently resent. | No real channel authority/delivery. Model approval interpretation is a narrow owner-approved extension; the older plan's approval-only deferral is superseded, not silently implemented as a blocker. |
| Retention / geographic pause / exclusions | Transient partial state and review store; explicit host export; no creation dependency. Geographic/provider/prompt/evaluation files and ledger remain unchanged. | T001 and real-data permission unresolved. Submission/recovery, batches and live company/channel integration remain separate. |

## What was actually run

Original application target `6c8c784`: 22 connected tests, 315 locally selected affected tests,
51 workspace host assertions, Ruff, eleven README Python examples and package
build. Remote CI passed both Python versions for that target. Three actual model
proposal/reply probes used owner wording: `proceed`, `perfect`, `Beirut`. Approval
and acknowledgement were tested against a directly seeded existing invented
complete record. No broad language accuracy or full conversational extraction
acceptance is inferred. Later send/event/refused-edit refinements have offline
regressions; the prompt did not change.

The plan reports 547 offline tests, 159 reference snapshots and 12 detected
wrong-output controls on its own branch. This checkout contains the earlier
366-test experiment, which was verified after the earlier workspace merge.
Those are different artifacts and neither count measures our extraction model's
accuracy. Current `446180d` adds three decoder regressions (25 connected/318 affected
local tests total), with lint/README/build checks passing. No extra model/provider/company call or geographic evaluation was made
for this reconciliation or parser fix. No new merchant conversation dataset was authored.

## Release and coordination boundary

The target is available for the assigned independent review. This comparison does
not declare that review complete, contact another chat, or create a monitor.
Any resulting product fixes must keep the one-owner reservation and agreed scope.

Before broader intake acceptance, reconcile the explicit source-normalization,
correction/reference/negation and extraction-binding mechanisms with the owner;
separate already accepted outcomes from implementation proposals. Use independently
reviewed owner-authored inputs/expected outcomes for actual model predictions,
with full and prefix denominators and a settled unsafe-handoff gate/budget. Do
not replace those with the plan's reference replays or our three wiring probes.
No extra permission or broader quality target is assumed by this document.

## Bounded review received and reproduced on current target

The independent review is published on workspace `eced926` in
[INTAKE_ALIGNMENT_REVIEW.md](https://github.com/haf330/WASEL-workspace/blob/eced926336008c97ddca42d411ac00831bb830ce/experiments/stage2-span-grounding/INTAKE_ALIGNMENT_REVIEW.md).
Its reusable read-only probe was inspected, exported only into ignored scratch
and executed against current `446180d` source with network forbidden. The existing
`c06` control reaches ready as expected. Both deliberate mutations still reach
ready: `order_price="999"` against source `18.4500`, and `fragile=true` using a
clipped negated phrase. The probe exits 1 with unsafe_ready_count 2. These are
confirmed open validation findings, not measured extraction errors. No new
conversation was authored, no product code changed and no model call ran.

The owner understood the examples, questioned blanket holds for unfamiliar
wording, and then proposed a separate final semantic reflection call. Neither
the strict nor softer deterministic source-check proposal has been accepted.
The reflection alternative is also under discussion; see the current decision
ledger. Do not claim these negative controls pass or infer a new clarification
policy. The green dashboard item describes local wiring only; broader intake
acceptance stays incomplete.
