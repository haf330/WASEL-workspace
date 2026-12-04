# WASEL — Scalable Repository Structure

## Current layout — 2026-11-15

Dated entries up to this date were moved unchanged to
`latest/history/repo_structure-log-to-2026-11-15.md`. The sections below keep the Stage 1
additions and historical layouts.

Case checkpoints and stalled delays (2026-12-04). The shared case-agent
`times.py` and `act.py` schedule the record check for date-only future promises.
`instructions/charter.md` gives the manager-report rule. The boundary tests run the
watch tool and verify the saved checkpoint with vague and explicit times.

Page tours (2026-12-04): `wasel_runtime/tours.py` holds the steps for Overview, the case
page, Outcomes, Agent quality and Testing and releases; `static/tour.js` (served as an asset)
draws them; `case_pages.nav` adds them; the styles are in `page_style.py`.

Custom Playground stories (2026-12-04): `playground_page.py` shows the examples, prompt
and paste field above the chapters. `playground_stories.py` validates the returned story.
`http.py` routes a validated start through `playground.scenario`, like a built-in situation.

Playground agent timeline (2026-12-04): `case_views.agent_steps` turns a case's saved trace
into short steps and problems (no message text); `playground.py` sends them with the live case
and `playground_page.py` shows them as "What WASEL is doing". Reply ideas and "Try a twist"
were removed from `playground_page.py` and `playground_stories.py`.

Playground clocks and delivery (2026-12-04): `simulator/state.py` stores shop clocks.
`service.py` applies them to hosted work, and `playground.py` calls the existing order-change
wake after recording delivery. `test_sign_in.py` checks independent sessions and after-hours
delivery.

Hosted grader keys (2026-12-03): `wasel_runtime/grader_keys.py` owns in-memory credentials,
`model_readiness.py` probes the server key, and the Playground and sign-in routes control use.
`test_sign_in.py` exercises concurrent grader sessions, queued turns, sign-out and readiness.
`release/browser_test.py --grader-key-fallback` exercises key entry, a shop-owner turn and
session isolation against the release simulator with the demo key rejected.
The browser and load job lives in `.github/workflows/browser-and-load.yml` and can run
manually on GitHub or as a required job called by Release. It also runs on main pushes
and pull requests targeting main that change runtime or release test inputs.

Playground order reference matching (2026-12-03) is in `wasel_core/domain/order_references.py`.
`coordination/agent.py` and `routing.py` apply it in simulator mode. The manager-thread and
router tests cover the short number, conflicting references and duplicate labels.

Scheduled case contact (2026-12-03): `coordination/agent.py` defers due work using
`coordination/timing.py`. `coordination/messages.py` checks the send time, and
`memory/coordination.py` persists the new time using the same deadline.

Playground order-read evidence (2026-12-03): `case_agent/wake.py` records the snapshot,
`case_views.py` orders it against sent questions, and `playground_page.py` renders it.

Model budget settlement (2026-12-03): `wasel_runtime/geography/usage.py` stores pending
reservations in the existing SQLite budget file. Intake attempts in `intake_turn.py` keep
their reservation receipt. The shared OpenRouter connector settles provider-reported costs.

Case-agent decision evidence (2026-11-29): `case_agent/approval.py` checks the report,
follow-up and reply recorded by `act.py` and `case_file.py`. Regression coverage is in
`tests/integration/test_case_agent_wake.py`.

Loop rework step 6 (2026-11-29): `case_agent/reader.py`, `reader_prompt.md`, `plug.py`;
`tests/unit/test_case_agent_reader.py`, `tests/integration/test_case_agent_plays.py`.

Loop rework step 5 (2026-11-29): `WASEL/src/wasel_runtime/case_agent_model.py` (live model with
tool calling); `tests/unit/test_case_agent_model.py`; `experiments/case-agent-smoke/` (paid smoke play).

Loop rework step 4 (2026-11-29): `case_agent/instructions.py`, `instructions/` (`charter.md`,
`kinds/`, `reasons/`, `stages/`), `skills/`; `tests/unit/test_case_agent_instructions.py`.

