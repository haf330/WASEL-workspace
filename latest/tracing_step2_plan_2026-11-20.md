# Tracing step 2 — recording every step: detailed plan, draft 2026-11-20

Owner: "Yes, plan step 2". Planning only; nothing is built. Design: `tracing_and_failure_design_2026-11-20.md`
(accepted choices: OpenTelemetry as the one standard; failure drills count as evaluation; full
inputs and outputs for invented data). Step 1, the failure catalog, is done (app `fe427a8`).

## 1. Done when

- Any reply, report, wake or job can be followed **from the event that started it to every step
  under it**, in one tree, with times, tries, fallbacks and results.
- Any failed step carries its **catalog name, raw code and first cause**; the root of the tree
  says which step failed first.
- Work that continues later (a deadline, a background job, a message sent hours later) **links
  back** to the work that scheduled it.
- Every test that makes something fail also checks the recorded name and first cause.
- Recording adds **under 1% to a turn's time** (measured in the load test) and never stops work
  if recording itself fails; such failures are counted and shown.

## 2. Pieces

1. **Tracing module** (new): starts and ends spans, carries the context through `async` code and
   thread pools, marks failures with the catalog (step 1), finds the first cause, stamps the
   version. Off by default in tests unless a test turns it on.
2. **Local span store** (new, SQLite in the usage folder): every span is kept on our server, so
   the dashboard, the scorecard and the weekly report read the same records without any outside
   service. A small command shows one trace as a timed tree.
3. **Langfuse export** (switch, later): the same spans sent to Langfuse's EU cloud through
   OpenTelemetry once the owner adds the keys. Nothing else changes.
4. **Links across time** (small database change): deadlines, confirmed-order jobs and outgoing
   messages save the trace and step that created them; when they run, the new trace links back.

## 3. Where traces start

| Starts a trace | Today's entry point |
| --- | --- |
| A message or tap arrives | the channel event handler (`http.receive`) |
| A held burst is released and a chat turn runs | the front door's turn and burst timers |
| A company event or late/no-action clock is swept | the service's coordination loop |
| A deadline falls due (reminder, check, silence, wake) | the coordinator's `run_due` |
| A confirmed order job runs | the confirmed-order worker |
| An operations action | the operations page actions |
| A scorecard story try | the scorecard runner (comes with the scorecard) |

## 4. What each kind of step records

Common to all: name, part of the system, start, end, duration, result (ok / failed / refused /
gave up), failure catalog name and raw code, first cause, try number, links to case, person,
order, message, deadline and job, and the version stamp.

| Step | Extra fields |
| --- | --- |
| Model call (every try) | model, provider, fallback from, tokens in/out/cached, cost, finish reason, wait before retry, input and output (invented data) |
| Model answer checks | which check failed, correction asked, tries used |
| Agent decision step | stage, chosen action, refused or not and why |
| Tool or company read | tool, short arguments, result size, cached or fresh |
| Rule checks on a message | each rule's result |
| Send | channel, state changes (claimed → sent → confirmed / failed / unknown), delivery result time |
| Routing a reply | chosen case or order chat, tries agreeing, held or asked "which order?" |
| Database write | lock wait time (only when it waited) |
| Map and place lookups | service, request count, evidence accepted or refused |

Model calls follow OpenTelemetry's conventions for AI calls (`gen_ai.*` names) so Langfuse reads
them directly; WASEL's own fields use `wasel.*` names.

## 5. Order of work, in small verified increments

| Increment | What | Files touched (main) | Size |
| --- | --- | --- | --- |
| **2a** | Tracing module, local span store, first-cause logic, the "show one trace" command, tests. **Done** (app `d566b73`): about 16 µs per recorded step; dropped or failed writes counted | new files only | medium |
| **2b** | Every model call and its tries and fallbacks, at the shared model connection; order-chat model routes; pickup model. **Done** (app `c6e9604`) | `geography/openrouter.py`, `coordination_agent.py` (model class only), `intake_turn.py`, `pickup_conversation.py` | medium |
| **2c** | Outside calls: company API, map services, message sends and delivery results. **Done** (app `99bd6d2`); delivery results arriving later come with the entry points (2d) | `company_api/client.py`, `geography/http.py`, `coordination/messages.py`, channel adapters | medium |
| **2d** | Entry points and context crossing: channel events, front-door turns and bursts, service loops, thread pools, plus the links saved on deadlines, jobs and sends (database change). **Done** (app `a8681d0`, haf330 per owner); recording on by default; links on deadlines and jobs (schema 28); delivery results arriving later not linked yet | `http.py`, `front_door.py`, `service.py`, memory schema | large |
| **2e** | Inside the coordination agent: wakes, decision steps, tool calls, readers, answer checks, rule checks. **Done** (app `cd95af0`) | `coordination/agent.py`, `coordination/tools.py`, `coordination/investigation/` | large |
| **2f** | Inside order chat, pickup and confirmed-order jobs. **Done** (app `9676243`; pickup test and a flush race fix in `a18d528`) | `order_task.py`, `pickup_task.py`, `confirmed_orders.py` | medium |
| **2g** | Recording-failure counter on `/health` and the operations page; overhead measured in the load test. **Done** (app `c477c7b`): offline S1–S4 on vs off, median turn 1.040 s vs 1.041 s (the acceptance run, not the load runners) | `operations.py`, load test | small |
| **2h** | Langfuse export switch (when keys exist). **Done** (app `16becf4`), off until the owner adds the keys; tested against a local stand-in | tracing module, settings | small |

Each increment: offline tests (including one per failure path it covers), full suite, docs,
records, its own commit. After 2b the existing failure tests start checking names and first
causes; after 2d one trace covers a whole reply.

## 6. Working alongside Moustafa

Moustafa's session currently reserves `coordination/investigation/`, `coordination/tools.py` and
the report-writer prompt (M149, open). So:

- **2a–2c** touch none of those files and can start now.
- **2e** waits until M149 closes, or is done together.
- **2d** touches the service and front door, where Moustafa did the reliability work; it can be
  his, or mine with a reservation.

## 7. Choices to settle

Owner, 2026-11-20: "for now i accept the first 2 choices, the third we discuss while working".
Choices 1 and 2 are accepted; the split with Moustafa is open.

1. **Keep all spans on our own server too** (local SQLite store), not only in Langfuse, so the
   dashboard, scorecard and weekly report never depend on an outside service. (Recommended.)
2. **Small database change** in 2d: deadlines, jobs and outgoing messages save the trace that
   created them, so later work links back. (Recommended; needed for "pinpoint the source".)
3. **Split with Moustafa:** I do 2a, 2b, 2c and 2e (after M149); Moustafa does 2d and 2g, since
   they sit in the service and reliability code he built. (Recommended; or I do all of it in
   order, reserving each file set first.)
