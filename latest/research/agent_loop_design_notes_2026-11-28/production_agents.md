# Production customer-support and operations agents: architecture, procedures, guardrails, evaluation and lessons

Scope note: almost every detailed source here is the vendor's own blog, docs or a partner case study (marketing or self-reported numbers). Independent evidence is limited to press reporting (Klarna, Cursor), Sierra's peer-reviewed tau-bench paper, and conference talk abstracts. No source found describes a production agent that coordinates several parties (drivers, merchants, managers) over days; the closest material is customer-support agents that hand off to humans. Date marks: all sources are 2024-2026 unless marked.

## Q1. How are the main production systems built? (Sierra, Intercom Fin, Decagon, Klarna, Ada, Salesforce Agentforce, Airbnb, DoorDash, Uber, logistics)

### Takeaway
Every mature vendor converged on the same shape: a model-driven conversation loop wrapped by (a) natural-language procedures written like training notes for a new hire, (b) code or deterministic checks for any action or rule that must never break, (c) separate checker/supervisor models on outputs, and (d) versioned releases tested by simulated conversations. Single-model, single-prompt agents are described by the vendors themselves as unreliable.

### Cited Findings
**Sierra (Agent SDK / Agent OS)**
- June 2024: developers declare goals (e.g. "help a customer return an order") plus deterministic guardrails the agent cannot cross (e.g. returns only within 30 days); business-critical moments such as processing an order are enforced by deterministic safeguards — [Sierra, Agent Development Life Cycle](https://sierra.ai/blog/agent-development-life-cycle)
- Agent SDK is declarative, built from composable "skills" holding procedural knowledge, abstracted from the LLM so models can be swapped without code changes — [Sierra ADLC](https://sierra.ai/blog/agent-development-life-cycle)
- Each release is an immutable snapshot of code, prompts, model versions and a copy of the knowledge base; instant rollback and A/B testing of releases — [Sierra ADLC](https://sierra.ai/blog/agent-development-life-cycle)
- Agents are "governed by supervisory LM models" for consistency (June 2024) — [Sierra, benchmarking AI agents](https://sierra.ai/blog/benchmarking-ai-agents). Later Sierra writing says every production agent is managed by several supervisory agents, each scoped and evaluated separately, and supervisors can steer subtly (e.g. away from a competitor's product) instead of ending the chat — reported via search summary of [Sierra, enterprise-grade agents](https://sierra.ai/uk/blog/enterprise-grade-agents) (not fetched in full)
- Dec 2025: agents are assembled from "15+ frontier, open-weight, and proprietary models"; one model for everything forces trade-offs of speed vs accuracy vs tone; automatic failover between equivalent models when a provider degrades — [Sierra, constellation of models](https://sierra.ai/blog/constellation-of-models)

**Intercom Fin**
- Fin AI Engine stages: refine the query, generate, validate accuracy, optimize — [Intercom help: Fin AI Engine](https://www.intercom.com/help/en/articles/9929230-intercom-s-patented-ai-engine). OpenAI's case study lists vector search, custom chunking, custom rerankers, refine, generate, validate — [OpenAI: Intercom](https://openai.com/index/intercom)
- Custom retrieval and reranker: replaced Cohere Rerank-v3.5 with a ModernBERT-large reranker trained on 400k real Fin queries (16M pairs, LLM-labelled); Intercom reports better answers and 80% lower reranker cost — [fin.ai research: reranker](https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/) (from excerpts)
- "Procedures" (closed beta Oct 2025): natural-language steps plus Conditions (natural language or Python), if/else branching, code for strict rules (eligibility, date calculations, record updates), sub-procedures, data connectors/MCP — [Intercom: Fin Procedures explained](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained); [fin.ai updates](https://fin.ai/updates/procedures)
- Later update added rules for switching procedures, instructions to read specific content in specific scenarios, internal notes for human handoff, and checkpoints to pause for approval — [Intercom blog: Procedures and Simulations updates](https://intercom.com/blog/procedures-simulations-updates) (via search summary)

**Decagon (Agent Operating Procedures, AOPs)**
- April 2025: built AOPs because decision trees were "inherently linear and static" and broke on vague customer messages; AOPs are modeled on human SOPs — [Decagon: why we built AOP](https://decagon.ai/blog/why-we-built-aop)
- Natural-language layer handles messy input; code enforces critical actions (refunds, identity checks, account changes) — [Decagon: why we built AOP](https://decagon.ai/blog/why-we-built-aop); [Decagon: from SOPs to AOPs, Nov 2025](https://decagon.ai/blog/from-sops-to-agent-operating-procedures)
- AOP = entry condition + nodes combining tools, metadata and natural-language instructions; Git-based versioning; "AOP Copilot" drafts from an existing SOP — [Decagon AOP product page](https://decagon.ai/product/aop) (via search summary)

**Salesforce Agentforce (Atlas)**
- Atlas is described as asynchronous, event-driven, graph-based, with a "concierge" orchestrator and reason-act-observe (ReAct) loop; Salesforce reports ReAct prompting beat chain-of-thought in internal testing — [Salesforce engineering: inside Atlas](https://engineering.salesforce.com/inside-the-brain-of-agentforce-revealing-the-atlas-reasoning-engine/); [Salesforce blog: Atlas](https://www.salesforce.com/blog/atlas-reasoning-engine/)
- An early generic design failed because it lacked awareness of org-specific meaning; they split the monolithic reasoner into composable parts — [Salesforce engineering: trusted extensible agents](https://engineering.salesforce.com/how-agentforce-delivers-trusted-extensible-ai-agents-for-enterprise-orchestration/)
- Later "hybrid reasoning" with Agent Script: one text file holds configuration, business logic, actions and reasoning instructions; rule: if a decision can be expressed as code, write it as logic — [Salesforce Architect: hybrid reasoning / Agent Script](https://architect.salesforce.com/docs/architect/fundamentals/guide/hybrid-reasoning-agentforce-builder-agent-script)
- Salesforce's own reliability guide says LLMs alone skip steps, ignore rules and hallucinate facts — [Salesforce: reliable AI agents guide](https://www.salesforce.com/se/agentforce/resources/reliable-ai-agents-guide/)

**Ada**
- "Reasoning Engine" with shared context, business logic and policies; "Playbooks" let the agent follow multi-step SOPs with live data; "Coaching" on past conversations is applied to future ones — [Ada platform](https://www.ada.cx/platform?Sid=1) (vendor)

**Klarna (OpenAI-powered assistant)**
- Feb 2024 (first month): 2.3M conversations, two-thirds of chats, work of ~700 FTE, repeat inquiries down 25%, resolution time under 2 min vs 11 min — [Klarna press release](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/) (self-reported, one month)
- May 2025: CEO told Bloomberg the cost-cutting had gone too far and output was "lower quality"; Klarna began hiring humans again so customers can always reach a person — [Bloomberg](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service); [Entrepreneur](https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396)

**Airbnb**
- Moved from a workflow-based conversational platform (v1) to an LLM-native platform (v2) that stays compatible with workflow systems — [ZenML summary of Airbnb tech blog](https://www.zenml.io/llmops-database/evolving-a-conversational-ai-platform-for-production-llm-applications) (secondary)
- AI agent handles roughly a third of North American support tickets; careful about what needs a human, e.g. safety issues — [CX Today](https://www.cxtoday.com/?p=212503) (press, company-sourced)
- QCon SF Nov 2026: layered guardrails — deterministic input sanitization, fine-tuned classifiers on both user messages and the agent's drafted replies, repeat-offender tracking, and removal of blocked messages from multi-turn history — [QCon SF talk abstract, Weiping Peng](https://qconsf.com/presentation/nov2026/how-airbnb-guardrailed-its-ai-customer-support-agent)

**DoorDash (Dasher support, i.e. support for drivers)**
- RAG over knowledge-base articles + online "LLM Guardrail" that checks each answer before it is shown + offline "LLM Judge"; failing answers are retried or routed to a human agent — [DoorDash engineering](https://careersatdoordash.com/?p=12568) (fetch blocked; via search summary); [ZenML summary](https://www.zenml.io/llmops-database/llm-based-dasher-support-automation-with-rag-and-quality-controls)
- DoorDash reports 90% fewer hallucinations and 99% fewer severe compliance issues; latency is the stated cost — same sources (self-reported, baseline not given)
- 2026: DoorDash built an LLM chatbot simulator for testing — [InfoQ, Mar 2026](https://infoq.com/news/2026/03/doordash-llm-chatbot-simulator/) (title only, not read)

**Uber**
- Only internal agents found: Genie on-call copilot (~45k questions/month, Oct 2024) and an "enhanced agentic RAG" version with LLM pre/post-processing steps — [Uber: Genie](https://uber.com/en-IN/blog/genie-ubers-gen-ai-on-call-copilot/); [Uber: enhanced agentic RAG](https://www.uber.com/ae/en/blog/enhanced-agentic-rag/). Reported +27% acceptable answers, -60% incorrect advice — [ZenML summary](https://zenml.io/llmops-database/enhanced-agentic-rag-for-on-call-engineering-support) (unverified against Uber post)

**Logistics / dispatch**
- Vendor pieces (Locus) argue dispatch agents should be judged on escalation quality — whether they escalate too much or too little — not only dispatch KPIs — [Locus, 2026](https://locus.sh/blogs/agentic-ai-dispatch-systems-production-reality-2026/) (vendor)

### Inferences
- The convergent pattern (natural-language procedure + code-enforced hard rules + separate checker + simulation tests + versioned releases) is the strongest transferable lesson for WASEL, because independent vendors arrived at it separately.
- Klarna's reversal shows that throughput metrics in month one did not reveal quality problems; WASEL's manager-approval gate is the kind of human presence Klarna had to restore.

### Gaps
- No primary source found for Instacart support or dispatch agents, or for Uber customer-facing support agents.
- No production write-up found for a WhatsApp-based multi-party logistics coordination agent with measured outcomes; logistics sources are vendor marketing.
- Sierra's internal supervisor mechanics (what they check, when they intervene) are not published in detail.

## Q2. How do they write procedures, split code vs model judgment, and protect unbreakable policies?

### Takeaway
All vendors moved away from decision trees toward procedures written in plain language "like training a new teammate," with a small number of hard forks and all critical actions/rules in code. The general rule (Salesforce, stated outright): anything expressible as code should be code; the model handles interpretation of messy input and wording.

### Cited Findings
- Fin guidance: write instructions as you would to train a new teammate; use Conditions for major decision points and code for steps needing precision; do not build procedures for simple FAQs; extract repeated logic into sub-procedures — [Intercom: Fin Procedures explained](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained)
- Fin keeps full context and can move non-linearly through a procedure, revisiting or skipping steps as the conversation changes — [same](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained)
- Fin Procedures limitation: steps are sequential; connector calls cannot run in parallel and merge in one step — [same](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained)
- Decagon conversion method: audit (pick high-volume, rule-based, multi-step work; leave emotional or negotiation-heavy cases to humans), translate (steps with triggers/actions, data needed per stage, branch points, success criteria, escalation rules, validation for sensitive actions), author (CX staff in natural language, engineers add code controls), connect — [Decagon, Nov 2025](https://decagon.ai/blog/from-sops-to-agent-operating-procedures)
- Decagon: human SOPs leave gaps for judgment; AI needs the intent made explicit — [same](https://decagon.ai/blog/from-sops-to-agent-operating-procedures)
- Sierra: goals declared, guardrails deterministic (e.g. 30-day return window) — [Sierra ADLC](https://sierra.ai/blog/agent-development-life-cycle)
- Salesforce: "if you can express a decision as code, it should be written as logic" — [Salesforce Architect](https://architect.salesforce.com/docs/architect/fundamentals/guide/hybrid-reasoning-agentforce-builder-agent-script)
- tau-bench failure analysis: agents' main weakness was rule-following, plus long-horizon planning and picking the right fact when facts conflict — [Sierra, benchmarking AI agents](https://sierra.ai/blog/benchmarking-ai-agents); [tau-bench paper](https://export.arxiv.org/pdf/2406.12045)

### Inferences
- For WASEL: "never contact customers," "no action before manager approval," and "no invented facts" are exactly the class of rules every vendor moves into code or a separate checker, not prompt text. The prompt can explain why; the tool layer should make violation impossible (e.g. no customer-messaging tool; send-to-driver actions gated on a recorded approval).
- The procedure style that transfers is short goal-oriented steps with explicit "what data you need" and "when to escalate," not exhaustive rule lists — consistent with the owner's "fewer rules, more judgment" direction.

### Gaps
- No vendor publishes a full real procedure text, so length and wording norms are not documented.

## Q3. How do they handle multi-turn, asynchronous conversations and handoffs to humans?

### Takeaway
Published systems are built around single customer conversations; handoff to a human ends the agent's role, with an internal note. Asynchronous, multi-day, multi-party coordination is largely undocumented. The useful pieces are: escalate on stalls/loops, pause-for-approval checkpoints, event triggers, and keeping tainted messages out of memory.

### Cited Findings
- Fin escalates on its own when a conversation stalls, loops, or the customer asks for a person; escalation ends the procedure and routes to the right team — [Intercom: Fin Procedures](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained)
- Fin procedures can be started by events and by a teammate manually (Inbox trigger), not only by customer intent — [same](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained)
- Fin later added checkpoints to pause for approval or hand off, and internal notes for the human — [Intercom blog](https://intercom.com/blog/procedures-simulations-updates) (via search summary)
- DoorDash: if the guardrail rejects an answer, retry or fall back to a human — [ZenML summary](https://www.zenml.io/llmops-database/llm-based-dasher-support-automation-with-rag-and-quality-controls)
- Airbnb: multi-turn memory lets earlier bad input steer later replies; blocked messages are removed from history — [QCon SF abstract](https://qconsf.com/presentation/nov2026/how-airbnb-guardrailed-its-ai-customer-support-agent)
- Airbnb CTO describes multi-party support agents as a particularly hard problem — [Stack Overflow podcast summary, Nov 2026](https://stackoverflow.blog/2026/11/10/customer-support-is-the-gnarliest-ai-problem/) (summary only)
- Salesforce Atlas is described as asynchronous and event-driven — [Salesforce engineering](https://engineering.salesforce.com/inside-the-brain-of-agentforce-revealing-the-atlas-reasoning-engine/) (high-level)
- Klarna restored guaranteed access to a human — [Bloomberg](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service)

### Inferences
- WASEL needs things these products do not document: durable case state across days, waiting on several people at once, and resuming on whichever reply arrives. Fin's sequential-step limitation suggests a step-by-step procedure engine is a poor fit; an event-driven loop over a case record (closer to Atlas's described shape) fits better.
- "Stall or loop detection triggers escalation" transfers directly: if a driver or merchant stops answering or the case repeats, report to the manager rather than re-asking.

### Gaps
- No source describes timeouts, follow-up timing, or reminders across hours/days.
- No source covers an agent coordinating between two external parties who disagree (e.g. driver vs merchant accounts).

## Q4. What failure modes were reported and how were they fixed?

### Takeaway
The repeatedly reported failures are invented policies, ignored rules, inconsistency across repeated runs, prompt fixes breaking earlier behavior, over-blocking by guardrails, and quality loss hidden by cost metrics. Fixes: grounding plus a pre-send checker, code-enforced rules, regression suites from real conversations, shadow testing, and keeping humans reachable.

### Cited Findings
- Cursor, Apr 2025: support bot "Sam" invented a one-device-per-subscription policy; users cancelled publicly; cofounder called it "an incorrect response from a front-line AI support bot"; AI email replies are now labelled — [The Register](https://www.theregister.com/2025/04/18/cursor_ai_support_bot_lies/); [Fortune](https://fortune.com/article/customer-support-ai-cursor-went-rogue/) (independent press)
- Air Canada's chatbot described a refund policy that did not exist (2024) — [CX Today](https://www.cxtoday.com/contact-center/a-contact-center-chatbot-invents-company-policies-now-customers-want-out/) (only mentioned in passing; tribunal details not verified here)
- Sierra: LLM behavior is non-deterministic; model upgrades can break prompts; small prompt changes can break earlier fixes — [Sierra ADLC](https://sierra.ai/blog/agent-development-life-cycle)
- tau-bench: GPT-4o under 50% average success; pass^8 in retail about 25% (a ~60% drop from pass^1) — [Sierra](https://sierra.ai/blog/benchmarking-ai-agents); [paper](https://export.arxiv.org/pdf/2406.12045) (peer-reviewed, ICLR 2025)
- DoorDash: hallucination and compliance issues handled with a pre-send guardrail; cost was latency — [ZenML summary](https://www.zenml.io/llmops-database/llm-based-dasher-support-automation-with-rag-and-quality-controls)
- Airbnb: shadow testing found a guardrail configuration that would have over-blocked real users; mitigation "ladder" from regex blocklists to prompt hotfixes to trained classifiers, shipped as configuration — [QCon SF abstract](https://qconsf.com/presentation/nov2026/how-airbnb-guardrailed-its-ai-customer-support-agent)
- Decision trees broke on vague messages and were costly to maintain — [Decagon](https://decagon.ai/blog/why-we-built-aop)
- Salesforce: generic reasoner lacked org-specific meaning — [Salesforce engineering](https://engineering.salesforce.com/how-agentforce-delivers-trusted-extensible-ai-agents-for-enterprise-orchestration/)
- Klarna: cheaper but "lower quality"; reversed to add humans — [Bloomberg](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service)

### Inferences
- Cursor's case is the closest analogue to WASEL's "must not invent facts" rule: the bot filled a gap with a plausible policy. A pre-send check that each factual claim in an outgoing message traces to the case record or a tool result (DoorDash-style guardrail) is the documented fix.
- pass^k matters for WASEL: one good play does not show reliability; the same story should pass repeatedly.

### Gaps
- No source reports "over-promising" (agent commits to a delivery time it cannot guarantee) as a named failure with a fix; it is implied by invented-policy cases.
- No published data on looping/re-asking frequency in production.

## Q5. Which models and sizes are used for which parts?

### Takeaway
Leaders use several models: small fine-tuned models for retrieval, reranking, classification, summarization and guardrails; frontier models for reasoning and core logic; separate supervisor models. Specific model-per-role mappings are rarely published.

### Cited Findings
- Sierra: 15+ frontier, open-weight and proprietary models; classification needs consistency, policy reasoning needs strong instruction-following, simple lookups need low latency, replies need warm tone; fine-tunes where off-the-shelf models fail; prompts differ by model family — [Sierra, Dec 2025](https://sierra.ai/blog/constellation-of-models)
- Intercom: ModernBERT-large reranker; fine-tuned retrieval model (Sept 2025) — [fin.ai reranker](https://fin.ai/research/how-we-built-a-world-class-reranker-for-fin/); [fin.ai retrieval](https://fin.ai/research/finetuning-retrieval-for-fin/)
- Intercom replaced a GPT summarization task (~$250k/month) with a fine-tuned 14B Qwen model — [Chain of Thought podcast description](https://pocketcasts.com/podcast/chain-of-thought-ai-agents-infrastructure-engineering/96953080-89bb-013d-aba9-0affd8d03709/how-intercom-cut-250kmonth-by-ditching-gpt-for-qwen/7cac9f9c-4443-4b79-9155-5694d4e47dd5); fine-tuned Qwen3 14B matched baseline on issue extraction — [fin.ai: small LLMs](https://fin.ai/research/david-vs-goliath-are-small-llms-any-good/)
- OpenAI says GPT-4.1 handles core logic in Fin Tasks — [OpenAI: Intercom](https://openai.com/index/intercom); Anthropic also publishes a Fin case study — [Anthropic: Intercom](https://www.anthropic.com/customers/intercom). Sources conflict on the current main model.
- Airbnb uses fine-tuned classifiers for guardrails — [QCon SF abstract](https://qconsf.com/presentation/nov2026/how-airbnb-guardrailed-its-ai-customer-support-agent)
- Klarna's assistant ran on OpenAI models — [OpenAI: Klarna](https://openai.com/index/klarna)

### Inferences
- For WASEL, a strong model for case reasoning and a cheaper model for checks (claim-grounding, "is this message to a customer?") follows the industry pattern; fine-tuning is only worth it at volume.

### Gaps
- No vendor publishes which model writes replies vs plans, or model sizes for supervisors.

## Q6. How do they measure quality before and after deployment?

### Takeaway
Before release: simulated conversations (an LLM plays the customer) graded against success criteria or final system state, built largely from real annotated conversations, rerun as regression suites. After release: daily human review of sampled conversations, LLM judges calibrated against humans, and a "resolution" metric whose definition varies by vendor and is self-reported.

### Cited Findings
- Sierra: CX teams sample and annotate conversations daily (right decision? right tone? missing knowledge?); annotated conversations become simulated tests against mock APIs run before every release; regression suites run for every customer on platform upgrades — [Sierra ADLC](https://sierra.ai/blog/agent-development-life-cycle)
- tau-bench grades by comparing the final database state with the expected state, not by a judge; simulated LLM user varies wording; pass^k measures consistency — [Sierra](https://sierra.ai/blog/benchmarking-ai-agents)
- Fin Simulations: an AI customer runs a full conversation that passes or fails against success criteria with explanation; saved simulations rerun after changes — [Intercom](https://www.intercom.com/help/en/articles/12495167-fin-procedures-explained)
- Decagon: simulations across thousands of scenarios, unit tests for policy-compliant answers, scheduled regression tests, versioning and rollback — [Decagon](https://decagon.ai/blog/from-sops-to-agent-operating-procedures)
- DoorDash: LLM judge calibrated by measuring agreement with expert human labels — [ZenML summary](https://www.zenml.io/llmops-database/rag-based-dasher-support-automation-with-llm-guardrails-and-quality-monitoring)
- Airbnb: LLM-as-judge labelling of production traffic, tiered golden and holdout sets, shadow runs before enforcement — [QCon SF abstract](https://qconsf.com/presentation/nov2026/how-airbnb-guardrailed-its-ai-customer-support-agent)
- Resolution metrics (all self-reported): Fin 51% average at Fin 2 launch — [Intercom keynote](https://www.intercom.com/blog/videos/meet-fin-2-ai-agent-keynote/); 56% within 30 days per AWS — [AWS case study](https://aws.amazon.com/solutions/case-studies/intercom-anthropic); Ada ~52% average across 350+ deployments, 84% best — [Ada guide](https://www.ada.cx/resources/guide/what-is-automated-resolution-in-ai-customer-service/); Ada changes how it assesses resolution from 10 Nov 2026, so rates may move — [Ada docs](https://docs.ada.cx/docs/optimization/conversations/resolution-rate-optimization); Decagon 70-80% "deflection" — [Decagon](https://decagon.ai/blog/from-sops-to-agent-operating-procedures)
- Klarna's 25% drop in repeat inquiries may partly reflect customers avoiding the bot (press caveat) — [Klarna press](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/); caveat via [HR Dive](https://www.hrdive.com/news/klarna-ai-replacing-workers/708971)

### Inferences
- WASEL's story-based plays with a checklist judge match the industry pattern; the missing pieces are (a) grading against the final case state (tau-bench style) alongside the judge, (b) rerunning each story several times (pass^k), and (c) checking the judge against the owner's own verdicts.
- Resolution/deflection numbers are not comparable across vendors; for WASEL, measure correct outcome per case and correct escalation, not deflection.

### Gaps
- No independent audit of any vendor's resolution rate was found.
- No published evaluation method for multi-day, multi-party cases.
