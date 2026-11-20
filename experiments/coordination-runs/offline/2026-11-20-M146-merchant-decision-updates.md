# M146 offline verification — merchant decision updates, 2026-11-20

App `8f76238` (base `c8344fc`), prompt version `coordination-investigation:42672d3f0290`.
Scripted models in the simulator; no paid calls. These checks cover inputs and mechanics,
not live wording.

## Cause found in R196

- Same-day decision: the reader's `what_happens` had the whole plan. The merchant's brief
  `need` carried it unchanged. The writer cut it to "The order will remain unchanged. Thanks
  for your understanding." Cause: the closing rule "Leave out steps between WASEL, the branch
  and other people" with no rule that an update keeps the approved plan.
- 9 a.m. decision: the reader itself wrote "The parcel holder will bring…". The writer copied
  it from `need`. Cause: the reader had no everyday-name rule.

## Fix

- `write_message.md` closing: an update keeps who, where, when and conditions; leave out only
  how people pass messages; ask nothing of someone who need not act.
- `read_decision.md`: name people as the report does ("the driver", "the branch", "branch
  staff"); never role names.
- `DecisionRead` refuses "parcel holder" in `what_happens` or a request, so the model corrects it.

## Results

New, using R196's exact reader outputs:

- Same-day: merchant brief `need` is the full plan, `must_act_on_decision` false,
  `others_must_act` `["parcel_holder"]`; merchant message has the plan and no "Will you do
  this?"; driver gets "Bring the parcel back to Invented Branch today." plus the code's question.
- 9 a.m.: the "parcel holder" read is refused and re-read; the stored read, every brief and
  every sent message say "The driver will…", none says "parcel holder".
- Branch-owned plan (branch staff collect and hand to another driver, nobody else acts):
  merchant brief keeps "Branch staff…", nobody is asked to act.
- `DecisionRead` refuses role names in `what_happens` and in a request.

Existing, re-run and passing: direct driver request (`return-to-branch`, `prepare-for-pickup`);
early warning (`early-approval`, `approval-after-check`): 11 a.m. approval, driver confirmation,
9:30 check cancelled or fired-and-superseded, new 11:30 check; routine driver update keeps the plan.

Full suite: 2,556 passed (Python 3.13 in a clean container; the desktop shell has no 3.12).
One existing test now checks the new closing wording instead of the old sentence.

Open: a paid replay of R196's decisions needs owner approval. The extra driver question at
setup (R196, "What is stopping you…") is tracked separately and not changed here.
