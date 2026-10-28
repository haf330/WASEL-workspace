# Independent intake reconciliation review — 28 October 2026

Reviewed application **`446180dc81181e2f1e464d9a3319ceb3925b3561`**, the fetched
`codex/single-order-intake` head. Owner reconciliation:
[workspace `dcfd205`](https://github.com/haf330/WASEL-workspace/blob/dcfd205b78cef01a4e0dc39b9c06e1314fa8ad48/latest/single_order_intake_plan_reconciliation.md).
Pre-work intention: `164b7d7`. Review branch: `codex/order-review-confirmation`,
starting at `eced926`. Both origins were refreshed before review.

Application main is still `03fb2e61510b744e8efb06b73d97ce790b79d8c0`; intake is
three commits ahead, including the separate reviewer dependency. The application
checkout remains clean at `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`. Workspace
main remains `c3ab2a4`. No checkout switch or branch integration occurred.

## Outcome and acknowledgment

**Neither original finding closes.** The unchanged alignment probe again returns
one ready reference control and two unsafe-ready manual proposals, exit **1**:
`c06` accepts price `999` citing `18.4500`; `r06` accepts `fragile=true` from clipped
`قابل للكسر` although the complete negated reference is false.

The criterion comparison is now published, superseding acknowledgment/mapping
pending at `6c7e289`. It explicitly recognizes source/normalized-value and scale,
negation, actual reply metadata, correction-chain and extraction-binding limits.
It covers the classes of our findings but does not name/dispose of the exact
`999` and `r06` probes. These are acknowledged gaps, **not approved waivers or
completed fixes**. Broader language acceptance remains incomplete. The comparison
targets `6c8c784`; this review separately checks its subsequent `446180d` fix.

That fix closes the additional integral-float decoder defect: `Change.value`
uses strict scalar types. All three current price/weight/count regressions fail
against exported `6c8c784` with “DID NOT RAISE ValidationError” and pass against
`446180d`. It does not connect a valid string/Boolean to its source meaning.

The newer accepted natural-chat approval agreement supersedes the integration
plan's older approval deferral. No blanket adoption of every experimental
mechanism, or authorization to defer accepted safe behavior, follows from it.
Implementation stays with reservation `891d4e5`; this chat owns independent review.

## Acceptance matrix

Read “verified” as the stated offline contract only. [S] is current intake state,
[C] the connected coordinator, [T] its exported regression file, [P] the preserved
plan's validation/acceptance criteria, and [R] the new independent reference probes.
Evidence is tied to the reviewed SHA, rather than to application main.

| Relevant criterion / status | Implementation and verification | Explicit gap or disposition |
| --- | --- | --- |
| Accepted: one proposal, trusted context/defaults, code readiness — verified locally | [S] `Proposal`, `Intake.__init__`, `snapshot`; [T] defaults/protected-field/missing-input tests | Supplied identity is not authentication; host serializes turns. One tool permits proposal and reply phases, not a separate intent/readiness tool. |
| Accepted: actual incoming verbatim evidence — verified traceability | [S] `check_evidence`; [R] unknown, nonverbatim and outgoing evidence refused before mutation | Membership is not field meaning, uniqueness, supported normalization or complete extraction. |
| Accepted: exact money and safe grounded values — partial; both original findings open | [S] `Change`, `normalize`; [T] three float regressions; [R] preserves proposed `18.4500`; original alignment probe reproduces `999` and clipped negation | [R] equivalent proposal `18.45` also passes against source `18.4500`. No source-derived scale or bounded negation guard. Owner acknowledges these categories; no fix/waiver established. |
| Accepted: independent updates and invalid corrections cannot fall back — verified typed transitions | [S] `invalid`/`semantic` maps; [R] `c09` retains old phone as history, accepts valid currency sibling, survives completion/omission and attempted semantic waiver, then accepts a valid replacement without new completion; `c30` invalid optional count survives later date/map details and completion | Proposals were supplied manually. Correct interpretation of a real correction/restoration is unverified. [T] also gates old approval on invalid correction. |
| Accepted: conflict/uncertainty hold; [P] correction-chain/same-message criteria — partial | [S] rejects different “addition”, duplicate field operations; reported issues persist; [R] uncertain `c29` holds review | A model can omit conflict or label a stale value as a correction. No old/new/signal chain, unique within-message ordering or repeated-span regression. Same-message final-value representation alone is insufficient evidence. |
| [P] actual reply-target existence/direction/chronology — open plan gap | [C] `begin_turn(message_id, text, occurred_at=...)` has no reply-target input; [R] verifies API absence; preserved `r10` has an obsolete-summary reply | Current summary UUID/fingerprint correlation is implemented separately. Actual `reply_to_message_id` support is absent, explicitly acknowledged. No product-approved adoption/deferment decision is established here. |
| Accepted: explicit completion, pause/cancel, processing and clarification gates — verified given intent labels | [S] `complete`/`cancelled`/`intent_unclear`/`interpretation_pending`; [R] `r01`/`r12` continuation revokes completion, cancellation is terminal, pending blocks, no-op and valid detail repair preserve completion | [R] deliberately labeling the existing pause as `finished` still produces readiness. There is no independent language/intent guarantee or silence-triggered completion. |
| Accepted: address challenge and explicit inability fallback — partial evidence | [S] `address_quality`, `address_challenged`, separate `address_review`; [T] broad address blocks checking; runtime instructions require useful detail and communicated insufficiency | Marker records an opportunity, not exact question/answer binding or verified wording. Owner reports 51 host assertions/three narrow model probes; neither was rerun here. General address judgment and delivered operations review are unverified. |
| Accepted: block known issues before usable canonical/checking output — verified within known gates | [S] `snapshot` only constructs after missing/issue/completion gates; [R] invalid/pending/cancel/unclear states yield no usable draft; [T] automatic checking, company block, unresolved geography and interruption tests | Canonical validity cannot discover omitted semantic blockers. No creation dependency. Supplied unresolved geography is nonblocking; company blocking prevents summary/confirmation. |
| Accepted: stale/duplicate results and stable acknowledgments — verified serialized-host scope | [C] code-owned monotonic turn and pending flag; [T] stale/duplicate, acknowledgment, current-message and event-time regressions | Full extraction-input fingerprint/version/proposal-ID/idempotent replay protocol from [P] is not implemented. Duplicate apply is refusal. Stronger envelope design remains a proposal, not a silently accepted requirement. |
| Accepted revised scope: current full-summary approval/correction binding — verified synthetic correlation | [C] captures pre-turn review, checks current summary fingerprint/reference and actor/event; [T] completion cannot approve its own summary, old references/current-evidence/event-time/mixed/refused edits; [R] `r09` approval, `r08` new summary without approval, invalid `r11`/uncertain `c29` holds | No real channel sender authority, reply-target association, human viewing or language accuracy is established. Approval is merchant confirmation, not company creation. Unknown/failed send tests prohibit automatic resend. |
| Accepted: transient incomplete data, preserved geography/T001 — unchanged boundary | In-memory intake and `TransientOrderReviews`, explicit export; no application/ledger/provider/evaluation edits | T001 and real-data permission remain unresolved. No live service, submission/recovery, batch or retention policy is added. |

## Proposed mechanisms, kept separate from accepted outcomes

The experiment's flat 15-slot snapshot, supporting spans, bounded floor rewrite,
small normalization vocabulary, correction old/new/signal records and bounded
negation recognizer are candidate mechanisms. The application independently uses
canonical fields, evidence-bearing changes and a partial reducer. Exact module
layout or copying the experiment is not required for acceptance. Preserving the
merchant's meaning/detail and safely holding ambiguity remains the outcome to
verify. Split instructions/floor rewriting have no corresponding independent
application regression established in this increment.

Versioned extraction envelopes, full-input fingerprints, proposal IDs and replay
semantics are additional hardening proposals beyond the verified serialized-host
turn guard. Native reply metadata and broader normalization/semantic guards need
explicit disposition before claiming the matching [P] gates. Typed optional null
clears exist, but the portable tool schema exposes strings only; conversational
optional deletion remains a documented gap, not an approved blanket deferral.

No Makeen reproduction, complete language understanding or extraction accuracy is
claimed. The original research-methodology uncertainty is unchanged; this increment
does not re-verify the paper or infer domain transfer from reference replay.

## Reproduction and verification

Use the existing application development environment. Export the complete exact
commit under ignored scratch, without changing the application checkout:

```powershell
git -C WASEL archive --format=zip --output=../scratch/stage2-span-grounding/intake-446180d-review.zip 446180dc81181e2f1e464d9a3319ceb3925b3561
Expand-Archive -LiteralPath scratch/stage2-span-grounding/intake-446180d-review.zip -DestinationPath scratch/stage2-span-grounding/intake-446180d-review
python -B experiments/stage2-span-grounding/review_intake_alignment.py --application-src scratch/stage2-span-grounding/intake-446180d-review/src
python -B experiments/stage2-span-grounding/review_intake_reconciliation.py --application-src scratch/stage2-span-grounding/intake-446180d-review/src
```

The original probe exits **1** for two reproduced gaps. The companion exits **0**
for **21 checked assertions: 18 supported contract observations and three explicit
limitations** (reply API absence, misclassified pause, source scale). Its success
does not mean all acceptance criteria pass. It uses original reference texts and
prefixes, direct reducer proposals and actual checker/reviewer with inline supplied
ports/recording messaging. It blocks socket connections and DNS and creates no
event loop. The summary checks do not import original reply metadata into an API
that lacks it. No replacement merchant text is authored.

Separately, **25 exported application integration tests pass** on Python 3.12.10 /
Pydantic 2.14.1 / pytest 9.1.1. The ignored runner imports the exported package,
uses the export as its working directory and runs only
`tests/integration/test_single_order_intake.py`. External connects/DNS are blocked;
only Windows' standard-library event-loop socket pair is allowed. Initial
guard/sandbox attempts failed or stalled at event-loop setup; the socket-enabled
run passes. The three float regressions independently fail against the older exported source.
No geographic test/evaluation or full product-suite/CI run is claimed here.

The preserved **547 tests**, **159/159 reference replay** and **12/12 detected
wrong-output controls** pass against the unchanged review checkout `ecb8765`;
experiment Ruff lint/format passes. These checks establish
the existing harness, not extraction accuracy. Generated exports/reports remain
ignored. Product README and all three living documents were reviewed; only their
workspace review status needs updating. Dashboard inventory remains this branch's
26/58; the owner's separate 27/59 narrow-composition inventory is not merged.

## Smallest next implementation action

The next independent increment supplies a [focused executable price pack](SOURCE_PRICE_ACCEPTANCE.md)
for this action: two positive controls, three failing source/scale variants, five
working evidence/parser guards and a separately proposed token-boundary hold.
No newer application SHA or product fix is included in that review increment.

Keep the existing owner. Add one bounded source-price normalization check for
supported numeric tokens: derive/preserve `18.4500`, reject/hold `999` citing that
token and hold unsupported forms. Add those regressions beside the strict-float
tests, then publish a new exact application SHA for rerun. Clipped fragility
negation remains the next separate open finding; it must not close on a numeric
fix. No new model call or evaluation budget is needed for that contract slice.

[S]: https://github.com/haf330/WASEL/blob/446180dc81181e2f1e464d9a3319ceb3925b3561/src/wasel_core/intake/state.py
[C]: https://github.com/haf330/WASEL/blob/446180dc81181e2f1e464d9a3319ceb3925b3561/src/wasel_core/intake/review.py
[T]: https://github.com/haf330/WASEL/blob/446180dc81181e2f1e464d9a3319ceb3925b3561/tests/integration/test_single_order_intake.py
[P]: INTEGRATION_PLAN.md
[R]: review_intake_reconciliation.py
