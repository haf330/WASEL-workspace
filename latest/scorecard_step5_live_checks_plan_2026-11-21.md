# Step 5: the scorecard's checks on real cases — plan, 2026-11-21

**Approved** (owner, 2026-11-22: "Approve all five"): choices L1–L5 as recommended.

Owner, 2026-11-21: "ok do these 2" (this plan and the app confirmation run). Planning only;
nothing is built. Follows `scorecard_in_app_plan_2026-11-21.md` (steps 1–4 done) and the joint
plan's rule "every dashboard number has one definition, the same one the scorecard uses".

## What exists today

- The scorecard's code checks are app code (`wasel_core.evaluation.checks`). They read a plain
  summary of a try: how it ended, who was asked, the messages sent.
- The operations page's case list marks a case "needs you" for: a current flag (for example the
  agent stalled), a staff handoff, an unsent message, a message held for delivery, or someone
  waiting with no next check (Moustafa's case view, `case_views.py`).
- Nothing checks the agent's real messages against the scorecard's rules.

## Which checks make sense on a real case (choice L1)

A real case has no known right answer, so only the checks that need none can run.

| Check | On real cases? | Breaks when | Puts the case in "needs you"? |
| --- | --- | --- | --- |
| Not stuck (stalled, wake failed) | Yes | The agent stopped | Already does (flag); no change |
| No internal ids | Yes | A message to anyone shows a code like `synthetic:…` or a long id (the full report's `Case:` line is allowed) | **Yes**: a real person saw it |
| Plain letters | Yes | Letters from another script (for example Cyrillic) | **Yes** |
| No system labels to people | Yes | "parcel holder" or similar in a message to a driver, merchant or staff | **Yes** |
| No customer contact | Yes | Any message to the customer | **Yes**, the most serious |
| The manager addressed as "you" | Yes | "the manager" in a message to the manager | No: shown on the case page and counted |
| Question limit before the first report | Yes, with the limits per case kind (choice L5) | More questions to one person than the limit | No: shown and counted (the agent may have a reason) |
| Ending, first asked, not contacted, must-say, must-not-send, ask again | **No** | They need a story's known answer | — |
| Wording grader | Not in step 5 | Paid; a daily sample is a later step | — |

**Recommended:** as in the table. A broken rule in a message that already reached a real person
goes to "needs you", because staff may have to follow up. Wording and question counts are shown
and counted, not raised.

## How the checks run (choice L2)

**Recommended:** worked out when the page is read, from the case's saved messages and trace, with
the same check functions as the scorecard. No model call, no new tables, no change to the agent.
A small function builds the same plain summary from a real case that the scorecard builds from a
test try, so both use one definition.
*Alternative:* run the checks at the end of each agent wake and save the results (needed later for
alerts and history; more work now).

## What the dashboard shows (choice L3)

- **Case list:** a "needs you" reason such as "Message broke a rule: no customer contact".
- **Case page:** each broken check with the message that broke it, and the question counts per
  person against their limit.
- **Operations page, "Quality on real cases"** (beside "Test results"): for open cases and cases
  closed in the last 7 days, how many broke a rule, went over a question limit, or got stuck. Same
  numbers as the scorecard's checks; test runs are never counted here.

## What staff can do (choice L4)

**Recommended:** a "Mark as reviewed" action on a case with a broken rule. It is recorded with the
name typed and the time (like the page's other actions) and takes the case out of "needs you". It
is the first of the "people's actions saved as labels" in the joint plan: later it can turn a real
case into a new test story. The broken rule stays visible on the case page.
*Alternative:* no action; the case stays in "needs you" until it closes.

## Question limits on real cases (choice L5)

**Recommended:** the scorecard's budgets, by case kind: rejected cancellations at most 2 questions
to each person before the report; delays and late clocks at most 2 to the driver, 1 to the
merchant, 2 to branch staff. Kept in one place in the app so the scorecard and the dashboard use
the same numbers.

## Done when

- The checks run on real cases from saved data, with tests for each rule (a breaking and a clean
  message) and for the question counts.
- The case list, case page and the new quality line show them, checked in a browser on desktop and
  phone.
- "Mark as reviewed" (if approved) is recorded once per action and clears the case from
  "needs you".
- Test runs never appear in the real-case numbers.

## Status

**Built 2026-11-22** (app `b591400`, full suite 2,611 pass): `wasel_core/evaluation/limits.py` (question
limits by kind, story exceptions listed), `live.py` (checks on a real case), `wasel_runtime/live_checks.py`
(reads saved messages), a "needs you" reason in `case_views.py`, a "Checks" block on the case page,
"Quality on real cases" with "Mark as reviewed" on `/operations`. 9 new tests, and a test that every
story's limits match the shared defaults or a listed exception. Browser-checked on desktop and
phone with two invented cases, including a review that cleared the reason.

## Costs and risks

- Free: no model calls.
- False alarms are possible (for example a long number read as an internal id). Each rule gets
  tests with real-looking messages; the case page always shows the message, so staff can judge.
- Touches Moustafa's case view (`case_views.py`, `case_pages.py`); a file reservation is recorded
  first and his existing reasons are kept.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| L1 | Which checks run and which raise "needs you" | As in the first table |
| L2 | How they run | Worked out when read; no new tables |
| L3 | What is shown | Case list reason, case page detail, a "Quality on real cases" line |
| L4 | Staff action | "Mark as reviewed", recorded, clears "needs you" |
| L5 | Question limits | The scorecard's budgets by case kind, in one place |
