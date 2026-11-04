# Stage 4 agent rethink: facts first, then a decision on the parcel

**Status: proposal, 2026-11-04. Nothing is built and no owner decision has changed.** Claude and a Codex session wrote this after the owner played R048. Working record, prompts and all
outputs: `experiments/coordination-rethink/`. The owner asked for GPT-6.1 Sol and GPT-6.1 Luna. Codex refused `gpt-6.1-sol` on this account, so the discussion used `gpt-6-sol` at medium effort
and the experiments used `gpt-6-luna`.

## The owner's findings (R048)

1. Messaging several people at once wastes calls. One person at a time builds on the newest information.
2. The agent repeats itself and its paths are generic. Narrow them, and make it think strategically.
3. Its reasoning is off: told the customer is unreachable, it still relied on contact, and named the address instead of the unanswered customer, where the order could return and wait.
4. The conclusions are weak.

## What is wrong, from the code

| Problem | Evidence |
|---|---|
| Investigating is not tied to what happens to the parcel | The prompt asks why, then for "one concrete action" (`decision_instructions.md:1-3,79`). Nothing checks the action can be done |
| Contact is broad by rule | The prompt and code require asking everyone first (`decision_instructions.md:50-51`; `tools.py:51,1318`) |
| No record of single facts | A message may bundle asks, and free-text `deciding_fact` and self-reported `fact_status` drift (`decision.py:50,53`). A partial answer loses the rest |
| Causes can change identity | A cause number can be rewritten into a different idea (`decision.py:264-287`). In R048 "no attempt" became "the address", and the unanswered question vanished |
| The prompt manufactures generic paths | 2 to 4 causes from different links, plus 92 lines of hints on every case |
| Stopping is a counter | Three messages per person, not facts learned (`tools.py:45,192`). R048 proposed because questions ran out |
| The reviewer did not catch it | It saw the mismatch and accepted. R042–R045 have not shown its value either |

## What the research supports

Strength varies, and none of it is about delivery disputes. Sources are in the working record.

- **Asking better, not more.** MediQ: prompting models to ask questions lowered accuracy, and abstaining on confidence helped. Simulated patients.
- **Tracked possibilities narrow well.** Uncertainty of Thoughts: on troubleshooting, 67.3% success in 11.8 turns against 43.7% in 17.1 for direct prompting, while a mere planning prompt did worse. A benchmark with yes/no answers. We take the idea, not the machinery.
- **A question is worth asking only if it can change the action.** Decision-theoretic troubleshooting (Heckerman, Breese). Old and sound, but it assumes known costs and probabilities.
- **Prompts alone do not fix path failures, at any model tier.** Kim et al., 1,675 cloud-agent runs. It does not show that Luna cannot do this job. Keep M65.
- **One at a time.** Adaptive choice beats fixed batches in principle (Golovin and Krause), but batches can stay competitive (Chen and Krause). Those measure questions asked, not waiting or silence. So the owner is right, with one safeguard: a silent person must not block the case.
- **Weak.** 5 Whys has critiques but no controlled evidence that we found, and Kepner-Tregoe's support is largely its own vendor. Delivery-industry pages are vendor blogs: they show common options, not Talabetak's rules.

## Experiments

Luna through the Codex CLI, single runs, frozen points, invented data, read by us. Not live tests. Limits: the CLI wraps Luna in its own instructions, the later prompts were written after seeing the
earlier failures and knowing the scenarios, and a frozen point does not test a whole case.

