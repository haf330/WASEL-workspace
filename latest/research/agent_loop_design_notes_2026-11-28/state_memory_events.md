# State, memory, events, time and human approval in long-running LLM agents (for WASEL)

Scope note: WASEL symptoms being targeted — repeats questions already asked; ignores new record steps and keeps an old plan; loses facts between reports; tells people a plan before approval; confuses "now" with the time of an event. Sources are 2024–2026 unless marked [older]. "Measured" = a number from an evaluation; "opinion" = practitioner guidance without a reported measurement.

## 1. How production systems keep an agent's working picture across many steps (structured state, notes, todo lists, compaction, what each call sees)

### Takeaway
The converging pattern is: keep the authoritative task picture OUTSIDE the transcript (structured state / files / memory blocks), give each model call a small, freshly assembled view of it (instructions + current state + recent items + the new event), and treat compaction/summaries as lossy and secondary. Long raw transcripts measurably degrade accuracy, so "just keep the whole history" is the wrong default for a case that lives for days.

### Cited Findings
- Anthropic's guiding principle: find "the smallest possible set of high-signal tokens" for the outcome (opinion, Sept 29 2025) — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Anthropic names three long-horizon techniques: compaction, structured note-taking, and sub-agents. Claude Code's compaction keeps decisions, unresolved bugs and implementation details, drops redundant tool output, then resumes with the summary plus the five most recently accessed files — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Anthropic calls tool-result clearing (removing old raw tool outputs) the safest, lightest form of compaction; recommends tuning compaction prompts first for recall, then precision — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Structured note-taking: agent writes notes (to-do lists, NOTES.md) to persistent storage and reloads them; in the Pokémon example Claude kept precise tallies across thousands of steps and resumed after context resets by reading its own notes (anecdotal, not a controlled measurement) — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- "Just-in-time" retrieval: keep lightweight references (IDs, paths, queries) and load content by tool when needed; hybrid = load a small fixed core up front, fetch the rest — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Anthropic's long-running harness (Nov 26 2025): compaction alone did not keep long projects on track; fixes were an initializer session that writes a progress log, a JSON feature list (all items start "failing"), and git commits; every new session starts by reading progress file + git log + feature list and running a smoke test before new work — [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- Same source: JSON was "less likely to be inappropriately overwritten" than Markdown; agents were only allowed to change the `passes` field. Observed failures: trying to do too much at once, and declaring the job done too early — [Anthropic, Effective harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- Manus (July 18 2025): rewriting a todo.md pushes the global plan to the end of the context, countering lost-in-the-middle drift; typical task ~50 tool calls — [Manus, Context Engineering lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- Manus: treat the file system as external memory; make compression "restorable" (drop content, keep the URL/path); keep failed actions and errors in context so the model can adapt; vary formatting to avoid repetitive imitation ("few-shot ruts", seen in a 20-resume batch) — [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- Manus measured economics: ~100:1 input:output tokens; cached vs uncached Claude Sonnet input $0.30 vs $3 per MTok; keep prompt prefix stable and append-only; a to-the-second timestamp at the top of the system prompt breaks the cache — [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- Manus: mask tools per state (state machine controlling allowed tools via logit masking) rather than adding/removing tool definitions mid-run — [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- Measured: Chroma's "Context Rot" report (July 2025) tested 18 LLMs and found reliability falls as input length grows, non-uniformly, even on simple tasks; placement and distractors matter. Caveat: Chroma sells retrieval infrastructure — [Chroma, Context Rot](https://research.trychroma.com/context-rot)
- Measured: LongMemEval (ICLR 2025) — commercial assistants and long-context LLMs lose ~30% accuracy when memory must span sustained interactions; tests extraction, multi-session reasoning, temporal reasoning, knowledge updates and abstention — [LongMemEval, arXiv 2410.10813](https://arxiv.org/abs/2410.10813)
- Measured: Zep (temporal knowledge-graph memory) on LongMemEval_S: 71.2% vs 60.2% for full-context with gpt-4o; context fell from ~115k to ~1.6k tokens, median latency 28.9 s → 2.58 s. But "single-session assistant" questions (recalling what the assistant itself said) dropped 94.6% → 80.4% — [Zep, arXiv 2501.13956](https://arxiv.org/html/2501.13956v1)
- LangGraph: a checkpointer saves graph state per `thread_id` (short-term, thread-scoped memory, enabling HITL, time travel, fault tolerance); a separate Store holds cross-thread long-term memory. InMemorySaver loses state on restart; checkpoints accumulate and need retention — [LangGraph persistence docs](https://docs.langchain.com/oss/python/langgraph/persistence)
- OpenAI Agents SDK: Sessions preserve conversation history across turns; `RunState` preserves in-flight run state including approval decisions; they are designed to work together — [OpenAI Agents SDK, HITL](https://openai.github.io/openai-agents-python/human_in_the_loop/)
- MemGPT [older, Oct 2023/Feb 2024]: "virtual context management" inspired by OS memory tiers, moving data between in-context and out-of-context storage, with interrupts managing control flow — [MemGPT, arXiv 2310.08560](https://arxiv.org/abs/2310.08560)
- Letta (MemGPT successor): memory blocks persisted in a DB with IDs, editable by API; "sleep-time" agents update the primary agent's memory blocks in the background (April 2025). Reported gains (~5x less test-time compute at matched accuracy) come from a secondary summary; not verified — [Letta, Sleep-time compute](https://letta.com/blog/sleep-time-compute); [Letta docs](https://docs.letta.com/guides/agents/architectures/sleeptime/index.md)
- Community reverse-engineering of Claude Code (not official): todo state is kept apart from the summarized conversation; one GitHub issue reports todo items vanishing; another report says todo reminders fire too often and cause "performative" churn. Lesson: summaries rarely preserve everything; task state needs its own path, and reminders should be suppressed when state is current — [y-agent, Inside Claude Code compaction](https://y-agent.github.io/inside-claude-code/04-context-compaction.html); [claude-code issue #7856](https://github.com/anthropics/claude-code/issues/7856); [claudeissues report](https://claudeissues.com/issue/56415-todowrite-system-reminder-fires-too-aggressively-when-an-active-todo-list-exists)

### Inferences
- For WASEL, the "case file" should be a structured object owned by code (record steps with IDs, people and their last messages, open questions, plan versions with approval status, commitments made), not something the model must reconstruct from a growing transcript. Each wake-up call should be assembled from that object, not from the full chat history.
- Zep's drop on "what did the assistant say" suggests that compressing history loses the agent's OWN prior statements — exactly the "repeats questions" symptom. Keep an explicit, code-written log of outbound messages/questions (who, what, when, answered?) rather than relying on a summary.
- Anthropic's JSON-not-Markdown and "only change one field" findings suggest restricting what the model may edit in the case state (e.g., it proposes changes via typed tool calls; code applies them), to avoid silent overwrites of facts.
- "Loses facts between reports" fits a summary-only memory design; a facts ledger with sources, plus restorable references to raw record entries, is the documented remedy.
- Manus's cache advice conflicts mildly with "put now at the top": put the current time and the new event at the END of the prompt, keep the stable prefix stable.

### Gaps
- No controlled study found comparing NOTES.md-style free-text notes vs. typed structured state for agent accuracy; the preference for structured/JSON is practitioner evidence (Anthropic's harness), not a benchmark.
- MemGPT's detailed tier design and results were not retrieved (abstract only).
- Letta sleep-time numbers not verified against the paper (arXiv 2504.13171).

## 2. Avoiding repeated questions and stale plans (open-questions lists, belief/state updates on new events, reflection on what changed)

### Takeaway
Systems that handle changing facts do it by explicit versioning and invalidation of facts (not by hoping the model notices), and by re-reading the current plan/progress at every step. Prompt-only reminders help a little; code-maintained "what changed since last time" and "already asked / awaiting answer" lists are the more robust pattern.

### Cited Findings
- Zep/Graphiti: every fact edge carries validity times (t_valid, t_invalid); when new information contradicts an overlapping older fact, the old fact's t_invalid is set to the new fact's t_valid; history is kept, not deleted (bi-temporal: event time vs ingestion time) — [Zep, arXiv 2501.13956](https://arxiv.org/html/2501.13956v1)
- Measured: with gpt-4o, Zep raised LongMemEval "knowledge update" accuracy 78.2% → 83.3% (but fell slightly with gpt-4o-mini, 76.9% → 74.4%) — [Zep](https://arxiv.org/html/2501.13956v1)
- LongMemEval explicitly measures "knowledge updates" and "abstention" (knowing you do not know) as distinct failure areas; proposed fixes include session decomposition, fact-augmented keys and time-aware query expansion — [LongMemEval](https://arxiv.org/abs/2410.10813)
- Manus: re-reciting the todo list at the end of context keeps the current plan in focus; keep errors visible so the model updates rather than repeats — [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)
- Anthropic harness: each session re-reads progress + feature list before acting and runs a check of the current state first, so the agent acts on the present state, not its memory of it — [Anthropic, Effective harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- TicToc (ACL 2026 Findings): agents "over-rely" on stale observations and skip needed re-checks, or "under-rely" and repeat tool calls; see Q4 for numbers — [arXiv 2510.23853](https://arxiv.org/abs/2510.23853)
- LangChain ambient agents: the "Question" pattern — ask the human for missing information instead of guessing; an Agent Inbox shows all open lines of communication so outstanding items are tracked (opinion/product design) — [LangChain, Introducing ambient agents](https://www.langchain.com/blog/introducing-ambient-agents)
- [older, 2023] Reflection-style designs (Generative Agents' periodic reflection; Reflexion's verbal self-feedback stored in memory) are the origin of "reflect on what changed" — [Generative Agents, arXiv 2304.03442](https://arxiv.org/abs/2304.03442); [Reflexion, arXiv 2303.11366](https://arxiv.org/abs/2303.11366)

### Inferences
- WASEL should keep an open-questions ledger in code: each question has an ID, recipient, asked-at time, status (open / answered / withdrawn) and the answer's source message. The model sees "Already asked, still waiting: …" and is told not to re-ask unless a re-ask deadline has passed. A cheap code check can block outbound messages that duplicate an open question to the same person.
- To stop "keeps the old plan": on every wake, code computes a diff of the company record since the plan was made (new steps, cancelled/returned items, changed orders) and presents it first as "Changed since your current plan (plan v3, made at T)". The plan object should store the record version it was based on; if the record version moved, the plan is marked stale and must be re-checked before any instruction is sent.
- Model facts as versioned with source and time (Zep-style), so a returned or changed order invalidates old facts instead of coexisting with them.

### Gaps
- No measured study found specifically on duplicate-question rates in dialogue agents with vs. without an open-questions list; recommendation is inference.
- Reflection papers are pre-2024 and from different settings (simulation, coding benchmarks); applicability to WASEL is inferred.

## 3. Event-driven and durable agents (waking on events and timers; presenting the new event to the model)

### Takeaway
Durable-execution platforms (Temporal, Inngest, LangGraph, Cloudflare Workflows, OpenAI RunState) all separate the durable orchestration (state, timers, waiting for signals, retries) in code from the LLM call, which is a short, retriable step. The agent "sleeps" with zero compute until a signal/event/timer fires, then a new call is made with the stored state plus the event.

### Cited Findings
- LangChain "ambient agents" (Jan 14 2025): agents that listen to an event stream and act, possibly many events at once, rather than waiting for chat messages — [LangChain](https://www.langchain.com/blog/introducing-ambient-agents)
- Temporal cookbook: agent runs as a Workflow; LLM calls are Activities; risky actions wait on a Signal; the wait uses no compute and can last hours, days or indefinitely; timeouts are durable timers that survive worker restarts; signal handler checks the request ID matches the pending request — [Temporal HITL cookbook](https://docs.temporal.io/ai-cookbook/human-in-the-loop-python.md)
- Temporal blog: approvals can take hours or days, during which deploys and crashes happen — durability is the reason for the pattern — [Temporal, Durable multi-agent systems](https://temporal.io/blog/durable-flexible-multi-agent-systems)
- Inngest: `step.waitForEvent()` pauses until a matching event (e.g. matched on `data.approvalId`) or a timeout (e.g. 24h); on timeout the result is empty and code branches to escalate; model calls via `step.ai` are retried and cached durably — [Inngest HITL](https://www.inngest.com/docs/ai-patterns/human-in-the-loop); [AgentKit HITL](https://agentkit.inngest.com/advanced-patterns/human-in-the-loop)
- Cloudflare Agents: durable `waitForApproval()` can wait very long without a running agent — [Cloudflare HITL](https://developers.cloudflare.com/agents/concepts/agentic-patterns/human-in-the-loop/)
- LangGraph: on resume the paused node re-runs from its start; side effects before `interrupt()` must be idempotent or moved after it; interrupts are matched by order, so keep their order deterministic — [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- OpenAI Agents SDK: approval does not guarantee exactly-once execution; after a crash a tool may run again — use idempotency keys and reconcile before retrying; store a version marker with serialized state — [OpenAI Agents SDK HITL](https://openai.github.io/openai-agents-python/human_in_the_loop/)
- Manus: keep context append-only and deterministic so the stable prefix caches; new observations are appended at the end — [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)

### Inferences
- For WASEL: each case = one durable workflow (or equivalent DB-backed state machine). Wake reasons are typed events: `record_changed`, `message_received(person)`, `deadline_reached(name)`, `approval_decided(plan_id)`. Code coalesces events that arrived while the agent was busy (ambient agents handle several at once) and presents them as one batch.
- Suggested per-wake prompt order: stable instructions → case state snapshot (record, people, facts, open questions, current plan + status) → "What changed since your last turn" (events with their own timestamps) → "Now is T; you were woken because X" → the decision requested. This puts the new event and "now" at the end (recency, cache-friendly).
- Sending a WhatsApp message is a side effect: make it a separate step with an idempotency key, so replays after crash or resume do not double-message people.

### Gaps
- No public source found that measures how event presentation format (diff vs full snapshot) affects agent decisions; this is a design inference.
- Inngest's max wait duration not confirmed in official docs (third-party pages claim 7 days).

## 4. Time handling (making the model reason correctly about timestamps and "now")

### Takeaway
Giving the model timestamps is necessary but measurably insufficient: models stay "temporally blind" even with timestamps. The reliable practice is to compute time relationships in code (elapsed time, overdue/not-yet, deadline passed) and give the model resolved, labeled facts, with each event's own time separate from "now".

### Cited Findings
- Measured: TicToc (Cheng et al., Oct 2025, ACL 2026 Findings), 76 scenarios: agents ignore elapsed time between messages; no model exceeded 65% normalized alignment with human judgments even with timestamps; prompt-based fixes gave limited gains; authors suggest post-training — [arXiv 2510.23853](https://arxiv.org/abs/2510.23853)
- Measured: date tokenization fragmentation predicts up to ~10-point accuracy drops on date arithmetic (DateAugBench, 6,500 examples) — [Date Fragments, arXiv 2505.16088](https://arxiv.org/pdf/2505.16088)
- Measured: LongMemEval reports temporal reasoning as a distinct weak area; Zep's time-annotated memory raised temporal-reasoning accuracy 45.1% → 62.4% (gpt-4o) and 36.5% → 54.1% (gpt-4o-mini) — [Zep](https://arxiv.org/html/2501.13956v1); [LongMemEval](https://arxiv.org/abs/2410.10813)
- Zep resolves relative dates ("10 years ago", "next Thursday") against each message's own reference timestamp t_ref, stores ISO timestamps with timezone offsets, and keeps event time separate from ingestion time — [Zep](https://arxiv.org/html/2501.13956v1)
- Practitioner (opinion, dated July 2026): adding current time fixes some relative-date errors, but a model with a timestamp still cannot reliably tell that 9am is past when it is 11am; recommends doing comparisons in code — [Cronofy, Why LLMs get dates and times wrong](https://www.cronofy.com/blog/why-llms-get-dates-and-times-wrong)
- Manus: a second-precise timestamp at the very top of the prompt invalidates the KV cache — place volatile time info later — [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)

### Inferences
- WASEL should render every event with its own absolute local time AND a code-computed relative label ("received 2h 10m ago", "deadline in 35 min", "pickup window already passed"), and a single clearly labeled "Now: Sat 28 Nov 14:05 (Beirut)". Never let the model infer "now" from the latest message.
- Store and display one timezone (Beirut) consistently; resolve relative phrases in people's messages ("in an hour", "tomorrow morning") against the message's send time, in code or in a dedicated extraction step, and save the resolved absolute time.
- Status flags like `overdue`, `waiting_since`, `stale` should be computed by code, not by the model.

### Gaps
- No source found measuring the effect of code-computed relative labels vs raw timestamps on agent behavior; inferred from TicToc + practitioner advice.
- TicToc per-model and no-timestamp baseline numbers not retrieved.

## 5. Human-in-the-loop approval (interrupt-and-resume, gates in code vs prompt, pending vs approved phrasing)

### Takeaway
Every framework examined enforces approval in code at the action/tool boundary: the risky tool cannot execute until a stored, matching approval decision exists; the run pauses, persists, and resumes. Prompt instructions like "don't tell anyone before approval" are not used as the enforcement mechanism anywhere in these sources.

### Cited Findings
- OpenAI Agents SDK: `needs_approval` (bool or per-call function) on tools; un-approved calls pause the run and appear in `interruptions`; `state.approve()/reject()` then resume; rejections can carry a message back to the model; callable rules fail closed if arguments can't be parsed — [OpenAI Agents SDK HITL](https://openai.github.io/openai-agents-python/human_in_the_loop/)
- Same: `RunState` serializes to JSON for long waits; on the server, authenticate the reviewer, validate decisions against server-stored pending items, prevent replayed/concurrent resumes — [OpenAI Agents SDK HITL](https://openai.github.io/openai-agents-python/human_in_the_loop/)
- LangGraph: `interrupt(value)` inside a node or tool pauses; `Command(resume=...)` supplies the decision; patterns: approve/reject, review-and-edit (human's edited version replaces state), interrupt inside a tool before execution; static breakpoints are for debugging, not human input — [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- Temporal: risky actions wait for a Signal; auto-approved actions run directly; the decision must match the pending request ID; timeout → cancel; decisions logged for audit — [Temporal HITL cookbook](https://docs.temporal.io/ai-cookbook/human-in-the-loop-python.md)
- Inngest: approval event matched by approval ID; timeout path escalates to another reviewer — [Inngest HITL](https://www.inngest.com/docs/ai-patterns/human-in-the-loop)
- LangChain ambient agents: three HITL modes — Notify (inform, no action), Question (ask for missing info), Review (approve/edit/feedback on a proposed action); human feedback can update long-term memory — [LangChain](https://www.langchain.com/blog/introducing-ambient-agents)
- Manus: restrict which tools are selectable per state via a state machine rather than relying on instructions — [Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)

### Inferences
- WASEL: "tell a driver/merchant to act" must be a tool that is only enabled (or only executes) when the case's plan has status `approved` for the exact plan version; otherwise code rejects the call with a message such as "plan v4 is pending approval". Before approval, tools available are limited to: ask questions, gather info, propose plan to manager. This directly prevents "tells people the plan before approval".
- Approval should bind to a plan version and record version; if the record changes after approval, code marks the approval stale and asks the manager again (or asks for a quick re-confirm on the diff).
- Phrasing: keep the plan's status in the state the model sees ("Plan v4 — PENDING manager approval since 13:40") and give the outbound-to-people tool no way to send plan content while pending; to people, the agent can only say holding messages ("we're confirming the next step, will update you").
- Manager edits (review-and-edit) should replace the plan in state, and the approved version, not the agent's draft, is what gets sent.

### Gaps
- No measured comparison found of prompt-only vs code-enforced approval compliance; the consensus is architectural, not benchmarked.
- No source found on best wording for "pending" holding messages to third parties; inferred.
