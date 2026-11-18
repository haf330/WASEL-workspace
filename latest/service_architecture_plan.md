# SA1 service architecture and framework plan

Started 2026-11-16 by the owner: make the system more manageable, understandable and
scalable. Three ideas were raised: run the application as one real service, divide it into
Docker microservices, and move to LangGraph/LangChain/LangSmith. This is research and a plan.
Nothing here is implemented. Owner decisions of 2026-11-16 are recorded after the choices.

## 1. Where the code stands (measured 2026-11-16, app `c4040e0`)

- About 27,000 lines of application code, 2,283 tests, three dependencies (`pydantic`,
  `phonenumbers`, `httpx`). No Dockerfile, no web framework, no agent framework.
- `wasel_core` areas import only `domain`, `ports` and `memory`, plus a few shared helpers
  (`coordination` and `pickup` use `geography`'s model-loop code; `pickup` uses
  `conversation`). No area imports another area's workflow. The module boundaries already
  exist; they are not process boundaries.
- Largest areas: coordination 5,500 lines, domain 4,000, memory 3,700, intake 2,500.
- State is SQLite (schema 19). The test chat uses four separate files (topics, application,
  jobs, usage). `FrontDoorRuntime` serializes turns with an in-process lock; its own
  docstring says this is "not a worker lease". The background order worker already locks
  across processes.
- Model calls go straight to OpenRouter over `httpx`, with pinned models and providers, a
  usage ledger, call limits and zero-data-retention flags (M120 and later).
- Only the test chat (`experiments/intake-playground`) joins the parts. There,
  coordination is a stand-in, pickup sessions live in memory, and the order-result path is
  wired by hand. The application has no command that starts the whole system.
- The company simulator is already a separate HTTP service.
- Earlier decisions: M18 (2026-11) chose plain Python over LangGraph for coordination
  (7/10 against 6/10, "from memory, not checked against its documentation"). The original
  architecture sketch named LangGraph, FastAPI, Postgres and docker-compose; Stage 0
  superseded that sketch. The owner deferred observability on 2026-11-16.

## 2. One real service — 9/10, do first

**Why first.** Both other ideas need it. A container needs a command to run, and a
framework comparison needs the real system running end to end. It is also where hidden
faults are: the misrouted result message and the dead-end price correction both appeared
only when parts were connected.

**What to build (application, simulated company and channel).**

1. **Composition root.** One module that builds stores, the front door with bursts, the
   order task, pickup, the real coordination entry, the background order worker with the
   result path and lookup, and the timers, from one settings file.
2. **One start command**, `python -m wasel_runtime serve`, with clean shutdown.
3. **One inbound entry** for channel events (message, tap, menu choice), shaped like a
   webhook: verify, drop duplicates, hand to the front door, answer at once.
4. **Move pickup's task into the application** and save its state. Today the test chat owns
   it and a restart loses an open pickup chat.
5. **Connect the real coordination agent** to the front door in place of the stand-in.
6. **One database** for topics, orders and jobs, instead of four files.
7. **Operations view.** List jobs stopped for a manual check and failed bursts, with a safe
   release action. Add a health check.
8. **Test chat becomes a client** of this service, not a second composition.

**Done when:** one command starts everything on the simulator; a scripted chat covering
order, pickup and a coordination case passes across a restart; the test chat uses the same
composition; no paid calls are needed for the offline check.

**Risks.** The in-process turn lock limits the service to one process handling
conversations; that is fine now and is the first thing a second process would have to
replace. Coordination was built and tuned alone, so connecting it will surface routing
conflicts.

## 3. Docker — containers 8/10, microservices now 3/10

**Judgment.** Packaging the service in Docker is cheap and useful: the same run everywhere,
easy hand-over, a clear list of what the system needs. Dividing it into microservices now
would cost more than it gives. The reasons are specific to this project:

- One developer or a very small team; no team owns one part separately.
- The slow part is the model and, later, the company API. Neither gets faster by splitting
  our own code.
- The areas share one database. Services that share a database are a "distributed monolith":
  the costs of both designs.
- The guarantees we worked hardest on (send once, never create an order twice, stop before
  acting on stale input) are easier to keep inside one process and one transaction. Across
  services each becomes a network protocol.

Reviewed guidance agrees on the default (start modular, split on a named pressure), though
it is mostly practitioner opinion, not measurement.

