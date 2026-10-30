# Confirm before background geography — 2026-10-30

## Accepted direction and later work

Owner authorized this implementation after agreeing that intake collects and
checks required fields (including weight), preserves the supplied valid address
without geographic questions, summarizes and confirms. WASEL saves the confirmed
order and acknowledges it immediately. Geography and combined order/result
submission run internally; a later notification reports the established company
outcome. Both Beirut and outside require area/branch/route; only Beirut splits
normal/bulky service. Use the most specific evidence-supported company area.

Technical geographic failure exhausts approved bounded recovery, then is sent as
unresolved with supported partial fields and explicit internal technical reasons.
Talabetak operations handle incomplete results inside Talabetak; no separate
operations message. Post-confirmation corrections are separate amendments with a
new summary/confirmation after establishing any in-flight creation outcome. No
automatic cancellation/replacement is authorized.

## Implementation

Application adds explicit deferred-geography intake/checking composition and a
collection-only prompt; the host omits geographic tools and the older semantic
model audit in this mode. Source/value/type/phone/money/summary approval guards
remain deterministic. The new mode uses one shared technical backup within six
model starts and the existing local proposal-correction bound. Model accuracy
remains probabilistic; no guard proves that every supplied fact was extracted.

`ConfirmedOrders` stores job identity, confirmation fingerprint, language and phase
in a separate explicit synthetic SQLite file. Complete confirmed reviews remain
in existing application schema v5; incomplete messages/transcripts are transient.
A per-job OS lock serializes execution and releases on process exit. Background
checks attach geography without changing approved inputs, actor/country or summary;
revision conflict refuses overwrite. Existing OrderSubmitter claims and frozen
requests own exactly one dispatch; observed/unknown outcomes never grant resend.
Notification is claimed before send, preventing uncertain automatic replay.
Unexpected exceptions leave blocked jobs for investigation rather than an endless
retry. Pending jobs resume with the same explicit directory; real storage remains
disabled and no real company/channel adapters are supplied.

The resolver prompt now permits a town/company-area assignment without street or
building precision and asks for the most specific supported area. Existing partial
candidate search and test service eligibility remain; new candidate algorithms,
production Beirut boundaries and verified bulky rules were not invented.
`evaluation_incomplete` permits unresolved technical handoff while preserving the
technical reason, rather than falsely claiming insufficient merchant address.

## Evidence

Focused real Luna/Azure collection of an existing invented host identity/phone and
owner-supplied Tripoli/جبل محسن address wording reached a summary and confirmation
without geographic tools/questions. The saved job preceded geographic execution.
Real background reasoning then returned resolved locality جبل محسن، طرابلس,
branch TRI-WH1, route TR05 and completed one simulated company creation plus a
recorded outcome notification. This is one focused pass, not broad acceptance.
The original intake ledger reports US$1.121221920 reserved after that probe; no
reset/top-up or provider change. No raw transcript was committed.
Final verification: 1,497 application tests, 55 host tests, 54 fixture assertions,
eleven README Python examples, application and changed-host Ruff/format, offline
sdist/wheel content and dashboard source/export/JavaScript/32-of-64 checks pass.
Whole-host-directory lint reported pre-existing import-order errors in unchanged
files; they were not included in this task. No browser visual QA was performed.
Application checkpoint: `71a2f029250e9d0ab98b4792b6280e91c0b6d139`.

## Later work / limits

- Verify Talabetak create payload/status/partial-field support, actual mappings,
  Beirut scope, bulky rules, storage permissions/retention and company retry/finality
  guarantees. T001/T002/T006/T007 remain open; simulation proves none of these.
- Implement and verify real channel delivery and durable notification receipts,
  safe failed/unknown notification recovery, blocked-job recovery and operational
  monitoring. Current recording send is local only; uncertain sends do not replay.
- Connect bounded reconciliation and verified safe submission retries as needed;
  current background jobs preserve uncertainty without automatic creation replay.
- Implement separate post-confirmation amendment workflow; replacement/cancellation
  needs an explicit policy and company capability. Closed intake does not execute it.
- Broad Arabic/English/Arabizi extraction, corrections, optional-field handling,
  geographic consistency/coverage and failures still need real acceptance cases.
  Existing candidate shortlist can miss/overinclude areas. Context/output/usage
  ceilings still apply. Windows lock path is implemented but not executed on macOS.
- Old previews and historical evidence retain their loaded behavior. The new mode
  is explicitly selected with --intake-only --synthetic-submission and a persistent
  --background-directory. Browser local status polling displays later outcomes for
  up to three minutes; the manual state view can inspect completed jobs;
  original conversations are not resumed across browser/server restart.
