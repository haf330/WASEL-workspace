# WASEL playbooks, code limits and system limitations — 2026-11-12

**Status:** research and design proposal. No implementation or model-quality claim. Talabetak-specific permissions and
capabilities remain unresolved under T009.

**How it was made.** At the owner's request (haf330, 2026-11-12), GPT-6 Astra (through the Codex CLI, high reasoning
effort, read-only, web search) researched primary sources with the workspace as context, in two rounds. Claude briefed it,
checked three of its repository claims and two of its sources (all held), pushed back on scope, time, evaluation size,
wording ownership, immediate requests and role statements, and Astra revised the plan. The full answers are in the ignored
`scratch/codex-research/`.

## Findings

### Findings from external sources

1. **A playbook can guide an agent without fixing every step in code.** Anthropic distinguishes workflows with predefined paths from agents that choose their own actions. This supports a small controlled shell around a flexible investigator. It does not prove that this design will outperform the alternatives in WASEL. **Authority: first-party engineering guidance; low authority for general performance claims.** [Building effective agents](https://www.anthropic.com/research/building-effective-agents).

2. **SOP representations can help, but benchmark gains are task-dependent.** SOP-Agent studies explicit procedures and decision graphs. SOPBench separately evaluates task outcomes and procedural constraints. Neither establishes a universal best representation for multi-party delivery investigations. **Authority: primary research preprints.** [SOP-Agent](https://arxiv.org/html/2501.09316v1), [SOPBench](https://arxiv.org/html/2503.08669v2).

3. **Use essential context upfront and retrieve larger details when needed.** Anthropic describes hybrid context strategies. For WASEL, keeping essential requirements out of an optional tool is a design inference, not a result directly measured in that article. **Authority: first-party engineering guidance; low authority for broad empirical claims.** [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).

4. **Worked examples are candidates for testing, not guarantees.** SOP-Agent evaluates procedural guidance and examples in particular tasks. WASEL should use a few examples that separate easily confused meanings, then test whether they help beyond those examples. **Authority: primary research preprint.** [SOP-Agent](https://arxiv.org/html/2501.09316v1).

5. **Structured output controls form, not truth.** OpenAI documents schema adherence alongside remaining content errors and refusal handling. A valid action object or source ID does not establish that the model understood a message correctly. **Authority: official product documentation, high for the documented API behavior.** [Structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

6. **Restrictions can carry a reasoning cost.** An EMNLP study reports performance losses under some output-format restrictions. This does not show that every schema or action boundary is harmful. It supports testing restrictions individually and avoiding unnecessary structure. **Authority: peer-reviewed primary study.** [Let Me Speak Freely?](https://aclanthology.org/2024.emnlp-industry.91/).

7. **One question at a time is useful guidance, not a proved WhatsApp law.** Google recommends one question per turn. Clarification research ranks questions by the usefulness of their possible answers. Applying these ideas per person, while allowing independent conversations in parallel, is a WASEL design proposal. **Authority: official design guidance and peer-reviewed primary research.** [Google conversation questions](https://developers.google.com/assistant/conversation-design/questions), [Learning to Ask Good Questions](https://aclanthology.org/P18-1255/).

8. **Test behavior families, not only overall scores.** CheckList uses tests of capabilities and expected behavior under controlled changes. WASEL should test speaker attribution, time scope, negation, partial answers, corrections, and question relevance separately. **Authority: peer-reviewed primary research.** [Beyond Accuracy: CheckList](https://aclanthology.org/2020.acl-main.442/).

9. **Repeated trials measure something that one success misses.** τ-bench introduces pass^k for success across repeated trials. Its reported model results do not transfer directly to Luna or WASEL. **Authority: primary benchmark research.** [τ-bench](https://arxiv.org/html/2406.12045v1).

10. **Simulated people need evaluation too.** τ²-bench models participants with distinct information and actions and audits simulator behavior. WASEL’s simulator should be checked for leaked knowledge, invented facts, and excessive helpfulness. **Authority: primary benchmark research.** [τ²-bench](https://arxiv.org/html/2506.07982v1).

11. **An LLM judge is another fallible model.** MT-Bench research documents position and verbosity biases and limits in judging reasoning. WASEL should use narrow criteria, supporting transcript passages, and human review of important judgments. **Authority: peer-reviewed primary research.** [Judging LLM-as-a-Judge](https://arxiv.org/html/2306.05685v4).

12. **Document the operating limits and measurement gaps.** NIST’s playbook calls for appropriate evaluation and explicit documentation of risks that cannot be measured. For WASEL, each declared limitation should name the unresolved issue, the handoff trigger, and the next owner. **Authority: official risk-management guidance; not evidence of model performance.** [NIST AI RMF: Measure](https://airc.nist.gov/airmf-resources/playbook/measure/).

### Findings from this repository

- F5 asks about receiving **today**, while its trip condition treats it as receiving **on this trip**. This is a representation mismatch.
- The message writer can change the decider’s wording. R114 records a change in time meaning.
- R113 has `conclusion_as_expected=1` despite serious errors described in its Result. That score alone is insufficient.
- R116 reached a report quickly but bundled questions and introduced an unsupported assumption about morning calls.
- R117 remains marked in progress in the inspected run log.
- The earlier 90-play bench compares older versions. It does not establish the current open design’s reliability.

Evidence: `menu/checklists.json`, `split/prompts/write_message.md`, `open/open_design.py`, [run log](../coordination-runs/log.md), and the earlier bench results.

### WASEL inference and proposal

Use the open decider with a persistent core contract, a compact case playbook, and a few contrastive examples. Code should control identities, permitted effects, lifecycle, references, report coverage, and failure exits. The model should choose questions and judge meaning, cause, and time overlap.

Start with message references. Keep model judgments visibly separate from stored message facts. Evaluate a frozen candidate across repeated cases before making another coherent revision.

### Assumptions

- The next increment stays in the experimental copy.
- Existing storage, sending, and run-recording code can be reused.
- Luna at medium reasoning remains the candidate model.
- The 15 invented scenarios are useful tests, but not a representative production sample.
- The owner controls live plays and bench authorization.
- T009 remains unresolved; owner approval of a test rule does not establish actual company capability.

## Joint plan (proposal, not built)

## 1. Joint plan: about two days

These are proposals, not implemented behavior. The estimate assumes we reuse the existing message storage, sending code, lifecycle, and run recorder. It allows roughly 14 hours of work and two hours for unexpected problems. Bench execution is separate and needs the owner’s instruction.

### 1 — Preserve question meaning and separate time scopes — about 2 hours

**First implementation step that can start without settling new company policy.** This research response remains read-only.

**What it fixes:** R114’s change from a current-trip question to a past-trip question; F5’s change from “today” into “this trip.”

**Code does:**

- Pass the decider’s final question unchanged to the sender.
- Add the order number and fixed message decorations without rewriting the question.
- Keep the original question alongside any translation.
- Remove the automatic implication that `F5=yes` means the customer can receive during this trip.
- Preserve the customer’s stated window and the driver’s stated window separately.

**Prompt says:**

> Write the question as it should be sent. Ask about one useful thing. Keep past events separate from what can happen now. “Today” does not mean “during this trip.” Being able to answer a call does not mean being able to receive the parcel.

**Check:** Scripted tests verify unchanged question text, order number handling, and the absence of the F5 implication. Short language examples cover “could not deliver,” “cannot deliver now,” “today,” and “after 5.” Those examples need live model checks later; a scripted test cannot establish language understanding.

**Writer split:** I agree with your direction, with one change: **use code for fixed additions and a translator only when needed.** Keep any confirmation request governed by its existing trigger. A translation can still change meaning, so “without rewording” is a testable goal, not a guarantee.

### 2 — Add message references and a small question ledger — about 4 hours

**What it fixes:** Lost questions, partial answers treated as complete, and claims detached from their source.

**Code does:**

- Own sender, thread, message ID, received time, and exact text.
- Check that every cited message exists in this case.
- Derive the message’s sender from storage.
- Keep company-record references separate from message references.
- Store questions and their replies without overwriting their history.

Keep the ledger small:

| Field | Meaning | Who establishes it? |
|---|---|---|
| Replied | A linked reply arrived | Code, using available message linkage |
| Addressed | The reply discusses this question | Model judgment |
| Known for this task | The reply supports a usable answer | Model judgment |
| Part unknown | Some needed part remains unresolved | Model judgment |

“Known” must not appear as “verified true.”

**Prompt says:**

> Cite the messages that support each important case note and report claim. A reply can leave the question unresolved. Keep uncertainty and corrections. Separate who sent the message from who the message is about.

**Check:** Test missing IDs, IDs from another case, corrected statements, partial answers, and relayed customer words.

**Message IDs are enough for this prototype.** They give a useful audit trail without adding span extraction to every turn. However, they establish provenance, not support: a real message can still be cited for a false interpretation. Exact spans would make review faster, but would not solve that semantic problem.

### 3 — Make reports complete in coverage, with an escape to staff — about 3 hours

**What it fixes:** Missing limits, hidden uncertainty, and cases trapped by compulsory fact completion.

**Code does:** Require these report dimensions to contain supported content or an explicit unknown:

1. Recorded failure and merchant’s rejection.
2. Driver’s account.
3. Customer’s account, including who relayed it.
4. Explanation of the failure, with uncertainty.
5. Current-trip assessment and its basis.
6. Immediate requests made and their reported results, if any.
7. Limits, disagreements, and the decision or help needed.

The emergency handoff remains available if ordinary report generation fails. Code must not demand a known cause or a completed checklist before allowing it.

**Prompt says:**

> Report when another question is unlikely to change an allowed immediate action or the manager’s next decision. Include useful limits already given. If something important remains unknown, name it and say who needs to resolve it.

This does **not** make “unknown” a shortcut around useful investigation. Premature handoffs still fail evaluation.

**Check:** Reports with unknowns pass structural validation. Unsupported certainty fails human review. Malformed reports and exhausted retries produce a staff handoff rather than a loop.

### 4 — Put the three-layer playbook in the decider’s context — about 2 hours

**What it fixes:** Essential guidance hidden behind an optional tool; long checklists used as compulsory scripts.

**Code does:** Include the core contract and compact case playbook at every decision. Keep larger reference material available through the checklist tool.

**Prompt contains:**

- **Core contract:** goal, roles, permissions, evidence rules, question pacing, report coverage, and handoff.
- **Case playbook:** useful facts, who may know them, possible causes, what would support or weaken each cause, current-trip conditions, and possible outcomes. Causes remain hypotheses.
- **Four short contrastive examples:** past failure versus current inability; “today” versus overlapping windows; partial reply versus known answer; message sender versus the person described.

The examples should show the distinction and a useful next move. They should not teach one fixed conversation.

**Check:** Review each playbook item for an unstated company rule, an assumed event, or a mandatory question that has no decision value.

**Exact proposed role statements**

These are experimental prompt statements. They do not establish Talabetak policy.

> **Driver:** The driver may know what they did, what happened, and what the customer told them. They may know whether the parcel is with them and whether they can reach the address on this trip. Ask about their own actions, information, and limits. Do not assume they called or visited.

> **Merchant:** The merchant may know the order details and what they agreed with the customer. They may have information from the customer. Ask what the customer told them, or whether they can obtain a missing answer. Do not ask them to judge our trips or routes.

> **Customer:** WASEL never contacts the customer. The merchant or driver may pass on the customer’s words. Keep who passed them on. Do not present those words as a direct reply to WASEL.

> **Branch Manager:** The Branch Manager decides what happens next beyond WASEL’s approved immediate requests. Give them the useful facts, limits, disagreements, and unknowns. They may have information that WASEL does not have.

Whether WASEL may ask the manager for a missing fact is a separate owner question below.

### 5 — Freeze the candidate and prepare the checks — about 3 hours

**What it fixes:** The one-play repair loop and scores that hide serious faults.

**Code does:** Extend the existing run record with:

- Exact code, prompt, checklist, model, and settings versions.
- Raw messages, chosen actions, refusals, and source references.
- Question status changes and handoff reasons.
- Calls, tokens, recorded cost, and elapsed time.

Do not add a tracing platform in this increment.

**Prompt changes:** None during a scored batch. Discovery findings go into a fault list.

**Check:** Run the relevant scripted checks. Then the owner can choose a live discovery play or authorize a fixed bench batch. Scripted checks establish mechanics; they do not establish that Luna reasons correctly.

### The code limits, and why each exists

Keep the boundary narrow. Do not add a fixed investigation sequence or gates based on labels such as “cause found.”

| Code limit | Purpose and boundary |
|---|---|
| Approved recipients and current case | Prevent messages to an unauthorized person or another case. It does not select the question. |
| Lifecycle transitions | Prevent actions that do not belong to the current stage. It does not decide whether enough has been learned. |
| Manager authorization | Require an actual message from the authorized manager before recording their decision. Free-text interpretation remains fallible; ambiguous decisions need clarification. |
| Sending deduplication and bounded technical retries | Prevent duplicate effects after retries. It does not prohibit a useful clarification expressed differently. |
| One pending substantive question per person | Limit overlapping demands on that person. It should not impose a global wait for everyone. |
| Valid source references | Prevent invented or cross-case references. It does not certify the interpretation. |
| Report coverage | Prevent silent omission of a dimension. Unknown is valid; truth and sufficiency still need judgment. |
| Failure exits and resource limits | Prevent endless retries or investigation. Return a specific handoff instead of inventing the next question. |

The waiting and report checks **are product policy controls**, not pure security controls. They influence behavior. Their justification is limited human burden and visible omissions—not a claim that code knows the best investigation.

### Time overlap: the decider should judge it

I agree. For this prototype, do not build a general time solver.

Keep both source statements and their scopes. Let the decider produce **appears possible / ruled out / unknown**, with references and a short explanation.

For example, “customer can receive today” and “driver passes in the morning” do not establish overlap. Also keep these distinctions:

- Usual route versus this trip.
- Past attempt versus remaining opportunity.
- Phone availability versus parcel receipt.
- Message receipt time versus the time of the event described.

Even a plausible overlap does not establish permission to request another delivery attempt.

### What we cut, and what we lose

Defer exact-span extraction, a general fact engine, automatic time calculations, a second semantic reviewer, a new tracing platform, and a large model comparison.

We lose precise claim highlighting, broader conflict handling, and stronger evidence about residual errors. We gain a build small enough to inspect. This also avoids silently adopting the separate, unapproved D1/D3 proposals.

The two-day result is **a testable experimental candidate**, not a validated production agent.

## 2. Evaluation

**Recommendation: start with 25 plays, only after the owner authorizes them.** Select five hard cases that cover different faults before running.

The old 90-play bench recorded $2.29 in total agent cost. That gives a rough historical anchor of **$0.0254 per play**. It is not a current total-cost quote. See [the bench results](../coordination-bench/results_2026-11-10.md).

| Size | What it can show | What it cannot show | Historical agent-only estimate |
|---|---|---|---:|
| **5 hard cases × 5 repeats = 25** | Recurring faults and inconsistency on selected hard cases | Broad coverage or improvement over a baseline | **$0.64** |
| **15 cases × 3 repeats = 45** | Coverage of all existing scenarios and obvious regressions | Stable per-case reliability estimates or a controlled version comparison | **$1.15** |
| **15 cases × 5 repeats × 2 versions = 150** | A matched comparison of frozen baseline and candidate | Reliability across real company cases | **$3.82** |

These estimates exclude simulator and judge costs and do not budget extra reruns. Current prompt length and conversation length may change agent cost. Measure total cost during the first few authorized plays and stop at an agreed cap.

### How to run and score

- **Freeze first:** candidate, cases, role instructions, scoring rules, and settings.
- **Separate discovery:** owner-led plays remain useful. Do not mix changing prompts into a scored batch.
- **Score each dimension:** unsupported claims, wrong attribution, time-scope errors, missed customer account, missed limits, unnecessary questions, bundled asks, premature/late report, unauthorized requests, and useful handoff.
- **Count human burden:** substantive asks per message and per person, including confirmation work. Message count alone can reward bundling.
- **Report repeats:** show each case’s passes out of five and whether all five passed. Do not describe 25 trials as 25 independent scenarios.
- **Audit the simulator:** each role gets only its own facts and visible conversation. It must not see the expected report or grading rubric. Missing scenario facts stay unknown.
- **Use judges carefully:** code checks mechanical properties; a model can flag suspect passages; a human adjudicates important semantic errors and samples apparent successes.

For the 150-play comparison, interleave versions and match conditions. Compare results by scenario. Matching settings does not produce identical conversations.

A single failure can reveal a defect. A single later success does not show that the defect is fixed. Repeated-trial evaluation follows the distinction made by [τ-bench’s pass^k measure](https://arxiv.org/html/2406.12045v1).

### Explicit limitations and handoffs

| Situation | Handoff |
|---|---|
| Important accounts still conflict after a useful clarification | Name the conflicting claims and their sources; ask the Branch Manager to resolve the decision. |
| Time scope or overlap remains unclear | State that current-trip feasibility is unknown; identify the missing fact and who may know it. |
| An immediate action needs an unconfirmed permission | Ask the Branch Manager for that decision; do not infer company policy. |
| A necessary person does not answer within the agreed waiting policy | Report what is known, what is missing, and who has not answered. |
| Repeated model/output failures or a resource limit | Give staff the transcript, current notes, and the failed operation. |

These exits do not guarantee that WASEL detects its own mistakes. A confident misreading may pass through them. That remains an explicit limitation requiring report review.

Do not yet call these inherent Luna limits. First separate code defects, representation errors, unclear instructions, and language judgment failures. Repetition can establish a limitation of the **current system under tested conditions**. It cannot prove that the model can never handle the task.

## 3. Final questions for the owner

These are unresolved choices, not requests to reapprove agent freedom, its wording, or the goal of resolving the case immediately.

1. **Which immediate requests may WASEL make before the manager decides?**
   **Recommendation:** Define a short experimental list. Start with a call to a corrected number after a relevant change; decide separately about another visit. This determines action permissions. Actual company permission remains T009.

2. **May WASEL continue with one person while waiting for the other?**
   **Recommendation:** Yes, when the next question does not depend on the missing reply. This replaces global waiting with waiting per person.

3. **May a clear customer account relayed by the driver satisfy that part of the investigation?**
   **Recommendation:** Yes, unless something important is missing or inconsistent. This prevents asking the merchant merely to repeat information, and resolves the current prompt’s stronger “through the merchant” wording.

4. **Should an unresolved important ambiguity normally go to the manager after one useful clarification?**
   **Recommendation:** Yes, unless new information makes another question worthwhile. This gives the agent a stopping default without a rigid question count.

5. **May WASEL ask the Branch Manager for a missing fact when the other people cannot supply it?**
   **Recommendation:** Yes, as a targeted handoff. This removes the unsupported assumption behind “Never ask them for facts of the case.”

6. **May we run the 25-play stress test with a $10 total model-spend cap after the scripted checks pass?**
   **Recommendation:** Yes, when the owner is ready. The cap is a proposed ceiling, not a cost prediction; it includes simulator and judge calls. Without approval, stop at scripted checks and owner-led discovery.

## Disagreements

## 5. Remaining disagreements

**I withdraw the investigation-only recommendation.** It did not match the owner’s stated goal. The unresolved issue is which immediate requests are permitted.

**I would not keep a general-purpose writer for fixed additions.** Use code for those additions. Translation remains a language task with its own errors.

**I would not call every code check a neutral safety limit.** Waiting and report coverage are policy choices. We should explain their effect honestly and keep them narrow.

**I would not claim two days can establish reliability.** Two days can produce a clearer candidate and useful checks. Reliability claims need authorized repeated evaluation.

**I would not classify the observed semantic faults as permanent Luna limits yet.** Some have clear code or representation causes. Others remain uncertain. Name the current failure condition and its handoff before making a claim about the model’s inherent ability.

### From the first round

**“We need to find the parts that cannot actually be solved” is premature.**
The current evidence mixes state defects, policy ambiguity, language errors, and model variation. First identify a measured operating limit under fixed conditions. Then decide whether improving it is worth the cost.

**“The open design reached a report in one round” is not evidence of better coordination.**
R116 asked seven questions across two messages, assumed an uncollected fact, and was not played through closure. Measure supported information and human burden alongside rounds.

**“Code keeps the facts” overstates what the menu does.**
Code stores model interpretations. That becomes stronger evidence handling only when source, speaker, scope, uncertainty, and corrections remain explicit.

**“One question at a time” does not imply one global outstanding question.**
The merchant and driver are separate participants. Independent questions may run concurrently. Dependent questions should wait.

**“Never ask again” is too broad.**
Repeating an answered question is wasteful. Clarifying a partial answer, identifying which attempt someone means, or checking a changed condition can be necessary. The system needs those distinctions.

**“The Branch Manager cannot know facts beyond WASEL” is a simulator assumption, not a role limit.**
Keep decision authority separate from knowledge. T009 must establish the real workflow.

**A generic delivery-exception playbook is not evidence of Talabetak’s procedure.**
It may suggest questions to investigate. It cannot authorize retry, redirect, hold, return, or a different recipient.

**The one-play patch loop is a weak development method: 2/10.**
It is useful for discovering failure examples. It is poor at establishing improvement. Keep the owner’s plays for discovery and usability, then require a frozen regression batch before accepting a behavioral change.
