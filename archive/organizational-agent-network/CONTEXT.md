# Organizational Coordination Context

This glossary defines the people, shared contexts, and authority boundaries represented in the proposed organizational agent network.

## People and authority

**Person**:
A human member of an organization who owns their decisions, private context, and delegated authority.
_Avoid_: User, resource

**Personal Agent**:
The software representative of one person, operating only within that person's delegation and information access.
_Avoid_: Employee bot, digital employee

**Employee Agent (E#.A)**:
The personal agent of an employee, including a project manager or department head. One employee retains one representative across their authorized project memberships.

**Delegation**:
An explicit, revocable permission from a person or organizational authority for an agent to perform a class of actions on its behalf.
_Avoid_: Blanket consent, implied permission

**Decision Authority**:
The right to approve a particular commitment or change within an organizational scope.
_Avoid_: Seniority

## Shared work

**Work Context**:
A bounded shared area of work, such as a project, team, department, or process, with participants and access rules.
_Avoid_: Room, workspace

**Context Agent**:
An agent representing a work context and its authorized shared state, rather than an individual person.
_Avoid_: Manager bot, company brain

**Project Agent (P#.A)**:
A context agent representing one project's shared work and authorized state.

**Department Agent (D#.A)**:
A context agent representing one department's shared responsibilities and coordination across projects.

**Source Record**:
An approved document or system record that can support a factual answer, with an accountable steward, version, access scope, and freshness status.
_Avoid_: Anything retrieved, chat memory

**Record Steward**:
The person or work context accountable for confirming that a source record reflects the current state of work.
_Avoid_: Whoever last edited it

**Commitment**:
An accepted responsibility, deadline, or action assigned to a person or work context.
_Avoid_: Suggestion, tentative plan

## Communication

**Request**:
A directed need for information, coordination, action, or decision, with an originator and purpose.
_Avoid_: Chat message

**Answer**:
A response to an information request that states its supporting source or the person who confirmed it.
_Avoid_: Guess, summary

**Proposal**:
A suggested change or commitment that has no effect until the required authority approves it.
_Avoid_: Decision

**Escalation**:
Transfer of an unresolved request or proposed action to a person or context with the required knowledge or authority.
_Avoid_: Forwarding everything upward

**Notification**:
Information delivered to a person because a change materially affects their work or because they requested it.
_Avoid_: Broadcast
