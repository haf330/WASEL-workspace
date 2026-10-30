# Background inspection repair — 2026-10-30

## Result

Three host regressions went red on stale company_creation_attempted=false,
result_current=false after legitimate background company-context enrichment, and
report_send_status=unconfirmed after a completed recording notification. The fix
reads persisted submission execution and completed background job phase, and checks
unchanged order/account/country plus matching current mapping version separately
from enrichment of the request. It does not rerun checks/geography, send, creation
or reconciliation. No application source or schema changed.

A result establishes creation execution; a claim without a result stays unknown,
not false or automatically true. Geographic currency means the saved evaluation
matches current inputs/mapping context, not that geography is resolved or accurate.
A done job was committed only after a matching accepted recording-send result;
inspection reports that source explicitly and real_delivery_verified=false.
Pending sends remain pending; claimed/blocked uncertain sends stay unconfirmed.
This does not create a durable real-channel delivery receipt or retry authority.

Read-only inspection of the original bd1c85e5 saved review/submission/job under the
corrected host returns creation_attempted=true, geography_current=true and recording
send accepted. No model/provider/company request or notification was made. Raw
export and local order values are not committed. Tests cover queued work, mapping
version changes, reopened job storage, repeated reads without side effects, and
uncertain notifications. Existing inference limitations and real integrations stay
open; this repair changes inspection only.

## Where saving happens

The 8780 synthetic background directory is
`scratch/intake-playground/background-orders/` beneath the workspace root.
`application.sqlite3`, table `order_reviews`, stores a complete order, check result,
summary and later merchant confirmation. It first saves the complete review before
summary delivery; confirmation updates that durable record. On confirmation,
`confirmed-jobs.sqlite3`, table `jobs`, records the order key, confirmation fingerprint,
language and phase for background work. The acknowledgment follows successful job
saving. `application.sqlite3` later retains submission executions/cases/journals;
`company.sqlite3` is the separate fake-company state, not real Talabetak storage.
Incomplete messages/transcripts remain in memory. Explicit exports are separate.

At acknowledgment: required-field/type/source/value/phone/money guards have passed,
there are no blocking simulated company findings, and merchant confirmation is
recorded. Actual geographic evaluation and company creation follow in the background.
These checks do not establish real company-rule parity or guarantee model extraction.

## Preview and verification

Older 8780 process and its in-memory session are preserved; it keeps its loaded
inspection code. A fresh corrected preview uses port 8781 and an independent ignored
background directory, with the same original usage ledgers and no paid replay.
The original saved databases remain intact. Review README and living documents in
this task; application README needs no capability change for a host-only repair.
Dashboard count remains 32/64. No new visual/browser QA or live model acceptance is
claimed by this inspection fix.

Final local verification: 63 host tests, 54 fixture checks, changed-file Ruff/format
and dashboard export/JavaScript/32-of-64 structural checks pass. No paid replay.
