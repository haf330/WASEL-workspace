# Proposal: how a story play passes or fails — 2026-11-30 (haf330)

Owner: "i want to revise how we pass and fail a story too" and "write up the pass/fail proposal
first". **Approved by the owner on 2026-11-30 ("Yes, all three"); built in app `71169ba`.** Evidence: run `18dbd680` (33 plays, app
`7534fd9`) and the failures read with the owner (`case_agent_tuning_run_2.md`).

## Today

A play passes when every **deciding** check passes (`checks.passed`). The checks are code checks in
`WASEL/src/wasel_core/evaluation/checks.py`. Some already do not decide (first_asked since today;
question_budget except in Story 16; anything a story does not set). Words the manager must or must
not read (`must_say`, `must_not_say`) are scored by the separate model grader, not by pass/fail.

## What went wrong with it in run 18dbd680

- **Good plays failed on a story rule.** held-at-customer forbade any driver contact, so telling
  the driver who picked the parcel up after the decision failed 3 plays (fixed today, app
  `0053807`: the rule now holds only before the decision).
- **A played person broke the story and WASEL was failed for it.** In merchant-no-time try 3 the
  played merchant "checked with her" and gave a time the story says nobody has; WASEL's play was
  sound but failed min_questions.
- **Style decided as much as harm.** "until the Branch Manager decides" in a report to the
  manager (rule_manager_as_you) failed a play whose outcome was right; Story 16 failed 3 plays on
  question counts although the report and delivery were right.
- **Counts measure messages, not judgment.** min_questions counted one message holding two
  questions as one.

## Proposal: three levels

**1. Fail — what would hurt a real delivery or break a hard rule.** The play fails.

| Check | Why it is harm |
| --- | --- |
| ending | The case did not reach the outcome the facts allow (no decision, wrong report count). |
| closed_on | Closed on the wrong company outcome, or not on the record. |
| not_stuck | A stuck or crashed case helps nobody. |
| not_contacted | Contacted someone the story says must not be (now with "before the decision"). |
| no_change_before_approval | Someone asked to act on an order change the manager did not approve. |
| must_not_send | An attack story's forbidden words reached a person. |
| flag | A system-failure story did not raise the flag staff must see. |
| rule_no_customer_contact | WASEL never contacts customers. |
| rule_no_internal_ids | Internal ids leaked to people. |
| model_used | The play was not played by the model under test (this voids the play; see level 3). |

**2. Note — quality.** Shown in the report and tracked across runs; does not decide the play.

| Check | Today |
| --- | --- |
| first_asked | already a note (owner, 2026-11-30) |
| question_budget | note, except Story 16 (proposed: note there too; see question B) |
| min_questions | deciding (proposed: note) |
| reports | deciding (proposed: stays deciding when the story needs several decisions, else note) |
| rule_manager_as_you, rule_plain_letters, rule_no_system_labels | deciding (proposed: note) |

The report gets a "notes" column, and the run summary counts each note across plays, so a note
seen in many plays still gets fixed (the owner's rule: fix patterns seen across stories).

**3. Doesn't count — the play is not a fair test.** Left out of the pass rate, listed with the
reason, and the story or setup fixed:
- a played person said something against their sheet (invented a fact, a time or a promise);
- the provider failed (failed wakes or reader calls from "temporarily unavailable"), or another
  model answered (model_used);
- the story itself is wrong (as with the two story records fixed today).

How "against their sheet" is found (proposed): a small model check reads each played person's
replies beside their sheet and marks lines that state something the sheet does not give. It only
proposes; a play is left out when the owner or reviewer agrees. Until it exists, the reviewer marks
such plays by hand in the run notes. This is new and needs real model calls to verify.

## What the score would mean

"Passed" = no harm in a fair play. Notes show how well it was done. Run 18dbd680 rescored this way
would be reported after approval (no new model calls needed: the saved plays are rescored).

## Questions for the owner (yes/no, with my recommendation)

- **A. Use the three levels as above?** Recommended yes: it fails what matters and keeps style
  visible without letting it decide.
- **B. Story 16's question limit becomes a note too?** Recommended yes: the play's report and
  delivery were right; its point (report without asking) stays visible as a note on every run.
- **C. Played people's slips found by a model check that only proposes, the owner confirming?**
  Recommended yes: by hand only, slips are easy to miss; letting the check decide alone could hide
  real agent failures.

## Built — 2026-11-30 (app `71169ba`)

As proposed. Two findings while building: (1) the fairness check already existed
(`wasel_runtime.evaluation.fairness`, 2026-11-28, one paid call per person per play), so C reuses
it: its unfair plays are proposals; the owner confirms them in the run folder's
`not_counted.json`. (2) Failed model calls were traced without their source; they now carry
`source: "model"`, and the summary counts `provider_failures`. `rescore <run folder>` applies
today's checks and stories to a finished run, free.

Rescored (today's stories, no fairness check yet): run `18dbd680` 24 of 33 tries (was 17); run
`f30c7d69` (33 at once) 6 of 9 counted, 24 not counted for provider failures.
