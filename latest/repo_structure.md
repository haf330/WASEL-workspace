# WASEL — Scalable Repository Structure

Verified application `bac8ab9caf97141914c14005454b9b73dfc91d74` on cumulative `codex/confirmed-order-reconciliation`: 1,141 tests (64 new), Ruff lint/format, eleven README examples, offline packages/built-wheel demo and dashboard structural checks pass. Shared main remains separate; no new remote CI or live-company guarantee is claimed.

## Saved-found local application additions — 2026-10-30

The existing reconciliation domain, port, coordinator and SQLite adapter now support explicit `apply_saved_found` after a saved found/conflict. Two typed records describe the durable receipt and operation outcome. The receipt is optional JSON in the existing v5 row; no new table, migration, service class, store protocol, dependency or recovery infrastructure is added. New files are the offline `wasel_runtime/saved_found_application.py` demonstration and `tests/integration/test_saved_found_application.py`. Product README/reconciliation/submission guides document authority, exact compatibility, provenance, concurrency and write uncertainty. The runtime demo is synthetic support, not another production workflow.

Existing cumulative paired branches and independent repository roots are retained. Generated verification files remain ignored under task `scratch/`; other checkouts, independent intake additions/ownership and paused geography stay intact. [Scope/decisions and simplicity review](saved_found_application_increment.md), closing handoff and existing 28/60 dashboard carry the evidence. No PR, product-main merge or deployment.

## Branch consolidation — 2026-10-29

One cumulative order-work branch now replaces obsolete per-increment branch labels. All historical worktree folders/files remain; their retired clean branches are detached snapshots at the same commits. Published archive tags preserve every retired tip, including unique workspace review notes. Independent intake/source-price worktree and paused geography remain separate. See [archive/recovery and current refs](branch_cleanup_2026-10-29.md). Product structure and verification status are unchanged.


## Bounded reconciliation application additions — 2026-10-29

Verified application `a6457100d38283cba47571f1814a358ac36608b0`: **1,077 tests (67 new)**, Ruff, eleven README examples, offline packages and built-wheel demos pass. Full verification and publication details are in the closing handoff. Earlier pending-policy sections below are historical and superseded.

Isolated paired `codex/confirmed-order-reconciliation` branches retain workspace base `774b5fa`, application base `2b5b182`, intention `b88c056`, main reservation `9a44cf5`, inspected design `ce70578` and pre-product acceptance/intention `9dc5afe`. Original checkouts and intake work remain untouched; no main application integration is assumed.

New application files: `domain/reconciliation.py` (durable investigation and honest observation/persistence outcome), `ports/reconciliation.py` (atomic claim/evidence/case seam), `reconciliation/{__init__,coordinator}.py`, `memory/reconciliations.py`, schema v5 in `memory/database.py`, `wasel_runtime/order_reconciliation.py`, `tests/integration/test_order_reconciliation.py`, and `docs/order-reconciliation.md`. Product README/submission guide link the bounded operation and temporary safety restriction. Existing order/lookup/creation schemas, dependencies and reserved intake/reviewer/geography source are unchanged.

One new table retains the original execution snapshot, lookup actor/context/request, result/interruption and case-application provenance. Creation journal/attempts remain immutable. Runtime demos use temporary synthetic files and actual loopback services; generated test/build artifacts stay ignored in the task workspace's `scratch/`. Dashboard adds only bounded lookup (28/60); broad recovery remains incomplete. A separate safe-recovery protocol is future work, not a permanent prohibition on interrupted/denied/inconclusive investigations. Final verified evidence and SHAs are in the closing handoff.


## Bounded reconciliation reserved; policy pending — 2026-10-29

Isolated sibling `WASEL-reconciliation-workspace/` and its independent `WASEL/` worktree use paired `codex/confirmed-order-reconciliation` branches, based on workspace `774b5fa` / application `2b5b182`. Original checkouts are preserved. Workspace main reservation `9a44cf5` and task intention `b88c056` precede substantive design. [Scope/proposals](confirmed_order_reconciliation_increment.md) reserve new reconciliation modules plus narrowly necessary SQLite changes, runtime demo/tests and documentation; no product file has changed. Existing intake/geography owners remain separate. Proposed file names/layout are not implemented inventory.

## Confirmed-order first creation attempt — 2026-10-28

Actual application additions on isolated `codex/confirmed-order-submission`, based on completed reviewer `ecb8765`: `src/wasel_core/domain/submission.py` (frozen execution and observed/durable outcome), `ports/submission.py` (pure preparation/execution and atomic store seams), `submission/{__init__,coordinator}.py`, `memory/submissions.py`, schema v4 in `memory/database.py`, `src/wasel_runtime/simulator/submission.py` (exact synthetic preparation through the existing creation port), `src/wasel_runtime/order_submission.py`, `tests/integration/test_order_submission.py`, `docs/order-submission.md` and product README updates. No dependency change or reserved intake/reviewer/geography edit. The existing immutable journals/attempts/cases and metadata audit are reused; only one per-draft execution table is added by explicit migration.

The coordinator loads exact saved review evidence, atomically claims before dispatch, freezes request/reference/actual parameters, runs one create and atomically saves matching outcome/case/number. Existing claims never dispatch again. Unknown commits and accepted-result persistence failure remain explicit; interruption/restart cannot blindly resend. 53 new integration tests and all 1,010 tests pass, with Ruff. Actual synthetic company and durable storage, hard process stops, concurrency, HTTP bytes/lost replies and write uncertainty are exercised. Exact SHAs and final package/documentation verification belong in `team_handoff.md`.

Workspace base is published reservation `f3830a9`, avoiding unrelated unmerged review packs. The original workspace/application checkouts and separate intake/source-price worktree remain preserved. Runtime files live only in the independent application; planning/dashboard/intentions/handoff stay here. New generated verification/build artifacts remain ignored under the task workspace's `scratch/`. Dashboard 27/59 adds synthetic first-attempt execution only; lookup/reconciliation, live adapters, later instruction queue, amendments, T001/T007 and paused geography remain future/unresolved. These current additions supersede earlier creation-execution omissions, not their historical evidence.

