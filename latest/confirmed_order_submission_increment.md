# Confirmed-order submission — independent implementation reservation

## Implemented and verified first-attempt slice — 2026-10-28

Application `2b5b182cc5e1a1a87e67841e33115112f022546c` is committed, pushed and
remote-verified on `codex/confirmed-order-submission`. It implements the accepted
slice below: current saved review gating, atomic durable dispatch ownership and
frozen request/reference/actual synthetic parameters, one creation call, atomic
case/outcome/attempt/audit persistence and explicit observation-versus-durability
results. Interruption, unknown commitment and later callers never authorize resend.
Matching acceptance returns the official number even when its local save fails,
with an explicit persistence/reconciliation warning. It is implemented submission
execution, not just reservation/contracts; actual lookup/recovery remains deferred.

Verification: 53 new integration cases and 1,010 total application tests pass,
plus Ruff, eleven README examples, offline sdist/wheel builds and accepted/unknown
built-wheel loopback demonstrations. Actual synthetic services and SQLite cover
concurrency without company duplicate protection, hard process stops before/after
creation, restart, exact HTTP parameters, lost replies, uncertain commits with and
without actual commitment, rollback, mismatched reports, permissions, review races,
case conflicts and explicit migration. Dashboard source/export regenerated and
structurally checked at 27/59; broad live/retry submission and reconciliation remain
incomplete. Exact paired checkpoint and remaining gaps are in `team_handoff.md`.
No new remote CI success or visual browser QA claim. Original reservation/start
notes below are historical; they no longer describe the current implementation.

## Accepted execution slice — owner answers, 2026-10-28

The successor owner explicitly answered **yes** to deferring lookup execution and
**yes** to the proposed failure contract. These answers settle the previously
pending choices; implement now without another approval step. One initial creation
call, no automatic resend or polling. Unknown/interrupted outcomes durably require
lookup; actual lookup and eventual reconciliation are the next increment. A pending
claim may still be executing and alone is not permission to start lookup.

Load saved current noninvalidated review evidence for the exact order, with no
invented expiry. Atomically claim merchant/draft and save frozen creation request,
reference, actual adapter parameters, attempt evidence and pending complete case
before dispatch. An unconfirmed claim commit prevents this caller from executing.
Only that newly successful claim permits the single call; repeated callers and
restart never acquire it again. A claim precedes possible dispatch and cannot prove
that the network call actually began. In-flight inputs stay frozen.

Matching accepted results require the official number; rejected/failed/unknown
retain their existing meanings. Cancellation/programming errors remain visible
and unfinished claims block resending. If an observed matching result cannot be
saved, return it with explicit persistence-unconfirmed/reconciliation-required
status, preserving an accepted official number without claiming durable success.
Never turn storage failure into proof of company noncreation.

Scoped mechanics: new `domain/submission.py`, `ports/submission.py`,
`memory/submissions.py` and `submission/` coordinator; explicit application SQLite
schema v4 adds one per-draft execution table. Reuse immutable journals, attempt
events, complete cases and metadata audit; claim and final outcome each write
related records atomically. No edits to reserved intake/reviewer modules.
A new synthetic prepared-creation adapter exposes exact parameters before calling
the existing company-creation port. Tests demonstrate local workflow safety only,
not company idempotency/exactly-once guarantees. T001/T007 remain unresolved.