Loop rework step 3, second part (2026-11-29): `case_agent/act.py`, `wake.py`, `people.py`;
`tests/integration/test_case_agent_wake.py`.

Loop rework step 3 (2026-11-29): `wasel_core/coordination/case_agent/` (`tools.py`,
`gates.py`, `times.py`); `tests/unit/test_case_agent_gates.py`.

Loop rework step 2 (2026-11-28): `wasel_core/coordination/case_file.py` (the case file),
`time_labels.py` and `usual_times.json` (time labels); `tests/integration/test_case_file.py`,
`tests/unit/test_time_labels.py`. Workspace: `latest/agent_loop_rework_plan.md`,
`latest/agent_loop_rules_and_goals.md`.

Delay triage (2026-11-28): `wasel_core/coordination/investigation/triage.py` (risk rule, quiet
watch and its one 24 h extension, `OLD_LABELS`) and `delay_risk.json` (the low-risk labels,
48 hours, the extension and the new-attempt step);
`tests/unit/test_delay_triage.py`, `tests/integration/test_delay_triage_paths.py`.

Grader access (2026-11-25, GA1–GA4): `wasel_runtime/access.py` (sessions, roles, grader
page copy), `sign_in_page.py`, `playground.py` (shops, lease, pool generator),
`playground_page.py`, `playground_company.py` (the pretend company, GA5–GA7); generated
`deploy/playground.toml`, `playground-accounts.json`, `playground-geography.json` and
`playground-company.json`;
`tests/integration/test_sign_in.py`.
The local course demo uses `examples/demo.toml` with `serve --coordination-design case-agent`.
`recorded_runs.py` and `recorded_runs.json` serve two read-only recorded tuning runs linked from the playground (2026-12-03). `playground_page.py` offers one scripted driver reply in A late parcel and shows the latest blocked action and the case outcome with links to the case timeline (2026-12-03) and clears the turn
for a recorded delivery. Its reply ideas and "Try a twist" were removed on 2026-12-04. `test_sign_in.py` checks the driver reply, the simulated Delivered
step while the case still awaits a reply, and closure at the scheduled check.
The staff case view is in `wasel_runtime/case_views.py` and `case_pages.py`.

Space pages (2026-11-25, EV19): `wasel_runtime/spaces.py` (numbers), `space_pages.py` (pages),
`charts.py` (server-drawn SVG charts), routes `/operations/testing`, `/production`, `/health`;
`tests/integration/test_spaces.py`. `statistics.py`, `statistics_page.py` and the Insights page
were removed (old routes forward); `insights_page.py` keeps the weekly report and table helpers.
`scratch/dashboard-preview/demo.py` (ignored) serves the pages on invented data.

Agent versions (2026-11-25): `wasel_runtime/agent_versions.py`, `wasel_runtime/agent/`
(`__main__.py` status/release/production/results, `results.py`), `evaluation/play.py`,
`examples/scorecard-people.toml`; `docs/features.md`, `docs/contracts.md` and
`docs/operations.md` hold the README's former reference sections; production checkouts go to
ignored `WASEL/data/production/agent-v0.N/`.

Demo (2026-11-24): `examples/demo.toml` runs the service with the test chat, pickup and
coordination in `data/demo/`; the README opens with a reviewer "Start here".

Order changes (2026-11-23): `domain/order_change.py`, `ports/order_change.py`,
`wasel_runtime/simulator/change.py` and `tests/integration/test_simulator_order_change.py`;
the simulator database is schema 5 (`order_changes`). Step 2: `wasel_runtime/change_task.py`
and `tests/integration/test_service_order_change.py`; `scratch/order-change-demo/` (ignored)
serves the test chat with invented orders. Step 3: `intake/change_instructions.md`,
`intake/change_review_instructions.md` and `tests/integration/test_service_order_change_chat.py`.
Step 4: `wasel_runtime/change_jobs.py` and `tests/integration/test_service_order_change_send.py`
(also the "Stopped order changes" list, `Operations.stopped_changes`).
Step 6: `experiments/order-changes/` (seven invented change chats, runner, results).
Step 5: `wasel_core/memory/change_requests.py` provides `record_change_request` and
`tests/integration/test_operations_change_requests.py` covers the staff queue and storage.

