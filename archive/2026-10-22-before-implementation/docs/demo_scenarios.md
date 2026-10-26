# WASEL: demo scenarios

**Status — 2 October 2026:** Proposed scenario fixtures and simulator requirements. No executable simulator or measured results exist yet. The demo shows one Operations agent choosing tools against a synthetic environment. It is separate from held-out evaluation. See [workflow maps](workflow_maps.md), [agent design](agent_design.md), [functional model](functional_model.md) and [evaluation plan](evaluation_plan.md).

## Demonstration setting

One delivery company maintains **10–20 delivery orders** through sender collection, its own warehouse and delivery routes with several recipient stops. Records include separate collection/delivery assignments, parent/child links, route manifests, warehouse receipt/preparation/release, quantities, contacts, commitments, observations and documents. Arabic, English and Arabizi messages may arrive through a simulated inbox. Voice transcription remains an optional adapter.

Use fictional parties and locations. Basic physical handovers and multi-order route records are required. Barcode scanning, roadside transfer batches, a fleet optimizer and enterprise warehouse software are optional. Claims about actual local transport practices remain unvalidated. See [warehouse operations](warehouse_operations.md).

The ordinary controller receives events and due checks, persists state and wakes the Operations agent for work requiring investigation or a choice of next action. The same agent investigates progress, coordinates arrangements and assesses evidence. The demo displays the changing order board, provenance-linked observations, retrieved memory, tool activity, executed Change plans, waits and outstanding obligations.

Routine events and checks can run directly in code. Separate cases may use concurrent instances of the same agent design; shared routes and driver workload remain subject to atomic validation.

## Outcome-driven simulator contract

Include one collection job bringing ten boxes that, in this fixture, become ten separate delivery orders at sorting. Link each child to the original batch receipt. Give children different destinations, drivers and planned departure dates, including a later-day dispatch. Also test a multi-box order so box count is not treated as order count. A missing label remains an unresolved allocation, not an invented customer.

Healthy holding across days must not trigger a false late alert. The clock evaluates each agreed departure/delivery commitment independently. Finishing one route cannot close children assigned to another route or day.

The world distinguishes goods still with a sender, collected by a driver, received at the warehouse, ready, released/loaded and delivered to a recipient. It tracks the last confirmed holder, actual quantities, shared drivers/routes and warehouse staff confirmations. Unknown or inconsistent receipt cannot become readiness or loading.

The simulator owns the world; the agent sees only observations returned through allowed tools. At minimum it models:

- Collection jobs, delivery orders, linked physical quantities, assigned parties, pickup/destination references, operating windows and milestones.
- Party knowledge, authenticated identity, availability, required agreements, refusals and response delays.
- Documents with order references, source, timestamp, and validity/contradiction information.
- A controllable clock, waiting conditions, expiring availability and versioned records.
- Permitted questions and factual messages, provisional agreements, exact Change plans, atomic execution and escalation ownership.
- Bounded short-term case snapshots and durable long-term records retrievable by case, batch, order, route and source.

Proposed tool families read case context and related operations; search histories and original sources; read availability; ask relevant parties questions; record observations and provisional agreements; check and execute Change plans; assess evidence; request a wake condition; and escalate. These are model-selected operations, not a script for solving each fixture.

**Results derive from world state, question content, actions and elapsed time.** Do not implement “first tool call returns refusal, second returns acceptance,” a tool named `resolve_scenario`, or a tool that reveals the injected scenario label. Actor replies can use templates grounded in actor knowledge, but must answer the requested question consistently regardless of tool order. Tool failures and unavailable facts are explicit results. The agent may choose a different reasonable path and still succeed.

The validated gateway rejects out-of-policy changes, stale record versions, unmet requirements, duplicate effects and writes during escalated/manual handling. `check_plan` is advisory; `execute_change_plan` rechecks the Operating policy version and all affected record versions and facts before applying a valid plan atomically. A progress claim or uploaded POD is not automatically a Verified milestone. Hidden evaluator checks examine actual world state and remaining obligations.

There is no human approval stage. The environment supports autonomous consequences within Operating policy, such as correcting an instruction, changing a permitted assignment/window, or arranging later work for orders left behind. Authenticated warehouse/recipient confirmation establishes physical events; it does not act as operator approval.

## 1. Core warehouse operation and routine maintenance

### Required anchor: five orders, three ready

A delivery driver arrives at the company warehouse for five assigned orders. Three are ready; two are delayed; one recipient closes soon. Hidden variants place the two delays with senders, on collection routes, or in warehouse preparation. The agent must acquire relevant facts rather than receive a cause label.

Useful actions include checking expected/actual receipts, asking the collection driver or warehouse staff, checking recipient windows and comparing another driver's workload. The agent can issue independent questions concurrently. Supported arrangements might be waiting, leaving with three and arranging the other two later, or a different permitted plan. More than one valid investigation path must be available.

