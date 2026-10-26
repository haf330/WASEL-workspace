# Department, project, and employee model

Working design. The organizational structure below is agreed; the operating rules are recommendations for discussion.

## Agreed structure

- A company contains departments; this design initially describes one department.
- Each department has one Department Agent (D#.A) and multiple projects.
- Each project has one Project Agent (P#.A) and participating employees.
- Each employee has one Employee Agent (E#.A), including employees participating in multiple projects.
- Employee work folders supply evidence; projects maintain shared authoritative records. The rules for promoting evidence into those records remain to be agreed.

## Recommended responsibilities

| Agent | Represents | Responsibilities |
|---|---|---|
| Employee Agent | One person, including a manager or department head | Follow delegated goals, retrieve permitted work evidence, answer permitted questions, seek information, propose updates, track requests, and negotiate within delegated limits |
| Project Agent | A shared project | Maintain project state through validated tools, identify missing or conflicting information, coordinate participants and dependencies, follow up on unresolved requests, and propose project changes |
| Department Agent | A shared department | Coordinate issues spanning projects, maintain department policies and approved aggregate state, identify cross-project dependencies, and prepare proposals concerning priorities or capacity |

An agent is a logical identity with scoped state and tools, activated when needed. Shared retrieval, authorization, event detection, and audit are services; they do not require additional agents.

The organizational hierarchy is not a mandatory communication route. Authorized requests may go directly to a source record or a relevant agent. The Department Agent is not required for ordinary project communication, and the Project Agent is not required for every employee exchange.

## Recommended authority model

A project manager is a person with an Employee Agent and a project-scoped management role. The Project Agent represents shared project interests and records; it does not inherit the manager's entire personal context. A person may manage Project 1 and contribute to Project 2. Department heads follow the same model with department-scoped authority.

Record four separate permissions: read information, disclose information, propose changes, and approve or execute changes. A manager's title alone does not determine all four. Organizational policy grants authority; delegation specifies which parts an agent may exercise.

Suggested initial approval rules:

- Employees may confirm their own task progress and publish routine status under project policy.
- A designated reviewer approves a deliverable where review is required.
- A project manager approves changes to project commitments within their assigned authority.
- A department authority resolves cross-project priority or capacity decisions outside individual project mandates.
- Agents may execute explicitly delegated actions after deterministic policy validation; proposals outside delegation require human approval.

These rules are examples, not a claim that every company uses identical roles.

## Recommended information model

**Employee work evidence:** selected authorized folders and connected work systems, partitioned by project and access scope. Drafts, notes, and inferred progress remain evidence, not automatically approved facts. Project boundaries must also apply to derived summaries and request history.

**Project records:** a governed collection of canonical task states, deliverable versions, decisions, responsibilities, and commitments. Each record has a steward, source reference, version, publication or approval status, access policy, and last confirmation time. The Project Agent helps maintain this collection; its conversational memory is not the source of truth.

**Department records:** department policies, authorized capacity and priority decisions, and summaries linked to project records. Summaries retain source versions and are invalidated when those versions change. Department records do not silently replace project facts.

Prefer references to existing authoritative systems over copying records into competing stores. A published employee status can be authoritative as an employee report without constituting reviewer approval or a new delivery commitment.

## Recommended update lifecycle

1. A connector detects a change in an authorized source, or a person supplies an update.
2. Deterministic updates from an authoritative structured system can synchronize directly under policy. Interpretation of unstructured files may activate the Employee Agent to propose a factual update.
3. The relevant steward confirms the proposed fact where required. Only changes requiring additional authority go to a manager or reviewer.
4. A validated write publishes a versioned record, invalidates derived answers, and emits a change event. The Project Agent activates only if reasoning or coordination is needed.
5. Relevant agents may assess the impact and notify affected people according to attention and disclosure policies.
6. Expired, disputed, or superseded records become ineligible for an unqualified direct current answer.

A file named “final” does not establish approval. A changed document does not by itself prove a task is complete. Unreported real-world changes remain a limitation.

## Example: from evidence to coordination

An employee edits a deliverable. Their Employee Agent proposes “ready for review,” and the employee confirms. The published task status changes, but the deliverable remains unapproved. The responsible reviewer later approves a specific version through an authorized workflow.

An authorized colleague asking for that approval status receives the current record directly without activating the Project Agent. If the colleague instead asks whether several dependencies permit an earlier handoff, their agent checks available records, seeks only missing information from relevant agents, and prepares a feasible proposal. Participants can accept within delegated bounds; changes to shared commitments go to the appropriate decision authority. The approved outcome is recorded so future questions can use the direct path.

## Next decisions to agree

1. Which record types can employees publish themselves, and which require review?
2. Which actions can agents perform autonomously, with what limits?
3. Which events activate project or department coordination?
4. Who owns unresolved or conflicting records, and when do they expire?

These decisions should be fixed before expanding the architecture or updating the poster.