`experiments/saved-order-crosscheck/` holds four invented sheets with a `saved_order` and a
transcript extractor; the app scorecard plays them with `--saved-order` (off by default).

`experiments/order-chat-languages/` contains fixed Lebanese Arabic, Arabizi and English
merchant lines, expected results, an offline/live order-service runner and a transcript reader.

`experiments/design/wasel-soft-ui/SKILL.md` records the operations design. `page_style.py` holds
the shared neumorphic admin palette and sidebar styles. `operations_page.py` renders the home board and the System page.
`operations_pulse.py` reads counts, closure history, events and scheduled-check state.
`static/lively.js` refreshes the pages and keeps the sidebar selection in sync with the current
section. `static/buttons.js` gives action feedback.
`case_views.py` reads coordination summaries and case history. `case_pages.py` renders the case
rows, filter, timeline, staff action forms and shared sidebar.
`tests/integration/test_operations_lively.py` checks sidebar navigation and case closure from a
second session in Chromium.
`case_actions.py` applies the staff actions on one case (staff actions plan steps 1 and 2).
`coordination/investigation/actions.py` holds the agent's tool shapes, stage lists and tool
version (M157), with `prompts/write_report_points.md`. `prompts/points/` holds the points
design's shared decide prompt, stage instructions and card text (M158, revised M170–M177).
`playbook.json` and `delay_playbook.json` hold the source guidance. The Decider assembles
the applicable slice and adapts its advice for points. `roles.json` holds the role limits.

`investigation/evidence.py` checks numbered pin confirmations and extracts the exact link
for the existing driver-send and manager-proposal paths. `investigation/plan_authority.py`
checks superseded-plan reply references and single-day authorized delivery windows (M221).

**Workspace (`haf330/WASEL-workspace`).** `AGENTS.md`, `README.md`; `latest/` (living documents,
decision ledgers such as `stage4_coordination_discussion.md`, `questions_for_talabetak.md`, the
progress dashboard, design notes, and `history/` for moved entries); `experiments/` (reusable
offline prototypes and live-check tools: `coordination-play/` play runner and D5 sheets,
`coordination-runs/` numbered run records and prompt snapshots, `coordination-chain/open/question_set/`
cancellation question set, `coordination-delay-set/` delay question set,
`coordination-reader-check/`, `coordination-prompt-check/`, geography and intake experiments);
`archive/` (historical); ignored `scratch/` and `WASEL/`.
`latest/observability_snapshot_2026-11-16.md` preserves the deferred observability inventory.
`latest/talabetak-coordination-package/` holds the external handover cover, proposed
technical contracts with JSON examples, operations forms and a joint-test checklist.
These are workspace review documents, not product endpoints or runtime configuration.
`latest/talabetak-build-access-package/README.md` is the standalone fill-in handover
for building the connection: access, data mapping, samples, messaging, rules and
hosting/setup. The two other package files remain supporting references, not separate forms.
`latest/api-building-and-hosting-explained.md` is the separate owner explainer.
Neither selects a deployment or changes accepted integration scope.
Retired 2026-11-17 (H1), unchanged and reversible: the intake playground (pages, host, live
probes, tests, `cr4b_final_live_2026-11-15.md`), CP1 (`acceptance-checkpoint/`) and the
dependent `review-context/` experiment are in `archive/2026-11-17-retired-test-tools/`. Their replacements are the service's
test chat (`serve --test-chat`) and `experiments/service-acceptance/`. Runtime databases and
raw run artifacts stay under `scratch/`.
`experiments/service-load/` runs a scripted load against an exported application commit.

