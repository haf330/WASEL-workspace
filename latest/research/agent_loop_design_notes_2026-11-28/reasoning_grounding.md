# Making agents reason about the situation and stop inventing facts

Scope: techniques and evidence relevant to WASEL (a cheap model at medium reasoning running a
multi-party WhatsApp coordination loop, plus a low-reasoning LLM judge and low-reasoning LLM-played
people). Sources marked [pre-2024] are older; most were published at 2024 venues. Numbers marked
"(abstract, not re-checked)" come from the paper's abstract as widely reported and were not fetched
in this session.

## 1. Does writing an explicit situation summary / belief state before acting help?

### Takeaway
Yes, modestly, and mainly in policy-heavy, multi-step tool loops. The measured gain comes from a
structured "stop and think about what I just learned" step with domain-specific examples, not from
generic "think step by step". Anthropic now says built-in extended thinking does the same job in most
cases. No source found measures a free-text "situation summary" field in isolation.

### Cited Findings
- Anthropic's "think" tool (a no-op tool where the model writes notes mid-task) on tau-bench airline,
  Claude 3.7 Sonnet: pass^1 rose from 0.370 (baseline) to 0.570 with think tool plus an optimized
  domain prompt, reported as a 54% relative gain. The post's table gives 0.332 to 0.584, so its text
  and table disagree slightly. Think tool without the domain prompt: 0.404; extended thinking: 0.412.
  — [Anthropic engineering, "think" tool](https://www.anthropic.com/engineering/claude-think-tool)
- Same post, tau-bench retail: 0.812 with think tool vs 0.783 baseline vs 0.770 extended thinking;
  pass^5 0.626 vs 0.583. SWE-bench: isolated effect about 1.6% average. — [Anthropic](https://www.anthropic.com/engineering/claude-think-tool)
- The biggest gain came from a domain-specific prompt with worked examples of how to reason about
  tool results (which rules apply, what info is still missing, whether the plan is compliant). It
  helps most for analysing tool outputs, policy-heavy settings and sequential decisions where errors
  are costly; it does not help single or parallel calls or simple instruction following. — [Anthropic](https://www.anthropic.com/engineering/claude-think-tool)
- A 15 Dec 2025 update to the post says extended thinking has improved and is now recommended over a
  dedicated think tool in most cases. — [Anthropic](https://www.anthropic.com/engineering/claude-think-tool)
- ReAct [pre-2024, 2022]: interleaving written reasoning with actions beat acting-only baselines,
  +34% and +10% absolute success on ALFWorld and WebShop (abstract, not re-checked); reasoning traces
  also let the model update its plan from observations. — [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- Plan-and-Act (ICML 2025): a separate Planner writes a high-level plan, an Executor turns steps into
  actions, and the Planner re-plans on feedback; reported state of the art on WebArena-Lite (53.94%
  in arXiv v3; 57.58% in the ICML version). Its strong result depended on fine-tuning both models on
  synthetic plan data, and a later paper criticises the planner as not grounded in the environment. —
  [Erdogan et al.](https://arxiv.org/abs/2503.09572); [ICML poster](https://icml.cc/virtual/2025/poster/43522)
- Multi-turn context: across 15 LLMs, performance drops on average 39% when the task information
  arrives over several turns instead of one; the loss is mostly unreliability. Models make early
  assumptions, attempt final answers too soon, then rely on them and "do not recover". — [Laban et al., LLMs Get Lost in Multi-Turn Conversation](https://arxiv.org/abs/2505.06120)

### Inferences
- WASEL's failure "answering the words of a question instead of the situation" matches the Laban
  pattern: the model latches onto the latest turn and early assumptions. A per-turn written situation
  state (what each person said, what is confirmed, what is still unknown, what the plan is) is the
  closest tested analogue to the think-tool result, and its value likely depends on giving the cheap
  model a few worked examples of the reasoning, not a list of rules.
- Because the Laban gain is about reliability, a short rewritten state that replaces the long raw
  history (rather than adding to it) may help more than extra prose reasoning. This is untested here.

### Gaps
- No source found that A/B tests an explicit "belief state" or theory-of-mind summary inside a
  multi-party agent loop. Theory-of-mind prompting papers (e.g., perspective-taking prompts) were not
  checked in this session.
- No think-tool results for small or cheap models; all Anthropic numbers are for Claude 3.7 Sonnet.

## 2. Reflection, self-critique and verification: gains and limits

### Takeaway
Self-critique works when the critic gets new, external information (a tool result, a search, a test,
the original message). Critique from the same model with no new information usually does not fix
reasoning and can make it worse. Verification that answers check questions independently of the draft
is the strongest prompt-only result for reducing invented facts.

### Cited Findings
- Huang et al. (ICLR 2024) [pre-2024 preprint]: "intrinsic" self-correction (no external feedback)
  does not improve reasoning and sometimes lowers it; earlier positive results relied on oracle
  correctness labels; self-correction also lost to simple baselines using the same number of calls
  (e.g., majority vote). It does help style or appropriateness. — [Huang et al.](https://arxiv.org/abs/2310.01798)
- Kamoi et al. (TACL 2024) critical survey: no prior work shows successful self-correction from
  feedback by prompted LLMs on general tasks; self-correction works when reliable external feedback
  exists; large-scale fine-tuning enables it. Many positive studies used unfair setups. — [Kamoi et al.](https://aclanthology.org/2024.tacl-1.78/)
- CRITIC (ICLR 2024) [pre-2024 preprint]: letting the model check its output with tools (search,
  code interpreter, calculator) and then revise gives consistent gains; relying on self-correction
  without external feedback gives modest gains or worse, and all tested LLMs were unreliable at
  validating their own results. — [Gou et al., CRITIC](https://arxiv.org/abs/2305.11738)
- Chain-of-Verification (Findings ACL 2024) [pre-2024 preprint]: draft, plan check questions, answer
  them, revise. Llama 65B Wikidata list precision 0.17 to 0.36; longform biographies FActScore 55.9 to
  71.4 (+28%). The "factored" variant, which answers each check question without seeing the draft,
  worked best, because a model that sees its draft tends to repeat the same hallucinations. — [Dhuliawala et al.](https://arxiv.org/abs/2309.11495)
- Reflexion [pre-2024, 2023]: verbal self-reflection stored in memory across trials; 91% pass@1 on
  HumanEval vs 80% for GPT-4 (abstract, not re-checked). Its signal came from test or environment
  feedback across repeated attempts. — [Shinn et al., Reflexion](https://arxiv.org/abs/2303.11366)
- Self-Refine [pre-2024, 2023]: about 20% absolute average improvement across seven tasks, mostly
  preference-style tasks such as dialogue and rewriting (abstract, not re-checked). — [Madaan et al., Self-Refine](https://arxiv.org/abs/2303.17651)
- A 2025 benchmark (CorrectBench) reports a more favourable picture, with self-correction improving
  accuracy on some complex reasoning tasks; this conflicts in part with Huang/Kamoi. — [CorrectBench](https://arxiv.org/abs/2510.16062)

### Inferences
- A WASEL step that asks the same model "check your report" with the same context is the weak form.
  The strong form is factored checking: pull each factual claim out of the draft report, then look
  each one up in the actual message log (a lookup, not a judgement) and drop or fix claims with no
  matching message. This matches CoVe's factored variant and CRITIC's tool-feedback idea.
- Repeated questions are a cheap external signal: code can check "was this already asked or
  answered?" against the log, which is more reliable than asking the model to notice.

### Gaps
- No measured results found for self-critique in multi-party messaging agents specifically.

## 3. Reasoning effort, model size, and when the model is the bottleneck

### Takeaway
More reasoning and bigger models help agent reliability on average, but not uniformly: longer
reasoning can hurt on tasks with distractors or long constraint tracking, and stronger reasoning
models have hallucinated more on factual recall. Small models carry less world knowledge and
hallucinate more. Prompt and design changes can move a small model about as much as a model upgrade
on narrow benchmarks.

### Cited Findings
- tau-bench (ICLR 2025): GPT-4o with function calling succeeded on under 50% of tasks (about 61%
  retail, 35% airline pass^1) and was inconsistent: pass^8 in retail under 25%. — [Yao et al., tau-bench](https://arxiv.org/abs/2406.12045)
- Inverse scaling in test-time compute (TMLR 2025, Anthropic Fellows): on some tasks, longer reasoning
  lowers accuracy. Failure modes: Claude models get more distracted by irrelevant information; o-series
  models overfit to problem framing; models drift toward spurious correlations; all models struggle
  to keep focus on complex deductive tasks with constraint tracking. A critique notes length and
  error may both be caused by confusion. — [Gema et al.](https://arxiv.org/abs/2507.14417); [Anthropic alignment blog](https://alignment.anthropic.com/2025/inverse-scaling); [LessWrong critique](https://www.lesswrong.com/posts/gbJJpm92jtxiD9zag)
- A January 2026 preprint reports that with contextual distractors, longer reasoning consistently
  hurts across benchmarks and models (not checked in detail). — [Lost in the Noise](https://arxiv.org/pdf/2601.07226)
- OpenAI o3/o4-mini system card (Apr 2025): PersonQA hallucination rate 0.33 for o3, 0.48 for
  o4-mini, 0.16 for o1. OpenAI attributes o4-mini's rate to size ("smaller models have less world
  knowledge") and o3's to making more claims overall. — [OpenAI system card](https://cdn.openai.com/pdf/2221c875-02dc-4789-800b-e7758f3722c1/o3-and-o4-mini-system-card.pdf)
- OpenAI's GPT-5 prompting guide: default reasoning effort is medium; many workflows reach
  consistent results at medium or low; lower effort reduces exploration depth. — [OpenAI GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
- OpenAI reported 96.7% for GPT-5 on tau2-bench telecom, without stating the effort setting. — [OpenAI, GPT-5 for developers](https://openai.com/index/introducing-gpt-5-for-developers/)
- A practitioner write-up (not peer-reviewed): rewriting the domain policy prompt for GPT-5-mini on a
  20-task tau2 telecom subset raised pass^1 from 0.55 to 0.675 and pass^2 from 0.40 to 0.50. — [Quesma blog](https://quesma.com/blog/tau2-benchmark-improving-results-smaller-models)
- Think-tool result above: a structured prompt with examples moved Claude 3.7 Sonnet more on airline
  (0.37 to 0.57) than switching on extended thinking (0.41). — [Anthropic](https://www.anthropic.com/engineering/claude-think-tool)

### Inferences
- Signs the small model is the bottleneck: errors persist after the context clearly contains the
  answer and the instruction is plain; the same case fails differently on reruns (low pass^k); a
  stronger model on the same prompt and context fixes it. A cheap test is to replay a few failing
  WASEL cases once with a stronger model or higher effort. If they pass, the model is the bottleneck
  for those cases; if they still fail, the design or context is.
- Raising effort for the judge and played people from low is plausible for timeline errors (they are
  constraint-tracking problems), but inverse-scaling results warn against assuming more is always
  better when the transcript has many irrelevant messages. Trimming the context is a parallel lever.

### Gaps
- No official tau2-bench breakdown of pass^k by reasoning effort for one model was found.
- No public data on "GPT-6 Luna" was checked in this session.

## 4. Reducing invented facts: quotes, claim checks, known/told/unknown, structured output

### Takeaway
The strongest levers are (a) separating claims and checking each against the source independently,
and (b) tying each claim to a specific source message. Structured output is good for records and
checks, but forcing reasoning into a strict format can lower reasoning quality on some models; let the
model reason freely first, then fill the structure.

### Cited Findings
- CoVe factored verification: answering check questions without the draft in view stops copying of
  earlier hallucinations (numbers in section 2). — [Dhuliawala et al.](https://arxiv.org/abs/2309.11495)
- CRITIC: external lookups are what make revision reliable. — [Gou et al.](https://arxiv.org/abs/2305.11738)
- "Let Me Speak Freely?" (EMNLP 2024 Industry): format restrictions (JSON/XML/YAML instructions, JSON
  mode) significantly lowered reasoning scores (GSM8K, Last Letter), with stricter constraints hurting
  more; they helped classification; answering in natural language first and then converting
  ("NL-to-Format") reduced the loss. — [Tam et al.](https://arxiv.org/abs/2408.02442)
- Rebuttal (.txt, vendor blog): argues the study conflated structured generation with JSON mode and
  that well-designed structured generation matches or beats free text. — [dottxt, "Say What You Mean"](https://blog.dottxt.ai/say-what-you-mean.html)
- Independent replication: structured output was as good or better for Llama-3-8B, but the rebuttal's
  claim did not hold for GPT-4o-mini. — [Dylan Castillo](https://dylancastillo.co/posts/say-what-you-mean-sometimes.html)
- A 2026 preprint proposes "think before constraining" decoding, i.e., free reasoning followed by
  constrained output (not checked in detail). — [arXiv 2601.07525](https://arxiv.org/html/2601.07525v1)
- Anthropic's think-tool guidance includes asking the model to list what information is still
  missing before acting. — [Anthropic](https://www.anthropic.com/engineering/claude-think-tool)

### Inferences
- For WASEL reports: require each factual claim in a manager report to carry the id or time of the
  message it came from, then have code check that the cited message exists and is from that person.
  Unquoted claims become "unknown" or are removed. This converts hallucination detection from a
  judgement into a lookup, which avoids the self-correction weakness.
- A three-way label per fact ("confirmed by X at time T" / "said by X, not checked" / "unknown")
  directly targets invented calls and invented customer hours. No paper found tests this exact label.
- Keep the reasoning step in free text and the final record in a schema (the NL-to-Format pattern),
  since the format-cost evidence is mixed and model-dependent.

### Gaps
- No controlled study found on "cite a message id for every claim" in conversational agents. Citation
  benchmarks (e.g., ALCE) and Anthropic's Citations API were not checked in this session.

## 5. LLMs simulating people, and LLM judges on timelines

### Takeaway
LLM-played people are measurably unlike real people: they are more cooperative, positive and easier,
they drift from their persona over long chats, and agent scores change by several points depending on
which model plays the user. LLM judges degrade as temporal constraints grow; direct evidence on judges
misreading conversation timelines is thin.

### Cited Findings
- "Lost in Simulation" (2026): on tau-bench retail with a human study in four countries, agent success
  varied up to 9 percentage points across user-simulator LLMs; simulators underestimated agents on hard
  tasks and overestimated on moderate ones, and introduced conversational artefacts. — [Seshadri et al.](https://arxiv.org/abs/2601.17087)
- Sim2Real study (2026): replacing tau-bench's simulator with 451 real people across 165 tasks; best of
  31 simulators scored 76.0 on a user-similarity index vs 92.9 for humans; simulators created an "easy
  mode" and gave uniformly positive feedback. — [arXiv 2603.11245](https://arxiv.org/abs/2603.11245)
- tau-bench itself relies on an LLM-simulated user, so its scores inherit this issue. — [Yao et al.](https://arxiv.org/abs/2406.12045)
- Persona fidelity declines over extended dialogues across seven models. — [Persistent Personas?](https://arxiv.org/abs/2512.12775)
- Persona consistency can be measured (prompt-to-line, line-to-line, Q&A consistency) and improved
  with multi-turn RL for simulated patients and students. — [Abdulhai et al.](https://arxiv.org/abs/2511.00222)
- A 2026 preprint on formal methods and LLMs reports judge accuracy falling as time gaps, number of
  constraints and number of propositions grow, and advises not relying on the model alone for
  verification (not checked in detail). — [arXiv 2605.16198](https://arxiv.org/pdf/2605.16198)
- Inverse scaling results: all tested models struggle to keep focus on deduction with constraint
  tracking. — [Gema et al.](https://arxiv.org/abs/2507.14417)

### Inferences
- A played driver inventing a customer's hours fits the "simulators fill gaps cooperatively" pattern.
  Giving each played person an explicit list of what they know and an instruction to say "I don't
  know" otherwise is the analogue of the known/told/unknown split.
- A judge claiming "nobody said this" when a message did say it is a lookup failure. Give the judge a
  numbered, timestamped transcript and require it to quote the message id for every "said / not
  said" verdict, then check the quote with code. Treat judge verdicts without a verifiable quote as
  invalid.

### Gaps
- No peer-reviewed study found specifically on LLM judges misreading who-said-what-when in multi-party
  chat transcripts. Classic "Test of Time" temporal benchmarks were not checked in this session.
