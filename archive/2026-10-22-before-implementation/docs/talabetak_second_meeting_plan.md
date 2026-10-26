# Talabetak: second meeting working plan

Prepared on 18 October 2026. Status: internal preparation draft, pending further first-meeting context and company validation. Meeting date and attendees remain unconfirmed. A company-selected problem has not been reported in this chat.

## Purpose and evidence

Bring a concrete [WASEL integration vision](talabetak_wasel_integration_vision.md) for the company to correct: ongoing investigation and coordination alongside Talabetak's existing system, initially for delayed-order follow-up in one branch. Use the second meeting to validate that fit, choose one useful, feasible workflow and identify the evidence, access and authority needed to build it.

Primary source: [company-supplied workflow deck](../Talabetak_Merchant_Order_Workflow.pptx), received after the first meeting according to Hassan. Slide references below use PowerPoint slide numbers, including the cover. The deck describes the intended process. It does not establish how consistently staff follow it, the frequency of problems, or software integration capabilities.

The existing WASEL repository is our proposed design, not a company requirement. Public research is background and does not override this company-supplied process. No runtime or measured agent advantage exists yet.

**First-meeting context supplied by Hassan:** Talabetak said the team would probably be able to obtain API access to its systems. An API is a supported interface through which software reads data or requests actions. This is a reported possibility, not confirmed access, documentation or permission to perform particular actions. Attendees for the second meeting were not specified. No conclusion about the company's preferred problem follows from those points.

## What the deck establishes

| Area | Process stated in the deck | Source |
|---|---|---|
| Merchant coordination | Merchant setup includes connection to CS WhatsApp. Merchants request pickup through CS. Future pickups can involve the driver, CS or a daily schedule. CS WhatsApp remains the official merchant coordination channel. | Slide 2 |
| Collection handoff | Pickup transfers orders to the main warehouse. Handoff must confirm quantity, packaging condition and accountability. | Slide 2 |
| Main warehouse | Staff check whether orders already exist in the system. Missing orders go through data entry. Required checks include customer, address, COD amount, merchant, zone and phone. COD means cash on delivery. | Slide 3 |
| Branch transfer | Operations sorts orders across merchants by zone and target branch. Transfers occur daily or every other day. No order should move without system visibility and clear routing. | Slide 3 |
| Branch dispatch | The Branch Manager scans received orders, sorts them by route and dispatches according to the branch plan. The system marks an order as picked up and the driver becomes the last holder. | Slide 4 |
| Delivery attempt | Drivers contact recipients and update statuses in real time. Drivers record Delivered or Delay with a reason. The Branch Manager enters cancellation requests. | Slide 4 |
| Delivery and finance | A Delivered app update sends the order to Accounting. Accounting settles with merchants on agreed days and frequency. | Slide 5 |
| Delays | CS receives notification and coordinates with the merchant and Branch Manager. Responses include rescheduling, address updates, customer follow-up and escalation to the branch. The order remains active. | Slide 5 |
| 72-hour follow-up | CS coordinates with Branch Managers on orders more than 72 hours late and on orders with no action in the last 72 hours. The deck does not define the clocks or qualifying actions. | Slide 5 |
| Cancellation | The Branch Manager enters a request with a reason after the driver returns. Merchant approval through CS is required. After confirmation, the Branch Manager cancels the order. Rejection sends it back to branch processing. | Slide 6 |
| Physical return | Cancelled orders move to the main warehouse cancel unit. Staff sort by merchant and dispatch for return. Merchant receipt leads to Returned status. | Slide 6 |

CS means Customer Service. The official status legend lists `Delivered`, `Delay`, `Cancel Request`, `Cancel Confirmed`, and `Returned` (slides 4 and 7). These are the listed outcome statuses. The deck also refers to a picked-up system state, so the legend should not be treated as the full database status list.

## What this changes for WASEL

These are design implications to validate, not adopted changes to the core specification.