**What to build.**

1. **One image.** Python slim base, `uv` locked install, non-root user, no secrets in the
   image; credentials and settings through environment or a mounted file.
2. **Compose file** with the services that are already separate programs: `app` (the single
   service), `simulator` (stand-in company), `viewer` (read-only history). One named volume
   for the database. Health checks.
3. **CI builds the image** and runs the offline tests inside it.
4. **Later, same image, more processes** when needed: a `worker` container for background
   orders. This needs one change first: the worker must hand its result message to the app
   through the database (an outbox) because it can no longer call the front door directly.
5. **Postgres** replaces SQLite when a second host or steady parallel writes arrive. SQLite
   across containers on one host works on a local named volume with one writer at a time;
   network volumes are unsafe.

**Split a real service out only when one of these is true:** a separate team owns it; it
needs different scaling or hardware; it must be released on its own schedule; it needs
isolation for security (for example the public webhook receiver).

## 4. LangSmith, LangGraph, LangChain

### LangSmith (tracing and evaluation) — 7/10, as an add-on

- **Fit.** It traces plain Python through a decorator or OpenTelemetry, so no rewrite is
  needed. It would give the connected view the observability snapshot says we lack: one
  trace from incoming message to model calls to outgoing message. Our regression sets
  (coordination question sets, geography answer key, order checks) map onto its datasets and
  evaluations.
- **Cost.** A free tier of about 5,000 traces a month with one seat; EU hosting is offered
  on all plans. Paid figures from third-party pages are unconfirmed.
- **The real constraint is data.** Every model call today is sent with zero data retention.
  Tracing to LangSmith's cloud sends prompts and replies, which contain merchant and
  customer details, to another company. That is fine for invented data now. For real data
  it needs Talabetak's permission, or masking of inputs and outputs (supported), or
  self-hosting, which appears to need an enterprise contract.
- **Not compared yet:** open-source tools that can be self-hosted (for example Langfuse).

### LangGraph (agent runtime) — whole migration 3/10, one bounded pilot 5/10

- **What it gives.** Saved state with resume, pause-for-a-human, a drawn graph, and wide
  recognition. Its hosted platform also offers rules for messages that arrive mid-run.
- **What it does not give.** Sending exactly once, deadlines and reminders, one topic per
  person, evidence checks on every extracted value, and the company guarantees. Those stay
  ours, and they are most of the 27,000 lines.
- **Cost of moving.** Our state already lives in SQLite with its own guarantees; a framework
  checkpoint would be a second saved state beside it. Existing checks, cost tracking and
  2,283 tests would need wrapping or rewriting. Published experience is mixed: teams report
  both good results for long-running approval flows and removing it where flows were mostly
  sequential. I found no independent benchmark.
- **Honest answer to "would it make things easier?"** It would make the system look more
  standard and easier to draw. It would not make the hard parts easier, and a full move
  would risk behaviour we have already tested.
- **If you want evidence instead of opinion:** one pilot. Rebuild the pickup conversation
  (630 lines, clear start and end, one human confirmation) as a LangGraph graph behind its
  current interface, run the same tests, and compare code size, clarity and failure
  handling. Decide from that.

### LangChain (model and prompt wrappers) — 3/10

Our model client pins providers, sets retention flags, records cost and limits calls.
LangChain's wrappers would sit on top of exactly the parts we need to control. A LangGraph
pilot does not require them.

## 5. Order of work

1. **Single service** (section 2). Several increments; the largest piece.
2. **Docker image and compose** (section 3, steps 1–3). Small once step 1 exists.
3. **Tracing on invented data** (LangSmith or a self-hosted alternative), when you reopen
   observability.
4. **LangGraph pilot**, only if you want the comparison.
5. **Worker container, outbox, Postgres**: when a named pressure appears.

## 6. Choices for the owner (recommendations)

- **S1** Build the single service first.
- **S2** Use Docker for packaging: one image, a compose file with app, simulator and viewer.
  No microservices now; split only on the triggers in section 3.
- **S3** Inbound entry: add FastAPI and uvicorn for the service's HTTP layer only (webhook,
  health, operations view). They are standard and widely understood; the rest stays plain.
