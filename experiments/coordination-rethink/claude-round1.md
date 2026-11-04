# Claude, round 1: question strategy, reasoning, conclusions

## Diagnosis, ranked (facts from code and R048; ranking is my inference)

1. **Nothing connects investigating to what happens to the parcel.** The prompt asks "why did it fail" and then "one concrete action" (`decision_instructions.md:1-3,79`). Questions are judged by causes, not by what would change the action. The solution is never checked for feasibility: R048's solution needs a precise address from a merchant who just said the customer is unreachable. This is the owner's point 3.
2. **No plan and no ledger of facts.** Free-text `deciding_fact` and self-reported `fact_status` (`decision.py:50,53`) drift between wakes. "Could receive calls around the delivery" became "did the customer answer the call", then got marked `answered`. A message may bundle several asks (`instructions:49`, "combining what you need"), a partial answer loses the rest, and the agent re-asks the whole bundle. That is why the holder got asked about the parcel three times. The cap counts messages, not facts (`tools.py:192`).
3. **The prompt manufactures generic paths.** "Two to four alternatives, from different links, at least one the reason does not mention" (`instructions:34-35`) plus 92 lines of hints on every case, whatever the reason. So "parcel not with holder" is held even with no reason to doubt it, then spends questions. Asked first of everyone, by rule and by code (`instructions:50-51`, `tools.py:51,1318`).
4. **The working theory cannot express a conclusion.** Several `supported` causes can coexist, a label problem counts as a cause, and all print as "Most likely cause" (`tools.py:1015`). A cause number can be rewritten into a different idea (R048 cause 3), which erases an unanswered question. "Still open" is derived from open causes, so it says "Nothing" while unknowns exist (`tools.py:1067`).
5. **Stopping is a counter, not a judgment.** R048 proposed because questions ran out, not because the answer was good.

## Research

- **Asking more is not the fix; asking better and knowing when is.** MediQ (Li et al., NeurIPS 2024, arxiv.org/abs/2406.00922): prompting models to ask questions cut accuracy 11.3%; confidence-based abstention with reasoning improved it 22.3%. Relevant but medical, and with simulated patients.
- **Explicit hypothesis sets narrow well.** Uncertainty of Thoughts (Hu et al., NeurIPS 2024, arxiv.org/abs/2402.03271): on GPT-4, troubleshooting (FloDial) 67.3% success in 11.8 turns versus direct prompting 43.7% in 17.1; a mere "planning prompt" did worse than direct prompting (39.2%). Limits: yes/no answers, disjoint possibilities, simulated answerer, a benchmark. It costs many simulation calls. I would take the idea (a tracked set, questions scored by how they split it), not the machinery.
- **Value of an observation.** Decision-theoretic troubleshooting (Heckerman, Breese, Rommelse, CACM 1995; Breese and Heckerman, arxiv.org/abs/1302.3563): an observation is worth making only if expected repair cost with it is below that without it; myopic one-step choice works in practice. This is old, sound and directly the shape we need: a question is worth asking only if some answer changes the action. Assumes known probabilities and costs, which we lack, so use it qualitatively.
- **One at a time: the owner is mostly right, not fully.** Adaptive selection beats open-loop batches in principle (Golovin and Krause, adaptive submodularity), but Chen and Krause (ICML 2013) find batches incur competitively low cost next to fully sequential. Their measure is label count; ours also has latency and silence. Sequential saves questions and builds on the newest answer, and parallel protects against silence. So: one person at a time, with a short timer to move on.
- **Bias.** Anchoring is seen in LLMs, and one study (arxiv.org/abs/2412.06593) reports that chain-of-thought and reflection do not fix it. We replay last `thinking` into each wake (`decision.py:217-223`), which may carry momentum. Untested here. Clinical "diagnostic momentum" fits R048's address cause, an analogy only.
- **Weak or hype.** 5 Whys has critiques but no controlled evidence I could find; Kepner-Tregoe's support is largely its own vendor. Use Is/Is Not as a thinking aid at most. Delivery-industry pages are vendor blogs, but they agree on the shape of the options: reattempt, hold at a depot, return, limited attempts. These are not Talabetak's rules.

## Proposed design

**Case stages owned by code:** Understand the record → Investigate one fact at a time → Decide-ready → Proposal → After the decision.

1. **Playbook per recorded reason.** Code picks a short tree by reason, in place of 92 lines of hints: for "Wrong Number", first ask the holder what happened on the call (rang, off, someone else). Rang → the number is alive → when did you call, and when can the customer be reached. Someone else → compare numbers. It gives the first fact and likely next facts, with an escape hatch for what does not fit. Labelled as our draft logic, owner reviewed, not company rules (T009).
2. **Fact ledger, kept by code.** Each entry: one fact, who knows, status: needed, asked, answered, dodged, cannot-know. One fact per message. An answer that misses the fact stays open, and it is asked differently or marked dodged after one retry. It cannot quietly vanish: every open fact prints under Unknown.
3. **Next question must change the action.** The model proposes one question with "if A, do X; if B, do Y". Code refuses it if X equals Y. No such question left means stop. This replaces the cap as the stopping rule; keep a hard cap by fact as a safety net.
4. **One person at a time, silence moves on.** Ask the person most likely to know; after a short timer (say 2 hours, the current reminder point), ask the next person while the first can still reply; at the final deadline propose. Needs the owner to revise M12/M27 and retire `ASK_EVERYONE_FIRST`.
5. **Conclusion schema that forces a shape.** Failure point (exactly one); why it failed (one, with basis); record problems (the wrong label goes here); contributing factors; what is established versus claimed. Then a decision block: options the manager can choose (reattempt under a condition, hold and wait, return, ask for something), a recommended one, and what it depends on. A code or reviewer check: the option must not depend on someone reported unreachable, or must say what to do if they stay so.
6. **Causes keep identity.** Rewriting a cause into a different idea is refused; retire it with a reason and add a new one. Give at most one leading cause.
7. **Delete:** the mandatory 2–4 causes from different links, `cause_hints.md` as a wall, ask-everyone-first, bundling, and much of the reviewer's step audit (see below).

Reviewer: I doubt the long audit. Code can check ledger facts, and a small focused model check can ask only "does the recommended option follow, and is it possible given what we were told?" I want your evidence here.

## Testing

Offline: replay saved case files as fixed decision points (M58), checked by code: did it ask a new fact, one fact, does the answer change the action, does the solution depend on someone unreachable. Add owner-played transcripts as golden paths. A Luna CLI session can try a draft prompt on a saved case file. Later: replay, then a few owner plays, including scenarios that have no playbook.

## Weakest claim, and my attack question

Playbooks could overfit to our 15 invented scenarios and the 5 reasons in them, with real reasons unverified (T009), and may just move prompt patching into trees. Attack this: can the if-A-do-X rule alone give most of the gain, with no playbook at all?
