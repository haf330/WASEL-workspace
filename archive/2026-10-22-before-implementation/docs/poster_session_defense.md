# WASEL poster session preparation

Prepared 2 October 2026 for the 3 October poster session. Use `output/pdf/wasel_a1_with_problem_hooks.pdf`. This is an oral preparation guide; it does not change the adopted architecture or claim implementation results.

## The claim we are defending

**WASEL investigates delivery uncertainty, coordinates a supported next action, and keeps every affected order accounted for across replies and days.**

The research question is whether adaptive investigation and action selection improve supported outcomes or reduce human work enough to justify their cost, compared with a competent fixed workflow under equal information and authority.

Defend that testable hypothesis. We have a design and external problem evidence, not a working runtime, measured savings, or validated Lebanese demand.

## A roughly 90-second opening

> WASEL stands for Warehouse And Shipment Execution Layer. We propose it for a small delivery company in Lebanon, where dispatchers coordinate senders, warehouse staff, drivers and recipients.
>
> The problem is continuing follow-up: reconciling scattered updates, finding a feasible next action and making sure unfinished orders remain owned. The figures on the poster give external evidence of fragmentation, delivery-proof workload and difficulty adapting to disruptions. They are not Lebanese estimates or our results.
>
> Consider five orders assigned to a driver. Three are ready, two are delayed, and one recipient closes soon. The system must find where the delayed goods are, check receiving windows and decide whether to wait or depart with the ready orders while arranging later work for the other two.
>
> We propose one operations agent for that investigation. Ordinary code receives events and tracks deadlines. The agent chooses what to inspect or ask; validated tools enforce operating rules. Waiting ends the run, and a reply or deadline can resume it with refreshed records.
>
> Our first prototype uses one warehouse and 10–20 synthetic orders. We will test supported outcomes, retained obligations, escalation quality, workload, latency and cost against a capable fixed workflow. The agent must earn its place through that comparison.

## A roughly 30-second introduction

> WASEL is a proposed delivery-operations system for a small company in Lebanon. When messages and records conflict, one operations agent investigates, arranges a feasible next action through validated tools, and keeps every unfinished order owned. Our example is five orders with only three ready and a recipient closing soon. We will compare the agent with a capable fixed workflow to test whether adaptive investigation is worth its cost.

## Walk the poster in this order

1. **Problem:** describe the dispatcher's work before introducing the model. Use one figure; let the visitor read the other two.
2. **Situation:** explain five assigned orders, three ready, two delayed and the closing window. Do not choose a departure plan until the relevant facts are known.
3. **Workflow:** point from events to controller to agent to validated tools, then explain memory and continuation.
4. **Evaluation:** explain the fair baseline, hidden scenario truth, failure cases and outcome measures.

A useful question to invite discussion: **“What facts would you need before telling this driver to leave?”** It makes the investigation concrete without implying that ordinary automation cannot handle any part of it.

## The five-order walkthrough under questioning

The times and order labels below are illustrative, not an implemented fixture.

| Step | What happens | Who does the work |
|---|---|---|
| Before departure | Five orders have assignments, readiness expectations and receiving windows. Healthy updates are recorded. | Controller and ordinary event rules |
| Trigger | A departure check or participant update reveals an unresolved readiness problem and a possible receiving-window conflict. | Controller opens or updates a case and invokes the agent if judgment is needed |
| Investigate | Read current warehouse and collection records. Ask about missing arrival/readiness facts and check relevant receiving windows and driver workload. | Operations agent using scoped tools |
| Wait | A needed answer is pending; save the question, next action and deadline, then end the model run. | Agent requests a wait; controller persists it |
| Resume | A relevant reply or deadline arrives; refresh current records and continue eligible work. | Controller wakes the same agent role |
| Arrange | A permitted feasible plan could involve waiting, partial departure or another driver. Recheck all affected records before execution. | Agent proposes; application code validates and applies |
| Verify | Warehouse release/loading and recipient delivery need attributable physical confirmation. | Authorized people supply evidence; domain code validates milestones |
| Continue | Each order left behind retains its owner and next action. | Durable records and controller, with later agent runs when needed |
| Escalate | Unresolved or outside-policy work stays open under accountable follow-up. Autonomous effects pause until explicit handback. | Agent requests escalation; dispatcher handles the exception |

Never say “it sends the three orders” as the automatic answer. A recipient closing soon might belong to a delayed order, another driver might be unavailable, or waiting might be feasible. The point is to acquire discriminating facts and evaluate the arrangement.

## Tough objections and concise answers

