# Observability snapshot — 2026-11-16

**Status: deferred by the owner.** Source: “keep those somewhere we will work on later
when we have a clearer picture” (2026-11-16). Preserve this inventory for a later discussion;
it is not an approved design, implementation plan, vendor choice or new active task.

Baseline: application `a83a3b4`, workspace `4d0fdf4`. This snapshot reflects code and
product documentation reviewed locally. It does not establish production capability or
inspect any external deployment. Recheck the inventory against current code when returning.

## Assessment

We have useful observability building blocks, but they are not yet one complete package.
The main gaps are connecting records across the whole operation, consistent measurements,
and automatic detection of problems. The earlier **4/10 production-readiness assessment**
is a qualitative judgment, not a benchmark or percentage complete.

The intended question is: what happened to an order, why, how long did each step take,
what did it cost, and does someone need to act?

## What exists

| Element | Current evidence | Limits |
| --- | --- | --- |
| Business audit metadata | Actor, action, subject, outcome and timestamp in [AuditEntry](../WASEL/src/wasel_core/domain/memory.py); writes accompany relevant storage operations. | This does not establish a complete retained field-value change history or authenticated actor identity. |
| Submission evidence | Original request, translated parameters, attempt events and durable execution records in [submission storage](../WASEL/src/wasel_core/memory/submissions.py). | Synthetic integration; real company correlation and retry guarantees remain unverified. |
| Coordination activity | Persistent per-case trace records in [coordination storage](../WASEL/src/wasel_core/memory/coordination.py), plus wake diagnostics with case/evaluation identifiers, outcomes, attempts and timing. | Case-level evidence is not a shared trace across all workflows and external systems. |
| Geographic diagnostics | JSONL records with evaluation IDs, prompt/config versions, endpoint, limits, timing, failures, request counts and reported usage; see [geographic diagnostics](../WASEL/docs/geography.md). | Detailed inspection traces are optional and transient; [routing documentation](../WASEL/docs/routing-intake.md) says earlier traces cannot be reconstructed after restart. |
| Model cost and token records | [IntakeUsage](../WASEL/src/wasel_runtime/intake_turn.py) records model/provider, attempt status, reported cost and token counts. Other model paths have their own diagnostic events and shared reservation mechanism. | Reservations are conservative bounds, not bills. Unknown costs stay unknown. The intake attempts table has no timestamp, duration, order ID or conversation ID. |
| Workflow state and failures | [Confirmed-order jobs](../WASEL/src/wasel_runtime/confirmed_orders.py) retain job phases/errors; saved orders and drafts retain state. [FrontDoorRuntime](../WASEL/src/wasel_runtime/front_door.py) retains a timer exception and stops its timer on failure. | Retained state supports inspection; it does not provide automatic monitoring or notification. |
| Development quality evidence | Offline tests, focused live probes, exact conversation records and regression sets are stored separately in the workspace. | Development evaluation is not continuous measurement of model quality during operation. |

## Gaps to retain for later

- **Connected operations:** a consistent way to link incoming messages, conversations,
  orders/cases, model calls, tool calls, background jobs, submissions and outgoing messages.
  Existing business IDs are useful, but there is no shared end-to-end trace context.
- **Consistent records:** event names, timestamps, durations, outcomes, failure codes,
  attempt relationships and relevant model/prompt/configuration versions across components.
- **Runtime metrics and alerts:** no shared metrics/export pipeline or operational alerting
  configuration was found in the reviewed app. Stuck work, stopped timers, errors, latency,
  usage and cost need operational visibility. The implementation-progress dashboard tracks
  development work; it does not monitor a running service.
- **Agent-quality visibility:** wrong attachments, unnecessary questions, repeated repairs,
  unsupported claims and disclosures need a way to be detected or reviewed in operation.
  Successful API calls alone do not establish good agent behavior.
- **Privacy and recording policy:** geography diagnostics exclude raw addresses, prompts and
  provider bodies. [Pickup diagnostics](../WASEL/src/wasel_core/pickup/conversation.py) include
  `merchant_message`. Recording scope, redaction, access and retention are not yet consistent
  across the whole system. Do not infer permission to collect everything from this note.
- **Collection and investigation:** local SQLite/JSONL records and inspection views need a
  reliable, searchable and correlated operational view. Collection failure itself also needs
  visibility. Some diagnostic write failures are deliberately swallowed so business actions
  are not changed by a logging failure.

## Reference concepts, not selected tools

OpenTelemetry documents complementary [signals](https://opentelemetry.io/docs/concepts/signals/)
and [context propagation](https://opentelemetry.io/docs/concepts/context-propagation/).
These explain the difference between recording isolated events and connecting an operation.
No OpenTelemetry adoption, backend, dashboard product, alert threshold, recording policy or
implementation sequence was chosen in this discussion.

When revisited, the existing records should be assessed for reuse before replacing them.
The owner will decide when to resume the discussion. No application behavior changed as part
of saving this snapshot.
