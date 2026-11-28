# How production LLM agents are split into parts: single agent vs workflows vs planner/executor vs multi-agent

Research date: 2026-11-28. All sources are 2024-2026 unless marked. "Measured" means numbers from a benchmark, ablation or production metric; "opinion" means practitioner guidance without published numbers.

## Q1. What do leading teams recommend about single vs multi-agent, and workflows vs agents?

### Takeaway
Every major vendor's guidance says the same thing: start with one agent (one model in a loop with tools and one coherent context), and split only when there is a specific, measured reason. Split for parallel *reading* (research, search, review). Do not split the work of *deciding and acting/writing*. Deterministic workflows are recommended when the steps are known in advance. Agents are recommended when the path is open-ended and the model can be trusted, inside guardrails.

### Cited Findings
**Anthropic, "Building effective agents" (Dec 19, 2024; opinion plus production experience)**
- Defines *workflows* as LLMs and tools run along fixed, code-defined paths. *Agents* are the LLM directing its own steps and tool use. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- Workflow patterns: prompt chaining (with programmatic "gates" between steps), routing, parallelization (sectioning / voting), orchestrator-workers, evaluator-optimizer. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- Advice: find the simplest solution and add complexity only when it clearly improves results. Agents trade cost and latency for task performance. Workflows suit well-defined tasks; agents suit open-ended problems where the steps can't be predicted. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- Core principles: keep the design simple, make planning steps visible, and invest in the agent-computer interface (tool docs, "poka-yoke" tool arguments). In their SWE-bench agent they spent more time on tools than on the overall prompt. Requiring absolute file paths removed a class of errors. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- Names customer support as a natural agent use case (conversation plus actions such as order lookup and refunds, with clear success measures). — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- Warns that frameworks hide the prompts and responses, which makes debugging harder. Recommends starting from direct API calls. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)

**Anthropic, multi-agent research system (Jun 13, 2025; measured internally)**
- Their orchestrator-worker setup (Opus 4 lead, Sonnet 4 subagents) beat single-agent Opus 4 by 90.2% on an internal *research* eval. — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- Explicit poor fit: "domains that require all agents to share the same context or involve many dependencies between agents". Most coding is named as an example, because agents are not yet good at real-time coordination and delegation. — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)

