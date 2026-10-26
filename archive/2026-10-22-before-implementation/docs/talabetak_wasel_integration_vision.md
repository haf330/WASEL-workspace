# WASEL alongside Talabetak: a working vision

18 October 2026. Proposal for discussion at the second company meeting. This is a proposed adaptation, not an approved deployment plan or a replacement for the current project specification.

## The proposition

WASEL supports Talabetak's CS and branch staff by maintaining the follow-up work around orders. It watches relevant events and commitments, investigates unclear blockers, coordinates permitted next actions and resumes work after replies or deadlines. It keeps unresolved work visible with a responsible owner.

Talabetak's existing system remains the authoritative record for order statuses, assignments and the operational facts it already stores. WASEL maintains the investigation: what needs attention, which facts are missing, what has been asked, what was agreed, who acts next and when to check again.

This division is our recommended design assumption. The company must confirm its system's actual records and capabilities. Hassan reports that API access will probably be possible. Its scope, permissions and behavior remain unknown. An API is an interface through which software reads records or requests actions.

The business promise to test is: **less repeated checking and chasing, with fewer orders left without a supported next action.** No improvement has been measured yet.

## Where WASEL fits in the operation

Source: [Talabetak's workflow deck](../Talabetak_Merchant_Order_Workflow.pptx). The process descriptions below come from the deck. Proposed WASEL work is a hypothesis to validate with staff and real cases.

| Talabetak stage | Proposed WASEL contribution | Information or authority needed |
|---|---|---|
| Merchant pickup and main-warehouse intake, slides 2–3 | Follow up on an overdue expected pickup or a quantity/identity discrepancy if those are real pain points. Ask the responsible party for the missing fact. | Pickup commitments, order or batch identifiers, handoff records and approved contacts. The deck does not define the data model. |
| Data entry and routing, slide 3 | Obtain clarification when required order information is missing or contradictory. Keep the affected work owned while staff resolve it. | Validation results, current fields, authoritative correction source and permission for particular corrections. Ordinary field validation belongs in code. |
| Main warehouse to branch, slides 3–4 | Investigate an expected transfer with no supported receipt, or conflicting location reports. Respect daily/every-other-day schedules. | Transfer plan, manifest if one exists, receipt scans and actual handoff responsibilities. The deck does not document discrepancy rates. |
| Branch dispatch and delivery, slide 4 | Follow up when a reported constraint requires coordination or an agreed next action has not occurred. | Current assignment, attempt history, branch plan, reason and relevant commitments. No independent route optimization is assumed. |
| Delay handling, slide 5 | Investigate the reason, obtain missing information, coordinate the next permitted action and check whether it occurs. | Delay events, CS/branch history, relevant messages, action permissions and receiving commitments. Strongest initial candidate from the documented coordination loop. |
| Cancellation and return, slide 6 | Track the approval request, supporting reply, authorized cancellation action and subsequent return progress as separate steps. | Merchant approval through CS, Branch Manager action, return records and merchant receipt. WASEL cannot infer approval from silence. |
| Accounting after delivery, slide 5 | Include relevant information in a handover if the selected case affects it. | Read access if needed. Settlement calculation, money movement and financial editing are excluded from the proposed first implementation. |

The eventual role can cover the journey across stages. The first implementation should support one bounded coordination problem, not every row at once.

## How staff would work with it

CS would have a shared follow-up queue. Each case would show the linked order, current official status, supported holder/location if available, blocker, sources, pending questions, next action, responsible person and deadline. The queue could live inside Talabetak's software if an extension is supported, or in a small separate workspace linked by order ID. Its location is an integration choice, not a requirement for a replacement platform.

Examples of useful case summaries:

- “Awaiting merchant address clarification through CS. Branch holds order pending the answer. Follow-up due at the agreed time.”
- “Branch confirmed a next attempt, but no attempt event has arrived by the agreed checkpoint. Current holder needs confirmation.”
- “Merchant approved cancellation through CS. Branch Manager cancellation action remains pending. Return receipt is still outstanding.”

These are illustrative summaries, not actual Talabetak orders. They preserve the difference between a request, agreement, applied update and physical outcome.

Staff can inspect the sources, add facts, correct an interpretation and take over a case. Human takeover pauses WASEL's operational actions and ordinary messages for that case. Incoming facts remain recorded. Explicit handback refreshes current facts before WASEL resumes. An unaccepted escalation stays visible and is followed up with a named role; it does not count as a resolved order.

## Three connections make the proposal concrete

| Connection | What WASEL needs | Why it matters |
|---|---|---|
| Talabetak operational system | Authorized reads of orders and relevant history. Event notifications if supported, otherwise scheduled reads. Specific writes only where supported and permitted. | Gives current facts and records the official result of an action. |
| Official communication channels | Authorized access to relevant CS conversations or a structured way for staff to supply replies. Permission to send particular messages under a defined identity and role. | The order API may not contain the explanation or agreement needed to act. |
| Staff workspace | A place to see cases, ownership, sources, actions and handover. It should fit existing habits where possible. | Makes WASEL's ongoing work accountable and lets staff intervene. |

These connections can be introduced separately. Read access plus staff-supplied replies can support a limited investigation prototype. Integrated messaging and permitted writes enable a more complete operating loop. API availability alone does not establish those additional capabilities.

Merchant communication must preserve CS WhatsApp as the official channel stated in slide 2. Direct WASEL contact with recipients, drivers or branches is a policy and access question. The vision does not silently move those duties away from their current owners. If direct sending is unavailable, WASEL prepares the question for the responsible staff member and tracks the reply supplied through that person. That is a narrower capability and must be evaluated as such.

## One complete example

Illustrative case, not a reported company incident. Assumptions for this example: the order history is readable; relevant CS replies are available; the company permits the described questions; and a Branch Manager owns scheduling while any direct WASEL scheduling write remains unconfirmed.

1. **Notice.** The system records `Delay` with an address-related reason. Ordinary code identifies work needing attention and checks whether CS already has an active follow-up. It does not create another case merely because the event arrives twice.
2. **Understand.** WASEL reads the attempt history and finds no sufficiently precise address clarification. If a usable clarification already exists, it uses that source instead of asking again. If the order link is ambiguous, it resolves that link before sharing information or changing a record.
3. **Ask.** Through the permitted CS workflow, WASEL requests the specific missing detail from the merchant. The answer changes the next step. A corrected address may allow continued processing. A reply that the recipient wants cancellation requires the merchant-approval process instead.
4. **Coordinate.** Suppose the merchant supplies a correction. WASEL checks with the Branch Manager whether another attempt is feasible and which agreement is needed. It does not promise a delivery time before the responsible parties establish one. If the address changes branch routing, that creates additional work rather than a simple field correction.
5. **Apply.** Staff apply the agreed update, or WASEL uses a specifically authorized API action if one exists. Before a WASEL write, code checks that the relevant order and ownership have not changed. An uncertain result is checked against the system before retrying. A local note that says “rescheduled” is not evidence that Talabetak accepted a reschedule.
6. **Continue.** WASEL records the responsible person, next action and follow-up checkpoint. It ends the current run and resumes after a reply, an official event or the deadline. A later staff action can invalidate the earlier plan.
7. **Check the outcome.** A new attempt or delivery update is assessed under Talabetak's confirmed rules. WASEL preserves the source and any dispute. Resolving the address problem does not itself establish delivery or settlement.
8. **Hand over when needed.** If no supported permitted action remains, WASEL sends the named human owner the facts, missing information, attempts, impact and decision needed. Silence is not agreement, and escalation does not close the order.

The adaptive part is the choice of useful records, questions and next actions as answers arrive. Detecting a Delay event, calculating elapsed time, matching an exact order ID and sending a known scheduled reminder are ordinary software tasks.

## Authority belongs to each action

The proposal supports autonomous action within explicit company rules. It does not require staff approval for every action that has already been delegated.

| Action | Proposed discussion position |
|---|---|
| Read scoped order data, summarize sources, open a case, schedule internal follow-up | Suitable starting capabilities, subject to access and ownership rules. |
| Ask a focused question or send a factual update | Can be autonomous after the company defines recipients, channel, identity, hours and contact limits. |
| Correct an address or set a supported follow-up/reschedule field | Can be autonomous only for explicitly permitted actions with the required attributable source, agreements and current-state checks. The deck does not assign that authority to WASEL. |
| Change a driver, branch or route | Additional operational scope. Requires feasible plans, clear company authority, supported writes and protection against conflicting staff edits. Exclude from the first implementation unless the selected case requires it. |
| Cancel an order | Preserve merchant approval through CS and the Branch Manager's cancellation role. Tracking or preparing this work does not grant WASEL cancellation authority. |
| Establish Delivered, Returned or another physical milestone | Follow the company's confirmed event and evidence rules. WASEL cannot create a physical outcome through its own narrative. |
| Change COD, settle accounts, issue refunds or move money | Outside the proposed first implementation. COD means cash on delivery. |

If a write cannot be performed safely through the supported interface, keep that action with staff and make the limitation visible. In particular, do not promise the repository's proposed atomic multi-order plan changes before the vendor confirms what its interface supports.

## Information ownership and continuity

| Talabetak remains authoritative for | WASEL maintains |
|---|---|
| Official order identity, status and history supplied by the system. | Case objective and links to the affected official records. |
| Existing driver/branch assignments, schedules and scan events. | Source-linked findings, unresolved questions and interpretations marked with uncertainty. |
| Operational updates accepted by the system. | Pending questions, participant agreements, reminders and action attempts/results. |
| Finance and return records held there. | Case ownership, deadlines, escalation and explicit handback history. |

This division does not mean Talabetak already stores every required fact. Missing fields and unsupported relationships remain gaps to confirm. WASEL may retain timestamped copies for context, but refreshes facts critical to action. External replies retain their own source rather than becoming official facts merely because WASEL read them.

An order can be healthy and need no WASEL case. One case can link several orders when they share a transfer problem, but affected orders and their obligations remain distinct. Multiple cases concerning one order require coordinated ownership to avoid duplicate contact and conflicting actions. The company must confirm how collections, orders and boxes are identified before adopting our current batch model.

## The connection to build first

Keep one small operational interface between WASEL and Talabetak. It should provide the behavior needed by the selected workflow: retrieve current relevant records, obtain changes, request a named permitted action and establish whether that action actually succeeded. These are proposed capabilities, not vendor endpoint names.

The integration module handles authentication, field/status mapping, event duplication, data freshness and vendor errors. A separate communication connection handles message identity, delivery state and replies. WASEL's reasoning receives scoped results and uses validated tools; it does not receive an unrestricted database writer or invent unsupported system actions.

Persist pending work across restarts. Bound contacts and retries. Refresh ownership and current facts before actions. When the interface provides no way to prevent conflicting writes, record that limit and narrow autonomous actions accordingly. Support a simulated connection for repeatable evaluation while real access is being arranged.

## Scope for the second-meeting proposal

**Longer-term vision:** ongoing investigation and coordination across the merchant, main warehouse, branches and delivery/return journey.

**Proposed first slice:** delayed-order follow-up for one branch, including new Delay events and missed follow-ups under company-defined timing rules. The 72-hour conditions are existing attention rules to clarify, not a requirement to wait 72 hours before every useful investigation. Earlier checks require an actual commitment and agreed checkpoint.

Include history retrieval, one focused inquiry loop, persistent waits, a supported next action, follow-through and owned escalation. Begin with recorded examples or a test environment. If access and authority support it, demonstrate one routine action performed autonomously and one decision correctly handed to staff.

Defer full route optimization, wholesale replacement of the current system, financial execution and automated cancellation decisions. Broader monitoring can follow once staff validate one useful case type.

**Provisional judgment of this integration approach: 8/10.** It fits the documented split between operational records and CS/branch coordination, and it can be tested in a bounded slice. The main weaknesses are unknown API scope, unknown access to the messages that contain decision-changing facts, and an unmeasured need for adaptive investigation. Real case evidence and a supported end-to-end connection would strengthen the judgment. If a fixed procedure handles the chosen cases well, use it and narrow the agent's role.

## What to say at the meeting

“Our proposal is for WASEL to work alongside your current system and support CS and the branches with ongoing follow-up. It would notice orders needing attention, read their history, obtain missing information through your approved channels and coordinate the next permitted action. It would then check whether that action happened. Your system would keep the official order records. We want to test this first on one branch's delayed orders and use your real cases to decide what WASEL may do itself and what stays with staff.”

## What this vision lets us request

| Proposed behavior | Concrete request to Talabetak |
|---|---|
| Detect relevant work | Actual event/status list, 72-hour clock definitions, branch schedules and missed-commitment rules. |
| Investigate with current facts | One normal and two difficult case histories, actual fields and API documentation with supported reads. |
| Obtain decision-changing replies | Relevant anonymized CS conversations, channel-access options and approved contact responsibilities. |
| Apply a useful routine action | A named action, its required sources/agreements, who may perform it and a demonstrated supported write. |
| Prevent duplicate or conflicting work | Event IDs, change timestamps or versions if available, staff takeover behavior and action-result/retry behavior. |
| Follow through | Sources confirming attempts, status transitions, return receipt and the next agreed checkpoint. |
| Escalate responsibly | A named operational owner, acceptance expectations, backup coverage and explicit handback rules. |
| Demonstrate value | Current hands-on effort and contact burden on comparable cases, plus outcome and error criteria agreed with staff. |

This gives the meeting a working proposition to correct. Agreement on the proposition is still separate from authorization for a live integration or a particular action.
