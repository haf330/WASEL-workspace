# Writing instructions and context for LLM agents (prompt and context engineering)

Scope: best practice and evidence for rewriting WASEL's prompts (about 69,000 characters, about 200 "never / always / must / only" lines, added one at a time after failed plays). Measured evidence is marked **[measured]**; vendor or practitioner advice is **[guidance]**; my reasoning is under Inferences. Research date: 2026-11-28.

## 1. What do Anthropic, OpenAI, Google and others say about the "why" vs rules, length, contradictions, emphatic words and altitude?

### Takeaway
All three vendors now say the same thing. Explain the goal and the reason, write at a middle "altitude" (more than vague advice, less than if-else rules), remove contradictions, and drop CAPS/MUST/CRITICAL. Newer models follow instructions closely and literally, so emphatic and stacked rules now cause over-application, which is the failure WASEL shows.

### Cited Findings
- **Altitude [guidance].** Anthropic names two failures: brittle hard-coded if-else logic in prompts, and vague high-level guidance that assumes shared context. The target is in between: specific enough to guide behavior, flexible enough to leave the model good heuristics — [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **Minimal set [guidance].** Aim for "the smallest set of high-signal tokens" that makes the outcome likely. Minimal does not mean short. Start with a minimal prompt on the best model and add instructions based on observed failures — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **Explain why [guidance].** Anthropic's prompting docs say giving the motivation behind an instruction helps Claude deliver more targeted responses. Their example replaces "NEVER use ellipses" with the reason (text-to-speech cannot pronounce them), and says Claude generalizes from the explanation — [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- **Say what to do, not what not to do [guidance].** Same doc, e.g. instead of "Do not use markdown", describe the wanted prose style — [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- **Emphatic words now backfire [guidance].** Newer Claude models are more responsive to the system prompt. Prompts written to fix under-triggering now over-trigger. The fix is to soften language: replace "CRITICAL: You MUST use this tool when..." with "Use this tool when...". Remove "If in doubt, use [tool]" style over-prompting — [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- **Constitution approach [guidance].** Anthropic "generally favor[s] cultivating good values and judgment over strict rules", and explains any rules it keeps. Rules give predictability but "often fail to anticipate every situation" and give poor outcomes when followed rigidly where they no longer serve their goal. Clear rules are kept for cases where errors are severe, judgment is not robust enough, or firm commitments are needed against manipulation. It argues judgment plus a minimal set of well-understood rules generalizes better than unexplained constraints — [Anthropic, Claude's new constitution](https://www.anthropic.com/news/claude-new-constitution); [Claude's Constitution](https://www.anthropic.com/constitution)
- **Contradictions cost more on GPT-5 [guidance, with OpenAI's anecdotal evidence].** GPT-5 follows instructions with "surgical precision", so vague or conflicting prompts hurt it more; it spends reasoning tokens trying to reconcile contradictions instead of picking one. Their healthcare-scheduling example had two conflicts (contact patient before auto-booking; look up profile before emergency guidance); the fix was consistent ordering plus an explicit exception. Teams that removed contradictions saw "much better" performance (not quantified) — [OpenAI, GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
- **Firm language backfires on GPT-5 [guidance, anecdotal].** "Be THOROUGH when gathering information" caused repeated searches on small tasks. Cursor removed a "maximize_" prefix and softened wording to fix it — [OpenAI, GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
- **Literal following; one sentence steers [guidance].** GPT-4.1 follows instructions more literally and infers fewer implicit rules. If behavior is off, one clear sentence is usually enough. All-caps, bribes or tips are generally unnecessary, and existing ones may make the model over-apply those instructions. When instructions conflict, GPT-4.1 tends to follow the one nearer the end — [OpenAI, GPT-4.1 prompting guide](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide)
- **Model Spec structure [guidance].** OpenAI separates a small set of non-overridable rules from a larger set of defaults that context can change. Its later revision adds "faithfulness": understanding what principals intend, not only literal following — [OpenAI, Model Spec (2025-10-27)](https://model-spec.openai.com/2025-10-27); [Our approach to the Model Spec](https://openai.com/index/our-approach-to-the-model-spec/)
- **Google [guidance].** Gemini 3 guide recommends concise, direct instructions and a layout of context, then task, then constraints. It says complex prompts can make the model drop negative, formatting or quantitative constraints placed too early; put negative constraints at the end — [Google Cloud, Gemini 3 prompting guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/start/gemini-3-prompting-guide). This conflicts with third-party advice to put constraints at the top ([Phil Schmid](https://www.philschmid.de/gemini-3-prompt-practices)) and with OpenAI's "instructions at start and end" (section 2). Placement advice is model-specific.
- **Metaprompting [guidance].** OpenAI suggests asking the model which phrases to add or remove to get or prevent a behavior, with minimal edits — [GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)

### Inferences
- WASEL's "say you have not done it yet" failure fits the documented pattern: a firm, reasonless rule applied literally outside the case it was written for. Stating the purpose ("the manager must never believe a step happened when it did not") lets the model see that the rule does not apply when the facts already cover the request.
- Many WASEL rules were likely written as emphatic patches for older or weaker behavior. Under current models these are exactly the "over-prompting" the vendors tell you to remove.
- Keep a short list of true hard limits (things with severe, irreversible cost, e.g. promising refunds, contacting the customer if forbidden), each with a one-line reason. Everything else becomes goals, priorities and judgment guidance.

### Gaps
- No vendor gives a numeric "maximum prompt length". The guidance is relative (minimal, high-signal).
- I found no controlled study that directly compares "rule plus reason" vs "bare rule" compliance on agent tasks; the "why" advice is vendor guidance, not measured evidence.

## 2. Evidence on instruction overload and long context

### Takeaway
Measured: compliance falls as instructions stack up, starts falling well before the context window is full, falls faster for weaker/non-reasoning models, and later or middle items are dropped more. Long inputs alone lower accuracy even when the needed fact is present; focused inputs beat full histories by a large margin.

### Cited Findings
- **IFScale [measured].** 500 keyword-inclusion instructions in a business-report task, 20 models from 7 providers. The best model reached about 68% at 500 — [Jaroslawicz et al., How Many Instructions Can LLMs Follow at Once? (arXiv:2507.11538, 2025)](https://arxiv.org/abs/2507.11538)
- IFScale accuracy table [measured]: gemini-2.5-pro 100 / 98.4 / 84.8 / 68.9% at 10 / 100 / 250 / 500 instructions; o3-high 100 / 98.2 / 97.8 / 62.8%; claude-3.7-sonnet 100 / 94.8 / 72.9 / 52.7%; gpt-4.1 98 / 95.4 / 74.0 / 48.9% — [IFScale HTML](https://arxiv.org/html/2507.11538)
- Three decay shapes [measured]: threshold (reasoning models like o3, gemini-2.5-pro: near-perfect to about 150, then steep), linear (gpt-4.1, claude-3.7-sonnet), exponential (claude-3.5-haiku, llama-4-scout: early steep drop to a 7–15% floor) — [IFScale HTML](https://arxiv.org/html/2507.11538)
- Primacy bias [measured]: later instructions are violated more often; the effect peaks around 150–200 instructions and fades at very high counts. Placing key instructions early helps at moderate density but not at extreme density — [IFScale HTML](https://arxiv.org/html/2507.11538)
- Error type [measured]: at high density, failures are mostly omissions (the instruction is simply forgotten), not wrong attempts — [IFScale HTML](https://arxiv.org/html/2507.11538)
- Caveat: IFScale instructions are simple, independent keyword constraints. Interacting behavioral rules (like WASEL's) are likely harder, but this is not measured there.
- **"Curse of instructions" [measured].** ManyIFEval (up to 10 instructions) and StyleMBPP (up to 6), 10 models. Each single instruction is nearly solved (often 0.97–1.0), but the chance of satisfying all falls steadily as count rises; a logistic regression on instruction count alone predicted performance within about 10% — [Harada et al., When Instructions Multiply (arXiv:2509.21051, 2025)](https://arxiv.org/abs/2509.21051)
- **Context rot [measured].** 18 models (Anthropic, OpenAI, Google, Alibaba). Performance becomes less reliable as input length grows, even on simple tasks. One distractor lowers accuracy; four lower it more. Lower question-to-fact similarity degrades faster with length. On LongMemEval, all models scored much higher with focused input (about 300 tokens) than the full history (about 113k tokens); thinking modes narrowed but did not close the gap — [Chroma, Context Rot (2025)](https://www.trychroma.com/research/context-rot)
- Anthropic describes context as a finite "attention budget": every token added draws it down, and recall degrades gradually, not at a cliff — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- **Lost in the middle [measured, older: 2023, TACL 2024].** Multi-document QA and key-value retrieval accuracy is highest when the relevant item is at the start or end of the input and drops in the middle (U-shaped) — [Liu et al., Lost in the Middle (arXiv:2307.03172)](https://arxiv.org/abs/2307.03172) (cited from prior knowledge, not re-fetched in this session; newer models reduce but do not remove the effect per the Chroma results above).
- Placement advice [guidance]: OpenAI says put instructions at both the start and end of long context, or above it if only one place; Anthropic says put long documents at the top and the query/instructions after them — [GPT-4.1 guide](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide); [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### Inferences
- About 200 firm rules is in the range where IFScale shows linear-decay models already losing 5–25% of instructions, and where primacy bias is strongest. Rules near the end of a 69k-character prompt are the most likely to be silently dropped; rules that are kept are applied literally. Both of WASEL's observed failures (blind following and misapplication) fit.
- Because errors are mostly omissions, adding yet another rule for a dropped behavior can make other rules drop: the patching loop can be self-defeating.
- WASEL's judge and played people show the same failures, which suggests the cause is prompt shape, not one model's quirk.

### Gaps
- No study found that measures compliance for interacting, judgment-heavy policy rules (rather than independent format constraints) at 50–200 rules.
- No numbers found for current 2026 models on IFScale; tables above are 2025 models.

## 3. Few-shot / worked examples vs rules

### Takeaway
Examples are the strongest tool for format, tone and approach, and Anthropic explicitly prefers a few diverse canonical examples over long edge-case rule lists. But models copy example wording, and too many examples lower accuracy. Use 3–5 varied examples, label them as illustrations, and make sure what they show is also stated in prose.

### Cited Findings
- Anthropic: few-shot examples remain a strong practice; use a small set of "diverse, canonical examples" rather than a laundry list of edge-case rules — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Anthropic docs: examples are one of the most reliable ways to steer format, tone and structure; make them relevant, diverse, wrapped in `<example>` tags; 3–5 examples for best results. Worked examples shape how Claude approaches similar problems in its thinking; present each as problem, method, answer — [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- OpenAI: models may repeat example phrases verbatim, so instruct them to vary wording; any behavior shown in an example should also be stated in the rules — [GPT-4.1 prompting guide](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide)
- **Over-prompting [measured].** Performance peaks at a domain-specific number of examples and then declines with more; the best count differs by model — [The Few-shot Dilemma (arXiv:2509.13196, 2025)](https://arxiv.org/abs/2509.13196)
- [measured] In code translation, correctness peaks at 5–25 examples and often degrades with many more — [When Many-Shot Prompting Fails (arXiv:2510.16809, 2025)](https://arxiv.org/abs/2510.16809)
- [measured] A 2026 shot-count study concludes there is no universal best number — [arXiv:2607.22969](https://arxiv.org/pdf/2607.22969)

### Inferences
- WASEL's owner rule "keep agent fixes general, not an example from the case just played" is consistent with the copying risk: one example taken from a failed play will be over-fitted to that story.
- Better: a few short worked examples that differ in story (late driver, wrong address, merchant dispute), each showing the reasoning step ("what do the facts already cover? what is still unknown?"), not a fixed sentence to send.
- Examples are good at teaching tone and judgment shape; they are weak at enforcing hard limits. Keep hard limits as stated rules (with reasons), ideally also enforced in code.

### Gaps
- No study found on examples inside long-running multi-party agent prompts specifically.

## 4. Role / persona framing ("act as an experienced dispatcher")

### Takeaway
Measured evidence says expert personas do not improve accuracy on factual tasks and their effect is close to random. Vendors still recommend a short role line for tone and focus. Treat the role as cheap framing, not a fix for reasoning.

### Cited Findings
- [measured] 162 roles, 4 model families, 2,410 factual questions: personas in system prompts had no or small negative effect vs no persona; any gains were largely random and hard to predict — [Zheng et al., When "A Helpful Assistant" Is Not Really Helpful (EMNLP Findings 2024)](https://aclanthology.org/2024.findings-emnlp.888/)
- [measured] Expert personas did not improve accuracy on hard factual questions — [Prompting Science Report 4: Playing Pretend (arXiv:2512.05858, 2025)](https://arxiv.org/pdf/2512.05858)
- [guidance] Anthropic: a role in the system prompt focuses behavior and tone; even one sentence makes a difference — [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [guidance] Anthropic's constitution argues senior professionals are trusted with judgment rather than checklists, as a reason for its approach — [Claude's new constitution](https://www.anthropic.com/news/claude-new-constitution)

### Inferences
- The useful part of "experienced dispatcher" is not the title but the knowledge and goals behind it. Spell those out: what a good dispatcher cares about (the customer gets the order, the manager trusts the report, nobody is blamed without evidence), and what they know about how drivers and merchants behave.
- A persona may help the played test people sound realistic (tone), which is the case vendors describe; it will not make the judge more accurate.

### Gaps
- No study found on persona effects for multi-turn agent behavior or tone in messaging; the measured work is on factual QA.

## 5. Assembling the context for each call

### Takeaway
Give each call only what that call needs, in a clear structure: a stable instructions block, then the current case state as compact, curated facts, then the immediate task. Keep long history out; use summaries, notes and on-demand lookup tools. Focused input measurably beats full history.

### Cited Findings
- [guidance] Separate prompt parts with XML tags or Markdown headers (e.g. background, instructions, tool guidance, output) — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents); [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [guidance] OpenAI's suggested sections: role and objective, instructions, reasoning steps, output format, examples, context, final instructions — [GPT-4.1 prompting guide](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide)
- [guidance] Just-in-time context: keep light references (IDs, queries) and load details with tools when needed; a hybrid of some up-front context plus on-demand retrieval often works best — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [guidance] Long-horizon techniques: compaction (summarize and restart; tune for recall first, then precision; clearing old tool results is the safest form), structured note-taking outside the context (to-do list, notes file), and sub-agents that return condensed summaries of about 1,000–2,000 tokens. Compaction suits long conversations; notes suit work with milestones — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [guidance] Tools: minimal set, no overlapping functions ("if a human can't pick the right tool, neither can the agent"), token-efficient results — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [measured] Focused input (about 300 tokens) beat full history (about 113k) for all 18 models on LongMemEval; distractors hurt more as length grows — [Chroma, Context Rot](https://www.trychroma.com/research/context-rot)
- [measured] Passing tools via the API `tools` field rather than pasting schemas into the prompt gave about +2% on SWE-bench Verified; persistence, tool-use and planning reminders together gave close to +20% (internal OpenAI numbers) — [GPT-4.1 prompting guide](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide)
- [guidance] Define stop conditions, when to hand back, and stricter thresholds for high-risk actions than low-risk ones — [GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)

### Inferences
- For WASEL, a per-call context could be: (1) short stable charter (goal, who is who, priorities, a few hard limits with reasons); (2) a structured case card kept up to date by the system: order facts, what each party has said and promised, what WASEL has done and not done, open questions, the agreed plan and its next due step; (3) only the recent messages of the current thread verbatim; (4) the specific decision for this call. This also gives the model the facts to judge "have I done this yet?" instead of a rule.
- Situation-specific guidance (e.g. how to write the manager report) can be loaded only on the calls that need it, rather than sitting in every prompt. That cuts the rule count each call sees.
- The judge and played people should get the same treatment: a short purpose, the facts they need, and a small rubric, not the full agent prompt.

### Gaps
- No published measurement found for multi-day, multi-party messaging agents specifically; the evidence is from QA, coding and memory benchmarks.

## 6. Patching prompts after each failure: anti-patterns and better processes

### Takeaway
One-rule-per-failure patching is the anti-pattern every source warns about, directly or by implication: it creates edge-case rule lists, contradictions, and overload. The better process is error analysis across many traces, grouping failures into a few causes, fixing the cause (often missing context or a missing reason), and checking the fix on the whole set, not the one case.

### Cited Findings
- [guidance] Anthropic advises against stuffing "a laundry list of edge cases" into the prompt; use principles and canonical examples — [Anthropic, Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [guidance] Error analysis: read real traces, write free-text notes on each (open coding, noting the first failure since early errors cause later ones), then group into a failure taxonomy and count (axial coding, called the most important step). Keep going until new traces show no new failure types; about 100 traces — [Hamel Husain, LLM Evals FAQ](https://hamel.dev/blog/posts/evals-faq/)
- [guidance] Fix obvious prompt bugs and missing instructions directly; build evaluators only for failures that persist. "Write evaluators for errors you discover, not errors you imagine." Some failures need engineering, not prompt changes — [Hamel Husain, LLM Evals FAQ](https://hamel.dev/blog/posts/evals-faq/)
- [guidance] LLM judges: binary pass/fail, one judge per failure type, use code checks where possible; validate against 100–200 human labels per failure type with train/dev/test splits, tracking true-positive and true-negative rates; inspect disagreements first (often missing context). One domain expert ("benevolent dictator") sets the quality bar — [Hamel Husain, LLM Evals FAQ](https://hamel.dev/blog/posts/evals-faq/)
- [guidance] Review prompts for contradictions before shipping; OpenAI offers a prompt optimizer for finding them; use metaprompting with minimal edits — [GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
- [guidance] When migrating to newer models, remove anti-laziness and aggressive instructions that were needed for older ones — [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [measured] Adding instructions has a compounding cost (curse of instructions; IFScale) — see section 2.

### Inferences
- A practical rewrite process for WASEL:
  1. Collect the failed and passed plays; tag each failure with its root cause (missing fact in context, unclear goal, conflicting rules, rule misapplied, model reasoning error, engineering bug).
  2. For each of the ~200 firm lines, ask: what goal does it protect? Group lines by goal. Expect perhaps 10–20 goals.
  3. Rewrite each goal as a short principle with its reason and, where judgment is hard, one or two varied examples. Keep firm "never" only for severe, irreversible harms, and enforce those in code where possible.
  4. Move facts the model was being told to "remember" by rule (what was done, what was promised) into the structured case state.
  5. Re-run all stories, not just the one that failed, and compare pass rates before and after. Keep a regression set.
- A rule added after a play should state the general principle and reason, not the story's specifics, consistent with the owner's existing "keep agent fixes general" direction.
- Fix the judge and played people with the same method; a judge with many rules will misapply them the same way, which makes scores unreliable. Check the judge against the owner's own pass/fail labels.

### Gaps
- I found no controlled study measuring "incremental patching" vs "principled rewrite" outcomes directly; the case against patching rests on the instruction-overload evidence plus practitioner guidance.
- Did not fetch the second half of Hamel's FAQ or Eugene Yan's writing; their additional points are not included.
