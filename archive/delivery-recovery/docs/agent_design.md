# Recovery agent: working technical design

**Status:** Records confirmed technical choices. Exact tool schemas, provider choices, and evaluation results remain open.

## Agent boundary

The first implementation uses one incident agent. It decides what critical information to seek, which candidate drivers to contact, how to respond to constraints or refusals, when to revise a plan, and when to escalate. The design may add another agent only if evaluation shows a benefit.

The agent uses tools to read operational data, contact participants, and propose actions. Conventional software validates capacity, commitments, approvals, custody changes, and state transitions. A dispatcher approves changed assignments, reschedules, and returns.

The agent receives only narrow, typed tools for specific operations such as reading a manifest, finding candidates, sending an offer, and submitting a plan. Each tool validates input, identity, permissions, and permitted state transitions. The agent has no general database write or unrestricted network access.

A tool narrows the candidate-driver shortlist and calculates route and capacity facts. The agent constructs and revises candidate recovery plans as responses arrive. A deterministic validator rejects plans that violate capacity, whole-order assignment, or other hard rules. The agent does not bypass validation.

## State and demo environment

The authoritative incident record and event timeline live in durable storage. An agent invocation reads current state and relevant history, performs an action through validated tools, and records the result. A model conversation alone does not establish an approval, assignment, or custody change.

The agent wakes for meaningful events, including an incident report, candidate reply, dispatcher decision, or offer deadline. Scheduled deadlines trigger follow-up; ordinary GPS updates do not each trigger a model call.

Each incident has a persisted stage: investigating, seeking drivers, awaiting approval, arranging handoff, monitoring, human-managed, or closed. Code permits only valid transitions. A failed handoff can send the incident back to replanning; the agent cannot skip approval or custody confirmation. Human-managed incidents remain open until their affected orders have recorded outcomes.

Incoming events and outgoing actions carry unique IDs. Tool handlers apply each effect once, so a duplicate webhook or agent retry returns the earlier result rather than sending another offer, creating another hold, or repeating a customer message.

A driver can hold only one provisional acceptance at a time. An acceptance creates an expiring, atomic capacity hold so simultaneous incidents cannot claim the same driver. Approval converts the hold into an assignment; refusal, timeout, or rejection releases it. A second acceptance is rejected while the first is active.

The provisional acceptance and capacity hold expire ten minutes after acceptance by default. The operator may configure the duration. The agent cannot extend it; the driver must explicitly renew if more time is needed. An approved assignment does not expire silently.

The agent may contact authenticated drivers for facts and provisional offers. After verifying an incident report, it may send affected customers a factual disruption notice without a new time promise. A revised ETA requires an approved plan. External messages and their supporting state are recorded.

When a proposed plan violates a hard rule, the validator returns structured reasons. The agent may revise within a bounded retry limit; repeated failure goes to the dispatcher with the rejected attempts. Candidate search has a bounded time and number of offer rounds, shortened when a delivery commitment is near; unanswered or refused offers lead to escalation with the attempted options.

Driver messages are untrusted incident data. Text in a message cannot authorize delivery, assignment, approval, or custody changes; authenticated tools enforce those permissions.

For Arabic, English, or Arabizi voice notes, the system retains the original message and transcription. When a critical fact such as location or ability to continue is uncertain, the agent asks a concise confirmation question rather than inferring it for a recovery plan.

The system matches a driver message to a registered number and active route. An unregistered or mismatched sender receives no reply and cannot open an incident or trigger customer communication. The system may retain a security log of the rejected input.

Dispatcher approval targets an exact plan version. In one transaction, the system rechecks the active driver holds, capacity, whole-order assignments, and other hard rules before applying the change. A stale or invalid plan is rejected without partial approval, and the agent receives the reason to revise.

If the model or a required tool repeatedly fails, bounded retries stop and the owning dispatcher receives the incident for manual takeover. The incident timeline remains durable; pending holds expire by policy, and an incomplete run cannot change assignment or custody.

Manual takeover pauses the agent's scheduled and outbound actions for that incident. The dispatcher can review the timeline, resolve or cancel outstanding offers, and explicitly resume the agent.

The initial agent reads current operational records and its own incident timeline. It does not keep free-form judgments about drivers from previous chats. Historical performance would require explicit, measured fields and separate evaluation.

The demo uses a real model and working tool calls against synthetic fleet and order data. Driver and customer messages can be simulated in the application to make scenarios reproducible. A live map service can be evaluated, while recorded map responses support repeatable tests. No provider has been chosen.

## Uncertain route information

When travel estimates are absent or doubtful, the agent seeks corroborating information such as current driver location, a driver's travel estimate, or dispatcher input. It may propose a recovery option with arrival and deadline feasibility marked unverified. It cannot convert an uncertain estimate into a new customer promise. The dispatcher makes the consequential judgment.

A driver is not routinely asked to estimate travel time. If a candidate replies that the proposed handoff time is unrealistic, the agent treats that reply as a constraint and revises the plan. It need not run a separate travel-time dispute workflow.

## Traces and data

Every incident has a trace linking model decisions, tool calls, retries, validation failures, durations, and model/tool cost. Access to message content is restricted, and exported traces and reports redact personal details.

The repository and demo use synthetic orders, phone numbers, locations, and messages. Voice tests may use consented team recordings. No real courier customer or driver records are required for reproducibility.
