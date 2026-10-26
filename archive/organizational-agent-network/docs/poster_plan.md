# Poster plan and defense notes

The poster presents the **Organizational Agent Network** as a proposed application-oriented course project. A working demo is not required for this poster stage. This is a content plan, not a claim that the system has been built or evaluated.

## Core pitch

People lose attention finding current information, chasing status, and routing decisions through messages and meetings. We propose a direct route for current authorized facts, plus personal and organizational agents for unresolved requests, coordination, and human decisions. We will test whether this reduces agent calls and human interruptions per correctly resolved request without sacrificing accuracy, freshness, privacy, or accountability.

## Required poster sections

| Course section | Proposed content | Evidence status |
|---|---|---|
| Problem | Fragmented internal information and coordination across people, projects, and departments | Vendor workplace studies motivate the problem; organization-specific demand remains unvalidated |
| Users and current workflow | Organization members, managers, and project owners; search, messaging, meetings, and approval chains | Workflow model drafted; no interviews conducted |
| Agentic justification | Requests require dynamic source selection, inter-agent information exchange, negotiation, and escalation across separate principals | Design argument; must later be tested against simpler baselines |
| Architecture | Direct authorized lookup, personal/context agents for unresolved cases, governed exchange, human approvals | Conceptual design in [system design](system_design.md) |
| Success criteria and evaluation | Correct authorized resolution, zero-agent direct answers, calls and interruptions per resolution, freshness, privacy, time, and cost; compare baselines | [Evaluation plan](evaluation_plan.md) prepared; no measured results yet |
| Real-world constraints | Privacy, delegation, record upkeep and staleness, cost/latency of agent hops, integration access | Initial threat/failure analysis prepared |
| AgentOps, reliability, security | Cross-agent traces, versioned sources, policy checks, bounded retries/hops, failure matrix, malicious-input tests | Planned, not implemented |
| Pilot evidence or preliminary results | Worked scenario or small feasibility study that explicitly distinguishes observed facts from hypotheses | To prepare; do not invent agent performance |
| Roadmap | Research and scenario specification → bounded prototype → baselines and held-out evaluation → authorized real-user feedback if feasible | Proposed stages |

The course announcement in the repository requires these sections. The final project additionally requires a live demo, evaluation suite/results, traces/metrics, failure and threat analysis, API/architecture docs, and reproducibility; those are later deliverables.

## One diagram to anchor the poster

Show a request moving through the network, rather than only an organization chart:

```mermaid
flowchart LR
    H[Person asks or initiates] --> F[Personal request endpoint]
    F --> Gate{Authorized?}
    Gate -->|No| Refuse[Explain refusal]
    Gate -->|Yes| Record{Current exact record?}
    Record -->|Yes| Answer[Direct answer; zero agent calls]
    Record -->|No| PA[Personal agent]
    PA --> CA[Relevant context agent if needed]
    CA --> Peer[Ask authorized peer agent if needed]
    Peer --> Resolve{Peer can answer or negotiate?}
    Resolve -->|Yes| Result[Verified response]
    Resolve -->|No| Human[Ask person with knowledge or authority]
    Human --> Decision[Record verified outcome]
    Answer --> H
    Result --> H
    Decision --> H
```

The caption should explain that every agent hop is checked against the original requester's permissions; the diagram omits repeated policy checks for clarity. A personal agent may also resolve an unanswered request locally without contacting a context agent.

## Questions to be ready to answer

**Why more than one agent?** Personal and shared-context agents represent different principals with different knowledge, goals, and authority. The comparison with a permission-aware central assistant tests whether that separation is useful.

**Why not enterprise search or existing copilots?** Search and specialized workplace agents already exist. Our proposed contribution is a governed protocol for separate principals to exchange bounded information, coordinate commitments, and escalate only when needed. See [landscape](research/landscape.md); do not claim to invent workplace agents or agent-to-agent communication.

**Why would people trust it?** Answers identify approved sources and versions; permission and approval checks are deterministic; uncertain or disputed states remain visible; every consequential action is attributable and reviewable.

**Why won't this waste model calls?** Exact, current, authorized facts take a deterministic direct path. Only requests needing interpretation or coordination activate agents. Calls per correct resolution are measured.

**What if employees do not update records?** Integrations capture changes from existing systems; agents request narrow steward confirmations when needed. Stale or unconfirmed facts are marked as such, and the burden of keeping records current is measured.

**Will it fit all companies?** The model is configurable across organizational shapes, but no one implementation can promise universal fit. Test at least two different synthetic organizational structures and state the limits.

**How will you know it helped?** Compare correct authorized resolution and human interruption burden against search/fixed routing and a central assistant using the same facts and permissions. Also report failures, latency, and cost.

**Does the CEO agent see everything?** No. Decision authority and information access are separate. A senior title does not automatically authorize disclosure of a person's private data.

## Four-day preparation path

### Decisions both partners make together

Before parallel work, agree on one sentence describing the problem and benefit, the first user, the three scenarios that will appear in the poster, and what counts as a successful request. Agree on the direct-answer rule, what personal agents may disclose or commit to, and the condition that requires a human. These choices determine both the architecture and the evaluation; separate drafts would otherwise conflict. Both partners must be able to defend them.

### Parallel ownership

| Lead | Owns the first draft | Concrete handoff | Review by the other partner |
|---|---|---|---|
| Partner A: problem and evidence | Problem/current workflow, target users, landscape comparison, preliminary scenario evidence, poster wording | Update [project brief](project_brief.md), relevant [research note](research/landscape.md), and [poster draft](poster_draft.md); attach citations and label observations versus hypotheses | Check whether the problem really requires the proposed agents and whether claims exceed evidence |
| Partner B: system and safeguards | Agent boundaries, direct-first routing, record upkeep, message/authority rules, failure and security cases | Update [system design](system_design.md); provide one legible architecture figure and three traced scenarios | Check that the design serves the user workflow and does not introduce needless calls or interruptions |
| Joint: evaluation | Baselines, held-out cases, success metrics, and what would falsify the idea | Co-review [evaluation plan](evaluation_plan.md); Partner A writes the final wording and Partner B checks that each measure can actually be produced by the design | Both sign off before it goes on the poster |

Only one person edits the final A0 layout at a time. The other reviews a rendered preview for meaning, citations, missing sections, and readability. The existing [mock PDF](../output/pdf/organizational_agent_network_a0_mock.pdf) is a layout starting point; it still needs explicit pilot/preliminary-evidence and roadmap content before submission.

### Sequence and checkpoints

1. **Day 1 — lock the spine:** Spend 60-90 minutes together on the shared decisions above. Then divide the first drafts. Do not polish the poster yet.
2. **Day 2 — cross-review:** Exchange the two drafts and scenario traces. Resolve contradictions between the problem, direct-answer path, permissions, and evaluation. Freeze the core claim and diagrams by the end of the day.
3. **Day 3 — integrate:** One layout editor assembles the poster. Add the required preliminary-evidence and roadmap sections, source citations, and a clear label that performance is not yet measured. The other partner checks every poster section against the course brief.
4. **Day 4 — defend and finalize:** Each partner gives the pitch alone, then challenges the other's assumptions. Revise only weaknesses revealed by the rehearsal. Check the A0 PDF at full print size and arrange printing or digital submission.

Avoid parallel edits to the same file in the four-day window. Each handoff is a short written claim, evidence or diagram, and open question, so the integrator can use it without reconstructing the author's reasoning.
