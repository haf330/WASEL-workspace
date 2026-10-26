# Alternative: wholesale invoice operations desk

**Status:** Reserved alternative to WASEL; architecture updated 2 October 2026 to one operations agent with memory and escalation. This is a proposed local replica inspired by HighRadius, not an implementation commitment or a claim of vendor feature parity.

## Established reference and proposed local cut

[HighRadius Collections](https://www.highradius.com/product/collections-automation-software/enterprise/) documents ongoing status monitoring, dispute routing, supporting-document retrieval and ERP updates. The named [DXP practitioner account](https://radiance.highradius.com/order-to-cash/a-practitioners-guide-to-guarantee-success-at-each-of-the-eight-stages-of-a-finance-transformation-project/) describes deployed Cash Application, Collections and EIPP systems. These references combine automation and human work; they do not show that all operations use autonomous LLM reasoning.

Our cut serves one Lebanese wholesaler and its shop customers. It investigates blockers to commercial-invoice settlement: missing documents, disputed delivery, returned goods, ambiguous receipts and unapplied payments. It is not consumer debt collection. A local operator's record availability and working practices remain unvalidated.

**Standing goal:** every invoice has a supported balance, an accountable next action and follow-up deadline until verified settlement or a policy-permitted final cancellation. A correction that leaves money outstanding and a human-managed dispute both retain open obligations. A promise to pay is an intermediate commitment, never proof of payment.

## Controller, operations agent and memory

The durable controller owns invoice/case state, events, timers, budgets, scoped access and escalation ownership. One operations agent chooses questions and tools across the following duties. Short-term memory keeps the active dispute's objective, hypotheses and next action; long-term memory preserves ledger records, original documents and source-linked case history for selective retrieval.

| Duty of the operations agent | Owns | Minimum tools |
|---|---|---|
| Billing/documentation | Wrong/missing invoice, price agreement or credit-document questions | Read invoice/agreement; compare totals; locate credit note; provide document copy; draft correction |
| Delivery/returns disputes | Missing quantity, returned goods or conflicting delivery reports | Read dispatch/POD/return records; inspect attachment; ask warehouse/driver/customer; draft dispute disposition |
| Receipt/settlement | Allegedly paid, short-paid or ambiguously referenced invoices | Read receipts/ledger; find candidate matches; request reference clarification; record promise; propose permitted allocation |

Each result includes evidence IDs, unresolved facts, a next action and a deadline. Validated posting tools atomically enforce current ledger versions, declared currency, balance, source authority and the merchant's configured operating policy. Supported receipt allocations and explicitly permitted corrections can execute autonomously. Unsupported credits, money movement or a decision outside policy escalate to the merchant; the prototype has no routine human signoff queue.

## Records, tools and smallest MVP

Use 10–20 synthetic customers and roughly 50 invoices, stored in SQLite: invoice lines, declared currency, due dates, payments/receipts, allocations, dispatch/return records, credit notes, contacts, message history and case ownership. Missing records are explicit. USD/LBP examples use separate declared-currency balances; conversion and live exchange rates are outside the cut.

Build a simulated inbox, one operations agent, validated read/query/message/posting tools, a follow-up scheduler, memory retrieval and an evidence/timeline view. No bank API, live customer messaging, actual money transfer, tax engine or ERP installation is needed. Posting effects are real changes to the synthetic ledger; communication counterparties are simulated.

## Demonstration and divergent trajectories

Initial message in both variants: **“We paid already, and two boxes were missing.”**

1. The operations agent reads the invoice and related records, then chooses whether receipt ambiguity or delivery evidence is the best first investigation.
2. In variant A, a driver note supports returned boxes despite a signed full-delivery slip; the receipt has an ambiguous invoice reference. The agent clarifies the return and payment reference, applies a sourced correction only where policy permits it, then applies a supported allocation. Otherwise it escalates the unsupported correction. The remaining balance and next deadline are recorded.
3. In variant B, a valid credit note already exists but was not applied. The agent can reconcile that evidence without contacting the driver. If the alleged payment refers to another invoice, it asks for clarification rather than marking this one settled.
4. A broken later promise triggers another investigation or human escalation. Closure requires verified ledger effects and supporting evidence; an unanswered reminder leaves the case open.

The variants and hidden facts are proposed evaluation fixtures, not vendor/customer incidents.

## Code versus agent decisions

Code calculates aging/totals, checks currencies, prevents duplicate allocations, schedules timers and enforces operating policy and record versions. A competent workflow can send reminders and handle explicit exact matches. Agent value must come from choosing the investigation, gathering missing evidence, recognizing contradictions and changing strategy across combined claims. Neither a customer assertion nor an LLM explanation authorizes a credit or proves settlement.

## Evaluation, reuse and scope assumptions

Compare a competent workflow plus observation-only language extraction with one operations agent under equal records, tools, autonomy and budgets. Hold out combinations of return, short delivery, missing credit and ambiguous receipt. Measure supported resolution, incorrect balances/closure, overlooked contradictions, memory freshness, unnecessary contacts, time, cost and escalation burden. No performance threshold or result is claimed yet.

Reuse durable events, case ownership, source-linked memory, idempotency, atomic versioned execution, escalation/explicit handback, typed tools, traces and simulated counterparties from the shipment architecture. Replace shipment milestone and commitment rules with ledger/allocation/document rules. Human-managed disputes remain open and pause autonomous effects until explicit handback.

Open assumptions: usable merchant records; authorized correction owner; acceptable follow-up tone/frequency; receipt verification rules; language accuracy; retention/access policy. The first cut uses synthetic commercial records. Real outreach and financial corrections require operational authority and configured channels.
