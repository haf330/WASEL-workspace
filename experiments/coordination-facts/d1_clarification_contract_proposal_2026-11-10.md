# D1: clarify a correction target without changing a value — proposal

Status: **P, awaiting owner approval; not implemented or adopted policy.** This
settles a recommendation for review, not the decision itself. Documentation only;
haf330 retains coordination ownership. Bases refreshed on November 10: workspace
`fd30899`, application main `3660ed6`, redesign ref `47c47d7`. Intention/reservation
`f4816a0` was published before design. No messages sent to other owners.

Evidence: [semantic review D1](semantic_review_2026-11-10.md#decisions-prepared-for-review),
[A2 literal inputs](adversarial_fixtures.py), [existing A2 checks](test_adversarial.py),
[current input/output contract](README.md#inputoutput-contract), and the
[fact/checklist draft](../coordination-chain/fact_checklist_contract_2026-11-10.md),
including its publication audit. In [facts.py](facts.py), `reduce` validates exact
sources/corrections, `superseded_ids` determines value history, and `evidence` groups
exact facts. Those mechanics are implemented; all rules labelled P below are new
proposals. Exact citations do not prove what an utterance means.

## Recommendation and required record

**P1.** Add one immutable `Clarification` input to the existing in-memory log. It
declares which original candidate an ambiguous correction referred to. It has no
value, `corrects`, replacement or automatic assertion-generation field. It selects
an interpretation; it neither applies the ambiguous value to that candidate nor
reactivates, supersedes or retracts any assertion. Reusing `Assertion.corrects`
would confuse these operations; mutating `ambiguous=False` would lose history.

Proposed required fields: unique `id`, `scope`, exact `fact`, `speaker`, nullable
`reported_speaker`, exact message `binding`, `ambiguous_assertion`, and one
`selected_candidate`. Scope/fact/binding have their existing meanings. Receipt time
comes from the source; no timestamp sorting, timer or storage layer.
IDs and speaker are nonempty strings; reported speaker is `None` or a nonempty
string. References are single nonempty ID strings, not lists or implicit defaults.

**P2. Validation, before append:**

1. Use the existing shared ID namespace, case scope, input ordering and exact typed
   replay convention. Source, ambiguous assertion and selected candidate must
   already exist locally; references must identify their declared record types.
   A clarification cannot refer to itself or another clarification as its parent.
2. Require a message source in the same merchant/order/case. Bind exact Unicode
   `[start:end]` excerpt/offsets with `field=None`; tool snapshots and question-event
   records cannot clarify. Source actor must equal `speaker`. The source ID must
   differ from both the original ambiguous source and selected candidate's source.
   Require the source to follow the ambiguous assertion in the input log: a source
   already logged before that assertion cannot be reused as its later clarification.
   This proposed dependency guard uses log positions, not receipt-time comparison.
   It may be the same new message used by a separate explicit value correction.
3. Parent must be an assertion with `ambiguous=True` and declared candidates in
   `corrects`. Select exactly one ID already in that immutable candidate tuple;
   no inferred candidate, ancestor/descendant substitution, wildcard or added target.
   Require existence as well as membership. Clarification, parent and selected
   candidate must have identical full `Fact` keys (predicate, subject, event,
   literal time and holder step) and identical `(speaker, reported_speaker)` pairs;
   `None` matches only `None`.
   A merchant may clarify the same relayed customer's account, not replace it with
   their own account or a different reported person's words. Labels remain supplied
   identities, not entity-resolution evidence.
4. Permit a superseded parent or candidate **as a historical reference**. Show their
   current active/superseded status. Never follow replacements or revive a value.
   This is needed when A2's existing `clarified` assertion precedes the new record.
   A later ordinary `Assertion.corrects` still rejects an already superseded target.
5. Reject malformed/missing/cross-scope/wrong-type references and changed content
   under an existing ID with `Invalid`, without replacing prior state. A separately
   accepted source remains; an invalid atomic batch returns no replacement state.
   Scope checks precede replay; exact accepted-record replay remains a no-op even
   after later supersession. These are proposed mechanics, not a security boundary.

## Repetition, disagreement and views

**P3.** Retain each valid new-ID clarification, including a repeated same selection.
Exact ID/content replay is a no-op; same ID with changed candidate, source, scope,
excerpt or any other content is rejected. For the same parent and source ID, allow
only the same selected candidate: another ID cannot turn the same message into a
different declaration. Reject that inconsistent source reuse. A later new-ID
selection of another declared candidate from a **distinct message source** is
accepted as evidence of a **disputed target interpretation**.
Do not use latest receipt, input order, majority count or first selection as winner.
There is no relationship retraction/revision operation in this smallest contract.
Even “I meant second, not first” records the disagreement; resolving that later
dispute would require a further explicit contract decision. This is a deliberate
limitation, not a claim that ordinary self-correction has no meaning.

**P4.** Add raw `clarifications` and a separate `target_interpretations` projection.
For each originally ambiguous assertion, retain original candidates, accepted
clarification IDs in log order, distinct selected IDs in first-seen order, and
active/superseded status of parent and candidates. Proposed target status is:

| Distinct valid selections | Target status | `selected_candidate` |
|---|---|---|
| None | `unclarified` | `None` |
| Exactly one | `selected` | That candidate ID |
| More than one | `disputed` | `None`; show all selections and source references |

`selected` means a unique supplied declaration, not independently verified truth.
Raw `Assertion.ambiguous`, `corrects`, values, assertion history and source bindings
remain unchanged. Existing active assertions, superseded IDs, fact coverage,
`facts.relationship`, pair differences, missing slots and question progress remain
computed exactly as now. In particular, do not suppress the existing conservative
ambiguity flag in the aggregate fact relation: it does not distinguish target
uncertainty from meaning uncertainty. D1 adds the missing precise relationship;
it does not declare every interpretation or fact resolved.

**P5.** Preserve existing report sections/lines. When clarification records exist,
append a target-clarification section with each record/source/excerpt, the original
candidate list, projected target status, historical active flags and the explicit
statement that clarification causes no value change. Keep unresolved differences
visible. No inferred cause, question, readiness flag, report action or sending.
Original logs without clarifications keep their existing report text.

## A2 normal trace: current observation versus proposed view

All messages/assertions here are fixed invented data from `a1(clarified=True)`.
Scope is `INVENTED-M / INVENTED-ORDER-A2 / A2`; exact fact is
`account.limit / D / attempt-1 / before lunch / holder_step=None`.

| Existing input | Literal source/value and relationship |
|---|---|
| `first:source` → `first` | D: “My first note: before lunch, the customer being away blocked my attempt.” Value `customer was away`. |
| `second:source` → `second` | D: “My second note: before lunch, the locked gate blocked my attempt.” Value `gate was locked`. |
| `third:source` → `third` | D: “My third note: before lunch, the unavailable van blocked my attempt.” Value `van was unavailable`. |
| `details` → `count`, `origin`, `result` | D: “Before lunch I called twice from saved contacts; nobody answered.” Separate predicates: `2`, `saved contacts`, `nobody answered`. |
| `unclear` → `ambiguous` | D: “Correction: the limitation I mentioned was the shop being shut.” Exact binding `[0:63]`; value `shop was shut`, candidates `first, second, third`, `ambiguous=True`. |
| `clarification` → `clarified` | D: “That correction referred only to my first note: the shop was shut, not the customer away. My gate and van notes still stand.” Received `2026-11-10T02:00:00+00:00`; exact binding `[0:124]`. `clarified` has value `shop was shut`, `corrects=(first,)`, `ambiguous=False`. |

**Verified current behavior:** before the last message, active IDs are
`[first, second, third, count, origin, result, ambiguous]`. After its source and
existing `clarified` assertion: `[second, third, count, origin, result, ambiguous,
clarified]`. Limit history is `[first, second, third, ambiguous, clarified]`, coverage
present and relationship unresolved. There is no clarification relationship/view.

**P6. Literal new record L1** (paper JSON notation only, not an implemented API):

```json
{
  "id": "L1",
  "scope": {"merchant": "INVENTED-M", "order": "INVENTED-ORDER-A2", "case": "A2"},
  "fact": {"predicate": "account.limit", "subject": "D", "event": "attempt-1", "time": "before lunch", "holder_step": null},
  "speaker": "D",
  "reported_speaker": null,
  "binding": {
    "source": "clarification",
    "excerpt": "That correction referred only to my first note: the shop was shut, not the customer away. My gate and van notes still stand.",
    "start": 0, "end": 124, "field": null
  },
  "ambiguous_assertion": "ambiguous",
  "selected_candidate": "first"
}
```

**P expected trace:** original prefix → source `clarification` → L1 → existing
assertion `clarified`. L1 alone changes no assertion view: all seven original IDs
stay active. It adds target status `selected`, candidate `first`, records `[L1]`.
Only the separate `clarified` assertion then supersedes `first`. Reversing these
last two record inputs yields the same value and target projections, with each
log's own history order retained; this is not a general commutativity guarantee.

After full A2 → L1, expected target view is `ambiguous: selected first; records
[L1]; parent active=True; first active=False; second/third active=True`. Active and
assertion-history lists remain exactly the verified current ones above. The limit
relation stays **unresolved**: raw ambiguity remains, gate/van/shop text differs,
and selecting a target does not resolve D2. The added report section cites L1 to
`clarification[0:124]` and shows `first` superseded separately by `clarified`.

## P adversarial paper traces and expected effects

These are proposed examples, **not executed tests or new fixture definitions**.
Let B be full existing A2 followed by proposed L1. Each row starts independently
from B unless stated. `L(id, source, candidate)` is the literal L1 record with just
those named fields/binding replaced; `M(id, actor, text)` is a same-scope message at
`2026-11-10T03:00:00+00:00`, bound to its entire exact text `[0:len(text)]`, no field.
Unlisted fields remain exactly L1's. Accepted message sources precede references.

| Proposed literal suffix / change | Expected validation and evidence after it |
|---|---|
| Exact L1 replay, including after later supersession/dispute | No-op; no extra history or changed view. |
| `L("repeat-id", "clarification", "first")`; alternatively `L("remapped", "clarification", "second")` (independent attempts) | Same-source/same-selection new ID appends without changing target status. Same-source/different-selection new ID rejects inconsistent source reuse; B unchanged. |
| `M("repeat", "D", "Yes, I meant my first note.")`; `L("L2", "repeat", "first")` | Append L2; target selected first, records `[L1,L2]`; no assertion/question change. |
| `M("different", "D", "I meant my second note, not my first.")`; `L("L3", "different", "second")` | Append L3; target disputed, selections `[first,second]`, selected candidate None, records `[L1,L3]`. `clarified` still supersedes first; no rollback or silent choice. |
| Following that dispute: `M("again", "D", "I repeat: I meant my first note.")`; `L("L4", "again", "first")` | Remains disputed, selections `[first,second]`; a repeated selection is not a vote. |
| Reuse `id="L1"` with `selected_candidate="second"`, or altered binding | Reject changed content; B unchanged. Changing `clarification` source text under that source's old ID is likewise rejected. |
| `L("missing-source", "absent", "first")`; or L1 copy with new ID and `ambiguous_assertion="absent"`; or `selected_candidate="absent"` | Reject missing references; no clarification appended. |
| L1 copy with new ID and `ambiguous_assertion="clarified"`; or `selected_candidate="count"` | Reject non-ambiguous parent / undeclared candidate, even though these IDs exist. |
| L1 copy with new ID, binding end `123` but original full excerpt | Reject exact-binding mismatch; expected end is 124. |
| `M("other", "E", "D meant the first note.")`; L1 copy with new ID, source other, `speaker="E"` | Source actor matches, but parent/candidate account identity does not: reject. |
| L1 copy with new ID and `reported_speaker="customer"` | Reject changed relay identity (`None` originally). The same equality rule protects merchant-relayed customer accounts. |
| L1 copy with new ID and fact event `attempt-2`, time `after lunch`, subject `E`, or holder step `step-9` (one change per attempt) | Reject full-fact mismatch; no scope joining. |
| L1 copy with new ID and scope case `OTHER-CASE`, order `OTHER-ORDER` or merchant `OTHER-M` (one change per attempt) | Reject before replay/dependency lookup. A foreign source/target is unavailable in this case; never look it up across cases. |
| `L("old-source", "unclear", "first")`, source `first:source`, or earlier unselected-candidate source `second:source` | Reject reuse of an earlier source as a later clarification. Tool/question-event sources also fail the message-kind requirement. |
| L1 copy with `id="first"` | Reject shared-namespace collision with an assertion; it is not exact typed replay. |
| From full A2, append L1 while `first` is already superseded | Accept historical selection; first stays inactive. An ordinary new value correction targeting first still rejects as stale. |
| From B: `M("revise", "D", "Correction to my shop-shut assertion: there was no shop limitation.")`; ordinary assertion `revision`, fact unchanged, value `no shop limitation`, `corrects=(ambiguous,)`; then source repeat/L2 above | Existing correction supersedes ambiguous; historical L2 accepted. Target stays selected first; parent and first inactive. No inherited selection on revision, no resurrection of either assertion. |

For all rejected rows, accepted assertion/clarification histories and views remain
unchanged; a source accepted separately before rejection remains in source history.
An invalid batch containing that new source returns no replacement state. For all
accepted rows only explicitly supplied records append; no new question or action.

## Smallest approval set and implementation after approval

All three choices below remain **P, unanswered**. Recommendation: approve them
together for this isolated experiment only. Judgment: **8/10** for the bounded
proposal: it fills A2's missing relationship without undoing facts; the remaining
cost is conservative aggregate ambiguity and no way yet to retract a selection.

| Decision for owner | Recommended answer and consequence |
|---|---|
| D1-A: separate relationship and guards (P1/P2), with value corrections supplied independently? | Yes. Exact declared target/scope/account/source checks; never auto-apply a value. |
| D1-B: accept superseded parent/candidate references for history only (P2.4)? | Yes. Supports either A2 append order, shows active flags and never revives facts. |
| D1-C: keep repeated/conflicting selections append-only, expose selected/disputed status separately, and preserve existing aggregate views (P3–P5)? | Yes. No latest-wins, retraction, rollback or clearing of unrelated ambiguity; later relationship revision remains a separate decision. |

After explicit approval, the smallest implementation is one new immutable input
record in the existing reducer/log, validation and the two clarification projections,
an appended evidence-report section, and a separate literal fixture/test module for
these traces. Keep existing fixtures/tests and correction rules intact; prove replay,
rejection preservation, both A2 append orders, historical refs and disputed selections
offline. No extraction, entity resolution, phone comparison, question selection,
timers, model calls, sending, second store or runtime integration. D2, D3, checklist
selection, company contracts/T009 and late-report precedence are outside this choice.

Verification in this proposal increment concerns current mechanics only: existing
34 tests and standard lint/format, A2 source offsets/current views, local links and
scope/whitespace checks. No proposed L1 behavior has been executed or accepted.
