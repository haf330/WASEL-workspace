# WASEL: A1 poster

**Warehouse And Shipment Execution Layer**

**Redesigned 2 October 2026.** The [A1 landscape PDF](../output/pdf/wasel_a1_draft.pdf) is 841 x 594 mm. Its editable [ReportLab builder](../scripts/build_wasel_poster.py) embeds Arial fonts and draws vector diagrams. The poster has four main sections with generous whitespace. Research attribution remains in separate notes; the poster contains no reference to HappyRobot.

## Visual direction

Use charcoal ink (#232B32), warm paper (#F4F1EA), dark safety orange (#B94D25), brighter orange accents (#E36A32) and muted gray (#59616A). The palette and flat line icons refer to freight labels, route markings and warehouse signage. Avoid the previous teal/green palette, gradients, ornamental dashboards and dense cards. Strong type, thin dividers and a limited accent color carry the hierarchy.

## 1. The problem

State the underlying operating problem: delivery coordination depends on manual follow-up because order status, availability and proof are scattered across messages and records. Staff must reconcile conflicts, decide next actions and keep following up until goods are accounted for. Name dispatchers, warehouse staff and drivers as users. Keep the five-order incident in the separate situation section.

## 2. Technical workflow

The main diagram is technical: Events → Controller → Operations agent → Validated tools. Label events as messages/proof/due checks, controller responsibilities as persisted cases and scheduling, agent responsibility as choosing the next action, and tools as reads/questions/execution with policy, version and proof checks.

Connect the controller to long-term records/source history and the agent to short-term working context. Long-term sources feed refreshed context; tool results and continuation are persisted before later eligible wakeups. Waiting ends the current run. A reply or deadline can resume eligible work, and unresolved cases escalate to a human. These boxes are application responsibilities rather than separately deployed services, and tools remain the only model effect boundary. Escalated work does not resume merely because a reply arrives.

Physical operations are context for the problem and illustration rather than the main workflow graphic. Preserve the collection-to-child-order relationship and planned holding in a compact note below the example.

## 3. An illustrative situation

Five orders are assigned, three ready and two delayed; one customer closes soon. The five visual marks represent delivery orders, not a claim that one box always equals one order.

Use three short duties: investigate collection/readiness/receiving windows; choose waiting, partial departure or another driver within operating rules; verify handovers/delivery and retain a next action for every order left behind. These are possible responses to new facts, not a mandatory script. Keep the initial scope to one warehouse and 10–20 synthetic orders. This is an illustration, not measured evidence.

## 4. Evaluation strategy

Combine known-fact scenarios, failure tests, repeated runs and dispatcher review with a fair fixed-workflow comparison. Comparable systems receive the same tools, records, policy and operational limits. Independent world/record checks decide success; a different valid path can pass.

Use four concrete disruption labels to make the test strategy immediately understandable: changed receiving time, conflicting delivery proof, duplicate message and restart overnight. Follow with a question-to-measure scorecard:

- Did it solve the case? Correct resolution and autonomy on independently identified solvable cases.
- Did it keep every order? False completion and lost or duplicate orders.
- Did it cope with surprises? Operating-rule violations, stale facts and restart failures; repeated runs also expose inconsistency.
- Did it escalate wisely? Needed versus unnecessary escalation and useful case notes.
- Did it reduce staff work? Repeated contacts and human decisions, initially treated as workload proxies.
- How long? How costly? Time to useful action and total operating cost per case, including failed attempts.

A small business-impact line proposes on-time delivery, overdue orders and staff workload. These are measures to test, not claimed improvements. Separate planned holding from overdue work and score delivery against the original service commitment as well as any valid revised arrangement. Real staff-time savings require a later operator pilot. See [evaluation plan](evaluation_plan.md).

## Compact supporting information

Architecture, agent justification, incomplete-record/reply constraints, memory, code validation and escalation fit inside the workflow and example. The footer contains only the course and DESIGN PROPOSAL label. Remove the pilot/next-step text and printed A1 dimensions as requested; dimensions remain verified in the file itself. Evaluation content describes proposed methods and measures, not achieved results. Avoid separate dense sections for supporting details.

## Rebuild and verification

Run the builder with a Python environment containing ReportLab. It writes the stable PDF path. Use Poppler to render the PDF and inspect the latest preview. The builder checks paragraph height/page bounds; verify dimensions, extracted text, font embedding and the absence of commercial attribution. The current builder uses macOS Arial fonts; change FONT_DIR for another platform.
