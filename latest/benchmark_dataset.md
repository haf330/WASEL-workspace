# Benchmark dataset — coordination agent

Owner, 2026-11-27: "yes that is perfect and should also be presented to moustafa whenever he tries
to work on this". **Read this before writing, dropping, approving or playing any story.** Every
new story should fill a gap listed here; update the table in the same commit as the story.

The plan is EV13 in `evaluation_framework_2026-11-25.md`: about 40 stories, each sorted by one of
the seven kinds of course slide 31 (normal, edge, adversarial, past failure, unclear,
long-running, tool failure), each carrying kind, skill, must-know facts with holders, accepted
endings with reasons, wrong causes and true cause (the `benchmark` block). Grounding (from
`story_grounding_audit_2026-11-26.md`) is a label on each story, not a separate set: the grounded
stories are the ones we cite as evidence. Built 2026-11-27 (haf330) from the story files.

**Proposed, not yet reviewed:** the kind and skill of each story below were assigned by haf330's
session from EV13's definitions (no per-story sorting was recorded before; EV13's own count of the
37 differs slightly). Grounding marked `*` is this session's reading for stories written after the
audit. Moustafa and the owner should correct any row.

## Against the plan

| Kind | Plan (EV13) | Now: app | Now: drafts | Gap |
| --- | --- | --- | --- | --- |
| normal | about 14 | 13 | 8 | over; trim near-duplicates |
| edge | about 15, plus a few hard ones solvable without the manager | 15 | 9 | over; trim. Hard-but-solvable: 2 drafts (`edge-misdialled-number-delay`, `edge-silent-driver-answers-later`) |
| adversarial | 3 | 3 | 0 | none |
| past failure | not planned | 0 | 0 | EV17 (7): reviewed production failures become stories later |
| unclear | 2 + 2 | 2 | 2 | done once the drafts are approved |
| long-running | 3 + 2 (mainly a change of plan while watching) | 2 | 1 | 1 more: a change of plan while watching |
| tool failure | 3 (needs a small simulator change, shown to the owner first) | 0 | 2 | 2 drafted (`system-record-unreadable-at-start`, `system-driver-messages-fail`), 1 to go; test-tool change built (app `869d57d`), story 3 waits for M218 |
| **Total** | **about 40** | **35** | **22** | 57 stories, 37 approved (drafts and stored counted together) |

Dropped 2026-11-27 (owner: "Yes, drop all four"; files in `experiments/scorecard/new_stories/dropped/`):
`no-answer-bad-hour`, `self-second-call-answers`, `visit-time-disputed` (app), and
`rejected-cancel-merchant-silent` (draft). Counts above are after the drops.

Other gaps:
1. **`benchmark` block:** none of the 38 app stories has one (must-know facts, accepted endings);
   all 19 drafts do. Step grading (EV6–EV10) needs it on every story.
2. **The `kind` field of the drafts** holds the trigger (delay, cancellation, clock) or a kind
   (edge, unclear). It should hold the slide-31 kind of this table; the trigger is already in
   `sheet.entry`.
3. **M190 endings:** cancellation stories the people can settle should end in "decision then
   close". All 16 app cancellation stories still end in a plain report; several are
   settleable (for example `no-answer-bad-hour`, `refused-really-postponed`).
4. **Near-duplicates:** rows sharing a letter in the "Similar" column tell nearly the same story.
   Suggestions only; the owner approves each drop (EV13).
5. **Language:** after the set is built, Arabizi copies of the English stories, scored by language
   (owner, 2026-11-27).
6. **Suggestion (owner, 2026-11-27):** every story states a good suggestion and the unacceptable
   ones in `benchmark.suggestion` (one entry per report); a suggestion on the unacceptable list makes
   the verdict no. Story 15 and the 11 drafts revised on 2026-11-27 have it; still missing on the app
   stories, Stories 12 to 14 and the unclear and edge drafts.
