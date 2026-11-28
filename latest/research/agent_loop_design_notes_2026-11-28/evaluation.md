# How LLM agents are evaluated in practice (for WASEL's simulator, judge and release decisions)

Researched 2026-11-28. Sources marked [older] are before 2024. "Measured" means the source reports data; "opinion" means practitioner advice without a controlled study. Several arXiv items were read only at abstract level; this is noted where it matters.

## 1. tau-bench / tau2-bench (Sierra): simulated users, pass^k, policies, simulator failures

### Takeaway
tau-bench grades the final database state, not the path, and uses pass^k (all k repeats succeed) to expose inconsistency. tau2-bench measured its own user simulator by hand and found 16-47% of conversations had simulator errors (6-13% critical); the fix that worked best was constraining the simulated user with tools and observable state rather than long natural-language instructions.

### Cited Findings
- Measured: tau-bench has an LLM-played user, a domain agent with API tools and a policy document; success = end-of-conversation database state equals an annotated goal state. pass^k measures reliability across repeated trials; in retail, pass^8 was below 25% even for gpt-4o-class agents, and state-of-the-art agents solved fewer than half of tasks — [tau-bench, Yao et al. 2024](https://arxiv.org/abs/2406.12045)
- Opinion/acknowledged limitation: tau-bench's authors note user instructions may contain typos or ambiguities and lack domain knowledge a real user has — [tau-bench PDF](https://arxiv.org/pdf/2406.12045) (via search summary)
- Measured: tau2-bench hand-annotated simulator behaviour (two annotators, gpt-4.1 as user and agent). Each user turn was checked against four criteria: follows simulator guidelines, follows its user instructions, uses user tools correctly, natural and consistent continuation. Error rates: Airline 47% of conversations (13% critical), Retail 40% (12% critical), Telecom 16% (6% critical). "Critical" = blocks task completion, e.g. stating an intent that contradicts the user goal or an irrecoverable state change — [tau2-bench, Barres et al. 2025](https://arxiv.org/html/2506.07982v1)
- Measured/interpretation: Telecom's lower error rate is attributed to design: the environment "tightly constrains user behavior" through affordances (the user has its own tools and state in a "dual-control" setup), instead of relying on natural-language specs — [tau2-bench](https://arxiv.org/html/2506.07982v1)
- Measured: pass^1 for gpt-4.1: 74% retail, 56% airline, 34% telecom; pass^k falls faster with k in telecom (less consistent) — [tau2-bench](https://arxiv.org/html/2506.07982v1)
- Measured: tau2 ablations separate reasoning errors from communication/coordination errors by comparing no-user vs dual-control modes; performance drops substantially with a user in the loop — [tau2-bench abstract](https://arxiv.org/abs/2506.07982)
- Measured (2026): Replacing tau-bench's LLM user with 451 real humans on 165 tasks and benchmarking 31 simulators: simulators are "excessively cooperative," uniform in style, lack frustration/ambiguity, creating an "easy mode" that inflates agent success; simulated users give uniformly more positive feedback; more capable models are not necessarily better simulators; binary rule-based reward misses much of human-perceived quality — [Mind the Sim2Real Gap, 2026](https://arxiv.org/abs/2603.11245) (abstract; USI 76.0 best simulator vs 92.9 humans per search snippet)
- Measured (2026): Swapping only the user-simulator model moved a GPT-4o agent's retail success from 67.0% to 75.9% (up to ~9 points). Simulated users asked questions in 18.8% of turns vs 9.8% for humans and were polite in 39.2% vs 19.9%. Simulators underestimate success on the hardest tasks and overestimate on moderate ones. Recommendation: report results across several simulator models — [Lost in Simulation, 2026](https://arxiv.org/html/2601.17087v2)
- Opinion/analysis (2026): tau-bench's simulated user cannot decline or abandon the goal, so willingness is a fixed input, not a behaviour — [Simulated Customers Never Walk Away, 2026](https://arxiv.org/pdf/2606.20708) (search snippet only)

### Inferences
- WASEL's "I haven't asked her yet" stalls and invented facts are the same class tau2 calls simulator errors. tau2's own simulator, built by a well-resourced team, fails in 16-47% of conversations, so WASEL should expect, measure and filter this rather than assume it is fixable by prompt wording alone.
- The strongest lever in the evidence is structural: give each played person (driver, merchant, manager) a small set of explicit facts/actions and observable state (what they know now, what they have done), and make "unknown" answers a defined behaviour, instead of long prose sheets.
- A per-turn simulator check using tau2's four criteria (follows general rules, follows own sheet, uses own tools/facts correctly, natural continuation) maps directly onto WASEL's "unfair play" problem.
- pass^k is the right release metric for a coordination agent that must be consistent; pass@k is not.

### Gaps
- tau2 Appendix E (detailed simulator error types) was not read; the exact taxonomy of simulator errors is unconfirmed here.
- Did not find Sierra's specific prompt changes between tau-bench and tau2 for the user simulator beyond the dual-control/tool constraint.

## 2. LLM-as-judge reliability: biases, agreement, calibration, binary vs scored, per-criterion vs holistic, sample sizes

### Takeaway
LLM judges agree with humans at roughly human-human levels on easy, chance-uninflated settings, but are lenient, miss defects (low recall on "bad" cases), and are sensitive to prompt length. Practitioners converge on: binary pass/fail per criterion, a separate judge per dimension, an "unknown" option, written critiques as few-shot examples, and validating with separate true-positive and true-negative rates on ~100 labelled examples per failure mode.

### Cited Findings
- Measured [older, 2023]: GPT-4 as judge matched human preferences at over 80%, about the same as human-human agreement; documented position, verbosity and self-enhancement biases — [Zheng et al., MT-Bench / Chatbot Arena](https://arxiv.org/abs/2306.05685). Eugene Yan's summary gives magnitudes: Claude-v1 position-biased ~70% of the time, GPT-3.5 ~50%; verbosity preference >90% for Claude-v1 and GPT-3.5; self-preference +10% (GPT-4) and +25% (Claude-v1); 85% GPT-4-human agreement vs 81% human-human (ties excluded) — [Eugene Yan, Evaluating the Effectiveness of LLM-Evaluators](https://eugeneyan.com/writing/llm-evaluators/)
- Measured [older, 2023]: G-Eval (GPT-4, chain-of-thought plus form-filling, probability-weighted scores) reached Spearman 0.514 with humans on summarization, beating prior metrics; also noted bias toward LLM-generated text — [G-Eval, Liu et al.](https://arxiv.org/abs/2303.16634)
- Measured (2024): 13 judges on a high-human-agreement task: only the largest judges align reasonably, still below inter-human agreement, scores off by up to 5 points; high percent agreement can hide very different scores; judges tend toward leniency and are sensitive to prompt complexity and length — [Judging the Judges, Thakur et al. 2024](https://arxiv.org/abs/2406.12624). Per Yan's summary: GPT-4 kappa 0.84, Llama-3-70B 0.79, human-human 0.97; Llama-3-8B had 80% raw agreement but kappa 0.62 — [Eugene Yan](https://eugeneyan.com/writing/llm-evaluators/)
- Measured (multiple, summarized by Yan): judges catch "good" cases far better than "bad": GPT-3.5 identified >95% of consistent summaries but only 30-60% of inconsistent ones; GPT-4-turbo failed to lower scores for perturbed (deliberately broken) answers over 50% of the time on factuality/instruction-following; GPT-4 gave Alpaca-7B 4.7 vs humans 2.9 (leniency) — [Eugene Yan](https://eugeneyan.com/writing/llm-evaluators/)
- Measured (2024): Fine-tuned judge models act as task-specific classifiers and generalize poorly; general frontier models are more robust to scheme changes — [Eugene Yan summary of Huang et al.](https://eugeneyan.com/writing/llm-evaluators/)
- Measured (2024): "Criteria drift": users need criteria to grade outputs, but grading outputs changes their criteria; some criteria only appear after seeing outputs. EvalGen aligns judge prompts/code assertions to a user's grades on a subset — [Who Validates the Validators?, Shankar et al.](https://arxiv.org/abs/2404.12272). Per Yan: EvalGen defect recall 0.73 vs 0.49 baseline; false-failure rate 0.10 (medical) and 0.39 (product) — [Eugene Yan](https://eugeneyan.com/writing/llm-evaluators/)
- Opinion with case evidence: Critique shadowing — one principal domain expert gives binary pass/fail on "did the AI achieve the desired outcome" plus a critique detailed enough for a new employee; critiques become judge few-shot examples; fix obvious system errors before building the judge; iterate the judge until it agrees (Honeycomb: >90% agreement in three iterations). Start with ~30 examples and add until no new failure modes appear. Rejects 1-5 scales as not actionable — [Hamel Husain, Creating a LLM-as-a-Judge That Drives Business Results](https://hamel.dev/blog/posts/llm-judge/)
- Opinion: Raw agreement misleads on imbalanced data (5% failure rate means an always-pass judge scores 95%); report true positive and true negative rates separately. Aim for ~100 labelled examples per failure mode; below ~60, confidence intervals are often too wide; split train 10-20% / dev 40-45% / test 40-45% with ~30-50 of each label in dev and test — [Hamel Husain](https://hamel.dev/blog/posts/llm-judge/)
- Opinion (vendor guidance): Grade each dimension with a separate, isolated LLM judge rather than one judge for everything; use structured rubrics; give the judge an "Unknown" option to reduce hallucinated verdicts; calibrate closely against human experts — [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Opinion (vendor guidance): Pass/fail and pairwise are more reliable than open-ended scoring; add reasoning before the score; control position and verbosity bias; scale up a judge only once it consistently agrees with human annotations — [OpenAI, Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- Opinion (summary of evidence): For objective criteria (factuality, instruction-following) use direct binary scoring with precision/recall or Cohen's kappa; pairwise suits subjective criteria — [Eugene Yan](https://eugeneyan.com/writing/llm-evaluators/)

### Inferences
- WASEL's 15/15 agreement is too small to trust: with n=15 and 15 correct, the 95% lower bound on accuracy is roughly 78% (rule of three: ~3/15 = 20% possible error rate). It also likely contained few true failures, so it says almost nothing about defect recall. The later misses (missed unfair plays) and false fails (true facts called invented) are exactly the leniency/low-recall and hallucinated-verdict patterns in the literature.
- One holistic Sonnet call grading a whole transcript against many fail items is the setup both Anthropic and the literature warn against. Splitting into per-criterion binary calls (e.g. "invented fact?", "acted before approval?", "wrong cause?", "played person unfair?") with an "unknown" exit, and giving each judge the ground-truth sheets so it can check facts, should directly address "wrongly failed true facts".
- "Wrongly failed true facts" suggests the judge lacked the facts the played people had. A fact-check judge should get the private sheets and be required to quote the transcript line and the sheet line it relies on.
- Criteria drift applies to WASEL's checklist: the checklist should be revised after reading plays, not fixed up front.

### Gaps
- No controlled study found that directly compares one holistic transcript judge vs per-criterion judges on agent transcripts; the per-criterion recommendation is vendor/practitioner opinion plus indirect evidence (prompt-length sensitivity).
- Sonnet-specific judge reliability numbers were not found.

## 3. Trajectory vs outcome grading; Anthropic and OpenAI guidance

### Takeaway
Default to grading the outcome (end state), because rigid path checks penalize valid solutions; add trajectory checks only for things that matter in themselves (safety, approvals, order of consent), and read transcripts because both rule-based and outcome checks miss reasoning failures.

### Cited Findings
- Opinion (vendor): "grade what the agent produced, not the path it took"; rigid step-order checks are brittle; transcript metrics (turns, tool calls, tokens) supplement; partial credit for multi-part tasks — [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Opinion (vendor): Grader types — code (fast, reproducible, brittle, weak on nuance), model (flexible, needs calibration), human (gold standard, slow); combine as weighted, all-must-pass, or hybrid — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Opinion (vendor): Don't trust scores until you've read transcripts; reading many trials shows whether a failure is a real agent mistake or a grader rejecting a valid solution; a 0% pass rate across many trials usually means a broken task or grader; write a reference solution that passes all graders; tasks should be unambiguous enough that two domain experts agree; start with "20-50 simple tasks drawn from real failures"; separate capability evals (low pass rate) from regression evals (should be near 100%) — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Opinion (vendor): For agents evaluate tool selection, argument precision, handoff accuracy; evaluate each model interaction in a workflow in isolation; avoid "vibe-based evals"; log during development and mine logs for cases — [OpenAI, Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- Opinion (vendor, 2025): Domain experts should regularly audit LLM graders and directly review system logs — [OpenAI, evals primer](https://openai.com/index/evals-drive-next-chapter-of-ai) (search snippet)
- Measured (2025): AgentRewardBench — 1,302 web-agent trajectories, expert-labelled for success, side effects and repetitiveness; 12 LLM judges compared; no single judge excels across all benchmarks; rule-based checks used by common benchmarks tend to underreport success — [AgentRewardBench, Lù et al. 2025](https://arxiv.org/abs/2504.08942) (abstract only)
- Measured (2026): tau-bench's binary rule-based reward is largely orthogonal to human-perceived quality — [Mind the Sim2Real Gap](https://arxiv.org/abs/2603.11245)

### Inferences
- Why WASEL's code checks passed plays that read badly: outcome/rule checks (ending, who was asked first, closed on Delivered, safety words) verify surface state, not whether each message made sense or whether a cause was correctly reasoned. The literature shows rule checks both under- and over-report against expert reading. Keep code checks as necessary conditions (hard gates), not as the definition of pass.
- WASEL's "acted before approval" and "who was asked first" are legitimate trajectory checks because order is the requirement itself; "closed on Delivered" is an outcome check. Message quality and causal reasoning need model or human grading.

### Gaps
- AgentRewardBench per-judge numbers were not read.

## 4. Error analysis workflows: open and axial coding before writing checks

### Takeaway
Read traces first, write free-text notes on the first thing that went wrong (open coding), group notes into a counted failure taxonomy (axial coding), stop at saturation, and only then write code checks or judges for the categories that matter.

### Cited Findings
- Opinion (practitioner, widely adopted): Error analysis is the most important eval activity because it shows which evals to write. Steps: ~100 diverse traces; one domain expert ("benevolent dictator") writes open-ended notes; annotate at least 30 traces yourself before looking at any AI suggestions; note the first upstream failure in each trace; axial coding groups notes into categories and counts them (an LLM can help); stop at theoretical saturation; revisit often — [Husain and Shankar, Evals FAQ: error analysis](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html)
- Opinion: Avoid starting from generic predefined error lists ("hallucination", "toxicity"); let the data show failure patterns — [Pragmatic Engineer on evals](https://newsletter.pragmaticengineer.com/p/evals) (search snippet)
- Opinion: Fix obvious errors found during review before building a judge — [Hamel Husain](https://hamel.dev/blog/posts/llm-judge/)
- Measured (2024): criteria depend on outputs observed (criteria drift), supporting output-first taxonomy building — [Shankar et al.](https://arxiv.org/abs/2404.12272)

### Inferences
- For WASEL, code each play on two axes: agent failures and simulation failures (played person stalled, invented a fact, broke sheet, over-helped). The "first upstream failure" rule matters: if a played person stalls first, downstream agent failures in that play should not count against the agent.
- The existing fail-item checklist should be re-derived from coded plays and each item given a written definition with a pass and a fail example from real plays.

### Gaps
- No quantitative evidence found on how many traces are needed for saturation in agent (vs single-turn) settings; 100 is a heuristic.

## 5. Keeping simulated users faithful; detecting unfair simulations

### Takeaway
Simulated users drift, over-cooperate, over-ask and are too polite; the evidence-backed mitigations are constraining them with structured state/tools, light scripting with recurring task-relevant prompts, per-turn consistency checks against the persona/instructions, and running more than one simulator model. Unfair plays should be detected and excluded or rerun, not graded.

### Cited Findings
- Measured: tau2 per-turn simulator audit criteria and error rates (see section 1); tool/state constraints reduced errors — [tau2-bench](https://arxiv.org/html/2506.07982v1)
- Measured (2025): Three automatic persona-consistency metrics — prompt-to-line (does each line match the persona prompt), line-to-line (does it contradict earlier lines), and Q&A consistency — validated against human annotation; multi-turn RL fine-tuning cut inconsistency by over 55% for simulated patient, student and chat partner roles — [Abdulhai et al., Consistently Simulating Human Personas with Multi-Turn RL, NeurIPS 2025](https://arxiv.org/abs/2511.00222)
- Measured (2026): Simulated students' self-reported persona stayed stable while observed behaviour drifted; lightly scripted structure with recurring task-relevant prompts sharply reduced drift without model changes — [Temporal Student Persona Stability, 2026](https://arxiv.org/pdf/2605.06307) (search snippet)
- Opinion/template (2026): A persona-consistency judge that scores only the user's turns and must cite a turn index for any deduction — [Mind2Dialogue, 2026](https://arxiv.org/pdf/2609.15972) (search snippet)
- Measured (2026): Over-cooperation and "easy mode" inflate agent scores — [Sim2Real Gap](https://arxiv.org/abs/2603.11245); simulator model choice shifts scores ~9 points; prompt interventions (e.g. limiting politeness) had mixed effects across groups — [Lost in Simulation](https://arxiv.org/html/2601.17087v2)
- Measured: In simulated conversations, agents were blamed for 48.9% of failures vs 24.5% with humans, i.e. simulation shifts blame toward the agent — [Lost in Simulation](https://arxiv.org/html/2601.17087v2)

### Inferences
- Add a "simulation fairness" judge separate from the agent judge, run per played person, with the person's sheet as reference: (a) did they withhold a fact they had when asked directly, (b) state anything not on the sheet or implied by it, (c) contradict an earlier line, (d) stall without a sheet reason. Each verdict cites a turn. A play with a critical simulation fault is marked "invalid, rerun", not pass/fail.
- Reduce stalls structurally: give each played person an explicit "current state" block (what they have done, what they know) updated as the play goes, and a rule for what to do when asked something not on the sheet (say they don't know or will check, with a defined later answer), rather than leaving it to free improvisation.
- Cheap robustness check: replay a few key stories with a second simulator model; if the agent's result flips, the story or sheet is the problem.

### Gaps
- No source found that measures stalling ("I haven't asked her yet") specifically as a simulator failure mode; closest are tau2's "contradicting the goal" and over-cooperation findings.
- Fine-tuning simulators (Abdulhai) is likely out of WASEL's budget; prompt/structure-only evidence is thinner.

## 6. Budget-aware evaluation: number of runs, variance, confidence for small suites

### Takeaway
With 46 stories, statistics can only detect large changes; use repeats (k runs per story) to measure consistency, paired comparisons on the same stories to compare versions, and report confidence intervals, while treating small differences as noise.

### Cited Findings
- Measured/method (2024): Report standard errors (binary: sqrt(p(1-p)/n)); cluster standard errors when items are correlated (clustered SE was 3x naive on DROP); resampling each question K times reduces variance (K=2 cuts it by 1/3, ceiling 2/3); do not lower temperature to reduce variance; use paired differences when comparing two versions on the same items; run power analysis — detecting a 3-point difference at 80% power needs ~969 items; with n=198, K=10 repeats lowered the minimum detectable effect from 13.2% to 7.5% — [Miller, Adding Error Bars to Evals, Anthropic 2024](https://arxiv.org/html/2411.00640)
- Opinion (vendor): pass^k for consistency-critical agents; 75% per-trial success gives ~42% pass^3 — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Opinion (vendor): Start with 20-50 tasks from real failures; isolate trials from clean state; graduate saturated capability evals into regression suites — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Opinion: ~100 labelled examples per failure mode to validate a judge; under ~60 the intervals are too wide — [Hamel Husain](https://hamel.dev/blog/posts/llm-judge/)

### Inferences
- Rough arithmetic for WASEL (my calculation, using the SE formula above): at n=46 and p=0.8, SE is about 5.9 points, so a 95% interval is about +/-12 points. Only changes of roughly 15-25 points across the suite are distinguishable without repeats; per-story paired comparison (same story, before vs after) is more sensitive than comparing totals.
- Stories are clustered by kind/skill; treat stories of the same kind as correlated when judging whether a change is real.
- Budget plan consistent with the evidence: single runs while iterating (matches the owner's existing practice), k=3 repeats only on stories touched by a change and for release, release gate = pass^3 on a fixed regression subset plus zero critical safety/approval failures, with every failed or simulator-invalid play read by a human.
- Judge validation on a budget: hand-label a fixed set of plays per fail item, deliberately including real failures and simulator-invalid plays, report true-positive and true-negative rates separately, and re-run this set whenever the judge prompt or model changes.

### Gaps
- No source gives a validated minimum suite size for multi-turn agent evals specifically; the 1,000-item recommendation in Miller is for static benchmarks and is not reachable for scripted stories.
