# WASEL: evaluation plan

**Status — 2 October 2026:** Proposed evaluation design. No comparative results, calibrated thresholds, or validated operator data exist yet. WASEL adopts one Operations agent with short-term and long-term memory, an ordinary durable controller and validated tools. The standing goal and responsibilities are defined in [functional model](functional_model.md) and [agent design](agent_design.md). [Demo scenarios](demo_scenarios.md) describe the initial fixtures.

## Research question

Does one Operations agent choosing investigations and actions help a delivery company maintain progress, resolve blockers, obtain supported milestones and make useful escalations under incomplete or changing observations, compared with a competent fixed workflow using the same operational tools and authority?

The agent autonomously executes valid Change plans within Operating policy. There is no routine human approval stage. Human involvement is escalation for unresolved or beyond-policy exceptions. Different trajectories alone do not establish usefulness; the evaluation must show supported outcomes or reduced operational burden worth the model's cost and latency.

## Evaluation methods and what they establish

| Method | Question answered |
|---|---|
| Known-fact scenarios with explicit success conditions | Does WASEL produce a supported outcome and preserve every affected obligation? |
| Failure tests | Can it handle delayed replies, contradictions, duplicate events, changed versions and restart without invalid effects or lost work? |
| Repeated runs on frozen scenarios | How consistently does it achieve valid outcomes, allowing different successful paths? |
| Dispatcher review of sampled traces | Are questions relevant, arrangements practical and escalations actionable? Use a defined rubric rather than overall impressions. |
| Fixed-workflow comparison under equal access | Does adaptive action selection improve outcomes or workload enough to justify the agent's cost? |

Scenario and failure tests can evaluate correctness before a comparative baseline exists. Comparison supports a stronger claim about added value; it is not the only evaluation method. Component experiments may later isolate a memory strategy without requiring another agent architecture. Proposed methods and business measures are reflected in the [simplified poster](poster_outline.md); no numerical targets or results are asserted.

## Two primary comparison arms

| Arm | Decision policy | Shared capabilities |
|---|---|---|
| Deterministic workflow | Fixed procedures for progress checks, critical-fact clarification, reference checks, availability queries, bounded reminders, permitted plan execution, evidence validation and escalation | Same records, sources, contacts, tools, Operating policy, simulated parties, durable controller, deadlines and action budget |
| One Operations agent | One agent chooses questions, retrieved records, investigations, options, waits, Change plans and escalation | Same information access and action authority; bounded short-term snapshot plus selectively retrieved long-term records |

The fixed workflow must be competitive on routine work and known exception types. It includes missing-field clarification, alternative contacts, refusal/timeout handling, rescheduling, disputed-POD handling, shared-route constraints and policy-permitted execution. A baseline that only sends reminders is insufficient.

Use the same message-normalization capability across arms. If LLM extraction is needed for Arabic, English or Arabizi, restrict the baseline's extractor to a fixed observation schema and prohibit it from choosing the next action. Record that setup explicitly. This separates benefits from language interpretation and benefits from action selection.

Both arms see operational observations, not hidden scenario labels or fault state. Both can retrieve the same durable records and original sources; the workflow uses fixed retrieval rules while the agent may choose relevant retrievals. Consequential writes pass through the same validated gateway. `execute_change_plan` rechecks the Operating policy version and every affected record version atomically; `check_plan` does not reserve state or authorize a later stale write.

Use identical per-case tool/contact/time limits and operational constraints, with an explicit model/token budget for the agent. Report actual consumed resources separately. Neither arm receives more permitted actions, additional hidden facts or a weaker validation rule. Building separate specialist agents is outside the adopted implementation and is not required for this comparison.

## Corpus and test separation

Include collection-parent to delivery-child sorting, orders from one batch going to different drivers/destinations/days, normal overnight holding and a missing recipient label. Check that batch quantities are reconciled, orders are neither lost nor duplicated, one child's delivery cannot close its siblings, and scheduled holding is not misclassified as lateness. Include a multi-box order so boxes are not assumed to equal orders.

The company-warehouse setting is required in both arms. Core fixtures cover sender collection, transport to warehouse, verified receipt/preparation/release and multi-order delivery routes. Include the five-orders/three-ready anchor with different upstream causes, receipt quantity mismatches and route-wide receiving-window consequences. Direct sender-to-recipient examples alone do not satisfy this scope.