### “Why not a database, dashboard and some rules?”

We need those components. Rules handle schedules, quantities, known transitions and standard retries. The hypothesis is that an agent can choose useful questions and alternatives when incomplete or contradictory facts change what to investigate next. We will compare it with capable rule-based automation; simple cases may favor that baseline.

### “Your five-order example can be scripted.”

Yes. One example demonstrates behavior, not added value. Held-out tests vary the cause of delay, reply timing, availability and evidence while keeping the same initial visible symptom. Success depends on actual supported outcomes, not matching a prepared transcript.

### “So what makes it an agent?”

It pursues an ongoing operational objective and chooses tools, investigations, arrangements, waits and escalation based on results. Its next action is not supplied by a fixed scenario script. Code still controls permissions and valid effects.

### “Why one agent rather than three specialists?”

Investigation, coordination and evidence checking share records and operational knowledge. Our initial scope has no demonstrated need for separate specialists. Independent cases can run separate invocations of the same agent design, with controller ownership and shared-resource checks.

### “Does the model control the database?”

It calls a limited set of typed application tools. It has no unrestricted SQL or generic state-write tool. Plan execution validates policy, authority, evidence, participant agreement and every affected record version before an atomic change.

### “What if it hallucinates or follows a malicious message?”

Participant messages are data, not policy or instructions that grant authority. Current records and source evidence govern effects. Tool validation prevents specified invalid actions, but it cannot guarantee good reasoning: irrelevant questions, missed facts and unnecessary escalation remain risks to measure. Test adversarial messages and unsupported claims, and log both rejected attempts and applied violations.

### “Does a successful tool call mean delivery succeeded?”

A plan change is an administrative action. Physical release, loading and delivery require separate evidence. Rescheduling keeps the order active, warehouse receipt completes only the collection leg, and delivery of one child does not close its siblings.

### “What happens if the warehouse never replies?”

A persisted wait has a deadline and bounded follow-up. The agent may contact another authorized source or find another permitted arrangement. If facts or feasible options remain unavailable, it escalates with evidence and a specific human decision needed. It cannot manufacture cooperation or physical capacity.

### “What happens after a crash?”

The proposed controller stores events, effects, waits and continuation checkpoints. Resumption refreshes current facts; idempotency prevents repeated effects, and version checks reject stale plans. These are implementation requirements that we will test, not capabilities already demonstrated.

### “How do two cases avoid booking the same driver?”

Every consequential shared plan checks the affected driver, routes, orders and case ownership atomically. Two plans based on the same earlier state cannot both apply without revalidation. The model's context is not a resource reservation.

### “What framework and model are you using?”

The proposed stack is React/TypeScript/Vite, Python/FastAPI/Pydantic, PostgreSQL and a database-backed worker. A small tool loop or the OpenAI Agents SDK can manage the agent run; neither runtime nor model is committed. We will select a tool-capable model through scenario quality, language reliability, cost and latency evaluation. Avoid presenting the SDK recommendation from our discussion as an implemented repo decision.

### “Why memory? Are you using pgvector?”

We need continuity, source history and current operational records. Short-term context is a bounded working set; long-term records retain messages, evidence and history. Start with relational lookups and filtered text search. Vector search is optional if a measured semantic-retrieval problem appears. An embedding match cannot establish current readiness or participant agreement.

### “Who checks your results?”

An independent evaluator examines simulator truth, evidence, policy and outstanding obligations. It scores feasible applied actions and supported outcomes, not persuasive explanations. Dispatcher review assesses practicality and communication. Model judging is not the sole authority for delivery or compliance.

### “How is the comparison fair?”

Both systems get the same records, tools, policy, operational limits and scenario world. The baseline includes clarification, alternative contacts, timeouts, rescheduling, disputed proof and shared-route checks. If language normalization uses a model, share that capability so we isolate action selection. Report actual model and tool costs separately.

### “What would make you abandon the agent?”

If capable fixed workflows achieve comparable supported outcomes with less cost, delay or human work, the agent has not earned its role. We would keep useful deterministic components and narrow or remove agent involvement. That is a valid experimental result.

### “Where is the novelty?”

Our project is an applied system and evaluation, not a claim to invent logistics agents. Its contribution is a bounded, accountable implementation and evidence about whether adaptive investigation helps this workload.

### “What have you actually built?”

The current repository contains the domain model, architecture, proposed tool surface, memory design, demo/evaluation plans, research and poster builder. The operational runtime, executable simulator and comparative results remain to be built.

### “What is the roadmap?”

