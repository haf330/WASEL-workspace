# WASEL: short-term and long-term memory

**Adopted design - 2 October 2026.** The operations agent uses a bounded working context and a persistent source-linked record store. Both support continuity; neither grants operational authority. Concrete context budgets and retention periods must be configured and measured in the implementation.

## Two scopes, one source of operational truth

| Memory | Contents | Lifetime and role |
|---|---|---|
| Short-term | Current objective, relevant current records, hypotheses, unanswered questions, recent results, pending work and intended next action | Bounded to the current case/run; rebuilt when work resumes. A small checkpoint can survive a crash or wait. |
| Long-term | Collection/order/route records, commitments, original messages and evidence, observations, availability, case events, applied/rejected plans and source-linked case summaries | Persistent across runs and days; queried selectively when relevant. Current operational records remain authoritative. |

Short-term does not mean all working notes disappear at a restart. It describes the small working set currently used for reasoning. A durable checkpoint preserves continuation notes; resumption refreshes live facts before using them. Long-term memory does not mean copying the whole history into each model prompt.

## Short-term working set

The controller assembles a proposed structured working context:

- Case ID, objective, scope and current owner.
- Relevant collection job/batch, child orders and shared route/driver links.
- Current milestones, commitments, goods quantities, planned versus confirmed loads and record versions.
- Active operating-policy version and permitted tools/actions.
- Pending questions, agreements, waits and due follow-ups.
- Recent relevant results and source references.
- Explicit hypotheses and uncertainties, separated from verified facts.
- A concise next intended action and the condition that would change it.

The agent need not see every child or historical message at once. Retrieval can page through a large set, while plan validation covers **all** affected records in code. A compact context must not hide an affected order's obligation from the execution check.

Prompt instructions, tool schemas, working context, retrieved documents and output reserve all count toward the selected model's context limit. Budget each component, bound tool results and measure actual tokens. No claim that memory automatically solves every context limit is made.

## Long-term contents and provenance

| Stored material | Rules for later use |
|---|---|
| Operational records | Read current versions for actions; preserve older versions/events for audit. |
| Original messages and evidence | Preserve source identity, participant authority, order/job reference, event time and receipt time. Unknown or uncertain extraction is explicit. |
| Observations and hypotheses | Mark as reported, inferred, contradicted or superseded; never silently convert them to milestones. |
| Availability and agreements | Retain source, exact arrangement, time, expiry and applicable scope. Recheck before execution. |
| Case events and plans | Record attempts, tool receipts, rejection reasons, applied versions, waits and remaining obligations. |
| Case summaries | Store a concise account linked to original sources and covered record versions; preserve unresolved contradictions. A summary is derived material. |
| Working checkpoints | Store bounded continuation notes and references; refresh current records before resuming. |

Prior case outcomes can suggest which question to ask. A previously successful arrangement is not evidence that a driver is available today, that a customer agrees now or that the operating policy still permits the change.

No self-modifying global policy or automatic rule-learning is required. The first implementation can use structured case-close/resumption summaries. Where a model supplies summary text, store it as an agent-authored observation rather than a new authoritative fact. Original source retrieval provides the check.

## Retrieval and writing

1. Filter by authorized operator, case, collection/order IDs and linked operational scope before search or retrieval.
2. Load current structured records first. Use timestamps, participant/route IDs and text search to locate relevant history.
3. Return bounded results with source IDs, versions, time and whether the result is an original or summary.
4. Retrieve original sources when a remembered fact affects evidence, feasibility or a commitment. Missing/stale material stays uncertain.
5. Domain tools write authoritative changes only after their normal checks. Agent observations and checkpoints stay in separate fields/records.
6. On wait or run completion, the controller stores structured continuation notes and tool receipts. A later run rebuilds the working set rather than replaying an unlimited conversation.

Use the existing relational record store, indexed identifiers and text search first. A dedicated vector database, embedding service or memory agent is outside the first implementation. Add retrieval technology only if a measured search problem requires it.

## Lifecycle example

**09:00:** Five orders are assigned to a warehouse driver; three are ready. The short-term context contains those facts and links to the collection records for the other two. The agent asks the warehouse about readiness and a recipient about closing time.

**09:02:** It requests a wait. Long-term records contain the actual sent messages and pending replies. A small checkpoint says which explanations remain possible and why the receiving window matters. The model invocation ends.

**09:15:** The warehouse reply becomes a separate event. The controller refreshes the route, orders and policy. It also discovers that another order was reassigned during the wait. The stale five-order snapshot does not overwrite that change.

**09:17:** The agent checks a supported arrangement and calls `execute_change_plan`. The command rechecks all affected records and policy atomically. It updates the plan and outgoing instructions; physical loading remains unverified until the relevant confirmations arrive.

**Next day:** The remaining orders resume from their own schedule and long-term records. Yesterday's partial departure did not close them or remove their next actions.

## Failure cases and evaluation

- An old summary says goods are ready, while the current warehouse record reports a discrepancy: current records and originals govern; clarify before acting.
- A historical recipient agreement is retrieved for another date: it cannot satisfy a current receiving arrangement.
- The model forgets an unresolved child: the structured pending-work register and complete affected-set validation retain the obligation.
- A crash occurs after applying a plan but before saving working notes: applied versions and idempotent receipts prevent duplicate execution.
- Retrieval returns a similarly named recipient from another case: authorization and identity filters must reject unrelated disclosure or effects.
- A long attachment exceeds the working budget: use bounded sections and original references; uncertain critical evidence remains unresolved and can escalate.

Measure retrieved-source relevance, stale-fact use, missing obligations, unsupported recall, cross-case leakage, restart correctness, prompt/retrieval size and model/tool cost alongside operational outcomes. Tests belong to the future runtime; this file defines the requirements. See [evaluation plan](evaluation_plan.md).
