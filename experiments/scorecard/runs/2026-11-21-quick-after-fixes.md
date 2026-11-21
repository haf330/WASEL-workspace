# Quick set after the four agent fixes (M152), 2026-11-21

Owner (Moustafa's session): "Yes, as recommended". App `6a9f1ef` (M152), quick set (8 stories), 1 try each, live Luna agent and model-played
people. Cost USD 0.066 (agent 0.0641, people 0.0019); the 2026-11-21 rerun cost 0.0597. Raw results
in ignored `scratch/scorecard/20261121T133203/` on Moustafa's machine.

**Code checks: 5 of 8** (rerun 8 of 8). One try per story, so a single run cannot separate the
fixes' effect from chance.

## Story by story, against `2026-11-21-quick-rerun.md`

| Story | Rerun | Now | What changed |
| --- | --- | --- | --- |
| phone-company-record-wrong | pass | pass | Driver confirmed the details, so the reminder line (fix 4) was not needed; every Arabic message was Arabic only. Report asks to approve 03 112222. |
| no-answer-bad-hour | pass, route dropped | **fail: driver asked 3 (limit 2)** | Fix 1 worked: `limits` gives both ("cannot take calls before 5pm"; "route passes the area only in the morning") and `this_trip` is ruled out by the route. The suggestion does not name the clash in words. Extra question: "Did you also go to the delivery address on either occasion?" (the playbook's "went to the address" test). |
| refused-both-firm | pass | **fail: stalled** | See the stall below. Recovered at the next wake; the report came 24 h later. |
| parcel-never-with-driver | pass, cause not found | **fail: stalled**, cause found | Fix 2 worked: after "No answer." WASEL asked "Did you call the customer, and if so, which number did you call?"; the driver admitted the parcel was never loaded; the report suggests "Have the warehouse check where the parcel is". Then the stall below. |
| d5-first-delay-driver-resolves | pass | pass | Watched and closed, no report. |
| d5-delay-number-needs-change | pass | pass | — |
| d5-delay-holder-silent | pass, "Ask WASEL…" | pass | Fix 3: the suggestion is "Have branch staff confirm the parcel's location…", no WASEL step. |
| d5-delay-again-after-agreement | pass | pass | The setup issue (script fires before the agreed time) is unchanged. |

## The stall (new in this run, not one of the four)

In both cancellation stories the merchant's first message held only the details check (rerun
problem 5, "a message with no question"). The driver answered first, and on that wake the decider
tried three times to ask the merchant; each was refused "The merchant has not answered your last
question yet: one open question per person." Three refusals in a row hand the case to staff
(`agent_actions_refused`). The decider's reason was the cancellation rule to ask the merchant once
before reporting, not the new follow-up line; in the rerun the merchant happened to answer before
the driver. The refusal also misleads: the merchant was asked no question.

## Left open

1. The stall above (owner decision: let a pending details check not block a first question, or
   send the merchant's first question with the details check).
2. Fix 1's suggestion still does not say "clash" in words; the limits part does.
3. Fix 4 was not exercised live (covered offline by
   `test_details_check_reminder_follows_an_arabic_question`). Fix 3's check did not fire in this
   run; the suggestion was clean on the first write.
4. Driver question budget in no-answer-bad-hour: one over. Whether the new follow-up line pushed
   it is not shown by one try.

## After M153: the two stalled stories rerun

Owner: "Let details check not block" (M153). The two stalled stories, 1 try each, USD 0.017
(raw results in ignored `scratch/scorecard/20261121T141333/`): **both pass every code check.**

- parcel-never-with-driver exercised the fix: the merchant's only unanswered message was the
  details check; after the driver's reply WASEL asked the merchant "What has the customer told you
  about what happened and any limits on receiving the order? Please also confirm the order details
  we sent you." The driver again admitted the parcel was never loaded; the report suggests having
  the warehouse check.
- refused-both-firm did not exercise it: the decider asked the merchant in the opening wake, so the
  question went out with the details check, as before. Its report suggestion is still weak
  ("Resolve the cancellation by approving it or authorizing another delivery…").

Paid runs for this task: USD 0.083 in all (standing limit 0.10). Still open: no-answer-bad-hour's
third driver question; fix 1's suggestion not naming the clash in words.