| Tried | Result |
|---|---|
| Current prompt | Messages both people, and still asks the stock parcel question |
| Generic one-fact prompt (Sol's) | One person, but vague questions |
| The same plus a thin list by reason (Claude's) | One person, sharper: it finally asked when the holder called |
| "If A do X, if B do Y" | Luna wrote "supports E1 / weakens E1", not different actions. Fakeable, so not a stopping rule |
| "Do not assert policy" | Recommendations became "the manager should decide". Rejected |
| Model picks the next fact from a checked list | Picked badly: in the price case, what the customer wants before why they refused |
| Narrow fact extraction | Found R048's gaps (call time, reachability), but too strict at times |
| "If only this were fixed" test | "Undetermined" nearly everywhere, including the clear price case. Repeats prompt v5's failure. Rejected |
| **"What stopped it, what must be true before the next attempt, can anyone reachable get it, stuck on what, then an option"** | **Reasonable on 5 of 5.** R048: hold until the customer responds, return if silent. Address: reattempt using the directions obtained. Price: mismatch, company check. Undeterminable: says so plainly |

Flaws in that last result: in the undeterminable case it lists availability as missing and then says it is stuck on nothing, and in R048 the cause stays joint, address plus unanswered customer.

## Proposed design

Keep events, wakes, deadlines, reply routing, attributed claims, phone comparison and every safety rule. Same Luna model.

1. **One person, one fact per message.** After a short silence, ask the next person. A late reply is still used. The deadline still forces a proposal.
2. **Fact ledger, kept by code.** Each fact has a stable ID, who knows, the exact question, the reply and a status. After each reply a narrow call, seeing only the fact and the reply, returns answered, partial, dodged or cannot-know, with a quote. One clarification per fact, then it is a reported gap. Every unresolved fact prints under Unknown.
3. **Thin branches by reason, not a fixed walk.** Code offers the next eligible fact in a short ordered branch, and Luna words it. Luna may step off with a cited reason. Code never forces the list to finish, and answers can skip or stop a branch.
4. **No durable causes.** Remove them as working memory. A comparison is built only when concluding. The trace stays for people.
5. **A separate conclusion call** using the questions above: what stopped it, what is needed, stuck on what, record errors apart, and one option from a draft list: reattempt with detail, reattempt at a time, correct record then reattempt, hold until the customer responds, return to merchant, manager check needed. These are drafts for the manager, not company rules (T009).
6. **A small check replaces the reviewer's audit:** does the option follow from what it is stuck on, and does it depend on someone reported unreachable without saying what happens if they stay so? Remove the whole-path audit and the "found no problem" line.

Fixed lists can do harm in all 15 scenarios if walked blindly, for example when the parcel was never loaded, or in conflicts that no reachable person can settle. So every branch needs a skip, a stop and a conflict path.

## Decisions this needs from the owner

| Decision | Revises |
|---|---|
| One person at a time, and how long before asking the next (we suggest the 2-hour reminder point) | M12, M27 and the ask-everyone rule |
| Approve thin branches, starting with Wrong Number | M49 and how the evidence chooses who to ask |
| Approve the draft option list, including hold and return, without any company rule behind it | Open under T009 |
| Replace the audit reviewer with the small check | M59, M62, M63 |
| Remove durable causes | M55 |
| What evidence moves us from offline replays to owner-played trials | New |
| What should happen after a manager's decline (R048 left the case with no next step). Later stages still use the old step loop | Separate |

## Build order, if approved

Each step is checked offline on frozen states before the next.

1. Fact ledger and extraction. R048 replay: partial answers stay open.
2. One Wrong Number branch with skip, stop and conflict paths. Compare against the generic one-fact prompt.
3. The conclusion call and option list, checked against the ledger.
4. The small check replaces the audit.
5. Owner plays: Wrong Number first, then a conflict case and a reason with no branch.

**Abandon the fixed order** if it repeatedly delays deciding facts, adds contacts, or makes conflict cases falsely conclusive against the generic prompt.

## What could still be wrong

- We may be moving brittle reasoning from a prompt into lists and an extraction call that can also be wrong.
- Branches can overfit our 15 invented scenarios. Real reasons and capabilities are unverified (T009).
- The good conclusion prompt was tuned on what we had just seen. It needs fresh cases and repeats.
- Sol scored the design 7 out of 10; Claude agrees. That is a judgment, not a result.
