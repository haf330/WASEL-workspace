# SA2 service build plan — part by part

Written 2026-11-16 at the owner's request: plan each part now, work from it later, and
change it during implementation when the code says otherwise. It follows the decisions in
`service_architecture_plan.md` (single service first; FastAPI for the HTTP layer; one SQLite
database; no LangGraph or LangChain; Docker undecided). Bases: app `c4040e0`.

**How to use this.** Each part lists its goal, what exists today, steps, choices to settle
with the owner before code, how we know it is done, risks, and size (S, M, L: a rough guess,
not an estimate). "Choices" are recommendations, not decisions. Nothing here is implemented.

## Owner decisions for P1–P3 — 2026-11-16 ("Yes to all")

- **A1** The service's order path is the background profile: collect and confirm in chat,
  geography and submission after confirmation.
- **A2** The second-model review is turned back on in that profile; its cost is measured on
  a real run later.
- **A3** An unknown sender gets one fixed bilingual sentence and no menu.
- **B1** Model-usage records live in their own file.
- **B2** Old test-chat data is not migrated; the service starts fresh (invented data).
- **C1** After an unknown result the single lookup waits 60 seconds; a setting.
- C2 was not asked; the recommendation (no results table yet) is the working assumption.

Implementation of P1–P3 is authorized. Later parts settle their own choices.

**A2 kept as is (SV39, 2026-11-17).** The owner first chose "summary only", then, once told
that this mainly removed the second check of the merchant's approval (the code checks only
that the approval quotes the merchant and points to the current summary, not what it means),
chose "Keep it on approval". The review stays on every turn of a complete order, approval
included; nothing changed in the application. The SV38 baseline: 7–9 s per review call.

**Status 2026-11-16:** P1–P3 are implemented and verified offline (app `ab37444`). Differences
from the plan: the company is used in process, not over HTTP; `serve` has a local console
because the HTTP entry is P4; live geography is a parameter of the service, not yet wired by
`serve`; usage records are two files in one folder; the review needed a small change in the
order conversation to run with deferred geography.

## Order and dependencies

| # | Part | Needs | Size |
|---|---|---|---|
| P1 | Composition root, start command, orders | — | L |
| P2 | One database and one settings file | with P1 | M |
| P3 | Background worker inside the service | P1 | S |
| P4 | Inbound and outbound HTTP entry | P1 | M |
| P5 | Pickup in the application, with saved state | P1 | M |
| P6 | Real coordination agent in the service | P1, P4 | L |
| P7 | Operations view and health | P3, P6 | M |
| P8 | Test chat becomes a client | P4–P6 | M |
| P9 | Connected acceptance run | all | M |

P1–P3 are one first increment in practice: a service that takes an order to its result.

## P1 Composition root, start command, orders

**Goal.** One place in the application builds the running system; one command starts it.
First version handles orders only, on the simulator.

**Today.** The application has the parts (`FrontDoor`, `FrontDoorRuntime`, `OrderTask`,
`run_turn`, `ConfirmedOrders`). The order *host* that joins them lives in the test chat:
`core.py` (session type), `workflow.py` (`conversation`, geography choices, `background_orders`)
and `server.py` (`App`). It uses one fixed invented account and a stand-in for company
validation (`SuppliedCompany`) instead of the simulator's validation.

**Steps.**
1. Move the order host into the application (`wasel_runtime/order_host.py`): session type,
   conversation wiring, geography selection, background-order wiring.
2. Resolve the account per sender through the existing accounts port (the simulator has
   accounts) instead of one fixed account. An unknown sender gets a fixed refusal.
3. Use the simulator's company validation through its HTTP client.
4. `wasel_runtime/service.py`: `build_service(settings)` returns one object owning stores,
   front door (bursts on), handlers, worker and timers, with `start()` and `stop()`.
5. `python -m wasel_runtime serve --settings FILE`; clean shutdown on Ctrl-C.
6. An offline model mode (scripted answers) so the service can be tested without paid calls.