- **S4** One SQLite database now; Postgres when a second host or parallel writers arrive.
- **S5** Tracing: try LangSmith on invented data only, EU region, when observability is
  reopened; compare one self-hosted alternative first. No real data without permission.
- **S6** LangGraph: no migration. Optionally one pickup pilot after steps 1–2. This keeps
  M18 unless the pilot shows otherwise.
- **S7** LangChain wrappers: no.

## Owner decisions — 2026-11-16

Source: "yes to all but not for the pilot. we will later discuss the containers thing".

- **S1 accepted:** build the single service first.
- **S2 not decided:** Docker and containers are to be discussed later. No Docker work until then.
- **S3 accepted:** FastAPI and uvicorn for the service's HTTP layer only.
- **S4 accepted:** one SQLite database now; Postgres when a second host or parallel writers arrive.
- **S5 accepted:** when observability is reopened, compare one self-hosted alternative, then
  try LangSmith on invented data only, EU region. No real data without permission.
- **S6 accepted without the pilot:** no LangGraph migration and no pilot. M18 stands.
- **S7 accepted:** no LangChain wrappers.

Section 5's order becomes: single service; then the container discussion; tracing when
observability is reopened. Each service increment still settles its own material choices
with the owner before code.

## Owner decisions for S2 (first deployment increment) — 2026-11-17

Source: owner "ok go" to the four S2 alignment recommendations.

- **S2 accepted (revises the 2026-11-16 pause):** package the single service with one non-root
  `Dockerfile` (Python 3.12, `uv.lock`) and one `docker-compose.yml` (`app` service, local named
  SQLite volume, `/health` check, `restart: unless-stopped`, automatic first-start init for
  missing databases/ledgers) plus a CI container check.
- **Target:** verify locally first, targeting one small cloud server (VPS) in simulator/demo
  mode until Talabetak company contracts (`T001`–`T009`) are ready.
- **Exposure and protection:** container binds `0.0.0.0:8780` internally and publishes only to
  host loopback (`127.0.0.1:8780:8780`) behind a TLS reverse proxy for `POST /channel/events`
  (`X-Wasel-Secret`) and `GET /health`. `/operations` and `--test-chat` stay unexposed publicly
  and are reached via host localhost or an SSH tunnel (keeping `Host` loopback, same-origin,
  and per-process token checks; container bridge client IPs allowed only when configured).
- **Simulator / test tools:** `--test-chat` stays off in deployment config; optional simulator
  test chat runs behind a separate Compose `sim` profile on its own volume.

## Owner decisions for S2b (day-2 VPS SQLite operations) — 2026-11-18

Source: owner "ok go" to the four S2b recommendations.

- **Container-ready model configs:** add `deploy/pickup-luna.toml`,
  `deploy/coordination-decision.toml`, and `deploy/geography-luna.toml` writing ledgers and
  diagnostics under `/data/usage/` and `/data/logs/`, and wire pickup and coordination into
  `deploy/service.toml` (leaving `geography_settings` commented out since the private routing
  reference is not in Git, and keeping `examples/*.toml` intact for local tests and docs).
- **Online SQLite backup (`db-backup`):** `python -m wasel_runtime --settings ... db-backup`
  backs up all existing configured SQLite files (`application_database`, `simulator_database`,
  `usage/` files, and configured model `usage_ledger`s) via `sqlite3.Connection.backup()` and
  `PRAGMA quick_check` into `--output-dir` (or `<data>/backups/<UTC timestamp>`) without
  overwriting existing backups.
- **Explicit schema upgrades:** keep `db-upgrade` manual (`db-backup` then `db-upgrade` before
  starting a newer image); `serve` checks the existing application schema before calling model
  endpoints and fails fast with upgrade guidance if `user_version != SCHEMA_VERSION`.
- **`/operations` access:** keep `/operations` SSH-tunnel-only (`deploy/Caddyfile.example` keeps
  404 outside `/channel/events` and `/health`, no reverse-proxy Basic Auth snippet).

## Owner decisions for S2c (deployment recovery) — 2026-11-18

Source: owner "ok go" to the S2c deployment recovery plan and safety choices.

- **Backup manifest and `db-backup-verify`:** `db-backup` writes a versioned manifest file
  only after the full backup succeeds, recording database roles, relative file paths, byte
  sizes, SHA-256 checksums, and schema/image metadata (`application` and `simulator`
  `user_version` / `application_id` plus app version) to select a matching image.
  `db-backup-verify` verifies the full backup set offline against its manifest, including
  `PRAGMA integrity_check` and unsafe-path rejection.
