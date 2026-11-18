# Talabetak scale assessment — 18 November 2026

Judgment: 8/10 for the modular single-service direction as a basis for growth;
current full-volume capacity is unproven and constrained by serial model work.
These are design judgments, not benchmark scores. No architecture revision accepted.

## Checked facts

Inspected application `fcd1785`; fetched `60db56a` and checked that the relevant
runtime/storage files have no differences between those refs. Workspace base `e69d567`.
The application fast-forward command was still waiting during this assessment;
no claim of a completed fresh application checkout or live capacity verification.

- `wasel_runtime/front_door.py`: `FrontDoorRuntime` uses one `threading.RLock`.
  Ordinary receive, burst processing, staff actions, result reporting and draft ticks
  acquire it. Holding text can save incoming messages without that lock; this does
  not make model turns run concurrently.
- `wasel_runtime/service.py`: `coordinate_once` takes the same runtime lock around
  merchant polling, clock checks and due coordination work, including awaited work.
- `wasel_core/conversation/front_door.py`: `run_bursts` flushes ready people sequentially.
  `coordination/agent.py`: coordinator has its own shared async lock and processes due
  work sequentially. Replacing just the HTTP entry lock is not a complete solution.
- Background submission has cross-process per-job locking; not every component lacks
  ownership protection. That does not establish safe replication of the whole service.
- Docker Compose uses one app with local persistent SQLite storage. Separate core,
  runtime, ports and adapters make targeted changes possible; modularity itself
  is not proof of concurrent execution, recovery or production capacity.

## Workload illustration

The recorded volume inference is 1,100–1,600 orders/day, 190–270 first-delay cases/day;
350–500 remains an uncertain broader scenario based on an older late clock. Actual
peak arrivals, chat turns/order, repeat cases and open-case lifetime need confirmation.

Latest S4 recorded 17 model calls and about 187 seconds of model time for its tested
path. If that path remains serialized, 190 cases use 9.87 hours, 270 use 14.03 hours,
and 500 use 25.97 hours of model waiting alone. This excludes intake, API/database work
and later case follow-ups. It is arithmetic on one test, not a measured throughput
limit or a representative mean. It demonstrates why daily volume cannot be used as
proof that the current scheduler is sufficient.

## Proposed work before full-volume acceptance

1. Extend existing saved inbound work and jobs into bounded concurrent processing.
   Preserve ordering for the same person, and coordinate case changes, messages and
   shared contacts. Let unrelated people/cases progress without one global model-wait lock.
   Check shared mutable state and model/provider clients; do not simply remove locks.
2. Keep durable ownership/claims and duplicate-action checks for each relevant work
   type; verify restarts and retries. Do not add Uvicorn workers or app replicas blindly:
   process-local locks do not coordinate independent workers and each host starts timers.
3. Measure API/provider quotas, concurrency limits, pending age, model latency, database
   lock waits and the oldest delayed job. Bound retries and apply backpressure when
   downstream services cannot accept more work.
4. Keep SQLite if measured contention and single-host recovery remain acceptable.
   Evaluate PostgreSQL when concurrent writers or multiple hosts require it. A database
   change alone does not remove serialized model work. SQLite supports one writer at
   a time, often sufficient for short transactions: [SQLite guidance](https://www.sqlite.org/whentouse.html).
5. Agree a peak workload and reply-time target; test simultaneous people/cases, bursts,
   slow providers, duplicate events, backlog recovery and process failure. Offline delay
   simulations can test scheduling; representative real calls are still required to
   verify actual provider latency, quotas and reasoning at the intended concurrency.

One application and an initial single server remain plausible. Microservices and
Kubernetes are not established requirements. The current design needs concurrency
and capacity evidence, not a promised server size or a full business-logic rewrite.
[FastAPI deployment guidance](https://fastapi.tiangolo.com/deployment/concepts/) describes
process workers; it does not make WASEL's shared state safe to replicate automatically.

No tests, paid calls, product changes, deployment or new acceptance claim in this review.
