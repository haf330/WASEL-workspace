# Internal consumer assessment — 2026-11-12

**Recommendation: retain the freeze; no further work (8/10).** One concrete internal
consumer exists, but this trace demonstrates no unmet representation need that the
frozen prototype supplies. This is an evidence review, not an integration proposal.

**One instance: the open decider must consume a relayed time limit before asking
about this trip.** In [R120's saved transcript](../coordination-runs/runs/R120-play-open-refused-really-postponed/manifest.json),
the holder says the customer is “not there to receive the order today” and mentions
“maybe next week”. The next outbound asks whether the driver can still reach the
address on this trip. Actual consequence: one unnecessary question and an
owner-stopped play for replay, not an observed real delivery failure.

The producer is the holder's inbound message, carrying the customer's account;
the customer is the reported speaker, not the sender. The concrete consumer is
[`OpenAgent._steps` → `_open_file` → `decide`](../coordination-chain/open/open_design.py).
Required behavior is to retain that attribution, distinguish today from this trip,
and avoid the other-side feasibility question once either side rules the trip out.
This is the owner's experimental rule in
[`prompts/decide.md`, “The customer” and “Keep times apart”](../coordination-chain/open/prompts/decide.md),
not a verified company rule.

**Existing mechanism.** Application main's
[`SQLiteCoordinationStore.case_messages` / `add_claim`](../../WASEL/src/wasel_core/memory/coordination.py)
retain case-assigned message text in sequence and validate cited claim words,
case, sender and role. [`CaseClaim` / `CaseEvidence`](../../WASEL/src/wasel_core/domain/coordination.py)
retain differing accounts and distinguish record evidence from real-world truth.
[`CoordinationTools.observation`](../../WASEL/src/wasel_core/coordination/tools.py)
provides numbered messages with sender, time and text. The workspace
[`SplitAgent._case_file`](../coordination-chain/split/split.py) retains those messages;
open's `_open_file` adds tool results, notes and the question ledger. Open stores
successive `open_step` records; `_bad_refs` checks message numbers, `_notes_view`
attaches sender roles, and `_ledger` distinguishes receipt from model judgments
about addressed/known/part unknown. This validates references, not meanings;
relay identity, completeness and temporal interpretation remain model judgments.
The existing [scripted citation check](../coordination-chain/open/test_open.py)
(`test_notes_must_cite_real_messages_and_show_who_sent_them`) covers the reference
mechanism, not the quality of those judgments.

**Gap and comparison.** R120 shows failure to use available evidence, not lost
source text or a missing attribution channel. The current prompt already adds the
both-sides rule (`c4e3c51`); [R121's saved replay](../coordination-runs/runs/R121-play-open-refused-really-postponed/manifest.json)
records this trip ruled out without asking about it. One replay does not establish
general reliability. No remaining structural gap is demonstrated by this instance.

Frozen [`facts.py`](facts.py) additionally supplies exact excerpt/field bindings,
explicit speaker/relay fields, caller-declared same-fact corrections with history,
unknown values and literal event/time scopes. `scope_comparisons` flags undetermined
overlap; it does not interpret “today”, equate scopes, decide trip feasibility or
select questions. Its [input contract and limits](README.md#inputoutput-contract)
require already interpreted assertions and correction targets. No such mapping
producer or facts-view consumer exists in this traced path. Adding one would add
interpretation/integration work without demonstrating that it fixes this failure.

**Repository boundary and stopping point.** Reviewed application main/origin
`3660ed6`; it has the shared records/tools above, not open or the redesign
`DecisionAgent`. Redesign origin `22e8229` has the branch-only decision agent,
reply-wait guard and model fallback; it remains unmerged into main. R120/R121 used
redesign `47c47d7` and workspace open, respectively recorded at
`ab91ba8`/`617984f` (the latter includes rule `c4e3c51`).
Open/menu/split and facts remain separately owned workspace experiments. No ownership
transfer or runtime adoption follows from this comparison.

Owner direction in this task defers the [R058 human exercise](r058_human_comprehension_2026-11-12.md):
no reviewer answers or human evaluation result exist; neither pass nor fail.
Operational readability is not a requirement for this internal evidence artifact.
Freeze is retained for lack of a demonstrated unmet internal need, not made
conditional on that exercise. Revisit only with a concrete unsatisfied consumer
contract and a source trace showing why existing messages/notes cannot meet it;
extraction, scope interpretation and ownership would then need explicit decisions.
D1 remains unapproved. No implementation is proposed or authorized here.

Verification: 47 unchanged facts unittest checks, Ruff lint and format check
(15 Python files) pass. Documentation links and exact change scope checked; no
model/provider calls or messages. No extraction accuracy, model-quality improvement,
company-policy adoption or runtime-readiness claim.
