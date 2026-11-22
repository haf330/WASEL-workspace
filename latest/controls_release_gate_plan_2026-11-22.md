# Controls and the release gate — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all six"): choices R1–R6 as recommended.

Owner, 2026-11-22: "Yes, plan it" (the next part of the monitoring dashboard, after Insights and
monitoring). From `evaluation_and_dashboard_plan_2026-11-20.md` §4–§6 and
`c9_course_alignment_2026-11-20.md` gap 10.

**Already accepted** (owner, 2026-11-20, choice 3): a new version goes live only if the quick set
passes; the owner can override with a written reason. This plan makes that concrete; it does not
reopen it.

## What it is for

- **Controls:** staff can turn parts of the agent on or off from the operations page, with every
  change recorded, instead of editing files and restarting.
- **Release gate:** a changed prompt, model or setting reaches real people only after the quick
  test set says it is no worse than the version running now.
- **Rollback:** if a released version goes wrong, the page says so and going back is one command.

## What exists today

- Settings are fixed files read at start. The only on/off control on the page is geography
  (TM3); staff can also pause the agent for one person.
- **Two different version stamps.** Traces carry the app version, the deployed commit and a
  fingerprint of the service settings. Scorecard runs carry the commit, the agent's prompt version
  and the models. Neither covers everything (traces miss the model files and prompts; runs miss
  the settings), so today nothing can say "this test run was of the version now live".
- Scorecard runs are saved with their results (schema 30) and shown under Test results.
- No hosting yet; the service is built as a Docker image. No sign-in: actions are recorded with
  a typed name, so who released what is a record, not a check.

## One version identity (R1)

**Recommended:** one fingerprint, worked out the same way by the service and the scorecard, from:
the app commit, every prompt's version, the model settings files' contents, and the service
settings. Traces, cases, scorecard runs and releases all carry it. A change to any of them is a
new version. *Alternative:* keep the two stamps and compare commits only (misses prompt and
setting changes, which are most changes).

## Which controls, and what counts as a version change (R2)

**Recommended rule:** a control that **turns something off or narrows who it serves** is a
switch on the page and applies at once; anything that **changes how the agent behaves** (prompt,
model, wording, timings, limits) is a new version and goes through the gate.

Switches proposed, each recorded with name, time and reason, the latest one deciding (like the
geography switch today):

| Switch | Off means |
| --- | --- |
| **Coordination agent** (master switch) | No new cases are opened and no agent messages are sent; open cases go to "needs you" |
| **Per merchant** | The agent handles only the merchants switched on; others go to staff |
| **Geography** (exists) | Orders go on without area or route |
| **Alerts** (moves from the settings file) | Grafana alerts stay quiet (the service is not really hosted) |

*Alternative:* also allow behaviour settings (working hours, question limits) as switches, each
change starting a quick-set run. Costs a paid run per change and mixes "who decided" with "what
was tested".

## The release gate (R3)

A **release** is a record: the candidate fingerprint, the scorecard run that tested it, the
verdict, who released it, when, and the version it replaced.

**Pass rule, recommended: "no worse than live, and no rule broken".**
- Every story that passed for the live version also passes for the candidate.
- No message rule broken in any story (internal ids, system labels, contacting the customer…).
- A story that newly fails is played twice more; it counts as failed only if it fails 2 of 3
  (models vary; one bad try should not block a release).

*Alternative:* every story must pass. Today's quick set is 8 of 9 on the live agent, with known
agent problems waiting for the redesign, so this would block every release until then.

**Override:** "Release anyway" needs a written reason, kept on the release record and shown on
the page.

**Cost:** about USD 0.07 a candidate (9 stories, one try), up to about USD 0.10 with re-plays.
Each run needs the owner's go-ahead, as now.

## Where the gate is enforced (R4)

**Recommended:** the service checks its own fingerprint at start.
- With `service.release_gate = true` (for the hosted service): a version with no release record
  starts with the coordination agent switched **off** and a red banner, until it is released on
  the page.
- With it false (default, for laptops and the simulator): only the banner shows.

*Alternative:* the gate lives in the deploy step only (the image is not built without a passing
run). Stronger, but needs the automatic deploy that does not exist yet.

## Rollback (R5)

Written rules, checked for 24 hours after each release. Any one of these shows "consider going
back" on the page and in the alert email:
- a service target missed,
- a message rule broken on a real case,
- a right-away alert.

