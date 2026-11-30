# Baseline design for the course rubric (2026-11-30, Moustafa)

Owner: "Yes, design it", then "Yes, build both": **built** in app `22a4e0a`
(`--baseline manager-first`, `--baseline simple`); not played live yet. Rubric need (`course_rubric_2026-11-30.md`):
criterion 3 "tests a simpler design on the same cases", criterion 4 "a credible baseline on the
same tasks, inputs, and metrics" with final cases protected and equal budgets, criterion 5
"compares the outcome with the baseline and quantifies uncertainty".

## What already exists to plug into

- The coordinator takes any agent through one port (`CaseAgent.run(wake)`, see
  `case_agent/plug.py`). The scorecard already swaps the investigator and the case agent
  (`--case-agent`). A baseline is a third thing in the same slot.
- The scorecard, 55 approved stories (18 held out), played people and harm checks stay the same
  for every design. That is what makes the comparison fair.

## Two baselines (recommended: build both)

**A. Today's practice, no model ("manager handles it").** What a branch does without WASEL: the
failed delivery goes straight to the Branch Manager with the record (status, reason, detail,
holder); WASEL asks nobody. When the manager replies, the reply goes word for word to the parcel
holder; the case closes on the company record. Plain code, no model calls, about a day of work.
Expected result: passes the few stories whose right ending is a plain report, fails the rest.
What it shows: how much the manager would have to do alone (time to an agreed plan, messages to
the manager, cases closed without them). Risk: alone it looks like a straw man, so it should not
be the only baseline.

**B. A simple agent ("one prompt, same tools").** The same model, tools, code limits and message
limits as the case agent, but the instructions cut to one short page: the task, who the people
are, and "report to the manager when they must decide". No reason, kind or stage guides, no
skills, no second reader. Written once, before any held-out play, and never tuned on stories.
What it shows: whether our designed instructions and reader earn their cost; this is the
"simpler design on the same cases" the rubric asks for. About one to two days, mostly a second
instructions set and a switch (`--baseline simple`).

The old investigator is a third comparison we already have, but it is not simpler, so it does
not count as the baseline.

## Fairness rules (criterion 4's "5")

1. Same stories, same played-people sheets, same model and settings, same limits, same checks.
2. Baselines are frozen before the final run; nobody changes them after seeing a story's result.
3. The 18 held-out stories are played once at the end, the same number of tries for every design.
4. Cost and failed tries are counted for every design, so cost per successful task compares.
5. Report pass rate with a range (e.g. a Wilson interval), not only one number.

## Cost estimate

- A: no model cost (the played people still cost about USD 0.005 per play).
- B and the case agent on the 18 held-out stories, 3 tries each: about USD 0.5 to 1 each.
- One tuning-set run of B to check it works (not to tune it): about USD 1.

## Open choices for the owner

1. Build both A and B? Recommended yes: A is the honest "today", B is the credible simple design.
2. Which WASEL agent is compared: the case agent (newer) or the investigator (demo today)?
3. Final run date, so the held-out stories are played once, after tuning stops.
