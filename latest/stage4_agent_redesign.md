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
- **A reviewer of proposals (M57).** See below.
- **Separate message writer:** left out for now, so one change can be judged at a time.
- **Tests of single decisions (M58):** a saved case file checked by code, with no people or judge calls.
- **A proper store for deciding facts:** needs a schema change if the idea holds.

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