**Application (`haf330/WASEL`).** `src/wasel_core/`: `domain/`, `ports/`, `adapters/`
(recording messaging), `checking/`, `intake/`, `submission/`, `reconciliation/`, `memory/`
(SQLite, including `topics.py`; `errors.py` and `rows.py` are shared by every store), `geography/` (tool-loop resolver), `pickup/`, `conversation/`
(front door, topic records and merchant outbox, CR-1/CR-2), `concurrency.py` (`KeyedLocks`
enforcing `LEVEL_POLL -> LEVEL_CASE -> LEVEL_PERSON`), `coordination/` (coordinator, clocks, contacts, reply
routing, tools, watching, `timing.py` for working hours and promised-step checks (M142), `entry.py` for the front door, `investigation/` (with `points.py`, the M156 case points) with prompts, cards, playbooks and
role limits). `src/wasel_runtime/`: settings, composition modules for each workflow,
`coordination_agent.py` (live models), `frinzo/` (Frinzo message connection and pretend
Frinzo, FZ1–FZ8), `company_api/` (client for the proposed company
contract and a pretend Talabetak, SV50), `intake_turn.py` (order-message loop, model client
and usage records; imported by the playground), `order_task.py` (durable order task),
`front_door.py` (per-person front-door entry, bounded burst pool, and draft timer), `geography/` (OpenRouter, Google, usage ledger) and
`simulator/`. `tests/`, `examples/`, `docs/` (including `coordination.md` and `history.md`).

## Single service files — 2026-11-16

Application: `wasel_runtime/service.py`, `order_host.py`, `serve.py` (command `serve`),
`settings.py` (`ServiceSettings`), schema 20 (`jobs`), `docs/service.md`,
`tests/integration/test_service.py`. Web entry (2026-11-17): `http.py`, `channel.py`,
schema 21 (`channel_sent`), `tests/integration/test_http_entry.py`; dependencies `fastapi`
and `uvicorn`. Pickup (2026-11-17): `pickup_task.py`, `tests/integration/test_service_pickup.py`.
Staff takeover (2026-11-17): front door, outbox and `memory/topics.py`, schema 22
(`staff_messages`, `staff_inbound`), `tests/integration/test_staff_takeover.py`; design in
`latest/shared_number_discussion.md`. Coordination in the service (2026-11-17): wiring in
`service.py` and `serve.py`, `tests/integration/test_service_coordination.py`. Operations
view (2026-11-17): `operations.py`, `operations_page.py`, routes in `http.py`, schema 23
(`jobs` reason/claim/resends, `operations_actions`), `tests/integration/test_operations.py`.
Test chat (2026-11-17): `test_chat.py`, `test_chat_page.py`, routes in `http.py`,
`serve --test-chat`, `tests/integration/test_test_chat.py`. WhatsApp test bridge (2026-11-18): `whatsapp.py`, webhook routes in `http.py`,
`serve --whatsapp`, `examples/whatsapp-test.toml`, `tests/integration/test_whatsapp_bridge.py`. The old workspace playground is
archived (H1). Connected run (2026-11-17):
`experiments/service-acceptance/` (`run.py`, `offline_service.py`, `scenarios.py`); outputs
under ignored `scratch/service-acceptance/`. Container deployment (2026-11-17/18, S2/S2b/S2c):
`Dockerfile`, `.dockerignore`, `.env.example`, `docker-compose.yml`, `deploy/service.toml`,
`deploy/{pickup-luna,coordination-decision,geography-luna}.toml`,
`deploy/Caddyfile.example`, `src/wasel_runtime/backup.py` (`db-backup`, `db-backup-verify`,
`db-restore`, `serve` lock), `src/wasel_runtime/{__main__,serve}.py`,
`.github/workflows/checks.yml` (`container` job), `docs/service.md` (VPS runbook), and
`tests/integration/test_service_deployment.py`. Bounded concurrency (M139, 2026-11-18):
`wasel_core/concurrency.py`, `tests/unit/test_concurrency_locks.py`, and
`tests/integration/test_service_concurrency.py`. The SV64 cap regression and fresh-process
reply replay use `experiments/service-load/reply_cap.py` in the workspace.
`experiments/service-load/reply_latency.py` compares reply timing across app revisions
and joins each accepted event to its case wake and channel delivery.
`experiments/service-load/receipt_guard.py` pairs immutable app revisions and joins
each merchant approval to its shipment and exact local-channel receipt under mixed load.

