# WASEL — Modular Implementation Plan (Stage-by-Stage)

## Current status and next work — 2026-11-15

Dated progress entries up to this date were moved unchanged to
`latest/history/implementation_plan-log-to-2026-11-15.md`. The stage definitions below stay
as accepted. Add new entries as short sections under this one.

**Grader playground: one order at a time (2026-12-04).** Graders handle only the order at hand
(other open cases of their shop close with a "Playground: …" reason), have their own manager and
staff, and see 55 recorded test plays plus their own cases on the dashboards, reset when the
session ends. The recorded plays are a frozen snapshot reloaded hourly: 49 finished, 6 still open
with a next check ahead (4 handed to staff, 2 waiting on the manager); the agent never acts on
them. Staff see only real data. Offline tests and a local browser check; no paid calls.
Hosted release pending.

**Page tours (2026-12-04).** Overview, the case page, Outcomes, Agent quality and Testing and
releases have a short tour like the Playground's, shown once and replayable. Offline tests and
a browser check at desktop and phone width. Hosted release pending.

**Playground agent timeline, no suggestions (2026-12-04).** The Playground no longer offers
reply ideas or "Try a twist". "What WASEL is doing" beside the chats shows the newest case's
agent steps and problems live from the saved trace, without message text. Offline tests and a
browser check with a scripted case model; no paid calls. Hosted release pending.

**Case agent action rules (2026-12-04).** Owner approved B1–B5 of
`case_action_rules_design_2026-12-04.md`. They are implemented in app `fee62c8` with offline
tests (3,811 passed). App `acc4725` makes repeat reads with nothing new free (3,812 passed). The 13 live evaluation cases E1–E13 and the replay of the tuning set
await the owner's approval for paid runs. Hosted release pending.

**Case checkpoints and stalled delays (2026-12-04).** The shared case agent checks a
vague next-day promise around the original reply time on the named day. The owner chose a
manager report in the same turn when the watched case is still delayed and no one has
a workable next step. In local live replays, the model proposed a branch-arranged retry
when the holder could do nothing and watched a new attempt when the driver had an agreement.
Hosted release pending.

**Playground clock and delivery (2026-12-04).** Two signed-in sessions start at 10:00
Beirut and can advance independently. A local live-model play submitted a confirmed order on
simulated time and closed a late-parcel case immediately after Mark delivered at 22:00.
Released as `release-2026-12-04` (app `72d8dbd`), a new baseline: code 21 of 30, judge 56%.

**Hosted model access (2026-12-03).** Graders can paste an OpenRouter key in the Playground
and remove it or sign out. The service separately probes its default key and reports Down
when the probe fails. The hosted release and live handoff check remain pending.

**Playground reply replay (2026-12-03).** Live replay of the failing manager turns on an
isolated copy of the seven-case demo confirmed that a short number and a longer approval
settle the held reply for the right order. The newer case agent also saved approval locally
after the number and the tap. The hosted Playground was outside the replay.

**Working hours for scheduled follow-ups (2026-12-03).** A time jump or restart after
closing moves overdue checks to the next Beirut opening. Offline scenarios cover a
1:14 a.m. jump, resuming at 8 a.m., an overnight delivery and a send that reaches closing.

**Playground layout (2026-12-03).** Local app `f2727d8`: the chapter picker folds while a
chapter runs, and a sticky panel beside the chats holds Your move, the clock, steps, events and
orders. Flag reasons and Mark delivered sit in Your move. Offline and browser-checked; not
deployed.

**Course report at the third release (2026-12-03).** App `39fec57` (docs only): the report,
README and course checklist describe `release-2026-12-03-3` as the live version and keep
evaluation 2 as the held-out result for frozen `3ddaefb`.

**Playground order-read evidence (2026-12-03).** The local Playground offers a read-only
panel for the case agent's saved order-read details and their timing relative to a question.
Older reads can lack a saved snapshot. Deployment remains pending.

**Model budget settlement (2026-12-03).** Offline regressions cover reuse of released
headroom, unknown costs, and repeated settlement across ledger handles. The last published
Playground still uses the earlier accounting.

**EECE 503P report, rubric, and demo-script sync (2026-12-03).** App `78c8f7e` (offline docs only;
`production` `fc6d715` and evaluated `3ddaefb` untouched): updated `docs/report.md`, `threat-model.md`,
`failure-matrix.md`, `coordination.md`, and `README.md` with C9 metrics, exported traces, `3dced4ba`
model-attack plays, outage final-state checks, hosted URL, and `3,712` test count, plus synced
the demo run of show, rubric map, and submission checklist.

**Release pipeline (2026-12-03).** App `a6bdbe2` to `86a4ef9`: the release command on the
sealed stories (EV21, EV24) with a chart, the path choice against `production`, browser and load
tests on the built container, a security scan on every push and the manual Release workflow
(`WASEL/docs/release.md`). Verified offline and locally; not yet run on GitHub (secrets) and no
paid gate or judge baseline yet. See the [handoff](team_handoff.md).

**Reply routing keeps the whole reply (2026-12-03).** App `4839f1f`: a reply naming no order
attaches whole to its one case instead of the router model's excerpt, which had dropped the
customer's window and the request in a local play. Offline tests only; not yet in a release.

**Recorded runs in the playground (2026-12-03).** App `7b97d5e`: **Inspect a recorded run**
opens two saved case-agent tuning plays (one passed, one failed) read-only, with links to the
decisive messages and final records. No model call and no case. Owner, 2026-12-04: they now hold
the three praised self-played stories (app `8a0e9d0`), and More situations offers three.

**Custom Playground stories (2026-12-04).** Restored by owner request. The story picker
shows **Write your own story** above the chapters and points to it in the tour. Two examples
show graders how to write an idea. The grader's own AI formats it and the Playground
validates it before starting the simulated order. Hosted release pending.

**Scripted driver turn in the playground (2026-12-03).** App `95f1a3c`: in A late parcel,
**Simulate driver reply** sends the rehearsed driver update once while the case waits on the
driver's first reply; the live agent decides what follows and the player makes the manager's
decision. Verified with a scripted agent only; a real-model rehearsal is still to do.

**Blocked actions and outcomes in the playground (2026-12-03).** App `0e23859` shows refused
tool calls, second-reader rejections, failed wakes, blocked checks and the company record
coming back in the case timeline. Your move names the latest block that nothing visible
followed and links to its row. The checks chip reads "Message checks: no open issues", and a
finished chapter leads with the recorded outcome. Saved records only; no agent change.

**Playground turn after delivery (2026-12-02).** App `c2c88e7` clears the turn and reply
ideas when the company records delivery for the chapter's case. An open case shows how to
advance to its next check.

**Playground reply ideas (2026-12-02).** App `fc6d715` updates reply buttons for all four roles from the
[Talabetak evidence review](research/playground_reply_ideas_review_2026-12-02.md). The driver
can claim delivery in chat, then use Mark delivered under the order. Local checks covered
the open case before the company step and closure on the next scheduled check.

**Case page live refresh (2026-12-02).** App `347e895` refreshes the status badge, stage bar,
Now card and timeline from the same response. A Chromium regression closes the case from a
second session and checks all four parts on the next poll without reloading.