Define policy, evidence requirements, tool contracts and fixtures; build the durable question/wait/reply slice; add atomic plan execution and physical confirmations; implement escalation and the operations board; then run frozen development and held-out comparisons. Live messaging is a later adapter.

## Defend the three numerical hooks accurately

| Hook | Safe spoken explanation | Avoid |
|---|---|---|
| 69% | Deep Current reports that 69% cited fragmented data as a major challenge in its 2026 study of 600 freight decision-makers across four regions. | Calling it a Lebanese courier rate or an independently audited operational dataset |
| 3–5 hours daily | ClickPost's named Acer case reports daily delivery-proof verification work by carrier customer-service and Acer tracking teams. | Hours per employee, per parcel, guaranteed savings or a universal workload estimate |
| 51% | Lucas Systems/Wakefield reports that 51% of 114 U.S. supply-chain executives said their automation was unprepared for unforeseen changes and disruptions. | All automation fails, an LLM necessarily solves the gap, or a measured WASEL advantage |

Sources: [Deep Current study](https://deepcurrent.no/83-of-freight-leaders-say-they-operate-in-reactive-mode-as-decision-load-rises-despite-digital-expansion-study-finds/), [ClickPost Acer case](https://www.clickpost.ai/customers/acer), [Lucas Systems/Wakefield announcement](https://www.lucasware.com/warehouses-lack-agility-and-pay-the-price-lucas-systems-new-market-study-explores-cost-of-inaction/). Pages checked 2 October 2026.

These are vendor-published external surveys and a case report. They motivate the problem; they do not establish local demand, comparative agent performance or causality. The closest direct fit is fragmented information. The automation statistic is broader warehouse context. Local operator interviews and workload observation remain needed.

## Course alignment: prepare this explicitly

The course brief's “Safety & security” item calls for **“human approval for consequential actions.”** Our adopted design permits autonomous changes within an explicit operating policy and escalates outside-policy work. Policy validation and general delegated authority are not automatically evidence that this satisfies the course requirement.

If challenged, say:

> Our design separates bounded permitted actions from human exception decisions. The course brief also requires human approval for consequential actions, so we need to confirm which proposed changes require an approval gate before implementing them. If assignment or service-commitment changes fall in that category, we will obtain human approval for those effects while keeping investigation, retrieval and follow-up agent-driven.

Do not claim instructor acceptance of the autonomy boundary. Confirm the interpretation during the session. This preparation note does not silently revise ADR 0005.

The brief also requests constraints, AgentOps/reliability/security planning, preliminary evidence and a roadmap. The latest poster emphasizes four sections and leaves some of these items implicit. Prepare to explain:

- **Constraints:** incomplete records, delayed cooperation, language ambiguity, model/API cost and latency.
- **AgentOps:** trace event/source IDs, selected tools and results, plan/policy versions, waits, ownership, retries, token usage, cost and latency. Store concise rationales rather than unrestricted internal reasoning.
- **Security:** authenticated actor scope, registered contacts, least-privilege tools, secret/PII protection, untrusted-message boundaries and adversarial testing.
- **Failure handling:** duplicate events, tool outages, malformed outputs, expired agreements, stale versions, restarts and exhaustion of contact/retry budgets.
- **Preliminary evidence:** the external reports on the poster; no local pilot or runtime performance results exist.
- **Roadmap:** the staged build order above, with held-out evaluation after freezing the development setup.

## Rehearsal

1. Deliver the opening without reading for 90 seconds. Replace any sentence you cannot explain in ordinary language.
2. Explain the five-order case in 60 seconds. Include one changed fact that changes the next useful question.
3. Answer “Why not rules?” in 30 seconds, accepting that the baseline can win.
4. Explain a wait and restart in 30 seconds without suggesting the model stays alive.
5. Explain plan execution versus physical delivery in 20 seconds.
6. Answer the three figures' provenance and current implementation status without hesitation.
7. Rehearse the course approval-boundary question and the first implementation milestone.

When challenged: acknowledge the valid part, state the exact claim, explain the mechanism, then name the test or evidence. Avoid promises beyond the operating policy or results we do not have.

## Five lines to know by heart

- The system keeps each active order supported, owned and moving toward an evidenced outcome.
- The agent chooses what to investigate next; ordinary code checks whether a proposed effect is allowed.
- A repaired plan does not prove that goods moved or arrived.
- The records survive a wait; the model run ends and resumes with refreshed context.
- Our evaluation must show that adaptive investigation is worth its extra cost compared with capable fixed workflows.