**Choices.**
- A1 Which order profile is the product path? Recommend the background profile: collect and
  confirm in chat, geography and submission after confirmation (matches OL1).
- A2 That profile leaves out the second-model review of the extraction. Recommend turning
  the review back on in the service profile, then measuring its cost on a live run.
- A3 Wording for an unknown sender. Recommend one fixed bilingual sentence, no menu.

**Done when.** One command starts the service; a scripted order (burst, correction,
confirmation, result) passes through the service object; a restart mid-order continues;
existing application tests still pass.

**Risks.** Moving the host changes import paths used by 105 test-chat tests. Per-sender
accounts touch `OrderTask`'s account checks.

## P2 One database and one settings file

**Goal.** One application database and one settings file describe a running system.

**Today.** The test chat uses four files: topics, application records, a jobs file with its
own table outside the migrations, and model-usage ledgers. Model settings are spread over
several files (`geography-luna.toml`, `pickup-luna.toml`, `coordination-decision.toml`,
`routing-intake.toml`) next to `simulator.toml`. The simulator's own database is the
stand-in company and stays separate.

**Steps.**
1. Topics already belong to the application schema: use the one file.
2. Move the jobs table into the application schema (migration 20) with an explicit upgrade.
3. One service settings file that names the model settings files; credentials stay in the
   environment only.
4. Decide and set the SQLite write mode and wait time on purpose, then run the connected
   test with the worker, front door and timers writing at once and look for lock errors.

**Choices.**
- B1 Model-usage records: same database or their own file? Recommend their own file: cost
  data has a different life from business records.
- B2 Old test-chat folders: migrate or start fresh? Recommend start fresh (invented data).

**Done when.** A fresh start creates one application database and one usage file; no code
opens another business database; the connected test shows no lock failures.

**Risks.** Several threads writing to one SQLite file. The code's stance is "no hidden write
retry", so a busy database must fail loudly, not hang.

## P3 Background worker inside the service

**Goal.** Confirmed orders are processed by the service itself, with the result path on.

**Today.** `ConfirmedOrders` supports `results` and `reconcile` (OL1); only the test chat's
`server.py` starts a worker thread and wires them.

**Steps.**
1. A stoppable worker thread in the service, with errors kept for the operations view.
2. Result path and lookup wired from the composition root for every order.
3. Lookup after an unknown result: a configurable wait before the single lookup.

**Choices.**
- C1 Wait before the lookup. Recommend 60 seconds, one attempt, as a setting, until
  Talabetak answers T007.
- C2 Hand results to the front door through a database table now? Recommend no: keep the
  current interface; add the table only when a separate worker process is wanted.

**Done when.** The P1 scripted order gets its result with no manual wiring; an unknown
result gets its follow-up; a restart resends nothing.

## P4 Inbound and outbound HTTP entry

**Goal.** One web entry that a channel connection can call, and one place outgoing messages
leave from.

**Today.** No web layer in the application. `Incoming` already carries what a channel event
needs (person, text, delivery key, reply-to, tap, menu). Outgoing messages go through
`MessagingPort`; the only adapter records them.

**Steps.**
1. Add FastAPI and uvicorn (lock file updated).
2. `POST /channel/events`: validate, check a shared secret, hand to the front door, answer
   at once. Duplicates are already dropped by delivery key.
3. `GET /health`.
4. A local channel adapter that keeps sent messages and serves them at `GET /channel/sent`,
   so the test chat and tests can read what the system said.
5. Our own neutral event format, documented; a real WhatsApp adapter will translate to it.

**Choices.**
- D1 Protection now. Recommend localhost only plus a shared secret from the environment;
  real signature checks come with the real channel.
- D2 Recommend plain (non-async) handlers: the front door runtime is already thread-safe.

**Done when.** The P1 scripted order passes over HTTP; a wrong secret is refused; a repeated
event is ignored; `/health` reports timers and database.

**Risks.** The real channel's format is unknown (Talabetak's tool), so the event format may
need changes later.