**Playground chat (2026-12-02).** App `f51b6e4` updates the chat layout and restores
the active chapter and current turn after navigating back to the playground. See the
[handoff](team_handoff.md#playground-chat-and-your-move-2026-12-02-moustafa).

**Handling instructions in order reads (2026-12-02).** App `1ea0a1c` fixes finding 3 of the
intake review. Offline tests only; not played with a model.

**Phone quote check (2026-12-02).** App `51ddae8` fixes finding 1 of the
[intake review](intake_reviewer_check_2026-12-02.md): a saved phone that is not a number the
merchant wrote in the cited quote is held before the summary. Offline tests only; the 23 phone
quotes from earlier live order chats still pass. Still open from the review: a total that
includes delivery shown as an item price (needs T004) and handling instructions missing from
the case agent's order read.

**Grader playground (2026-12-01).** The hosted settings select the case agent (`ab1a477`). The live refused-cancel rehearsal closed on delivery (`990d5d9`, [handoff](team_handoff.md#live-grader-rehearsal-completed-2026-12-01-moustafa)); offline fixes added for awaited-chat turn selection (`a2b76b3`) and System/Weekly report Beirut formatting (`60b8f7a`). The [reply and layout pass](team_handoff.md#playground-reply-and-layout-polish-2026-12-01-moustafa) adds keyboard and responsive checks in Edge with a scripted chat state. On 2026-12-02 app `6225b53` fixed four new-player confusions (staff refusals explained, button questions take the turn, short case reasons, taller chats), deployed to Azure the same day.

**Local course demo (2026-12-02).** The [run of show](course-demo-run-of-show.md) uses
Chapter 2 and the frozen case agent. A live rehearsal verified the changed driver instruction,
the owner and next check on the case page, and closure on the simulator's Delivered step.
Live smoke verification of Chapter 1 and grader access to Azure remain open.

**Clocks stop on settled orders (2026-12-01).** Replaying 15,093 real September orders through
the rule code ([results](real_order_replay_results.md)) found the 72 h clocks running on 481
settled orders. App `9b13a4f`: the simulator now ends clocks on any recorded outcome of the decision table unless a
later delay or new attempt reopens it; 497 of 498 affected orders are no longer handed over.
Offline tests only.

**Case-agent quiet watch, verified reads and wake dedupe (2026-11-29).** App `5c6a92c` fixes
the three offline-audited boundaries: `quiet_first_move` runs before `CaseWake`, mid-wake or
pre-timer company read failures follow M218 (`company_read_failed` / `deadline_blocked`), and
mid-wake replies already consumed in `CaseWake` do not trigger a redundant `reply` wake. 258
offline tests pass; live tuning still awaits OpenRouter credit.

**Case-agent plan approval (2026-11-29).** App `e3e3e65` ties the decision to a delivered
current report or follow-up and preserves the manager's reply reference. The audited vague
and older approvals stay pending. Scripted cases pass. Live tuning is still pending.

**Custody and dispatch record formats (2026-11-29).** App `0a3e887` handles the documented
status/detail records in simulator registration, approved-return closure, and dispatch
time labels. Paired offline replays pass. Fixture conversion is still open.

**Case-agent scorecard (2026-11-29).** App `93ee5c4` counts questions and watches, checks the
decision model, and recognizes recorded pickup or return when it completes the specific
work the case was waiting for. Offline tests pass. The 35-story live tuning run is next.

**Changed-decision story (2026-11-29).** Played people can write on their own; new tuning story
where the manager changes an approved time (app `ef7a8a5`). 54 stories. Offline tests only.

**Judge times and staff alarms (2026-11-29).** The checklist judge's timeline is in Beirut time
(app `3cb0964`). The case agent alerts staff at 20 messages or USD 0.30 on a case, without stopping
(app `7ad65c6`; plan §6 starting values). Offline tests only.

**Story variants (2026-11-29).** Arabizi and difficult-manner variants of approved stories,
and four "will not help" drafts that must end through the manager (app `f6c79b4`; see
`benchmark_dataset.md`, "Variants"). Offline tests only; played after the agent passes the
original set. The four will-not-help stories are owner-approved (app `231e375`). Slow replies (3 hours, never at night) added in app `3a1bbc9`.

**Less sent to Langfuse (2026-11-29).** One span per model call goes to Langfuse (app
`68cacb2`); the local store keeps all. A batch that times out is now sent again (app
`a578818`). Only chosen runs are sent (app `c1ec5ae`: `--langfuse`, or the hosted settings).
Offline checks only.

**Loop rework step 6: second reader (2026-11-29).** Built with the owner's added safety role;
offline tests pass. Done after one live play, once OpenRouter credit is back.

**Loop rework step 5: live model adapter (2026-11-29).** The case agent can call the real
model with built-in tool calling Smoke play ran
2026-11-29 (about USD 0.01; `experiments/case-agent-smoke/`); step 5 done.

**Loop rework step 4: instructions written (2026-11-29).** Charter and guides committed for the
owner's reading (see Architecture); done when the owner has read them. Next: step 5, the case
agent with a real model, after checking both providers' tool calling.

**Loop rework step 3 done (2026-11-29).** One wake runs end to end with a scripted model:
calls carried out on the records, refusal and step limits, held messages on news, resumed
wakes. Next: step 4, the instructions and skills (for owner reading).

**Loop rework step 3, first part: tools and gates (2026-11-29).** The tool list, the seven
hard limits as code gates and time worked out in code; offline tests (see Architecture). Next:
running the calls against the records, resumable wakes, mid-wake events.

**Loop rework step 2: case file and time labels (2026-11-28).** Built beside today's agent and
not used by it yet (see Architecture). Offline tests rebuild the file from a recorded
points-design case. Next: step 3, tools and gates.

**Coordination agent loop rework (2026-11-28, owner approved).** Plan:
[agent_loop_rework_plan.md](agent_loop_rework_plan.md). One case agent per order with built-in
tool calling, a code-kept case file, about 11 goals with reasons instead of about 190 rules,
seven hard limits in code, message-pace limits instead of question caps, a second reader before
each message. Built alongside today's agent; switch only when it wins on the same stories.
Step 1 (rule table and goals for owner review) is next. No app change yet.

**Report context signals (2026-11-28, proposal 8): not built.** WASEL's order reads carry no
tags, no other orders of the customer and no merchant rate, and the manager report is written by
the model, so a new input would need paid runs to check. Asked in T009 ("Can the order reads give
the manager context?"); waits for Talabetak's answer and an owner choice. No app change.

**Speed measure and silent driver-held parcels (2026-11-28, proposal 6).** App `55aab7d`. The
scorecard now reports story-clock hours to an agreed plan, the first manager report, a decision
and the close, per story and across stories; no threshold (not an owner policy). A parcel silent
72 hours with a driver already opens a no-action clock case; a test now proves it. Offline tests
only (3,293 pass, the known "Other" failure); no paid run, so no speed figures for agent 0.1 yet.

**Delay triage (2026-11-28, owner "Yes, build it", option A).** App `cfb4132`. A low-risk
first delay (Request Postpone, سيتم توصيله في المرة الثانية, Transfer) is watched quietly for 48
hours with no questions; everything else, unknown labels and second delays are investigated at
once. Verified offline (unit risk table and a test per path: Delivered, new delay, cancel request,
timeout); no approved story opens on a low-risk first delay, so none changes. Two drafts updated.
Not played with a model; the downstream investigation is unchanged.
Revised 2026-11-28 (owner "Yes, 24 h once"): one 24 h extension (app `a1eeaee`) when a new attempt is recorded
at hour 48, Delivered & Return closes, Cancel Confirmed ends; offline path tests only. Open:
moving the simulator and stories to the real `Picked Up` + detail shape for warehouse and return.

**Approval scope and authorized timing changes (2026-11-28, M221).** App `d89e96a` binds
manager approvals to the pending plan (`_after_report` rejects replies pointing to an
earlier proposal by `reply_to` or distinguishing time/driver details) and allows the same
assigned driver to update the decision watch for a customer-agreed time inside an explicit
single-day approved delivery window (`_coordinate_approved_time`). Verified offline only with
scripted models (189 tests passed across 7 suites; no live plays).

**Checklist judge (2026-11-28).** Built offline in the app (`evaluation/judge.py`): one Claude
Sonnet 5.5 call grades one saved play against the approved `play_checklist.md`, with a time and an
exact quote for every mark (marks whose quote is not in the play are dropped). `list` is free,
`grade --live` is paid (138 baseline plays: about USD 4-6), `compare` checks it against a
person's grades (EV11). Informational; not yet run or calibrated (`judge_calibration_plan.md`).

**Judge question sheet (2026-12-03, EV21-EV22).** Owner-approved split: code checks grade the
exact rules, the judge grades a fixed yes/no question sheet built by code from each story
(`evaluation/questions.py`, prompt `question_prompt.md`); a play passes only when both pass.
Hand sheets, judge grading (`--repeat` for consistency), compare and consistency commands built
offline with stand-in models. 15 sheets printed for the owner in
`experiments/scorecard/runs/2026-12-03-hand-grading/`. Not wired into the release gate; the
judge is not trusted on the new sheet until it meets EV11's bar against those grades.

**Saved-order experiment (2026-11-25).** An evaluation-only switch (`--saved-order`, off by
default) lets the agent's order-details read show WASEL's saved order from a story sheet. In 16
paid tries it was rarely seen and changed nothing. The `at-start` variant (4 tries) did not
use the pin fields and added an unneeded merchant question in the trap. Owner decision
M192: drop both for now (2/10). The switch stays off. There is no production reader. Results:
`experiments/scorecard/runs/2026-11-25-saved-order-crosscheck/results.md`.

**Provider order (2026-11-24).** Owner: OpenAI first, then Azure, then Claude Haiku 5.5 for
every model; an access refusal moves to the next route. App `16ec0f6`; app `5e23a03` lets
Claude routes choose the order tool. Live Haiku-only check (USD 0.018): every role works; the
order chat makes small slips (price wording, a late summary), so Haiku stays a last resort.

**Grader sign-in and playground (2026-11-25, GA1–GA4).** App b45e467: sign-in for the hosted
service only (staff and grader roles), a Playground page first in the menu with one invented
shop per grader session and three one-click stories, and generated hosted settings for 30
shops. Offline tests and a browser check at desktop and 375px with a scripted model. Not done:
hosting (Azure, needs the owner's account) and a paid run through the playground. App 4ef63e6
(26 Nov): one chat per person side by side, a guide line, the shop's events with case links,
and Start fresh. App cc22603: a pretend company shaped like the real one (7 branches, 61 routes,
96 drivers, public place names, invented people), route drivers for stories, background
orders for other shops. App ce3f315 (28 Nov) matches the playground to September's record.
The one-click stories use the company's own labels. The refused cancel follows the record:
driver attempt, back to the warehouse, the office's system-held cancel request, then the
rejection. Background shares, reasons and amounts come from September aggregates. The
timing is compressed. Verified offline only.

**Dashboard by space (2026-11-25, EV18–EV19).** App `0373107`: the Statistics and Insights pages
are split into three pages, one per evaluation space: 1 Testing (ring gauges beside production,
release timeline, outcome grid, failure reasons, story by version; step and judge tracks "not
measured yet"), 2 Production agent (cases of released versions only, via `releases.case_version`:
dials, endings beside the test mix, case timeline, signals, needs-review list) and 3 Service
health (up/down light, five targets including company reads, reply band, spend against the
alert, provider strips, work counters). System keeps the administration. Offline tests and a
browser check at desktop and 375px on invented data; no real traffic yet. Then (EV20): owner targets on
the Production agent dials; Grafana reloaded and checked once the sleeping free stack woke.

**Version on coordination cases (2026-11-25, EV17).** Each wake of the service's coordination
agent records the service's version; `releases.case_version` says which version a case belongs
to (its last wake, "mixed" after a redeploy, production only for a numbered release). Production agent
reads it since the dashboard-by-space entry above.

**Statistics page (2026-11-25, ST1–ST4).** App `144db5e`: charts for agent quality across
versions, case outcomes and cost and reliability, for a day, 7 or 30 days. Offline tests and a
browser check. Superseded the same day by the three space pages (EV19), which reuse its charts.

**Agent 0.1 released (2026-11-25).** `agent-v0.1` at app `3e8669b`: 30 of 37 approved stories on
one try each (USD 0.37, 15 minutes); results in `WASEL/docs/agent-results.md`.

**Agent versions (2026-11-25, AV1–AV7).** Built and verified offline (3,053 tests): points in
every running setup; numbered beta versions from tags; release, production, status and results
commands; parallel scorecard with its own people model; comparison with production; full-set
gate; README trimmed with reference sections in `WASEL/docs/`. No version released yet; the
first release needs a paid full-set run (about USD 0.50). Dashboard 72/109.

**Showcase readiness (2026-11-24).** The WASEL repo will be shared with the graders. App
`315c45f` adds a README "Start here" and `examples/demo.toml` (service, test chat, pickup and
coordination on the simulator). Full suite 3,028 pass; offline acceptance S1–S4 pass. No
dashboard status changes. Live walkthrough of the README demo (about USD 0.01): order created;
a delay case questioned the driver and is watching the promised retry (app `536f6b3`).

**Retry evidence, M178 and M179 (2026-11-24).** Points prompt in app `b857b71`: check the
driver can still act before a retry, watch only an accepted or volunteered commitment, and use
its time as the deadline. 8 stories, one try each: 2 of 8. Same-trip checks with extra people
remain the main failure. App `119a1dd` (24 Nov) makes the four same-trip conditions grounds to
rule a retry out: 8 stories 4 of 8. App `50c7b49` looks for an agreed later attempt before
handing off (M180). App `0daaff8` limits each person in a manager task to the question and
one follow-up (M181). App `32d76c9` watches a step the holder reports as scheduled (M182).
App `b94db8a` asks whether the driver *will* take a step, so a yes is a commitment. App
`837cc1b` replaces that with a conditional request and adds a separate commitment check before a delay
watch (M183). App `a9b001e` requests a retry only after the driver's account and reopens one
only on a settled new fact (M184). App `39295e4` asks for an agreed later time before handing off
(M185). App `3450f13` allows one clear re-ask after a non-answer (M187). App `bb75791` asks "will you" for a step (M188). Full-story acceptance pending.

**Manager-task repeat check, M189 (2026-11-25).** D2 stays in force. In points manager tasks,
two delivered requests for a matching customer check with non-answers carry across a renewed
task. New settled evidence can reopen the request, and a distinct question can still use the
task's available rounds. The saved merchant try 2 checks and scripted integration tests run
offline with zero new model calls.

**Cancellations worked like delays, M190 (2026-11-25).** Points design: a rejected
cancellation may agree a plan with people (same commitment check as a delay watch) and report it
for the manager's yes or no to lifting the cancel request; after a yes the decision flow watches
the agreed step until the record shows it. Offline tests only; no live run yet.
M193 (app `9f5b902`, 2026-11-25): with the parcel back at the branch, the last driver is asked to
call the customer for when they can receive; the merchant only if he cannot reach them. One
draft story replayed twice with Luna: one try stopped on an unrelated memory-writer length error,
one passed (driver called, 18:00 reported, manager yes, closed on Delivered). One pass is not
reliability.
M194 (app `6293b83`, `ec56a53`): the short manager report adds "What WASEL tried" (calls asked
of people and questions left unanswered); points design only for the wording. Replays: story 2's
report named the unanswered call and silent merchant (budget check failed on a decider question);
story 1 passed after a wording fix. USD 0.084.
M193 revised (app `40e0dbb`): the merchant may be asked beside or before the driver's call; WASEL
reports no time only after that call. Replays passed both stories (USD 0.043); in the
silent-merchant story WASEL waited a day for the merchant before asking the driver to call.
M195 (app `066c9da`): a rejected-cancellation report never suggests a return, cancelling or
keeping the cancel request; with no time it suggests how to get one. Replay (USD 0.033): story 2's
suggestion followed it; story 4 stuck on the memory writer's over-long point names (third time).
Fixed in app `c23fac4`: the writer is told `point` is the id; an exact label maps to its id;
other names get the "use an `id`" correction instead of "too long". Story 4 replay passed with
no corrections (USD 0.016); the label mapping is tested offline only.
App `5b2adb4` (2026-11-26): "What WASEL tried" also lists answers that lacked the fact asked for.
Stories 4 and 2 replayed, both right (USD 0.032).
M196 and M197 (app `b2c2235`, `602aafe`, 2026-11-26): a confirmed-pin quote may join lines or add
a full stop; a driver's "not called yet" gets one wait, then a report. M200 to M203 (app `90452ba`
to `ba16469`): a time the customer passed on is reported as theirs; staff are asked about the
parcel's condition; a missing destination is said to be not confirmed; the scorecard's
`model_used` gate. M204 to M206 (app `94287b2`, `d649ac6`, `c085f34`): the wait for a call's
result stays offered, the result is filed under the request's point, the wake view names the
reply. M207 to M209 (app `0255ed2`): reports say "WASEL asked", the reminder repeats the request,
the merchant is asked at the latest when the driver says he has not called. Decisions in
`stage4_coordination_discussion.md`; Luna replays in the handoff. Full suite on `0255ed2` (2026-11-26): 3,163 pass, 2 fail, both
test faults, fixed in app `9409be2` (tests only). M210 (app `a67f368`): the points report never
suggests getting a fact from someone who said they do not know it; two Luna probes (partly, yes). M211 (app `cf14870`): a call request may serve a point the driver
could not answer; a delay that must report, with no reply owed, gets no new ask. Story 7 yes.

**Decider refactor (M170–M177, 2026-11-23).** Points for delay and cancellation now prioritizes
a feasible same-trip recovery, uses playbook suggestions according to the evidence, and hands off
when another answer is unlikely to change the manager's decision. Completed report points no
longer gate questions or otherwise allowed retries. Four fixed decisions with Luna: baseline 3 of
4, final draft 4 of 4 after clarification. In five full stories outside the tuning set, points
baseline passed 5/5 and the revised Decider passed 2/5. The revised Decider reached four expected
endings and used 15 questions before report versus 10. See
`experiments/scorecard/runs/2026-11-23-decider-full-story-comparison.md`.

**Coordination agent: fewer odd questions (M166–M167, 2026-11-23).** Points design only:
untouched playbook tests are no longer listed as points, one question per point and person,
"ask only what the next step needs", and the driver may be asked once to try again on this trip
(another call, or a floor/flat/entrance someone gave). Offline tests pass; 15 live decision
replays: 13 skip the odd question. Not yet run as full stories. Plan:
`agent_questions_plan_2026-11-23.md`.

**Changing a sent order, step 5 of 6 (2026-11-23).** The Change requests queue and storage
are ready for the change workflow to call. Done records the staff name and time and removes
the request from Needs you. Verified offline and in a browser on desktop and phone widths
with an invented request. The chat and sending workflow still need to call the recorder.

**Changing an order still being sent, steps 1–4 of 4 (2026-11-24).** Owner chose waiting
(AM17–AM20; plan `order_amendments_in_flight_plan_2026-11-24.md`). The change list shows her
orders still being sent; a pick keeps her words. When the result arrives, created starts the
change chat with them and not created closes with one line. After 24 idle hours a kept change
closes with its own notice. Live check, 3 chats, USD 0.0032: the mechanism worked in all
three; the Arabic "السعر صار 35 دولار مش 20" got a clarifying question instead of a change
(one try; `experiments/order-being-sent/results.md`). Build plan done.

**Staff actions on stopped order changes (2026-11-24).** AM14-AM16 built: "Checked: change
applied / not applied" after a manual check (the merchant hears once), resend once or mark as
told for an unconfirmed result, Close with a written reason for an unexpected error (nothing
sent). All go through the operations action log. Offline tests and a rendered-page check.

**Stopped order changes on the operations page (2026-11-24).** A change job that stops for
a manual check, an unconfirmed result message or an unexpected error is listed under System
with the order, merchant, the "(was: …)" lines, her words, why it stopped and any claimed
message, and counted in the attention links. Display only: no staff action yet, and an
unconfirmed message is never resent. Offline tests only.

**Order change wording fixes (2026-11-23).** AM13: summaries label a single address
"Address" (older saved wording still matches). Change messages say "the order for سامي نصر"
(no English possessive), the shown order uses the person's known language, and the Arabic
"Done" no longer repeats "تم". Offline tests (437 summary and service tests); not re-run live,
since only code-written text changed.

**Changing a sent order, step 6 of 6: live check (2026-11-23).** Seven invented change chats
(`experiments/order-changes/`) with the real order model and the simulated company: address and
combined price + phone changes in English, Lebanese Arabic and Arabizi, plus a picked-up order
to staff. All clean, 31 calls, USD 0.015. Owner's look: the unchanged summary labels the new
address "Original address"; the shown order is bilingual before the language is known; Arabic
"Done" repeats "تم". The item stays white: the real company's change operation is unknown (T003).

**Changing a sent order, step 4 of 6 (2026-11-23).** A confirmed change is sent by the
background worker: re-read first (only New Order; a detail changed meanwhile stops it),
one claimed send, then "Done", refused, failed, not-sent (staff hook) or unknown (one saved
lookup later, never a resend). Offline tests, including a crash while sending. Wired to
step 5's Change requests: not sent, cancel the whole order, a pick past New Order with typed
words. Next: the live check (step 6).

**Changing a sent order, step 3 of 6 (2026-11-23).** After a New Order pick the order chat
runs on a copy of the current order: six editable details, "(was: …)" lines before the
unchanged summary (AM12), newest summary only (AM3), "never mind" vs "cancel the whole order"
(AM11). Scripted-model tests in English, Arabic and Arabizi; no real model yet (step 6).
Next: step 4, sending the confirmed change.

**Changing a sent order, step 2 of 6 (2026-11-23).** A "Change an order" menu task lists
the merchant's orders WASEL sent (newest ten), always asks which one, reads the status on
the pick and says plainly when it is past New Order; an unfinished change closes (AM10).
Offline tests and a browser check in the test chat; no model calls. Next: step 3, the change
conversation.

**Changing a sent order, step 1 of 6 (2026-11-23).** Owner accepted the build plan with
two exclusions (AM9). Built the company side in the simulator: open-order list, change once
per reference (changed, rejected, not allowed, failed, unknown) and change lookup, over the
simulator's web entry too. Offline tests only; no model calls. Next: step 2, the "Change an
order" menu task.

**Order chat claims and language (2026-11-23).** App `dc74cdf` replaces pre-confirmation
replies that claim a confirmation or saved details, announce an unshown summary or switch
language; one reply language per order (revises NC4 for order chat); absent optional address
detail no longer holds the summary. Live replay of 15 cases (USD 0.024): the targeted slips
fell to 0. The completion slip (az-2) is fixed in app `4eb0edb` (a reading that completes the
order but says no_change is asked once); 8-case replay clean. App `a359855` (OC7) records the
currency written with the cited price and drops a leading address label; the experiment checker
treats an Arabic comma as a comma (OC8). 9-case replay (USD 0.015): no slip. A fresh,
never-tuned set of 15 chats (`experiments/order-chat-fresh/`) had 10 clean and missed the
owner's bar; app `d444108` (OC9) then reads Arabizi "lira" as LBP (az-f2 replay clean). The owner
does not count an Arabic name kept in Latin letters as a slip. App `16b8d62` (OC10) accepts a price
quoted with a collection label and no currency, using the account default (three f3 chats replayed
live clean). No open slip remains in the fresh set. Owner, 2026-11-23: "Collect messages and
identify when to summarize" is green (71 of 108); "Natural-language review / correction
conversation" stays white (real channel and broad review accuracy open).

**Multilingual order chat (2026-11-22).** The owner approved showing the summary
when all four required details are present unless the merchant says more is coming.
App `c878a5f` applies this rule in the reader, proposal form and semantic reviewer.
Missing summaries fell from 15 to 2 across 21 matched scripts. Both dashboard items
stay white. See `experiments/order-chat-languages/results.md`.

**Fixes for the 22 Nov code review (2026-11-22).** All 11 findings in
`experiments/reviews/2026-11-22-app-code-review.md` fixed, each with a test (app `8a27ac3`,
2,687 pass with the same 2 known fails here (125 affected tests re-run after rebasing onto haf330's `37a9b16`)): the gate reads every run of a version and a scorecard run is refused when its
stories play other coordination settings than the version it is saved for; one model request is
one target event; cost is on each try only; a per-provider call counter feeds the provider alert;
the alerts gate reads the latest switch value; report timing uses replies linked to the case;
live rule checks skip unsent messages; the release warning and target totals refresh live
(browser-checked in two tabs); a trace lookup error no longer fails a saved rating. Not
re-checked on the real Grafana stack: `grafana-load` must be run again to load the new rules.

**Staff actions on the case page, step 1 (2026-11-22).** Owner (Moustafa's session): S1–S9
accepted, S5 (b) is M155; hand back note optional, missed checks dropped at hand back except the
manager flag, one fresh agent wake, "held too long" after 2 hours. Built: take over / hand back
with the handover summary, clear the flag, move the next check, close with a reason, record the
manager's decision (picked message or words heard by phone). App `dacfd60`, 2,677 pass (the same 2 fail as on the untouched commit here). One live
run (USD 0.006). Step 2 (send as staff, re-send the report, check now; S10–S12) built in app
`f027aa5`, offline-tested and browser-checked; no live run (S8).

**Coordination agent playbooks (M159, 2026-11-22, app `dfbf904`).** The shared playbook is
fixed for both designs: unique test ids (the address tests no longer hide behind core points),
the delay view built as data with ids and real roles, `when_established` for every cause, neutral
wording, advice in the playbook, current status lines, and a structure test. No new causes or
reasons (T009). Offline only.

**Coordination agent instructions (M158, 2026-11-22, app `970c2d9`).** The points design's
decide prompt is rewritten by stage: about 40–50% shorter, 9 negatives, no rules code enforces,
the three contradictions gone, three worked examples, reason advice beside the playbook. 27 new
offline checks; 2,770 pass. Not run on a live model. Next, on the owner's go-ahead: the live
comparison of the points design (memory, tools, instructions) against notes.

**Coordination agent tools (M157, 2026-11-22, app `e3fcb53`).** Built offline behind the same
`coordination_memory = "points"` setting: one action per decision from the tools the stage
offers, a lighter ask, no overlapping tools, a result for every action with a fixed refusal
code, no notes in the decision, a report from the points, and a tool-list version. 22 new
tests; 2,743 pass. Not run on a live model (owner). Next, on the owner's go-ahead: the live
comparison with the memory redesign. Plan and departures: `agent_tools_plan_2026-11-22.md`.

**Coordination agent memory, case points (M156, 2026-11-22, app `3ff8392`).** The coordination
work parked by M135 is reopened. A checked memory for the investigator is built behind
`coordination_memory = "points"` (default off): points drawn up by code, a memory writer whose
quotes code checks, question limits (a named open point, one follow-up per point, 3 rounds per
person before the report, a safety stop at 8 per case), and "enough to act". The decider gets a
shorter view with a transcript lookup. Tested offline only (13 new tests, 2,718 pass); by the
owner's direction ("do not go for live testing yet") it has not run on a live model. Plan:
`agent_memory_plan_2026-11-22.md`. Measured weakness it targets:
`experiments/scorecard/runs/2026-11-22-measure.md`.

**Lively dashboard style, step C (2026-11-22).** Moments: a closing case glows and leaves the
list, the streak bumps or resets, and a release, test run or target met gets a short highlight.
The release, targets and test sections refresh live without losing typed text (app `2b2900f`,
2,668 pass). All three steps of the lively plan are built.

**Lively dashboard style, step B (2026-11-22).** Live motion from real events: a read-only
`/operations/pulse` asked every 10 s, one small script, an event list, live times, the agent
pulse and a Calm switch (app `7e9754e`, 2,667 pass). "Needs you" never moves. Browser-checked with invented events at
desktop and phone width. Next: step C (moments).

**Lively dashboard style, step A (2026-11-22).** Owner approved L1–L8
(`lively_dashboard_plan_2026-11-22.md`). Step A is built: a shared top bar and colours on the
operations pages, today's counts and streak, the pipeline strip, a stage track on each case, and
rows or cards (app `6f1d033`, 2,664 pass). No scripts or motion yet. Browser-checked at desktop and phone. Next: step B, live
motion from real events.

**Operations case views (G8, 2026-11-21).** Staff can filter the open cases and read a
single case's timeline. Offline S4 browser verification covers the list, Needs you filter
and case page at desktop and phone widths. Ratings and staff case actions remain deferred.

**The case carries on after staff resend or confirm a message (2026-11-21, app `82bd6b2`).**
G7 (revises G6): the reminder, a decision's follow-up or the manager deadline start from the
staff action, as the first send would have started them; no model call. 5 new tests (all fail
on `16becf4`), 2,565 pass; checked offline in the running service and once live on a delay
case. Open: messages claimed before this change carry no follow-up.

**Stuck coordination messages are visible (2026-11-21, app `9c241c6`).** A case message saved
as claimed before a crash, or answered "unknown" or "failed", is listed on the operations page
and counted on `/health`; staff resend it once or mark it as sent (G3–G6 in
`service_build_plan.md`). Never resent automatically. Offline tests and an offline service
check (killed mid-send, restarted, resent from the page). Open: the case is not woken after
staff act, so its reply reminder does not start.

**Bounded concurrency & per-person/per-case locking (M139, 2026-11-18).** Built at app
`009ea93` while keeping `serve` single-process (`.wasel.sqlite3.serve.lock`). Replaced the
global `FrontDoorRuntime.lock` and `CaseCoordinator.lock` bottlenecks with keyed locks
(`LEVEL_POLL -> LEVEL_CASE -> LEVEL_PERSON`), bounded worker pools (`max_turn_workers=8`,
`max_coordination_workers=4`), batched cross-merchant wakes, mid-wake `case_watermark`
re-checks, thread-safe shared adapters/clients, SQLite `WAL` + `5 s` wait + `BEGIN IMMEDIATE`,
and `/health` + `/operations` pool/queue/`lock_wait_failures` metrics. Verified offline (`10`
new concurrency checks, `2,491` Linux Docker passes with mounted deployment files, Docker
`sim-chat` smoke check); optional live model confirmation waits on owner approval.
The SV64 reply bypass was reproduced and fixed offline. Reply and scheduled wakes now
share one pool, with pending reply work recoverable after restart. The 8/4 regression
measured peak case execution and reconciled the drained queues after replay of an
accepted reply. See [the M139 results](../experiments/service-load/results.md).
The local reply-latency candidate removes one order-details lookup before dispatch for plain
single-case replies. The five-pair receipt guard on published app `63b4980` missed
the allowance by 86 ms. Publication is held. See
[the paired offline measurements](../experiments/service-load/reply_latency.md).

**Service reliability (2026-11-19, app `6744d00`).** Offline fixes: takeover vs. burst race, `/health`
timer liveness, non-sticky reply-wake error, clean stop, operations locking and channel, job lock-file
cleanup, locked diagnostics, Windows `tzdata`. The container suite passed on
descendant app `c8344fc`. Background loops stay fail-stop by owner choice.

**Frinzo message connection (FZ1–FZ8, 2026-11-18).** Built at app `8f9f0d3` in WASEL's
proposed format (Frinzo's is unknown): safe sending with a lookup after lost answers, signed
incoming events saved before handling, the 24-hour and late-reply rules, staff pause,
delivery results, operations-page lists. 15 checks against a pretend Frinzo; not checked
against Frinzo. Next when Frinzo answers: translate to its real format, menu, signature and
templates; CC9 (earlier chats) stays out.

**Talabetak meeting changes (TM1–TM5, 2026-11-18).** Frinzo confirmed; Talabetak builds real
APIs. Owner decisions: orders need only name, phone, address and amount (supersedes SV24's
parcel question); special instructions kept and sent; geography on/off switch on the
operations page, off by default; pickup needs the ready time, the vehicle (car/motorcycle) and
a yes, then the merchant is told what was sent. Built at app `befb236` with offline tests and
one live real-model order and pickup. Driver-assignment updates wait for Talabetak's API.

**WhatsApp test bridge (SV60, 2026-11-18).** Owner decisions W1–W4: test only (simulator),
phones mapped to simulator people, Meta test number first, real model on. Built with offline
tests (mock Meta) and live-checked from the owner's phone (menu and the first order reply).
Coordination across three phones (merchant, driver, Branch Manager) is set up but not yet
played. Moving to the owner's Business number and a permanent token are open. Frinzo sending
(CC8–CC9) stays the real channel plan.

M191 adds static pins to the Meta test bridge. Signed offline fixtures check that the
exact point and quoted reply reach the intended case, that ambiguous pins use the existing
order question and that the old attempted point and confirmed destination retain their
sources. Real-phone coordination and Frinzo payload verification remain open.

M191 confirmed pin relay uses the points agent's existing driver and manager
actions. Offline signed fixtures check exact native and pasted URLs, address and
entrance in the driver payload, manager approval for a changed address, and clarification
for an ambiguous or wrong-case reference. Live model selection remains to verify.

| Stage | Status |
| --- | --- |
| 0 Foundation | Complete and published. |
| 1 Geography | Geography regression gate met at `d1e2fe2`: 148/150 correct, zero wrong routes on the reused key. All 33 pending labels still need owner review; independent production acceptance remains open. See [review](geography_acceptance_2026-11-14.md). |
| 2 Intake / validation | Synthetic workflows implemented and checked; real channel, company rules and API blocked on T001–T007. |
| 3 Pickup | Synthetic reads, routing and live-checked merchant conversation; real pickup handling blocked on T008. |
| 4 Coordination | Rejected cancellations and delays/clocks implemented on the simulator and live-checked (D1–D5 complete); real events blocked on T009. Multi-case reply attribution: the about 1-in-4 "which order?" rate is accepted (M141). M142 (2026-11-19) times checks from people's words within working hours (offline verification). Early attributed replies now reach the investigator during a delay watch (scripted simulator check). M147 (2026-11-20) also watches an approved plan nobody must act on, timed from the manager's words, and M148 does the same for a decision given after a manager task (scripted simulator checks). Live replays R197–R198 found three faults, fixed in M149 (scripted checks; live replay pending); M150 settles fix 2: someone the parcel is only collected from is told, not asked (prompt only). Live replays R199–R200 passed every check for M149–M150; M151 (fix 5) asks only contactable people in a follow-up (offline). M152 (2026-11-21) fixes the four quick-set rerun problems (two prompt, two code); the quick set afterwards passed 5 of 8 code checks, with two cancellation stories stalling on a pending details check (`experiments/scorecard/runs/2026-11-21-quick-after-fixes.md`); M153 lets a pending details check not block a first question, and both stories then passed; M154 puts the details-check reminder on at most one question per person (three stories pass, one try each). |

**Priority (M135, revises M116):** coordination is parked (see
`coordination_parked_2026-11-15.md`); build the remaining areas, then return to it. Next:
CR15 is fixed offline and CH1 is complete below; revisit remaining priorities with
the owner. Batch intake and existing-order changes are deferred by the owner (2026-11-16);
their future scope remains, but neither is next. CH1 confirmed-order history is implemented offline; broader lifecycle history and deployment remain open. The three small M116 items were done under M134.

**R195 follow-up (2026-11-19).** The delay investigator can report a confirmed driver's early
replacement offer for a new manager decision. Scripted simulator checks cover approval before
and after the previous check, the resulting driver request, and scheduling from the driver's
new confirmation. Live replay R196 on app `c8344fc` verified the approval path
and passed the old check time without a follow-up.

**Faster replies (SV38, 2026-11-17).** Owner-agreed order: (1) measure, (2) burst wait 7 s to
about 4 s (revises MB1; owner confirms the value first), (3) one model call instead of two on
ordinary turns (details settled first), (4) check prompt caching. Not now: a typing signal
(Talabetak question 3: typing signal), a smaller model. Step 1 done: timings in the usage folder and the
runner's report; paid baseline S1–S4 passed (order turns 17–37 s, the review 7–9 s per call
on every turn of a complete order). The owner kept the review on approval (A2 unchanged).
Step 2 done: burst wait 4 s (B1 revised; tried, reverted, re-applied after a runner fix and
kept by the owner, SV40–SV42). Paid S1 then stopped on a reviewer error at the approval, which
is open. Also SV42: the service starts when any order-model route passes its checks.
Step 3 (SV44, owner "Yes, option A", 2026-11-17): the reading call also drafts the reply; the
draft is sent only on a plain turn (all changes accepted as proposed; no refusal, lookup,
correction, repair, review, summary, approval/finish/cancel or notice), otherwise the separate
reply call runs. Fixed code-written replies (option B) were not chosen.

**Company connection (SV50, 2026-11-17).** Coordination-first connection, built before
Talabetak replies (decisions CC1–CC5, `company_connection_discussion.md`). Step 1 done
offline: saved-position update reading, catch-up, repeats ignored, expired-position recovery,
a client for our proposed contract and a pretend Talabetak. Step 2 done offline (SV53): the
service uses it when configured, checks every 60 seconds and alerts operations contacts by
WhatsApp after 5 minutes of failures and on recovery. Next: safe Frinzo sending (CC8–CC9). Real translation waits
for Talabetak's access route and form.

**Conversation routing (CR-1, 2026-11-16).** One front door routes every incoming message by
code rules and keeps each person's current topic in SQLite. CR-2 (2026-11-16) holds coordination
messages for busy merchants behind one notice; CR-3 keeps, reopens, reminds about and deletes
drafts. CR-4a connects real intake and pickup behind the playground front door and was
live-checked. CR-4b step 1 saves/restores the real order state; step 2 moves the order turn
into the application and supplies an unlimited application ledger from playground startup.
CR13's post-move intake-only live replay passed (2 calls, USD 0.000603715). Step 3 adds the
application order task with active-state checkpoints (schema 16) and a serialized automatic
draft timer, used by the playground. CR14 checked the final composition live: process restart,
confirmation and simulated submission, draft reopen and automatic reminder/deletion (9 calls,
USD 0.004708780). Deadline-date correction verified offline. CR15 protects a fresh ready
summary's confirmation request in code and clarifies other reply instructions; six new
regressions pass (2,200 app tests, 97 playground tests). The owner deferred live verification
of CR15. Batch intake and existing-order changes remain deferred. Real channel integration remains open. See `conversation_routing_discussion.md`.

**Order history (CH1, 2026-11-16).** Retained confirmation-time business evidence is
implemented with an idempotent immutable store, legacy-incomplete marking and a local read
linked to submission evidence. Storage failure blocks handoff. Verified with 15 new cases,
2,215 application tests, 97 playground tests, lint/format and README examples. Owner-approved
retention applies after confirmed task close; draft cleanup stays in force. No new model calls or
production retention approval. CH2 now adds the read-only local synthetic browser viewer:
fixed merchant, confirmed-order selection, exact evidence and separate initial/reconciliation
outcomes, with explicit legacy gaps. No company/model calls or production authentication.
Verified: 16 new checks, 2,231 application and 97 playground tests, Ruff and 11 README
examples; desktop/mobile browser checks pass. Full lifecycle history remains incomplete.
See `order_change_history_discussion.md`.

**Offline acceptance checkpoint (CP1, 2026-11-16).** Two connected synthetic paths pass:
collect/correct, fresh-process restore, confirmation/closure/archive, queued background
submission and history-viewer HTTP; lost reply adds saved reconciliation to found. Eight fresh
processes, 98 named checks; no application change or new feature count. Fixed interpretations,
semantic review disabled by the collection-only profile, supplied unresolved geography and
recording messaging: this is not model-quality or production acceptance. Verification:
2,231 application tests, 102 playground/checkpoint tests, Ruff and 11 README examples pass.
Evidence: `../archive/2026-11-17-retired-test-tools/acceptance-checkpoint/checkpoint_2026-11-16.md` (retired 2026-11-17).

**Order loop (OL1, 2026-11-16).** The background result now reaches the merchant through
the front door with a fixed next step; replies during submission and after a created order
get fixed notices; an unknown result gets one promised follow-up from the saved lookup.
Verified offline (2,244 application tests, 104 playground/checkpoint tests). Lookup timing,
blocked-job recovery, real channel and existing-order changes remain open. See
`order_loop_discussion.md`.

**Message bursts (MB1, 2026-11-16).** Holding, grouping, stale-reply skipping and the
re-check before order confirmation and pickup requests are implemented and verified offline
(2,271 application tests). Open: the real-model check of multi-message order turns (probe
prepared, needs the owner's go-ahead), the re-check in coordination, real channel. See
`message_bursts_discussion.md`.

**Change chat: unchangeable details only when asked (2026-11-24).** App `ac60ff7` rewords one
line of `change_instructions.md`: a request outside the six details is not a change and gets a
short "cannot be changed here"; otherwise other details are not mentioned. Live: 6 of 6 with
the tested wording; a first rewording made a date request show the unchanged summary (0 of 3)
and was dropped. `experiments/price-two-amounts/results.md`.

**Two amounts in one price clause (PE2, 2026-11-24).** App `35928a3`: code no longer holds a
price clause with several amounts; the model decides and asks. Quote, currency and separator
checks kept. 8 live change chats, USD 0.0053: four "35 not 20" (Arabic, English, Arabizi)
changed to 35, three "30 or 35, not sure" got the model's question, a two-currency price
stayed held. See `core_order_intake_discussion.md` and `experiments/price-two-amounts/`.

**Price corrections (PE1, 2026-11-16).** A correction cited from a later merchant message
now supersedes earlier stated prices (owner revision of the 2026-10-31 rule). Verified
offline; a real-model recheck is open. See `core_order_intake_discussion.md`.

**Service architecture (SA1, 2026-11-16).** Owner decisions: build one real application
service first (FastAPI/uvicorn HTTP layer, one SQLite database); no LangGraph migration or
pilot; no LangChain; Docker to be discussed later; tracing when observability is reopened.
Plan and reasons: `service_architecture_plan.md`; part-by-part build plan:
`service_build_plan.md`. P1–P3 are implemented offline (2026-11-16): one service object,
one database, background worker and a start command for orders on the simulator. P4 (web
entry and saved local channel) and P5 (pickup with saved state) are implemented
(2026-11-17), and the staff-takeover core for a shared number (P10) is implemented
offline. P6 (the case coordinator inside the service, behaviour unchanged) is connected
and checked offline on one scripted case. P7 (operations view, G1–G2) is implemented
offline (2026-11-17). P8 (the service's own test chat, H1–H3) is implemented (2026-11-17);
the older playground was retired after P9 (H1, 2026-11-17). Real geography is now an off-by-default service
option (J1, 2026-11-17). P9: the offline connected run passes and every scenario (S1–S5) has passed once with real
models after fixes, and again after the parcel and review changes (2026-11-17); the old
playground, CP1 and the dependent review-context experiment are archived (H1). Plan and findings in
`service_build_plan.md`. S2 (2026-11-17, app `0e2ca8b`): single-container packaging
(`Dockerfile`, `docker-compose.yml`, `deploy/service.toml`, `deploy/Caddyfile.example`),
`/health` 503 on worker/timer failures, `serve --auto-init` and automatic missing usage-ledger
init, bind/logging/bridge-CIDR updates, and CI `container` job; checked offline locally (Docker
was not installed locally, so container build/smoke verification runs in CI). S2b (2026-11-18):
adds online `db-backup` (`sqlite3.Connection.backup()` across all existing configured SQLite
files), container-ready `deploy/*.toml` model configs persisting ledgers/logs in `/data`, early
schema-mismatch failure before model checks (keeping `db-upgrade` explicit), and CI container
`db-backup` check; `/operations` remains SSH-tunnel-only. S2c (2026-11-18, app `60db56a`):
adds versioned `manifest.json` on `db-backup`, offline `db-backup-verify`, safe `db-restore`
(paired with a `serve` OS lock file, `--confirm-stopped`, schema checks, recovery dir,
sidecar cleanup, and rollback), optional `WASEL_COMPANY_TOKEN` Compose forwarding + commented
`[service.company_connection]` in `deploy/service.toml` (simulator stays default), and the
VPS operations/recovery runbook with offline synthetic drills.

**Container CI (2026-11-19).** App `c8344fc` passed the complete container job,
including Compose validation, the packaged test suite, non-root runtime health,
HTTP checks, backup verification and restore after stop. Live VPS hosting is
still pending. [Actions run](https://github.com/haf330/WASEL/actions/runs/44617924157).

**Observability — deferred (owner, 2026-11-16).** Existing records, gaps and assessment
are saved in [the observability snapshot](observability_snapshot_2026-11-16.md). Return when
the system picture is clearer; no implementation scope, tool choice or priority is set.
**Tool direction (owner, 2026-11-19, revises SA1 S5's "try LangSmith"):** "ok langfuse it is, or
if you recommend any better framework i have no preference. don't start implementing yet".
Langfuse (MIT, self-hostable) for tracing and evaluation; WASEL's own operations page keeps the
controls. Hosting (owner, 2026-11-20): "ok free eu cloud for now" — Langfuse EU cloud, free Hobby
plan, invented data only; Core (about $29/month) at pilot once Talabetak agrees; self-host only if
required later. Not implemented. Open (owner raised): Grafana/Prometheus for system metrics and
alerts, and a dashboard section to track and act on active cases.
**Operations admin panel (2026-11-22):** Cream Ivory, Pine Velvet and Coral Rocket replace Route.
The overview charts saved closures and shows staff alerts and open cases. The shared sidebar groups
daily work, evaluation and administration. Open cases sits under Overview. Staff queues and
the other System sections sit under System. See [the design decisions](design_refresh_plan_2026-11-22.md).

**Operations dashboard direction (owner, 2026-11-20):** case list (order, kind, stage, waiting on
whom and since when, next check, flags, cost; filters, "needs a person first"), a case page
(timeline of messages, company steps, agent decisions and reports, link to the Langfuse trace),
and logged actions: take over / hand back, send as staff, check now, re-send the report, record
the manager's decision for them, change the next check, close with a reason or clear a flag
(owner: "yes that is right"). Sign-in needed before it leaves the server. Style, for later: "the
entire interface to be a bit gamified and animated like the system is alive and enjoyable to
use". Owner liked the proposed touches (cases moving through stages, a pulse while the agent
works, counters ticking, a small celebration on close, a daily streak of cases handled without a
person) and added: "moving parts inside and around", and cases shown either as rows (easier
access) or as larger cards (more information, more aesthetic), switchable. Kept rule (proposed):
animation never hides a problem; anything red or needing a person stays obvious and still.
Grafana Cloud free plan proposed for system metrics and alerts (not decided). Not
implemented.
Research on what more could be done: `evaluation_dashboard_deployment_research_2026-11-20.md`.
**Added to the agreed plan (owner, 2026-11-20: "Add my top picks"), not implemented:**
evaluation — pass only if every try passes (pass^k beside the average); grade the case's end
state; a failure list built from the R150–R194 reviews before writing graders; the grading model
calibrated against the owner's ratings (chance-corrected agreement, different model family from
Luna); an attack and pressure test set. Monitoring — service-level targets with alerts on fast
budget use. Dashboard — a "needs you" queue kept apart from the live activity feed; a short
handover summary when staff take over. Deployment — continuous SQLite backup (Litestream) with
restore drills. Other proposals in the note stay proposals.
**Scorecard choices (owner, 2026-11-20):** coordination agent first; start with the 23 existing
story sheets, kept easy to swap for real ones ("i am trying to get more real ones"); Claude drafts
each story's expected ending and the owner approves before scoring; a quick set (about 8 stories,
1 try, up to USD 0.25) may run before each prompt change without asking ("as you wish"), full runs
only on the owner's word; a story passes only if it ends correctly and breaks no rule on every try,
wording shown but not gating until the judge is calibrated; a Claude model (Sonnet, via
OpenRouter, after a price and terms check) grades wording; the owner rates about 30 messages to
calibrate it; model-played people with later-step facts added to sheets; Langfuse keys later
("i'll do that at the right time"). Owner added: measure the model's consistency.
Design, past failure list and expected endings for approval: `scorecard_design_2026-11-20.md`.
Owner, 2026-11-20: evaluation and the dashboard are planned together ("these two are
interconnected"); joint draft: `evaluation_and_dashboard_plan_2026-11-20.md`.
Owner, 2026-11-21: the scorecard moves from the workspace into the app ("Move it into the app"),
so the dashboard reads test results from the app; plan first ("Plan all steps first"):
`scorecard_in_app_plan_2026-11-21.md`; choices C1–C5 approved as recommended ("Approve all
five", 2026-11-21).

**Company questions:** `questions_for_talabetak.md` now leads with six coordination
handover topics and links `talabetak-coordination-package/`: requested APIs/events,
payload examples, operations forms and joint checks. The broader 25-question bank and
T001–T009 remain for later rounds. Owner excluded the AI-provider question from the
first request. This is external preparation only; runtime priority, product scope and
integration completion status are unchanged.

**Progress dashboard.** The browser-ready planning progress map is
`latest/implementation_progress.html`, outside the application repository. Its editable inline
source is `latest/implementation-progress-source.html`; regenerate the browser page with the
visualization renderer after source edits so it retains its standalone theme and utilities.
White means planned; green means implemented and checked. Set an item's `done` flag only when
its described scope is complete. Synthetic, live-checked versions of a workflow are separate
green items; the matching Future workflow items stay white until real integration. The current
count is 74 of 115 tracked items. Item counts are not estimates of effort or production
readiness.

## Completed increment: order draft model

- Implemented: immutable complete intake snapshot, generated draft UUID, explicit merchant/staff provenance, source channel/references, customer/address fields, exact order price, USD/LBP resolution, positive parcel count, optional parcel/preferences, and UTC timestamps.
- Implemented: portable phone metadata validation with country context, canonical E.164 storage, 00-prefix normalization, and unknown-field rejection. Company-specific output formatting remains an adapter responsibility.
- Verified on Python 3.13.5: 50 tests pass; Ruff lint and formatting pass; locked offline dependency sync succeeds.
- Local workspace note: macOS marked generated `.venv` path files `_editable_impl_wasel.pth` and `_virtualenv.pth` as hidden. Python 3.13 skipped them. Clearing the flags restored imports briefly, but the flags returned. Verification now uses `UV_PROJECT_ENVIRONMENT=/tmp/wasel-order-model-venv` outside iCloud. The README documents how to select an external environment; the README example also runs successfully.
- Verification scope: unit tests for valid/invalid inputs, multiple field errors, currency resolution, precise prices, phone portability, JSON round trips, multiple parcels, timestamp consistency, and separation from later submission/receipt state. See the application README for runnable commands.
- Not included: persistence or incomplete-input storage, confirmation/authorization enforcement, edit history, geography, batches, API/LLM/WhatsApp calls, or company order creation. Authentication must supply trusted entry context; model validation does not authenticate it.
- The next increment was `GeoResolution`, completed below. The omissions above describe the order-model increment's scope, not the subsequent result contract.

## STAGE 0: Foundation, canonical contracts and synthetic local environment

Accepted revised scope: all 100 answers in `stage_0_completion_discussion.md`. This is a verified local foundation, not a live delivery system. The older proposed SQLAlchemy/YAML/FastAPI/Talabetak connector and 72-hour policy setup are superseded for this stage.

| Deliverable | Current result |
| --- | --- |
| Canonical order/geography/case and company operations | Existing schemas remain; complete batch/single, ExceptionCase, status/custody, policy and messaging contracts added and checked. |
| SQLite memory | Scoped latest cases with atomic revisions; exact synthetic operation messages/replies/file refs; dedupe receipt IDs; append-only metadata audit and original request/attempt journals; related writes atomic. |
| Database/admin commands | Explicit init/upgrade/config-check/history-delete/journal-inspect; no silent empty database or schema upgrade; no individual-order deletion command. |
| Deployment settings | Strict immutable TOML, separate fixture/mapping files, defaults with provenance, supplied status mappings/recipients, explicit connection mode and local limits. Real-data saving disabled. |
| Synthetic company | Separate persistent account/validation/creation/lookup modules, current fake permissions, protected/unprotected duplicate profiles, selected failures, delayed lookup, forward clock and isolated reset/new number namespace. |
| Local HTTP/client | Loopback-only, explicit simulation envelope, typed matching results, safe error codes, no hidden creation/lookup retry; recording messaging adapter sends nothing externally. |
| Verification/package | 710 tests, eleven README examples, lint/format, clean locked install, sdist/wheel build and installed-wheel checks pass locally. |
| GitHub checks | Published workflow for Python 3.12/3.13 pushes/PRs; both jobs passed all checks in [run 40409657037](https://github.com/haf330/WASEL/actions/runs/40409657037) at `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f`. |

Stage 0 completion evidence: published application `f800d39`, successful remote checks, and this paired workspace handoff/dashboard. Verify both remote refs and clean statuses at publication; read the actual workspace SHA from Git. Scope excludes real adapters/authentication, LLM reasoning, intake/menus/confirmation execution, uploaded contents/spreadsheet parsing, dispatch/retry/recovery orchestration, pickup, exception persistence/handling and production hosting. T001 and all real-data retention durations remain open; simulator data establishes no company fact.

## STAGE 1: The Geo-Disambiguation & Address Reasoning Engine
**Goal:** Interpret address text internally, derive locality and routing information where possible, and flag unresolved geography for operations during route splitting.

Scope agreed — 2026-10-27. See `core_order_intake_discussion.md`, “Consolidated agreed Stage 1 scope”, for accepted behavior, ownership, limits, exclusions and checkable completion criteria. Product implementation and paid calls remain on hold; no Stage 1 item is complete.

Implement the existing shared resolution contract with OpenRouter (explicit ZDR model/provider, no automatic fallback), one Google evidence connector, configurable budgets, local one-request/evaluation commands and separate safe diagnostics/reports. Support verified destination-coordinate links and officially supported unique-place Google Maps URLs. Preserve inputs/partial information, hard country scope, company assignment authority and nonblocking uncertainty/failure. Keep future caching possible without cross-evaluation reuse or a dormant cache.

Accepted configurable defaults: 60 seconds total; 30 seconds LLM / 10 seconds evidence per attempt, capped by remaining time; six total model attempts including one output correction and one shared temporary LLM retry; four logical evidence lookups with five findings each and one temporary retry each; four HTTP request starts per evidence attempt including redirects/follow-ups. All limits are ceilings to measure and tune, not verified latency guarantees.

Screen up to three explicit model/provider combinations, then run the selected endpoint on a separate held-out minimum 30 reference cases, three fresh runs per reasoning case. Require zero observed critical errors, at least 90% correct resolutions on resolvable-case runs and expected ambiguity/failure outcomes; report exact counts and metrics for quality, consistency, timing, reliability, evidence, usage/cache usage and cost. Initial combined live-evaluation usage budget is US$10. Missing required evidence, credentials, budget or a supported capability leaves the corresponding scope incomplete. Google endpoint/use/settings verification and company T002/T006/T001 gaps remain explicit.

The existing Stage 0 contracts are complete; the deliverables below are future execution. Local command names, exact internal files and endpoint/model selection through the agreed verification/screening are implementation tasks, not new approval questions.

### Deliverables:
1. Preserve original and clarified address text and any supplied map link. Derive locality internally; do not require separate street, building, floor, landmark, or instructions fields. No coordinate fields in the order model.
2. Implement a resolver behind the implemented `GeographicResolutionPort` contract that consumes the order's address inputs, explicit country context, and relevant company geographic data, returning `GeoResolution`. The Stage 0 request/result interface is implemented; the evidence-provider request/results/interface are also implemented; accepted execution scope is consolidated above and remains unimplemented. Reason over address text and company area definitions together; do not assume geographic wording matches company entries exactly. Detect broad regions, conflicting landmarks, chains with multiple branches, duplicate locality names, and insufficient detail. Geographic examples are test scenarios to verify, not established facts. Test LLM-powered behavior with real calls when implementing this stage.
3. Geographic uncertainty alone produces a routing-review flag and is nonblocking. Owner clarification on 2026-10-28 requires intake to question a too-broad or ambiguous intended destination before silent progression; the owner subsequently accepted progression with unresolved-address review when the merchant explicitly cannot provide more useful detail, with the insufficiency communicated. Missing internal routing alone does not require a merchant question. Internal localization is hidden from the user. Do not silently replace the intended destination; distinguish internal route classification from a substantive address correction shown in the final summary.
4. Derive locality, branch, and route when supported by evidence and company mapping; derive zone optionally. All three are required for a resolved result, not for submission. Branch/route mapping and company output requirements belong to deployment configuration and the adapter; reusable reasoning and mapping validation apply those inputs. Internal routing does not require a user approval step. Confirm API compatibility through T002 and mapping/operations details through T006.

---

## STAGE 2: Unified Order Intake & Validation Agent (WhatsApp + Portal/Data Entry)
**Goal:** Enable merchants on WhatsApp (and Data Entry staff on the portal/internal chat for "No" workflow parcels) to enter orders, resolve validation/geo issues on the spot, confirm the final summary, and submit orders with available routing context and any unresolved-routing flags.

Implemented subset: `wasel_core.checking.OrderChecker.check_order` executes the complete-order shared checking operation described above. Its integration tests use existing ports/HTTP (the standalone demo command was removed on 2026-11-20). The separate structured review/confirmation slice above is implemented; the proposed graph, channel endpoint, collection/free-text correction and submission below remain incomplete. Stage 1 resolver/provider work remains owned by its separate reservation.

### Deliverables:
1. **Intake & Validation Graph (`src/wasel_core/agents/intake_geo_graph.py`):**
   - Provide explicit single-order and batch-order paths. Handle at most 10 orders for one merchant, without a batch entity or ID. Support text across messages and spreadsheet/CSV input, explicit end-of-input, individual edits/removals, per-order issues, all-ready or selected-order confirmation, and partial submission. Preserve successful submissions and reconcile uncertain results before retrying; flag likely duplicates.
   - **Node 1 (`parse_input`):** For WhatsApp, enter through the selected menu operation, collect text messages into the active context, and obtain explicit natural-language completion before checks. Answers to requested missing/invalid details continue checking without another completion signal. Spreadsheet/CSV intake is in scope; voice and order photos are excluded from the first usable intake version. Structured portal/data-entry input enters shared checking through its own channel integration.
   - **Node 2 (`run_checks`):**
     - Apply verified company order-entry rules to WhatsApp intake alongside WASEL checks. Talabetak's website checks are reported by the user; exact rules, backend enforcement, and any validation-only endpoint remain to verify under T002. Reuse company validation where supported; implement local company-specific checks through policy/adapters, outside the core. Passing local checks does not guarantee acceptance by the company API.
     - Apply tentative Lebanese/international phone rules pending T002. Primary phone must be valid even if an alternative is present; do not verify with the customer. Never infer an unknown international country code without evidence.
     - Validate an explicitly entered nonnegative order price excluding delivery charge; zero is allowed. Support USD/LBP initially. Preserve exact decimal precision. For nonzero values, show explicit or known default currency in confirmation and ask if neither exists. Add delivery charge automatically at receipt printing; verify calculation/rounding and API integration under T004.
     - Calls Stage 1's `analyze_and_resolve_address` tool.
   - **Node 3 (`challenge_user_hitl`):** If a required field is missing or invalid, WASEL sends a concise, friendly question back to the user (Merchant on WhatsApp or Data Entry clerk) and **pauses graph execution** waiting for their reply.
   - **Node 4 (`request_final_confirmation`):** Once submission-blocking checks pass (geographic uncertainty is nonblocking), WASEL sends an ordinary readable WhatsApp message containing the full order summary, including supplied parcel/preferences and:
     - Customer Name & Phone
     - Address text with substantive LLM corrections visible; internal routing does not require user confirmation
     - Order Price (excluding delivery charge) & resolved currency; do not present a guessed final receipt total
     - A clear request to confirm or correct the summary. Clear natural-language confirmation is accepted; no exact keyword is required. A reply that also requests a correction returns to checking and a new full summary.
   - Record confirmation actor/time/revision and require new confirmation after edits. Staff confirm staff-entered orders using their own credentials. Only the owning merchant confirms merchant-entered orders. T005 verifies the external role-enforcement contract.
   - Confirmed normal flow: details -> checks -> full order summary -> confirmation -> automatic submission. Requested updates repeat checks, full updated summary, confirmation, and submission of the update, subject to the amendment contract under T003. There is no additional merchant submission step. Company-side validation errors return to the correction flow; substantive corrections require a new summary and confirmation.
   - Accepted recovery contract: retry temporary API failures safely without reconfirming unchanged details; do not repeat an explicitly rejected input unchanged. Query company records when creation outcome is uncertain, establish whether this specific order exists before a potentially duplicate create, and report the established result. Required adapter lookup/correlation and safe retry behavior remain unverified under T007; unavailable/inconclusive lookup handling is still open. No direct company database connection is assumed.
   - Accepted new-instruction handling during submission: resolve creation outcome before processing the instruction as a separate operation; explicitly tell the merchant which operation will be processed. If creation succeeds, a requested change uses the existing-order update flow with checks, full updated summary, and confirmation. Do not silently alter the in-flight request or assume creation succeeded. Persistent queue storage remains undecided.
   - **Node 5 (`commit_order`):** Upon confirmation by the authorized merchant or data-entry staff member for that entry mode, calls the implemented `CompanyOrderCreationPort.create_order(request)` contract through a future adapter, records the submission outcome on the existing `OrderCaseFile` (retaining unresolved-routing context for operations), and returns the company order number on acceptance. The case begins with a complete draft before this step. Persistence and submission workflows remain future work.
2. **REST Endpoint for Portal / Data Entry (`POST /api/v1/orders/validate`):**
   - Exposes shared WASEL checks and geographic processing for company website/data-entry orders. The company website already performs company checks; WASEL does not repeat the company-validation operation on that path. WhatsApp additionally requires company checks through the integration. Exact website/backend coverage remains unverified under T002.
   - Intended website flow: return the checked details, available geographic result/review context, and WASEL reference; the company owns website confirmation/creation and reports the official creation outcome/reference, or provides supported lookup for linkage. Actual endpoints, evidence, and callback/lookup capabilities remain unverified. Website cases do not invent WASEL submission history.

---

## STAGE 3: The WhatsApp Pickup Coordinator Agent
**Goal:** Handle merchant pickup requests on WhatsApp by leveraging WASEL's shared memory of already-entered orders and coordinating with the Branch or CS.

### Deliverables:
1. **Pickup Coordination Graph (`src/wasel_core/agents/pickup_graph.py`):**
   - **Node 1 (`detect_pickup_intent`):** Triggered when a merchant messages the WhatsApp channel asking for a pickup.
   - **Node 2 (`check_case_memory`):** Queries WASEL's `OrderCaseFile` database for all orders confirmed by this merchant today (plus checks `LogisticsSystemPort` for any portal-entered orders).
   - **Node 3 (`confirm_pickup_details`):** Replies to the merchant: *"We see [N] confirmed orders ready for pickup at [Merchant Address]. Are there any additional packages, and are they ready for collection now?"*
   - **Node 4 (`dispatch_to_coordinator`):** Sends a structured Pickup Request notification to the configured target recipient in `talabetak/config.yaml` (configurable per branch to route to either the **Branch Manager** or **Customer Service**) and replies to the merchant with confirmation.

---

## STAGE 4: The Rejected-Cancellation & Delay Mediator Agent
*Partly superseded 2026-11-02: triggers, interview order and the graph below are replaced by `stage4_coordination_discussion.md` (M1–M21).*

**Goal:** Coordinate between the Merchant and the `last_holder` whenever a merchant **rejects** a cancellation request (or when an order stalls in `Delay` / breaches the 72-hour SLA), gather facts from both sides, synthesize a solution, and deliver an actionable report to the Branch Manager.

### Deliverables:
1. **Exception & Rejected-Cancel Graph (`src/wasel_core/agents/exception_mediator_graph.py`):**
   - **Triggers:**
     - Webhook A: Driver marked order for cancellation -> Talabetak's WhatsApp arm notified merchant -> **Merchant REJECTED the cancellation with a reason**.
     - Webhook B / Cron: Order is in `Delay` status or breaches the 72-hour lateness / 72-hour inactivity rule.
   - **Node 1 (`load_case_and_custody`):**
     - Future memory support loads the `OrderCaseFile`, preserved address/landmark context, available geographic conclusions/evidence, and separately retained conversation history. A stored geographic result is not itself proof of a verified destination.
     - Calls `LogisticsSystemPort.get_last_holder(order_id)` to identify who currently holds the physical parcel (`DELIVERY_DRIVER` still on route vs. `BRANCH_SHELF` if the driver already returned it to the branch).
   - **Node 2 (`interview_merchant`):**
     - Inspects the merchant's rejection reason. If the reason lacks actionable delivery details (e.g., merchant just wrote *"Customer still wants it"*), WASEL asks the merchant on WhatsApp: *"To make sure the next attempt succeeds, did the customer give a specific time window, an alternate phone number, or extra building directions?"*
   - **Node 3 (`interview_last_holder`):**
     - Contacts the driver who attempted the delivery (or the current `last_holder` at the branch) with the discrepancy: *"Merchant rejected the cancellation on Order #[ID] stating: '[Merchant Reason]'. Please confirm: (1) What prevented delivery at the door/phone? (2) Has the physical parcel been handed back to the branch shelf yet?"*
   - **Node 4 (`synthesize_solution_and_report`):**
     - Combines the original address context and available geographic conclusions/evidence, the driver's statement, the merchant's statement, and the current physical custody (`last_holder`) into a structured **Branch Manager Decision Report**:
       - **Order & Route ID**
       - **Current Physical Custody (`last_holder`)**
       - **Conflict Summary** (Driver's claim vs. Merchant's claim)
       - **Verified Fix / New Instructions** (e.g., new phone number, tomorrow's time window, clarified landmark)
       - **WASEL Recommended Action** (e.g., *"Retain at branch and re-dispatch on tomorrow's Route B"* or *"Escalate to CS"*)
     - Sends the report to the Branch Manager (via API/WhatsApp) for final decision.

Application [CI run 40766197643](https://github.com/haf330/WASEL/actions/runs/40766197643) passed for exact `31ac53f5bf5d4b8834d0831021422acd1c654bea`. It is the existing offline CI workflow, not a live geographic campaign. Fresh preview/config/empty-session HTTP assertions and browser-script syntax pass on 8769 without a paid call or owner-session reset. Dashboard export matches its renderer; inventory remains 27/59. These are structural checks, not a new visual or screen-reader QA claim.
