# Technology stack proposal for delivery recovery

**Status:** Provisional recommendation for discussion, 1 October 2026. This does not replace the agreed [functional model](functional_model.md) or [agent design](agent_design.md). The first build should test these choices before they become ADRs. The agent runtime is deliberately open pending an orchestration spike.

## Recommendation in one view

| Concern | First implementation | Reason |
|---|---|---|
| Dispatcher and driver interfaces | React, TypeScript, Vite | One browser application can show the operations room, simulated messaging, and driver handoff screens without adding server-rendering requirements. |
| API and domain logic | Python, FastAPI, Pydantic | Typed request and tool contracts in the same language as the agent and evaluation code. |
| Durable data | PostgreSQL, SQLAlchemy, Alembic | Transactional holds, exact plan-version approval, custody updates, and an auditable event timeline. |
| Incident agent | One agent with narrow function tools; compare OpenAI Agents SDK with a LangGraph workflow in a short spike | The runtime should be chosen by how well it handles delayed replies, parallel offers, approval, crash recovery, and replanning. |
| Initial model candidates | GPT-6.1 Sol as the quality reference; GPT-6 Luna as a lower-cost candidate | Choose the final model and reasoning setting from held-out Arabic, English, Arabizi, refusal, and replanning cases, with cost and latency measured. Pin the chosen model version for experiments. |
| Background work | A PostgreSQL-backed inbox, outbox, and deadline worker | At the reference scale of two concurrent incidents, one database can drive retries and deadlines while keeping actions tied to durable state. |
| Routing | A `RouteEstimator` interface; recorded estimates first, Google Routes API as a live candidate | Replayable demonstrations and evaluation come first. Live estimates must be checked for local accuracy before they support delivery promises. |
| Messaging and voice | In-app simulator first; optional WhatsApp adapter; speech-to-text adapter for voice notes | The simulator makes failures and held-out scenarios repeatable. Channel integrations can use the same validated event contract. |
| Local run and evaluation | Docker Compose, pytest, scenario fixtures, trace/cost export | Another team member should be able to run the demo and reproduce evaluation results. |

This is a small modular monolith: one API codebase, one worker process using the same domain code, one frontend, and one database. Modules still have explicit boundaries. There is no need to deploy separate microservices for the proposed workload.

## Where the agent runs

1. An authenticated driver report, reply, dispatcher decision, or deadline enters an **inbox** with a unique event ID. The API records it before acknowledging it.
2. A worker claims the event, loads the current incident stage, manifest, active offers, relevant timeline, and versioned plan. It starts or resumes bounded incident reasoning with a fresh, compact snapshot.
3. The agent may call tools such as `read_manifest`, `find_candidates`, `estimate_handoff`, `ask_driver`, `send_provisional_offer`, `submit_recovery_plan`, and `escalate`. Tool handlers check incident stage, actor identity, parameters, and idempotency keys. The model has no SQL or generic HTTP tool.
4. The agent pauses when it needs a driver, dispatcher, or deadline. The incident and pending action remain in PostgreSQL. A later event resumes reasoning; model conversation history or a graph checkpoint is useful execution context, not authoritative delivery state.
5. Dispatcher approval is an API/domain command against an **exact plan version**. The transaction rechecks the holds and hard constraints. A driver handoff is another command requiring the receiver's parcel record and original driver's confirmation. Neither command is delegated to the model.

The Agents SDK has session and human-approval features, but these do not replace the incident record. LangGraph has persistent checkpoints and interrupts that may fit this long-running workflow. Neither replaces domain approval: the dispatcher approves an exact recovery-plan version, not an opaque paused model tool call.

## The technical depth to prove

The easy version is a scripted breakdown where the model selects a driver from three prepared choices. That would not establish a meaningful agent contribution. The intended challenge is **online recovery under partial information**: the agent must decide which missing fact is worth asking for, which offers to send within a deadline, how to allocate whole orders across consenting drivers, and when to revise or escalate as new facts arrive. It must do this without violating the application's hard rules.

The evaluation should expose cases where a nearest-driver or capacity-aware greedy policy makes a plausible but poor choice: a candidate refuses, a route commitment becomes late, a handoff ETA is challenged, location data is stale, or two incidents compete for the same driver. Compare all approaches on fixed held-out scenarios and repeated agent runs. Record successful recovery, lateness, time to approval, number of driver messages, escalation rate, hard-rule violations, tokens, and cost. An ablation without clarification or replanning would show whether those agent behaviors actually contribute. If the agent does not improve outcomes enough to justify its cost and latency, report that result rather than claiming an advantage.

This depth comes from the decisions and evidence, not from the number of agents or libraries in the dependency list.

## Agent runtime decision spike

Build the same small incident slice with two orchestration options before committing:

| Option | What it owns | Test in the spike |
|---|---|---|
| Agents SDK plus application event worker | Short tool-use runs; the application explicitly tracks incident stages and wakes the agent on events | Can a driver refusal and later approval resume cleanly after a process restart, with no duplicate offer? |
| LangGraph with a PostgreSQL checkpointer | The incident execution graph, pauses, branches, and checkpointed reasoning; the domain database still owns offers, plans, assignments, and custody | Do interrupts and parallel offer branches simplify delayed replies and recovery after a process restart without duplicating business state? |

