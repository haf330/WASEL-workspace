# Coordination facts — experimental offline prototype

This exercises the proposed history semantics in the
[November 10 contract](../coordination-chain/fact_checklist_contract_2026-11-10.md),
including its publication audit. The owner authorized this isolated experiment;
these semantics are **not adopted application policy**. haf330 retains coordination
ownership. This prototype modifies neither the application nor existing chain/split
implementation; the delay-trigger hold remains.

November 12 sync: haf330 has replaced the old E8 mechanism and removed its reader
harness, simplified the menu reader, and built a separate open-design experiment
whose first play is reserved in the handoff. The workflow explicitly reserves menu
edits to haf330's sessions; this facts folder remains separately owned. See the
[current assessment and next-increment prompt](../../latest/coordination_next_increment_2026-11-12.md).
The [D3 uncertain-overlap proposal](d3_uncertain_overlap_contract_proposal_2026-11-12.md)
now compares derived notices with explicit relationships and traces unchanged A5.
D3-A/B/C were approved by the owner on November 12 for this isolated experiment;
the separate derived view is implemented and verified offline (43 tests).
D1-A/B/C remain unapproved; the D1 implementation path below remains conditional.

One [saved R058 case walkthrough](saved_case_walkthrough_2026-11-12.md) now tests
human-supplied mappings against exact saved dialogue with the unchanged report.
It shows a call correction and uncertain scope/relayed custody, with limited benefit;
it cannot show independent merchant disagreement or a completed decision. Four new
offline checks bring the total to 47. No new semantics or D1 approval.

Independent [frozen R058 review](r058_independent_review_2026-11-12.md)
finds guided traceability, not demonstrated standalone comprehension. The 5/10
judgment holds only for manual auditability; contextual relay attribution and
still-active outcomes can mislead. Recommendation: stop expanding this prototype
on R058 evidence. D1 remains unapproved; no semantics or implementation changed.

The owner has deferred the [human comprehension exercise](r058_human_comprehension_2026-11-12.md),
neither passed nor failed. No reviewer answers or human evaluation result exist.
Operational readability is not a requirement for this internal evidence artifact.
The [internal consumer assessment](internal_consumer_assessment_2026-11-12.md) traces
one open-decider need already served by attributed messages/notes and the current
trip rule; facts does not supply temporal interpretation or question selection.
Retain the freeze; no further work is recommended absent a demonstrated unmet need.
This current recommendation supersedes older conditional next-increment suggestions
below; D1 remains unapproved.

From the workspace root, with Python 3.12+ (standard library only):

```powershell
python experiments/coordination-facts/fixtures.py W2
python experiments/coordination-facts/fixtures.py W5-late
python experiments/coordination-facts/adversarial_fixtures.py A2
python experiments/coordination-facts/adversarial_fixtures.py A7
python -m unittest discover -s experiments/coordination-facts -v
ruff check experiments/coordination-facts
ruff format --check experiments/coordination-facts
```

The example prints a plain evidence ledger. W2 shows active `called-corrected`
PHONE-A, the retained PHONE-B assertion it supersedes, unchanged origin/count/result,
the customer's account through the merchant, and unknown current availability.
It computes no phone comparison. PHONE-A/B/C are opaque invented labels, never
phone-parser inputs. Available fixtures: W1, W2, W3, W4, W5 and W5-late.
The separate `adversarial_fixtures.py` registry adds A1–A8 without changing those
fixtures. A2 prints a later clarification with the earlier ambiguity still visible;
A7 prints timeout history and a late answer. Invalid attempts are literal records
in `correction_attacks` and `replay_attacks`, exercised by `test_adversarial.py`.
The command examples print accepted evidence only; they do not apply those attacks.

## Input/output contract

`facts.py` defines frozen input records, `State(scope)`, `reduce(state, input)`,
`apply(state, inputs)`, `replay(scope, inputs)`, `scope_comparisons(state)`,
`evidence(state)` and `report(state)`.
`fixtures.py` supplies literal, fixed invented inputs; its helper does no extraction
or question selection. IDs are caller supplied and stable within a case. All source,
assertion and question-event IDs share one namespace. Input order is authoritative;
sources/targets/dependencies must precede references. Receipt timestamps are supplied,
timezone-aware metadata, not a sorting or scheduling instruction.