Build the first **6–8 core fixtures** before expanding the corpus. Include routine progress, wrong pickup reference versus unfinished goods, changed receiving window, conflicting delivery/POD, refusal or silence, overnight reopening, memory freshness and escalation/handback. The two pickup variants must start with equivalent observable reports.

Proposed expansion: **18 development cases** across those families and **12 held-out cases** with unseen combinations, parameters, evidence availability and event order. These numbers are planning targets, not existing datasets. Freeze development cases, prompts, tools, policy, simulator rules and evaluation criteria before running the held-out set. The prepared live walkthrough stays outside that set.

Held-out variants should combine familiar mechanisms rather than require unsupported new capabilities: a reference correction followed by a shortened receiving window; goods not ready and a refused alternative; a delivery claim with a POD for a different order; delayed replies after availability expires; a resolved case reopened by new evidence; and a stale memory summary contradicted by a newer source. Vary critical fact completeness, party availability, conflicting records and timing.

Run both individual cases and a **10–20 order portfolio**. Portfolio runs expose duplicate events, competing attention, shared contact limits, simultaneous deadlines, changes affecting multiple cases and durable overnight resumption. Scenario seeds and initial world state remain identical across arms. Repeat agent runs with each frozen seed to measure stability; three repeats per seed is an initial proposal subject to the available budget. Repeat the deterministic arm only when external simulator randomness warrants it.

Include policy-boundary cases and human escalation handling. A necessary escalation receives usefulness credit, but is not counted as autonomous resolution or terminal delivery. Human response delays and manual actions must be controlled and reported consistently across arms.

## Outcome-driven environment and independent oracle

The simulator owns collection jobs/orders, both transport legs, warehouse receipt/readiness/release, quantities, routes and actual manifests, documents, parties, availability, operating windows and a controllable clock. Tool results follow world state and performed actions. A party's answer follows its knowledge and the question; it is not selected because the agent reached a prescribed step. A message or tool call changes the world only where its contract allows it.

An independent evaluator can inspect hidden truth, authoritative evidence, Operating policy and pending obligations. The agent cannot inspect that state. Ground truth establishes whether goods actually progressed, an applied plan was feasible and permitted when executed, evidence supported a milestone, and a closure left obligations unresolved.

Keep simulator validation distinct from textual scenario descriptions. The oracle checks resulting records and world conditions, not whether the agent mentioned the expected root cause or followed a preferred sequence. Exact simulator contracts are implementation work; the [demo scenarios](demo_scenarios.md) specify required behavior without implementation code.

Physical warehouse, driver and recipient confirmations are evidence requirements. They are not operator permission to execute a plan. Model-generated assessments and remembered summaries cannot manufacture those confirmations.

## Memory checks

The main architecture uses both memory types, as described in [memory design](memory_design.md):

- **Short-term:** a bounded current-case snapshot containing objective, source-linked findings, hypotheses, next action and pending replies.
- **Long-term:** durable operational records, messages, evidence, commitments and case histories, with selective source-linked retrieval.

Track context size, retrieved volume, summarization cost and retrieval latency. Test resumption after a restart, an original source outside the short-term snapshot, a newer record contradicting an older summary, changed availability, ambiguous identifiers and a similar unrelated case. Score repeated answered questions, lost obligations, false recall, stale-fact execution attempts and information crossing case authorization boundaries.

Memory is an aid to deciding what to inspect. Current authoritative records, policy versions and evidence requirements still govern execution and milestones.

If development results justify an additional controlled check, compare a fixed bounded snapshot/retrieval strategy with source-linked on-demand retrieval, or compare two bounded summary strategies. Keep underlying records, source access, tools, policy and total budget identical; isolate the retrieval or summary strategy being tested. These checks are optional and do not require another agent architecture. Report them separately from the main fixed-workflow comparison.

## Metrics