## Service planning documents — 2026-11-16

`latest/service_architecture_plan.md` (research, ratings and owner decisions) and
`latest/service_build_plan.md` (nine-part build plan). Planning only; no application files yet.

## Message burst files — 2026-11-16

Application: `conversation/topics.py` (`BurstTimings`, `HeldMessage`, `NewerMessage`),
`conversation/front_door.py` (`run_bursts`, `stale`, `newer`), `memory/topics.py` and schema 19
(`topic_pending`), `intake/review.py`/`state.py` (multi-message turns), `intake_turn.py`
(`earlier`), `order_task.py` (`receive_many`), `pickup/conversation.py` (`newer_message`),
`docs/message-bursts.md`; tests in `tests/integration/test_message_bursts.py`. Workspace:
`latest/message_bursts_discussion.md`; playground `--bursts` and unrun `live_burst_probe.py`.

## Order loop files — 2026-11-16

Application: `conversation/front_door.py` (`report_result`, fixed notices), `memory/topics.py`
and schema 18 (`topic_results`), `intake/replies.py` (`outcome_notice`),
`wasel_runtime/confirmed_orders.py` (`results`, `reconcile`), `order_task.py` (link before
queue); tests in `tests/integration/test_order_loop.py`. Workspace:
`latest/order_loop_discussion.md`; playground `front_door_host.attach_results`.

## Confirmed-order history files — 2026-11-16

Application: `domain/order_history.py` validates retained business evidence;
`intake/history.py` builds it from accepted changes and summary snapshots;
`memory/order_history.py` stores immutable confirmation archives (schema 17) and reads a
local timeline linked to existing submission records. Product usage: `docs/order-history.md`.
`memory/history_view.py` reads one merchant's confirmed records in a read-only SQLite snapshot;
`wasel_runtime/order_history_viewer.py` serves the independent localhost viewer, with escaped
server-rendered evidence in `history_page.py`. `tests/integration/test_history_viewer.py`
checks evidence, legacy/outcome states and read-only boundaries.
Workspace decision and limits: `latest/order_change_history_discussion.md`; interface context
and visual record: `latest/history-viewer/{PRODUCT,DESIGN}.md`; synthetic
composition was in the playground's `workflow.py`, now `archive/2026-11-17-retired-test-tools/intake-playground/`.

## Geography review artifacts — 2026-11-15

`latest/geography_acceptance_2026-11-14.md` records the frozen baseline comparison,
verification and limits. `experiments/agentic-resolver/run.py current --no-google`
provides the resolver-only ablation; production keeps Google enabled.

## Stage 1 application additions — code present, live verification pending

- `src/wasel_core/geography/`: `execution.py` (limits/context/budget seam), `reasoning.py` (runtime prompt/internal action schema), `resolver.py` (bounded execution returning existing GeoResolution), package exports.
- `src/wasel_runtime/geography/`: `settings.py`, `http.py`, `openrouter.py`, `google.py`, `usage.py`, `evaluation.py`, `cli.py`, package/module entry points.
- `.env.example`, `examples/geography.toml`, `examples/geography/{request,screening,final}.json` and fixture README. No credentials or real company assignments are included.
- `docs/geography.md` documents setup, behavior, limits, commands and acceptance gaps; main product README links it.
- Unit-test modules cover resolver execution, Google, OpenRouter and evaluation/setup; `test_geographic_cli_encoding.py` adds portable text-I/O regressions. `tests/integration/test_geographic_execution.py` composes production connectors over controlled HTTP. These are not live provider tests.

Planning/research/dashboard remain in this workspace. Runtime prompts, settings, tests and sanitized examples belong to the application. Credentials, diagnostic logs, SQLite budget ledger and run reports stay ignored. Historical inventory below describes the Stage 0 baseline; these new modules are additional current files. No Stage 1 acceptance is claimed.

## Historical workspace baseline — before Stage 0 completion