Successor checkpoint, 28 October 2026: refreshed both origins and continued existing
reservation `f3830a9`. Paired `codex/confirmed-order-submission` branches now exist in
isolated sibling workspace/application worktrees, based on workspace `f3830a946a97502c8bd64124c5a3b4f94ae66862`
and application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`. Original checkouts remain
untouched. Successor intention `2fd2ecf` precedes substantive changes. The proposed
first-attempt/no-lookup scope and explicit accepted-result-persistence warning
contract were presented to the owner; both await answers. No product edits yet.

Owner direction, 28 October 2026: this chat is done reviewing and wants a separate
increment it can reserve and build. Intake reservation `891d4e5` explicitly excludes
creation/recovery. Keep that owner; reserve confirmed-order submission separately.
This changes this chat's role prospectively, not the findings from its completed
review. No intake fix, takeover or further review pack is included.

## Concrete product increment

Build an application-owned submission coordinator for one complete checked,
confirmed WhatsApp order, using existing `CompanyOrderCreationRequest/Result`,
`CompanyOrderCreationPort`, journal/attempt records and the synthetic company.
It should progress the existing automatic-confirmation flow without adding a
merchant submission command or confirmation step. Start with supplied structured
inputs and the existing completed reviewer; it does not depend on free-text intake
being corrected or merged.

Intended deliverable: runnable synthetic submission plus durable attempt/outcome
tracking and meaningful integration tests. Demonstrate accepted official number,
explicit rejection, technical failure and uncertain/interrupted outcomes honestly.
Do not infer creation from a confirmation or an unmatched company report.

Recommendation: **8/10** as the next independent slice. It builds a missing product
workflow using existing seams, without duplicating intake or needing live language
evaluation. The main design risk is safe dispatch/restart behavior: the existing
journal stores records but does not itself provide exclusive execution or recovery.

## Ownership, bases and proposed files

- Application base: completed reviewer `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`;
  application main remains `03fb2e61510b744e8efb06b73d97ce790b79d8c0`.
- Workspace scoping base: `137c812c25a39fd5dc9431ab635214351cd1d50a`; fetched shared
  main `c3ab2a4be9e55b04cf4bc0b6d926ceead7543724`; pre-work intention `d088191`.
- Planned task branch in each repository: `codex/confirmed-order-submission`.
  Reservation does not mean those branches exist or application work has begun.
- Proposed scope: new submission coordinator/execution records and durable adapter,
  focused tests, synthetic runtime demo and product documentation. Reserve
  `src/wasel_core/submission/`, narrowly necessary new domain/port/memory files,
  `src/wasel_runtime/order_submission.py` and matching tests/docs. Any shared memory
  contract/schema changes must be scoped explicitly before implementation.
- Intake `intake/{state,review,instructions}`, transient intake store, extraction
  prompts/host and reserved tests stay with their existing owner. Existing checker,
  reviewer and creation/journal seams are dependencies, not permission to redesign
  them. Geography/provider/evaluation work remains paused.

## Existing decisions to preserve

Trusted code must obtain usable current checking/confirmation evidence for the
exact order. Source quote validation and an earlier passing check are not company
creation authority. Company-owned website creation remains separate.

Preserve exact immutable request, submission reference and translated parameters
without credentials before dispatch. Changed details cannot alter an in-flight
request. Existing accepted decisions require reconciliation before any retry after
an uncertain outcome; no new reference makes a duplicate create safe. Creation
adapters must not hide retries or lookup. Complete-record storage does not settle
T001 incomplete-input retention or authorize real data.

## Assumptions and decisions before product edits

The reservation covers design and the subsequent agreed implementation. It is not
an approval of new failure policy. Establish the smallest coherent execution
contract before changing product code:

1. Define durable preparation/dispatch ownership so repeated or concurrent callers
   and restart cannot blindly dispatch twice. Decide how unconfirmed journal/claim
   commits prevent external dispatch. Existing append-only attempt records alone
   are not an atomic execution claim.
2. Settle the first slice's unknown/interruption handling and lookup boundary.
   Recommended narrow slice: one initial creation attempt; preserve uncertain
   outcome as requiring lookup, with no automatic resend. This is a proposal for
   incremental scope, not a replacement for the accepted eventual reconciliation
   requirement. Clarify whether one bounded lookup belongs in this slice; repeated
   lookup/polling and safe creation retries remain undecided.
3. Define how accepted/rejected/failed results and storage failures are recorded
   and returned, including an accepted company creation whose local write fails.
   Never report local storage failure as proof of company noncreation.
4. Keep instructions received during submission from changing the frozen request.
   The accepted later follow-up/update workflow remains separate; do not invent
   its persistent queue or implement amendments in this slice.

Use the existing accepted records and failure categories where possible. Ask only
material uncovered choices, with concrete recommendations; routine module naming
or delegated tool mechanics do not require another approval. T007/company samples
must supply actual idempotency/correlation/finality capabilities. User approval
cannot establish those external facts.

## Completion and exclusions

After the execution contract is settled: publish the reservation before product
edits, implement the agreed slice, exercise actual synthetic services and durable
storage, test refusal/uncertain-commit/concurrent/restart boundaries, update affected
README/living documents/dashboard and commit/publish paired task SHAs. Do not mark
submission/recovery broadly complete from a narrow first-attempt implementation.

No live company/WhatsApp integration, model/Google calls, paid evaluation, new
merchant conversations, batch/spreadsheet intake, amendment, automatic retry,
company-rule invention, retention/T001 decision, branch merge/deletion or PR.
The original reservation preceded application edits/tests; current completion is recorded above.
