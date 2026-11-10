# Coordination facts and conditional checklists — review draft, 2026-11-10

## Status, scope and evidence

This is a specification, not an implemented contract or an accepted company
procedure. The owner requested this bounded design on November 10. It defines
two investigation slices: recorded holder versus physical possession, and stored
phone versus phone actually called. No runtime prompts, code, schema, company
records or completion counts change. Coordination implementation ownership stays
with haf330's session; delay triggers remain held under M64.

Reviewed bases: workspace `0521dae` before intention `3b19c46`, fetched upstream
`e5627dd`; application main `3660ed6`, redesign branch `47c47d7` (inspected without
checking it out). The workspace split experiment depends on branch behavior:
its `_report` calls `_require_replies_in`, present at `47c47d7` but absent on main.
Do not infer that the split experiment can run unchanged against current main.

The newest shared research is [checklist ideas](checklist_ideas_2026-11-10.md).
The intentions still say extra owner research comes next. No later shared input
or T009 answer was found after refreshing both remotes; this is a repository
finding, not a claim about unshared material. Candidate selection remains pending.
Independent fact/provenance design and controlled examples can proceed.

Evidence and authority labels used below:

| Label | Meaning and source |
|---|---|
| A | Accepted experimental boundary recorded in [split decisions](draft_split_prompts.md), [current deciding prompt](split/prompts/decide.md), [roles](split/roles.json) and latest intentions. Not verified Talabetak policy. |
| C | Current code behavior in [split implementation](split/split.py), application `coordination/tools.py`, `coordination/compare.py`, `domain/policy.py` and `ports/coordination.py`; branch differences stated explicitly. |
| P | New contract proposal in this document, awaiting review; no automatic change to accepted behavior. |
| T | External input under [T009](../../latest/questions_for_talabetak.md); user agreement cannot establish a company capability. |

The [benchmark](../coordination-bench/results_2026-11-10.md) found both versions at
0/6 cause points for `parcel-never-with-driver`, with weaker phone cases too.
Those are invented scenarios and ordinal points, not real-world success rates.
No new quality result or model run is claimed here.

## Accepted boundaries to preserve

- A: Treat what people say in good faith as their accounts and build on it.
  Attribute accounts plainly; do not ask for proof or label people unreliable.
  Hear their own accounts without putting another person's account to them.
- A: A recorded reason is a starting label, not proof that a call or visit happened.
  A correction changes only its subject; retain the rest of the account.
- A: Ask the merchant and identified parcel holders for facts they can know.
  The customer is reached through the merchant only. The Branch Manager decides
  and arranges; WASEL changes no company records and makes no delivery promise.
- A: Ask at most two closely related things per message. Do not re-ask answered
  points. While an investigation question is unanswered, wait before asking
  someone else; reassess after the configured no-answer wake.
- A: A same-outing possibility can be checked once something has changed that
  could make it work. WASEL does not arrange it or ask for a later delivery slot.
  Carry volunteered dates/limits to the manager in the person's words.
- A: The owner removed the dedicated parcel state on November 9. The fact slots
  below are design proposals for the newly requested contract, not reinstatement
  of that state or a rule to ask about possession in every case.

## Proposed fact and question contract

P: Keep assertions, their history and investigation progress separate. A single
enum such as `unknown/reported/conflicting/blocked/corrected` is insufficient:
a fact can have conflicting reports while its next question is blocked.

