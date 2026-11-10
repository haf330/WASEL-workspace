# Inspection of the prompt-shaping loop and the split design (2026-11-10)

Asked by the owner when stopping R101: what happened while shaping the split agent's prompt, what holds the behaviour back, what
similar applications do, whether the split is good or weak, and how to end the loop. Analysis only; nothing here is built.
Evidence is from the workspace history and run records. What other applications do is general knowledge, not verified for
Talabetak.

## The evidence

- `split/prompts/decide.md` was edited in 44 commits in five days. It grew from 784 words (2026-11-06) to 2,582 (2026-11-10).
  The 2026-11-09 clean-up brought it to about 2,030; two days of fixes put back 550.
- 27 plays, R075 to R101, on 5 of the 15 written scenarios. 14 were stopped by the owner part-way to fix something. Complete
  plays that met the owner's criteria or came close: R079 to R083 (one scenario), R091, R095, R096, R099.
- Every fix came from one run of one scenario. Luna does not answer the same way twice: R099 and R101 ran the same scenario on
  nearly the same prompt; R099 asked in the right order and found the cause, R101 did not.
- The checks before a replay were single probes, and wording was changed until one probe passed (three tries after R093, two
  after R097, two after R098, three for the other-ways rule). One passing sample of a variable model is weak evidence.
- No earlier scenario was re-run after later fixes. Whether R083, R091 or R095 would still pass is unknown.
- Fixes for one scenario broke another: the lying-scenario fixes polluted the general case (found at R090); the R094 rule
  "never ask about later days or times" hid the cause in R097 and R098; "stories must give a cause" (R098) produced the
  repeated visit question in R100; "check first whoever would have to act" (R098) produced the early same-outing question in
  R101.
- The 15-scenario harness with model-played people and a judge (`experiments/coordination-investigation/live_probe.py`) has
  never run the split agent. It accepts `tool_loop`, `decision` and `reviewed` only.
- A play costs about $0.012 in agent calls (11 plays, $0.13).

## What holds the behaviour back

1. **The method cannot converge.** One manual run, one fix, one probe, replay. With a variable model this fixes noise as often
   as it fixes a real fault, and each fix adds a sentence. Without a regression run, gains are not kept.
2. **The deciding call does too many jobs.** In one call the model retells the case, infers, writes stories, fills four states,
   lists questions and ways forward, picks an action and briefs the writer, under about forty prose rules. Prose rules are soft:
   the model follows whichever seems most relevant this time. Several now compete (hear the full account vs do not ask for more
   detail; find the cause first vs check feasibility first; ask only what changes the next step vs the holder may say where the
   parcel is).
3. **The model decides what code could decide.** The order of work (cause, then whether a fix is possible, then report), whether
   a point was already asked, how many things go in a message, when a same-outing question is allowed and when to report are
   stable policies. They are being taught in sentences and followed unreliably.
4. **The agent has no knowledge of the job.** It rebuilds from general principles what a dispatcher knows: after "no answer",
   find out when the calls were made and when the customer can be reached. The principles written to stay general ("anything
   that failed has a cause") are too abstract for Luna to apply reliably. Recurring scenarios were put on hold on 2026-11-06 and
   examples are avoided as overfitting. One example from the case just played is overfitting; a short list per recorded reason
   is the domain.
5. **Company rules are guesses.** The roles, the same-outing rule and delivery times are drafts under T009. Some of the loop
   polished behaviour against rules that may not be Talabetak's.

## Is the split good or weak

The split by kind of output is sound: deciding, message writing, report writing and reply reading are separate; code holds
confirmations, held questions, stages, reminders and the roles store; private reasoning no longer leaks into messages. That
part is 7/10 and close to common practice. The weak part is the deciding call, which is a monolith. Overall 5/10.

## What similar applications usually do

- Failed-delivery handling in logistics is usually driven by the reason code: each reason has a fixed list of what to find out
  and from whom, and a small set of outcomes. People or a model handle the wording, not the procedure.
- Support agents in production are mostly workflows: code holds the steps, and the model does narrow jobs inside them
  (understand a reply, fill a named fact, write a message). An open agent is kept for the cases the workflow does not cover.
- Changes are judged on a fixed set of scenarios with model-played users, several runs each, scored automatically, and re-run
  after every change.

## Recommendation

**Step 1. Measure before changing anything else.** Freeze the prompts. Add the split agent to the harness and run all 15
scenarios three times. Change the prompt only for a fault seen in at least two of three runs, and re-run the whole set after each
change. The owner's plays stay, for judging how messages read. About a day of work; a full set costs about a dollar or two.

**Step 2. Take the procedure out of the deciding prompt.**
- *Read* (model, small): what did this reply say; which named facts does it fill.
- *Checklist per recorded reason* (data): the facts needed, who would know each, and what must be known first. Code picks the
  next fact that is missing and allowed. Draft lists until T009 is answered.
- *Open investigator* (model, the current deciding call made smaller): only for reasons without a list, for answers that
  conflict, and for at most one case-specific question.
- *Guards in code*: no point asked twice, at most two things per message, same-outing question only once the cause is filled,
  later-delivery questions impossible, report when the list is filled or blocked.
- Message and report writers stay as they are.

**Step 3. Ask Talabetak.** The list of reason codes and what a dispatcher does for each (T009). This removes the most guessing.

**Cheaper alternatives, to test in the harness.** (a) Keep the design, cut the deciding prompt to about 1,000 words and add six
to eight short worked cases across different reasons. (b) Run the deciding call at higher reasoning effort, or on a stronger
model for that call only. Both are one-setting experiments once Step 1 exists.

Rating of the plan: 8/10. Risks: checklists need real company knowledge; the workflow is less flexible on new kinds of case, which
the open investigator has to cover; two to three days of work.

## Problems likely to come whatever is chosen

- Ten scenarios are unplayed on the split, including the firm-conflict ones and a silent driver.
- Reminders, silence and several holders have not been exercised since the redesigns.
- Real people answer more messily than the owner does.
- Arabic messages have not been judged.
- The deciding output is long at every step, which costs time and money as cases grow.
- T009 answers may overturn the draft roles.