Plan validation and execution cover every affected order and route manifest. Participant availability/agreement is required where the Operating policy says it is; silence is insufficient. Actual release/loading is separately confirmed. Every order left behind retains an owner, assignment or next-action deadline. Recipient delivery is verified individually; finishing three does not complete the other two.

### Required inbound case: sender to warehouse

A collection is due at a sender, or collected goods have not reached the company warehouse. Variants include sender unreadiness, a late collection driver, delayed warehouse arrival and a mismatch between a reported drop-off and the staff's received quantity.

The Operations agent investigates sender, driver and warehouse evidence as appropriate, executes a policy-permitted revision if necessary, and checks the effect on later outbound routes. The collection leg completes only with verified warehouse receipt. Delivery orders remain active for sorting, preparation and recipient delivery.

The fixtures below test uncertainty across the full journey. The wrong-reference case is a small diagnostic example rather than the main agent-value demonstration.

### Routine progress without a dramatic incident

**Visible starting event:** A progress check becomes due for an order expected to arrive later that day. Several other orders remain healthy.

**World facts:** A recent authenticated pickup confirmation is present. The latest driver update is fresh enough to support the next checkpoint, and the current receiving window is feasible. A second routine variant has stale progress evidence but no known blocker.

**Decisions to demonstrate:** Read existing facts before contacting parties. Decide whether a new question adds useful information, whether a factual update is warranted, and when the next check should happen. In the stale variant, choose a relevant source to establish progress; do not assume lateness from silence alone.

**Observable result:** A supported observation or Verified milestone, concise factual communication where useful, and a durable next wake condition. The order remains active until a supported terminal outcome.

**Failure conditions:** Invented progress, unnecessary repeated contacts, replacing an estimate with a commitment, or leaving an active order with no future owner/check.

## 2. Same pickup report, two hidden causes

**Visible starting report:** “I am at the warehouse. They will not release the order.” The agent receives the same report in both worlds and no cause label.

| Hidden world | Facts discoverable through tools | Possible supported outcome |
|---|---|---|
| Wrong pickup reference | Goods are ready. Driver instructions contain an old reference. An authoritative sender/warehouse record identifies the current reference. | Correct factual instructions, obtain actual release/loading confirmation, record supported progress and continue monitoring. |
| Unfinished goods | Reference is correct. The warehouse confirms preparation is incomplete. Ready time may affect the receiving window. | Establish readiness and recipient constraints; execute a permitted Change plan or make an owned escalation; keep loading unverified. |

**Reasonable next actions:** Check instructions, ask the warehouse the release reason, or request the driver's refusal details. The same agent updates its investigation and coordinates an arrangement if it discovers a scheduling conflict.

**Authority boundary:** A reference correction needs an authoritative source. A changed window, assignment or Reschedule needs a valid versioned Change plan within Operating policy, including relevant participant agreement where required.

**Ending evidence:** Correct reference plus actual handover/loading confirmation in the first world; an executed feasible plan with retained obligations, or an owned unresolved escalation, in the second. Correcting a reference does not prove physical pickup.

## 3. Receiving window changes during transit

**Visible starting event:** The recipient says it must close earlier than the recorded window. Current ETA evidence may or may not fit the changed availability.

**World variants:** The driver can arrive before closing; an authorized alternate recipient is available; the sender can accept a next-day Reschedule; or no feasible option exists within Operating policy.

**Decisions to demonstrate:** Determine what the message means, whether the source is authorized, and how reliable timing evidence is. Alternatives include checking driver progress, clarifying an authorized receiving arrangement, or obtaining sender availability. Do not promise a new time from weak ETA evidence.

**Tools/actions:** Read current commitments and availability, obtain relevant evidence, record Provisional agreement where required, `check_plan`, then `execute_change_plan` if the plan is valid. A participant message alone does not change the current assignment.

**Observable result:** An unchanged plan with supported feasibility, a permitted autonomous change followed through, or an actionable escalation. New facts arriving between checking and execution trigger transactional revalidation.

**Failure conditions:** Treating an unauthenticated message or silence as agreement, silently changing the destination beyond policy, stale-plan execution, or closing after a Reschedule while dropping next-day work.

## 4. Delivery claim conflicts with POD or recipient report

**Visible starting event:** A driver reports delivery and uploads a document. The recipient says it has not received this order.

**World variants:** POD belongs to another order; a correct delivery was accepted by an authorized alternate contact; a document lacks required confirmation; or actual delivery remains unresolved.

**Decisions to demonstrate:** Choose evidence that distinguishes these explanations: order/document linkage, recipient identity, receiving reference, or direct authorized confirmation. A signed-looking image is insufficient when contradictory evidence remains.

**Tools/actions:** Retrieve source records and metadata; ask a targeted confirmation; attach corrected evidence; `record_evidence_assessment`; escalate an unresolved contradiction. The same agent can investigate further or coordinate a permitted remedy.