`WASEL/` is an independent local Git repository. Implemented files now include `pyproject.toml`, `uv.lock`, `README.md`, `.gitignore`, `src/wasel_core/__init__.py`, `src/wasel_core/domain/{__init__,enums,models,geo,geographic_resolution,geographic_evidence,case_storage,cases,accounts,validation,creation,lookup}.py`, `src/wasel_core/ports/{__init__,accounts,validation,creation,lookup,geographic_resolution,geographic_evidence,case_storage}.py`, and `tests/unit/{test_order_draft,test_geo_resolution,test_order_case_file,test_account_context,test_company_validation,test_company_creation,test_company_lookup,test_geographic_resolution,test_geographic_evidence,test_case_storage}.py`. `CanonicalOrderDraft`, the separate `GeoResolution` result contract, `OrderCaseFile`, its confirmation/submission records, the account-context, company-validation, company-creation, company-lookup and complete-case storage records/ports, and their supporting enums are implemented. The local `.venv/` and generated caches are ignored. The target tree below still includes future components; it is not the current file inventory.

The parent workspace is now the fresh private `haf330/WASEL-workspace` repository. It holds authoritative `AGENTS.md`, the three living design documents, company questions, decision/discussion notes and the new `team_workflow.md`/`team_handoff.md` in `latest/`, plus historical reference material in `archive/`. Planning documents and coding-agent instructions stay outside `WASEL/`; production code, tests, runtime configuration and product documentation belong inside that independent application checkout. The workspace ignores `WASEL/` and has no submodule/subtree or application history. The legacy parent's full Git metadata, local patches/refs and original hashes are preserved in ignored `archive/local-only/2026-10-26-workspace-setup/`, not published to the new remote.

Application version control is active: baseline commit `51a9afb` is pushed to private [haf330/WASEL](https://github.com/haf330/WASEL); `origin` uses `https://github.com/haf330/WASEL.git`, and `main` tracks `origin/main`. The original 26-file baseline is supplemented by geographic-operation domain/interface/test files; local environments, caches, secrets, runtime databases/logs and preview/session artifacts remain excluded. Workspace setup leaves the application working tree and history unchanged. `AGENTS.md` is shared through the workspace repository, not the application repository. It requires explicit assumption checking for unsettled behavior, narrow implementation scope, focused commits, staged-content review and the two-repository collaboration protocol. Each agent records and publishes task ownership and a reviewed application checkpoint; file sync alone cannot synchronize an agent's understanding.

Cleanup is reversible: identical `transfer/` and `transfer.zip` exports and local agent/cache artifacts were moved into the ignored recovery archive. Root files remain authoritative; no duplicate transfer editing is required. The historical course PDF with a colon-containing name was renamed `archive/2026-10-22-before-implementation/course-project-brief.pdf` without changing content, with the old path/hash retained locally. Reviewed historical references remain shared; OS metadata, caches and archived temporary previews are excluded. The workspace README documents fresh-clone setup without developer-specific paths.

`latest/implementation_progress.html` is the browser-ready planning visualization outside the application repository. `latest/implementation-progress-source.html` holds its editable inline source; regenerate the browser page after source edits. The standalone wrapper supplies the theme and utilities needed when opening the map directly in a browser. It maps the proposed order flow, shared support work, pickups and exceptions. Green status is based on verified implementation; white denotes future work. The source item data drives the diagram and item-count progress bar. Update the snapshot alongside completed increments; it does not inspect the repository automatically or form part of the product runtime.

The application serves one company per separately hosted deployment. Company adapter modules support portability across deployments, not request-time company selection. See `Architecture.md` for the confirmed deployment boundary. Single-order and batch-order intake are required; batch intake is a workflow over at most 10 individual orders, without a persisted batch model or ID.

Implemented model responsibilities include order price excluding delivery charge, parcel count, merchant-versus-staff entry provenance, geographic result validation, address-input fingerprints, case/confirmation/submission validation, business-content fingerprints, and frozen submitted core inputs. The geographic result uses one status covering locality plus branch/route assignment. Address reasoning, company mapping lookup/validation, receipt-time fee calculation, and company-specific phone formatting remain future work behind reusable workflow and deployment policy/integration boundaries; exact external contracts remain to verify.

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
