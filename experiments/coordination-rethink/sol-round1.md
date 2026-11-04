## My position

**R048 is mainly a control and representation failure, not evidence that Luna needs more freedom or more prompting.** The code can validate that a cited claim exists. It cannot tell whether the claim supports the cause, whether two causes are really the same, or whether the proposed action can work. The trace shows all three gaps.

### 1. Ranked diagnosis

1. **The workflow forces broad contact before evidence can guide contact.** The prompt tells the model to ask the merchant and every useful holder on the first call (`decision_instructions.md:53–59`). The `wait` check reinforces this by refusing to sleep until those people have been asked (`tools.py:1297–1335`). R048 therefore sent two questions before either answer arrived. The owner’s serial preference is reasonable, but *strictly* one person at a time would let a silent person block the case. I would use a short wait, then allow the next contact if the first is silent.

2. **The cause record lets an explanation change identity.** A cause is saved by number, with a mutable description and state (`decision.py:264–287`; `tools.py:692–726`). In R048, cause 3 changed from “no delivery attempt” to “incomplete address” under the same number. The unanswered attempt question ceased to appear as an open cause. Citation checks validate reference numbers, not what those references prove (`tools.py:678–713`). This is why the final report can say “Still open: Nothing” while listing two unknowns.

3. **The stopping rule rewards spent questions, even repeated ones.** The model may propose after three questions per useful person (`decision_instructions.md:59–62`); code counts messages, not distinct facts resolved (`tools.py:175–191, 806–816`). R048 spent holder questions repeatedly establishing parcel possession and an attempt. It never established the time of the call. A reviewer send-back could have raised the limit, yet the reviewer called the questions exhausted.

4. **The reviewer has authority without a reliable check.** It makes a blind conclusion and then reads the agent’s path (`review.py:84–103`). In R048 its blind view favored customer unreachability; its final verdict accepted the address-led solution and marked every step correct. The manager then saw “An independent review … found no problem.” Earlier local results also show harmful send-backs and no demonstrated net gain (`stage4_agent_redesign.md`, R042–R045). This is a finding about *this reviewer*, not proof that review never helps.

5. **The proposal conflates diagnosis, record correction, and action.** R048 presented three “Most likely cause” entries: a questionable recorded label, an address claim, and unreachable customer. It proposed obtaining a precise address even though the merchant had just said the customer was not answering. Address detail may still matter; it does not by itself resolve when a reattempt can succeed. The current `ProposalDraft` gives one free-text solution and no checkable prerequisite or fallback (`decision.py:64–71`).

One correction to the supplied findings: the agent **did ask** whether the holder attempted delivery, more than once. The failure was that it did not get a clear answer about a physical attempt and later lost that open question.

### 2. Research and limits

[RCACopilot, *Automatic Root Cause Analysis via Large Language Models for Cloud Incidents*](https://arxiv.org/abs/2305.15778) supports collecting targeted diagnostic evidence before classifying a cause. Its Microsoft incident results are credible **within cloud operations**, but only weakly transferable to disputed human accounts. [RCAgent, *Cloud Root Cause Analysis by Autonomous Agents with Tool-Augmented Large Language Models*](https://arxiv.org/abs/2310.16340) reports gains from tools and context management; it does **not** establish that a free loop is best here.

[Kim et al., *Why Do AI Agents Systematically Fail at Cloud Root Cause Analysis?*](https://arxiv.org/abs/2602.09937) is stronger evidence for auditing the **path**, not just the final label: across 1,675 cloud-agent runs, incomplete exploration and misread data persisted across model tiers, and prompt changes alone did not solve the dominant failures. Its relevance is architectural, not delivery-specific. [STAR, *A Stage-attributed Triage and Repair framework for RCA Agents in Microservices*](https://arxiv.org/abs/2605.15581) supports locating a faulty stage before repair. Its reported gains are promising but not a reason to import its graph framework. Anthropic’s [*Building effective agents*](https://www.anthropic.com/research/building-effective-agents) recommends evaluator–optimizer loops when criteria are clear and improvement is measurable. That is engineering guidance, not evidence that WASEL’s same-case reviewer works. **The hype would be claiming a graph, hypothesis tree, or second model fixes this dispute by itself.**

### 3. Design I would try

Keep the event-driven coordinator. On each wake, code rebuilds an evidence ledger from records and attributed replies. Luna chooses **one next fact and one contact**, or proposes waiting or stopping. Code checks that the fact has not already been answered, the contact is eligible, a reply is not already pending for that fact, and the question budget remains. A silent contact gets the existing reminder and deadline; after a bounded wait, the model may ask another person. The deadline still forces a proposal with explicit unknowns.

Store stable hypothesis IDs with separate fields for **failure mechanism**, **record-label accuracy**, evidence for and against, deciding fact, and fact status. A materially new mechanism gets a new ID; the old one remains visible as open or ruled out. Use a small set of *diagnostic prompts*, not per-reason company playbooks: no verified company rules support those yet (T009).

Before sending, code requires one primary diagnosis or “undetermined,” outstanding material facts, and a proposed action with prerequisites and a fallback for silence. Luna decides the causal interpretation and writes the question and recommendation. Code enforces identity, state, citation existence, contact and timing limits, and internal consistency. Replace the whole-path reviewer with a narrow, optional challenge against these explicit fields; retain its disagreement for the manager, but remove the unconditional “found no problem” claim. Split `tools.py` by investigation, proposal, and follow-through responsibilities; delete the investigation’s old free-loop fallback only after the new path is verified.

### 4. Keep

Keep durable wakes and deadlines, independent attributed claims, phone comparison, reply routing, send deduplication, the manager’s authority, and the rule against customer contact.

### 5. Test

Now: replay saved R048 states offline; assert cause identity survives revisions, repeated questions consume no *new fact* budget, unknowns remain visible, and a plan dependent on an unreachable customer is flagged. Have the owner score diagnosis, question usefulness, and feasible recommendation separately. Later: use paired, versioned Luna runs on invented cases plus a few owner-played cases. Compare correct causes, actionable proposals, repeated questions, wasted contacts, elapsed simulated time, and cost. A conclusion-kind pass alone is insufficient.

**Weakest claim:** a structured hypothesis store will improve Luna’s causal judgment; it may only make errors easier to see. **Attack this question:** can we get most of the gain by changing the first-contact rule and proposal format, without adding persistent hypothesis machinery?

No files were changed, and no live tests were run.