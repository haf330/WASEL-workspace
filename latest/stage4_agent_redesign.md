# Stage 4 agent redesign: one decision per wake

Agreed with the owner on 2026-11-04 (M55–M58 in `stage4_coordination_discussion.md`). Replaces patching the step loop. Work
is on the application branch `stage4-agent-redesign`; `main` stays at verified `48749e7` until the owner accepts the result.

## Results so far, 2026-11-04

Application branch `stage4-agent-redesign`, not on `main`. Same 4 weak scenarios, one run each, on invented data. Single runs
show behaviour, not a score, and the judge can be generous.

| Run | Agent | Reasoning | Full cause | Part | Miss | Wrong cause stated | Deciding question | Agent cost |
|---|---|---|---|---|---|---|---|---|
| R021 | Step loop | off | 1 | 3 | 0 | 0 | 2 | $0.050 |
| R030 | Step loop | medium | 2 | 1 | 1 | 1 | 3 | $0.058 |
| R022 | New | off | 1 | 3 | 0 | 0 | 4 | $0.070 |
| R027 | New | low | 3 | 1 | 0 | 0 | 3 | $0.020 |
| R028 | New | medium | 4 | 0 | 0 | 0 | 2 | $0.034 |
| R032 | New, two fixes | medium | 4 | 0 | 0 | 0 | 4 | $0.025 |
| R029 | New | high | 4 | 0 | 0 | 0 | 2 | $0.091 |

The deciding-question column is a rough word match, and misses some questions that did the job. In R029 one of the four had a
failed wake, so its saved summary counts 3 scored runs; the table counts all 4.

- **Reasoning.** The owner's idea holds up in these runs. The earlier "no clear difference" (R003, R004) came from a prompt
  ending "Keep thought short" and a capped `thought` field. Medium now looks best: high costs nearly three times as much with
  no gain here. The example settings for this agent use medium.
- **Reasoning off wastes output.** After finishing its decision the model writes more drafts of it, which are ignored but paid
  for (R023). This may also have been happening less visibly under the old 4,096 limit.
- **The new loop matters too.** At the same medium setting the step loop did worse and cost more (R030), so reasoning alone does
  not explain the gain.
- **Warehouse case (R031):** no miss. It asked everyone in the first wake, and asked the manager who should act. The old step
  loop then still told the clerk to act.

**The other 8 scenarios (R033), medium, one run each.** The judge gave 8 of 8 full causes with none wrong, for 5.7 cents. Reading
the proposals against the true causes gives a less clean picture:

| Scenario | My reading |
|---|---|
| Company record wrong | Right cause and number. Says the origin is unknown, though the record differs from what was submitted |
| Driver used an old number | Right |
| Price disagreement | Right |
| Really postponed | Right |
| Silent driver, record wrong | Right, and honest about what stayed unconfirmed |
| Vague address | Right cause, weak solution: the merchant gave the full address, and it still proposes asking the merchant for one |
| Merchant has not spoken to customer | Right refusal, but does not lead with the merchant's claim having no basis |
| Cannot be determined | **Wrong.** It should say so plainly. It names two facts as most likely causes, and hints at the driver. The judge's yes is mistaken |

So 7 of 8 causes hold up on my reading, with 2 weak details, and all 12 scenarios have now run once. Do not compare this with the
earlier 26 of 36: those were three runs each on an older test version.

**Fix attempt (R034), all 12 once, medium.** "Could not determine" became a real answer, and the prompt and hints stopped pushing a
conclusion and naming questions. It did not work as intended: see the numbers below. The structure is sound and the reviewer needs
it, but more prompt rewording is the patching this redesign was meant to end.

| All 12 scenarios, one run each | Before (R032, R033) | After (R034) |
|---|---|---|
| Judge: full / part | 12 / 0 | 9 / 3 |
| First message to merchant mentions the phone number | 12 | 11 |
| First message to holder mentions the parcel | 12 | 12 |
| Mean questions to people | 4.25 | 4.92 |
| Agent cost | $0.082 | $0.096 |

The two message rows are a rough word match.

- Over-concluding stayed: the cannot-be-determined case still named a cause, and the judge's yes was mistaken again.
- The only "could not determine" went to the silent-driver case, where the evidence supported a likely answer.
- The merchant still gets asked for the phone number first in nearly every case, so my reading that the hint wording drove it was at
  best incomplete. The prompt's "ask which number they have" and asking everyone before any evidence may also drive it. Untested.

**Still weak:**