**Owner input for P4 — 2026-11-17.** The owner states Talabetak agrees WASEL may store the
data it wants (recorded under T001), so sent messages are saved in the database, not kept in
memory only. D1 (localhost plus shared secret) and D2 are used as recommended; the owner was
asked about D1 and did not object or change it.

**Status 2026-11-17:** P4 is implemented (app `7298163`). Sent messages are saved in the
database (`channel_sent`); the service port is a setting (default 8780).

## P5 Pickup in the application, with saved state

**Goal.** Pickup runs behind the front door from the application and survives a restart.

**Today.** `PickupConversation` and `PickupCoordinator` are in the application. The task
that joins them to the front door (`PickupTask`) is in the test chat and keeps open chats in
memory, so a restart loses them. Pickup needs a model for each reply.

**Steps.**
1. `save()` and `load()` on `PickupConversation` (draft, status, transcript, notes, language).
2. `wasel_runtime/pickup_task.py`: a task handler that saves state after each turn, with the
   existing "stop if a newer message waits" check.
3. Account per sender, as in P1.
4. Offline tests with scripted model answers; a restart in the middle of a pickup chat.

**Choices.**
- E1 Where to save pickup state. Recommend the existing per-topic task-state table (no new
  table), renamed in the documentation from "order state" to "task state".

**Done when.** A scripted pickup chat passes through the service and continues after a
restart; idle pickups still close after 24 hours.

**Status 2026-11-17:** P5 is implemented offline (app `6acceb8`), with E1 as recommended.

**Owner decisions for P6 — 2026-11-17 ("Yes, accept all").** F1: connect the coordination
agent unchanged first, compare with its standalone behaviour, then fix what differs. F2: a
non-merchant with nothing open gets one fixed sentence. F3: multi-case reply attribution is
left as it is, still waiting on the owner's earlier decision about the clarification rate.

## P6 Real coordination agent in the service

**Goal.** The real case investigator runs in the same service and shares the front door
with orders and pickup.

**Today.** The agent is complete on its own: `live_coordinator(...)`, `CoordinationFrontEntry`,
`MerchantOutbox`, and methods a driver must call (`poll_rejections`, `poll_delays`,
`check_clocks`, `run_due`). It has never run next to real order and pickup chats; the test
chat uses a stand-in. It is parked (M135) with known open items.

**Steps.**
1. Build the coordinator in the composition root and use its entry in the front door.
2. Send its messages through the merchant outbox so busy merchants are not interrupted.
3. A stoppable driver thread: poll rejections, delays and clocks for each merchant, and run
   due deadlines. One clock for the whole service.
4. Other people (drivers, branch staff, managers) write in through the same entry; decide
   the reply for someone with no open case and no menu.
5. Run the existing regression plays through the service path offline and compare with the
   standalone results before changing any behaviour.
6. Then add the newer-message check before a manager's decision is carried out.

**Choices.**
- F1 Recommend connecting as-is first (no behaviour change), then fixing what the
  comparison shows.
- F2 Reply for a non-merchant with nothing open. Recommend one fixed sentence.
- F3 Multi-case reply attribution still waits on the owner's earlier decision about the
  clarification rate.

**Done when.** A scripted run has an order chat and a coordination case for the same
merchant: the coordination message is held, released after the order, and the reply reaches
the right case; the regression plays give the same results through the service.

**Risks.** The largest unknown. Coordination wakes cost model calls, so offline tests need
scripted model answers for every role. Polling needs a list of merchants and a clock policy.

