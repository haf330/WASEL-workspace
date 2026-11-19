# R182 — second decision, version A (the parcel returns)

Moustafa's run card, version A, on application `71ce2a2` (report wording fix). Owner: "Yes go ahead".
Claude played the roles from the run card.

## Result

- Same start as R181. First report: no "matching the recorded delay" remark.
- 16:30 follow-up: "You said you'd bring the parcel to the branch before 16:00. What happened?"
- New report: no "Agreed next step: None is saved" line; the earlier-background sentence is short.
- Second decision relayed to merchant and driver; driver confirmed; new check set for 09:30
  (`latest` 09:00, "by 9 a.m.").
- `In Warehouse` (branch) recorded at 09:02. **Failure:** `read_decision_step` answered not done:
  "the recorded time of 09:02 was after the decision's 9 a.m. deadline". The follow-up wake then
  read the record, told the manager "The company record now shows the driver returned the parcel
  to the branch at 09:02 Friday.", tried `close` twice (refused in `following_up`) and was flagged
  `agent_stalled` after three refusals.
- The simulated step was recorded two minutes after the stated time; the card asked for it before
  the check, which it was.

## Causes

1. The decision-step reader treats a step done slightly late as not done.
2. `following_up` has no way to close when the decided step is seen done.

## Calls and cost

About USD 0.020 reported for the whole play.