1. **The physical journey includes distribution branches.** Our simplified sender, collection driver, warehouse, delivery driver and recipient sequence needs branch transfer and branch receipt if we implement those stages. Ask who holds goods during transfer and what confirms each handoff.
2. **CS is a central coordination role.** Our generic dispatcher role does not fully describe the split between CS, Operations, Branch Managers, drivers and the cancel unit. Map information ownership and decision authority separately. WASEL must fit the official merchant channel.
3. **Our five-orders/three-ready example is still synthetic.** The deck does not show that warehouse readiness disputes are the main business problem. Use a recent Talabetak case to choose the first demonstration.
4. **Cancellation carries an explicit approval requirement.** General proposed autonomy cannot override merchant approval through CS or the Branch Manager's role. Cancellation approval, physical return and merchant settlement are separate obligations.
5. **The deck's Delivered update triggers financial processing.** Our proposed evidence checks may differ from the current system. Ask what supports Delivered today and how staff handle disputed delivery. Do not impose a new proof requirement as a confirmed company rule.
6. **Timing depends on planned service and branch schedules.** Every-other-day transfers can be normal. Confirm how promised dates and the 72-hour rules account for that schedule before labeling an order late.

The deck does not confirm our collection-batch identifiers, parent/child relationships, multi-box representation, versioned writes, atomic route changes or tool contracts. These remain implementation questions.

## First workflow candidate

**Proposed candidate: CS follow-up for delayed or inactive orders, initially in one branch.**

This has the clearest explicit coordination loop in the deck: a driver records a delay, CS coordinates, a next action is arranged, and the order remains active. The two 72-hour conditions offer additional ways to identify work needing attention. They do not prove a backlog or establish that follow-up currently fails.

Provisional fit judgment: **7/10**. The process names the participants and several possible actions. The score is limited by missing real cases, workload measures and integration details. It would improve if staff demonstrate frequent cases where the next useful inquiry changes with new replies and where current follow-up takes substantial effort. It would fall if a small fixed procedure already resolves the work well.

| Candidate | Why investigate it | What could make it a poor first choice |
|---|---|---|
| Delay and inactivity follow-up | Explicit CS coordination across multiple people, with several possible next actions. | The actual work may be a predictable reminder sequence, or already well automated. |
| Cancellation approval follow-up | Explicit merchant approval and return obligations that can span time. | Tracking approval and sending reminders may be enough. Consequential cancellation writes also need confirmed authority. |
| Warehouse-to-branch discrepancies | Several handoffs create a plausible need to reconcile reports. | The deck documents the handoffs but gives no discrepancy examples or frequency. This is a hypothesis. |

Start by testing the first candidate with staff. Change direction if their evidence points elsewhere.

## Proposed WASEL behavior for that candidate

This is a discussion proposal. The company has not authorized live access, messages or changes.

- Ordinary code identifies a new Delay event or an order meeting a confirmed lateness/inactivity rule. It avoids duplicate cases and respects existing ownership and pending follow-ups.
- WASEL reads the order history, reported reason, latest meaningful action, current holder, branch and relevant messages. Missing facts remain unknown.
- Where the next action is unclear, WASEL selects a focused question and the appropriate authorized contact. A reply can change the next inquiry or proposed arrangement.
- WASEL records the proposed next action, responsible person, deadline and supporting source. System changes depend on the company's action-specific permissions and supported interface.
- A persistent follow-up resumes after a reply or deadline. New staff decisions take precedence over an outdated plan. Silence does not authorize a change.
- Unresolved or outside-authority work goes to a named human owner with the facts, previous attempts and decision needed. Resolving the investigation does not mark the order Delivered, Returned or financially settled.

For the first demonstration, use anonymized case replay or a simulation with messages and actions recorded for review. If only read access exists, staff can apply changes while WASEL investigates and recommends. Permission to change one field does not imply permission to cancel, alter COD, reassign a driver or issue a refund.

## Proposed 60-minute agenda

Assumption: CS and a Branch Manager can join or provide a later walkthrough. Ask the owner to identify the right operational and technical contacts. A software contact can attend the access discussion or answer it separately.

| Minutes | Discussion | Result to capture |
|---|---|---|
| 0–5 | Confirm what mattered most in meeting one and present the proposed WASEL role in a short explanation. | The company's priority and initial corrections to the proposition. |
| 5–15 | Validate the deck and proposed WASEL role against one recent normal order. Focus on branch handoffs, status changes and the official coordination channel. | Corrections, variations, where WASEL can observe or act, and who performs each relevant action. |
| 15–35 | Walk through two recent difficult cases using records and messages. Start with delays if staff agree they matter. | Timeline, missing facts, actual decisions, effort and outcome. |
| 35–45 | Choose one workflow and define permitted actions and human ownership. | A bounded candidate with exclusions and authority limits. |
| 45–55 | Check the available data, software access and technical contact. | Feasible replay/integration route and missing material. |
| 55–60 | Read back the decisions and assign follow-ups. | Named owners, requested items and agreed due dates. |

