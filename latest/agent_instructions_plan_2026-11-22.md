# Coordination agent instructions rewrite — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all ten"): I1–I10 as recommended. Recorded as M158 in
`stage4_coordination_discussion.md`.

**Built offline, 2026-11-22** (app `970c2d9`, in the points design; 2,770 tests pass; 27 new
checks in `test_investigation_instructions.py`). Rule table:
`agent_instructions_rule_table_2026-11-22.md`. Not run on a live model. Departures:
- Size: about 1,620–2,250 words per decision (from 3,160–3,620), above the ~1,500 aim. The
  shared voice (about 320 words) stays whole because questions go out as written, and the delay
  card keeps its watch-time rules. An offline check holds it under 2,300.
- Reason advice is in a points-only file beside the playbook (`playbook_advice.json`), not in
  `playbook.json`, because the playbook is also shown to the frozen "notes" design.
- The third example depends on the card: a close on a company step for cancellations (which
  cannot watch), a watched agreed step for delays.
- The points design has its own per-card text (`prompts/points/cards.json`) with the same facts,
  since the notes cards name notes-era actions; the M156/M157 points-only prompt files are
  replaced. Negatives: 9 per prompt, voice included.

Owner, 2026-11-22, after the C4 Agent Personas and Thinking Mechanisms review (6 out of 10):
"Yes, plan it". This follows the memory redesign (M156) and the tools redesign (M157), both
built offline behind `coordination_memory = "points"`.

## Why

What C4 asks for, and where the decider's instructions stand (points design, app `e3fcb53`):

| C4 asks for | We have |
| --- | --- |
| Each step with its goal, its action and when to move on | Goal, "when you are done", pacing, people, thinking and stage rules are spread over 13 sections; the stage rules come last |
| Concise instructions | About 3,160 words (cancellation) and 3,620 (delay), about 210–240 sentences, sent on every decision |
| Non-conflicting steps | Three lines now contradict the points design (below) |
| Say what to do, not what not to do | About 40 "do not" / "never" in the decider |
| Examples when the task is complex | Four invented one-line distinctions; no worked decision in the new "thinking plus one action" form |
| Test and refine | Strong: plays, question sets, scorecard, release gate |

Sizes by section (cancellation / delay, words): people 389 / 365, what you can do 704 / 921,
how to think 371 / 366, stage 430 / 527, case points 268 / 276, the rest under 210 each.

**The three contradictions.**
1. "For each disputed or open point, you may ask one follow-up in total, to anyone" (shared
   section) against code's one follow-up per point and person (AM4, M156).
2. "Rejection message 0 is the merchant's opening words" (a notes-era citation rule) now sits
   in the case points section, where nothing cites messages.
3. "Speed and few messages are not quality goals" against the question limits (3 per person
   before the report).

**Rules that code now enforces** and the prompt still spells out: the 160-character limit and
one thing per question (schema), one open question per person, which actions each stage allows,
no question on a settled point, one follow-up per point, the report waits while a reply is owed,
no quiet watch on a cancellation, close only on a newer company step, a delay that must report
cannot watch or close, "if told to wait, wait", no second report during a manager task, and the
only allowed request (calling the number on the order).

**Rules repeated inside the decider**: "ask why after an unexplained 'I cannot'" (twice), the
one-follow-up rule (three times), "the record is the starting point" (twice), and "say in
`thinking` which part of 'when you are done' holds" (twice).

**Rules that came from one story** and read as patches, for example: calling the customer is
part of trying to deliver; a reply that only repeats "No answer" gets a direct test of a cause;
a driver's clear relay of the customer is enough; ask the merchant once what the customer said.
Each was right for its play; as written they are specific cases, not principles (owner rule:
keep agent fixes general).

What stays as it is: the "notes" design (frozen, byte for byte), the rules cards' facts, the
playbook's causes and tests, the shared voice, the message and report writers, the readers, the
tools and the points. Only the decider's instructions in the points design change.

## Choices

**I1 — Scope.** *Recommended:* the decide prompt in the points design only. The writers and
readers stay; their "do not" wording is a later, separate pass. *Alternative:* every prompt now
(more change in one comparison, harder to tell what helped).

**I2 — Layout by stage.** *Recommended:* a short shared part (who WASEL is, the people and
their limits, how to weigh accounts and times, the hard limits), then one section per stage as code
sets it: investigating (including a delay's watched agreed step), report with the manager or
decided, manager task, and following up. Each stage section gives its goal, how to work, and when to move on, naming only that
stage's tools. Code sends the shared part and the current stage's section only, the way it
already offers only that stage's tools. *Alternative:* keep every stage in every prompt (one
fixed system prompt, longer).

