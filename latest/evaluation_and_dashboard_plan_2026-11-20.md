# Evaluation and the operations dashboard as one plan — draft, 2026-11-20

Owner: "we cannot discuss evaluation alone and the monitoring dashboard alone. these two are
interconnected and need to be planned accordingly." Planning only; nothing is built. This joins
`scorecard_design_2026-11-20.md` (evaluation) and the dashboard direction in
`implementation_plan.md`. The 23 expected endings still need the owner's approval, but within this
joint plan.

## 1. One loop, not two projects

```
   test stories ──► scorecard ──► version passes? ──► goes live
        ▲                                                │
        │                                                ▼
   new test stories ◄── failures found ◄── dashboard: live cases, checks, people's actions
```

- **Before release**, the scorecard runs the test stories and decides whether a version may go
  live. The dashboard shows that result and which version is live.
- **While live**, the same checks run on real cases, and the dashboard shows them as they happen.
- **People's actions on the dashboard** (taking over, correcting, the manager deciding against
  the suggestion, clearing a flag) are judgments about the agent. Each one is saved as a label and
  can become a new test story. The scorecard keeps growing from real use.

## 2. Built once, used in both places

| Shared piece | In the scorecard | On the dashboard |
| --- | --- | --- |
| **The checks** (end state, rule checks, question budget, consistency, cost and time) — one library | Scores each test try | Runs on each live case; a broken rule raises a "needs you" item |
| **One identity per case and per model call** | Ties a test try to its trace | Ties the case page to its Langfuse trace and to its checks |
| **Version stamp** (prompts, settings, model) on every case and every run | Which version was scored | Which version handled this case; what changed when |
| **One store of results** (scores, flags, labels, people's actions) | Writes each run | Reads it for the quality section and the case pages |
| **The grading model and its calibration** | Grades test reports | Grades a daily sample of live reports |
| **People's ratings** | Calibrate the grader | Rated where staff already work: on the case page |

## 3. What each place shows

- **Our operations dashboard (the home screen):** cases, "needs you", controls, settings, live
  check results, the latest scorecard per version, and a link out for detail.
- **Langfuse:** the full trace of each model call, test runs side by side, grader detail. A place
  to dig, not where people work.
- **Grafana (proposed):** system graphs and alerts. Quality numbers (pass rate, live rule breaks,
  consistency) are sent there too, so one alert setup covers both health and quality.

## 4. How the two shape each other's design

- **Every dashboard number has one definition**, the same one the scorecard uses: "a case
  reported correctly", "a rule broken", "a question too many". No second meaning on the screen.
- **"Needs you" is fed by the checks:** stalled, flagged, a rule broken, low consistency, a slow
  or expensive case. Fixing an item is also a judgment that is saved.
- **Each control the dashboard can change** (model, working hours, coordination switches) is part
  of the version stamp; changing one triggers the quick test set, and the result shows beside the
  setting.
- **Release gate on the dashboard:** the live version, the candidate version and their scores
  side by side; going live is one action, allowed only when the candidate passes.
- **The case page doubles as the review screen:** read the timeline, rate the agent's messages
  1–5, mark what went wrong from the failure list. That builds the grader's calibration and the
  failure list from daily work.
- **Test cases are never mixed with real ones:** test runs and simulator cases are marked and
  shown apart.
- **The lively style follows real events:** a story passing, a case closing, a streak of cases
  handled without a person. The "needs you" queue stays calm.

## 5. Build order, together

1. **Foundations (free):** case and call identities, the version stamp, the results store, the
   checks library. Both sides need these first. Detailed design (owner: track tool calls, retries, fallbacks, failures,
   latency at the small level; pinpoint any failure's source): `tracing_and_failure_design_2026-11-20.md`.
2. **Scorecard on the 23 stories** (after the endings are approved): runner, end-state and rule
   checks, consistency, the grading model and its rubric. First quick set within the standing
   USD 0.25 allowance.
3. **Dashboard, first slice:** case list (rows or cards), case page with timeline and rating, the
   "needs you" queue fed by the live checks, the quality section showing the latest scorecard.
4. **Calibration:** the owner rates about 30 messages on the case page; measure the grader's
   agreement.
5. **Controls and release gate:** settings and switches with their version stamp; quick set on
   change; candidate vs live.
6. **Langfuse and Grafana hookups** when the owner adds the keys; alerts on health and quality.
7. **The alive style** layered on once the screens are right.

## 6. Choices to settle before building

Owner, 2026-11-20: "i accept the first 3, i haven't yet reviewed the last one." Choices 1–3
are accepted; the 23 endings wait for review.

1. **Home screen:** our operations dashboard is the one place people work; Langfuse and Grafana
   are linked from it, not used day to day. (Recommended.)
2. **Where ratings happen:** on our case page, copied to Langfuse. (Recommended, so staff rate
   where they already work; the alternative is Langfuse's own rating screen.)
3. **Release gate:** a new version goes live only if the quick set passes, the owner can override
   with a written reason. (Recommended.)
4. **The 23 expected endings** in `scorecard_design_2026-11-20.md`, approved or corrected.

Checked against the course deck (C9): `c9_course_alignment_2026-11-20.md` — the plan follows it;
ten gaps listed there, all added to this plan (owner, 2026-11-20): step grading, groundedness,
memory measures, pass@k and recovery rate, named safety counts, a second human rater, ambiguous
stories, the scorecard's written limits, cost per successful case and people's signals, and safe
rollout with rollback rules. Langfuse stays (owner: "keep langfuse if we can accomplish everything
without langsmith").