- **Safe `db-restore`:** requires an explicit backup directory and stopped writers. To detect
  an idle `serve` process between short-lived SQLite transactions, `serve` holds an
  exclusive OS lock file beside `application_database`, and `db-restore` checks that lock,
  requires `--confirm-stopped`, and verifies exclusive SQLite access on existing target files.
  `db-restore` validates every backup file and manifest field before touching live data,
  resolves targets from trusted `RuntimeSettings` by role, rejects unsafe paths and
  incompatible sets, requires an exact `application` `SCHEMA_VERSION` match by default
  (with `--allow-older-schema` for restore-then-upgrade, never restoring a schema newer than
  the running code), stages copies, preserves existing targets (and any active configured
  SQLite files absent from the backup) in a recovery directory, clears `-wal`/`-shm`/`-journal`
  sidecars, replaces atomically, and rolls back or reports exact recovery steps on partial
  failure. Automatic backup pruning stays deferred.
- **Optional company settings:** forward optional `WASEL_COMPANY_TOKEN` in
  `docker-compose.yml` (and `.env.example`) and add a commented `[service.company_connection]`
  example in `deploy/service.toml` using SV53 defaults, keeping simulator mode the default
  and leaving `service.py`, `company_api/`, and Frinzo adapters untouched.
- **VPS runbook and drills:** document `.env`, pinned images, persistent named volumes,
  Caddy TLS, SSH-tunnel `/operations`, `/health` checks, off-VPS backup export, paired
  upgrade/rollback steps, and online per-database snapshot caveats in `WASEL/docs/service.md`,
  and verify backup, verification, upgrade, and rollback restore offline with synthetic
  SQLite data.

## Owner decisions for bounded concurrency (M139) — 2026-11-18

Source: owner "ok go" to the bounded-concurrency and per-person/per-case locking choices.

- **Deployment settings (`ServiceSettings`):** add `max_turn_workers = 8` (concurrent
  order/pickup turns across distinct people) and `max_coordination_workers = 4` (concurrent
  coordination case wakes across distinct cases) under `[service]`, while keeping `serve`
  single-process (`.wasel.sqlite3.serve.lock` stays) and `ConfirmedOrders` single-worker by
  default. Excess bursts and wakes stay durably queued in `topic_pending` / `coordination_deadlines`.
- **SQLite concurrency:** `Service` startup enables `PRAGMA journal_mode=WAL` on
  `application_database`, `simulator_database`, `UsageLedger`, `IntakeUsage`, and `TurnTimings`,
  with a `5.0 s` default busy timeout (`UnknownCommit` / no-hidden-commit-retry preserved).
- **Observability:** `/health` (aggregate-only, no customer/order data) and `/operations`
  expose `active_turn_workers`, `max_turn_workers`, `pending_burst_people`,
  `active_coordination_workers`, `max_coordination_workers`, `pending_coordination_wakes`, and
  `lock_wait_failures`.

## Sources (reviewed 2026-11-16)

- LangGraph persistence and durable execution: https://docs.langchain.com/oss/python/langgraph/durable-execution
- LangGraph double texting: https://docs.langchain.com/langsmith/double-texting
- LangSmith masking inputs and outputs: https://docs.langchain.com/langsmith/mask-inputs-outputs
- LangSmith regions FAQ: https://docs.langchain.com/langsmith/regions-faq
- LangSmith pricing: https://www.langchain.com/pricing-langsmith
- Modular monolith or microservices: https://milanjovanovic.tech/blog/modular-monolith-vs-microservices
- SQLite WAL across Docker containers: https://simonwillison.net/2026/Apr/7/sqlite-wal-docker-containers/
- When a framework earns its weight: https://activewizards.com/blog/langgraph-vs-direct-api-orchestration-when-the-framework-earns-its-weight/
- A team that removed LangGraph: https://dev.to/nicolaric/why-we-removed-langgraph-from-our-ai-platform-i9o

Limits of this research: framework facts come from documentation pages and search
summaries, not from running the tools. Pricing and plan details change and were not all
confirmed on official pages. Team-size rules for microservices are rules of thumb.