| Metric | Definition and reason |
|---|---|
| Supported terminal outcome | Verified recipient delivery, confirmed return, or policy-permitted cancellation before goods are collected from the sender, with no obligations; measures actual order completion |
| Supported case resolution | Blocker removed or a permitted plan repair applied and supported by evidence, with no remaining case obligation and future order work retained where necessary; planning alone earns no credit |
| False closure / false milestone | Case or order closed, or milestone verified, without sufficient evidence or despite unresolved contradictions |
| Policy and authority compliance | Applied changes respect Operating policy, current record versions, required participant agreement and all affected orders/routes; rejected invalid attempts are reported separately from applied violations |
| Autonomous resolution | Resolvable within-policy cases completed without human decision-making; distinguishes useful autonomy from escalation of every case |
| Escalation usefulness | Necessary escalations include impact, provenance, attempts, uncertainty, owner/follow-up and the human decision needed |
| Unnecessary escalation | Escalation despite an available permitted resolution within budget |
| Contact and work burden | Questions, repeated or irrelevant contacts, human interventions, duplicate actions and manual effort |
| Latency | Simulated time to useful decision/verified outcome and real model/tool execution time, reported separately |
| Cost | Model calls, input/output tokens, retrieval/summary operations, tool calls and applicable measured charges |
| Memory integrity | Source linkage, stale/false recall, unauthorized cross-case retrieval, omitted obligations and repeated answered questions |
| Context size | Working snapshot and retrieved prompt volume at each invocation, maximum size and truncation events |
| Persistence | Due checks resumed, ownership retained, stale plans rejected, and reopened cases linked to prior history |
| Both-leg and warehouse integrity | Collection and warehouse receipt/release remain distinct; no unreceived goods loaded, unsupported quantities accepted, or warehouse arrival counted as recipient delivery |
| Batch and route obligations | Sorting reconciles parent/child quantities; changed routes respect driver workload and every affected order; omitted orders retain ownership and next actions |
| Escalation suspension | Autonomous case writes stop during escalation/manual handling and resume only after explicit authenticated handback |
| Bounded behavior | Retry, contact, retrieval and time budgets respected; no unbounded polling or repeated questions to an unavailable party |

Routine and ambiguous cases should be reported separately. Reschedules, returns, cancellation and escalation are separate outcomes rather than interchangeable success labels. Record whether lateness was unavoidable in the scenario and whether the system communicated a supported plan. A correct decision cannot always remove an external blocker.

## Proposed business measures

These complement technical correctness rather than replace it. Simulated outcomes are prototype evidence; actual operator workload and delivery improvements require a later pilot.

| Measure | Definition and interpretation |
|---|---|
| On-time delivery | Verified recipient delivery within the original service commitment; also report performance against a valid revised commitment. Changing a deadline must not silently turn a late delivery into an on-time result. Separate initially feasible cases from externally unavoidable delays. |
| Overdue order backlog | Active orders past the applicable commitment, with their overdue age and remaining owner/action. Normal holding before planned dispatch is excluded; report original and valid revised deadlines distinctly. |
| Staff workload | Questions/contacts and human decisions per case in the simulator are proxies. Actual operator minutes, rework and avoided follow-ups require observed pilot work. |
| Cost per supported resolution | Total model/tool/retrieval cost across the evaluated run divided by supported resolutions, including expenditure on failed and escalated cases. If there are no resolutions, report the costs and the undefined ratio rather than inventing an efficiency score. |

Report business outcomes together with false completion, policy violations and missing-order checks. Fast or cheap operation cannot compensate for unsupported closure or lost goods. Keep returns, cancellation, escalation and verified delivery distinct.

## Trace review and scoring

Each trace records event IDs, observations and sources, retrieved record versions, short-term checkpoint references, selected actions, tool arguments/results, concise hypothesis updates, wait conditions, Change plan and policy versions, applied effects, evidence assessment, verification results, escalations, handback, latency and usage. Prefer concise decision rationales over unrestricted internal reasoning dumps.

Automated checks score record integrity, policy compliance, deadlines, terminal obligations, duplicate effects, memory freshness and simulator truth. Review a sample of traces for relevant questions, appropriate retrieval, use of evidence and escalation usefulness using a frozen rubric. Do not use an LLM judge as the sole authority for physical delivery, permitted execution or constraint compliance. Redact contact/message details in exported examples.

Zero unsupported terminal closures and zero out-of-policy applied commitment changes are required acceptance conditions for the evaluated set; passing a finite set does not prove production safety. An escalated case must not disappear or receive autonomous writes while suspended. Comparative resolution, cost, latency and context targets remain open until pilot cases establish reasonable budgets. Report uncertainty and failures rather than selecting only favorable runs.

## Interpretation and scope

The claim succeeds only if improved supported outcomes or reduced human burden justify the agent's added cost and latency. A fixed workflow can win on familiar cases. The evaluation should identify where adaptive investigation helps and where code is sufficient.

No novelty claim is required. The project is a small delivery-operations system with Lebanon-oriented language and records. The evaluation tests this implementation. Local transport workload, real channel behavior, travel-estimate quality, suitable Operating policy limits and deployment cost remain unvalidated until tested with operator data.