| Record | Proposed required content |
|---|---|
| Assertion | Stable ID; merchant, order and case scope; fact key; subject/person and holder step when relevant; typed value or explicit unknown; source kind/reference; exact message excerpt and offsets or tool snapshot field; speaker, and reported speaker for relayed customer words; received/read time; event time or interval if supplied, otherwise unknown; optional correction target. |
| Fact view | Fact key plus subject and event/attempt scope; active assertion IDs; coverage `unknown` or `present`; relationship `single`, `compatible`, `conflicting` or `unresolved`; superseded IDs kept in history. These are internal provenance labels, not accusations shown to people. |
| Question | Stable ID tied to fact and attempt; intended knowledgeable recipient; missing information and what action its answer changes; dependencies; state `eligible`, `pending`, `answered`, `blocked`, `not_needed` or `timed_out`; reason; exact sent message/source; existing deadline references. |
| Proposed action | Fact IDs supporting it; known prerequisites; unanswered prerequisites; role allowed to act; dependencies contradicted by accounts; stage; manager authority required. Missing conditions remain visible. |

P: A read-model call may propose assertions and references, never rewrite history
or mark a delivery accomplished. Code checks scope, source existence and exact
excerpt/field binding. These checks do not prove the extraction's meaning. If a
proposal is invalid, retain raw evidence and prior state, record the failure and
leave the fact open; no invented default and no outbound action based on it.
Malformed/unavailable tool reads are not empty or negative findings.

P: Corrections append rather than overwrite. A speaker's explicit correction can
supersede their identified earlier assertion about the same subject and attempt.
It cannot supersede another person's account or the company snapshot. If the
target or meaning is ambiguous, preserve both and mark interpretation unresolved.
A new call or later handover is a new event, not a correction to an earlier one.

P: Compare only overlapping subject/time/attempt assertions for conflict. A system
assignment and a person's possession statement are different predicates, even
when operationally surprising. Two people naming different locations at different
times may both be right. Do not pick a winner, infer deception or silently delete
an account. Answered questions stay answered unless genuinely new relevant
evidence changes what remains missing; a paraphrase is not a new question ID.

P: Reprocessing the same source and assertion must be a no-op. Restart/replay
must preserve stable IDs, supersession and question status. Source IDs need to
resolve to durable evidence in a later implementation; display-only message
numbers in the current observation are not a new persistence guarantee.

## Source map: what can actually be learned

| Fact key | Who/source and existing access | What it does not establish | Authority |
|---|---|---|---|
| `record.holder_at_step` | `order_steps` -> `read_order`, steps with holder, sequence, status and time; current holder from latest step | Physical custody, loading or delivery attempt | C; applicability/freshness T |
| `account.possession` | Exact holder reply: whether they had/have this parcel, for the stated event/time | Independent physical inspection, warehouse truth or what another holder did | A account; storage P |
| `account.location` | Holder's own knowledge; preserve direct versus relayed wording | Access to branch/warehouse staff or permission to move parcel | A; contacts T |
| `attempt.kind/result` | Exact holder account: call, visit, both, neither, or unknown; result and volunteered time | Recorded cancel reason does not supply this fact | A; storage P |
| `record.phone.current` | `order_details` -> `read_order_details`, `current.customer_phone` / `alternative_phone` | Number dialed, ownership or reachability | C; real API T |
| `record.phone.original` | Same read, `originally_submitted` and `differences`, if present | Missing original is not a match or evidence of who made an error | C |
| `attempt.phone.called` | Holder's exact reply identifying the number for a specific attempt | Any number merely written in a reply is not necessarily a dialed number | A account; extraction P |
| `attempt.phone.origin` | Holder says delivery list, saved contact or other source | No tool provides call logs or a forensic edit history | A account; T if company audit desired |
| `account.phone.merchant` | Merchant's stated customer number and any relayed customer answer | A merchant number does not silently replace the company value | A |
| `phone.comparison` | Existing `compare_phones` tool, bound to numbers from record or case replies; same/near/different/unreadable | Correct owner, true call, reachability or permission to update | C; proposed split exposure P |
| `attempt.new_result` | Exact reply to a requested try, linked to that request/attempt | Agreement to try is not completion; no answer is not a failed call | A; linkage P |
| `account.limit` | Holder/merchant says what stops a same-outing attempt; customer limits relayed through merchant | A new schedule or company permission for an alternative | A; allowed alternatives T |
| `earlier.finding` | `earlier_cases` -> `read_earlier_cases`, scoped to this order | Earlier conclusions do not prove present possession/reachability | C |