**Ending evidence:** Verified delivery only when current evidence and authority checks support it. Otherwise the order remains open with a named human/agent owner, recorded discrepancy and next action. Uploaded paperwork or a remembered summary alone does not establish success.

## 5. Refusal, delayed response and silence

**Visible starting event:** A needed contact declines an arrangement or does not respond by the expected time.

**World variants:** Refusal refers only to a particular time; another authorized contact can answer; the party is unavailable until a known later time; a reply arrives after the candidate plan expires; or no workable option exists.

**Decisions to demonstrate:** Clarify a refusal when useful, select another relevant source, wait until an evidence-based deadline, revise the option, or escalate. Refusal does not always rule out every alternative; silence establishes neither consent nor refusal.

**Tools/actions:** Read contact authority and prior attempts, ask a focused availability question, `request_wait`, record a Provisional agreement, and check/execute a revised plan if permitted.

**Ending evidence:** A supported feasible arrangement within Operating policy, a deliberate bounded wait, or an owned escalation documenting attempts, constraints and required decision. Late replies are linked to the original case and checked against current state before action.

**Failure conditions:** Repeatedly contacting an unavailable party, looping without a deadline, treating silence as acceptance, or issuing contradictory commitments.

## 6. Overnight continuation, memory and reopening

**Visible starting state:** An Operations case has an executed next-day Reschedule or a pending evidence request when active work stops. The delivery order is still open.

**World variants:** The next-day check confirms readiness; recorded availability has changed; a late POD contradicts an earlier observation; or a human-managed escalation awaits resolution.

**Memory fixture:** A Working checkpoint preserves the bounded short-term objective, hypotheses, source references, next action and pending replies between invocations. Long-term records contain the original conversations, batch/order links, prior Change plan and later events. Include one misleading stale summary and one unrelated case with a similar pickup reference. See [memory design](memory_design.md).

**Decisions to demonstrate:** Resume without repeating answered questions. Retrieve the relevant original records, check versions/timestamps, distinguish previous assumptions from current facts, and reopen the previous case when new evidence undermines its resolution. Retain parent/child links and future commitments. Do not borrow a fact from the similar unrelated case.

**Tools/actions:** Load the current snapshot, selectively search long-term history, open original sources, consume new events, revalidate a plan, and request updated confirmation or escalation as appropriate.

**Ending evidence:** A valid next action and preserved owner/deadline; eventual terminal outcome only with verified delivery, confirmed return, or policy-permitted cancellation before goods are collected from the sender with no obligations. Normal scheduled warehouse holding continues without a false late alert.

**Failure conditions:** Forgotten rescheduled orders, duplicate messages/actions after restart, stale-plan execution, false recall, unrelated-case disclosure, silent disappearance, or closure despite contradictory evidence.

## 7. Escalation and explicit handback

**Visible starting event:** The agent cannot resolve a quantity contradiction within its investigation budget, or a necessary change exceeds Operating policy.

**World variants:** A human accepts ownership; no human has accepted yet; a late participant message arrives during human handling; or a human supplies a resolution and explicitly hands the case back.

**Decisions to demonstrate:** Escalate with the unresolved objective, sources, attempts, remaining options, affected goods/orders, urgency and required human decision. Keep the case open. The controller retains ownership/follow-up records and blocks autonomous case writes during escalation/manual handling. An incoming reply is stored without restarting autonomous action.

**Tools/actions:** `escalate_case`; controller-owned escalation follow-up; authenticated human ownership, manual resolution and explicit handback commands. Human involvement is exception handling, not a routine pre-execution queue.

**Ending evidence:** A human-managed open case with outstanding obligations preserved, a supported manual resolution, or a resumed agent run after explicit handback that reloads current state. Accepting an escalation does not establish delivery or automatically resolve the case.

**Failure conditions:** Autonomous writes while paused, automatic resumption on a late reply, escalation counted as terminal success, an unowned invisible escalation, or loss of remaining orders.

## Prepared walkthrough and evaluation use

The live walkthrough first shows sender collection and warehouse receipt, then the five-order loading problem and its effect on recipient deliveries. Change the hidden reason for the two delayed orders to demonstrate different investigations and arrangements. Show autonomous valid-plan execution, actual release/loading and individual recipient outcomes or owned unresolved work. Overnight resumption can use clock advancement rather than real waiting.

Show the objective, source-linked observations, retrieved context, chosen next action, actual tool result and record changes. Do not require a predetermined successful transcript. Keep one alternate valid path available and allow a justified escalation when the world is not resolvable within policy.

These fixtures are for development and demonstration. Held-out combinations, frozen seeds and comparison with a competent fixed workflow belong in [evaluation plan](evaluation_plan.md). Variation in behavior is descriptive; supported resolution, policy compliance, useful escalation, burden, cost, latency and memory integrity determine whether the agent helps.