- `Scope` carries merchant, order and case. `Fact` adds predicate, subject/person,
  event/attempt, literal event time/interval label and optional holder step. Unknown
  event/time is `None`, never a guessed time. Recorded holder requires a step.
- `Source` carries an attributed message, tool snapshot or literal question-event
  record, plus received/read time. `Binding` cites exact Python Unicode character
  offsets `[start:end]` and excerpt, or an exact snapshot field key. Tool fields
  are supplied flattened keys; their assertion value must match exactly.
- `Assertion` has a typed scalar or explicit unknown (`None`), speaker and optional
  reported speaker. The speaker must match the source actor. Recorded values use
  tools; person accounts use messages. Recorded holder and loading/possession are
  separate predicates, as are original/current phone and actual called number.
- `corrects=(id,)` represents a caller-declared explicit correction, from a new
  message by the same speaker/relay about exactly the same fact scope. It appends
  a replacement and supersedes only that active assertion. History and other
  assertions remain. Another speaker, event, predicate, time or company record
  cannot be corrected this way. Stale/missing targets are rejected. Ambiguous
  target candidates require `ambiguous=True`; all candidates and the new assertion
  remain active and interpretation is unresolved. There is no inferred correction.
- A view groups exact fact keys. Opposite boolean accounts in one explicit event
  are `conflicting`; unequal other scalar values are `unresolved`, since different
  text may describe compatible details. Identical values are compatible. Unknown
  values do not conflict with known accounts. Different predicates, subjects,
  event IDs or literal time labels remain separate. No winner is selected.
- `QuestionEvent` records supplied progress, recipient, missing-fact/action reason,
  dependencies, source, optional answer assertion IDs and external deadline reference.
  Progress is eligible → pending → answered/timed_out, with one optional reminder;
  blocked/not_needed are terminal alternatives. Late answered events may follow a
  timeout; the timeout remains in history. Answered requires same-fact assertions
  from that recipient's cited reply. An explicit unknown assertion answers the
  question while coverage stays unknown. Reminder/timeout creates no assertion.
  Answered questions cannot silently reopen. These are local history transitions,
  not a scheduler, investigation lock, report-readiness or role policy.
- Exact ID/content replay is a no-op, even after later supersession. Changed content
  under an old ID is rejected. Invalid inputs raise `Invalid` and never mutate the
  prior state; an invalid batch returns no replacement state. Raw evidence already
  accepted remains; callers can append a source separately before trying an assertion.
  No failure is turned into a negative fact or an automatic outbound action.
- `scope_comparisons(state)` returns detached notices for unordered distinct active
  assertion pairs sharing exact merchant/order/case, predicate, subject and holder
  step (`None` equals only `None`). A pair qualifies when either event/time label
  is missing or the present labels differ, regardless of values or speakers/relays.
  Original assertion order determines pair and combination order; receipt metadata
  never sorts them. Each notice contains shared `scope`, `predicate`, `subject`,
  `holder_step`, ordered `assertions` IDs, `overlap="undetermined"`, `fact_keys_equal`
  and ordered `reasons`: `missing_event`, `missing_time`, `different_event_labels`,
  `different_time_labels`. Difference flags require both labels present and unequal.
  IDs resolve to original assertions/bindings and sources in the same evidence view.
  Fully identified identical keys produce no notice. Missing scope differs from an
  unknown value; neither changes exact-key grouping, coverage or relationships.
- `evidence` returns detached plain data: active assertions, correction/history
  references, sources, scoped coverage/relations, unresolved differences, missing
  supplied fact/question slots, full question history and `scope_comparisons`.
  `report` renders those references as text. It emits no inferred cause, delivery outcome, managerial
  decision, suggestion, report-ready flag or send operation. When notices exist it
  appends `SCOPE COMPARISONS — OVERLAP UNDETERMINED`, with each pair's literal
  scopes/values, separate speaker/relay identities, original bindings and reasons.
  Existing sections stay intact; logs without eligible pairs retain their text.
  Comparisons are recomputed from active assertions after valid supersession;
  former notices are reproducible by prefix replay, with no stored notice history.

## Reuse and fixture interpretation

