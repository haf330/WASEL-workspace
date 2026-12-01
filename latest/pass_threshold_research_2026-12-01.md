# What pass rate counts as a "good" scorecard run? (research, 2026-12-01)

**Short answer:** No primary source gives a universal pass bar for agent evals. With 55 stories played once, 80% and 86% are too close to tell apart statistically. A bar of **80%, measured on counted plays only**, is reasonable, if the "not counted" rule is strict and the count of excluded plays is always reported.

## 1. Simulated people make mistakes, and benchmarks measure it

- In τ²-bench, annotators checked gpt-4.1 conversations for user-simulator errors. Any error: airline 47%, retail 40%, telecom 16%. **Critical** errors (ones that block the task): airline 13%, retail 12%, telecom 6%. Source: τ²-bench paper, Section 4.3, Table 2. https://arxiv.org/html/2506.07982
- The authors say telecom is lower because the domain tightly limits what the simulated user can do. https://arxiv.org/html/2506.07982
- Fixing tasks: the original τ-bench reviewed 40 failed gpt-4o runs. 4 were caused by typos or unclear user instructions, and those tasks were then fixed. https://arxiv.org/html/2406.12045 (Section 5.2). Tasks with zero or low success were rechecked for annotation problems (Appendix A).
- τ²-bench refined task instructions in repeated review rounds, using simulation results to find unclear or over-specified tasks (Appendix B.2). https://arxiv.org/html/2506.07982
- Changing only the user-simulator model moved agent success by up to 9 points. Simulators underrated agents on hard tasks and overrated them on medium tasks. https://arxiv.org/abs/2601.17087
- A study with 451 human participants found LLM simulators "excessively cooperative". They create an "easy mode" that pushes agent success above what real people produce. https://arxiv.org/abs/2603.11245
- Not verified: I found no "verified" subset of τ-bench in the primary sources I read. Fixes were made by editing tasks, not by publishing a separate subset.

**Meaning for us:** the owner's ~8% off-script rate is in line with τ²-bench's 6-13% critical simulator error rate. Simulated people can also make a story easier than real life, so a high score is not proof of real-world quality.

## 2. pass^k and what strong agents score

- pass^k is "the chance that all k i.i.d. task trials are successful, averaged across tasks". pass^1 is the plain average success rate. https://arxiv.org/html/2406.12045 (Section 3)
- Anthropic says to use pass^k "for agents where consistency is essential". https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Original τ-bench, 2024: best pass^1 was gpt-4o, at 61.2% (retail) and 35.2% (airline). https://arxiv.org/html/2406.12045 (Table 2)
- τ²-bench, 2025: gpt-4.1 scored 74% retail, 56% airline and 34% telecom. https://arxiv.org/html/2506.07982 (Section 4.2)
- The current τ²-bench leaderboard shows top combined pass^1 of about 85-88%, for example Claude Opus 4.5 at 85.3%. https://taubench.com/ (no date shown, so not verified when it was captured)
- Our stories differ from τ-bench tasks, so this is context only, not a target. One run per story is pass^1. It says nothing about consistency.

## 3. How uncertain is a score on 50-55 stories?

The method is the Wilson score interval (Wilson 1927), as given in the NIST/SEMATECH e-Handbook, Section 7.2.4.1. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

I computed 95% intervals:

| Observed rate | n = 50 | n = 55 |
|---|---|---|
| 80% | 67.0% - 88.8% | 67.6% - 88.4% |
| 86% | 73.8% - 93.0% | 74.5% - 92.8% (47/55 = 85.5%) |

From binomial math (my calculation, n = 55):
- An agent whose true rate is 86% will score under 80% in about **8%** of runs.
- An agent whose true rate is 86% will score under 86% in about **51%** of runs. So an 86% bar fails a truly 86% agent half the time.
- An agent whose true rate is 75% still reaches 80% in about **25%** of runs.

Anthropic's paper "Adding Error Bars to Evals" (Miller, 2024) recommends reporting standard errors and using clustered errors when questions come in related groups. It also recommends comparing two versions on paired, per-question differences, and using power analysis to check whether an eval can test the claim. https://arxiv.org/abs/2411.00640, https://arxiv.org/html/2411.00640

**Meaning for us:** a single run of 55 stories has an uncertainty of about ±10 points. Story families sharing one skill make the true uncertainty a little wider (clustering). Use per-story paired comparisons when judging whether an agent change helped.

## 4. Published guidance on acceptance thresholds

- Anthropic gives no target pass rate. Capability evals "should start at a low pass rate", and regression evals "should have a nearly 100% pass rate". A 0% pass rate over many trials "is most often a signal of a broken task". https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- "Towards a Science of AI Agent Reliability" proposes 12 metrics across consistency, robustness, predictability and safety. It sets no pass/fail cutoff. https://arxiv.org/abs/2602.16666
- I did not find a universal threshold in the Anthropic, Sierra/τ-bench or reliability papers above. I did not check OpenAI's eval docs or HELM in detail, so that is **not verified**, though neither is known to set one.

**Plainly: no primary source says "X% is good".** The bar is a project choice.

## Recommendation

**Use 80%, measured on counted plays only, and always report the excluded count and the interval next to it.**

Why:
1. **Noise from simulated people.** About 8% of plays go off script, matching τ²-bench's 6-13% critical simulator errors. If those plays counted as failures, a truly 86%-good agent would fall to about 79% for reasons outside its control.
2. **Sample size.** At n = 55, 86% and 80% sit inside each other's 95% intervals. An 86% bar fails a truly 86% agent about half the time. An 80% bar passes it about 92% of the time.
3. **Benchmark context.** Top models reach about 85-88% pass^1 on τ²-bench, with fixed, well-reviewed tasks. 80% on harder, multi-party stories is a reasonable "good". It is not a low bar.

Guardrails, so "not counted" does not hide agent failures:
- Mark a play "not counted" only when a played character clearly broke its story, and write down why. Decide this before looking at whether the agent passed.
- Report counted and all-plays rates together, for example "82% of 50 counted (75% of 55 overall)".
- If more than about 10% of plays are excluded, treat the run as unreliable and fix the stories (as τ-bench did) rather than accept the score.
- Do not treat a change of under about 10 points between two single runs as real. Compare story by story.