If time is short, preserve the difficult-case walkthrough and scope decision. Broad architecture and a full-platform proposal are lower priorities for this session.

Suggested opening: “We used your workflow to prepare this discussion. We want to understand where your team spends time investigating and following up, then choose one task we can test. Could you show us a recent difficult order and what your team actually did?”

## Questions that determine the scope

Ask through the case walkthrough rather than reading a questionnaire from start to finish.

1. **Where is the costly work?** Which delay reasons or other cases take the most staff effort? Over a stated recent period, how many occurred and how much hands-on time did they take? Label estimates and record who supplied them.
2. **What was unknown at each decision?** For a difficult order, what did CS know initially, whom did it ask, what did the reply change, and what action followed? Request the actual timeline rather than only the final explanation.
3. **What does 72 hours mean?** What starts the lateness clock? Does inactivity mean no status change, no attempted delivery, no message, or no meaningful progress? Do weekends and branch schedules count? Does a note reset the clock? Are the two conditions separate queues? Who owns each flagged order and by when must they act?
4. **What already works automatically?** What notifies CS of Delay today? What detects the two 72-hour conditions? Does the current system already assign follow-ups, send reminders or show unresolved work? Identify the remaining manual investigation.
5. **Where are facts and replies kept?** Which identifiers link an order to messages, delivery attempts, branch scans and return records? Does the same order ID remain through cancellation and return? How are missing or contradictory records handled?
6. **Who may decide and who may apply?** For rescheduling, address correction and customer contact, who agrees and who changes the system? Which actions could WASEL perform under explicit rules? How would staff take over and return a case? Preserve the merchant approval requirement for cancellation.
7. **What confirms the outcome?** What supports Delivered today? What happens after a delivery dispute? During cancellation, where do goods wait for approval, what does “after the driver returns” mean, and what confirms merchant receipt? Which cash or settlement obligations can remain open?
8. **What can the software expose?** Follow up on the probable API access mentioned in meeting one. Who can provide documentation and confirm permissions? Can an authorized integration read status history, timestamps, reasons, assignments, scans and notes? Can it receive change notifications, access the relevant messages, or use exports? Which writes are supported, and how are duplicate actions and concurrent staff edits handled? Confirm whether a test environment exists. API access to order records does not establish access to CS WhatsApp conversations.

## Material to request

The following sample sizes are practical starting requests, not an evaluation dataset or a claim of statistical coverage.

- One normal order and two difficult orders, with anonymized histories and the messages that explain the decisions. Include a failed or unresolved outcome if available.
- A small sample of delayed/inactive records from one stated period, with the fields staff use to choose the next action. Establish an order count for the same period so frequency has a denominator.
- The actual status list and allowed transitions, delay reasons, branch schedules, ownership rules and definitions of the two 72-hour conditions. Informal practices need an accountable person to confirm them.
- The available software interfaces or sample exports, plus the responsible technical contact. Obtain only the records needed for the selected workflow. Credentials are not needed for this discovery discussion.
- If messages matter, an anonymized conversation with timestamps and order references. Confirm what access is possible through the official CS channel and whether voice notes or multiple languages matter in practice.

## Decisions and follow-ups to leave with

| Item | Current state |
|---|---|
| First-meeting priority and second-meeting attendees | Priority not yet reported in this chat. Attendees were not specified. |
| Selected problem and operational owner | Open. Delay follow-up is our hypothesis. |
| Scope: branch, case types, start event and completion condition | Open. |
| Company-validated case examples and rules | Requested for the meeting. |
| Available data and technical owner | Probable API access reported by Hassan from meeting one. Scope, permissions, documentation, test access and technical owner remain open. |
| Action permissions, required agreements and human fallback | Open. No live authority assumed. |
| First test format | Proposed anonymized replay or simulation, subject to available material. |
| Success measures | Agree with staff after examining real cases. |
| Next deliverable, responsible people and due dates | Agree at the meeting. |

Candidate measures are hands-on staff time, repeated contacts, time to a supported next action, overdue follow-ups and incorrect or unauthorized actions. Separate waiting time from staff effort. Record the current method on the same cases. Later, compare the agent with a competent fixed workflow using the same data, tools and permissions. An agent is justified only if the additional benefit warrants its cost and complexity.

If cases, access or ownership remain unclear, the next deliverable should resolve that specific gap. Do not treat a general expression of interest as an implementation-ready agreement.
