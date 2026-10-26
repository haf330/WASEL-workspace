# WASEL shipment operations

Language for the transport office's continuing shipment work.

## Language

**Shipment**:
A delivery order for specified goods going to one recipient, linked to the collection job that brought those goods into the warehouse. One delivery order may contain several boxes.
_Avoid_: Collection job, box, recovery incident

**Collection job**:
The sender's pickup request to bring a group of goods to the company warehouse. That group can contain several delivery orders identified before collection or during warehouse sorting.
_Avoid_: One recipient's delivery order

**Collection batch**:
The physical goods collected under a collection job and received at the warehouse.
_Avoid_: Delivery route

**Delivery order**:
The recipient-specific job followed from identification and sorting through final delivery or return. Existing documents use “shipment” for this same job.
_Avoid_: Collection job

**Sorting**:
Identifying the delivery orders in a received batch, their goods, recipients and destinations, and preparing them for suitable delivery routes.

**Warehouse holding**:
Keeping received goods at the warehouse until their planned release. Holding across days is normal when consistent with the agreed schedule.

**Sender**:
The person or organization releasing the goods for a shipment.

**Recipient**:
The person or organization expected to receive the goods.
_Avoid_: Sender

**Dispatcher**:
The transport-office operator who owns escalated exceptions and decisions outside the desk's operating policy.

**Operations agent**:
The desk's single decision-making role for investigating shipment problems, arranging next actions and checking supporting evidence.
_Avoid_: Progress agent, coordination agent, evidence agent

**Company warehouse**:
The delivery company's location for receiving shipments from senders, preparing them for delivery and releasing them to assigned drivers.
_Avoid_: Sender's premises

**Collection leg**:
The movement of a collection batch from its sender to confirmed receipt at the company warehouse.
_Avoid_: Completed shipment

**Delivery leg**:
The movement of a shipment from the company warehouse to its recipient.
_Avoid_: Collection leg

**Collection driver**:
The driver assigned to collect shipments from senders and bring them to the company warehouse. A driver may also perform delivery work under a separate assignment.

**Delivery driver**:
The driver assigned to take shipments from the company warehouse to their recipients.

**Route**:
A driver's assigned sequence of collection or delivery stops. A collection route may contain several collection jobs; a delivery route may contain several delivery orders.
_Avoid_: Shipment

**Route manifest**:
The record of shipments assigned to a route and those confirmed as loaded on its driver.
_Avoid_: Physical loading confirmation

**Warehouse receipt**:
The warehouse's confirmation that it physically received an identified collection batch or delivery order and its recorded goods quantity.
_Avoid_: Driver arrival, recipient delivery

**Ready for dispatch**:
A received shipment whose required warehouse preparation is complete and whose release to a delivery route is permitted.
_Avoid_: Expected at warehouse

**Warehouse release**:
The recorded physical handover of an identified shipment from warehouse staff to its assigned delivery driver.
_Avoid_: Assignment

**Operations case**:
The tracked investigation and coordination work for a collection job/batch, delivery order or linked shared issue whose progress, commitment or evidence needs attention. Resolving a case does not necessarily complete the related deliveries.
_Avoid_: Shipment

**Observation**:
A report or document about a collection job/batch, delivery order or route whose source and time are known. An observation can be incomplete, stale or contradicted.
_Avoid_: Verified milestone

**Verified milestone**:
A sender collection, warehouse receipt or release, recipient delivery, or return event supported by the evidence required for the relevant collection job/batch or delivery order.
_Avoid_: Driver claim

**Operating commitment**:
An authorized agreement about who will perform shipment work and within what pickup or receiving window.
_Avoid_: ETA, provisional agreement

**Operating policy**:
The transport office's explicit rules for permitted assignment and commitment changes, service limits and decisions requiring escalation.
_Avoid_: Agent preference, participant instruction

**Change plan**:
A specified revision to assignments or operating commitments, including every affected order and route. It becomes effective when it is applied within the operating policy.
_Avoid_: Approval request

**Provisional agreement**:
A participant's conditional willingness to carry out a change plan. It does not itself replace the current assignment or commitment.
_Avoid_: Assignment

**Evidence record**:
A receipt, document or attributable confirmation linked to a collection job/batch or delivery order and the milestone it supports.
_Avoid_: Proof without reference

**Escalation**:
An unresolved or outside-policy case offered to a named dispatcher with the available evidence, attempted actions and next decision needed. Escalation retains the outstanding work until it is resolved or returned to the desk.
_Avoid_: Completion

**Reschedule**:
An authorized change to a future pickup or delivery attempt while the shipment remains active.
_Avoid_: Delivered, completed

**Pending return**:
An authorized plan to bring collected goods back to the sender before receipt of those goods is confirmed.
_Avoid_: Confirmed return

**Confirmed return**:
A physical return whose receipt by the sender has been verified under the shipment's evidence requirements.
_Avoid_: Pending return
