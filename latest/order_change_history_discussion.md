# Order change history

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
