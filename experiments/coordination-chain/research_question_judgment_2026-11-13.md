# Why the open agent picks weak questions — research, 2026-11-13

**Status:** diagnosis and proposals only. No runtime, prompt or settings change, no model call,
play or bench. Owner request (haf330, 2026-11-13) after R130. Base workspace `9ed3d3c`, app `22e8229`.

## Short answer

The evidence does not point to hallucination. Every R130 question matches an item in the
playbook we give the model, often almost word for word. The model appears to walk that list
and pick the next unanswered item. It does not appear to ask which answer would change what
happens next. Published work describes the same failure: models prompted to "ask questions"
ask worse ones unless they are made to estimate what each answer would change. Our prompt
adds to this. It is long, its goals pull in different directions, and some playbook
conditions are hard to read.

This is an inference from one stopped play, R129's read-only checks and the prompt text.
It is not a measured cause.

## Correction to the R130 assessment given in chat

Three of the criticisms in Claude's in-play assessment were wrong or too strong:

- **Proof.** "Did not ask for proof" is not a model failure. `open/prompts/decide.md:37`
  forbids asking anyone to "prove or repeat what they said".
- **Timing.** The driver had already given the time ("around noon") and the action ("rang the bell").
  Timing was known, not missed.
- **Exact address.** The exact-address question is defensible. A wrong door would explain how both
  accounts could be true, which is what `decide.md:54` asks the agent to check ("whether they concern
  the same event, time and detail"). "Order details are correct" confirms the record, not where the
  driver physically stood. Prompt line 49 then allows one clarification before reporting. The run was
  stopped before we could see whether it would report next.

The weak R130 move is the merchant question about receiving limits, asked while the cause
was still disputed. That pattern also appears in R129.

## Evidence from this repository

R130's questions against the playbook given for "Customer not at address"
(`open/open_design.py:195`, items from `menu`):

| Sent question | Playbook item |
|---|---|
| Q1 driver: "did you go to the address or call the customer?" | E0 + E5 + E8 (own account, went, called) |
| Q2 merchant: "any limits on when or how they can receive the parcel?" | C2 "Any limit the customer gave on when or how they can receive it" |
| Q3 driver: "Was the place you went exactly the order address…?" | H5 "Whether the place the driver went is the one in the address" |

After the driver's reply, H1 (rang) and H2 (time) were answered. The remaining items were
H3 (anyone else there) and H5, and the model picked H5. That fits list completion. The
`why` fields describe a reason, but they would read the same if the list were the real
driver (see finding 4).

Prompt properties that likely contribute:

- **Competing goals.** Line 5 asks for "what would make a next step workable". Line 11 says to ask
  people what handling they propose. Report topic 5 asks for next-delivery limits. Lines 41 and 54 say
  to settle the cause only when that changes the next step. A limits question satisfies the first group
  of instructions while violating the second.
- **Density.** `decide.md` is 1,776 words. The playbook adds about 20 items, the five report topics
  and the trip conditions. The model receives every item in every case, including ones that cannot
  matter here.
- **Garbled conditions.** Several `when` texts read "only when not when E5 is no"
  (`menu.when_text` output). That is hard to parse for a person, and probably for a model.
- **No explicit value step.** The prompt says "ask only if different answers could change the
  explanation or next step" (lines 33, 85). It never asks the model to list the possible answers and
  their effects, so this is a request the model can satisfy with a plausible sentence.

## External findings

1. **Asking questions does not come for free.** In MediQ, prompting LLMs to ask follow-up questions
   *lowered* diagnostic accuracy by 11.3% relative to not asking. Gains came only after adding
   confidence estimation and abstention, meaning a decision about when to stop asking. Filtering
   irrelevant context also helped. Peer-reviewed (NeurIPS 2024).
   [MediQ](https://arxiv.org/abs/2406.00922)
2. **Making the model simulate possible answers improves question choice.** Uncertainty of Thoughts
   has the model imagine possible answers, score each question by expected information gain, and pick
   the best. It reports +38.1% task success over direct prompting across models, with fewer questions.
   Peer-reviewed (NeurIPS 2024). [UoT](https://arxiv.org/abs/2402.03271)
3. **Ask only when the answer is worth more than the cost of asking.** Dong et al. weigh a question's
   expected decision gain against the cost to the person. The method is parameter-free and matches
   tuned baselines on diagnosis, booking and e-commerce tasks. A recent preprint
   (arXiv 2601.06407), not yet replicated. [Value of Information](https://arxiv.org/abs/2601.06407)
4. **The stated reason may not be the real reason.** Turpin et al. show that chain-of-thought
   explanations often rationalize answers driven by unmentioned features (up to −36% accuracy under
   bias). Our `why` field is therefore weak evidence that the model reasoned about value. Peer-reviewed
   (NeurIPS 2023). [Unfaithful explanations](https://arxiv.org/abs/2305.04388)
5. **Irrelevant context distracts.** Adding irrelevant information sharply lowers reasoning accuracy.
   An instruction to ignore it helps only partly. Peer-reviewed (ICML 2023).
   [GSM-IC](https://arxiv.org/abs/2302.00093)
6. **Many instructions degrade adherence.** Even frontier models lose adherence as instruction count
   rises, with a bias toward earlier instructions. This was measured on keyword instructions, not
   judgment tasks, so the transfer is indirect. Peer-reviewed (NeurIPS 2025).
   [IFScale](https://arxiv.org/abs/2507.11538)
7. **OpenAI's own guidance for its reasoning models.** For GPT-5, OpenAI warns that contradictory or
   vague instructions are more damaging than for earlier models. The model spends reasoning trying to
   reconcile them, and removing them noticeably improved its example agent. It also recommends explicit
   stopping criteria for gathering context. First-party guidance for GPT-5, not for Luna (our
   `openai/gpt-6-luna`), so it is suggestive only.
   [GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
8. **Multi-turn drift is real but less relevant here.** Laban et al. find a 39% average drop in
   multi-turn tasks, driven by early assumptions the model never revisits. WASEL rebuilds a structured
   case file on every call, which probably reduces this. Preprint.
   [Lost in conversation](https://arxiv.org/abs/2505.06120)
9. **Question quality can be broken into parts.** ALFA divides a "good question" into attributes such
   as relevance and clarity, then trains on contrasting pairs. It reports a 56.6% reduction in
   diagnostic errors. This needs fine-tuning, which is out of scope for WASEL now, but its attribute
   split could serve as an evaluation rubric. [ALFA](https://arxiv.org/abs/2502.14860)

No benchmark found directly measures re-asking already-answered facts. "Learning to Ask"
(arXiv 2409.00557) counts redundant questions as one metric, which is the closest match.

## Judgments (out of 10, as explanations of R129/R130)

- **Hallucination (inventing facts):** 2/10. The notes cite real messages, and no invented fact was seen.
- **Ignoring instructions:** 4/10. It follows instructions, but the instructions conflict, so it follows
  the most concrete ones.
- **List completion over value of information:** 7/10. This best fits the question-to-item mapping and
  the outside literature. One stopped play is thin evidence.

## Proposals (not approved, not implemented)

1. **Answer-effect step (from UoT and VoI).** For each `ask`, the model writes the two or three likely
   answers and what each would change: explanation, report or manager decision. If every answer leads to
   the same action, it does not ask and reports instead. This replaces the free-text `why`. It is cheap
   and needs no new model or gate. Judgment 7/10.
2. **Hypothesis-led playbook.** Show live possible causes (the playbook already has `tested_by`) and ask
   for the question that best separates two of them, rather than a flat fact list. For R130 the live
   causes would be "wrong door", "visit happened, nobody heard" and "no visit". Only the wrong-door test
   is reachable, so after it the agent should report. Judgment 6/10, because it needs cause lists that
   are honest about what nobody can establish.
3. **Contradiction pass on `decide.md` and the playbook.** Separate "understand the cause" from
   "collect handling limits" with an explicit order, or state when limits matter. Rewrite the garbled
   `when` texts in plain words. Drop playbook items whose condition is already settled from the view the
   model sees. Judgment 6/10. This is low-risk, but it changes several things at once, so evaluate it
   separately from proposal 1.
4. **Measure question choice directly.** Freeze 8–12 case states from saved plays (R126–R130), label the
   acceptable next actions, and sample the decide call several times per state. This tests proposals
   1–3 for a few cents without full plays, in line with τ-bench pass^k. It complements the owner's
   single-run play practice rather than replacing it. Judgment 8/10 as the way to tell whether any
   change helped.

Recommended order: 4 (baseline), then 1, measured on the same set. Then 3, measured separately.
Each needs owner approval before any prompt or runtime change or model call.
