# Quick-set baseline, 2026-11-21

Owner: "Yes, run it". App `16becf4`, quick set (8 stories), 1 try each, live Luna agent and
model-played people (M145). Reported cost USD 0.1492 (agent and people). Table:
`2026-11-21-quick-baseline-report.md`; raw results in ignored `scratch/scorecard/20261121T105630/`.

**Score: 2 of 8 passed** (phone-company-record-wrong, d5-delay-holder-silent). This baseline is
not yet a fair measure of the agent; three causes are in the test setup.

## Test-setup faults (fix before trusting the score)

1. **The runner went past the report.** `Play.auto` keeps answering until nobody owes a reply, so
   the model-played manager answered the report in the same pass and started manager tasks and
   more questions. Fix: stop people answering once the story's stopping point is reached.
2. **Questions after the report were counted.** The budget is meant for questions before the
   report. Fix: count only those.
3. **Model-played people withheld or denied sheet facts.** In d5-first-delay the driver did not
   mention the customer's callback (the sheet's key fact) when asked what happened; in
   d5-delay-number-needs-change the merchant said "I don't know which number is correct" although
   the sheet gives it. The rule added after R194 ("answer only what you know covers… otherwise say
   you do not know") made them too cautious. Fix: answer from every relevant sheet fact when asked
   about that matter; "don't know" only for things the sheet does not cover.

## Agent problems found (real)

1. **Stuck after telling the manager** (no-answer-bad-hour): after one message to the manager in a
   wake, the agent chose to tell the manager again three times; each was refused ("One message per
   person per wake") and the case was flagged `agent_stalled`.
2. **Pushy repeated asks during a manager task** (d5-delay-number-needs-change): the merchant was
   asked three times to check with the customer ("Could you check…", "Are you able to ask…", "Can
   you check…"), past the "at most one follow-up" rule.
3. **A blunt question** (d5-first-delay): "I understand. What prevents you from asking the
   customer?"

Consistency is 1.0 everywhere because each story ran once; it needs 3 tries to mean anything.