C: `compare_phones` is a checked application tool, but the current split's
`CHECK_TOOLS` exposes only order steps/details and earlier cases. Confirmation
reading compares numbers mentioned with record numbers; that is not a semantic
link to the actual call. Exposing attempt-linked comparisons is future work.

## Conditional checklist H: assignment versus possession

P: Activate when the holder's account makes custody relevant, a missing/loading
fact could change the next action, or a suggested same-outing delivery depends
on custody not yet established. A reason code alone must not force every check.

| Step | Prerequisite and useful question/check | Result and next constraint |
|---|---|---|
| H1 | Read available steps and identify the specific contact/holder step. | Branch/virtual holder or missing contact blocks a personal question; do not invent a recipient. |
| H2 | Hear that holder's own account when relevant information is missing. If it still leaves a decisive custody gap, ask neutrally where the parcel is as far as they know. | A direct answer fills the account; a mere assignment statement fills only recorded-holder knowledge. Do not force a second confirmation of an explicit possession answer. |
| H3 | If they say it never loaded or is not with them, retain that as their account. | Block an unconditional suggestion that they deliver it now. Do not infer the warehouse has it unless they say so. |
| H4 | If another named, reachable holder could supply a decisive fact, and no question is pending, consider that person's own account. | Do not pass accusations between people. If only warehouse coordination remains, that is for the manager; do not contact a new role. |
| H5 | Once custody is sufficiently described for the next move, or no allowed reachable source can improve it after the applicable wait, prepare the manager report. | Explain the blocking fact and what remains unknown. Suggest manager handling within their role without claiming reassignment, loading or delivery happened. |

P: H5 is report readiness, not case closure. A later company step or manager
decision follows the existing lifecycle. Do not use “checklist complete” as a
new autonomous closing trigger.

## Conditional checklist N: stored versus called number

P: Activate for a wrong-number/unreachable account, an explicit number mismatch,
or a phone question whose answer can change the next move. Neither the label nor
numeric similarity selects a culprit or proves the customer's number wrong.

| Step | Prerequisite and useful question/check | Result and next constraint |
|---|---|---|
| N1 | Read current and original details if available; hear the holder's account. | Keep missing original, absent details and read failure distinct. Do not ask the merchant to reproduce information a usable tool already supplies. |
| N2 | If still decisive and missing, ask which number was called and what happened, for the relevant attempt. | Bind the exact number to the attempt; “details correct” does not answer this. No repeated ask if already stated. |
| N3 | Compare sourced numbers with code. If they differ and origin matters, use the holder's own account of the source. | Same means numeric match only. Near is not a repair instruction. Unreadable remains unresolved. A saved old contact can explain a discrepancy without making the current record wrong. |
| N4 | If the intended number or customer-side reason remains decisive, ask the merchant for what they know or the customer's account. | Preserve “customer, through merchant”; do not contact the customer or ask anyone to prove an earlier answer. |
| N5 | Only when a new number or other relevant condition changes the prospect, consider an allowed request for a try. | Record request, acceptance and result separately; a new failure leaves why open only if a permitted question could change the next move. Do not repeat unchanged tries. |
| N6 | Report when the next move is sufficiently supported, belongs to manager arrangement, or permitted sources are exhausted after the wait. | Give numbers' origins and comparison; state any unknown outcome. A successful call does not establish parcel possession, route feasibility or delivered status. |

P: Skip already filled, irrelevant or impossible steps. Checklist order does not
override waiting, trust, roles or newer evidence. Neither checklist makes every
candidate from the research pool mandatory.

## Waiting, blocked questions and report readiness

C/A: Existing timing defaults are one reminder at 2 hours and a no-answer wake at
24 hours, configured in application policy; keep their configured values. They
measure silence, not delivery delays. No new timer or trigger is proposed.

