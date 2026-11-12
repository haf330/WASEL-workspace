# D3: expose undetermined event/time overlap — proposal

Status: **D3-A/B/C approved by the owner on 2026-11-12; implemented offline.**
Source: this chat, “D3-A -> Approve”, “D3-B -> Approve”, “D3-C -> Approve”.
This supersedes the pending status in the original proposal published at `96b4b75`.
P1–P6 retain their original proposal labels; their recommended contract is now
accepted for this isolated experiment, not application/company policy.
D1-A/B/C remain unapproved. Original proposal/paper traces below retain their labels.
Implementation follow-up: published reservation `1f4df92` preceded `facts.py` projection/
report edits and separate `test_scope_comparisons.py`; 43 tests and Ruff checks pass.
A5's 45 notices now match the paper expectations; its fixtures/views remain unchanged.
Scope: isolated offline facts only; no runtime integration, menu/open/split, saved
plays or dashboard changes. No live/provider calls or messages.

Bases refreshed November 12: workspace `09c585b`, application main `3660ed6`,
redesign `47c47d7`; no incoming commits against those checkpoints. Published
intention/reservation `c22d840` preceded drafting. Moustafa's sessions own this facts
folder; haf330 retains menu ownership and the first open-design play reservation.

Evidence: [A5 literal inputs](adversarial_fixtures.py), [A5 existing checks](test_adversarial.py),
[reducer/projection](facts.py), [current contract](README.md#inputoutput-contract),
[semantic review D3](semantic_review_2026-11-10.md#decisions-prepared-for-review),
[D1 proposal](d1_clarification_contract_proposal_2026-11-10.md), and the
[fact/checklist draft and publication audit](../coordination-chain/fact_checklist_contract_2026-11-10.md).
Exact citations validate provenance, not the meaning or truth of an assertion.

## Mechanism comparison and recommendation

| Approach | Input and output | Benefit | Cost / A5 limitation |
|---|---|---|---|
| Derived scope-comparison notice | Compute pairs from accepted active assertions; cite both original bindings; output `overlap=undetermined`. No new log input. | Exposes every eligible scope gap immediately, including A5's unidentified pair inside one exact key. | Broad candidate set; no semantic overlap decision or source declaration. |
| Explicit source-bound relationship | New immutable input with unique ID, scope, two assertion references, declaring speaker/relay and exact message binding; output a declared relationship beside fact views. | Can represent a person's explicit statement about how two accounts relate. | A5 contains no message explicitly relating the paired accounts. New declarations would require extra evidence and rules for disputes, revision and historical references. |

**P1 — recommend the derived notice.** Add a detached `scope_comparisons` projection
beside existing `facts`, not a new `FactView.relationship` value or assertion type.
Use only the literal absence/inequality of event/time labels to select candidates.
`undetermined` means the projection cannot establish overlap; it does not assert
possible overlap is likely, a shared event, non-overlap, compatibility or conflict.
Judgment: **8/10**: smallest useful visibility mechanism; pair volume is its cost.

The explicit alternative would need same-case, same-predicate/subject/step targets,
a message actor equal to its declaring speaker, unchanged relay attribution and
exact Unicode citation offsets. Missing/wrong-type targets and changed-content ID
reuse would reject; exact replay would no-op. A declaration by D could describe
D's account, never rewrite E's words or a tool record. Whether historical targets,
disagreement or relationship supersession are allowed would require further choices.
Those extra input semantics offer no advantage for unchanged A5 and are deferred.

## Proposed eligibility and notice shape

**P2 — exact guards, before pair selection.** Compare unordered pairs of distinct
active assertion IDs within one accepted state. Preserve original assertion order
inside pairs and enumerate pairs in combination order; no timestamp sorting.

| Guard | Proposed requirement |
|---|---|
| Scope | Identical merchant, order and case; no cross-case lookup or pooling. |
| Predicate / subject | Exact predicate and subject strings; no aliases, entity matching or possession/assignment equivalence. |
| Holder step | Exact equality, including `None` only equal to `None`; never bridge recorded steps. |
| Event / literal time | Eligible if either assertion has `event=None` or `time=None`, or the event/time labels differ. Include identical keys containing missing event/time. |
| Speaker / relay | Each assertion retains its own `(speaker, reported_speaker)` and source actor binding. Different accounts may be compared; pair eligibility does not require equal speakers or relays. Never transfer attribution or treat one account as the other's correction. |
| Source | Both assertions and their already validated sources must exist in the same state. Preserve message excerpts/offsets or tool field bindings unchanged; never synthesize a relationship citation. |
| Value | No filter on value, equality, boolean opposition or unknown value. These notices concern scope, not value coverage. |

For fully identified identical event/time/step keys, add no D3 notice; the existing
exact-key view handles them. Absence of a notice is not a semantic overlap verdict.
Different explicit event IDs remain distinct; the broad notice records their literal
difference without inventing either identity or temporal separation.

**P3 — separate dimensions and deterministic content.** One notice per eligible
pair; identity is `(scope, left_assertion_id, right_assertion_id)`, not a shared log ID.
No guessed event, normalized time, replacement value or relationship authority.

| Proposed notice field | Content |
|---|---|
| `scope`, `predicate`, `subject`, `holder_step` | Exact shared comparison boundary. |
| `assertions` | Ordered pair of IDs; each resolves to its full original Fact, value, speaker/relay and binding. |
| `overlap` | Always `undetermined` in this mechanism. |
| `reasons` | Ordered flags: `missing_event`, `missing_time`, `different_event_labels`, `different_time_labels`. |
| `fact_keys_equal` | Literal full-Fact equality; `True` does not establish a shared unidentified event. |

`missing_event` / `missing_time` means at least one member has `None` for that field.
`different_*_labels` means both labels are present and unequal; missing/present
pairs use the missing flag alone. Keep all applicable flags, in the order above.
Sources are reached through assertion bindings; receipt time stays metadata.
`FactView.coverage`, its `single/compatible/conflicting/unresolved` relationship,
`differences` and `missing_information` keep their current independent meanings.

## A5 literal input ledger and current exact-key views

Observed scope: `INVENTED-M / INVENTED-ORDER-A5 / A5`. All ten assertions use
`account.possession`, subject/speaker `D`, reported speaker `None`, holder step
`None`, `corrects=()`, `ambiguous=False`. Each source is a message by D, received
`2026-11-10T00:00:00+00:00`; source ID is exactly `<assertion-id>:source`.
Bindings below cover the entire literal text, with `field=None`. Values are typed
booleans, not missing values. `None` in the event/time columns is literal Python None.

| Assertion ID → source suffix `:source` | Event | Literal time | Value | Exact source text | Binding |
|---|---|---|---|---|---|
| `unknown-time` | `handover-U` | `None` | `False` | I did not have it during handover U; I cannot give a time. | `[0:58]` |
| `known-time` | `handover-U` | `09:00` | `True` | I had it during handover U at 09:00. | `[0:36]` |
| `event-one` | `handover-1` | `09:00` | `False` | I did not have it in handover 1 at 09:00. | `[0:41]` |
| `event-two` | `handover-2` | `09:00` | `True` | I had it in handover 2 at 09:00. | `[0:32]` |
| `morning` | `outing-O` | `morning` | `False` | During outing O I did not have it in the morning. | `[0:49]` |
| `before-lunch` | `outing-O` | `before lunch` | `True` | During outing O I had it before lunch. | `[0:38]` |
| `unknown-event-no` | `None` | `None` | `False` | I did not have it; I cannot identify the event or time. | `[0:55]` |
| `unknown-event-yes` | `None` | `None` | `True` | I had it; I cannot identify the event or time. | `[0:46]` |
| `unidentified` | `None` | `10:00` | `False` | I did not have it at 10:00; I cannot identify the event. | `[0:56]` |
| `identified` | `handover-K` | `10:00` | `True` | I had it during handover K at 10:00. | `[0:36]` |

Fixture fidelity: the request calls the last event `outing-K`; existing A5 literally
uses `handover-K`. This trace preserves `handover-K`; no fixture rename is implied.

| Current exact-key view (event, time) | Active IDs = history IDs | Coverage | Relationship / differences |
|---|---|---|---|
| `handover-U`, `None` | `unknown-time` | present | single / none |
| `handover-U`, `09:00` | `known-time` | present | single / none |
| `handover-1`, `09:00` | `event-one` | present | single / none |
| `handover-2`, `09:00` | `event-two` | present | single / none |
| `outing-O`, `morning` | `morning` | present | single / none |
| `outing-O`, `before lunch` | `before-lunch` | present | single / none |
| `None`, `None` | `unknown-event-no`, `unknown-event-yes` | present | unresolved / that one opposite-value pair |
| `None`, `10:00` | `unidentified` | present | single / none |
| `handover-K`, `10:00` | `identified` | present | single / none |

Observed totals: ten active/history assertions, ten sources, nine views (eight
singletons plus one unresolved pair), one unresolved-difference view; no corrections,
questions or missing-information entries. No current cross-key comparison output.

## P paper traces across all five cases

**P expected output under P1–P3:** unchanged input log and the same nine views above,
plus notices. These are paper expectations, not results of an implemented D3 API.
Each pair below cites both exact source bindings in the literal ledger.

| Case / assertion pair (`False`, `True`) | Current output | Proposed notice: `overlap=undetermined`; reasons | Meaning preserved |
|---|---|---|---|
| 1. `unknown-time`, `known-time` | Two singletons | `missing_time`; keys unequal | Same explicit handover U, but unknown time is not a wildcard or a claim covering 09:00. |
| 2. `event-one`, `event-two` | Two singletons | `different_event_labels`; keys unequal | Handover 1 and 2 stay distinct. Equal clock labels alone establish no shared event, duration or date. |
| 3. `morning`, `before-lunch` | Two singletons | `different_time_labels`; keys unequal | Same outing O; separate keys establish no non-overlap. Never assume “morning” overlaps “before lunch” or parse either into intervals. |
| 4. `unknown-event-no`, `unknown-event-yes` | One unresolved exact-key view | `missing_event`, `missing_time`; keys equal | Both event/time labels are absent, not evidence of one event. Existing unresolved difference remains, with present value coverage. |
| 5. `unidentified`, `identified` | Two singletons | `missing_event`; keys unequal | The 10:00 labels do not identify the unnamed event as handover K. No event assignment or cross-key conflict. |

P2 selects across the whole predicate/subject/step bucket, not just these editorial
pairs. All 45 unordered A5 pairs qualify: the five above plus 40 other pairs.
Twenty-five pairs have opposite values and twenty have equal values; both qualify.
For example, `unknown-time` / `event-one` are both False, with `missing_time` and
`different_event_labels`; `known-time` / `identified` are both True, with
`different_event_labels` and `different_time_labels`. All remain undetermined.
This explicit breadth avoids a hidden five-pair fixture grouping or value filter;
quadratic notice volume is a tradeoff for owner choice D3-A, not an inferred concern
ranking. No notice claims that distinct events share an identity.

## Proposed rejection, replay, supersession and presentation guards

**P4 — preserve input validation and derive only from accepted state.** D3 adds no
input type, assertion reference field or source requirement to the reducer. A notice
is output, never an input, correction or declaration that a person supplied.

| Attempt / transition | Proposed result; existing mechanics retained |
|---|---|
| Assertion with absent source, invalid binding, wrong source kind or speaker/actor mismatch | Existing `Invalid`; no replacement state and no notice for the rejected assertion. |
| Correction with missing/wrong-type target, foreign account/relay/full Fact, reused source or superseded target | Existing rejection; D3 cannot turn an uncertain pair into a correction target. |
| Foreign merchant/order/case, including reuse of an accepted ID | Reject scope before replay; no foreign state/source lookup. Different predicate/subject/step accepted as its own assertion is simply ineligible for this pair. |
| Exact typed ID/content replay, including after supersession | No-op; unchanged log and notices. Boolean/integer distinction remains. |
| Changed source text, assertion Fact/value/speaker/relay/binding under an old ID; record-type collision | Reject changed content; preserve previous state. No notice ID can occupy the input namespace. |
| Invalid batch after a valid source/assertion prefix | No replacement state returned; separately accepted raw sources remain if appended outside that batch. |
| Valid same-key/same-account explicit correction under a new ID | Supersede only the named active assertion; recompute pairs using the replacement's ID. Never follow a retired pair as an alias or inherit a notice as evidence. |
| Superseded assertion referenced for display | Retain original bindings/history and inactive status. Exclude it from active pairs; an ordinary correction still rejects a stale target. |

**P5 — active, history and report views.** Keep every accepted raw source/assertion,
correction and question event in the immutable log. Derivation adds no supersession,
value change or assertion. Active comparison pairs use only active assertions;
replay of an earlier prefix recovers that prefix's notices. No second stored notice
history, retraction operation or durable-ID registry is needed.

Retain all existing evidence keys and report sections/lines, including unresolved
differences and superseded assertions. Append `SCOPE COMPARISONS — OVERLAP UNDETERMINED`
only when notices exist, in P2 order. Each line identifies the pair, literal scopes,
values, separate speaker/relay identities, both original source bindings and reasons.
An inactive member remains visible through existing correction/history evidence;
its former notice is reproducible from the log, not presented as active now.
Logs without eligible pairs retain their current report text. Report sending or
precedence is untouched; this is a local evidence ledger, not a manager report policy.

**P6 — invariant boundary.** None is never a wildcard; exact-key groups are never
merged. Do not infer event identity, interval duration, time zones, dates or temporal
ordering from labels or receipt metadata. Opposite cross-key booleans never become
`conflicting`; current exact-key `unresolved`/`conflicting` differences stay visible.
Unknown scope never changes present value coverage into missing information.
No selected winner, resolved-overlap state, paraphrase interpretation, extraction,
question selection, timer, report readiness or runtime behavior follows a notice.

## Smallest owner decision set and implementation after approval

| Decision | Approved choice and consequence | Owner decision, 2026-11-12 |
|---|---|---|
| **D3-A** — mechanism and breadth (P1–P3)? | Approve derived notices for all eligible active pairs, including missing-label exact-key pairs and distinct explicit event IDs. Accept A5's 45 notices; defer explicit relationship inputs and relevance filtering. | Approved in this chat. |
| **D3-B** — attribution and lifecycle guards (P2/P4)? | Approve exact case/predicate/subject/step guards, preserved separate speakers/relays/sources, unchanged reducer rejection/replay/correction rules, and active-only pairs with historical reproducibility. | Approved in this chat. |
| **D3-C** — independent views and invariant boundary (P3/P5/P6)? | Approve the notice fields/reasons and appended evidence section while preserving all exact-key coverage, relations, differences and raw history. No semantic overlap verdict or automatic action. | Approved in this chat. |

D3-A/B/C accept the experimental contract above, now implemented offline;
application/company policy is unchanged. D1 remains unapproved. D2 paraphrases,
extraction, question selection, report precedence, runtime integration, company contracts/T009 and M64 remain out of scope.
The implemented offline increment is one pure pair
projection used by `evidence`, one appended `report` section and a separate focused
test module using unchanged A5 plus local constructed guard/correction inputs.
Keep the reducer/input types and fixtures intact; verify nine unchanged A5 views,
45 notices, exact bindings, same-key missing scopes, equal values, cross-account
attribution, ineligible boundaries, rejection preservation, replay and supersession.
All 34 existing tests plus nine new D3 checks pass, with Ruff lint/format.
These establish mechanics only, with no model-quality gain or runtime readiness.
