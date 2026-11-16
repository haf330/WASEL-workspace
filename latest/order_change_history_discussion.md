# Order change history

## CH2 accepted viewer scope — owner, 2026-11-16

Owner answered “ok to all” to the five proposed choices. Build a separate application
localhost browser viewer for the owner/developers, independent of merchant chat/model runtime.
Choose one merchant at process startup. Select confirmed orders from a list with customer,
confirmation date, internal draft ID and recorded company number when available. Include
confirmed orders awaiting submission and unsuccessful/unknown outcomes; exclude drafts.
Use a chronological business timeline with expandable source messages, exact summaries,
approval and submission/reconciliation evidence; keep technical IDs/parameters expandable.
Local synthetic databases only, no login or production authorization claim. Label incomplete,
unavailable and unknown-time evidence explicitly; never reconstruct missing history.
No editing, reconfirmation, retries, company/model calls or real-data retention. Reuse saved
initial submission and later reconciliation evidence, presenting their different meanings.
Completion: scoped selection, exact evidence/correlation, honest legacy/outcome displays,
read-only database/HTTP boundaries, offline regression checks, product/living docs and dashboard.

## CH2 implementation and verification — 2026-11-16

Application `4c5cd08` implements the agreed scope with `memory/history_view.py` and
`wasel_runtime/order_history_viewer.py` / `history_page.py`. One read-only SQLite transaction
covers each page; no schema change or company/model runtime. Saved initial results and later
reconciliation are separately labelled. Legacy confirmed reviews/cases remain selectable,
without synthesizing old messages or summaries. Repeated archive snapshots reuse timeline
events. Technical records remain expandable; stored text is escaped.

16 new offline checks cover evidence/correlation, before-handoff confirmation, outcome types,
found-after-unknown, legacy gaps/case-only records, duplicate events, merchant isolation,
read-only SQL/HTTP, malformed records, script-like source text and concurrent snapshot reads.
2,231 app and 97 playground tests, Ruff and 11 README examples pass. Desktop/mobile browser,
source expansion and empty search checked. Dashboard 46/79 regenerated and structurally
checked; its existing unescaped apostrophe was fixed. No new dashboard browser QA.
Local selected-merchant scans are suitable for synthetic inspection, not a production search
service. Production auth/retention and broader lifecycle history remain incomplete. No paid calls.

## CH2 viewer inspection — 2026-11-16

Initial inspection, before the acceptance above: owner requested a read-only viewer, local
synthetic data and offline checks only. Audience/location, order selection, confirmed-only
coverage, presentation and access/gaps were then unsettled.

Evidence at application `47a482b`: `ConfirmedOrderHistory` holds accepted old/new field values,
revision/application time, supporting merchant texts/quotes and receipt times, exact recorded
summaries/send results, and correlated approval. Separate confirmation archives can repeat
earlier changes; they are snapshots, not distinct change events. `complete=False` identifies
legacy gaps; absent archives and unknown times cannot be reconstructed. Sources are selected
merchant messages, not a full chat or delivery history. Supplied actor identity is not proof
of authentication; send results do not prove real delivery.

`SQLiteOrderHistory.timeline(ReviewKey)` reads by merchant/draft and links the matching
confirmation to `SQLiteSubmissions.load`; it offers no order listing/search or browser UI.
It is two reads, not an atomic concurrent snapshot. Submission journals retain exact requests,
translated parameters and attempt events. Reconciliation evidence is separately available in
`SQLiteReconciliations.load/load_case`; the viewer must distinguish original creation results
from later recorded lookup results. No saved result is not proof of failure or success.

Existing surfaces: application local admin CLI (`journal-inspect`) and workspace intake
playground browser pages (`/`, `/front-door`), with mutation routes and model wiring. Proposed:
an independent application localhost browser viewer for the owner/developer, one merchant
chosen at startup, confirmed-order list with draft/recorded company references, chronological
business evidence with expandable technical details, explicit missing/incomplete labels and
read-only storage. No production roles, company lookup or model calls. These recommendations
are not accepted scope. Dashboard remains 45/78; no implementation status changed.

## CH1 — confirmed-order history retained (owner, 2026-11-16)

Owner accepted: “Yes, keep confirmed-order history”, including superseded values,
supporting merchant messages and exact summaries after the conversation closes. Draft
history follows the existing draft-deletion rules. Real-data retention still needs separate
approval before production use; implementation remains synthetic-only.

First increment: preserve accepted field changes and their source messages, recorded review
summaries, and the exact confirming reply in an immutable confirmation-time archive. Save it
before background enqueue or initial submission; storage failure stops that handoff. A trusted
local read joins the archive to existing submission evidence. No new UI, agent reasoning,
company amendments, batch intake or observability package. Do not invent missing legacy
history or authentication evidence. Each confirmation has its own identity so a later
reconfirmation does not overwrite earlier evidence.

## Inspection evidence — application a83a3b4

An offline real-record example changed Synthetic Customer to Revised Customer, then confirmed.
The active checkpoint held both changes with source quotes; task close cleared it. The review
store then had one row, with the revised summary and confirmation but no original summary
reference. Nine metadata audit entries had action/actor/outcome/time, not field values.
Submission journals already preserve the exact creation request and attempts. Source paths:
`intake/state.py`, `intake/semantic.py`, `intake/review.py`, `memory/order_reviews.py`,
`memory/topics.py`, `memory/submissions.py`. Generated probe output stays in
`scratch/change-history-inspection/result.json`. Supplied interpretations, no model calls.

## Implementation boundaries

Draft state holds the pre-confirmation trace and summary history; it is not copied to a
permanent archive before confirmation. Confirmed archives retain only source messages needed
for changes/approval, business summaries and confirmation evidence, not provider payloads or
model reasoning. Existing checkpoints without the new history metadata are labelled incomplete.
Source receipt times and applied times are different; unknown old timestamps remain unknown.
The current actor is supplied trusted account context, not proof of real authentication.

## CH1 implementation and verification — 2026-11-16

Implemented: typed summary/source/change/approval records; draft summary checkpoints;
SQLite schema 17 immutable, idempotent confirmation archives; handoff failure gate; local
merchant/draft-scoped timeline joined to existing submission execution. Synthetic playground
supplies the store. Prior confirmations remain intact. Legacy checkpoints are incomplete;
missing historical summaries and timestamps are not reconstructed.

15 new cases cover corrections, source/summary binding, fresh conversation restore, close,
draft deletion, handoff failures, later confirmations, scope isolation, immutable/conflicting
writes, malformed evidence and schema-16 upgrade preserving a checkpoint. Full application
suite: 2,215 pass; playground: 97 pass, including archive/submission correlation. Ruff checks,
format and 11 README examples pass. No model, Google or real company/channel calls.
A history UI, authenticated access, broader lifecycle history and real-data retention remain
open. Dashboard adds one completed synthetic slice; broad lifecycle history stays white.