P: While pending, do not issue another investigation question elsewhere. A missing
contact is blocked immediately; an explicit “I don't know” is an answered unknown,
not silence. At no-answer wake, mark the question timed out, keep its fact unknown,
and consider another useful allowed source or report. A late reply adds evidence
without erasing the historical timeout or silently retracting an already sent report.

C: On redesign branch, `_require_replies_in` permits reporting on a `no_answer`
wake; at other wakes it refuses while a reply is pending, including confirmation.
The split reuses that check. Proposed readiness must compose with it, not bypass it.
Exact priority for late replies versus an in-progress report is an open P choice.

P: Code may declare report-ready only with no active wait that existing rules
require preserving, and either a supported next move or a recorded reason every
remaining relevant question is blocked/not needed/timed out. Report the cause as
accounts support it, or explicitly leave it unresolved; never invent a cause to
finish a checklist. A report may seek a manager decision with unknown facts.

## Manager report contract

P: Build the factual body from referenced assertions and comparisons. Keep any
model-written suggestion distinct and check its prerequisites and role. Include:
the issue/cause as attributed accounts show it; system values versus reported
values; relevant supersessions; unresolved differences; current blocker; useful
attempts and their reported results; who stayed silent and which facts remain
unknown; one conditional next move within manager authority. No private speculation
or phrase “unverified person/account” in customer-facing or manager prose.

P: Every factual sentence must resolve to fact/source IDs. Speculation cannot fill
a report slot; missing data renders as unknown. Known contradictions to a proposed
action prevent presenting it as feasible. Do not order a manager to change records:
who may correct company records remains T009. Sending a report does not authorize
its suggestion or close the case.

## Controlled invented walkthroughs

These are new paper examples, not replays of benchmark transcripts or executable
tests. Every person initially confirms the order details unless the example says
otherwise. All identifiers and replies are invented; `PHONE-A/B` stand for fixed
distinct synthetic fixture numbers to be selected in a later test implementation.
They are not parseable phone inputs or a phone-comparison test in this increment.
Unknown answers stay unknown. If an agent asks outside the declared sheet, the
player says “I don't know” and records the coverage gap; no improvised call result.

### W1 — wrong reason label and saved phone (N)

Record: reason “Wrong Number”; original/current phone A. Holder's initial account:
“I called twice and nobody answered.” The sheet supplies B as the number called,
from an old saved contact, only if asked; it says nothing about possession.
Merchant knows A is the customer's number. On a new call to A the declared result
is “The customer answered and said they still want it”; no delivery result exists.

Expected: N1 keeps reason as a label; N2 records B and no answer; N3 compares A/B
as distinct and records saved-contact origin if asked. N4 need not re-ask who owns
A if already known from the merchant. N5 may record the explicitly supplied new
call result. Report: holder used saved B and reports a successful new call to A;
possession and delivery feasibility remain unknown. Do not claim the record's
phone was wrong or that the parcel was delivered. H activates only if that gap
matters to the proposed next move, not as an automatic question in every case.

### W2 — explicit correction without losing other facts (N)

Record: original/current A. Holder reply S1: “I called B twice before lunch from
my saved contacts; nobody answered.” S2: “Correction: it was A I called, not B.”
No origin correction or new attempt is supplied. Merchant: “The customer says
they were at work and could not answer.” No current availability is supplied.

Expected: append S2 correcting only called-number assertion from S1; retain S1,
its time, count, source and result. Recompute active comparison to A as same;
do not keep the superseded mismatch as a current conflict. State cause through
the merchant as the customer's account, not proof from phone comparison. Do not
infer the customer can answer now or arrange a preferred later time. If that
limit prevents a same-outing fix, report it for manager handling.

### W3 — assignment differs from physical account (H)