Going back is one command: the previous image tag, kept on the release record.

**Recommended:** suggest, never roll back automatically. *Alternative:* roll back automatically
on a broken rule (needs the hosted deploy and is hard to undo if wrong).

## Gradual rollout (R6)

One service runs one version at a time, so a true "new version for a few merchants first" needs
two copies running, which waits for hosting.

**Recommended now:** the per-merchant switch from R2. A new release can start with the agent on
for one or two merchants and widen by switch. Keep true side-by-side versions for after hosting.

## Where it appears

A **"Version and release"** section on the operations page:
- the live fingerprint and its release (or "not released");
- the latest test run of a different version, with the gate's verdict and a "Release" or
  "Release anyway" button;
- the switches with their recent history;
- after a release, the 24-hour watch and any "consider going back".

## Done when

- The service, traces and scorecard runs share one fingerprint; a test shows any prompt, model
  file or setting change gives a new one.
- Each switch works and is recorded; tests show coordination off stops new cases and messages,
  and a merchant switched off is left to staff.
- The gate's verdict is right on invented runs: passes, newly failing, flaky (2 of 3), a broken
  rule, and an override with a reason.
- With the gate on, an unreleased version starts with the agent off; releasing turns it on.
- The 24-hour watch raises "consider going back" on each rule.
- One real candidate run from the app goes through the gate (paid, about USD 0.07, with the
  owner's go-ahead).
- Pages checked in a browser on desktop and phone.

## Status

**Built 2026-11-22** (app `2791e37`, full suite 2,645 pass): `version.py` (one fingerprint),
`controls.py` (switches), `releases.py` and `wasel_core/memory/releases.py` (schema 32
`releases`), the coordinator's `may_act` hook, the "Version and release" section, the
`consider-going-back` alert (loaded into the owner's Grafana; 10 rules healthy). 12 tests on
invented runs and a scripted coordination service; browser-checked on desktop and phone (a
release pressed in the preview).

**Departure from the plan (R2):** switched off, the agent does not stop cases from opening.
Company events are still read and cases opened, so staff see them in "needs you" ("Agent
switched off"); the agent takes no step and sends nothing, and the waiting work runs once it is
on again. Not opening cases would hide them from staff. The coordinator's "which order did you
mean?" routing question still goes out when a person writes in.

**Also changed while building:** the rollback watch counts targets only from the release onward
(a slow hour before the release is not the new version's).

**Real candidate run, 2026-11-22** (owner: "Yes, run it"): quick set, one try, `--settings
examples/whatsapp-test.toml`, USD 0.083, run `f980a73d`. The run's fingerprint matched the
service's (`7877d1e43431`, commit `2791e37`). 7 of 9 passed; no message rule broken. Failed:
no-answer-bad-hour (driver asked 3 times, limit 2) and d5-delay-holder-cannot-act-manager-decides
(ended open with no report; merchant asked 3 times, limit 1), both known agent problems. Verdict:
**passes** as a first release (nothing to be worse than; failures listed). **Released** as the
first baseline (owner, 2026-11-22: "Yes, release it"), in the `whatsapp-test` database, by
`releases.release` with the gate passing (no override). Pickup and geography have no quick-set stories, so the gate does
not test them.

## Costs and risks

- Free to build; each candidate test about USD 0.07–0.10.
- Without sign-in, anyone on this machine can press "Release anyway"; the reason and typed name
  are a record, not a lock. Sign-in is needed before the page leaves the server.
- The gate is only as good as the quick set: a change in an area no story covers passes
  unchecked. The 14 new stories (not yet run live) widen it.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| R1 | Version identity | One fingerprint (commit, prompts, model files, settings) shared by service, traces and scorecard |
| R2 | Controls | Switches for things that turn off or narrow (coordination, per merchant, geography, alerts); behaviour changes go through the gate |
| R3 | Pass rule | No worse than live and no rule broken; a newly failing story re-played, failed if 2 of 3; override with a written reason |
| R4 | Enforcement | At service start: with the gate on, an unreleased version starts with the agent off |
| R5 | Rollback | Written rules over 24 hours; suggest going back, one command; never automatic |
| R6 | Gradual rollout | Per-merchant switch now; side-by-side versions after hosting |