**OpenAI, "A practical guide to building agents" (2025; opinion from customer deployments)**
- "Maximize a single agent's capabilities first." More agents add complexity and overhead; "often a single agent with tools is sufficient". — [OpenAI guide PDF](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- Manage complexity without multi-agent by using *prompt templates*: one flexible base prompt with policy variables instead of many separate prompts. — [OpenAI guide PDF](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- Split only when (a) prompts have many if-then-else branches that templates can't handle, or (b) there are many *overlapping* tools. Some teams handle more than 15 distinct tools well; others struggle with fewer than 10 that overlap. Try clearer tool names and descriptions before splitting. — [OpenAI guide PDF](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- Two multi-agent shapes. *Manager* (agents as tools): one agent keeps control and synthesis, described as keeping context and control. *Decentralized handoffs*: control moves one way to another agent along with the conversation state. — [OpenAI guide PDF](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- An agent is defined as an LLM running a loop until an exit condition (a final-output tool, a reply with no tool call, an error, or max turns). — [OpenAI guide PDF](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

**Cognition, "Don't Build Multi-Agents" (Walden Yan, Jun 12, 2025; opinion from building Devin)**
- Two principles: share context and full agent traces, not just individual messages; and actions carry implicit decisions, so conflicting decisions give bad results. — [Cognition](https://cognition.com/blog/dont-build-multi-agents)
- The default they recommend is a single-threaded linear agent. For very long tasks, add a model that compresses history into key details, events and decisions. They admit compression "is hard to get right". — [Cognition](https://cognition.com/blog/dont-build-multi-agents)

**Cognition, "Multi-Agents: What's Actually Working" (Apr 22, 2026; partly measured)**
- Narrower rule: multi-agent works best "when writes stay single-threaded". Extra agents should add intelligence, not actions. Read-only subagents are the most common working setup. — [Cognition](https://cognition.com/blog/multi-agents-working)
- What works: a reviewer agent with *clean* context. Devin Review finds about 2 bugs per PR, about 58% of them severe. Giving the reviewer the shared context first worked worse than a clean start. Also a "smart friend" stronger model, which works best when it gets a full context fork. Unstructured swarms are called mostly a distraction; the preferred shape is "map-reduce-and-manage". — [Cognition](https://cognition.com/blog/multi-agents-working)
- Failures seen: managers without enough context give over-prescriptive or wrong instructions. Children don't report back reliably. Agents assume they share state when they don't. A weak primary model doesn't know when to escalate. — [Cognition](https://cognition.com/blog/multi-agents-working)

**LangChain, "How and when to build multi-agent systems" (Harrison Chase, Jun 16, 2025; opinion)**
- Reconciles Anthropic and Cognition. Both say context engineering is the central problem. Read-heavy systems are easier than write-heavy ones, because parallel writes conflict. Anthropic's system leaves synthesis to one agent. — [LangChain](https://www.langchain.com/blog/how-and-when-to-build-multi-agent-systems)
- Calls context engineering effectively the #1 job of agent engineers. The LangChain docs frame multi-agent design as deciding what information each agent sees, and note that a single agent often suffices. — [LangChain](https://www.langchain.com/blog/how-and-when-to-build-multi-agent-systems); [LangChain docs](https://docs.langchain.com/oss/python/langchain/multi-agent)

**Google ADK (docs, 2025-2026)**
- ADK offered deterministic "workflow agents" (Sequential, Loop, Parallel), which do not consult a model to choose execution order and so run predictably. These templates are now marked deprecated, replaced by graph-based and dynamic workflows. — [Google ADK docs](https://adk.dev/agents/workflow-agents/)

**HumanLayer, "12-Factor Agents" (Dex Horthy, 2025; opinion)**
- Observes that most production "AI agents" are mostly deterministic code with LLM steps at key points. — [12-factor-agents](https://github.com/humanlayer/12-factor-agents)
- Factors include: own your prompts, own your context window, tools are just structured outputs, unify execution state and business state, launch/pause/resume, contact humans with tool calls, own your control flow, small focused agents, and make the agent a stateless reducer ((state, event) -> next action). — [12-factor-agents](https://github.com/humanlayer/12-factor-agents)

**Sierra (vendor claims, not independently verified)**
- The Agent SDK pairs declared goals with "deterministic guardrails" the agent cannot cross. Supervisor agents screen inputs and audit outputs, and can be switched from observe to intercept for high-risk topics. The stated aim is bounded error rates rather than perfect adherence. — [Sierra](https://sierra.ai/blog/enterprise-grade-agents)

### Inferences
- There is broad agreement: one agent owns the conversation and every write or action. Other model calls may be advisors, readers or checkers that report back to it. Nobody recommends splitting "decide" from "say" across separate calls for a conversational agent.
- OpenAI's split criteria (unmanageable branching, overlapping tools) are the only stated reasons to split a *conversational* agent. Both are first addressed by templating and better tool design, not by more calls.

### Gaps
- I did not find a Google "agents whitepaper" statement specifically comparing single vs multi-agent; the ADK docs I reached cover mechanics, not choice guidance.
- I did not read the full LangChain docs page on subagents, handoffs, skills and routers; only the summary.

## Q2. What is lost when decisions and wording are made by separate calls (decider -> writer)?

### Takeaway
The best direct evidence is Cognition's account of "edit-apply" models. A large model wrote a description of a change, and a small model applied it. The small model misread ambiguous instructions. The industry moved to one model that decides and acts in the same step. Multi-agent failure studies show the same mechanisms at scale: information withheld, peer input ignored, reasoning not matching the action, and lost history. All of them happen at the hand-off between calls.

### Cited Findings
- Edit-apply (2024 coding tools): a large model wrote markdown instructions and a small model rewrote the file. The small model often misread ambiguous instructions and made wrong edits. Today one model typically decides and applies the edit in a single action. — [Cognition](https://cognition.com/blog/dont-build-multi-agents)
- Flappy Bird example: subagents given the original task still produced mismatched parts (a Mario-style background, a bird that didn't fit). Copying the task text was not enough, because the real context includes the earlier turns and tool calls that shape how a task is read. — [Cognition](https://cognition.com/blog/dont-build-multi-agents)
- Vague briefs cause duplicated work and gaps. For example, two subagents researched the same supply chains while a third looked at the wrong year. Anthropic's fix is detailed briefs (objective, output format, tools, boundaries). — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- Relaying everything through a lead agent loses information. Anthropic has subagents write outputs to a filesystem and pass back lightweight references. — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- MAST (Berkeley; Cemri et al., Mar 2025, rev. Oct 2025; measured): 1,600+ annotated traces across 7 multi-agent frameworks (MetaGPT, ChatDev, HyperAgent, AppWorld, AG2, Magentic-One, OpenManus). Failure rates were 41% to 86.7%. Annotator agreement kappa = 0.88. — [arXiv 2503.13657](https://arxiv.org/abs/2503.13657); [HTML v3](https://arxiv.org/html/2503.13657v3)
  - System design: disobey task spec 11.8%, disobey role 1.5%, step repetition 15.7%, loss of conversation history 2.8%, unaware of termination conditions 12.4%.
  - Inter-agent misalignment: conversation reset 2.2%, failure to ask for clarification 6.8%, task derailment 7.4%, information withholding 0.85%, ignoring other agents' input 1.9%, reasoning-action mismatch 13.2%.
  - Verification: premature termination 6.2%, no/incomplete verification 8.2%, incorrect verification 9.1%.
  - The authors argue failures come from system design, not only model limits. Clearer ChatDev role specifications gave +9.4% success with the same model. A high-level verification step gave +15.6%. Prompt-only fixes were inconsistent. — [HTML v3](https://arxiv.org/html/2503.13657v3)
- Agents assume they share state when they don't. Managers that lack the details give bad instructions. — [Cognition 2026](https://cognition.com/blog/multi-agents-working)
- Sub-agents return condensed summaries of about 1,000-2,000 tokens. This is useful for exploration and is lossy by design. — [Anthropic context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

### Inferences
- A decider -> writer split has the same shape as edit-apply. The writer sees only the brief, not the conversation, the person's last words, the tone, or what was already asked. That is consistent with the symptoms listed for WASEL: messages that don't fit the moment, third-person phrasing (the brief is written *about* the reader, and the writer copies its point of view), repeated questions (the writer can't see they were already asked), and invented facts (the writer fills gaps the brief left). This is an inference, not a measured result for WASEL.
- Several WASEL symptoms map to MAST categories. Acting before approval and ignoring new events look like "unaware of termination conditions", "ignoring other agents' input" or "reasoning-action mismatch". Repeated questions look like "step repetition" or "loss of history".
- Clean-context separation helps for *reviewing* (Cognition's reviewer). It does not help for *producing* the conversational action. A checker call that reads the draft message with the full case context is consistent with the evidence. A writer that sees less than the decider is not.

### Gaps
- I found no published ablation that compares "one call decides and writes" with "decider + writer" for conversational message quality specifically. The evidence is analogous (edit-apply, multi-agent traces), not direct.

## Q3. When are deterministic workflows/state machines better than a free agent loop, and how do teams combine them?

### Takeaway
Use code for what must always hold: permissions and approval gates, irreversible actions, retry limits, termination checks, and verifying outcomes against the system of record. Let the model choose the next step and the wording *inside* those bounds. Leading teams combine the two by putting the agent inside guardrails, not by splitting its reasoning into many fixed stages.

### Cited Findings
- Workflows give predictability for well-defined tasks; agents give flexibility when the steps can't be predicted. Prompt chaining allows programmatic "gates" between steps. — [Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
- Rate each tool's risk (read vs write, reversibility, permissions, financial impact). Pause for checks before high-risk functions or escalate to a human. Human intervention is warranted when failure thresholds are exceeded or for high-risk actions (cancelling orders, large refunds, payments). — [OpenAI guide PDF](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- Guardrails as a layered defense: LLM-based checks, rules (regex, blocklists), and output validation. The Agents SDK runs guardrails optimistically, alongside the agent, and trips an exception on a violation. — [OpenAI guide PDF](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- Deterministic guardrails plus supervisor agents that audit outputs, with observe and intercept modes. — [Sierra](https://sierra.ai/blog/enterprise-grade-agents) (vendor claim)
- "Own your control flow": your code wraps the model's next-step decision, so you can pause, approve, or route certain intents (for example, waiting for human approval before a risky call). — [12-factor-agents](https://github.com/humanlayer/12-factor-agents)
- Measured: adding a high-level verification step improved ChatDev by 15.6%. Making the CEO role own termination contributed to a +9.4% gain. — [MAST HTML](https://arxiv.org/html/2503.13657v3)
- Measured (Jun 2024, older): τ-bench (Sierra) scores customer-service agents by comparing the final *database state* with the goal state. Function-calling agents reached about 61% pass^1 on retail and about 35% on airline, but pass^8 fell below 25% on retail. The same task succeeding 8 times in a row is rare. — [τ-bench arXiv 2406.12045](https://arxiv.org/abs/2406.12045)

### Inferences
- For WASEL, the hard rules belong in code as gates around one agent. Examples: no commitment to the merchant before manager approval, closing only when the company record shows Delivered, and caps on retries or follow-ups. They should not be prompt instructions spread across 14 calls. The agent proposes an action, and code refuses or holds it if a gate fails. This matches OpenAI's tool-risk ratings and 12-factor's control flow.
- τ-bench's measure (final database state plus what was told to the user, over repeated runs) is a close model for scoring WASEL: did the record reach Delivered, and was everyone told the right things, consistently across reruns.

### Gaps
- No source gives a quantitative threshold for "too many stage rules". OpenAI's "many if-then-else branches" is qualitative.

## Q4. How do teams structure an agent that must run over long time spans across many events?

### Takeaway
The recurring pattern is one agent per case or thread with durable state kept outside the model. Each new event (a message, a timer, a record change) wakes the agent. The agent reloads a compact case state (notes, progress file, structured record) plus recent history, acts, and writes the state back. Durable execution (resume from checkpoint) and compaction or notes are the standard tools. Splitting the case across many agents is not.

### Cited Findings
- Agents are stateful and errors compound, so resume from checkpoints rather than restarting. The lead saves its plan to memory because context beyond 200K tokens gets truncated. Long conversations summarize completed phases and store information externally. — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- Durable execution, meaning resuming from the point of failure, belongs in the orchestration layer. — [LangChain](https://www.langchain.com/blog/how-and-when-to-build-multi-agent-systems)
- Context rot: recall falls as the token count grows. Long-horizon work uses compaction (summarize, continue in a fresh window), structured note-taking (persistent notes reloaded later) and just-in-time retrieval through tools. Aim for the "smallest possible set of high-signal tokens". — [Anthropic context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Multi-session harness (Nov 26, 2025): an initializer session sets up a progress log, a feature list (all marked failing) and git. Each later session reads the progress and git log, checks the state, works on one item, commits, and updates notes. Failures they saw: trying to do everything at once, undocumented handoffs (later sessions guessed intent), premature "done", and items marked complete without real verification. — [Anthropic harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- Single-threaded agent plus a history-compression model for long tasks. — [Cognition](https://cognition.com/blog/dont-build-multi-agents)
- Stateless reducer: (state, event) -> (next action, new state), with state stored externally. Unify execution state with business state. Launch, pause and resume through simple APIs. Trigger from anywhere (messages, crons, webhooks). Contact humans through tool calls. — [12-factor-agents](https://github.com/humanlayer/12-factor-agents)

### Inferences
- A WASEL shape that fits the evidence: one case agent per problem order. On each event (a WhatsApp reply, the manager's decision, a timer, a status change), one model turn sees a compact case file: facts with sources, commitments, pending approvals, what was asked of whom, and open questions. It also sees the recent thread with that person and the new event, and the tools. It chooses an action *and* writes any message in the same turn. Code gates check approvals and facts before anything is sent. A separate clean-context checker may review the outgoing message.
- Anthropic's "premature completion" and "marked done without verification" failures parallel WASEL's need to close only on the company record. Verification should be a tool check against the record, not the model's belief.

### Gaps
- I found no published write-up of a production *messaging* agent (WhatsApp/SMS coordinating several outside people over days) describing its architecture in detail. The long-running evidence is mostly from coding and research agents.

## Q5. Measured comparisons between architectures

### Takeaway
The measured results agree. Multi-agent helps on parallel, decomposable, read-heavy tasks, largely because it spends more tokens. It hurts on sequential, tightly dependent tasks. WASEL's case flow (investigate -> agree -> approve -> follow through) is sequential and dependent.

### Cited Findings
- Google Research / MIT, "Towards a Science of Scaling Agent Systems" (arXiv Dec 2025; blog Jan 28, 2026). Single agent vs independent, centralized, decentralized and hybrid multi-agent, across 180 configurations, 4 benchmarks, and GPT, Gemini and Claude. Centralized multi-agent: +80.9% on parallelizable financial reasoning. Every multi-agent variant: -39% to -70% on sequential planning (PlanCraft). Independent agents amplified errors up to 17.2x; centralized up to 4.4x. Coordination overhead grows with tool count. A predictive model picked the best architecture for 87% of held-out configurations. — [Google Research blog](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/); [arXiv 2512.08296](https://arxiv.org/abs/2512.08296)
- The same paper reports diminishing or negative returns from coordination once single-agent baselines pass about 45%. This came from a search summary of the abstract; the blog page did not state it. — [arXiv 2512.08296](https://arxiv.org/abs/2512.08296)
- Anthropic: multi-agent +90.2% over single agent on internal research eval. Token usage alone explained about 80% of variance on BrowseComp. Multi-agent uses about 15x chat tokens; single agents about 4x. — [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)
- MAST: 41%-86.7% failure across 7 multi-agent frameworks; design fixes gave +9.4% and +15.6% (ChatDev). — [MAST HTML](https://arxiv.org/html/2503.13657v3)
- "When Single-Agent with Skills Replace Multi-Agent Systems and When They Fail" (Jan 2026). A multi-agent system can be compiled into one agent choosing from a skill library. Preliminary results show competitive accuracy with lower tokens and latency. Selection accuracy collapses suddenly past a critical library size, driven more by how similar the skills are than by their number. Hierarchical routing helps. — [arXiv 2601.04748](https://arxiv.org/abs/2601.04748). A search summary cited about 54% fewer tokens and about 50% lower latency; the abstract I read gave no figures, so treat these as unverified.
- Follow-up (Apr 2026, arXiv 2604.01608): an adaptive single agent with skills reportedly matched or beat the original multi-agent systems at 1.4-8x lower cost and up to 15x lower latency. This is from a search summary only; I did not read the paper. — [arXiv 2604.01608](https://arxiv.org/html/2604.01608v1)
- Cognition production metric: a clean-context reviewer finds about 2 bugs per PR, about 58% severe. — [Cognition 2026](https://cognition.com/blog/multi-agents-working)
- τ-bench (2024, older): single function-calling agents are inconsistent across reruns (retail pass^8 below 25%). — [τ-bench](https://arxiv.org/abs/2406.12045)

### Inferences
- WASEL's 14 calls are a fixed pipeline of specialist calls, not a parallel multi-agent system. But the measured downside of splitting (fragmented reasoning on sequential tasks, and errors passing from one call to the next) applies to any hand-off chain on a sequential task. The Google result is the closest measured analogue.
- The "skills" papers suggest a migration path. Turn the 14 prompts into skills or instruction sections loaded into one agent as needed. Watch for the selection cliff if many skills overlap; WASEL's skills are few and distinct, so the risk is probably low.

### Gaps
- No benchmark I found tests multi-party, multi-day coordination agents (several humans, approvals, external record). τ²-bench and similar may be closer, but I did not research them in this pass.
- Exact figures for 2601.04748 and 2604.01608 are unverified (abstracts or search summaries only).
