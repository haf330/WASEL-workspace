# Why the open decider never reports — diagnosis, 2026-11-13

**Status:** diagnosis, then both options applied in sequence on owner request (results at the end).

## Short answer

Three things push the same way. Nothing in the code blocks reporting: the runtime refuses a
report only while someone owes a reply (`open_design.py:520`), and nobody did at P02, P06 or P12.
The model chooses not to.

1. **The prompt was tilted toward continuing after R125.** R125 reported too early, and the manager
   sent it back. Commit `40523ce` (2026-11-13) then added "An unknown is not by itself a reason to
   stop investigating" and "A ruled-out trip does not itself explain why delivery failed". Every
   decision checked since (R128, R129, R130, R131, R132) asks rather than reports. This is a
   correction that overshot, a seesaw.
2. **The report topics work as a checklist.** The prompt lists five report topics, and the report
   writer must fill `this_trip` and `limits`. At each failed stopping point, the question asked
   fills a topic that is still blank:
   - P12 asked whether the customer would still accept at 40 (topic 4 or 5).
   - P06 asked about receiving after today (topic 5).
   - P02 asked about the doorbell and, in R131, about this trip (topics 3 and 4).

   The prompt says "These are report topics, not a list of questions". Its thinking still names them:
   in a real R127 step before reporting, "both accounts", "receiving limits" and "this trip"; in
   R132 P12, "the remaining useful fact". The report itself allows "unknown", but the prompt never
   says that reporting with "unknown" topics is normal.
3. **The frozen inputs lean toward asking.** This one comes from my own set. Each input carries the
   model's previous note as "Nothing known yet." (kind `unknown`), its last thinking as "Scripted
   thinking.", and every earlier reply as `not_interpreted`. A model reading its own last note that
   nothing is known has one more reason to keep investigating. Real plays had real notes. This may
   overstate the never-report result in R131/R132. We do not know by how much.

A smaller factor: "After one useful clarification, report…" can read as a quota. At P06 and P12
no clarification had been asked yet, so one more question looks expected.

## Evidence

- **Runtime.** `_report` calls `_require_replies_in()`, then the writer. No other guard. In the three
  inputs, `waiting_for` is `[]`.
- **Real plays.** In R121 and R127 the decider reported only after asking about the trip, the
  receiving limits or the agreed price. In R125 (an earlier prompt) it reported with the inability
  unexplained.
- **Prompt timing** (`git log -S` on `open/prompts/decide.md`):
  - `40523ce`, after R125: the "not a reason to stop" sentence, the "ruled-out trip" sentence, and
    "report topics, not a list".
  - `1a20e8c`: "a negative feasibility answer alone does not complete the investigation".
- **Balance of the decide prompt.** Roughly eight sentences push toward finding more: pacing,
  "worth finding out", the trip conditions, the feasibility example, the playbook list of about 20
  items. Three push toward reporting: lines 49 and 54, and the new answer-effect rule. The playbook
  itself has no "enough to report" counterpart.
- **Outside evidence.** REVOIR ([Nguyen-Hien et al., arXiv 2609.37588](https://arxiv.org/abs/2609.37588), preprint; abstract checked) finds that when cheap corrections are
  possible after acting, asking is often not worth it. Here, the manager can send a report back,
  which is exactly what happened in R125.

## Options (not applied)

1. **Check the set first.** Rebuild P02, P06 and P12 with neutral, faithful earlier notes and ledger
   readings in place of the placeholders. Run 3 calls, about $0.005. If it then reports, the set was
   biased and R131/R132 overstated the problem. The notes should be written for all 12 points and
   approved like the labels. 7/10, because a measuring tool we cannot trust makes every later
   comparison doubtful.
2. **Rebalance stopping in the prompt.** Say plainly that a report may leave topics as "unknown"
   with who could know. Say that reporting is the normal next step once the cause is explained or
   no reachable person can settle it, and that the manager can ask for more. Rewrite "after one
   useful clarification" so it is a limit, not a quota. Keep the R125 protection: report only after
   asking why, when the person who knows is reachable. 7/10, but only after option 1, and measured
   on both stop points (P02, P06, P12) and keep-asking points (P07, P08, P09).
3. **Stricter answer categories** (drop `report` as a change). 4/10 now. It treats a symptom; the
   pressure comes from the topics and the stopping balance.

Recommended order: 1, then 2. Option 3 only if 2 fails.

## Results of options 1 and 2 (applied 2026-11-13)

**Option 1, set check (R133, 3 calls, USD 0.0047).** Rebuilt P02, P06 and P12 with neutral,
faithful earlier notes, ledger readings and thinking. All three still asked: about the bell, further
limits, and this trip. The placeholder artifact was not the main cause. Each question filled a
report topic, which supports cause 2. The faithful notes stay in `question_set/points.json`
(`earlier`), for all 12 points.

**Option 2, stopping rebalance with the owner's "done" rule (R134, 12 calls, USD 0.0154).**
`decide.md` gains "When you are done":

- Report once each reachable person has given their own account, and either the accounts explain
  the failure, or what remains can only be settled by the Branch Manager or someone unreachable.
- First ask why when a reachable person said they cannot do something without a reason.
- Report topics may be "unknown".
- "An unknown is not by itself a reason to stop investigating" is removed.
- One clarification becomes a limit, not a quota.

Hand grades: 10 acceptable (P01 borderline), 2 unacceptable (P02, P10), against 6/2/4 in R131 and
R132. The agent reported at P05, P06 and P12, all points where reporting is acceptable. It did not
report early at P07, P08 or P09, and P09 now asks why the driver cannot go.

Remaining failures:

- **P02.** The agent still treats a reachable merchant as able to settle a visit dispute.
- **P10.** After the parcel is found missing, it still asks about the call number.

One sample per point. The R131/R132 comparison also changed the inputs (placeholder notes before);
R133 shows the notes alone did not cause reporting. No reliability claim.

## Owner's side research (2026-11-13)

1. **Define "done" plainly. 8/10, now applied.** The old wording asked the model to predict whether
   more information could matter, and it always predicted yes. The owner's rule gives a checkable
   condition. It was the main ingredient of R134. Two additions were needed: the R125 protection (ask
   why for an unexplained inability), and "or the accounts explain the failure", because P12 is not a
   disagreement.
2. **Shorter, selectively loaded instructions. 6/10, not yet tried.** The evidence supports it: the
   playbook items and the report topics act as a checklist, and IFScale finds degradation as rules
   multiply. `decide.md` is now about 1,900 words, longer than before. The first cheap test would be
   to show only playbook items whose condition is still open and that are not yet answered, then
   measure on the same set. Risk: removing items can also remove the reminders that produced the good
   P08 and P09 behavior. Test it as its own change.

## Live check R135 (owner-played, 2026-11-13)

On `visit-time-disputed` the done-rule agent opened well and made one sound wrong-door check. Then
it kept asking both sides about the visit, and re-asked near-copies after complete answers. The
owner stopped it before any report. This confirms that P02 is a real weakness, not an artifact of
the set. It also exposes a mechanism the set could not show across turns: each ledger
`part_unknown` becomes the next question, so a partial-looking answer starts a chain of
questions. Candidate directions, none applied:

- Make the one-clarification limit concrete, counted per open point.
- Stop treating `part_unknown` as a to-do list.
- State that a relay of one side's account cannot settle a contradiction between first-hand
  accounts.
