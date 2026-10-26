# Project brief: Organizational Agent Network

## One-sentence concept

A permissioned network of personal and shared-context agents resolves routine internal requests across an organization and brings people only the information, clarification, or decisions that require their attention.

**Status:** proposed course project. “Organizational Agent Network” is a descriptive working title, not the final product name.

## Problem and users

The primary user is any organization member whose work depends on information or coordination from other people and teams. A secondary user is a manager responsible for decisions across several work contexts. The system should be configurable for different industries rather than encoding one company's process.

The current workflow often requires a person to guess whom to ask, search several records, send messages, wait for replies, and possibly schedule a meeting to discover a fact or obtain a decision. Published workplace surveys give evidence that search and communication consume attention, but do not establish demand for this particular system; see [landscape research](research/landscape.md). The project must test the claimed benefit rather than assume it.

The target improvement is **less human coordination effort per correctly resolved request**. “Resolved” includes a justified answer, an authorized completed action, an explicit refusal, or escalation to a person who can provide missing knowledge or approval. A fast but incorrect answer is a failure.

## Organizing idea

Every onboarded person has a [Personal Agent](../CONTEXT.md) with explicitly delegated authority. Shared [Work Contexts](../CONTEXT.md)—projects, teams, departments, processes, or approved knowledge collections—can have context agents. An authorized request is answered directly from an approved, current record when possible; only unresolved requests activate agent reasoning or agent-to-agent exchange. Each agent may inspect only its authorized sources and may disclose only what the requester is permitted to receive. The system retains the original requester, evidence, authorization decisions, and outcome throughout the exchange.

The model is **industry-neutral by construction, not proven universal**. Roles, contexts, sources, and authority rules are configuration. The same core should handle distinct organizations in evaluation; organization-specific integrations are adapters.

## Representative workflows

### 1. Find a current answer

A person asks whether a deliverable has been approved. If a current authoritative status record contains that exact fact and the requester may view it, the system returns the answer with its version and source without activating any agent. A current “pending” status is also a direct answer. If the record is missing, stale, or ambiguous, the person's agent investigates through the owning project context. A discussion without approval cannot be treated as a decision.

### 2. Exchange information without interrupting owners

A project agent needs the status of a dependency owned by another team. It sends a bounded request to that team's agent. The receiving agent returns a status derived from an approved record or a status its owner explicitly allowed it to share. If no reliable status exists, it asks its owner a narrow question. The requester receives the answer, source, and freshness information.

### 3. Coordinate a change

One work context proposes a changed commitment that affects another. Context and personal agents exchange offers and counteroffers within delegated constraints. Deterministic validation checks feasibility and authority. Affected people approve any consequential commitment before it becomes official.

### 4. Route an unresolved decision

Agents gather the relevant facts and alternatives, identify the actual decision authority, and deliver one concise decision request. The resulting decision becomes a source record and is communicated only to affected people and contexts.

### 5. Share a relevant change proactively

When an approved decision or record changes, a context agent identifies which commitments and work contexts it affects. It sends bounded updates to the appropriate personal agents. Each personal agent applies its owner's attention preferences: urgent changes reach the person promptly, routine updates can appear in a digest, and irrelevant updates stop at the agent. The system records who was informed and why, so reducing interruptions does not silently hide important changes.

## Why agents are appropriate

The path for a request is not always known in advance. An agent may need to identify the right context, search a record, assess whether the record is sufficient, ask another agent, revise its route after a refusal, and decide when a person is needed. Different personal agents have separate private information, delegations, and objectives. The agent-to-agent exchange is valuable when it resolves a request without requiring all people to disclose their information to one assistant.

Access control, direct record lookup, schema validation, source version checks, commitment state changes, and final writes remain deterministic. People retain decisions they have not delegated and can inspect or revoke their agent's authority. The system minimizes agent calls subject to correct, current, authorized results. The evaluation must compare this design with simpler search, routing, and centralized-assistant baselines; added agents are justified only if they improve outcomes enough to offset added latency and cost.

This depends on record quality. Integrations should capture updates from existing task, document, and decision systems; employees should confirm facts only when no reliable system record exists or a decision requires their authority. Agents can draft a record update for one-click confirmation, but cannot silently promote an inference from conversation into an approved fact. Each important record has a steward and freshness rule; unanswered or overdue updates remain visibly unknown or stale.

## Scope for the course implementation

The **system vision** covers organization-wide communication. The **evaluated implementation** should include a small synthetic organization with multiple people, at least two shared contexts, different permissions, and cases across the five workflows above. It should demonstrate independent personal and context agents, a shared authorization service, source-backed answers, human escalation, selective updates, and auditable traces. Event-driven agents need not be continuously running processes.

The course implementation is not an HR evaluation tool, employee surveillance system, autonomous manager, or replacement for human conversation. It does not silently infer commitments from informal chat, expose a person's private data to a manager by default, or make hiring, compensation, or disciplinary decisions. Real-company deployment and a claim of universal fit remain outside the initial scope.

## Unresolved design questions

1. Which source types should the first implementation support: documents, task records, decisions, or messages? Start with the smallest set that exercises the five workflows.
2. What can a person pre-authorize their agent to share or commit to, and for how long?
3. How are conflicting but apparently authoritative records ranked, and who resolves them?
4. Which requests should interrupt a person immediately, and which may wait for a digest?
5. How should the system express a negative result: unknown, unauthorized, stale, disputed, or declined?
6. Which records can be updated automatically from an existing system, and which require a steward's confirmation?

These are explicit decisions for the next design iteration, not hidden assumptions.
