# Poster copy draft — working title

**Organizational Agent Network: Permissioned agents for internal communication and coordination**

> Draft for discussion with the project partner. Do not submit until the preliminary-evidence section is completed and all claims are checked.

## Problem and users

People in an organization repeatedly search for current information, ask colleagues for status, and route decisions through messages or meetings. The relevant answer may exist in a document, a project record, or another person's knowledge, but the requester may not know where to look or whom to interrupt. Microsoft's [2023 Work Trend Index](https://info.microsoft.com/rs/157-GQE-382/images/SREVM16705-CNTNT.pdf) reports substantial time spent on workplace communication and difficulty finding information. This motivates the problem; it does not prove that our proposed system will help.

**Target users:** organization members, project and process owners, managers, and decision-makers in any industry where work crosses people and contexts. The first implementation models a small synthetic organization. Industry-neutral fit is a design goal to evaluate, not an established result.

## Proposed system

Each person has a personal agent governed by that person's delegation. Projects, teams, departments, and approved knowledge collections may have shared context agents. A current, authorized record answers an exact factual request directly, without an agent call. Only unresolved requests activate agents to interpret, find the right context, exchange bounded requests, or ask a person a narrow question. Verified changes can also trigger selective updates to affected people.

**Example:** An employee asks whether a deliverable is approved. If a current decision record says “approved” or “pending” and the employee may view it, the system returns that status with its source and version. If the record is missing, stale, or disputed, the employee's agent investigates and may ask the responsible person's agent. No agent converts an informal discussion into an approved decision.

## Why multiple agents?

Personal and context agents represent different principals with different information, responsibilities, and authority. Resolving a request may require dynamic routing, evidence gathering, a bounded exchange between agents, a counteroffer, or escalation when the answer is uncertain. A deterministic policy service controls reads, disclosures, and writes; people approve consequential commitments. The project tests whether this separation improves outcomes compared with permission-aware search and a central assistant. More agents are justified only if that comparison supports them.

## Architecture

```mermaid
flowchart LR
    H[People] --> F[Personal request endpoints]
    F --> Policy[Authorization]
    Policy --> R[Current record lookup]
    R -->|Exact answer| H
    R -->|Unresolved| PA[Personal agents]
    PA <--> G[Governed exchange]
    G <--> CA[Project, team, and department agents]
    G <--> KA[Knowledge context agent]
    G --> Policy
    CA --> Records[(Approved records and tools)]
    KA --> Records
```

## Success criteria and evaluation

Compare the agent network against (1) permission-aware search plus fixed routing and (2) a central assistant using the same facts, access rules, and tools. Synthetic organizations will contain different structures, source records, permissions, and labeled requests. Test direct answers, missing and conflicting evidence, cross-context coordination, selective updates, and prohibited disclosure. Measure correct authorized resolution, zero-agent direct-answer rate, agent calls and human interruptions per correct result, record freshness and maintenance burden, escalation quality, latency, and cost. Report failures and held-out results, not only successful examples.

## Constraints, AgentOps, and safety

The main constraints are privacy, delegated authority, record freshness and upkeep, agent-hop latency and cost, and reliability of external tools. Existing systems provide change events where possible; employees confirm proposed record updates when a reliable source is absent or their authority is required. Unconfirmed facts become stale when their confirmation window expires; a silent unreported change remains a residual risk. Every request needs a trace of its direct or agent route, policy checks, evidence, tool calls, approvals, errors, and final outcome. Consequential changes require approval and post-write verification. Test stale records, missed updates, prompt injection, revoked permissions, unavailable tools, and unauthorized requests.

## Preliminary evidence — complete before printing

- **Problem evidence:** cite the original workplace studies and their methodology, with the caveat that they do not validate this solution.
- **Landscape:** document existing enterprise search and agent products. The [research note](research/landscape.md) identifies capabilities already offered by Microsoft, Slack, and Atlassian, so the poster must not claim that workplace agents or agent-to-agent connections are new.
- **Scenario study:** add a labeled, worked request in a small synthetic company. Show the original question, which agents are allowed to see which facts, where a simple answer succeeds or fails, and the exact point requiring human input. This is design evidence, not measured agent performance.
- **Results:** leave quantitative performance claims blank until an actual experiment is run.

## Roadmap

1. Specify source records, delegations, message contracts, and synthetic organizational scenarios.
2. Implement a bounded agent network, policy gateway, human review, and cross-agent tracing.
3. Run baselines, held-out scenarios, failure tests, and cost/latency analysis.
4. Seek authorized real-user feedback if feasible; revise claims based on observed limits.