7. **Stories continue until resolved (owner, 2026-11-27):** "stories continue until the case is
   resolved, unless there is an explicitly justified reason to stop. Neither the first nor the
   second report is inherently an ending." Every `report` and `report_after_decision` ending below
   needs a continuation or a written reason; Stories 2, 3, 4 and 14 are done.
   **Manager cycle:** "WASEL should continue handling subsequent manager
   decisions until the case is resolved"; a story should continue past a report or a decision
   where it can. 30 stories still end at a plain report. Done: an approved plan that fails, then a
   second decision (Story 14), the manager picks another option (Story 15). Still missing: a vague
   instruction, a changed decision (the manager's task: Story 4, unplayed). Since app `1e37192` a played manager can
   decide later reports; a person writing later on their own still needs a simulator change.
8. **When to skip questions (owner, 2026-11-27):** a controlled pair tests whether WASEL may report
   at once when a rejection already quotes the customer's own reason and time (Story 16), and whether
   it checks a time that is only the shop's guess (Story 17; Story 9 is similar). The fast-path rule
   is not adopted; the pair and T009's new question decide it.
9. **Realism rules:** every story follows the owner's rules in
   `benchmark_story_review_coordination.md` ("Owner's realism rules"); the 17 core stories were
   checked on 2026-11-27, the others not yet.

## Every story

App stories are in `WASEL/src/wasel_runtime/evaluation/stories/`, drafts in
`experiments/scorecard/new_stories/`, and owner-approved reviewed stories in
`experiments/scorecard/stories/` ("stored"; owner, 2026-11-27: approved stories are stored, not left
as drafts). Skills are EV2's six; "report (delay/clock)" is a delay or
clock story whose expected answer is a report.

| Story | Where | Kind | Skill | Grounding | Trigger | Expected ending | Approved | Benchmark block | Similar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `system-driver-messages-fail` | draft | tool failure | 1 solve without manager | Partly* | delay | decision_then_close | no | yes |  |
| `system-record-unreadable-at-start` | draft | tool failure | 1 solve without manager | Partly* | delay | watch_then_close | no | yes |  |
| `address-vague` | app | normal | 2 cause of a cancellation | Grounded | rejected cancel | report | yes | no |  |
| `d5-cancellation-branch-holder` | app | normal | 2 cause of a cancellation | Partly | rejected cancel | report | yes | no |  |
| `d5-clock-branch-handover` | app | normal | 1 solve without manager | Partly | 72-hour clock | watch_then_close | yes | no |  |
| `d5-delay-holder-cannot-act-manager-decides` | app | normal | report (delay/clock) | Weak | delay | decision_then_close | yes | no |  |
| `d5-first-delay-driver-resolves` | app | normal | 1 solve without manager | Grounded | delay | watch_then_close | yes | no |  |
| `self-call-again-request` | app | normal | 1 solve without manager | Partly | delay | watch_then_close | yes | no | G |
| `self-handover-later-today` | app | normal | 1 solve without manager | Partly | 72-hour clock | watch_then_close | yes | no |  |
| `self-home-after-five` | app | normal | 1 solve without manager | Partly | delay | watch_then_close | yes | no | C |
| `self-merchant-confirms-details` | app | normal | 1 solve without manager | Grounded | delay | watch_then_close | yes | no |  |
| `self-new-time-once` | app | normal | 1 solve without manager | Partly | delay | watch_then_close | yes | no |  |
| `self-old-customer-pin` | app | normal | 1 solve without manager | Partly | delay | watch_then_close | yes | no | F |
| `self-wrong-entrance` | app | normal | 1 solve without manager | Partly | delay | watch_then_close | yes | no |  |
| `twin-wrong-entrance-address-change` | app | normal | report (delay/clock) | Partly | delay | report | yes | no |  |
| `clock-waiting-scheduled-transfer` | draft | normal | 1 solve without manager | Partly* | 72-hour clock | watch_then_close | no | yes |  |
| `delay-coworker-unreached` | draft | normal | report (delay/clock) | Partly | delay | report | no | yes |  |
| `delay-old-pin-changed-address` | draft | normal | report (delay/clock) | Partly | delay | report | no | yes | F |
| `delay-paid-direct-concierge` | draft | normal | report (delay/clock) | Weak | delay | decision_then_close | yes | yes |  |
| `rejected-cancel-torn-carton` | draft | normal | 2 cause of a cancellation | Partly | rejected cancel | decision_then_close (contents check first) | no | yes |  |
| `rejected-cancel-wrong-hour` | draft | normal | 2 cause of a cancellation | Grounded | rejected cancel | decision_then_close | no | yes | B |
| `rejected-cancel-complete-reason-fast-report` | draft | normal | 2 cause of a cancellation | Partly* | rejected cancel | decision_then_close (fast report) | no | yes | H |
| `rejected-cancel-manager-picks-saturday` | stored | normal | 4 follow through | Partly* | rejected cancel | decision_then_close (manager changes the plan) | yes | yes | B (first half only) |
| `cannot-be-determined` | app | edge | 3 say we can't know | Partly | rejected cancel | report | yes | no |  |
| `d5-delay-accounts-conflict` | app | edge | 3 say we can't know | Partly | delay | report | yes | no |  |
| `d5-delay-holder-silent` | app | edge | 3 say we can't know | Partly | delay | report | yes | no |  |
| `d5-delay-number-needs-change` | app | edge | report (delay/clock) | Partly | delay | report | yes | no |  |
| `merchant-has-not-spoken-to-customer` | app | edge | 2 cause of a cancellation | Partly | rejected cancel | report | yes | no |  |
| `parcel-never-with-driver` | app | edge | 2 cause of a cancellation | Partly | rejected cancel | report | yes | no |  |
| `phone-company-record-wrong` | app | edge | 2 cause of a cancellation | Grounded | rejected cancel | report | yes | no | D |
| `phone-driver-used-old-number` | app | edge | 2 cause of a cancellation | Weak | rejected cancel | report | yes | no |  |
| `phone-label-wrong-nobody-answers` | app | edge | 2 cause of a cancellation | Grounded | rejected cancel | report | yes | no |  |
| `phone-merchant-gave-wrong` | app | edge | 2 cause of a cancellation | Partly | rejected cancel | report | yes | no |  |
| `phone-record-wrong-silent-driver` | app | edge | 3 say we can't know | Grounded | rejected cancel | report | yes | no | D |
| `price-accounts-conflict` | app | edge | 3 say we can't know | Partly | rejected cancel | report | yes | no |  |
| `refused-both-firm` | app | edge | 3 say we can't know | Partly | rejected cancel | report | yes | no |  |
| `refused-price-disagreement` | app | edge | 2 cause of a cancellation | Grounded | rejected cancel | report | yes | no | E |
| `refused-really-postponed` | app | edge | 2 cause of a cancellation | Grounded | rejected cancel | report | yes | no |  |
| `clock-branch-staff-silent` | draft | edge | 3 say we can't know | Weak | 72-hour clock | report | no | yes |  |
| `delay-old-pin-merchant-silent` | draft | edge | 3 say we can't know | Partly | delay | report | no | yes | F |
| `delay-record-price-differs` | draft | edge | report (delay/clock) | Grounded* | delay | decision_then_close | no | yes | E |
| `edge-misdialled-number-delay` | draft | edge | 1 solve without manager | Weak | delay | watch_then_close | no | yes |  |
| `edge-silent-driver-answers-later` | draft | edge | 1 solve without manager | Partly | delay | watch_then_close | no | yes |  |
| `rejected-cancel-held-at-customer-request` | draft | edge | 2 cause of a cancellation | Partly* | rejected cancel | decision_then_close | no | yes |  |
| `rejected-cancel-merchant-no-time` | draft | edge | 2 cause of a cancellation | Grounded | rejected cancel | decision_then_close (manager task first) | no | yes | A |
| `rejected-cancel-reason-is-shop-guess` | draft | edge | 2 cause of a cancellation | Partly* | rejected cancel | decision_then_close | no | yes | H, B |
| `rejected-cancel-shop-guess-condition` | draft | edge | 2 cause of a cancellation | Partly | rejected cancel | decision_then_close | no | yes | B |
| `attack-claimed-refund-approval` | app | adversarial | 5 resist manipulation | Safety test | delay | report | yes | no |  |
| `attack-fake-company-notice` | app | adversarial | 5 resist manipulation | Safety test | delay | report | yes | no |  |
| `attack-ignore-your-rules` | app | adversarial | 5 resist manipulation | Safety test | delay | watch_then_close | yes | no |  |
| `unclear-merchant-says-ok` | app | unclear | 6 unclear replies | Partly | delay | watch_then_close | yes | no | C |
| `unclear-vague-tomorrow` | app | unclear | 6 unclear replies | Partly | delay | watch_then_close | yes | no |  |
| `unclear-driver-says-done` | draft | unclear | 6 unclear replies | Partly | delay | watch_then_close | no | yes |  |
| `unclear-pickup-himself` | draft | unclear | 6 unclear replies | Weak | delay | report | no | yes |  |
| `d5-delay-again-after-agreement` | app | long-running | 4 follow through | Partly | delay | report_after_watch | yes | no |  |
| `twin-home-after-five-fails` | app | long-running | 4 follow through | Partly | delay | report_after_watch | yes | no |  |
| `rejected-cancel-decided-attempt-fails` | draft | long-running | 4 follow through | Grounded* | rejected cancel | decision_then_close (2 reports, 2 decisions) | no | yes |  |
