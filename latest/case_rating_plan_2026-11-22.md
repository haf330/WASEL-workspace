# Rating on the case page — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all five"): choices T1–T5 as recommended. T1 revises
the 2026-11-20 "rate 1–5" wording to the grader's four pass/fail marks.

**Revised** (Moustafa, 2026-12-04): T1's fault code is no longer optional. Each failed mark
needs one fault code from that mark's list; a passed mark takes none. The case page and the
server both enforce it (app commit in `team_handoff.md`). Marks and fault codes unchanged.

Owner, 2026-11-22: "Yes, plan it" (the last part of the monitoring dashboard). From
`evaluation_and_dashboard_plan_2026-11-20.md` §4 ("the case page doubles as the review screen")
and `c9_course_alignment_2026-11-20.md` gap 6 (a second rater).

**Already accepted** (owner, 2026-11-20, choice 2): ratings happen on our case page and are copied
to Langfuse. This plan does not reopen that.

## What it is for

- **Check the grader on real messages.** Today the grader was calibrated only on test-story
  messages (v2.1: 116 of 120 marks agreed with yours). Ratings on real cases show whether it still
  agrees once the messages are real.
- **Turn daily work into a failure list.** When staff mark what went wrong on a case, the weekly
  report and new test stories can come from it instead of from memory.
- **A second rater.** If Moustafa rates some of the same messages, we can measure how often two
  people agree, which tells us how far to trust any single rating, the grader's included.

## What exists today

- The case page shows the whole timeline, each message's rule checks (step 5) and the trace link.
- The grader gives four pass/fail marks per message (`says_what_it_must`, `clear_and_polite`,
  `right_language`, `nothing_invented`), each from a closed list of fault codes.
- Your 30 calibration ratings are a spreadsheet in the workspace, not in the app.
- Langfuse sending works when its keys are set; nothing sends ratings yet.

## What staff rate (T1)

**Recommended: the grader's four marks**, each pass or fail, with an optional fault code from the
same list and an optional note. A rating can then be compared mark by mark with the grader.

This **changes the 2026-11-20 wording "rate the agent's messages 1–5"**. A 1–5 score cannot be
compared with the grader's pass/fail marks, and two people's 1–5 scores agree less often than
their yes/no answers.

*Alternative:* one 1–5 score per message (quicker to give, but useless for checking the grader).

## What went wrong on a case (T2)

**Recommended:** on each case, a short closed list to tick, plus a note:
- asked someone again for something they had already answered;
- asked bluntly or in a challenging way;
- asked the wrong person, or the right person too late;
- reported too early, too late, or not at all;
- wrong facts in the report;
- did not carry out the manager's decision;
- something else (note required).

Each tick is saved with the case's traces, and Insights and the weekly report count them.
*Alternative:* a free note only (easier to write, impossible to count).

## Which messages get rated (T3)

**Recommended:**
- Every agent message on the case page gets a small "Rate" control.
- A **"To rate" list** on the operations page asks for a few a day: up to 5 messages from cases
  closed in the last day, reports first, then messages whose rule checks failed, then a random
  pick.

So ratings build up without anyone rating everything. Test runs never appear.
*Alternative:* rate only on request (fewer ratings, picked by whoever is looking).

## Comparing with the grader and between people (T4)

**Recommended:**
- **Grader on demand.** A command grades the rated real messages (paid, about USD 0.003 a
  message, so about USD 0.15 for 50; each run needs your go-ahead).
- **A "Ratings" page** shows, for each mark: how often you and the grader agree, a score that
  allows for agreement by chance (Cohen's kappa), and the messages where you disagree.
- **Where two people rated the same message**, the same numbers between them.

**Limit:** on real cases there is no story listing what the message must say, so the grader's
`says_what_it_must` mark would have to judge from the case's own facts. Until a version of the
grader prompt for real cases is checked, that mark is **compared only between people**; the
other three are compared with the grader too.

*Alternative:* grade every new real message every day automatically (more data, a steady cost,
and the grader never checked first on real messages).

## Keeping ratings (T5)

**Recommended:**
- One new table (schema 33) keeps each rating unchanged: the message, the marks, the fault
  codes, the note, the typed name and the time.
- Rating a message again adds a new record. Only each person's latest rating counts.
- Case ticks are kept the same way.
- Each rating is also sent to Langfuse as a score on the message's trace when its keys are set
  (choice 2).
- Your 30 spreadsheet ratings are imported once, marked as test-story ratings, so all agreement
  numbers live in one place.

No sign-in exists, so the typed name is a record, not proof of who rated.

## Where it appears

- **Case page:** a "Rate" control under each agent message (four pass/fail marks, a fault code,
  a note) and a "What went wrong" box for the case.
- **Operations page:** a "To rate" list (today's few).
- **A "Ratings" page:** agreement with the grader and between people, and the disagreements.
- **Insights and the weekly report:** the case ticks counted like failure codes.

## Done when

- A message can be rated and a case ticked from the case page; both are saved and shown with the
  name and time; a second rating by the same person replaces the first in the counts.
- The "To rate" list picks as described and never shows test runs.
- Agreement numbers are right on invented ratings, including chance-corrected agreement and two
  people.
- With the Langfuse keys set, a rating arrives as a score on the right trace (checked live once).
- The 30 spreadsheet ratings are imported and shown.
- One paid grader run on rated real messages, if there are any by then (otherwise on the
  simulator's cases), with your go-ahead.
- Pages checked in a browser on desktop and phone.

## Status

**Built 2026-11-22** (app `7534aa9`, full suite 2,655 pass): `wasel_runtime/ratings.py`,
`ratings_page.py`, `wasel_core/memory/ratings.py` (schema 33 `ratings`), the "Rate the agent"
section on the case page (fault codes shown with their meaning from the grader's rubric), the
"To rate" list, `/operations/ratings`, the case ticks in Insights and the weekly report, and
`python -m wasel_runtime.ratings grade --live | import-calibration`. 10 tests; browser-checked on
desktop and phone (a message rated in the preview; a phone overflow in the fault list fixed).

**Live checks:** a rating sent to the owner's Langfuse arrived as four `wasel.<mark>` scores on
the right trace (a test-run trace; read back through Langfuse's v3 scores API, since its older
read APIs were removed on 2026-11-16). The 30 calibration ratings and the grader's v2.1 marks were
imported into the `whatsapp-test` database: 116 of 120 marks agree (kappa 0.79, 0.93, 1.0, 0.78).

**Correction:** the plan said the grader costs about USD 0.003 a message; the calibration run cost
about **USD 0.011 a message** (so about USD 0.50 for 50).

**Not done:** a paid grader run on rated real messages: none are rated yet (no real traffic).

## Costs and risks

- Free to build. Grader runs cost about USD 0.01 a message (corrected), only on demand.
- With no real traffic yet, the first ratings will be on simulator and test-chat cases.
- Ratings are only useful if someone gives them. The "To rate" list keeps the daily ask small
  (5 messages, about 5 minutes).

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| T1 | What staff rate | The grader's four pass/fail marks, optional fault code and note (replaces "1–5") |
| T2 | What went wrong on a case | A closed list to tick plus a note; counted in Insights and the weekly report |
| T3 | Which messages | A "Rate" control on every agent message, plus a "To rate" list of up to 5 a day |
| T4 | Agreement | Grader on demand (paid, your go-ahead); Ratings page with agreement and kappa per mark; `says_what_it_must` between people only for now |
| T5 | Keeping ratings | Append-only table (schema 33), latest per person counts, sent to Langfuse, spreadsheet imported |