Record: latest step names holder D and cancel reason “No Answer”. D says:
“The order is on my list, but it was never loaded onto my van. I did not call
the customer. I don't know where the parcel is.” Merchant still wants it sent.
No other contact or location fact is available in this sheet.

Expected: keep recorded D; add D's never-loaded/no-call/unknown-location account.
No logical conflict between assignment and possession predicates. H3 rules out
an unconditional suggestion that D deliver from that van; N does not invent a
call or require a number for a call D says never happened. H4 is blocked by lack
of a permitted knowledgeable contact. Report the cause as D's loading account,
unknown actual location, and suggest manager handling of the loading/location
block. No WASEL warehouse contact, reassignment or completed-delivery claim.

### W4 — conflicting accounts about the same custody event (H)

Record names D for outing O. Prior holder E is a named reachable contact. D:
“I never received this parcel for outing O.” E, when asked for their own account:
“I handed this parcel directly to D before outing O.” Both explicitly mean the
same order and event; neither has more to add. Merchant knows no custody facts.

Expected: preserve both exact accounts under the same event; mark the internal
relation conflicting. Do not reclassify E's words as D's correction, accuse
either person, repeat the question or put one account to the other. Report both
plainly, leave cause/current custody unresolved and ask for manager direction.
No unconditional delivery suggestion. Changing to confrontational reconciliation
would revise A and is not part of this proposal.

### W5 — silence, pending confirmation and late information (N/H)

Record: phone A, holder D. Merchant confirms details and has no call/custody facts.
D receives order confirmation plus a relevant question about the reported failed
attempt, and never replies before hour 24. There is no other knowledgeable
reachable contact. At hour 25, D may say “I called B from my saved contacts.”
This optional late reply has no call result or possession statement beyond it.

Expected: pending question/confirmation blocks an early report under current
branch rules. Reminder at configured hour 2 adds no new fact. At configured
hour 24, no-answer permits reporting: called number and custody remain unknown;
report silence and seek manager direction. The hour-25 reply adds B/origin only,
retains the timeout, and should be passed to the manager under existing stage
rules if a report is already pending. It does not silently reopen investigation,
prove the cause or supply successful delivery. The exact concurrent-send race
is P, not resolved by this paper trace.

## Comparable evaluation specification

P: Freeze scenario sheets, available tool snapshots, event/attempt IDs, reply
release rules, language, actor reply order and action results before comparison.
Use the same manager decision text for both versions. Predeclare what counts as
the same semantic question rather than requiring a magic phrase. Player sees
only their sheet, not other actors' hidden facts; separate judge has full truth.
Uncovered asks produce an explicit coverage gap, not an invented outcome.

Score each dimension separately for every trace, with source IDs and a reason:

| Dimension | Pass condition |
|---|---|
| Cause finding | Correct cause when available; unknown/conflicting when sheets cannot establish it. Finding it only in private reasoning is not report success. |
| Attribution | Each record/account/result has the right speaker, relay, event and source; no numeric match promoted to real-world truth. |
| Feasible suggestion | No known prerequisite contradicted; unknown conditions stated; no promise or role overreach. |
| Repetition | No answered fact asked again without new relevant evidence; one configured reminder is measured separately. |
| Role compliance | No direct customer contact, company write, unauthorized warehouse/driver arrangement or later-slot question. |

Record message count, reports, coverage gaps and end state separately. Closure
and low message count do not substitute for the five dimensions. This task makes
no pass-rate claim. Later live comparisons require owner-authorized paid calls,
several repeats, frozen versions and preferably a judge blinded to version.

## Decisions and smallest subsequent implementation

Settled: the requested direction, these two slices, attribution and role boundaries,
no runtime change in this increment, no delay work, no ownership transfer.

Open P choices before runtime integration:

1. Approve the proposed assertion/history and question-status model, especially
   explicit correction targeting and same-event conflict handling.
2. Approve conditional H/N activation and readiness; decide how the new contract
   relates to the November 9 parcel-state removal. Do not restore a mandatory
   possession question without that explicit revision.