This follows `CaseClaim`'s exact attributed statement/message linkage and retention
of differing accounts, and `CaseEvidence`'s distinction between record values and
real-world truth (`WASEL/src/wasel_core/domain/coordination.py`, reviewed on main
3660ed6 and redesign 47c47d7). Assertions are a proposed projection over those
concepts, not a replacement runtime claim store. There are no application imports,
database, storage adapters or persistence guarantees.

The paper examples are frozen as code, with invented message IDs, scoped event IDs,
UTC receipt times and explicit question bookkeeping. W3's location question is
recorded before the supplied unknown answer; it is not a repeated follow-up. W5
shares one confirmation/question message and consumes literal hour-2/hour-24 events;
hour 25 supplies only the declared called number/origin. No trigger is run. The
paper's ordinary initial confirmations are not expanded into extra facts/results.
Repeated historical calls without individually described outcomes use one supplied
accounted-attempt group; the fixtures do not invent per-call details. W4 deliberately
maps the two exact receipt accounts to opposite boolean assertions about D in the
same handover event. This mapping is a fixed test interpretation, not extraction.

Tests cover W1–W5, exact source resolution, replay at every prefix, duplicate replay,
partial/ambiguous/chained corrections, event/time/predicate separation, invalid
scope/source/target/value references, unknown answers, silence and late evidence.
The fixture/replay check rejects socket/DNS use. Ten new adversarial checks bring
the total to 34; every new check also blocks connection creation. They cover three
plausible correction targets, later explicit clarification and alternative encodings,
speaker/relay/event/stale-target guards, compatible text versus incompatible booleans,
uncertain time/event overlap, new evidence after answered unknown, late answers and
missing-source/cross-case/changed-content replay with prior-state preservation.
No paid or model calls are needed. [Semantic review](semantic_review_2026-11-10.md)
records inputs, source IDs, expected/observed behavior and unresolved choices.

## Limits and smallest next increment

Exact citation validation does **not** prove an assertion or correction means what
its source says. Literal IDs/time labels are not entity resolution or interval
overlap logic. Free-text differences need interpretation; unknown/known time scopes
are not automatically joined. Missing information is limited to supplied slots;
this does not discover what else should be asked. Inputs are trusted Python records,
not a network deserializer or production security boundary. Replaying an ordered log
is deterministic, not commutative. There is no durable storage, extraction, phone
normalization/comparison, checklist activation, question selection, live routing,
report construction/send race handling or manager notification. A late reply updates
the projection only; any already sent report would remain an external historical act.

The adversarial review found no clear documented-contract defect; the reducer is
unchanged. A later explicit clarification can supersede one candidate but cannot
separately resolve an earlier ambiguity relationship. Compatible paraphrases stay
unresolved. D3 now exposes literal scope gaps as undetermined comparisons, without
establishing overlap, event identity, interval meaning, compatibility or conflict.

The [D1 contract proposal](d1_clarification_contract_proposal_2026-11-10.md) now
recommends a separate clarification record, historical-reference guards and explicit
selected/disputed target views, without changing value supersession or aggregate
fact relations. Its literal paper traces are unimplemented; D1-A/B/C require owner
approval. No proposed rule has been adopted.

The [D3 proposal](d3_uncertain_overlap_contract_proposal_2026-11-12.md) recommends
derived scope-comparison notices, separately from exact-key value coverage/relations.
It documents ten A5 assertions, nine unchanged views, all five benchmark pairs and
the broad rule's 45 notices, now verified by `test_scope_comparisons.py`. The nine
new offline checks cover all five benchmark pairs, 25 opposite/20 equal-value pairs,
ordering, source references, detached output, missing scope versus unknown values,
excluded boundaries, separate speaker/relay attribution, tool fields, prefix replay,
rejection preservation and recomputation after valid supersession. A5 retains ten
active assertions, nine exact-key views and literal `handover-K`. No new input or
semantic overlap verdict.

D3 isolated offline implementation is complete; D1-A/B/C remain a separate
unapproved choice. Runtime adoption, company contracts/T009, checklist research and the late-report race remain separate decisions.
These offline checks establish mechanics only; they show no improvement in model reasoning or readiness
for runtime integration.