**I3 — Leave enforcement to code.** *Recommended:* a rule code enforces is not repeated as an
instruction. Where the decider needs it to plan, it gets one line saying why, such as "each
person gets 3 questions before the report: ask what matters most first". A refusal still
explains itself through `last_action`.

**I4 — Fix the three contradictions** as listed above: one follow-up per point and person; drop
the message-0 line in the points design; replace "speed is not a goal" with the question budget.

**I5 — Say what to do.** *Recommended:* write each rule as the action to take. The few true
limits stay as one short list in plain words ("You never contact the customer", "You promise
nothing", no concession, no order change, no truth test, no asking for a preferred time, no
telling someone they are wrong). Aim: at most about 10 negatives outside that list.

**I6 — Principles, not story patches.** *Recommended:* each story rule is restated as the
general principle behind it (for example "ask the question whose likely answers would change the
cause, the report or the manager's decision"). Advice that belongs to one recorded reason moves
into the playbook, which is data and already shown per reason. The build keeps a rule table:
every current rule, where it went (shared part, a stage, code, the playbook, or dropped) and why,
so nothing learned in the plays is lost silently.

**I7 — Worked examples.** *Recommended:* three short invented decisions in the new form
(thinking plus one action): one ask, one report, one watched agreed step. Varied wording, marked
as illustrations, not taken from the scorecard stories, so the scorecard still tests something
new. *Alternative:* no examples (shorter, but no picture of a good decision).

**I8 — Size.** *Recommended:* about 1,500 words for the shared part plus one stage, from about
3,200–3,600 today. An offline check keeps it under a set limit.

**I9 — How it is introduced.** *Recommended:* in the points design, under the same
`coordination_memory = "points"` setting (default off), offline first. The prompt version
changes on its own. The live comparison you already planned (memory and tools against notes)
then tests all three together. *Alternative:* a separate setting so the old and new
instructions can be compared inside the points design (cleaner attribution, one more
combination to run).

**I10 — Not now.** Several reasoning paths with a vote on the decider (C4's self-consistency or
tree of thought: about three times the cost per decision); changing sampling settings (we set
none today; the decider is a reasoning model at medium effort); "take your time" style phrases
(the model already reasons before answering).

## Cost and size

**Building:** free (offline checks with scripted models). **Running:** each decision's input
gets about half as many instruction words, so it costs a little less. Live comparison only on
your go-ahead, as part of the planned memory and tools comparison (about USD 0.30 for the failed
stories, then about USD 0.60 for all 23).

## Risks

- **A lesson from a play is lost.** The rule table (I6) maps every current rule; the scorecard's
  stories and the R157/R158 question sets catch regressions when you allow live runs.
- **Examples are copied too literally** (C4's warning). Three varied ones, invented, short.
- **The decider misses a rule now held only by code.** Code still refuses, and `last_action`
  says why; refusal codes are counted, so a rise shows on Insights.

## How it is tested

- Offline: the "notes" prompts stay byte-identical; each stage's prompt names only tools offered
  in that stage; no unfilled slots; the hard limits are all present; the word limit and the
  negatives limit hold; the existing points and tools tests keep passing.
- Live, later and only with your go-ahead: the same stories as the memory and tools comparison,
  one run each first.

## Files a build would reserve (for later)

App: `investigation/prompts/` (a new points decide prompt and its stage sections; the rules cards
only if a story rule moves), `playbook.json` and `delay_playbook.json` (moved advice),
`investigation/agent.py` (choosing the stage section), their tests, `docs/coordination.md`,
`README.md`. Workspace: a decision ledger entry, the rule table, the plan status, the progress
dashboard.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| I1 | Scope | The decide prompt in the points design only |
| I2 | Layout | Shared part plus one section per stage; code sends the current stage only |
| I3 | Enforcement | Rules code enforces are not repeated; one planning line where needed |
| I4 | Contradictions | Fix the three |
| I5 | Wording | Say what to do; one short list of hard limits |
| I6 | Story rules | General principles; reason-specific advice into the playbook; a rule table |
| I7 | Examples | Three short invented worked decisions |
| I8 | Size | About 1,500 words per decision's instructions |
| I9 | Introduction | Same points setting, offline first |
| I10 | Not now | Multi-path voting, sampling changes, "take your time" phrases |