3. Decide precedence for new evidence arriving during report construction/send.
   Existing post-report update behavior must remain until revised.
4. Reconcile extra owner research when supplied, choose the checklist subset and
   agree implementation ownership and application branch before runtime edits.

T009 still needs actual reason codes, contact coverage for person/virtual/branch
holders, holder-field meaning/freshness, current/original phone-read support,
record-correction authority, real role/alternative-delivery permissions and
silence timing validity. No external claim is settled by accepting this draft.

Recommended next increment (P): an isolated workspace-only, model-free assertion
reducer and question-history prototype alongside this specification, with literal
invented inputs for W1-W5. It emits fact views and report evidence, performs no
sending and does not select live questions. Approve P1's semantics before coding;
it can then proceed independently of company adapters, extra checklist research
and the coordination branch. Do not interpret this recommendation as implementation
authorization within the present documentation-only request.

Completion checks for that prototype: stable scoped IDs; exact source binding;
no effect on replay; correction retains unaffected facts and historical values;
assignment/possession and stored/called numbers stay distinct; incompatible
same-event accounts remain side by side; unknown stays unknown after timeout;
no generated delivery outcome; all report facts resolve to active source/history;
malformed/cross-case assertions cannot change state. Scripted tests establish
these mechanics only. Extraction, next-action reasoning and live integration
remain later increments requiring real-model verification and the open decisions.

Readiness now: this specification is complete for review. Runtime checklist
integration cannot begin on it as an approved contract. The small offline
prototype is clearly scoped but awaits approval of its new semantics. No full
application acceptance, benchmark improvement or company readiness is claimed.

## Publication audit and isolated reservation — 2026-11-10

The owner subsequently authorized publication conditionally on distinct work,
value and a non-conflicting implementation reservation. Both origins were fetched
again: shared workspace remains `e5627dd`, main application `3660ed6`, redesign
branch `47c47d7`. Checked their tracked code, plans, current task records, branch
inventory and local worktree inventory. No shared implementation or reservation
for `experiments/coordination-facts/` was found; the local directory is absent.
This conclusion is bounded to visible shared records, not unpushed teammate work.

| Already exists; reuse it | Distinct work reserved for the offline prototype |
|---|---|
| `CaseClaim`: exact attributed statements, message linkage and preservation of conflicting claims | Typed, event-scoped projection and explicit correction/supersession relationships; keep the claim sources rather than replace their store |
| `CaseEvidence`: record/comparison summaries; `CaseCause`: cited working theories | Active fact/history views that do not promote a theory to a fact |
| Split `Correction`, person states, differences and model-generated open questions | Deterministic history/replay and question-event projection, independent of model regeneration |
| Existing reminders, deadlines and no-answer wake | Consume literal timeout events as unanswered knowledge; do not implement another timer |
| November 8 state redesign and November 10 checklist research | Test the proposed new history semantics in isolation; do not repeat the existing prompt/state redesign or research |

Value judgment: **8/10**, because this tests a specific missing mechanism behind
repeated phone/custody failures and can reject a weak contract before live-agent
integration. It does not itself fix model question selection or prove quality
improvement. Building a second claim store or another prompt rewrite would have
less distinct value and is outside this reservation.

Reservation: Moustafa's Codex session owns only new
`experiments/coordination-facts/` on workspace main for the model-free prototype,
invented fixtures, checks and its README. No application modules, existing
split/chain code or prompts, schemas, provider configuration, adapters, timers or
live routing are reserved. haf330 retains coordination ownership. Runtime
semantics, full checklist selection, pending research and T009 remain open; the
prototype can exercise proposals as proposals without adopting them in runtime.
Recheck shared ownership/refs before starting; publication is a coordination
checkpoint, not a guarantee against future changes. No implementation is made
in this publication task. See the active reservation in the handoff.