- **Over-concluding:** facts can appear as "Most likely cause", sometimes twice, and it struggles to say "could not determine".
- **Stock questions:** the merchant is asked for the phone number and the holder about the parcel in nearly every case, even price
  and address cases. This uses up questions and looks like the hints shaping the first move.
- **Near repeats:** some people are asked much the same thing two or three times, despite the prompt.
- **The test:** the judge is too generous to catch all of this. Simulated people often say they do not know their own actions, because
  of the "say you do not know" rule, which adds noise.
- **Not done:** later stages still use the old loop and prompt, and the regression set has not run on the new agent.

## Why

Each prompt version from v2 to v6 fixed one thing and broke another, while the prompt grew to about 3,600 words and
`tools.py` to about 1,400 lines. One model, in up to 18 steps, had to reason, follow the process, follow the rules and write
the messages. Reading transcripts to judge each change also took a lot of the owner's time.

## What stays

Events, wakes, deadlines and retries (`CaseCoordinator`), reply routing, the checked tools and every owner rule: the manager
decides, WASEL changes no records and contacts no customers, statements stay claims, M47, M48, M54 and the sharing limits.

## What is built

`WASEL/src/wasel_core/coordination/decision.py` (`DecisionAgent`) and `decision_instructions.md`, for the investigation only.

1. **Code does the routine work first.** It saves every reply as a claim, reads order details and earlier cases, and compares
   phone numbers. The model no longer calls `save_claim`, the read tools or `compare_phones`, and code cites every claim in
   the proposal.
2. **One decision per wake.** The model gets the whole case file and returns its thinking, its causes and one next move: ask,
   propose, wait or close. Code carries it out through the existing tools. A refusal goes back to the model, up to 4 decisions
   a wake; then the case is flagged for a person.
3. **Memory built on the deciding fact.** Each cause says what fact would settle it, who knows it, and whether it was asked.
   If an open cause's fact is unasked and that person can still be asked, code pushes back once before a proposal goes.
   For now this is saved in the cause's `note` and the decision trace, with no schema change, until it proves useful.
4. **No pressure to think less.** `thinking` comes first and has no length limit, the old "keep thought short" is gone, and
   brevity applies only to messages to people. Settings now accept reasoning `medium` and
   `high`, and `examples/coordination-decision.toml` uses medium.

Once a proposal exists, the step loop and its old prompt still run the case. Those later stages are not redesigned yet.

## Not built yet

- **Separate prompts per later stage:** proposed, decided, following through.
- **Separate message writer:** left out for now, so one change can be judged at a time.
- **Tests of single decisions (M58):** a saved case file checked by code, with no people or judge calls.
- **A proper store for deciding facts:** needs a schema change if the idea holds.

## Terra as the agent: no clear gain

Owner asked to try GPT-6.1 Terra ($1 in, $5 out, 10 times Luna) on the 5 hardest scenarios (R047, no reviewer, 25 cents). Expected kind 3 of 5, the same as Luna in 3 of 4 earlier runs, with
the same two misses. Its questions fit the case somewhat better, but its conclusions were no better. Single runs on 5 cases cannot settle this, and Terra is not the strongest model on offer.

Every model has missed silent-driver and price conflict, so those expected answers need the owner's review. In the price case, the refusal over 20 is uncontradicted, and only who told the
customer 20 is unknown, so naming that mismatch as the cause may be right. In silent-driver, the answer depends on evidence that varies between runs.

## Opus as the agent: blocked, nothing learned yet

Owner asked to try Claude Opus 5.5 as the agent on the 5 hardest scenarios (2026-11-04). R046: all 5 failed at no cost, because Anthropic's filter refused every
call as seeming to violate terms on reverse engineering or duplicating model outputs. Our use is an ordinary agent on invented data, but the design asks the model to
write its reasoning into a `thinking` field, and my untested inference is that this trips the filter. A smaller test with our schema alone passed; our prompt without its
"How to think" section did not. I stopped there, and did not reword around the filter. A later attempt at a version without written reasoning was stopped by a safety classifier while
being built. Nothing from it was saved or run, and that line is closed.

## Reviewer's new job: built on the branch, not yet helping

Built in `coordination/review.py` as the owner set out below. **First live run (R045), 15 scenarios once, 24 cents:** expected kind 13 of 15 on the first
proposal and 12 at the end, with one case having no proposal because the test ended early. Undeterminable 2 of 4. It accepted most right answers,
and its step-by-step findings are specific. But none of its 3 send-backs helped:

| Case | What it did | Result |
|---|---|---|
| Refused, both firm | Told the agent to change a right "could not determine" to a best explanation, reading "no proof" as evidence one way | Agent obeyed; right answer lost |
| Label wrong | Pushed questions to the Branch Manager | 10 questions, 5.9 cents, facts listed as causes |
| Silent driver | Pointed at the manager; the agent asked the merchant things they could not know | More questions, nothing learned |

Two more points: 2 of 15 reviews failed on provider outages on Haiku's route and went out labelled "not reviewed", as designed; and a proposal the
reviewer reversed still said it "found no problem". The replay R044 sent back 6 of 15, partly for fixes the agent cannot do, which led to limiting fixes to
people it can reach.

**Proposed corrections, not made:** a send-back that changes the kind of conclusion must cite evidence pointing one way; no send-backs for questions to
the manager, since those go in the proposal's unknowns; no send-back to re-ask people who said they do not know; and the "found no problem" line
should mention any send-backs.

**Owner, 2026-11-04 (M62):** the reviewer's main work is to check whether the agent made the right call at any given point in the run. Was each
call appropriate? How did the agent interpret the result? Was the next action right? Does the conclusion match the evidence gathered? If not,
how can the problem be fixed? And it can send the agent back to work.

**Why this fits the evidence.** So far the reviewer only compares final conclusions, and it can only ask one question back, which it has never
done. It cannot see or fix the problems that shape the evidence: stock questions, near repeats, a misread answer, a deciding fact never asked.

**Proposed shape, for the owner to confirm:**

1. **Input:** the agent's whole path, step by step: why it woke, what was new, its thinking, causes and questions, and the answers that came back.
2. **Audit:** for each step, was the call appropriate, was the result interpreted correctly, and was the next action right, with the reason for
   any "no". Then, does the conclusion match the evidence? The blind read stays, as the reviewer's own view to check against.
3. **Output:** accept, or send back with specific findings and a specific fix.
4. **Sent back:** the agent receives the findings and keeps working: it may ask more, correct causes or change its conclusion, and then proposes
   again for another review.
5. **Unchanged:** the reviewer contacts nobody and changes no records. Every question still passes the same code checks.

**Owner's choices (M63, 2026-11-04):** it runs before each proposal and audits the whole path so far. The agent writes the conclusion after fixing,
replacing M59's "the reviewer writes the conclusion", and if they still disagree the manager sees both. It can send the agent back twice. After a
send-back the agent may act further on new evidence, and its limits change to allow that.