**Status 2026-11-17:** P6 steps 1–4 are implemented and one scripted case was compared
(step 5, partly: the recorded regression plays need real models and were not rerun). Step 6
(the check before a manager's decision) is not done.

## P7 Operations view and health

**Goal.** A person can see what is stuck and release it safely.

**Today.** Stopped jobs, failed bursts and timer errors are recorded but only visible in
code. The read-only history viewer shows how such a page can be built.

**Steps.**
1. A read-only page: stopped jobs with reason, failed bursts, timer errors, held coordination
   messages, model spending.
2. Define, for each reason a job stops, the one safe action. Unknown delivery of a result:
   "resend once" or "mark as told". Unverified outcome: "record the outcome after a manual
   check", which sends the final message.
3. Every action is recorded with who and when.

**Choices.**
- G1 Recommend read-only first, then only the two actions above.
- G2 Access. Recommend localhost only until real authentication is designed.

**Owner decisions, 2026-11-17.** G1 accepted: read-only first (stopped jobs with reason,
failed bursts, timer errors, held coordination messages, conversations held by staff, model
spending), then only these actions: resend a result once, mark a result as told, record an
outcome after a manual check, pause and hand back a conversation; each recorded with who and
when. "Who" is a typed name, a record and not proof. G2 accepted: this machine only until
real sign-in is designed. Observability stays separate and deferred; P7 shows only simple
totals from data already saved, read through a layer a later dashboard can reuse.

**Done when.** Each stopped state from the tests appears on the page; each action moves the
job to done exactly once and is recorded.

**Status 2026-11-17:** implemented and checked offline. Differences from the plan: jobs now
keep a reason code and the claimed message (schema 23) so the action follows from the stop;
"record outcome" also covers our own unconfirmed submission and lookup records; a failed
manual result can itself be resent once. Stops with no safe action yet (company validation
blocked after confirmation, a changed confirmation, unexpected errors) are shown only; for
a validation block the merchant is not told. Spending for pickup and coordination shows
only their ledgers' reserved upper bounds.

**Owner decisions G3–G6, 2026-11-21 (Moustafa: "Yes, build it"; extends G1).** Coordination
messages that may not have arrived get the same treatment as a result message stopped while
sending. G3: the page lists each one (person and role, order, text, time, why) and `/health`
counts them, a count only. G4: two recorded actions, "resend once" and "mark as sent"
(nothing sent); never resent automatically. G5: sends answered "unknown" are included with
both actions; "failed" sends are included with "resend once" only. G6: after either action
the case is not woken and its reply reminder does not start; waking it is a later step.
**Status:** implemented and checked offline (app `9c241c6`, schema 29).

**Owner decision G7, 2026-11-21 (Moustafa: "Direct, no model call"; revises G6).** After a
staff resend that arrives, or a "mark as sent", the case carries on as if the first send had
worked, in code with no model call: the follow-up saved before the send (reminder and silence,
decision follow-up, the agent's records) starts from the staff action, using the existing
hours. The case is not woken. **Status:** implemented and checked offline and once live
(app `82bd6b2`).

**Owner decision G8, 2026-11-21 (Moustafa).** Show all open cases as rows first, with order,
kind, stage, waiting party and time, next check, flags and recorded model cost. Needs you
includes active flags, staff handoffs, unsent messages and a wait on someone with no next
check. A dash means no recorded charge. Link the order to one chronological read-only case
page and its available Langfuse traces. Keep existing staff actions in their original sections.

## P8 Test chat becomes a client

**Goal.** One composition, not two. The test chat shows and drives the service.

**Today.** The test chat builds its own system (1,400 lines) and has 105 tests.

**Steps.**
1. The page talks to the service's HTTP entry and reads sent messages from it.
2. Test controls (move the clock, simulate a company event, handle held messages now)
   become service test endpoints, enabled only in simulator mode.
3. Keep the tests that check the page; drop those that only checked the duplicate
   composition once P9 covers them.

**Choices.**
- H1 Older single-chat preview modes. Recommend retiring them after P9 passes.

**Risks.** Diagnostic panels (geography trace, call costs) need an endpoint or are lost.

**Owner decisions, 2026-11-17.** H2 (new): the service serves the test chat itself, switched
on only by an explicit start option, simulator mode only, this machine only, with the same
protection as the operations page; no separate forwarding program. H1 accepted: the older
single-chat preview pages (and the playground's own front-door page) stay unchanged with
their tests until P9 passes, then are retired together. H3 (new): a small side panel from
data the service already saves (state, spending, a link to the operations page) and a
sender choice so other invented people can be played; the old field, check and geography
trace panels stay only in the old pages.

**Status 2026-11-17:** steps 1 and 2 implemented and checked offline and in a browser with
the scripted test model. Controls: handle waiting now, move the simulator clock, add a
website order, mark an order delayed, reject a cancel request. Step 3 (dropping old tests)
waits for P9 as decided. What the page typed is kept in memory only and is lost on restart.

## P9 Connected acceptance run

**Goal.** One repeatable run proves the whole service, replacing CP1's hand-joined runner.

**Steps.**
1. Offline, over HTTP, with scripted model answers: an order with a burst and a correction;
   a pickup; a coordination case while the merchant is busy; a restart in the middle of each.
2. Then one paid run with the owner's go-ahead. It also covers what is still unchecked: the
   price-correction fix, a two-message approval, a message arriving mid-turn, Arabic.
3. Update the dashboard: the service and deployment items.

**Proposal, 2026-11-17 (not yet accepted).**
- *Runner.* One runner in `experiments/service-acceptance/` replaces CP1's hand-joined
  runner. It starts the service as its own process, drives it only over HTTP (the channel
  events and `/channel/sent`), stops and restarts the process mid-scenario on the same
  database, and saves every message and check under ignored `scratch/`. Offline mode uses
  scripted model answers; paid mode starts the real `serve` command.
- *Scenarios, each run once.* S1 English order: a burst, a price correction ("make it 25"),
  a message arriving while a turn runs, a two-message approval, a restart mid-order, the
  company result. S2 short Arabic order to the result. S3 pickup with a restart mid-chat.
  S4 a delay on a website order while the merchant is busy in an order chat; the question
  waits, goes out after, the merchant answers, a restart mid-case, then the manager report.
- *Estimated paid cost* from earlier live runs (order calls about USD 0.0004 each, a
  coordination case 12–36 calls at USD 0.01–0.03): about USD 0.05–0.15 in reported cost;
  reserved upper bounds will be higher. Every agent message is quoted in the report.
- *Choices.* J1 real geography in `serve` (recommend no for P9: geography is measured
  separately and adds Google costs; orders go to the simulator with unresolved geography).
  J2 one number per invented merchant, so the order chat and coordination reach the same
  person (recommend yes; only the invented example accounts change). J3 the paid run needs
  a separate go-ahead after the offline run passes.
- **Owner decision J1, 2026-11-17 (revised from the recommendation).** Connect the real
  geographic resolver to `serve` as an option, off by default, and add one English order
  with real geography (S5) to the paid run; S1–S4 run without it. Why it was missing: P1
  made geography a service input but `serve` never passed it; that open step was noted only
  in the P1 status line and not carried forward. J2 still to ask. *Done 2026-11-17:*
  `service.geography_settings` (app `57ebc89`); checked offline with a stand-in resolver and
  by loading the real one locally without calls. S5: one English order with the option on.
- **Owner decision J2, 2026-11-17.** Each invented merchant uses one number for order chat
  and coordination; only the invented example accounts change. J3 (the paid run needs its
  own go-ahead after the offline run passes) stands as proposed. Offline runner authorized.
- **Status 2026-11-17:** offline run implemented in `experiments/service-acceptance/` and
  passing twice (S1–S4, 16 of 16 checks, about one minute). Finding: when an order turn
  fails, the order chat sends the technical error line to the merchant (it reached the
  merchant as `'request'` in an early offline try); pickup sends a fixed apology instead.
  *Fixed 2026-11-17 (owner: fix before the paid run; app `f183e2c`):* one fixed bilingual
  apology; the technical line stays in the saved state and the log. The runner now checks
  every scenario for leaked technical text (20 of 20 offline checks pass). The paid run
  (S1–S5) waits for the go-ahead.
- **Paid S1, 2026-11-17: stopped** (rate limits on the only route; one rejected repair
  answer; a double apology after the restart). **Owner decisions after it ("yes, agreed with
  all"):** K1 a route chain with a short retry on a rate limit; OpenAI first only if its data
  terms pass our check. Checked the same day: OpenRouter lists the OpenAI route as NOT
  zero-data-retention, so the app's existing rule refuses it; the model is zero-data-retention
  only on Azure (global, EU, US). Chain: Azure → Azure EU → Azure US. K2 Claude Haiku 5.5 as
  the last route, off by a setting until one paid check run (zero-data-retention on Google
  Vertex and Amazon Bedrock, same price per million tokens as today). K3 failed turns retry
  automatically (10 s, 30 s, 2 min; one "a little slow" note after the second failure); after
  the last, "a team member will follow up", the conversation on the operations page with
  "retry now"; never ask the person to resend; failures saved for accountability (this
  supersedes the SV10 apology). K4 one correction with the reason for any rejected model
  answer, including the review's repair step. K5 investigate the double apology.
  *Done 2026-11-17 (app `bd7e34d`):* K1 and K2 (all four routes pass our checks; Haiku off),
  K3 (schema 24, order and pickup), K4. K5 not reproduced from the records; the apology path
  no longer exists and the runner now flags any identical message sent twice in a row.
  Offline P9 run 24 of 24 checks. The paid run waits for the go-ahead.
- **Owner direction, 2026-11-17 (revises K1 and the zero-data-retention rule for the order
  chat):** privacy measures must not restrict capabilities; sharing data with providers such
  as OpenAI is acceptable. The order model uses OpenAI first, then Azure, Azure EU, Azure US
  (Haiku still optional, off). No identifier-replacement layer. Other privacy guards in the
  project are to be listed for the owner; guards that also keep invented and real data apart
  are not removed without asking. Rerun of paid S1 authorized.

**P9 status 2026-11-17:** offline connected run passes (24 of 24). Paid runs, once each after
fixes: S1, S2, S3, S4 (ends in an agreed next step, by design) and S5 (real geography: area
found, no route without the parcel category) all pass. Step 3 (dashboard) done. H1 (retire
the old playground pages and CP1) done 2026-11-17: archived with the dependent review-context
experiment in `archive/2026-11-17-retired-test-tools/`.
**Owner decision 2026-11-17 (after S5):** the service's order chat asks whether the parcel is
bulky or heavy, so a Beirut order can be routed; "unknown" still counts as an answer.

## P10 Shared number: staff takeover (added 2026-11-17)

Design and accepted choices N1–N9 are in `shared_number_discussion.md`. The core is
implemented offline (app `abb8618`); the pause and hand-back controls in the operations view
come with P7.

## Parts outside the single service

- **Docker / first deployment (S2 accepted, 2026-11-17).** Settled choices are recorded in
  `service_architecture_plan.md` (single non-root container + Compose on one local named SQLite
  volume targeting a small cloud VPS in simulator mode; `/channel/events` and `/health` behind
  TLS proxy; `/operations` host localhost/SSH tunnel only; `--test-chat` off by default,
  optional `sim` profile). Still outside this increment: live VPS provisioning/domain TLS, real
  company/channel adapters (`T001`–`T009`), and operator sign-in if `/operations` later leaves
  SSH-tunnel access.
- **Tracing (when observability is reopened).** Carry one identifier from the incoming
  event through the turn, model calls, background job and outgoing message; compare one
  self-hosted tool with LangSmith on invented data; load our regression sets as its
  evaluation data.
- **Scaling path.** A second process for the worker needs the results table (C2); a second
  host needs Postgres and a replacement for the in-process turn lock.
- **Real connections.** The seams already exist: messaging port, company ports, accounts
  port. Each real adapter waits on Talabetak's answers (T001–T009).
- **Open items carried over.** Real-model rechecks (covered by P9 step 2); recovery of
  stopped jobs (P7); coordination re-check (P6 step 6); the "yes then correction" case is
  guarded only by instructions.