## Reusable workspace experiment — 2026-10-28

The workspace task comparison and main consolidation are recorded in [PR #1](https://github.com/haf330/WASEL-workspace/pull/1), preserving main's geographic pause. Only workspace files are included. The application task remains `ecb8765`, separately published from application main `03fb2e6`; no application file or branch changed during this integration.

`experiments/stage2-span-grounding/` contains the offline prototype, the original 30 synthetic Lebanese intake cases, 12 additional conversations and 117 proper prefixes, a candidate evaluator, two pytest modules/runner and a portable README. It imports the unchanged application source from `WASEL/src`. Generated reports, input/schema exports and test temporary files go to ignored `scratch/stage2-span-grounding/`; environments and original scratch copies remain local. This directory is experimental workspace material, not application source or an alternative product checkout. `latest/workspace_intentions.md` records the standing intention-commit rule and this preservation task. No application layout or whole-project completion count changed.

## Stage 2 checked WhatsApp order review/confirmation — 2026-10-27

Application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf` is published on paired `codex/order-review-confirmation` task branches, based on application `03fb2e6` / workspace `d66dea0`. Reservation `70f3b7f` and clarified scope `6014b2e` were published on workspace main before product edits. Shared main integration is not claimed. Stage 1 live verification and resolver/provider work remain separately owned; neither was changed.

`OrderReviewer` accepts one complete WhatsApp request/matching checking result and trusted recipient/conversation. It sends a deterministic ordinary full summary through the existing messaging port, including exact price/currency and supplied optional details without internal routing. A trusted unambiguous approval correlated to the exact stored summary establishes presentation and approval together; separate read/display receipts are not mandatory. Delivery/acceptance alone never confirms. Structured synthetic events establish neither language interpretation nor message delivery/human viewing. Company website confirmation remains company-owned.

`OrderReview`, `ReviewKey`, `SummaryReply` and `OrderReviewStore` are new records/seam; `SQLiteOrderReviews` persists latest complete review state with revision comparisons and atomic metadata audit. Explicit schema v3 migration adds one table and preserves prior records. Existing databases require explicit `db-upgrade`. Real-data storage remains disabled. Explicit invalidation survives restart; only new checker execution can install checks through the workflow after invalidation. Caller/integration owns reporting external staleness and dependencies own actually current evaluations. No expiry or caller-supplied freshness timestamp is invented. Unchanged business approval survives geography/context refresh but its use remains gated on matching nonblocking checks. Business corrections clear approval/summary, recheck and require a new full summary and approval.

Failure handling: blocking/invalidated checks and uncorrelated replies are explicit refusals; geographic uncertainty stays nonblocking. Save summary association before sending; unknown/interrupted sends never automatically resend. A trusted exact correlated reply can settle an unknown send acknowledgment. A definitive failed send can be explicitly attempted once again with a new message; there are no hidden retries. Concurrent invalidation/correction prevents stale in-flight writes. Cancellation/programming errors propagate and leave checking invalid. Existing storage conflict/unavailability/corruption/unknown-commit categories remain distinct; audit/state writes are atomic.

Verification: 67 new integration tests pass, covering existing checker/company HTTP, recording messaging and actual SQLite restart, corrections, binding, migration, concurrent revisions, rollback and lost acknowledgment. Runnable `python -m wasel_runtime.order_review` demonstrates restart gating and optional complete price correction in temporary synthetic state. All 957 tests, Ruff lint/formatting, eleven README examples and offline source/wheel builds pass locally; [remote run 40577362622](https://github.com/haf330/WASEL/actions/runs/40577362622) passes Python 3.12/3.13 checks and package builds for this exact application SHA. Dashboard **26/58** splits completed structured review from unimplemented natural-language conversation; source/export regenerated and structurally checked, without visual browser QA.

No collection, incomplete retention, free-text/LLM interpretation, live WhatsApp integration, creation/recovery, batches, framework or replacement architecture is added. Confirmation evidence is for the later automatic-submission workflow, without an additional merchant submission step. T001/company integration/retention gaps remain open. Reconciliation remains cancelled and archived insights add no scope. The historical learning map remains pinned to `51a9afb`.

Current review additions: `src/wasel_core/domain/{order_review,order_summary}.py`, `checking/review.py`, `ports/order_review.py`, `memory/order_reviews.py`, exports and the v3 migration in `memory/database.py`; `src/wasel_runtime/order_review.py`; `tests/integration/test_order_review.py`; `docs/order-review.md` and the product README. Existing checking fixtures are reused. No resolver/provider source or original order/confirmation schema changed.

## Stage 2 shared complete-order checking — 2026-10-27

Integrated application `03fb2e61510b744e8efb06b73d97ce790b79d8c0` on shared `main`; [GitHub run 40556437561](https://github.com/haf330/WASEL/actions/runs/40556437561) passed Python 3.12/3.13 checks including package builds for this exact SHA. Both completed task branches were integrated by fast-forward on 2026-10-27; workspace integration closure is in `team_handoff.md`. No source/layout changes accompanied integration.

New application files: `src/wasel_core/domain/order_checking.py` (immutable complete request/result, exact-input matching and derived gates), `src/wasel_core/checking/{__init__,orders}.py` (existing-port coordinator), `src/wasel_runtime/order_checking.py` (explicit synthetic loopback demonstration), `examples/order-checking/{request,resolved,unresolved,failed}.json` plus fixture README, `docs/order-checking.md`, and `tests/integration/test_order_checking.py`. Domain exports and product README are updated. No dependency, existing schema, resolver/provider or simulator-module change is made.

The coordinator accepts established context, invokes geography then WhatsApp company validation, and preserves the company-owned portal/warehouse path. Full-request binding includes supplied company definitions; matching findings and nonblocking geographic partial results survive company failures. Invalid returned reports become safe bound failures; cancellation/programming exceptions propagate. The demo creates/discards temporary isolated synthetic state and uses the existing HTTP client/server. Scripted/replayed geography is not live reasoning evidence.

Verification: 890 tests (50 new), eleven README Python examples and Ruff lint/formatting pass locally. Stage 2 collection/confirmation/creation and live integration remain unimplemented; Stage 1 live acceptance stays reserved elsewhere. Published reservation `8c1ba99` precedes product edits on paired `codex/shared-order-checking` branches, based on integrated application `7e3f0ca` / workspace `9f3b1ef`. Dashboard source/export now separate the completed checking increment from correction conversations: **25/57**, structurally verified without new visual browser QA. The older inventory below remains historical; these files are additional current application files.

## Simulator text portability correction — 2026-10-27

Application `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b` on `codex/fix-simulator-utf8` changes existing `src/wasel_runtime/settings.py`, `simulator/fixtures.py` and `__main__.py` to use explicit UTF-8 file reads and ASCII-safe console JSON. New `tests/unit/test_runtime_encoding.py` covers four Arabic input boundaries and an actual `sim-scenarios` command on legacy stdout. All five regressions fail before the correction and pass afterward; the full suite passes 840 tests, eleven README examples and Ruff checks. README documents the file/output format. No package, dependency, layout, domain or permission contract changes. Reservation `0a5dfef` preceded implementation; this task branch includes the earlier geography fix and awaits main integration.

## Stage 1 code checkpoint — 2026-10-27

UTF-8 correction — 2026-10-27, application `fff658228075a19a6a8eed8f260cf6f6c3f21e1f` on `codex/fix-geography-utf8`: `src/wasel_runtime/geography/{cli,settings}.py` explicitly reads UTF-8 text and writes UTF-8 reports; console JSON preserves values through ASCII escapes. `tests/unit/test_geographic_cli_encoding.py` adds five offline regressions for legacy file/console encodings, and the existing reference-suite test reads its UTF-8 fixtures explicitly. Verification: 835 tests, eleven README examples and Ruff checks pass. Product `docs/geography.md` and README describe these boundaries. No package/dependency/layout or domain contract changed. Reservation `47e2737` preceded implementation; this task branch awaits integration into shared `main`. The separate live-verification reservation reports credentials supplied; Stage 1 live acceptance remains incomplete.

The owner explicitly said “implement” after settling the Stage 1 discussion. Reservation `1a6c3bd` was published before product edits, from application `f800d39` and workspace `c9a90b7`. The resolver, OpenRouter/Google connectors, configurable execution limits, durable shared US$10 usage reservations, safe diagnostics and local resolve/screen/evaluate tools now exist. Existing geographic request/result/port contracts remain unchanged. `httpx` is the only added runtime dependency.

Local verification: **830 tests**, Ruff lint/formatting, eleven README Python examples and offline sdist/wheel build pass. New checks cover the real execution code with controlled HTTP responses, SQLite concurrency, cancellation, output correction, retry/deadline/call ceilings, input preservation and incomplete-report rejection. They do **not** establish live LLM reasoning or Google behavior. The owner confirmed that API keys are not yet available and requested exact setup requirements; see `WASEL/docs/geography.md`.

Stage 1 remains **incomplete**. Both keys, actual model/provider screening, live country/link/endpoint/privacy/attribution checks and independent review/expansion of held-out reference cases are pending. Shipped fixtures contain three screening and 32 final starter cases with synthetic company mappings; review flags remain false. No paid calls ran. Company data authority/applicability, T001/real retention and T002/T006 remain open. No intake/submission/channel workflow, company-data loader, production rollout or cross-evaluation cache was added. Future caching remains recorded behind replaceable dependencies, without a dormant implementation.

Dashboard remains **24/56**: geographic reasoning and provider items stay white because required live verification is absent. Source/export are regenerated and checked structurally; no visual browser QA is claimed. The older Stage 0 checkpoint below is historical evidence, not the current Stage 1 implementation inventory.

## Verified Stage 0 baseline — 2026-10-27

The accepted Stage 0 foundation is implemented, verified and published at application `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f`. [GitHub checks](https://github.com/haf330/WASEL/actions/runs/40409657037) passed on Python 3.12 and 3.13: each job passed 710 tests, lint/formatting, eleven README examples and the sdist/wheel build. The earlier GitHub workflow-permission blocker was resolved after the owner refreshed access. This completes the accepted synthetic foundation; it does not establish live-company or LLM behavior.

All 100 answers are in `stage_0_completion_discussion.md`; question 100 confirms answers 21–30. Implemented scope: existing order/geography/case/account/validation/creation/lookup/storage contracts plus complete transient batch/single inputs, delivery-problem records, status/custody reads, plain-text messaging/delivery records and policy/memory interfaces; strict immutable TOML settings; synthetic SQLite cases, conversations/messages, receipt deduplication, audit and request/attempt journals; explicit lifecycle/admin commands; modular synthetic company with persistent state and loopback HTTP/client; local integration/package checks. Existing order/case/company contract schemas remain intact.

Verification: **710 tests**, eleven README Python examples, Ruff lint/format checks, an offline locked clean install, sdist/wheel build and installed-wheel imports/tests pass. Tests exercise actual SQLite restart/concurrent writers/migrations/corruption/lock/unknown commitment/rollback, and actual loopback HTTP loss after creation, delayed visibility, current fake permissions, protected/unprotected duplicates and result binding. Local HTTP checks needed socket permission. No real company, WhatsApp or LLM call ran. No LLM-powered behavior was implemented; real LLM evaluation remains required for Stage 1/2 reasoning.

Runnable Stage 0 uses invented data only. `real_data_enabled=true` is rejected and real connection mode cannot silently fall back to simulation. A caller's synthetic-data label cannot prove that arbitrary text contains no real data. T001, real retention periods and company contracts remain open. No automatic retention scheduler or live-data policy is invented. Stages 1–4 execution, real authentication, website/WhatsApp integration, geographic reasoning, recovery, pickup/exception handling, general order search and amendments remain future work. Delivery-problem persistence is Stage 4; batch spreadsheet parsing/uploads are Stage 2.

The implementation replaces the proposed SQLAlchemy/YAML/FastAPI stack with standard-library SQLite/TOML/loopback HTTP for this local foundation. A company-specific Talabetak connector and unconfirmed 72-hour rules are not Stage 0 implementations. Scenario data is replaceable; capabilities remain separate modules behind existing interfaces. Production traffic scale/PostgreSQL/hosting are unverified.

Dashboard: **24 of 56 whole-project items** complete. CI publication/execution is verified and green. Contract completion, local simulation and unimplemented live workflows are separate. Dashboard source/export, JavaScript syntax, graph inventory and references are checked structurally; no visual browser QA is claimed. The separate historical learning map stays pinned to `51a9afb`.


## Stage 1 application additions — code present, live verification pending

- `src/wasel_core/geography/`: `execution.py` (limits/context/budget seam), `reasoning.py` (runtime prompt/internal action schema), `resolver.py` (bounded execution returning existing GeoResolution), package exports.
- `src/wasel_runtime/geography/`: `settings.py`, `http.py`, `openrouter.py`, `google.py`, `usage.py`, `evaluation.py`, `cli.py`, package/module entry points.
- `.env.example`, `examples/geography.toml`, `examples/geography/{request,screening,final}.json` and fixture README. No credentials or real company assignments are included.
- `docs/geography.md` documents setup, behavior, limits, commands and acceptance gaps; main product README links it.
- Unit-test modules cover resolver execution, Google, OpenRouter and evaluation/setup; `test_geographic_cli_encoding.py` adds portable text-I/O regressions. `tests/integration/test_geographic_execution.py` composes production connectors over controlled HTTP. These are not live provider tests.

Planning/research/dashboard remain in this workspace. Runtime prompts, settings, tests and sanitized examples belong to the application. Credentials, diagnostic logs, SQLite budget ledger and run reports stay ignored. Historical inventory below describes the Stage 0 baseline; these new modules are additional current files. No Stage 1 acceptance is claimed.

## Actual application files — 2026-10-26

The runtime includes both `wasel_core` and `wasel_runtime` in the built wheel. Product examples are under `WASEL/examples/`; CI is `.github/workflows/checks.yml`; README verification is `scripts/check_readme_examples.py`. Runtime databases/build outputs remain ignored. Current source inventory:

```text
src/wasel_core/__init__.py
src/wasel_core/adapters/__init__.py
src/wasel_core/adapters/recording_messaging.py
src/wasel_core/domain/__init__.py
src/wasel_core/domain/accounts.py
src/wasel_core/domain/case_storage.py
src/wasel_core/domain/cases.py
src/wasel_core/domain/creation.py
src/wasel_core/domain/enums.py
src/wasel_core/domain/exceptions.py
src/wasel_core/domain/geo.py
src/wasel_core/domain/geographic_evidence.py
src/wasel_core/domain/geographic_resolution.py
src/wasel_core/domain/intake.py
src/wasel_core/domain/logistics.py
src/wasel_core/domain/lookup.py
src/wasel_core/domain/memory.py
src/wasel_core/domain/messaging.py
src/wasel_core/domain/models.py
src/wasel_core/domain/policy.py
src/wasel_core/domain/records.py
src/wasel_core/domain/validation.py
src/wasel_core/memory/__init__.py
src/wasel_core/memory/cases.py
src/wasel_core/memory/database.py
src/wasel_core/memory/operations.py
src/wasel_core/ports/__init__.py
src/wasel_core/ports/accounts.py
src/wasel_core/ports/case_storage.py
src/wasel_core/ports/creation.py
src/wasel_core/ports/geographic_evidence.py
src/wasel_core/ports/geographic_resolution.py
src/wasel_core/ports/logistics.py
src/wasel_core/ports/lookup.py
src/wasel_core/ports/memory.py
src/wasel_core/ports/messaging.py
src/wasel_core/ports/policy.py
src/wasel_core/ports/validation.py
src/wasel_runtime/__init__.py
src/wasel_runtime/__main__.py
src/wasel_runtime/settings.py
src/wasel_runtime/simulator/__init__.py
src/wasel_runtime/simulator/accounts.py
src/wasel_runtime/simulator/client.py
src/wasel_runtime/simulator/company.py
src/wasel_runtime/simulator/creation.py
src/wasel_runtime/simulator/fixtures.py
src/wasel_runtime/simulator/http.py
src/wasel_runtime/simulator/lookup.py
src/wasel_runtime/simulator/state.py
src/wasel_runtime/simulator/validation.py
```

## Historical Stage 0 completion checkpoint 3 — 2026-10-26

The modular synthetic company now executes account lookup, validation, creation and original-submission lookup through existing ports, both directly and over loopback HTTP. Its separate SQLite file persists fake orders/permission overrides/forward-clock offset across restart. Startup fixture snapshots are strict; scenario data selects normal/partial/error/unavailable/refused/lost-reply/delayed/unprotected outcomes. Creation rechecks current synthetic access. Protected repeated requests preserve a number; changed inputs under one reference are refused. Multiple/hidden/empty matches remain inconclusive. Recorded final fake noncreation is explicitly synthetic evidence. Reset changes the order-number namespace and cannot reset the WASEL application file.

`sim-init`, `sim-scenarios`, `sim-serve`, `sim-advance`, `sim-permissions` and `sim-reset` module commands now exist. Transport contains no company rules. The HTTP client validates results against requests, disallows redirects/proxies/non-loopback origins, bounds account/validation retries and never hides creation or lookup retries. No real connector, menu, intake, pickup, exception handling, LLM reasoning or recovery executor is added. Retention/T001 remain open; real-data saving stays disabled.

Verification: 708 tests and Ruff checks pass, including actual loopback HTTP calls, a connection dropped after creation commit, current-permission changes, concurrent protected creation, persistence/reset, malformed result matching, bounded reads, no hidden write/lookup retries and SQLite/journal/case composition. Local HTTP tests required sandbox escalation and passed with loopback socket access. CI and final package/documentation checks remain next. Dashboard 23 of 55; source/export and JavaScript are checked structurally without visual browser QA.


## Historical Stage 0 completion checkpoint 2 — 2026-10-26

SQLite persistence now implements the existing complete-case contract with scoped latest reads, atomic revision replacement, safe failures, corruption checks and no hidden write retries. Related case/journal/attempt and metadata-audit writes commit together. Operation memory persists exact synthetic messages/reply/file references, one active actor/channel operation, separate merchant contexts, duplicate-ID tombstones, closure and scoped message deletion. Original request/translated-parameter journals are immutable; attempt events remain separate. These records do not prove dispatch or implement recovery.

Explicit module commands now exist: `python -m wasel_runtime --settings examples/simulator.toml config-check`, `db-init`, `db-upgrade`, `history-delete` and `journal-inspect` (see application README for arguments). Missing/outdated databases fail normal opening; initialization cannot overwrite an existing file. Schema v1-to-v2 upgrade preserves cases. Runtime storage accepts synthetic mode only; this label is a caller obligation, not an automatic detector of real data. T001 and real retention periods remain open, and no real-data expiry policy is invented.

Verification: 682 tests, Ruff lint/formatting and eleven README examples pass. New checks use actual SQLite files for restart, scope, two concurrent writers, corruption, audit rollback, locks, lost commit acknowledgment, journal binding, deduplication and explicit setup/upgrade. Simulator/HTTP and CI remain next. Dashboard: 22 of 55; synthetic memory/audit/journal execution is separate from unimplemented conversations, field-change history and recovery workflows. No visual browser QA or live company/LLM verification is claimed.


## Historical Stage 0 completion checkpoint 1 — 2026-10-26

Accepted scope is recorded in `stage_0_completion_discussion.md` (all 100 answers). Implemented new complete single/batch inputs, delivery-problem snapshots, status/custody, plain-text messaging/delivery, policy and operation-memory contracts, and strict TOML startup settings with separate synthetic resources. A recording messaging adapter accepts synthetic messages without contacting people. Existing order/geography/case/account/creation/lookup/storage schemas remain unchanged.

Verification: 670 tests pass, plus Ruff lint/formatting. The 17 new cases cover batch bounds/scope/identity/order, custody unknown/denied shape, closure, message matching, configuration guards and memory-record validation. No live company/WhatsApp/LLM calls execute. SQLite persistence, migrations/admin commands, simulator/HTTP and CI are the next increments. No Stage 1–4 workflow is implemented. Real-data saving is rejected; retention durations and T001 remain open. SQLite/TOML/standard-library HTTP replace the proposed SQLAlchemy/YAML/FastAPI stack for this initial local foundation; that is an implementation choice, not a company contract.

Dashboard: 18 of 52 whole-project items are complete, splitting five new contracts from their unimplemented workflows and marking supplied-settings/interface scope complete. Verified contracts are not integration evidence. The historical learning map stays pinned to application `51a9afb`.


## Historical workspace baseline — before Stage 0 completion

`WASEL/` is an independent local Git repository. Implemented files now include `pyproject.toml`, `uv.lock`, `README.md`, `.gitignore`, `src/wasel_core/__init__.py`, `src/wasel_core/domain/{__init__,enums,models,geo,geographic_resolution,geographic_evidence,case_storage,cases,accounts,validation,creation,lookup}.py`, `src/wasel_core/ports/{__init__,accounts,validation,creation,lookup,geographic_resolution,geographic_evidence,case_storage}.py`, and `tests/unit/{test_order_draft,test_geo_resolution,test_order_case_file,test_account_context,test_company_validation,test_company_creation,test_company_lookup,test_geographic_resolution,test_geographic_evidence,test_case_storage}.py`. `CanonicalOrderDraft`, the separate `GeoResolution` result contract, `OrderCaseFile`, its confirmation/submission records, the account-context, company-validation, company-creation, company-lookup and complete-case storage records/ports, and their supporting enums are implemented. The local `.venv/` and generated caches are ignored. The target tree below still includes future components; it is not the current file inventory.

The parent workspace is now the fresh private `haf330/WASEL-workspace` repository. It holds authoritative `AGENTS.md`, the three living design documents, company questions, decision/discussion notes and the new `team_workflow.md`/`team_handoff.md` in `latest/`, plus historical reference material in `archive/`. Planning documents and coding-agent instructions stay outside `WASEL/`; production code, tests, runtime configuration and product documentation belong inside that independent application checkout. The workspace ignores `WASEL/` and has no submodule/subtree or application history. The legacy parent's full Git metadata, local patches/refs and original hashes are preserved in ignored `archive/local-only/2026-10-26-workspace-setup/`, not published to the new remote.

Application version control is active: baseline commit `51a9afb` is pushed to private [haf330/WASEL](https://github.com/haf330/WASEL); `origin` uses `https://github.com/haf330/WASEL.git`, and `main` tracks `origin/main`. The original 26-file baseline is supplemented by geographic-operation domain/interface/test files; local environments, caches, secrets, runtime databases/logs and preview/session artifacts remain excluded. Workspace setup leaves the application working tree and history unchanged. `AGENTS.md` is shared through the workspace repository, not the application repository. It requires explicit assumption checking for unsettled behavior, narrow implementation scope, focused commits, staged-content review and the two-repository collaboration protocol. Each agent records and publishes task ownership and a reviewed application checkpoint; file sync alone cannot synchronize an agent's understanding.

Cleanup is reversible: identical `transfer/` and `transfer.zip` exports and local agent/cache artifacts were moved into the ignored recovery archive. Root files remain authoritative; no duplicate transfer editing is required. The historical course PDF with a colon-containing name was renamed `archive/2026-10-22-before-implementation/course-project-brief.pdf` without changing content, with the old path/hash retained locally. Reviewed historical references remain shared; OS metadata, caches and archived temporary previews are excluded. The workspace README documents fresh-clone setup without developer-specific paths.

`latest/implementation_progress.html` is the browser-ready planning visualization outside the application repository. `latest/implementation-progress-source.html` holds its editable inline source; regenerate the browser page after source edits. The standalone wrapper supplies the theme and utilities needed when opening the map directly in a browser. It maps the proposed order flow, shared support work, pickups and exceptions. Green status is based on verified implementation; white denotes future work. The source item data drives the diagram and item-count progress bar. Update the snapshot alongside completed increments; it does not inspect the repository automatically or form part of the product runtime.

The application serves one company per separately hosted deployment. Company adapter modules support portability across deployments, not request-time company selection. See `Architecture.md` for the confirmed deployment boundary. Single-order and batch-order intake are required; batch intake is a workflow over at most 10 individual orders, without a persisted batch model or ID.

Implemented model responsibilities include order price excluding delivery charge, parcel count, merchant-versus-staff entry provenance, geographic result validation, address-input fingerprints, case/confirmation/submission validation, business-content fingerprints, and frozen submitted core inputs. The geographic result uses one status covering locality plus branch/route assignment. Address reasoning, company mapping lookup/validation, receipt-time fee calculation, and company-specific phone formatting remain future work behind reusable workflow and deployment policy/integration boundaries; exact external contracts remain to verify.

## Complete-case storage files — implemented 2026-10-26

`domain/case_storage.py` adds `OrderCaseKey`, `StoredOrderCase`, `OrderCaseReplacement`, `OrderCaseLoadResult` and `OrderCaseWriteResult`. `enums.py` adds `OrderCaseLoadStatus`/`OrderCaseWriteStatus`; domain exports include them. `ports/case_storage.py` defines `OrderCaseStoragePort` with async create/load/replace and is exported by the ports package. `test_case_storage.py` adds 68 contract cases and an explicitly synthetic, non-durable double. Verification: 653 tests, Ruff checks and eleven README examples pass; dashboard 11 of 47.

The complete case is reused without schema changes; revisions and exact-input write matching remain storage metadata. Merchant/draft scoping, latest-only access, explicit failures and uncertain acknowledgments are defined. Future adapters must enforce atomic revision comparison; tests establish no real database durability. No `memory/` implementation, database/ORM dependency, history, retention/deletion, conversation/audit store, request journal or recovery workflow is added. Product README documents the implemented boundary and synthetic example. T001, all geographic contracts and external company gaps remain unchanged.

## Geographic evidence files — implemented 2026-10-26

`domain/geographic_evidence.py` adds frozen `GeoEvidenceRequest`, `GeoEvidenceFinding` and `GeoEvidenceResult`; `enums.py` adds `GeoEvidenceStatus`. `ports/geographic_evidence.py` defines async `GeographicEvidenceProviderPort.lookup_evidence`. Domain/port exports and `test_geographic_evidence.py` cover them. Verification: 585 tests (61 new), ten README examples and Ruff lint/formatting pass. Existing order/case/geographic schemas and dependencies are unchanged; dashboard 10 of 46.

Requests carry minimal text OR one map link, explicit nullable country restriction and positive finding limit. Findings/report records preserve source evidence and partial failures. `matches_request` checks full input binding, count and known country; it does not prove truth/freshness. The resolver still combines sources/company definitions and returns one existing GeoResolution. Adapters own bounded transport retries; resolver owns evidence strategy; caller owns full reevaluation. No provider/resolver/retry execution, persistence or channel integration exists. See Architecture and the decision ledger for accepted behavior and remaining evidence gaps. The learning map stays pinned to `51a9afb`.

## Geographic operation files — implemented 2026-10-26

`domain/geographic_resolution.py` implements four immutable records: `CompanyGeoAssignment`, `CompanyGeoArea`, `CompanyGeoSnapshot` and `GeoResolutionRequest`. `ports/geographic_resolution.py` defines only async `GeographicResolutionPort.resolve_geography(request) -> GeoResolution`. Domain/port package exports include them. `test_geographic_resolution.py` adds 59 synthetic cases, including compatibility with existing case/validation/creation/lookup records across entry channels. At that increment, verification totaled 524 tests and nine README Python examples, plus Ruff lint/formatting; dashboard 9 of 45. Current evidence-contract totals are above.

The snapshot supplies explicit source/scope/coverage completeness, optional mapping version, area definitions and permitted assignment combinations. Request result checks enforce address/context matching, supplied version and referenced assignment combinations; they cannot verify geographic truth, authority, applicability, exclusion or freshness. Company data loaders and applicability selection remain future integrations. That operation increment added no provider interface; the subsequent evidence interface is implemented above. Strict supplied policy/settings, synthetic persistence and local transport now exist above. Live providers, LLM/workflow execution, real integration retries and operations delivery remain future work. The separate `system-map/` learning artifacts stay pinned to application baseline `51a9afb`, so their inventory is historical rather than the current geographic-operation inventory.

## Older proposed future application layout — actual implementation is listed above

Workspace learning artifacts — 2026-10-26: `latest/system-map/` contains the interactive `wasel-system-map.html` fragment, rendered `preview.html`, complete `reference.md`, machine-readable `inventory.json`, and their maintainable sources `generate.py`, `template.html`, and `guide.md`. These files belong to this workspace, not `WASEL/`. The generator reads all production Python declarations and a separate test evidence index without changing application source. The map is pinned to application `51a9afb` and labels proposed layouts/workflows separately from implemented contracts. Source hashes and line references support checking the snapshot; it does not inspect a running deployment.

`latest/core_order_intake_discussion.md` records accepted future core flows and the completed case-model discussion. `domain/cases.py` implements only data contracts: a case reuses its nested draft UUID, holds optional matching geography and confirmation/submission records, and links an official company number. The current/submitted snapshots are separate. Confirmation evidence and business-content matching, submission outcomes/reasons, UTC event ordering, immutable nested records, and derived operations review are tested in `test_order_case_file.py`. No extra case identity, batch entity, conversation/audit storage, or persistence has been added.

Both WASEL-submitted and website/company-created cases are supported as data. Website cases do not need invented WASEL confirmation/submission history. Intended future website integration calls shared checks/geographic reasoning before company-owned creation and then links the creation result to the WASEL case. Actual company hooks/lookup remain unverified; synthetic case/operation persistence is implemented above. Shared checks and reasoning coordinate company-provided policy/adapters; merchant-specific restrictions remain company-owned. T002/T005/T006/T007 track external contracts.

`domain/validation.py` implements company-validation request, issue, unavailable-check, and result records; `ports/validation.py` implements the single async Protocol interface `CompanyOrderValidationPort.validate_order`. Requests check order/account identity consistency and optional geographic matching. Reports distinguish execution/failure status, errors/warnings, required versus optional unavailable checks, and derived submission blocking. Full-request fingerprints detect changed inputs, including metadata/account/geographic snapshots. Results are separate from the case. `test_company_validation.py` adds 63 synthetic contract cases; at that increment 316 total tests and six README examples passed, plus Ruff lint/formatting. The map had 6 of 42 items complete at that increment. Website entry keeps company checks company-owned and requests WASEL checks/geography; WhatsApp additionally needs company validation. Real check execution, adapter retries, authentication, workflows, and integrations remain unimplemented.

`domain/creation.py` implements immutable confirmed creation request/result records. `ports/creation.py` defines only async `CompanyOrderCreationPort.create_order(request)`; `CompanyOrderRejectionKind` distinguishes input rejection and denied authorization. The result reuses existing OrderSubmission and CompanyValidationIssue records and links the company number on acceptance. Full-request fingerprints and exact submitted-input/time matching check content consistency, not company correlation, idempotency or external truth. Workflow-owned check gating does not pass the earlier validation report. Creation retries/reconciliation are workflow-owned; lookup has the separate contract below and may later become an agent tool. Company website creation remains company-owned. `test_company_creation.py` added 66 synthetic contract cases: at that increment 382 total tests and seven README examples passed, plus Ruff lint/formatting, and 7 of 43 dashboard items were complete. No real adapter, company call, lookup, retry, workflow or persistence was added.

`domain/lookup.py` implements immutable `CompanyOrderLookupRequest`/`CompanyOrderLookupResult`; `ports/lookup.py` defines only async `CompanyOrderLookupPort.lookup_order(request)` and `enums.py` adds `CompanyOrderLookupStatus`. Requests reuse the exact original creation request and lookup-operation account context, with matching merchant and no required creation result. Original and later account snapshots remain separate; company authorization stays authoritative. Results distinguish found with official number, definitive noncreation with an evidence explanation, inconclusive evidence, denied access, temporary unavailability and invalid company data. Negative search alone proves nothing about creation. All non-found outcomes require a safe reason and forbid an order number. Full-input fingerprints/reference/time matching check supplied consistency, not company facts or retry safety. Reports remain outside the case/submission schemas. The later workflow triggers lookup after unknown creation or when resuming an interrupted unfinished submission, and owns repeated attempts/waits. No trigger, lookup, persistence, tool or recovery execution is implemented. `test_company_lookup.py` adds 83 synthetic cases: 465 total tests and eight README examples pass, plus Ruff lint/formatting. At that lookup increment the dashboard had 8 of 44 items complete, tracking lookup contracts separately from recovery; the subsequent geographic operation contract made the count 9 of 45; the evidence contract now makes it 10 of 46. Real company guarantees remain unverified under T007.

Submission UUIDs identify requests separately from logical order UUIDs. Stored submission snapshots preserve core order/geography/context, not raw company payloads or credentials. Future adapters must preserve translated parameters for safe retries. The models check supplied current records, not transition history or authorization. Account-context, company-validation, company-creation and company-lookup records/ports are implemented; actual company checking, account/order lookup, conversation execution, check-result orchestration, retry/reconciliation workflows, and operations notifications remain future work.

This is a proposed target layout, to be revised as implementation proceeds. The proposed dependency boundary keeps `wasel_core` independent of `adapters`.

`domain/accounts.py` implements `AccountContextRequest`, `AccountOrderDefaults`, `MerchantChoice`, `AccountContext`, and `AccountContextResult`; `enums.py` adds `DefaultSource` and `AccountContextStatus`. `ports/accounts.py` defines the single async `AccountContextPort` Protocol method, exported by `ports/__init__.py`. `test_account_context.py` supplies 64 focused cases and small synthetic adapters; they are not production integrations or a simulator. Final context fields, automatic single-merchant selection, and failure categories were accepted after the questionnaire. The contract records trusted website context or WhatsApp account/merchant choices; it does not authenticate them. Deployment fallback defaults belong in future company configuration, not core model defaults. Future company adapters own bounded temporary account-lookup retries; limits/timing remain open. No account database, menu renderer, retry implementation, or full company interface is added.

```text
WASEL/
├── pyproject.toml                 # Dependencies: fastapi, langgraph, pydantic, sqlalchemy, httpx, pytest
├── .env.example                   # API keys (LLM, Maps, WhatsApp, Database URL)
├── docker-compose.yml             # PostgreSQL + Redis (optional) + WASEL API server
├── README.md                      # Current product behavior, setup, and verification
├── .gitignore
│
├── src/
│   ├── wasel_core/                # 🔒 100% COMPANY-AGNOSTIC ENGINE (Zero Talabetak imports!)
│   │   ├── __init__.py
│   │   ├── domain/                # Pure Pydantic models & enums
│   │   │   ├── models.py          # Implemented complete order draft; no batch entity
│   │   │   ├── geo.py             # Implemented GeoResolution contract and input fingerprint
│   │   │   ├── geographic_resolution.py # Implemented request/company snapshot and result checks
│   │   │   ├── case_storage.py    # Implemented latest-case/revision/result contracts only
│   │   │   ├── cases.py           # Implemented case, confirmation, submission contracts
│   │   │   ├── accounts.py        # Implemented account request/context/default/choice/result records
│   │   │   ├── creation.py       # Implemented company-creation request/result and exact matching
│   │   │   ├── lookup.py          # Implemented specific-creation lookup request/result and matching
│   │   │   ├── validation.py     # Implemented company-validation request/issues/unavailable/result
│   │   │   ├── enums.py           # Implemented order/geo/submission/account/validation/rejection/lookup enums
│   │   │   └── events.py          # InboundEvent, OrderSubmitted, CancelRejectedEvent, SLABreachEvent
│   │   │
│   │   ├── ports/                 # Account-context, company-validation, creation and lookup Protocols implemented
│   │   │   ├── __init__.py        # Exports account-context, validation, creation and lookup ports
│   │   │   ├── accounts.py        # Implemented single async account-context operation
│   │   │   ├── validation.py      # Implemented single async company validate_order operation
│   │   │   ├── creation.py        # Implemented single async company create_order operation
│   │   │   ├── lookup.py          # Implemented single async lookup_order for one creation request
│   │   │   ├── geographic_resolution.py # Implemented shared resolve_geography interface only
│   │   │   ├── case_storage.py    # Implemented async create/load/replace interface only
│   │   │   ├── logistics_port.py  # Proposed remaining operations: general search, custody, etc.
│   │   │   ├── policy_port.py     # Abstract methods: validate_fields, get_sla_rules, get_zone_map
│   │   │   ├── messaging_port.py  # Abstract methods: send_text, send_confirmation_card, ask_question
│   │   │   └── geographic_evidence.py # Implemented evidence records are in domain/; provider Protocol here
│   │   │
│   │   ├── memory/                # Shared Order Case File persistence
│   │   │   ├── repository.py      # CRUD for OrderCaseFile, ConversationThread, AuditLog
│   │   │   └── checkpointer.py    # LangGraph state checkpointer for Human-in-the-Loop pauses
│   │   │
│   │   ├── tools/                 # Agent-callable tools (bound to Abstract Ports)
│   │   │   ├── geo_tools.py       # search_lebanese_landmark, check_zone_coverage, detect_ambiguity
│   │   │   ├── order_tools.py     # validate_order_draft, commit_confirmed_order
│   │   │   ├── pickup_tools.py    # get_merchant_confirmed_orders_today, notify_pickup_coordinator
│   │   │   └── exception_tools.py # query_last_holder, record_party_statement, send_branch_report
│   │   │
│   │   └── agents/                # Stateful LangGraph Workflows
│   │       ├── supervisor.py      # Top-level router (routes WhatsApp/Webhook events to the right graph)
│   │       ├── intake_geo_graph.py       # Stage 1 & 2: Order parsing, Geo disambiguation, Confirmation
│   │       ├── pickup_graph.py           # Stage 3: Merchant pickup intake & Branch/CS notification
│   │       └── exception_mediator_graph.py # Stage 4: Rejected-Cancel & Delay detective + Report builder
│   │
│   ├── adapters/                  # 🔌 PLUGINS & EXTERNAL INTEGRATIONS
│   │   ├── companies/
│   │   │   ├── company_config.py  # Load this deployment's single company configuration
│   │   │   └── talabetak/         # Talabetak-Specific Plugin
│   │   │       ├── config.yaml    # 72h SLA rules, required fields, status mappings, pilot branch zones
│   │   │       ├── api_client.py  # Implements LogisticsSystemPort against Talabetak's REST APIs
│   │   │       ├── mapper.py      # Translates Talabetak JSON <-> WASEL Canonical Models
│   │   │       └── webhooks.py    # FastAPI routes receiving Talabetak webhooks (Cancel Rejected, Delay)
│   │   │
│   │   ├── channels/
│   │   │   ├── whatsapp_cloud.py  # Implements MessagingPort for WhatsApp Business API
│   │   │   └── portal_chat.py     # Implements MessagingPort for Warehouse Data Entry / Web Portal
│   │   │
│   │   └── geo/
│   │       ├── google_places.py   # Implements GeoProviderPort using Google Maps Places/Geocoding API
│   │       └── lebanon_gazetteer.json # Local cache of Lebanese towns, duplicate names & common aliases
│   │
│   └── api/                       # 🚀 FASTAPI ENTRYPOINT
│       ├── main.py                # Bind one company adapter at startup (Talabetak first)
│       ├── routes_validation.py   # Synchronous/Async endpoint for Portal & Data Entry validation
│       └── routes_simulator.py    # Local Mock Server simulating Talabetak APIs & WhatsApp for testing
│
└── tests/
    ├── unit/                      # Tests `wasel_core` using Fake/In-Memory Ports
    ├── geo_cases/                 # Test suite of tricky Lebanese addresses ("Beirut, Saidaliyyat Safa")
    └── integration/               # End-to-end tests of Intake -> Pickup -> Rejected Cancel
```
