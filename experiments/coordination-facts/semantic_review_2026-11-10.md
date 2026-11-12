# Adversarial semantic review — 2026-11-10

Prepared for coordination-owner review; no message sent and no decision attributed
to haf330. Reviewed workspace `9bccbbf`, application main `3660ed6`, redesign ref
`47c47d7`; published intention/reservation `5472adb` preceded this increment.
These are invented literal inputs and caller-supplied interpretations. Proposed
semantics remain experimental, not application policy.

Sources: the [contract](../coordination-chain/fact_checklist_contract_2026-11-10.md),
especially “Accepted boundaries”, “Proposed fact and question contract”, “Waiting”
and its publication audit; the [prototype contract](README.md#inputoutput-contract);
unchanged [reducer and evidence projection](facts.py). Exact input text, fact scopes,
source IDs and rejection attempts are in [adversarial_fixtures.py](adversarial_fixtures.py).
The case IDs below match its registry and [focused tests](test_adversarial.py).
Full message bindings use exact Unicode offsets; receipt time is metadata, not
event time. PHONE labels remain opaque.

| Case and source references | Literal inputs / supplied interpretation | Expected under current experimental contract | Observed; review decision |
|---|---|---|---|
| **A1** `first:source`, `second:source`, `third:source`, `details`, `unclear` | D's three before-lunch limitations: customer away, gate locked, van unavailable. “Correction: the limitation I mentioned was the shop being shut.” `ambiguous` names all three candidates. | No unique target: retain three candidates and new account; expose ambiguity. Keep count=2, saved-contact origin and no-answer result. | All seven assertions active; `account.limit` is unresolved; report lists all candidates. Verified mechanics; no target chosen. |
| **A2** A1 plus `clarification` | “That correction referred only to my first note: the shop was shut, not the customer away. My gate and van notes still stand.” `clarified` targets `first`. | A single explicit correction can supersede `first` only. Faithfully resolving the earlier candidate relationship additionally needs a representation the contract does not define. | `first` remains in history; gate, van and unrelated details unchanged; `ambiguous` stays active and unresolved. Raw clarification is retained, but its relationship resolution is **not represented**. **D1 below.** |
| **A3** `D1`–`D4`, `E1`, `M1`–`M4`; `correction_attacks` | D corrects own PHONE-A to B; merchant relays customer's correction from “at work” to “asleep”. E attempts to correct D; merchant's own/different customer's account attempts to replace the relay; attempt 2 targets attempt 1; D targets already superseded first note. | Same speaker/relay/event correction accepted; each crossed identity/event or stale target rejected. A separate event may append its own account. | Valid own/relay corrections accepted; five attacks hit their intended correction guards with no state change. Attempt 2 remains separate. Raw attempted-correction messages survive. Caller labels do not establish real identities; no new decision here. |
| **A4** `D1`, `D2`, `D3`, `E1` | “saved contacts” / “By that I mean the phone address book” for attempt 1; D denies receipt and E says handover to D occurred in explicit H at 09:00. | Unequal text remains unresolved despite this sheet's compatible meaning. Opposite booleans with identical fact/event/time conflict; neither wins. | Both text accounts retained as unresolved; boolean pair conflicting; no correction inferred. **D2 below.** |
| **A5** `<assertion-id>:source` for all ten statements | Opposite possession accounts: handover U with unknown time / 09:00; different handovers 1/2 at 09:00; outing O “morning” / “before lunch”; two unidentified events/times; unidentified / K at 10:00. | Exact keys only; no inferred overlap, non-overlap or event identity. Opposite booleans grouped under unknown event remain unresolved. | Nine views: eight singletons, one unresolved unknown-event pair. No cross-key difference is exposed. All have present values; no missing-information slot represents scope uncertainty. **D3 below.** |
| **A6** `Q0`, `Q1`, `S1`, `q0`–`q2`, `S2` | Location question answered “I don't know”; later volunteered “I have now seen the parcel in the depot cage for outing O.” Same supplied fact scope. | Append evidence without rewriting the answered-unknown event or generating a question/action. | Unknown and known assertions retained; coverage becomes present, relation compatible. Original answered event still cites unknown; reopening same question is rejected. No new question/report action. Rules for a genuinely new missing fact remain outside this projection. |
| **A7** `Q0`, `Q1`, `R`, `T`, `S1`, `q0`–`q4` | Literal reminder hour 2, timeout hour 24, called PHONE-B/saved-contact reply hour 25. | Timeout supplies no fact; late answer updates same question with historical timeout preserved. No new question, call result or report action. | Full eligible/pending/reminder/timed_out/answered history retained. Only called number/origin added. Existing report-send race remains undecided; no sent report is simulated. |
| **A8** independent scoped copy of A6; `replay_attacks` | Absent source; existing IDs with foreign merchant/order/case; changed source text, assertion value or question reason under an old ID. | Reject before state replacement; exact replay no-op. Invalid batch must not leak an earlier valid input. | Seven attacks rejected at intended guards. Evidence/report and prior input tuple unchanged. Batch rejection preserves prior state; separately accepted raw source remains after assertion rejection. Verified mechanics, not a production security claim. |

## Decisions prepared for review

**D1 — resolving a correction's interpretation separately from replacing a value.**
A2 currently retains the honest unresolved state. Three alternative encodings were
checked: target only `ambiguous` (accepted, but leaves `first` active); target both
`first` and `ambiguous` unflagged (rejected: multiple targets require ambiguity);
target both with ambiguity (accepted, supersedes neither). None encodes “the earlier
correction referred to `first`; unrelated notes still stand”. Chaining multiple
value corrections would assert extra supersessions absent from the message.
Proposal for discussion only: an append-only clarification relationship naming the
ambiguous assertion and selected candidate, independent of value supersession.
Decide its source/identity checks, history display and effect on unresolved views
before implementing it. Do not infer that all unequal text is resolved afterward.

**D2 — compatible free text.** A4 deliberately uses an explicit paraphrase yet stays
unresolved. Decide whether a future reviewed semantic relationship may mark such
accounts compatible, with source references. String inequality alone establishes
neither contradiction nor compatibility. No normalization or extraction added.

**D3 — uncertain overlap.** A5's separate views do not prove compatibility. Even the
same explicit handover U is not compared across unknown/known time labels. Decide
whether to expose potential-overlap relationships without joining facts or declaring
conflict. Interval meanings and event identity are unspecified; do not make `None`
a wildcard or infer that “morning” overlaps “before lunch”.
The [D3 contract proposal](d3_uncertain_overlap_contract_proposal_2026-11-12.md)
compares derived notices with explicit source-bound relationships, records all ten
A5 assertions/nine exact-key views and proposes independent undetermined-overlap
notices with precise guards. The owner approved D3-A/B/C on November 12 in this
chat, accepting the P1–P6 experimental contract. The November 12 offline
implementation adds 45 undetermined comparisons beside the unchanged nine A5
exact-key views. See `test_scope_comparisons.py`; the table above records the
pre-D3 observation, not the current comparison output. The literal last event is `handover-K`.

## Verification and next increment

34 offline tests pass: original 24 plus 10 focused checks, with socket/DNS/connection
guards around every new check. Every A1–A8 prefix and duplicate replay is verified;
all accepted assertion excerpts resolve to their sources and report history.
Ruff lint/format passes; W2, W5-late, A2 and A7 command examples run. No clear
documented-contract defect was found, so `facts.py`, W fixtures and original tests
are unchanged. New tests record limitations rather than asserting new policy.
Additional import/modernization/bugbear lint passes on both new Python files.
Applying that stricter selection to the whole folder flags pre-existing B905 at
`facts.py:126` (`zip` without `strict`; length is checked first). This unchanged
style finding is not a documented-contract defect and was left intact.

Smallest useful next increment: coordination owner reviews D1 using A2 and selects
an explicit relationship contract; only then add its isolated representation and
tests. D2/D3, checklist selection, T009 and late-report precedence remain separate.
No model reasoning improvement, runtime readiness or completion-count gain claimed.

Subsequent documentation-only follow-up:
[D1 contract proposal](d1_clarification_contract_proposal_2026-11-10.md) supplies
precise proposed guards, normal/adversarial paper traces and owner choices D1-A/B/C.
It preserves the observed behavior above; approval and implementation remain pending.

Subsequent November 12 documentation-only follow-up: D3 was prepared independently
of D1 and then approved by the owner (D3-A/B/C) in this chat. Its broad candidate
rule yielded 45 paper notices, including the five highlighted pairs; no projection
existed at that documentation checkpoint. See the implementation follow-up below.
D2, extraction, question selection, report precedence and runtime adoption stay separate.

## November 12 D3 implementation follow-up

Reservation `1f4df92` preceded the approved pure comparison projection and appended
report section. Nine focused new offline checks plus the original 34 pass; Ruff
lint/format passes. A5 retains ten assertions/nine views and yields all 45 pairs
(25 opposite/20 equal values), including all five documented benchmarks. An audit
against `37c9b2b` over 226 W/A fixture prefixes preserves every pre-existing evidence
field and report section; all 193 no-pair reports are byte-identical. Fixtures,
existing tests and reducer/input/correction/replay code are unchanged. D1 remains
unapproved; D2, runtime integration, policy adoption and model quality remain open.
