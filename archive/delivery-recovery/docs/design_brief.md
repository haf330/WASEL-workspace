# Delivery recovery: design defense brief

**Status:** Agreed design baseline, confirmed with the project owner. This is a proposed system, not a deployed product or a measured result. See the [functional model](functional_model.md), [agent design](agent_design.md), and [evaluation plan](evaluation_plan.md) for detail.

## What is the system for?

One central dispatcher team manages a Lebanon-wide courier operation. The reference project setting uses one depot, about 40 active drivers, a few hundred deliveries per day, and up to two simultaneous route-recovery incidents. These are design assumptions, not measured facts about a real courier. The operations room holds drivers, orders, routes, delivery status, and incidents; the agent's main job begins when a route is interrupted.

The goal is to account for every affected order and its parcels. All parcels in an order travel and are delivered together. A recovery incident ends when each order is delivered, formally rescheduled, or physically returned, with no unresolved custody dispute. A rescheduled order stays active in the delivery system.

## Why use an agent?

Recovery involves incomplete multilingual reports, targeted questions, provisional conversations with several drivers, refusals, changing constraints, and repeated replanning. The agent chooses which information to gather, whom to approach, how to revise a plan, and when to escalate. It constructs plans from tool-provided facts. A deterministic validator rejects plans that violate hard rules. A dispatcher approves changed assignments, reschedules, and returns. This gives the agent adaptive work without granting it authority over custody or commitments.

The first implementation uses one incident agent. More agents would add coordination cost and require evaluation evidence of a benefit.

## Who can change what?

| Actor | Allowed responsibility |
|---|---|
| Incident agent | Investigate, ask drivers for facts, send provisional offers, construct and revise plans, send a verified factual disruption notice, and escalate. |
| Validated software tools | Read operational records, calculate route and capacity facts, enforce order integrity, reserve driver capacity, validate plans, apply approved state transitions, and record events. |
| Dispatcher | Approve an exact plan version, reschedule or return decisions, and take over or resume an incident. |
| Drivers | Accept one provisional offer at a time; physically exchange a transfer batch; the receiver records parcel IDs and the original driver confirms them. |

The agent has narrow typed tools, not general database write or unrestricted network access. Its input messages are untrusted data; a driver's text cannot authorize delivery or custody changes. Unregistered or mismatched senders receive no reply and cannot open an incident. Voice notes with uncertain critical facts trigger a clarification question.

## How is the workflow controlled?

The agent runs when meaningful events arrive, such as a report, driver reply, dispatcher decision, or offer deadline. Durable incident state and an event timeline preserve progress between invocations. Explicit stages prevent skipping approval and handoff confirmation. Duplicate events and action retries are idempotent.

Each driver can have only one active provisional acceptance. It creates an atomic capacity hold that expires after ten minutes by default; only the driver can renew it. Dispatcher approval rechecks the exact plan version and all hard constraints in one transaction. An approved assignment persists until a later approved change.

At a physical handoff, the receiving and original drivers meet. The receiver takes a complete batch of one or more whole orders and records every parcel ID; the original driver confirms the record. Only then does the batch's recorded custody change. Different receiving drivers may take separate batches. An incomplete batch has no confirmed custody transition and goes to the dispatcher.

The dispatcher can pause the agent for manual takeover. Model or tool failure gets bounded retries, then manual takeover with the incident timeline intact. Candidate searches are bounded by time and offer rounds; the agent escalates with attempted options rather than looping indefinitely.

## What if routing information is wrong?

Route estimates are evidence, not guarantees. [Google documents mapping coverage in Lebanon](https://developers.google.com/maps/coverage), but the project has not measured ETA accuracy for its stops or handoffs. A driver may challenge a proposed handoff time; the agent then treats that as a constraint and replans. If travel evidence remains weak, it labels arrival and deadline feasibility unverified and leaves the judgment to the dispatcher. It never makes a new customer time promise from an unverified estimate.

## How will we test the claim?

The demo uses a real model and tool calls with synthetic fleet, order, and message data. Held-out incidents will test refusals, missing facts, simultaneous incidents, lateness, tool failures, duplicates, and malicious messages. Compare against nearest-driver and capacity-aware greedy baselines on recovery completion, missed commitments, time, cost, and hard-rule violations. Incident traces record model/tool actions, latency, retries, failures, and cost with restricted message access and redacted exports.

## Claims that still need evidence

- No local map ETA accuracy study or provider choice has been completed.
- The assumed fleet size, delivery volume, and central-team workload have not been validated with a courier operator.
- The evaluation corpus, thresholds, model/tool cost, and comparative results do not exist yet.
- Exact operating hours, tool schemas, implementation stack, and integration choices remain open.
