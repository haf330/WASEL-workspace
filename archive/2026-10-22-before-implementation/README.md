# WASEL

**Warehouse And Shipment Execution Layer**

**Adopted project direction - 2 October 2026.** One operations agent maintains a small delivery company's work in Lebanon. It investigates problems, coordinates feasible actions, checks evidence and continues across replies and days. This repository contains the design, research and evaluation plan; a working runtime and measured results remain to be built.

## The machine we are building

The standing goal is to keep every collection job and delivery order accounted for, with a supported status and an executable next action until verified completion or an owned unresolved exception.

The physical operation is sender → collection driver → company warehouse → delivery driver → recipient. One collection job can bring goods for several customers. Warehouse sorting links those goods to separate delivery orders, which can leave on different routes, with different drivers and on different days. A box is not necessarily an order. Scheduled overnight holding is normal.

Arrival at the warehouse, an applied plan or a reschedule does not complete a recipient's delivery. Each child's goods and remaining obligations stay tracked. See [warehouse operations](docs/warehouse_operations.md).

## Architecture

| Component | Responsibility |
|---|---|
| Operations agent | Choose investigations, questions, tools, arrangements, evidence requests, waits and escalation. Progress, coordination and evidence are duties of this one role. |
| Durable controller | Accept events, preserve records, schedule follow-ups, load the current case, manage concurrent runs and wake the agent. |
| Validated tools | Read permitted data, send messages, apply policy-compliant changes atomically and establish milestones only from the required evidence. |
| Short-term memory | Bounded working context for the current case: objective, hypotheses, uncertainties, recent findings and next action. |
| Long-term memory | Persistent operational records, original messages and evidence, case history and source-linked summaries retrieved when relevant. |
| Dispatcher | Own exceptions that the agent cannot resolve or that exceed the operating policy. |

The same agent design can run on several cases concurrently, with separate working contexts. A single case has one active decision owner; changes affecting shared routes or drivers receive application-level consistency checks. There is no specialist router or required Jev integration.

## Autonomous action and escalation

The agent can change assignments and schedules within an explicit **Operating policy** through `execute_change_plan`. Application code checks participant authority, commitments, readiness, quantities, driver workload, required agreement and current record versions before applying the entire change. Routine work has no human approval queue.

When facts are missing, the agent can ask, wait or try another supported approach. When it cannot find a supported permitted action, reaches its investigation limit or encounters an outside-policy decision, it escalates with evidence and a next decision. Escalation leaves the case open and requires an accountable human owner. Autonomous writes on the escalated work pause until explicit handback.

Warehouse staff, drivers and recipients still supply physical confirmations. These establish what actually happened; a successful plan change cannot manufacture receipt, loading or delivery.

## A concrete example

A driver arrives for five warehouse orders. Three are ready, two are delayed and one recipient closes soon. The agent asks the warehouse about the delay while checking receiving windows and driver availability. It can investigate upstream collection, wait for a useful reply, or arrange departure with the three ready orders and later work for the other two.

Once a plan satisfies the operating policy and current constraints, it applies it without dispatcher signoff, sends the relevant instructions and follows actual loading and delivery confirmations. Every order left behind retains an owner and next action. Unresolved or outside-policy work escalates.

The next step depends on tool results and new evidence, rather than a prewritten scenario transcript. Routine arithmetic, due-date scans and known event handling remain ordinary code.

## Memory and first implementation

The first implementation uses one warehouse, 10–20 synthetic delivery orders, collection batches, preconfigured routes, a contact/availability register and a simulated inbox/outbox. A real tool-capable model selects actions against that environment. Short-term working context is rebuilt from long-term records at each wakeup; relevant originals are retrieved as needed. Memory retains sources and timestamps, and stale summaries cannot override current records. See [memory design](docs/memory_design.md).

Use relational records and structured or text search first. Live WhatsApp, voice, GPS, commercial warehouse integrations, a vector database and advanced route optimization require a concrete need before being added.

Compare the operations agent with a competent fixed workflow using the same data, tools, autonomy and budgets. The question is whether adaptive investigation improves supported outcomes or reduces human work enough to justify its cost. Extra agents are outside the current implementation scope.

## Project documents

- [Functional model and scope](docs/functional_model.md)
- [Warehouse operation and both transport legs](docs/warehouse_operations.md)
- [Domain vocabulary](CONTEXT.md)
- [Operations agent and tool boundaries](docs/agent_design.md)
- [Short-term and long-term memory](docs/memory_design.md)
- [Adopted architecture decision](docs/adr/0005-one-operations-agent-memory-and-autonomous-actions.md)
- [System architecture](docs/system_diagram_discussion.md)
- [Workflow maps](docs/workflow_maps.md)
- [Demo scenarios](docs/demo_scenarios.md)
- [Technology proposal](docs/tech_stack_proposal.md)
- [Evaluation plan](docs/evaluation_plan.md)
- [Design defense brief](docs/design_brief.md)
- [A1 poster draft](output/pdf/wasel_a1_draft.pdf)
- [Poster outline](docs/poster_outline.md)
- [Established-product research](docs/research/established_systems.md)
- [Reserved wholesale and apartment alternatives](docs/alternatives/README.md)

## Preserved history

[HappyRobot's WWEX deployment](https://www.happyrobot.ai/customer-story/wwex) is the established logistics reference; its reported deployment does not prove WASEL's performance or require the same architecture. Research attribution stays in project notes and is omitted from the poster.

The [delivery-recovery archive](archive/delivery-recovery/ARCHIVE.md) contains the prior working design, decisions, A0 poster and builder. Earlier [organizational-agent-network](archive/organizational-agent-network/README.md) and [NORA](archive/nora/README.md) proposals remain available. Archived designs are historical, not active specifications.

The [course PDF](./https:lms.aub.edu.lb:pluginfile.php:3642359:mod_resource:content:4:503N_798S.pdf) remains a shared input.