**Limit amounts, my reading for the owner to overrule:** each send-back gives 2 more questions per person (replacing point 5's fixed three) and 3 more
decisions in that wake, and lifts the rule against new questions at the silence deadline for that wake. A wake may run up to 10 minutes.

## Reviewer: built, value not yet shown

Owner accepted all four choices below on 2026-11-04 (M59), chose Luna (M60), then revised that to Claude Haiku 5.5 (M61). Built in
`coordination/review.py`, on by `agent_kind="reviewed"`, with Haiku in `examples/coordination-reviewer-haiku.toml`. Not on `main`.

| Test | Result | Cost |
|---|---|---|
| R035: replay of 24 saved proposals, first wording | Undeterminable 2 of 2, where the agent got 0 of 2. Best explanation kept 18 of 22: too cautious | $0.052 |
| R036: same 24, after "missing details alone do not make a case undeterminable" | Kind as expected 24 of 24, but tuned on these same proposals | $0.050 |
| R037: live, 15 scenarios once, including 3 new undeterminable ones | Kind as expected 12 of 15, undeterminable 3 of 4. **Reviewer changed nothing:** agent, blind and final kinds matched in all 15, with no go-backs | $0.146 |

| R041: Haiku, same 24 proposals (one lost to a provider failure) | Kind as expected 20 of 23, undeterminable 1 of 2 | $0.092 |
| R042: Haiku, live, same 15 scenarios | Agent alone 13 of 15, **final 11 of 15**, undeterminable 3 of 4. Disagreed twice, both wrong, and rescued nothing | $0.165 |

| R043: Haiku, live, same 15, after "an uncontradicted account is evidence" | Agent alone 13 of 15, **final 13 of 15**, undeterminable 3 of 4. One real rescue (silent-driver), one wrong overrule (bad-hour, caused by simulated step times) | $0.193 |

R039 and R040 are not quality tests: Haiku's route does not enforce schema length limits, and our validation threw away long reviews. Fixed.

**Haiku against Luna, reading R042 (single runs, on different agent conversations):**

- **It does read differently,** which supports the idea that a shared model made them match. Its blind call differed from the agent in 4 cases.
- **Its two disagreements both overruled right answers** on bad-hour and merchant-not-spoken. In both, the evidence was an uncontradicted account
  that nobody had verified. It demands proof, as v5 did.
- **Its writing is better where it concludes:** the address solution used the address the merchant gave, and the label case led with the
  wrong label and the customer's night work.
- **Problems:** it treated simulator timestamps as evidence, which is a test artifact, and called the holder "he" without knowing.
- **Go-backs:** none in any run so far, on either model.

**On Luna, earlier:**

- **In replay it corrected real mistakes.** In the live run the agent reached the same kind of conclusion itself, including its 3 misses:
  label and silent-driver said could not determine, and the price conflict named a cause.
- **Why they might match (unproven):** both read evidence shaped by the agent's questions, the blind call also sees those questions,
  and they share a model. The agent also varies a lot between single runs, having missed cannot-be-determined in R033 and R034.
- **The kind check is narrow:** it does not check the cause or solution. The label run's solution, an audit, would not fix the cause.
  I also wrote the 3 new scenarios knowing the reviewer's prompt.
- **Regression set:** not run. The proposal format changed, so that matters before relying on this.

## Reviewer design

**Idea (owner, 2026-11-04):** a reviewer gets the agent's entire path, makes the conclusion and evaluates it. This fits the evidence:
prompt changes have not fixed over-concluding, and the agent that gathered the evidence also judges it.

**Where it sits.** The agent decides to propose. Code holds the draft unsent. The reviewer runs. Then the proposal goes out or, once, the
case goes back to the agent. Before and after that, nothing else in the case changes.

**Two calls, in this order, so it does not simply agree with the agent:**

1. **Blind conclusion.** It sees the company steps, order details, code's comparisons, everything anyone said, and who stayed silent. It
   does not see the agent's causes, thinking or draft. It returns best explanation or could not determine, separating causes from
   facts, and says what would settle it.
2. **Compare.** It now sees the whole path: every decision, thinking, cause, question and the draft. It returns agree, disagree, or go
   back with one specific question to one named person that was never properly asked.

**What the manager sees.** The reviewer's conclusion leads. If the agent disagreed, both appear, labelled. The manager still decides.

**Limits.** The reviewer sends nothing and changes nothing. A go-back happens at most once a case, and goes through the same checks as any
question. Case text stays data, not instructions.

**How it is tested, cheaply.** First replay the saved runs (R032–R034) through the reviewer, without rerunning the agent or the simulated
people. Each scenario gets an expected conclusion kind that code checks, so this does not rely on the generous judge. Add a few more
undeterminable scenarios, since there is only one now. Score both: right answers kept, and over-conclusions caught. One run each.

**Models.** Claude Haiku 5.5 (M61), through OpenRouter on Vertex's global zero-retention route, which also costs $0.10 in and $0.50 out.
Estimated before building: one call has roughly 6,000 tokens in and 2,000 out. By OpenRouter's listed prices on 2026-11-04 that is about $0.002
on `gpt-6-luna` or `claude-haiku-5.5`, $0.032 on `claude-sonnet-5.5`, and $0.064 on `claude-opus-5.5`, per call. Token counts are my
estimate. A whole case now costs under a cent, so a stronger model would dominate the cost. Data terms need checking for each model.

**Owner's choices, all accepted 2026-11-04:**

1. The reviewer writes the conclusion, not only critiques it.
2. It may send the case back once.
3. The manager sees both views when they disagree.
4. If the reviewer fails after retries, the proposal goes out labelled "not reviewed", so a provider failure does not stall a case.

## Reviewer options to compare (M57)

Owner direction: compare the options, do not assume one. A fresh model call reads the case file and draft proposal, and tries
to find what is weak. It never sends anything itself and never decides for the manager. The variable parts are:

- plain call on the agent's own model
- a different model, which may make different mistakes
- a stronger model, which costs more per proposal
- what a critique does: go back to the agent once, or travel with the proposal for the manager to read

The owner also named the OpenAI Decisions API, and left the reviewer for later on 2026-11-04. From third-party pages only, not
checked against OpenAI's own reference: `POST /v1/decisions` answers developer-set questions about an input with structured answers
and probabilities, reportedly on `gpt-6-luna`, with availability described as either limited preview or public beta. If so, it suits
narrow yes/no checks more than open critique, and it would mean calling OpenAI directly instead of the current OpenRouter route.
Access and data terms need checking first.

Prompt v5 is the warning: asking the agent to doubt itself turned every proposal into "could not determine". So the reviewer
must be scored on whether right answers survive, as well as on whether wrong ones get caught.