Use the option that makes the refusal, split, approval, and handoff path clearer and easier to test. LangGraph is a plausible fit because its documented checkpoints and interrupts support resuming after external input; it is not a substitute for idempotent side effects or transactional delivery rules. LangChain can provide model/tool integrations if LangGraph is chosen, but it need not be added as a separate architectural layer just to use its name.

### Domain rules to implement in code

- An order's parcels move together; each transfer batch contains complete orders.
- A driver has at most one active provisional acceptance. Acceptance creates a time-limited capacity hold; approval converts it to an assignment.
- Approval checks the submitted plan version, current capacity, and all affected orders atomically. A stale plan cannot partially apply.
- Recorded custody changes only after the full batch of parcel IDs is recorded by the receiver and confirmed by the original driver.
- A customer ETA requires an approved plan and a sufficiently supported estimate. An unverified ETA is shown to the dispatcher as uncertain.
- Duplicate webhooks, worker retries, and repeated model tool calls must return the prior effect. Outbound messages are written to an outbox before delivery and use provider idempotency where available.

PostgreSQL row locking and unique constraints can support the concurrent hold and approval operations. `SKIP LOCKED` is suitable for workers claiming queue-like rows; it is not the rule for deciding whether a driver is available.

## Data and interface contracts to define first

Core tables: `orders`, `parcels`, `drivers`, `routes`, `route_stops`, `incidents`, `incident_events`, `offers`, `capacity_holds`, `recovery_plans`, `transfer_batches`, `handoff_confirmations`, `inbox_events`, `outbox_messages`, and `deadlines`. Keep the current custodian and assignment explicit, with an immutable timeline of changes.

The first API/tool schemas should cover: incident report; parsed critical facts with confidence and original text; candidate shortlist with location age, capacity, and route impact; versioned recovery plan with order allocations, transfer batches, feasibility evidence, and warnings; structured validation errors; driver acceptance/constraint/refusal; dispatcher approval/rejection; and handoff confirmation. An uncertain critical transcription should produce a clarification request.

## What to defer

- **Temporal:** Its durable orchestration features are useful if the incident workflow grows beyond the needs demonstrated in the runtime spike. Avoid maintaining two independent incident state machines whichever runtime is chosen.
- **Vector database or long-term agent memory:** The initial agent needs current operational records and its own incident timeline. Driver judgments from earlier chats are outside the agreed scope.
- **Optimization as the plan author:** Keep the calculated shortlist and deterministic validator, then let the agent build and revise the plan as required by [ADR 0002](adr/0002-agent-builds-validated-recovery-plans.md). A greedy algorithm is an evaluation baseline.
- **Live WhatsApp and maps as demo dependencies:** Add adapters after the synthetic end-to-end workflow works. Twilio's WhatsApp Sandbox is for testing and has recipient and template limitations; the Google route matrix supplies estimates, not proof of local ETA accuracy.

## Build order

1. **Runtime spike and vertical slice:** test the two orchestration options on refusal, delayed reply, approval, and restart; then build synthetic manifest and routes, typed events, one incident agent, candidate facts, a validated plan, dispatcher approval screen, handoff screen, and final outcome.
2. **Reliability:** transactional holds, exact-version approval, inbox/outbox idempotency, deadlines, manual takeover, and a failure matrix. Test duplicate events, simultaneous incidents, stale plans, incomplete handoffs, and tool failures.
3. **Evaluation:** held-out scenario fixtures, nearest-driver and capacity-aware greedy baselines, repeated model runs, trace export, latency/token/cost tracking, and failure analysis.
4. **Adapters:** speech transcription and a messaging adapter; optionally live routing after measuring its error on representative Lebanese routes. Preserve recorded responses for replay.

## Decisions to validate early

1. Can the team work comfortably in Python plus TypeScript? If a single-language TypeScript stack materially improves delivery speed, revisit the API/runtime choice while preserving the domain boundaries.
2. What is the model/API budget per incident and acceptable time to an approved plan? These set the agent's turn, candidate, and offer-round limits.
3. What are the first representative Lebanese locations and deadlines for checking the route estimator? This determines whether live ETA evidence is credible enough for customer updates.
4. Will the live demo use only simulated messages, or must a real WhatsApp/voice integration be demonstrated? The adapter can be built after the core workflow either way.

## Documentation checked for this proposal

- [OpenAI Agents SDK overview and SDK/Responses comparison](https://openai.github.io/openai-agents-python/)
- [OpenAI Agents SDK running agents and durable orchestration options](https://openai.github.io/openai-agents-python/running_agents/)
- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [OpenAI model selection](https://developers.openai.com/api/docs/guides/model-selection) and [structured function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [PostgreSQL locking and `SKIP LOCKED`](https://www.postgresql.org/docs/current/sql-select.html)
- [Google Routes API](https://developers.google.com/maps/documentation/routes) and [route matrix behavior](https://developers.google.com/maps/documentation/routes/compute_route_matrix)
- [OpenAI file transcription](https://developers.openai.com/api/docs/guides/speech-to-text)
- [Twilio WhatsApp Sandbox limitations](https://www.twilio.com/docs/whatsapp/sandbox)
