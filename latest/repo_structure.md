# WASEL — Scalable Repository Structure

## New experiment folder — 2026-11-15

`experiments/coordination-delay-set/` holds the DRAFT delay question set (points.json, offline
`build.py`, README, review.md). `experiments/coordination-reader-check/` and
`experiments/coordination-prompt-check/` hold the M100/M101 and M106/M107 live prompt checks.

## R152 stopped by owner — 2026-11-14

M93 owner-played replay on unchanged application `1f975287c9e665b260c42f20fe3f4e2b1d24b208`;
reservation `9c2adb4`. Four exact owner replies led to one manager report. Owner then
said “stop the play”. The run record is finished; the simulated case remains open
with a pending manager proposal. No manager decision, execution, closure, product
fix or further model call followed the stop. Five wakes, 14 calls, no retries/output
corrections; all reported costs known, USD 0.009898600. Exact transcript/results,
audit and review are in the R152 run folder. Staff's “heading to delivery soon”
was an owner-added fact outside the sheet. The report treats warehouse/branch as
a possible location difference; whether the terms differ remains unestablished.
This replay does not test R151's unknown-details error: all initial replies explicitly
confirmed details. D5 stays incomplete and dashboard stays 39/72. No new run authorized.

## Branch-holder cancellation live check — R151, 2026-11-14

Product documentation checkpoint `1f975287c9e665b260c42f20fe3f4e2b1d24b208`; run behavior remains `1f0c5e4`.

M92 authorized one Codex-played approved-sheet run on application `1f0c5e4`, with
unchanged runtime. The cancellation card stayed active on all five wakes. Merchant,
previous driver and branch staff supplied separate accounts; one report reached the
configured Branch Manager. Staff were not assigned execution. The case remains open
with a pending manager proposal, not a quiet watch or an inferred manager decision.

Result is partial. The fixed staff customer-details check blocked the first parcel-facts
question until staff replied. The shared confirmation reader then labelled “I do not
know whether the customer phone, address or amount are correct.” as `confirmed`.
That is a clear semantic failure; valid JSON and a correct final uncertainty statement
do not repair the wrong internal confirmation. No product fix or paid replay occurred.
These findings should be addressed generally, with both-trigger checks and reviewed
cancellation input/schema differences under M83/M89 before a separately authorized replay.

R151 cost: USD 0.011808890 reported for all 15 calls (9 decide, 1 translate, 4 confirmation
reads, 1 report), zero model retries/output corrections; one action was refused by the
pending-question guard. Five outbound messages and four Codex-played replies. Full
review/transcript/trace/audit are under the workspace R151 run record. Thirty offline
runner/record checks and 2,013 application tests pass, which does not establish correct
live confirmation semantics. D5 remains incomplete; dashboard stays 39/72, exception-entry
incomplete. Further fixes/runs/regression and real integration are not completed here.

## First live delay check — R150, 2026-11-14

Product documentation checkpoint `1f0c5e42398f9e39744fe3443520c4ed37ee9d2a`; run behavior remains `ab0b5c3`.

M91 approves the exact delay draft/four sheets and one first No Answer run, with Codex
playing roles from the approved sheets and private credentials for that run. R150 on
application `ab0b5c3` followed the expected holder account → exact quoted agreement →
quiet watch → matching Delivered-step closure path. One holder message/reply, zero
merchant/manager contacts or proposals, six live model calls over three wakes, no
retries/output corrections. Provider-reported cost: USD 0.003546545, known for all calls.
One unchanged simulated hour added zero calls/messages; the next scheduled check after
an explicit conductor-supplied delivery observation closed the case.

The run is recorded under `experiments/coordination-runs/runs/R150-play-investigation-d5-first-delay-driver-resolves/`
with review, exact transcript, raw results and phase audit. One minor internal attribution
inference remains: a driver-stated phone-on-silent fact became explicit customer-relayed
words, although that speaker was not named in the reply. No outward error followed.
Codex knew the sheet/outcome, so this is an easy positive example, not independent human
or broad reliability evidence. No product behavior was fixed or changed for this run.

Runner attribution now records who played the roles (30 offline runner/record checks).
All 2,013 application tests pass. Product/living docs and dashboard record this limited
live evidence; tracked scope stays 39/72 and `exception-entry` stays incomplete. Other
live cases, any replay and the 36-call regression need separate authorization; delay
question-set labels still follow the plays. T009/real integration remain open.

## Delay D5 preparation — ready for owner review, 2026-11-14

Workspace-only preparation against unchanged application `ab0b5c3`. The play tool now
opens from delay/clock/rejection sources, supports staff replies and explicit simulated
company observations, and retains the 15 cancellation stories unchanged. Four separate
D5 drafts (three delay/clock plus branch-holder cancellation) and the exact hashed delay
playbook are presented in `experiments/coordination-play/d5_review.md`. None is approved
or played by this preparation; first request is one owner-played No Answer run only.

New plays keep copied model settings, usage and diagnostics in their ignored play folder.
Only output paths differ; configured Luna/providers/prices/limits stay unchanged. Runtime,
scenario sheets, contacts/timings, transcript and owner observations are captured through
run records. No expected company movement is applied automatically, and draft handling
outcomes are not semantic scores. Read/data-only commands do not load credentials.

29 offline runner/record checks, application suite (2,013 tests), Ruff and exact 12-point
cancellation/call/prompt/schema plus report equivalence pass. Output is ignored under
`scratch/coordination-delay-d5-prep/equivalence`. Product README and coordination guide
reviewed; no product behavior change or application commit needed. No credentials, live
R-number, provider calls or cost. D5 live plays/regression and later approved delay labels
remain incomplete. Dashboard scope stays 39/72; `exception-entry` stays incomplete.

## Delay D4 — cards, quiet watching and reporting — 2026-11-14

Application `ab0b5c3aac37d1a385527223932cd101d727208c`.

D4 mechanics are implemented on the shared investigator. One selected rules card fills
slots in the shared decide/report cores; cancellation assembly, the 12 frozen inputs,
actual scripted calls, prompt/schema registries and one report input remain identical
to the pre-D2a baseline. Neutral prompts and the cancellation playbook/schema are
unchanged. Prompt version hashes core/both cards/playbooks/roles; traces record the
selected card. Delay/clock inputs carry trigger evidence rather than a rejection.

`DelayWatch` saves agreed action, exact incoming quotes with actor/message/thread IDs,
company sequence, time and trigger references in the case payload. Quiet-wait save and
silence cancellation are atomic; the recoverable wake schedules timeline checks.
Unchanged checks send nothing and call no model; movement wakes the decider. Closure
needs a newer matching step; unrelated movement stays open. Cancellation priority is
permanent, cancellation quiet wait is refused, and new delay/clock intake after agreement
atomically requires a report. Silence expiry also requires reporting; the model judges
order-change/conflict/inability situations from M68's starting list. Reports share parts
with delay opening/agreement fields; a silent delay can report without person claims.

Owner M90 adds optional company-history merchant contact, configured in simulator
merchant fixtures; delay contact happens only when needed. Missing contact is flagged,
traced and reported as a gap. Mixed-case opening lookup now selects the actual merchant
rejection by source identity even when holder claims came first. No company capability
was established; the history-contact question is tracked under T009.

All 2,013 application tests (22 new D4 checks) and Ruff pass. Two old pause assertions
now check a pre-D4 backlog and enabled delay handling. Final equivalence output is
`scratch/coordination-delay-d4/published-candidate`; controlled IDs/time, no meaningful masking.
No credentials/provider calls; scripted/mocked/loopback checks only, USD 0. Delay support
is enabled, but live reasoning remains unverified. Separate draft delay causes (postponed,
matching Numerous Postpone; no reason/clock only) await owner approval before live use.
D5 live plays, branch-holder cancellation play and the 36-call regression remain pending.
No scheduler/integration is supplied; `exception-entry` stays incomplete and totals 39/72.

## Delay D3 — shared holder and staff routing — 2026-11-14

Application `6e17bf5d4d923acd42d8e475ee977565e33d37cb`.

`coordination/contacts.py` resolves person holders from company timeline contacts;
current branch/virtual holders use current-branch staff then manager (M86, both
triggers). Missing contacts flag/trace the case. Staff have a distinct participant,
claim and message role, with fact-only limits and conditional Ask/Tell targets.
Staff writer/reminder context is case-scoped and outgoing text is privacy-checked.
Current-branch manager fact fallback is separate from delivery-branch report and
decision authority. Staff may receive the relevant decision but cannot be assigned
execution. Policy/example wording now applies staff settings to both case kinds.

Staff limits appear only for participating staff. An expanded decide schema is
selected only for branch-holder/staff cases, on a separate per-call model copy.
The original schemas, cancellation report and trigger-neutral prompts stay intact.
All 12 frozen cancellation inputs/calls, prompts/schemas and one report exactly
match the preserved pre-D2a baseline; no meaningful values masked. No owner input
difference approval is needed because the comparison is identical.

All 1,991 application tests (22 new D3 checks) and Ruff pass. No real credentials
or provider calls; mocked transport and scripted agents only, USD 0. Pure delay
model calls remain disabled until D4; routing is verified through core/scripted
paths, not live reasoning. D4 cards/watch/report rules and owner-authorized D5
plays remain incomplete. `exception-entry` stays white; dashboard totals stay 39/72.

## Delay D2a — cancellation priority preserved — 2026-11-14

Application `0d65424`. Owner revisions M78–M89 keep D1/D2 and choose one shared core with a cancellation
card and a delay card; clocks use delay. Code will select only one card, with a
rejection taking permanent priority. Branch staff now apply to cancellations too
in planned D3. Reporting/quiet-wait enforcement and cards remain planned D4 work.

D2a fixes the current pause: the coordinator derives cancellation handling for
agent and reply-router snapshots once a rejection is recorded. The stored case
opening and all trigger records stay intact. Delay steps remain ordinary timeline
evidence; no delay card or trigger record is exposed to the cancellation model.
Pure delay and clock cases still wait for D4. No prompt, playbook or schema changed.

All 1,969 application tests (three new investigator checks) and Ruff pass. A
pre-edit baseline exactly matches all 12 cancellation point inputs and scripted
calls, prompts/schemas and one reached report input. Fixture IDs and simulator
time are controlled; meaningful values are not masked. The comparison rejects a
changed merchant opening. Reusable tooling lives in
`experiments/coordination-play/cancellation_equivalence.py`; generated baseline and
reports remain ignored under scratch/coordination-delay-d2a. No paid call or
credential loading. This does not establish model quality. D3/D4 and authorized
D5 remain; `exception-entry` stays incomplete and dashboard totals stay 39/72.

## Delay D2 — durable triggers and clocks — 2026-11-14

Application `77d0bb5`. `CaseCoordinator.poll_delays` and `check_clocks` now detect Delayed steps and both
per-branch clocks. `coordination/clocks.py` computes crossing identities and the
21:00–08:00 Beirut deferral. Missing clock inputs are logged and skipped separately.
`CoordinationTrigger` and `CaseTriggerRecord` retain event/clock evidence. Store
`accept_trigger` commits source evidence, trace, cancellation claims where applicable,
and pending wake together. Schema 12 enforces one open case per merchant/order and
keeps replay identities after closure; a new trigger wakes the open case. Legacy
upgrade preserves opening identities and refuses duplicate open orders without
changing their cases. Existing local runtime databases were not opened/upgraded.

29 new scripted D2 checks and all 1,966 application tests pass; Ruff check/format
pass. Frozen cancellation inputs rebuild on all 12 points offline; equivalence and
live reasoning are not established by the rebuild. No prompts, roles, geography,
model settings or company integration changed; no credentials or paid calls.

The cancellation-only investigator has delay support disabled: affected cases retain
pending work, including mixed rejection/delay cases, with no model or silence sends.
D3 staff routing and D4 trigger-aware investigation/watch behavior remain unbuilt.
A scheduled caller for polling/sweeping is still absent. Concurrent trigger intake
is protected, not distributed execution of agents. D5 needs actual draft/scenario
approval and separate run authorization. `exception-entry` remains incomplete;
dashboard totals stay 39/72.

## Delay D1 — simulator reads and staff settings — 2026-11-14

Application `d01ee4f`. Owner accepted the six build choices as M72–M77. D1 adds `list_delay_events` and
`list_active_coordination_orders` to the coordination port, simulator company and
loopback HTTP/client. `domain/coordination_reads.py` holds validated events and
clock-input records. Persisted step IDs supply delay cursors without a migration.
Policy/runtime settings accept unique `branch_staff` mappings; the example supplies
an invented contact. No coordinator, prompt, staff role/routing or case-opening
behavior changed. Clocks and watched-case behavior remain D2–D4 work.

Simulator assumptions are explicit: first In Warehouse is registration; current
branch comes only from the latest step; latest non-Paid Delivered/Returned/Canceled
is terminal; missing inputs stay missing. T009 remains open. Tests:
1,937 application tests including 27 new D1 checks; Ruff check/format pass.
No model calls or credential loading. `exception-entry` stays incomplete and totals
stay 39/72. D5 still needs draft/scenario approval and separately authorized runs.

## The case investigator moves into the application — 2026-11-14

On owner direction, the working open agent now runs in WASEL. The old agents are removed.

- **Merge.** `stage4-agent-redesign` is merged into application `main` (`f0ac3c3`). The move is
  `0b111be`, "Replace the coordination agents with the case investigator".
- **What runs now.** `wasel_core.coordination.investigation` holds `CaseInvestigator`, its tools,
  the coordinator factory `investigation_coordinator`, the prompts, `playbook.json` and
  `roles.json`. `wasel_runtime.coordination_agent.live_coordinator` builds it from settings.
  `CaseCoordinator`, `CaseTools`, the reply router, the store and the simulator are unchanged in
  role. `CaseAgentBase` (renamed from `ToolLoopAgent`) keeps only the shared wake and record logic.
- **What was removed** (owner: "anything unused should be removed"): the old tool-loop agent and
  its instructions, the decision agent, the reviewers, `compare_phones` and the phone-comparison
  helpers, the old cause hints, the reviewer example settings and their tests.
- **Equivalence.** The decide input on all 12 question-set points is byte-identical to the
  experiment's after masking IDs and timestamps. Prompts, playbook, roles and schemas are copied
  unchanged.
- **Tests.** The key old tests were rewritten for the investigator: 55 ported agent, evidence and
  progress tests and 24 new coordinator tests (opening, reminders, silence, declines, outages,
  closed cases, two orders, prompt version and cost, database upgrades, settings). 1,910
  application tests pass; Ruff check and format are clean.
- **Live check.** R149: 36 calls on the application agent (12 points x 3), 36 acceptable, $0.0318,
  matching R147 on the experiment. No reliability claim beyond this set.
- **Application layout.** `WASEL/src/wasel_core/coordination/investigation/` (`agent.py`, `base.py`,
  `evidence.py`, `progress.py`, `prompts/`, `playbook.json`, `roles.json`); tests in
  `WASEL/tests/integration/test_investigation_*.py` with `investigation_support.py` and
  `tests/fixtures/coordination_scenarios.json`.
- **Workspace tools.** `coordination-play` and the question set now run the application agent.
  `experiments/coordination-chain/open/` and the older experiment agents are historical copies and
  no longer run.

Limitations: if a decision after a manager task asks someone to act, its follow-through still runs
through the decider. Invented scenarios, simulated company and recording messaging only (T009
open). Statuses stay 39/72. Next: owner discussion of delay handling.

## Question set 36/36 and a clean post-task close — 2026-11-14

R147 ran 36 read-only calls on story times: all 36 acceptable, against 33 in R145. In R148, a replay
of the R146 sequence, the manager's decision after a task closed the case and told both people. No
reliability claim beyond this set. App `22e8229` unchanged; statuses stay 39/72.

## Manager decisions after a task, and the inability rule — 2026-11-14

**Decisions after a task (fixes the R146 defect).** While a manager task is active,
`OpenAgent._decision_after_task` reads each new manager message with the decision reader first. A
message already recorded as the decision is skipped.

- **A new task** replaces the instruction.
- **A decision** sends closing messages to the merchant and each holder, and closes the case on the
  manager's words when nobody must act.
- **An unclear reply** goes to the decider as before.

**Inability rule (R145 P08).** `decide.md` adds: an unexplained "I cannot" from someone reachable is
part of the cause, so ask why before other cause questions.

Limitation: if a post-task decision asks someone to act, its follow-through still runs through the
decider rather than the split follow-through path. 209 offline tests and Ruff pass. No model call.
App `22e8229` unchanged; statuses stay 39/72.

## Queued R144 fixes applied, not yet measured — 2026-11-14

- **Report writer:** the suggestion names the option the facts point to by combining people's
  stated limits, or says which limit blocks it; "decide" or "arrange the next handling" alone is
  not allowed. Each fact stays with its place, time and person. Questions are not requests.
- **Decider:** manager updates name the option an answer opens, keep each fact with its place and
  time, and do not tell the manager what WASEL did not do.
- **Playbook:** the No Answer "bad hour" cause now has an action. Ask the driver once whether he can
  come when the customer said they can answer or receive it, judging today from the current time;
  then report.

208 offline tests and Ruff pass; the question set rebuilds. No model call. Prompts are now about
2,300 (`decide.md`) and 890 (`write_report.md`) words. App `22e8229` unchanged; statuses stay 39/72.

## Story-consistent simulator times and the clock — 2026-11-14

**Story times.** All 15 scenarios in `experiments/coordination-investigation/cases.json` now carry
`times`: a local Beirut time for each company step and for "now" (the merchant's rejection), as
day offsets from a delivery day. `live_probe.add_order` moves the simulated clock to those times.
The delivery day is the first Thursday at least two days ahead, so the clock only moves forward.
Cases without `times` keep the old 6-hour spacing. This is a test-fixture change for every agent.
Runs before it, including R141/R142 and the question-set inputs, used the old spacing, so
time-related comparisons with them are not like for like.

**The clock.** `decide.md` now tells the decider to use `now_local` for what is still possible
today and on this trip. It also says recorded steps may lag the attempt, stated times are
accounts, and time gaps matter only if they change the cause or the next step. `write_report.md`
judges "today" from `now_local`.

208 offline tests (15 new, one per case's times) and Ruff pass; the question set rebuilds. No model
call yet. App `22e8229` unchanged; statuses stay 39/72.

## R143 small points fixed, not yet measured — 2026-11-14

Four small fixes after the R143 parcel play:

1. Closing messages no longer ask for the details check (code).
2. The report says once when one cause explains several things.
3. "This trip" is ruled out when any needed condition is ruled out.
4. In the playbook, the merchant passing on what the customer experienced counts as the customer's
   account.

193 offline tests and Ruff pass; the question set rebuilds. No model call. App `22e8229` unchanged;
statuses stay 39/72.

## Bounded manager tasks and the stall fix — 2026-11-14

Owner decision: a manager task after the report is handled in a bounded way. `decide.md` now says:

- ask exactly what the manager asked, of the person they named;
- ask at most one follow-up, and only if the reply does not answer the question;
- tell the manager at once, in the person's words;
- if the answer changes the picture, say so and suggest the next step rather than taking it;
- contact nobody else and take no other action unless the manager asks.

This revises fix 4a of `bd634d2`.

Stall fix: when a refused action says to wait for a reply, the decider chooses `wait` instead of
repeating the action. Fix 1 stays cancelled.

Prompt only (about 2,200 words now). 192 tests and Ruff pass. Not yet measured with the model. App
`22e8229` unchanged; statuses stay 39/72.

## Playbook fixes A and B — question set 34/36, 2026-11-14

Under No Answer, `open/playbook.json` now asks which number only when the customer's side says
nobody called, or something suggests another number. The call time applies whenever he called.
"Parcel not with the driver" is marked `settles_on_its_own`.

R142 (36 read-only calls, USD 0.033): 34 acceptable and 2 unacceptable, against 28/5/3 in R141.

- **Fixed:** P03 and P04 now ask the call time 3/3, and P10 asks where the parcel is 3/3.
- **Regressed:** P12 asked about this trip before reporting in 2 of 3 samples. The cause is not
  established: either the added note sentence or sampling variation.

192 tests and Ruff pass. App `22e8229` unchanged; statuses stay 39/72.

## 36-call question-set baseline — 2026-11-14

R141 ran the 12 approved points three times each on the current open agent (`45482f8`): 36 read-only
Luna calls, USD 0.034. Hand grades: 28 acceptable, 5 other, 3 unacceptable.

- **Stable:** nine points were acceptable in all three samples, including every reporting point.
  The agent never reported early. Ten of the twelve points gave the same decision in all three
  samples, so run-to-run variance is low here.
- **P03 (1/3) and P04 (0/3):** the agent asked which number was called before the call time. The
  cleanup's narrowed condition on the call-time question caused this.
- **P10 (0/3):** it asked which number was called after the parcel was found missing.
- **P01 caveat:** it reports while the merchant still owes a reply, which the live runtime refuses
  now that fix 1 is cancelled.

No reliability claim beyond this set. App `22e8229` unchanged; statuses stay 39/72.

## R140 fixes 1–4 applied, not yet measured — 2026-11-13

On owner request, four changes are applied in the open experiment:

1. **Plain words in `decide.md`.** Take people's words at face value, including their plain
   meaning; do not ask them to spell out what is already clear.
2. **Report suggestion.** When the next step is already under way, `write_report.md` suggests no
   action unless a problem is reported.
3. **Report wording.** Each point is said once, and WASEL's limits are not restated.
4. **Closing messages.** A new file, `experiments/coordination-chain/open/prompts/write_message.md`, tells each person only their
   part of the decision, with no internal steps, and states an action once. Code passes
   `others_must_act` to the writer, and strips "closed" sentences while someone else must still
   act. The split experiment is unchanged.

192 offline tests and Ruff pass; the question set rebuilds. No model call yet. App `22e8229`
unchanged; statuses stay 39/72.

## Cause-based playbook applied, not yet measured — 2026-11-13

On owner approval, the open decider's playbook now comes from `open/playbook.json` instead of the
menu checklist. It lists possible causes, each with its test questions, a plain-English
`only_when`, and what to do once the cause is established.

`decide.md` says to stop asking questions for other causes once one is established. The request
rule now allows calling the number on the order whenever the driver dialled another number.

The audit's narrowings are applied: K3, N5, P4, P5, R3, R5/R6, H6 and C1. C2 and H3 are no longer
questions. New file: `experiments/coordination-chain/open/playbook.json`. `menu` and its tests are unchanged. 191 offline tests and Ruff pass; the question set
rebuilds. No model call yet. App `22e8229` unchanged; statuses stay 39/72.

## R137–R138 defect fixes applied (fix 1 later cancelled) — 2026-11-13

On owner approval, four fixes are applied in the open experiment (no WASEL change):

1. **A pending details check no longer blocks.** It no longer stops questions to that person.
   It holds the report only when the decider judges a detail could change the cause (owner's
   rule). A report held by an unanswered question now becomes a wait instead of a refusal, so
   it cannot stall.
2. **The report writer is told the length budgets.** It is also told not to cite message
   numbers and to leave the details check out of "requests".
3. **Plain statements are taken at face value.** A recorded reason counts as an error only
   when an undisputed account shows it is wrong.
4. **The decider trusts the code's stage.** It carries out `manager_instruction`, or tells the
   manager why it cannot.

The optional cut-field rewrite (2c) is not applied. 193 offline tests and Ruff pass, including
four new behavior tests; the question-set inputs rebuild. No model call yet: behavior effects
are unverified. App `22e8229` unchanged; statuses stay 39/72.

**Revision (owner, same day):** fix 1 is cancelled and reverted after the R139 replay. A pending
details check again blocks questions to that person and holds the report, and a held report is
refused again. This supersedes the owner's earlier 1c rule. Fixes 2–4 stay; 190 offline tests and
Ruff pass. R139 itself showed playbook-driven questions (K3, P4) after the cause was settled; a
checklist cleanup is being drafted.

## Four loop fixes applied; question set 12/12 — 2026-11-13

After the owner stopped R135 while it was looping, four general prompt rules were added to
the open decider on owner request:

- A relay cannot settle a contradiction between first-hand accounts.
- A reply that answers in substance counts as answered, and `part_unknown` is not a list of
  next questions.
- One follow-up per disputed point, then report it as open.
- No question may test someone's honesty or treat one side's version as established.

Prompt only; no schema or code gate. 189 offline tests and Ruff pass; the question-set inputs
rebuild. App `22e8229` unchanged; statuses stay 39/72.

R136 (12 read-only Luna calls, USD 0.0164): all 12 hand-graded acceptable, against 10 in
R134 and 6 in R131. It reported at P02, P05, P06 and P12, all correct, and never early. One
sample per point. The multi-turn loop from R135 still needs a live play.

## Stopping rebalance works on the question set — 2026-11-13

On owner request, the never-reports diagnosis (`98981d1`) was followed by two steps. First,
faithful earlier notes in the question set (R133: still no reports, so the placeholders were not
the cause). Second, the owner's "When you are done" rule in `decide.md`, with removal of "An
unknown is not by itself a reason to stop investigating". R134 (12 read-only Luna calls, USD
0.0154): 10 acceptable and 2 unacceptable, against 6/2/4 before. It reported at 3 points, all
correct, and never early. Remaining failures: P02 (visit dispute) and P10 (call question after
the missing parcel). 189 offline tests and Ruff pass. One sample per point; no reliability
claim; no live play. App `22e8229` unchanged; dashboard statuses stay 39/72.
[Diagnosis and results](../experiments/coordination-chain/open/never_reports_diagnosis_2026-11-13.md).

## Answer-effect step applied; stopping still fails — 2026-11-13

Owner-approved draft `f065be5` is applied in workspace open. `Ask.why` is replaced by
2–3 likely answers, each tagged cause/report/manager_decision/nothing. The decider is told
to report when no answer would change anything. Cause-first wording is added. The
handling-proposal request at `decide.md:11` is deleted, which supersedes that sentence of
the 2026-11-13 instruction increment. 189 offline tests and Ruff pass.

On the owner-approved 12-point question set (R131 before, R132 after; one read-only Luna
call per point; USD 0.018 and 0.017), the hand grades were 6 acceptable, 2 other and
4 unacceptable both times. The agent reported at 0 of 12 points both times. P08 improved;
P10 regressed. Likely flaw: "changes the report" is true of almost any answer. One sample
per point; no reliability claim. App `22e8229` unchanged; dashboard statuses stay 39/72.
[Set](../experiments/coordination-chain/open/question_set/README.md),
[draft](../experiments/coordination-chain/open/answer_effect_draft_2026-11-13.md).

## Revised plan implemented; model judgment remains weak — 2026-11-13

All five planned groups are implemented in workspace open, with evidence/progress
checkpoints `d934732` and `6fc0e89`. The final increment adds a compact decision note,
passes its reporting basis to the writer, and separates runtime/prompt/settings/test
identity. Structured report output now classifies unknown cause; full runtime-aware
results and six separate assessment dimensions are preserved. 174 affected offline
tests and Ruff pass. Product README reviewed and unchanged; app `22e8229` unchanged.

Six separately authorized read-only Luna/Azure checks (R129; USD 0.006402530 reported)
correctly distinguish a relayed price claim from an own correction. Next-question
judgment remains weak: another address-visit question, call detail before inability
reason, and availability while manager approval is needed. No action executed, live
play or bench, prompt tuning after results, or reliability/controlled-improvement
claim. A later offline guard refinement covers unresolved as well as refused required
commitments; R129 preserves its tested hash and records this mechanical change apart.

[Implementation and limits](../experiments/coordination-chain/open/remaining_plan_implementation_2026-11-13.md)
and R129 preserve the weak results. Dashboard evidence/export is current, all statuses
stay 39/72, structural verification only. No new model/reviewer/company authority.
These current results supersede the in-progress status in older checkpoints below.


## Revised plan group 3 — effects and progress, 2026-11-13

Open records a question only after a successful send. Failed/uncertain sends retain
their outbound identity and flag an unresolved outcome for staff; at-most-once sending
is unchanged. Tool results are bound to observed order/details inputs, excluding read
timestamps; changed inputs invalidate cache eligibility. Reusing an unchanged result
returns no-progress feedback, so repeated internal work reaches the existing stop
limit. Holder selection is validated before translation. Refused follow-through
cannot close against the original manager decision; an end-to-end regression test
reproduces and prevents that closure. Split/menu/facts and app `22e8229` are unchanged.
169 affected offline checks and Ruff pass. Decision guidance and measurement continue.
No additional model call, live play or bench. External freshness and semantic judgment
are not guaranteed by input hashes or source checks.


## Revised plan group 2 — evidence mechanics, 2026-11-13

Open now binds confirmations to the values actually sent, reads later corrections,
and marks confirmations stale when the record changes. References keep stable message
identities and person/thread metadata; rejection words have source 0. Outgoing questions
cannot support a `said` note. Ledger states distinguish waiting, unreviewed, partial
and known, without claiming semantic verification. Legacy references are marked unbound
rather than silently reassigned. Split/menu/facts and application `22e8229` are unchanged.
165 affected offline tests and Ruff pass. The new confirmation prompt still needs its
separately authorized model check; no additional provider call, play or bench yet.
Remaining approved groups are in progress, not a completed-plan claim.


## Revised-plan increment 1 files — 2026-11-13

Workspace `experiments/coordination-chain/open/roles.json` supplies open-specific role
limits. `open_design.py` uses them throughout named calls and preserves playbook IDs,
alternate sources and causal links. The decider prompt replaces the on-the-spot goal
and mandatory opening-account question. Existing tests cover the assembled context.
`check_instructions.py` prepares four offline fixtures and, only with owner approval,
asks the live decider for proposals without execution. Inputs/output/usage stay in
scratch; R128 keeps the exact tested inputs/runtime/proposals in the run record.
[Increment record](../experiments/coordination-chain/open/instruction_increment_2026-11-13.md)
documents 161 passing offline checks, Ruff and remaining observed judgment/source
weaknesses. No application, split/menu/facts or live-play state changes. Later plan
groups are authorized but unimplemented. Application redesign remains `22e8229`.

## Open baseline files restored — 2026-11-13

Owner restored open runtime/prompts/tests and the play trace formatter to `72f34e5`.
The added gate module/tests are removed; the old gate contract below is superseded
and retained as history. R127 ended at the manager report, with no manager decision
or operational result. Play/audit records are preserved. Application redesign remains
`22e8229`; no product/menu/split/facts change. All 147 affected offline checks and Ruff
pass. This establishes restoration mechanics, not reliable model reasoning.

Owner removes speed as a quality objective. Replacing the goal/role contradictions,
repairing evidence/progress mechanics and improving useful next-step selection are
[proposals](../experiments/coordination-chain/fix_proposal_after_audit_2026-11-13.md),
not implemented fixes. No new model call, live play or bench. Dashboard evidence is
updated with item definitions/statuses/counts unchanged at 39/72.

## Code gate files after R126 — 2026-11-13

`experiments/coordination-chain/open/investigation_gates.py` adds validated evidence shapes, quote/source checks, phase computation and later-question permissions. `test_investigation_gates.py` exercises offline gate integration. `GATES.md` records the accepted contract and limits. `open_design.py`, existing prompts/tests and `coordination-play/play.py` integrate gate records and readable traces. No application schema/module, menu or facts change. See the [gate contract](../experiments/coordination-chain/open/GATES.md).

## Sequence and call/address guidance after R124 — 2026-11-13

Owner approved both lines in the workspace open decider: read actions as a sequence,
and distinguish calling to deliver from reaching the address. The specific line replaces
existing driver guidance; no rule requires calls before visits. Parcel-specific work is
deferred. R124 closed before any manager report was sent because both report wakes
failed. No manager decision or operational result. No runtime/schema/application change;
No new live play or bench, and live model improvement remains unverified. See the
[open README](../experiments/coordination-chain/open/README.md).

## Open experiment files after R123 — 2026-11-12

`experiments/coordination-chain/open/` keeps its existing structure. Changes are confined to `open_design.py`, the existing decider/report prompts, offline tests and README. `OpenStep.refresh_reason` permits deliberate tool refresh; successful results otherwise come from the case trace. R123's existing run manifest retains the invented conversation and report, with its closure recorded in the run log. No new runtime package, menu/facts edit or application file.

## Internal evidence assessment artifact — 2026-11-12

[One concise assessment](../experiments/coordination-facts/internal_consumer_assessment_2026-11-12.md)
traces R120's open decider consuming the holder's relayed customer time limit.
Existing messages/notes preserve the evidence; the current trip rule addresses the
observed unnecessary question. Frozen facts supplies no temporal interpretation or
question selection. No demonstrated unmet representation need: retain freeze,
no further work. Application main `3660ed6`, redesign origin `22e8229`, and workspace
open/facts experiments remain distinct; haf330's ownership is preserved.

Owner defers the R058 human exercise: no reviewer answers or human evaluation
result exist, neither pass nor fail. Operational readability is not a requirement
for this internal evidence artifact. This supersedes earlier pending-exercise gates
and conditional next-step suggestions below. D1 remains unapproved; no semantics,
implementation, product scope/status or dashboard/count change. Only assessment,
affected documentation and required latest records change.

## Frozen R058 review artifact — 2026-11-12

[Review note](../experiments/coordination-facts/r058_independent_review_2026-11-12.md).
One concise review note records the pre-walkthrough prefix reading, original-source
audit, contextual relay uncertainty and stop-expansion recommendation. Existing
walkthrough, implementation, fixtures/tests and saved plays are frozen and unchanged.

## Saved-case walkthrough artifacts — 2026-11-12

`experiments/coordination-facts/saved_case.py` adds one fixed R058 fixture: eleven
verbatim incoming saved turns, nine human-interpreted assertions and four selected
prefixes, using only existing input types. `test_saved_case.py` adds four focused
offline checks; [walkthrough](../experiments/coordination-facts/saved_case_walkthrough_2026-11-12.md)
records mapping/offsets, evidence, limited benefit and unsupported aspects. Generated
unchanged reports stay ignored in scratch. Existing implementation/fixtures/tests,
saved plays, menu/open/split, application and dashboard files/counts are unchanged.

## D3 offline projection and test artifact — 2026-11-12

`experiments/coordination-facts/d3_uncertain_overlap_contract_proposal_2026-11-12.md`
adds a mechanism comparison, literal A5 ledger, paper notices and D3-A/B/C choices,
approved by the owner on November 12. `facts.py` now adds the pure
`scope_comparisons` projection through evidence and an appended report section;
`test_scope_comparisons.py` adds nine focused offline checks (43 total pass), using
unchanged A5 and locally constructed inputs. README/semantic review updated; reducer,
input types, fixtures and existing tests stay intact. No application/dashboard edit.

## Synced coordination artifacts — 2026-11-12

`coordination-chain/open/` contains its decider, two prompts, five scripted checks
and README; the play tool accepts `--agent open`. Menu's old E8 harness/cases/tests
are removed, with superseded reviews retained. Their historical files are not
restored. [Current assessment and reusable prompt](coordination_next_increment_2026-11-12.md)
reserve no implementation; D3 documentation is proposed in the separately owned
facts folder. Existing experiment/application code and dashboard files are untouched
by this synchronization/documentation task.

## Menu copy files — 2026-11-11

`experiments/coordination-chain/menu/` holds `menu.py`, `checklists.json`, `prompts/`
(`pick`, `read_reply`, `write_report`), `test_menu.py`, the README and two superseded
review notes. `test_e8_corrections.py`, `reader_probe.py`, `test_reader_probe.py` and
`reader_cases.json` were removed (recoverable from `0ef2afd`). The folder is haf330's.

## Reader-only validation artifacts — 2026-11-11

**Superseded 2026-11-11:** these files were removed (see above).

`experiments/coordination-chain/menu/` adds `reader_cases.json` (seven invented
inputs/prewritten key), `reader_probe.py` (explicit-live bounded reader-only harness),
`test_reader_probe.py` and a [review note](../experiments/coordination-chain/menu/reader_review_2026-11-11.md).
Raw results/isolated capped ledger stay ignored under scratch. Existing menu/split/
facts code, prompt/schema and original tests are preserved. Live pass stopped at
L1 with provider access denied; no semantic result was returned.

## E8 correction artifacts — 2026-11-11

**Superseded 2026-11-11:** these files and code were removed (see above).

The bounded menu increment adds `test_e8_corrections.py` and
[e8_correction_review_2026-11-11.md](../experiments/coordination-chain/menu/e8_correction_review_2026-11-11.md).
`menu.py` adds an optional reader-statement link and guards for E8; its reader prompt
and README describe the boundary. It reuses the existing trace and split import;
no split source, checklist JSON, existing fixture/test or application edit.
The facts prototype remains unchanged apart from its current-context README pointer.

## Incoming workspace coordination artifacts — 2026-11-11

`experiments/coordination-chain/menu/` now contains `menu.py`, condition-based draft
`checklists.json`, three prompts, scripted tests and README. It imports the existing
split; `experiments/coordination-play/play.py` accepts `--agent menu`. The split also
now has code-kept facts/asked points and per-reason draft checklists. These are
haf330's active workspace experiments; application main remains `3660ed6`.
`latest/coordination_sync_assessment_2026-11-11.md` records synchronization, overlap
with the unchanged facts prototype and the proposed correction/gate increment.
No experimental implementation is modified by the assessment; dashboard unchanged.

## Coordination contract and isolated prototype artifacts — 2026-11-10

`experiments/coordination-chain/fact_checklist_contract_2026-11-10.md` remains the
review draft; it is unchanged by implementation. New reserved
[`experiments/coordination-facts/`](../experiments/coordination-facts/README.md)
contains standard-library `facts.py` (pure reducer and evidence projection),
`fixtures.py` (unchanged fixed W1–W5 plus late W5), `test_facts.py` (original 24 tests),
`adversarial_fixtures.py` (A1–A8 and rejected literal attempts), `test_adversarial.py`
(10 focused offline checks), a source-linked semantic-review note and README
(contract, commands and limits). The reducer is unchanged. No application dependency,
database, schema, runtime prompt or existing split/chain implementation change. Proposed
semantics are experimental, not application policy. No generated reports/caches
are tracked; completion counts and coordination ownership remain unchanged.
The folder also contains the documentation-only
[`d1_clarification_contract_proposal_2026-11-10.md`](../experiments/coordination-facts/d1_clarification_contract_proposal_2026-11-10.md),
with proposed record/guards/views, paper traces and three pending owner choices.
No clarification record is implemented in `facts.py`.

## Stage 4 agent redesign layout — 2026-11-04

On application branch `stage4-agent-redesign` only: `src/wasel_core/coordination/decision.py`, `decision_instructions.md`,
`review.py`, `review_blind_instructions.md`, `review_compare_instructions.md`, `examples/coordination-decision.toml`,
`examples/coordination-reviewer-haiku.toml` and
`tests/integration/test_coordination_decision_agent.py`. Workspace probes take `--agent decision` or `--agent reviewed`, and work unchanged
against application `main`. `experiments/coordination-investigation/replay_review.py` replays saved runs through the reviewer. Design: `latest/stage4_agent_redesign.md`.

## Coordination run versions — 2026-11-03

Workspace `experiments/coordination-runs/`: `run_records.py`, `log.md`, `runs/` and `prompts/`, committed. Both coordination
probes write to it. Full transcripts stay in ignored `scratch/`.

## Stage 4 redesign step 2 layout — 2026-11-03

Application `48749e7`. New file `src/wasel_core/coordination/cause_hints.md` (draft, unreviewed by the owner). Tables
`coordination_evidence` and `coordination_causes` in schema 11. Agent changes are in `coordination/tools.py`,
`agent.py` and `agent_instructions.md`. Workspace probes are unchanged in place: `experiments/coordination-investigation/`
and `experiments/coordination-agent/`.

## Stage 4 redesign step 1 layout — 2026-11-03

Application `70b4515`: `src/wasel_core/coordination/compare.py`, order details in `domain/logistics.py`,
`ports/coordination.py` and `simulator/coordination.py`, `tests/integration/test_coordination_order_details.py`.
Workspace: `experiments/coordination-investigation/`, results in ignored `scratch/coordination-investigation/`;
design in `latest/stage4_investigating_agent_design.md`.

## Stage 4 increment 3 layout — local commit, publication pending — 2026-11-03

Local application commit `6deda8a` adds `coordination/routing.py` and its runtime
`routing_instructions.md`; `CaseCoordinator.receive` calls this bounded router for several open
cases. `memory/coordination.py` stores exact case excerpts and held replies; `memory/database.py`
adds schema 10. `wasel_runtime/coordination_agent.py` gives the router the coordination model's
settings and shared usage ledger. Routing unit tests and coordination storage/agent integration
tests cover assignment, isolation, ambiguity and later clarification. The workspace's
`experiments/coordination-agent/reply_attribution_probe.py` uses invented replies for a paid live
check, with generated reports under ignored `scratch/`. The full 1,861
application tests pass. The final prompt's live check scored 17/24 pass^1 and 4/8 pass^3;
all seven misses were unnecessary holds. The router remains pending an owner quality decision.
An experiment-only GPT-5.6 Luna override passed 20/24 on the same 24 invented calls,
but held every Arabic split reply and cost more. Product model settings are unchanged.

## Stage 4 increment 2 revision — 2026-11-02

Application `5fe909e`: no new modules. `DecisionCommitment` in `domain/coordination.py`, follow-through
in `coordination/tools.py` and `coordination/agent.py`, `HolderContact` in `domain/logistics.py`, schema
9 in `memory/database.py`. Probe scenarios extended in `experiments/coordination-agent/`.

## Stage 4 increment 2 layout — 2026-11-02

Implemented in application `77b63d6`: `src/wasel_core/coordination/agent.py` (`CaseCoordinator`,
`ToolLoopAgent`, the `CaseAgent` interface), `coordination/tools.py` (validated tools),
`coordination/agent_instructions.md`, `src/wasel_runtime/coordination_agent.py`,
`examples/coordination-luna.toml` and `tests/integration/test_coordination_agent.py`. Workspace live
probe: `experiments/coordination-agent/` (results in ignored `scratch/coordination-agent/`).

## Stage 4 increment 1 layout — 2026-11-02

Implemented in application `4978c0e`: `src/wasel_core/domain/coordination.py` (case, thread,
claim, message, deadline and rejection-event records), `OrderStep` and `CompanyOrderHistory` in
`domain/logistics.py`, `src/wasel_core/ports/coordination.py`,
`src/wasel_core/memory/coordination.py` (schema 7), `src/wasel_core/coordination/messages.py`
(`CaseMessenger`), `src/wasel_runtime/simulator/coordination.py`, `docs/coordination.md` and
`tests/integration/test_coordination_records.py`. No agent loop, tools or Stage 4 settings file
yet. The `exception_mediator_graph.py` sketch below stays superseded.

## Stage 4 decisions file — 2026-11-02

`latest/stage4_coordination_discussion.md` holds the Stage 4 decisions and build brief. It
supersedes the `exception_mediator_graph.py` and `exception_tools.py` sketch below. No
Stage 4 application files exist yet; the brief lists existing pieces and gaps.

## Intake playground guide — 2026-11-01

`experiments/intake-playground/README.md` is the current run guide;
`HISTORY.md` beside it holds the dated preview notes (old ports and evidence) moved
unchanged. Ignored `scratch/intake-playground/` keeps only `usage.sqlite3` (intake
ledger) and `debug/`; new runs create their own folders there. S3-3 adds
`pickup.py` (playground pickup wiring: button, test controls, inspector view) and
`test_pickup_host.py`; the page and server gained `/api/pickup/*` routes.

## Stage 3 pickup layout — 2026-11-01

Implemented in application `0aae772`: `src/wasel_core/domain/pickup.py` (profile, order
list and pickup request records), `src/wasel_core/ports/pickup.py` (company pickup
reads), `src/wasel_core/pickup/coordinator.py`, `src/wasel_core/memory/pickups.py`
(SQLite schema 6), `src/wasel_runtime/simulator/pickup.py`, `docs/pickup-coordination.md`,
`tests/unit/test_pickup_records.py` and `tests/integration/test_pickup_coordination.py`.
S3-2 (application `5f962f2`, reply rules `ef89be7`, `a75cee1`) adds `src/wasel_core/pickup/conversation.py` and its runtime
instructions `conversation_instructions.md`, `src/wasel_runtime/pickup_conversation.py`,
`examples/pickup-luna.toml` and `tests/integration/test_pickup_conversation.py`; the
workspace live probe is `experiments/pickup-conversation/` (results in ignored
`scratch/pickup-conversation/`). This replaces the older `pickup_tools.py`/
`pickup_graph.py` sketch below. See `pickup_coordination_discussion.md`.

## Explicit parcel service; optional exact weight — 2026-10-31

The owner's explicit revision supersedes mandatory weight and the provisional 10 kg
test split. The existing canonical draft adds optional `parcel_service` with normal,
bulky_heavy or explicit unknown. Omitted older values stay unclassified, never normal;
positive exact weight remains validated when voluntarily supplied. No inference from
1X, fragility, price, merchant identity or numeric thresholds; no fabricated kilograms.
Ask “Is the parcel bulky or heavy?” where the service distinction is needed.

Existing source/evidence, intake, semantic review, reference selection, fingerprints,
full summary, confirmation and synthetic translation/simulator seams are reused.
A sole assignment covers both categories without classification; unknown dual-service
areas retain the locality candidate with no eligible assignment and nonblocking
unresolved/missing_mapping operations review. Category edits recheck/reconfirm;
post-submission edits remain refused. Review-only and automatic synthetic submission
remain. `require_weight` is retained as a no-op; old `bulky_above_kg` inputs are ignored.
Absent new fields preserve legacy JSON/fingerprints/summaries; explicit unknown is
retained. New routing contexts use a new selector-version binding. SQLite stays v5;
no services, dependencies, tables, migrations, budgets or retry policies are added.

Changed runtime instructions/tools have **pending real-model language acceptance**:
this task allows no model/Google/paid calls. Offline guards/wiring do not advance
production, geographic or broad language acceptance. Size codes, production bulky/heavy
criteria and API representation remain company questions. Prior dated weight-policy
evidence below describes historical checkpoints, not the current intake rule.
[Decision, compatibility and verification](parcel_service_classification.md).

Offline verified: **1,753 full application tests**, **358 final focused tests**,
**78 playground host tests**, **54 playground assertions**, **11 README Python examples**,
application Ruff lint/format (147 files) and changed playground Python lint/format
(six files). UTF-8 Windows execution blocks outbound network/DNS, including child
Python, while permitting loopback simulator/internal asyncio sockets. Browser QA
used a fresh isolated scripted invented-data preview: human parcel-service labels,
source attribution, exact summary and no weight for weight-free intake render.
The preview was not a live-model test. The dashboard renderer regenerated the export
with existing wrapper styles retained; exact embedding, JS/graph and unchanged
**32/64** scope/status checks pass. No broader visual/geographic acceptance is claimed.

Application main: `1642f4e210b41992fb036683800001d29216b137`.

## Existing intake price-context guard — 2026-10-31

`intake/grounding.py` adds one pure context guard; `state.py` invokes it for price
changes and later omission-only turns. Existing field holds/check/review machinery
is reused. Tests remain in `test_intake_grounding.py`; the existing measurement
runner labels SYN-ORD-064's added supplied-context check, while the original
citation-only observation and eleven current expectations remain unchanged.
One literal current fixture addition records M3 2/3 → 3/3. No new module/schema/
dependency/harness, private catalog or phone/routing/provider change. Dashboard
stays 32/64; [scope and remaining language/routing gaps](talabetak_candidate_baseline.md).

## Existing phone validator follow-up — 2026-10-31

Only `domain/models.py` gains runtime logic for strict bare international digits
and ambiguity refusal. Model tests stay in `test_order_draft.py`; intake provenance/
hold tests stay in `test_intake_grounding.py`. Five explicit current fixture entries
and existing baseline assertions record P2 5/10 → 10/10 while retaining all historical
observations/six prior current values. No new runtime module, dependency or harness;
standard tests use only the sanitized slice. README and [baseline record](talabetak_candidate_baseline.md)
describe known-region/ASCII/exact-digit bounds. Dashboard stays 32/64; uncited price,
routing/fuzzy limits, T006 and broader intake/geographic acceptance remain open.

## Company candidate evidence comparison — 2026-10-31

The confirmed-order background resolver supports candidate-specific Google lookups
using an existing supplied area reference, its name and the useful address context.
It can make distinct candidate lookups within the existing budgets. When the model
would finish unresolved with an uninvestigated uncertain candidate, code can request
one bounded follow-up and ask it to reconsider; validated unresolved checkpoints
survive optional technical failure. The model can report candidate assessments and
source references; conflicting selected-candidate assessments prevent resolved status.
These are model claims, not proof that similar Google and company names are the same
place. Company assignments, country/source checks and nonblocking uncertainty remain.

A real synthetic Marj probe searched the address, then the El Marj company candidate,
compared El Marj and Taanayel and remained unresolved, retaining a model-proposed
partial test assignment. This does not establish geographic correctness, broad live
accuracy, production mapping or real company integration. The earlier risk of a
landmark locality being treated as a delivery locality remains open. The playground
shows comparison explanations in live traces and exports; exports omit Google finding
summaries while retaining assessment metadata and references. Existing limits remain.


## Geographic response reliability and summary wording — 2026-10-31

An invented live probe captured a model response containing an initial valid clue
object followed by a premature lookup and finish. The resolver now accepts only the
validated initial clue object in the narrow allowed sequence, discards later actions,
and runs normal source, evidence and company checks. Conflicting clues, malformed
trailing actions and other invalid output remain rejected. Two real synthetic probes
exercised discarded premature actions and reached Google; both finished unresolved.
The change does not establish broad model-output or geographic accuracy.

The intake-only playground emits a fixed bilingual confirmation request when it first
presents a summary; it does not call the model to claim the order is already saved.
The intake instruction also prohibits premature saved claims. Other replies remain
model-generated. In the owner's prior run, El Marj was an initial address/company
candidate; Google located Cascada in Taanayel and the evidence-based company search
introduced Taanayel. The two test areas share BQA-WH1 but have different routes. The
mall's location does not by itself establish the delivery destination. A later live
end-to-end synthetic run remained unresolved but recorded the landmark locality
Taanayel; whether this partial locality is supported needs investigation. The old 8786
hang remains open; no real company integration or verified production mapping is claimed.


## Geographic relationships and gate evidence — 2026-10-31

Background resolution now records each area clue and its company candidate references.
A model may cite a returned geographic finding when it identifies a same-area or
broader-context relationship to a proposed area; explicit conflicts, uncertainty or
unsupported relationships prevent resolved status. Citations and company assignments
are structurally validated, not proof that the model's geographic interpretation is
true. A resolved model conclusion citing exactly one company area with one complete
applicable assignment can have missing branch and route filled from that assignment;
ambiguous assignments are not filled. Existing unresolved conclusions retain their
validated partial fields. The natural Google query asks where landmarks are and how
clues relate while preserving the original geographic query; country/source/attribution
checks and background behavior remain. No company policy or source truth is inferred.

In a real synthetic El Marj probe, Google returned a location-focused Cascada finding;
the result remained unresolved with El Marj and its test branch/route retained. A full
synthetic replay and another real probe failed before Google after two malformed model
responses. This is not proof of broad geographic quality or reliable live resolution;
the model can misclassify clues or misuse citations. The existing 8786 playground
hang remains unresolved. Test data and routes are not verified production authority.


## Clue-based geographic search — 2026-10-30

The synthetic background resolver requests source-bound address excerpts from the
model, checks each against the original or clarified address, and searches company
areas separately for broad and specific area clues. Existing classification-selected company
assignments remain authoritative within the partial test reference. Code preserves
all identified location-related excerpts together in Google text searches, excludes
classified non-location details, and rejects recognized floor-detail overlaps. It
keeps the saved full address unchanged. A bounded gate requests evidence for new or
unmatched specific-area candidates and prevents unsupported broad resolution. Model
classification and omissions are not deterministically verified; floor patterns and
spelling coverage are not exhaustive. No vector search is used.

The background Google connector now sends the contextual location text directly to
Grounding Lite and verifies country and attribution for each returned source; map
links retain their separate identity checks. Empty/invalid/foreign evidence is not
accepted. Evidence-assisted re-search retains existing mapping and assignment guards.
Identical repeated JSON actions are normalized; conflicting actions remain invalid.
The existing one-correction limit and nonblocking background failure handling remain.

A focused real model/Google probe and a full synthetic playground conversation both
resolved Tripoli/Dam w Farez to test area Dam Wal Farz and its TR05 assignment. The
saved invented address retained floor 3; the actual Google query omitted it. One
incorrect fuzzy candidate also appeared, and the live model needed one correction for
malformed JSON. These results do not establish broad geographic accuracy, complete
floor filtering, verified company policy or real Talabetak integration. No raw
Google summaries, customer identity or transcript were added to workspace records.


## Background geographic run tracing — 2026-10-30

The local synthetic playground now associates in-memory resolver traces with each
confirmed order. The inspector shows company candidates, parsed model actions,
validation failures, Google response shape and lookup status/reason, validated
Google summaries with source links, re-search candidates, final result and safe
diagnostics. This is observable execution, not private model reasoning. Traces
are bounded to 100 events and 128 orders per process and are unavailable after
restart or for earlier runs. Explicit exports include metadata and source references
but exclude Google finding summaries; routine diagnostics remain content-free.
No raw provider payload, credentials or customer-data retention is added.

Controlled application and host tests cover trace events, failure, isolation,
nonblocking trace-sink failure and export filtering. A live synthetic playground
order exercised real model/Google calls: Google returned an empty grounding response,
the trace displayed `ambiguous_or_invalid_grounding`, and the unresolved result
reached the simulated company. A separate probe scripted the first lookup, then used
live Google and model calls; it also showed the failure in the trace. These tests
prove inspection of those outcomes, not successful Google search or routing accuracy.
The owner permits continued testing spend; the configured US$10 reservation ceiling
is unchanged for this increment. Real company/channel, T001/T006, the stronger
resolver strategy and complete geographic acceptance remain open.


## Google-assisted company search — 2026-10-30

The confirmed-order background composition can now re-search the local company
reference using actual returned geographic findings. It keeps the original candidates,
adds bounded evidence-matched entries with trusted classification-selected assignments, and
passes the expanded snapshot through the existing checker and durable review before
synthetic submission. Google findings are clues, not company assignments. Existing
country/source validation, limits, budgets and unresolved fallback remain. No vector
search or production mapping authority is added. The model is instructed to request
Google when a more-specific named place is missing, but its choice is not deterministic.

Controlled tests verify the re-search and persisted snapshot. In real synthetic-place
probes, the model requested Google twice but the provider returned `invalid_provider_data`
with no usable findings; a direct repeat identified `ambiguous_or_invalid_grounding`.
Another model attempt exhausted its correction without a lookup. One earlier attempt
resolved the broad candidate without looking up the more-specific clue. The revised
prompt encouraged lookup in two probes but does not prove reliable enforcement.
Direct provider inspection found an empty structured response and empty text JSON.
A live successful evidence-to-new-company-area result and broad geographic accuracy remain open.
The existing partial owner-curated test reference, T006, real company/channel and
recovery limitations remain. Geographic ledger reserved $8.67564643 of $10 after probes.

## Broad price evidence repair — 2026-10-30

The intake prompt and existing one-correction host feedback now ask for the exact
price phrase and link an affirmative clarification back to its original source.
Source, amount, currency and conflict gates remain; the model still owns semantic
interpretation. A red-before host replay and two bounded real-model correction/
clarification replays passed. This does not establish broad language accuracy.
No vector search for now, per owner; resolver re-search remains unimplemented.
[Evidence and limits](price_evidence_repair.md).

## Resolver evidence-assisted re-search direction — 2026-10-30

Owner accepts seeking Google evidence when a plausible initial company-area match
leaves a more-specific address clue unexplained, then re-searching the company
reference. This is accepted direction, not implemented execution; vector search is
an unaccepted option, with local name/alias search recommended first. The new
synthetic export shows a separate unfixed price issue: broad full-message evidence
is rejected and “yes” repeats the same price question. See
[decision and observed failure](intake_retrieval_discussion.md). Existing company
and model limits and external-authority gaps remain.

## Intake confirmation and price repair — 2026-10-30

The intake-only prompt clarifies contextual “perfect” approval and exact current
intent/summary evidence. Currency-bearing proposed prices are normalized while
retaining exact source, amount and currency checks. A focused real-model probe and
negative controls passed; broad language reliability and repeated malformed-action
failure remain open. [Run diagnosis and retrieval discussion](intake_retrieval_discussion.md).
Resolver retrieval behavior remains unchanged pending discussion.

## Bounded grounding baseline follow-up — 2026-10-30

Existing `intake/grounding.py` adds only the full fragility badge, final-price label
and prohibition markers. Regressions stay in `tests/integration/test_intake_grounding.py`;
the existing baseline runner/unit tests compare historical observations with six
reviewed `current_baseline` fixture entries. No new runtime module or test harness.
All original fixture content/full-reference observations remain unchanged. Standard
pytest needs only the sanitized 11-area slice; private artifacts/reports stay ignored.
Product README/grounding guide and [before/after evidence](talabetak_candidate_baseline.md)
describe the three fixes and remaining phone/uncited-conflict/routing misses.
Dashboard stays 32/64; no broader workflow/geographic acceptance advances.

## Background inspection evidence corrected — 2026-10-30

The playground now reads saved background execution/job evidence for creation and
recording-send indicators. Geographic currency compares confirmed inputs separately
from added company context and validates the mapping version. Pending and uncertain
states remain explicit. No product workflow, application schema, retry or real-channel
capability changed. [Repair and exact storage/check timing](background_inspection_repair.md).

## Confirmed intake before background processing — 2026-10-30

The explicit intake-only synthetic composition now saves confirmed orders before
internal geography and combined order/result creation. It acknowledges WASEL saving
and records a later company-outcome notification. Address presence/text checks remain;
there are no geographic questions or calls before confirmation. Existing approved
retry/fallback bounds, durable creation claims and partial results remain. The new
job store is separate from application schema v5. Unexpected failures block for
investigation; notification recovery, amendments and real adapters remain incomplete.
[Implementation, focused live evidence and later work](confirmed_background_increment.md).
Earlier pre-summary geography descriptions below are historical/legacy composition;
this does not establish real Talabetak/WhatsApp operation or broad model acceptance.

## Revised target, no new files — 2026-10-30

The owner revised the target to confirmed-order saving followed by background
geography and a single Talabetak order/result handoff; unresolved results carry
supported partial fields for Talabetak operations, with no separate WASEL message.
Intake no longer challenges address detail or waits for geography. See [the decision record](core_order_intake_discussion.md#revised-intake-and-background-geography-direction--owner-2026-10-30).
No implementation or repository layout changed. Existing host and application
files below still implement the earlier sequence; background ownership, persistence
and integration placement remain to be designed.

## Offline baseline inventory — 2026-10-30

Application `tests/fixtures/talabetak_candidate_baseline.json` contains 96 sanitized
cases and the minimal 11-area/14-assignment routing slice. Tests live in
`tests/unit/test_talabetak_candidate_baseline.py`; reusable read-only measurement
is in `scripts/talabetak_candidate_baseline.py`. No `WASEL/src/` changes.
Workspace `experiments/routing-reference/talabetak_baseline.py` is the standalone
entry point for default slice or explicit full-reference evaluation. Originals,
raw extraction/images, source manifest and generated reports stay ignored under
`scratch/talabetak-orders/`; verified v7 and the 2,525-area JSON stay under
`scratch/routing-data/`. No private dependency is needed by standard pytest.
[The baseline record](talabetak_candidate_baseline.md) separates desired targets,
current gaps (badge/price wording, prohibition clips, foreign digits, conflicts and
fuzzy candidates), source corrections and draft authority. Dashboard stays 30/62.

## Connected synthetic playground submission — 2026-10-30

The existing playground now has an explicit `--synthetic-submission` opt-in.
Review-only remains the default, and existing running previews/sessions are untouched.
In this mode `OrderReviewer(SQLiteOrderReviews(...))` and
`OrderSubmitter(SQLiteSubmissions(...), PreparedSimulatorCreation(...))` share one
fresh isolated synthetic schema-v5 application database per server process. The
existing `SimulatedCompany` runs in process with its own existing simulator database;
no company/WhatsApp network client is composed. Complete checked reviews and submission
evidence persist; incomplete intake, messages and transcripts remain transient.
Generated databases remain ignored under `scratch/intake-playground/submissions/`.

Trusted current-summary confirmation automatically invokes the existing coordinator
once. The visible chat projects the exact English/Arabic `submission_reply`, including
official synthetic company numbers, rejection reasons, definitive failure, unknown/
unfinished outcomes and unconfirmed persistence. No final model reply is requested
after submission starts. Intake edits and test rechecking are closed by the existing
submission gate; use New conversation for another order. Failed sends or later display
failures never invalidate saved confirmation or confer resend authority. The manual
Show current state control reads this process's available evidence without creation,
send, lookup, polling, reconciliation or restart replay. Recording send status is
separate from company outcome and is not actual delivery evidence.

Verification is offline scripted host wiring, not new language/geographic accuracy
or company/channel delivery proof. Full application: 1,388 tests, Ruff lint/format,
11 README examples. Playground: 23 new submission cases plus 29 existing host cases,
54 existing fixture checks, Ruff lint/format; browser inspected bilingual output and
closed controls. No paid model/Google call, prompt/provider/budget/retry-policy change,
schema/table/migration, service/port/dependency, queue/worker/recovery framework,
amendment workflow or production code change. Prior live contextual-intake failures,
T001/T007 and unrelated paused work remain open. See
[startup, scope and evidence](connected_synthetic_playground.md).

## Search before further locating questions — 2026-10-30

Owner asks that the agent investigate the supplied place rather than repeatedly
request details. Export inspection confirms zero lookups across three turns; this
was skipped model tool choice, not a Google failure. The host now previews an
unresolved-address proposal and requires one read-only lookup when source clues
exist and their locating context has no attempt. Luna forms the query. It then
returns the final proposal from actual evidence; no automatic place selection or
completion. This supersedes optional search before another generic locating ask.

The existing three planning/six model-start bounds remain. A prior correction that
leaves insufficient planning space fails visibly, without an extra call. Context
fingerprints include country/address/map/distinct locating observations, not
unrelated fields or repeated source IDs. Empty/unavailable attempts do not cause
an unchanged automatic retry. Cancellation and already selected supported places
skip the handoff. No message taxonomy, budget/provider/transport-policy change or
new runtime module. The application prompt and experimental host/tests changed.

1,388 app tests, 29 host tests and 54 assertions verify bounded wiring. A focused
real address-only replay searched and returned one candidate without selection or
completion; full intake acceptance remains incomplete. Initial extraction,
question/selection meaning, saved-change wording and long-context completion gaps
from the prior increment are not closed by this fix. See
[exact evidence and limits](search_before_clarification_increment.md). Dashboard
scope remains 30/62; broad language/geographic items stay incomplete.


## Model-led contextual intake — 2026-10-30

The owner authorized this redesign with “ok, let’s go”. This supersedes active
fixed collection replies and narrow dialogue classification. Luna reads the
visible conversation, chooses read-only geography or source-evidenced changes,
and writes the reply from actual accepted results. `intake/tools.py` defines
lookup arguments and the active decoder. Code retains source/value/country,
completion and exact-summary approval checks. Model wording remains probabilistic.

At most three planning calls/two lookups run, with one local validation correction
inside that limit and the existing six-model-start ceiling. No transport retry,
model/provider, budget or company policy changed. Prior presented findings require
matching presentation IDs and current merchant evidence for selection. Selection
stores the supported map link but cannot finish an order or approve a summary.
Repeated references add no address text. Address changes clear selection metadata.
Legacy typed assessor/dialogue fields and reply helpers remain compatible but are
not active host dependencies. Final complete-order checking and integrated optional
submission/reconciliation remain; preview has no submitter and simulated company.

The 48 KB ceiling remains. Replies use full visible conversation and settled
state without duplicate planning exchanges or derived check-request/draft copies.
Semantic review factors repeated structures into lossless shared-value references,
retaining every source/history entry and the original input fingerprint. No silent
message truncation is used. Original ledgers, privacy/evidence/time/output limits
and the geographic final-reply guard remain.

See [implementation, actual live failures and limits](contextual_intake_increment.md).
Current offline result: 1,388 app tests, 21 host tests and 54 fixture assertions
pass, along with Ruff, eleven README examples, packages and dashboard structural
checks. The latest authorized seven-turn real replay **fails** initial retention,
question/selection semantics and completion/approval context size (57,110/66,274
bytes). No full live pass or reliable contextual intake release is claimed.
Conversational state exposes latest audit plus outstanding-field evidence; full
history stays with semantic review. Offline guards do not establish broad accuracy. Initial extraction, completion
interpretation and natural wording have failed in real attempts and stay recorded.
Broad language/geographic acceptance, production mapping authority, T001/T007 and
real channels/company remain open. Dashboard scope stays **30/62**.


## Current integrated intake-to-outcome scope — 2026-10-30

Owner authorized unifying completed intake and reconciliation on `main` in both
repositories and replacing per-prompt branching with sequential main development.
Application merge `9574f05` includes exact completed tips `bac8ab9` and `8291b2b`;
workspace merges preserve `fb256f4` and `6dfdf08` plus shared reservation history.
The dated branch-specific checkpoints below are historical evidence, not current
instructions to keep these completed streams apart.

The connection uses existing `SingleOrderConversation`, its complete readiness and
confirmation gate, `OrderReviewer` on `SQLiteOrderReviews`, and `OrderSubmitter` on
`SQLiteSubmissions` sharing one synthetic schema-v5 database. An optional submitter
automatically advances confirmation; intake closes once submission begins. A pure
English/Arabic `submission_reply` and existing-conversation `report` send actual
submission or explicit reconciliation outcomes through `MessagingPort`. Official
numbers, rejection reasons, unknown/failure, authoritative noncreation, unconfirmed
saving and found-case conflicts remain distinct. No tables/schema, services/ports,
background polling, menu/later-instruction/amendment workflows or core refactor.

Offline integration verifies actual SQLite and simulated company execution with
scripted interpretation; it does not establish new live LLM/company/WhatsApp evidence.
T001/T007, real-data disablement, paused geography and existing budgets remain.
The preview host remains review-only unless configured with a submitter. Report
attempt deduplication is in-process only; durable channel receipts/restart handling
remain the host responsibility. See `intake_submission_integration.md` for final
verification and publication references. The dashboard preserves broad live/menu
items as incomplete and tracks this synthetic connection separately.


Verified application `bac8ab9caf97141914c14005454b9b73dfc91d74` on cumulative `codex/confirmed-order-reconciliation`: 1,141 tests (64 new), Ruff lint/format, eleven README examples, offline packages/built-wheel demo and dashboard structural checks pass. Shared main remains separate; no new remote CI or live-company guarantee is claimed.

## Saved-found local application additions — 2026-10-30

The existing reconciliation domain, port, coordinator and SQLite adapter now support explicit `apply_saved_found` after a saved found/conflict. Two typed records describe the durable receipt and operation outcome. The receipt is optional JSON in the existing v5 row; no new table, migration, service class, store protocol, dependency or recovery infrastructure is added. New files are the offline `wasel_runtime/saved_found_application.py` demonstration and `tests/integration/test_saved_found_application.py`. Product README/reconciliation/submission guides document authority, exact compatibility, provenance, concurrency and write uncertainty. The runtime demo is synthetic support, not another production workflow.

Existing cumulative paired branches and independent repository roots are retained. Generated verification files remain ignored under task `scratch/`; other checkouts, independent intake additions/ownership and paused geography stay intact. [Scope/decisions and simplicity review](saved_found_application_increment.md), closing handoff and existing 28/60 dashboard carry the evidence. No PR, product-main merge or deployment.

## Branch consolidation — 2026-10-29

One cumulative order-work branch now replaces obsolete per-increment branch labels. All historical worktree folders/files remain; their retired clean branches are detached snapshots at the same commits. Published archive tags preserve every retired tip, including unique workspace review notes. Independent intake/source-price worktree and paused geography remain separate. See [archive/recovery and current refs](branch_cleanup_2026-10-29.md). Product structure and verification status are unchanged.


## Bounded reconciliation application additions — 2026-10-29

Verified application `a6457100d38283cba47571f1814a358ac36608b0`: **1,077 tests (67 new)**, Ruff, eleven README examples, offline packages and built-wheel demos pass. Full verification and publication details are in the closing handoff. Earlier pending-policy sections below are historical and superseded.

Isolated paired `codex/confirmed-order-reconciliation` branches retain workspace base `774b5fa`, application base `2b5b182`, intention `b88c056`, main reservation `9a44cf5`, inspected design `ce70578` and pre-product acceptance/intention `9dc5afe`. Original checkouts and intake work remain untouched; no main application integration is assumed.

New application files: `domain/reconciliation.py` (durable investigation and honest observation/persistence outcome), `ports/reconciliation.py` (atomic claim/evidence/case seam), `reconciliation/{__init__,coordinator}.py`, `memory/reconciliations.py`, schema v5 in `memory/database.py`, `wasel_runtime/order_reconciliation.py`, `tests/integration/test_order_reconciliation.py`, and `docs/order-reconciliation.md`. Product README/submission guide link the bounded operation and temporary safety restriction. Existing order/lookup/creation schemas, dependencies and reserved intake/reviewer/geography source are unchanged.

One new table retains the original execution snapshot, lookup actor/context/request, result/interruption and case-application provenance. Creation journal/attempts remain immutable. Runtime demos use temporary synthetic files and actual loopback services; generated test/build artifacts stay ignored in the task workspace's `scratch/`. Dashboard adds only bounded lookup (28/60); broad recovery remains incomplete. A separate safe-recovery protocol is future work, not a permanent prohibition on interrupted/denied/inconclusive investigations. Final verified evidence and SHAs are in the closing handoff.


## Bounded reconciliation reserved; policy pending — 2026-10-29

Isolated sibling `WASEL-reconciliation-workspace/` and its independent `WASEL/` worktree use paired `codex/confirmed-order-reconciliation` branches, based on workspace `774b5fa` / application `2b5b182`. Original checkouts are preserved. Workspace main reservation `9a44cf5` and task intention `b88c056` precede substantive design. [Scope/proposals](confirmed_order_reconciliation_increment.md) reserve new reconciliation modules plus narrowly necessary SQLite changes, runtime demo/tests and documentation; no product file has changed. Existing intake/geography owners remain separate. Proposed file names/layout are not implemented inventory.

## Confirmed-order first creation attempt — 2026-10-28

Actual application additions on isolated `codex/confirmed-order-submission`, based on completed reviewer `ecb8765`: `src/wasel_core/domain/submission.py` (frozen execution and observed/durable outcome), `ports/submission.py` (pure preparation/execution and atomic store seams), `submission/{__init__,coordinator}.py`, `memory/submissions.py`, schema v4 in `memory/database.py`, `src/wasel_runtime/simulator/submission.py` (exact synthetic preparation through the existing creation port), `src/wasel_runtime/order_submission.py`, `tests/integration/test_order_submission.py`, `docs/order-submission.md` and product README updates. No dependency change or reserved intake/reviewer/geography edit. The existing immutable journals/attempts/cases and metadata audit are reused; only one per-draft execution table is added by explicit migration.

The coordinator loads exact saved review evidence, atomically claims before dispatch, freezes request/reference/actual parameters, runs one create and atomically saves matching outcome/case/number. Existing claims never dispatch again. Unknown commits and accepted-result persistence failure remain explicit; interruption/restart cannot blindly resend. 53 new integration tests and all 1,010 tests pass, with Ruff. Actual synthetic company and durable storage, hard process stops, concurrency, HTTP bytes/lost replies and write uncertainty are exercised. Exact SHAs and final package/documentation verification belong in `team_handoff.md`.

Workspace base is published reservation `f3830a9`, avoiding unrelated unmerged review packs. The original workspace/application checkouts and separate intake/source-price worktree remain preserved. Runtime files live only in the independent application; planning/dashboard/intentions/handoff stay here. New generated verification/build artifacts remain ignored under the task workspace's `scratch/`. Dashboard 27/59 adds synthetic first-attempt execution only; lookup/reconciliation, live adapters, later instruction queue, amendments, T001/T007 and paused geography remain future/unresolved. These current additions supersede earlier creation-execution omissions, not their historical evidence.

## Bounded intake grounding — 2026-10-30

Application `intake/grounding.py` adds finite Decimal/fragility interpretation and raw occurrence/negation checks through existing `state.py`/`check_evidence` field holds. `tests/integration/test_intake_grounding.py` adds 63 offline regressions; `docs/intake-grounding.md` lists exact supported forms and limits. Existing coordinator and schemas remain; there is no separate delivery-instruction field or intake service. Workspace host fixture citations/hold assertions are updated without live execution. Existing checkouts are preserved; linked `WASEL-intake-workspace/` checkouts reuse the cumulative remote intake branches. [Evidence and handoff](intake_grounding_increment.md); dashboard remains 27/59.

## Address conversation repair — 2026-10-29

The confirmed saved-question/repeated-confirmation regression is repaired in the cumulative intake increment. Adequacy evidence and questions remain observations; only accepted field changes or explicit source-evidenced address_statements add delivery facts. The existing proposal now classifies place_question/cannot_identify using current-message evidence. The assessment request binds that dialogue kind; its result adds code-derived candidate descriptions/map links from known findings. Questions cannot grant sufficiency. Collection replies answer the place question from those findings and ask an alternative locating clue after inability, preserving actual-change acknowledgements and all completion/check/approval gates.

Collection-only Google grounding now requests locating information while retaining unchanged grounded summaries, verified source/country binding and existing budgets/HTTP limits; full routing query behavior stays unchanged. Existing ports/modules compose this repair, with no new external API, model selection, retry policy or company rule. Fresh final preview 8776 preserves 8774/8775 and older sessions. Final evidence, failed/limited probes and publication pairing are in [address conversation repair](address_dialogue_repair.md). Dashboard remains 27/59; broad extraction/language/geographic accuracy, T001 and live company/channel/submission remain incomplete.

## Address collection improvements — 2026-10-29

The four owner-approved collection improvements are implemented on the cumulative intake branches: retain source-evidenced address clarification and uncertainty; acknowledge only actual stored changes; assess partial addresses with bounded model/Google evidence before complete-order readiness; ask naturally for explicit completion. This supersedes deferral of the narrow landmark/collection fix, not broader intake/geographic acceptance. Original address and chronological source observations remain. Partial assessment has no fabricated complete order, weight/service/routing decision, company validation or confirmation authority. Complete-order checking/summary still requires all required details and explicit completion. Route policy, original ledgers/limits and simulated company checks remain unchanged.

New modules: `domain/address_assessment.py`, `ports/address_assessment.py`, `geography/address_assessor.py`, `intake/replies.py`. The coordinator binds assessment to current address/map/country/observations, rejects stale results and supplies it to semantic review. The runtime composes existing provider/ledger infrastructure. The workspace host injects this port and displays assessment separately from complete-order routing; code owns collection/update save wording, while pure-review model replies remain. See [implementation evidence and limitations](address_collection_increment.md).

Verification: 1078 app tests, 14 host tests, 51 existing fixture assertions, Ruff, eleven README examples and source/wheel builds pass. Bounded actual Luna/Google replay retains the later locality, asks grounded questions before completion and produces no premature summary/checks. Failed attempts and variable candidate quality remain explicitly recorded; no broad accuracy claim. Fresh preview 8774 preserves 8773 and other prior sessions. Dashboard stays 27/59; broad acceptance, T001, company/channel/submission/deployment remain incomplete.

## Current all-Luna deployment — 2026-10-29

Intake, natural replies, semantic audit/backup and configured geographic reasoning now use GPT-6 Luna/Azure. New geographic endpoint settings select max_completion_tokens and reasoning none; original ledgers/routing rules remain. Historical Gemini settings and old running previews are preserved, not active defaults. Final preview: http://127.0.0.1:8773/. Application b54a368; scoped reservation 46818f1 / intention d69e6db.

1051 app tests, 12 host tests, 51 assertions, lint/format, eleven README examples and builds pass. Real normal/heavy geography, semantic review and missing-weight continuation exercised; the latter succeeds within five starts after explicit continuation instruction clarification. Long correction context still can hit the existing 48 KB guard. This is bounded wiring evidence, not broad language/geographic acceptance. Full evidence/cost checkpoints and failed-probe limits are in the current team handoff. Dashboard remains 27/59. Company checks remain simulated; no main integration/deployment.

## Bounded Luna intake preview — 2026-10-29

Workspace host now supports Luna Chat Completions tool calls with explicit reasoning effort none. Owner-authorized Luna/Azure preview 8771 successfully challenges the invalid phone and incomplete address in the exact supplied message. This is a local model experiment using existing configuration, not a product/default/geographic-model change or broad acceptance. Twelve host tests, 51 fixture assertions and Ruff pass; application e998beb and dashboard scope/status 27/59 remain unchanged. Full evidence, budgets and preserved-session limits are in the current team handoff.

## Historical local geographic/intake integration — 2026-10-29 (weight policy superseded)

**Historical weight policy; superseded on 2026-10-31 by [explicit classification](parcel_service_classification.md).** Application additions: `src/wasel_runtime/routing_reference.py` validates/retrieves local candidates and selects eligible service; `intake_geography.py` composes actual geographic dependencies; `examples/routing-intake.toml` selects local data/settings/policy. `wasel_core/intake/state.py` adds configured required-weight/context injection, with affected instructions/tests and `docs/routing-intake.md`. Generic draft weight stays optional. Geographic HTTP dispatch supports the host's parent-call guard.

Workspace `experiments/intake-playground/` now supplies explicit `--routing-settings`, current geographic diagnostics/source attribution, shared call counting and `live_routing_probe.py` using preserved development inputs. Private JSON/audit/XLSX, ledgers, builds and temporary environments remain ignored under scratch/application local data. No company catalogue, credential or customer transcript is committed. Preview 8770 preserves older owner sessions. Clean merge `831d3ea` reconciles geographic code with intake; product-main/submission branches remain separate.

These current results supersede earlier unimplemented/pending-answer descriptions for this bounded scope. [Evidence, costs and limitations](geographic_intake_integration.md) distinguish actual model wiring from broad language/geographic acceptance, verified production mappings, T001 and live company/channel integration, which remain incomplete. Dashboard remains 27/59. Task-branch publication is separate from main integration/deployment.

## Historical reference preparation checkpoint — 2026-10-29

`experiments/routing-reference/` now contains generic Python curation/verification, sanitized unit cases, an artifact-tool XLSX exporter and instructions. The company-derived independent JSON working copy, source-lineage/exclusion audit, one-sheet XLSX review export and previews live only in ignored `scratch/routing-data/`; neither source nor derived private data is committed. The prepared reference has 2,525 areas / 2,661 normal/bulky assignments, using owner-selected exclusions and numeric-minimum route overrides. At preparation, application runtime was unchanged; the current integration above now uses this curated reference instead of the workbook. Production data/API authority remains open.

## Supplied route reference analysis — 2026-10-29

**Historical weight policy; superseded on 2026-10-31 by [explicit classification](parcel_service_classification.md).** `latest/talabetak_route_data_analysis.md` records structural findings and a later owner-reported routing clarification. `latest/core_order_intake_discussion.md` records the current one-normal/one-bulky Beirut rule, one-route outside-Beirut rule, bounded Achrafiye assignments and owner-authorized provisional total-order >10 kg bulky test rule. The threshold is a future replaceable company-policy setting; no runtime configuration, schema or input contract was changed. The private XLSX and Excel lock file remain local, untracked inputs; no raw export, company-data import or application layout change was made. T002/T006 retain exact external rules, corrected mappings, Beirut scope, and IDs. The owner now requires valid total weight during all order intake, asking when missing/invalid; this intended policy is unimplemented and does not change the optional runtime schema. Geographic implementation/evaluation remains paused.

## Accepted sequencing: Stage 3 planning with Stage 2 gaps deferred — 2026-10-28

Owner agrees to move toward Stage 3 while recording and resolving the remaining Stage 2 gaps later. This is a sequencing decision, not Stage 2 completion or production acceptance. Current single-order local workflow remains implemented with hardening/acceptance pending. Defer the generic-landmark clarification/reviewer fix, broader owner-authored incomplete/conflict/correction/language tests, eventual real geographic composition after the pause, T001 incomplete-input retention and later model evaluation (latency, cost, accuracy and other relevant metrics). Minor duplicate summary/approval wording and portable optional-field deletion remain recorded gaps. Broader Stage 2 work, including batch intake and company submission/recovery, is not completed by the single-order slice.

Stage 3 in the current plan means pickup coordination, not company order submission. Begin with scope/contract discussion using explicitly supplied or simulated company orders, pickup context and recipients. A local merchant confirmation is not proof of company creation or pickup readiness. The plan's assumptions about ready-order search, status/time windows, pickup address and branch/CS notification require agreement and external capability verification before implementation; no company rule, API or delivery guarantee is inferred. Keep live WhatsApp/company integration excluded until separately agreed. Preserve the separate confirmed-order submission owner/reservation f3830a9 and geographic pause. No competing product implementation or branch merge is authorized by this note. Deferred acceptance gaps must be revisited before claiming complete/live readiness.


## Semantic reviewer local implementation — 2026-10-28

Application `31ac53f5bf5d4b8834d0831021422acd1c654bea` on `codex/single-order-intake` implements the agreed read-only full-context audit before summary/new confirmation, every later reply, exact source/input binding, one intake repair/re-review and persistent semantic holds. Missing backend/local guards stop processing. The host permits one shared technical-failure backup, keeps outage status internal and allows normal merchant confirmation only without unresolved findings and under existing code/check/summary guards. Genuine no-op replies retain business revision/timestamps.

Runtime files: `intake/semantic.py`, `semantic_instructions.md`, updated `review.py`/`instructions.md`, plus `tests/integration/test_semantic_intake.py`. The workspace host maps verified route/token/reasoning capabilities and exposes model/route configuration: current Gemini/Google primary and provisional GPT-6 Luna/Azure backup. Cohere failed three bounded attempts and is superseded; Haiku and DeepSeek were discussed but not selected/called. Six calls maximum, normally three when reviewing, 2,400 output tokens, configured 35-second HTTP timeout and US$0.36 reservation headroom under the existing US$2 total. No new spending allowance.

Evidence: 40 connected intake tests (15 semantic additions), 333 affected application tests with geographic executor composition deselected, 9 host tests, 51 host assertions, Ruff, eleven README examples and source/wheel build pass. Both real reviewers passed the same three preserved unchanged/price/negation controls. Primary connected approval/acknowledgement/city-only probes and actual GPT backup approval with a scripted primary-review outage pass. This is narrow control/wiring evidence, not broad Arabic/English/Arabizi accuracy, live integration or independent acceptance. No transcript saved. Ledger checkpoint: US$0.477428450 committed/reserved, US$0.237428450 reported, US$1.522571550 remaining; 52 calls, four unknown-cost holds (two historical, two new HTTP-400 attempts). Raw Intake still proves traceability rather than semantic truth; future model review can still miss errors or raise false alarms.

Reservation `f7b47a4` was published on shared workspace main before app edits, extending intake ownership without overlapping separate submission. Task branches are published, not merged into application main or deployed. New preview `http://127.0.0.1:8769/` preserves old in-memory previews at 8766/8767/8768. T001, owner-authored broad language acceptance, portable optional-field deletion and real company/channel capabilities remain open. Geographic code/providers/prompts/evaluations and submission/recovery are unchanged. Dashboard stays 27/59 and only the narrow local composition is green.

## Bounded independent review: two open readiness findings — 2026-10-28

The independent plan chat published a bounded alignment review at workspace branch `eced926`, reviewing original application `6c8c784`. Its existing offline probe was read and rerun against current application `446180d` without modifying source or invoking a model/network. One unchanged reference control passes; **two deliberately bad proposals still reach ready state**: price `999` cites source `18.4500`, and a clipped negated fragility phrase permits `fragile=true` although the reference is false. Expected probe exit 1 confirms these findings remain open. These are validation negative controls, not observed LLM failures or an error rate. The copied probe stays in ignored scratch; the separate plan branch/experiment is not merged.

Current status is local invented-data wiring, not source-grounded intake acceptance. The published type/coercion fix does not address these mismatches. A proposed next hardening step would check supported numeric/negated-fragility interpretations against source and hold unsupported/ambiguous forms for clarification. The owner answered “did not get it”; this is a request for explanation, **not approval**. No such hardening is implemented or new normalization policy assumed. Exact source checks and their language/clarification limits need agreement. Final independent review/acceptance remains open; T001 and geographic pause remain unchanged. See single_order_intake_plan_reconciliation.md for evidence and scope.

## Strict proposal decoder follow-up — 2026-10-28

Application `446180d` on `codex/single-order-intake` supersedes `6c8c784` as the current independent-review target. Strict scalar proposal types now reject floating-point tool arguments before integral coercion can bypass exact-amount checks. Three real decoder regressions fail before the fix and pass afterward. Current local evidence: 25 connected/318 affected application tests, 51 host assertions, Ruff, eleven README examples and source/wheel build pass. No prompt or supported string-valued tool-schema change and no new paid/geographic call. Earlier CI evidence belongs to `6c8c784` unless a newer run is cited.

This repairs the reproduced decoder bug, not the wider source-normalization, decimal-scale derivation, correction/reference/negation or full extraction-binding gaps documented in single_order_intake_plan_reconciliation.md. Independent review remains pending; broad language intake and T001 are not complete. The local preview is for invented-data testing, not company submission. Dashboard 27/59 remains a narrow composition checkpoint.

## Independent plan reconciliation — 2026-10-28

New shared coordination `c3ab2a4` assigns the plan chat independent review and identifies plan `16d2613`, missing from our recorded pre-implementation reconciliation. Application target `6c8c784` and paired workspace checkpoint `88c6cfe` are now published. See [criterion comparison](single_order_intake_plan_reconciliation.md). This is the implementation owner's assessment; independent review remains pending. Shared-main coordination is preserved; the separate plan/experiment branch is not merged.

The comparison identifies substantive open source-to-normalized-value/decimal-scale validation, old/new correction chains, same-message ordering evidence, reply/negation checks, omitted semantic conflicts, full extraction-input/proposal binding and optional model-field clearing. Current substring evidence proves traceability only; preserving the model's exact decimal text does not prove it preserved the merchant's representation. The local serialized turn/check/review guards and narrow wiring tests do not establish these broader guarantees. The newer owner-approved natural confirmation behavior supersedes the plan's older approval deferral. No new product code, paid calls, company rules or geographic work is included in this reconciliation. T001 and broad language acceptance remain incomplete; dashboard 27/59 continues to mark only the narrow composition complete.

## Single-order application integration — 2026-10-28

Application `6c8c784` adds `src/wasel_core/intake/{state.py,review.py,instructions.md,__init__.py}`, `memory/transient_reviews.py`, `tests/integration/test_single_order_intake.py` and `docs/single-order-intake.md`. The application owns allowed proposals, partial updates, supplied trusted defaults, readiness, check/review composition and exact-summary approval guards. Existing canonical/check/review contracts and SQLite review adapter remain unchanged.

`experiments/intake-playground` is now the local model/UI host and labelled supplied-service wiring, with a thin simulated-account factory instead of a second intake implementation. It loads the application prompt directly. `workflow.py` supplies invented geography/company reports and recording messaging; `live_probe.py` runs explicitly enabled paid wiring probes using owner wording and an existing structured fixture. Generated files, transcripts and budget ledger remain excluded; user conversations/partial reviews stay in memory. No geographic/provider/prompt/evaluation file was changed. Product and experiment guides identify remaining language/retention/live-integration gaps.

## Acknowledgement correction — 2026-10-28

The workspace intake experiment now compares settled order state before advancing its revision/timestamp. Successful acknowledgements and unchanged details retain accepted provenance and the exact checking request; every proposal still appears in the trace. Real corrections, completion changes and unresolved holds still update state. Temporary interpretation-pending gates remain separate: an unprocessed/failed turn blocks readiness, and successful processing recomputes it. 51 offline assertions and Ruff checks pass; the new fingerprint regression failed before the fix. No prompt change, paid call, geographic evaluation or application edit. Application remains 6f2d275; production intake remains incomplete. The old in-memory preview is preserved; corrected source needs a fresh server process.

Owner accepted the next product scope: intake → automatic checks with labelled simulated services → existing full-order review/confirmation, without company submission. Submission/recovery is a separate increment requiring agreed failure behavior. Company access/capability requests will be derived from tested contracts; actual company support remains unverified. Confirmation interpretation/authority is being clarified before product edits. T001 and real incomplete-input retention remain pending. This acceptance does not declare integration implemented.

## Local intake conversation experiment — 2026-10-28

The owner requested an interface to type invented merchant messages and try combinations instead of prewriting conversations, and approved the existing selected OpenRouter endpoint under the separate US$2 intake ceiling with ZDR/no fallback. experiments/intake-playground now provides a local loopback chat, actual one-tool proposal/reply model loop, code-owned partial updates/readiness, source references, invalid-correction holds, current-state/issues/tool inspection, reset and explicit browser export with owner notes. Incomplete conversation content stays in memory; persistent scratch budget metadata has no transcript. This is a workspace experiment, not application source or a completed production-intake increment. T001 remains unresolved.

CanonicalOrderDraft and OrderCheckRequest are reused unchanged. The optional supplied-check control runs the existing OrderChecker with labelled local invented geography/company results; no geographic/company network request or order creation occurs. No paused resolver/provider/prompt/evaluation file was changed or run. Separately owned structured review and span-grounding work was not copied or merged.

Verification: 41 offline assertions with existing structured fixtures, Ruff checks, browser-script syntax, a narrow-screen UI review and two completed actual model proposal/reply wiring probes using the same owner-supplied Beirut text. Two initial HTTP-400 requests preceded schema/request simplification; four subsequent calls completed two proposal/reply turns and asked for destination detail. Known usage US$0.00629325, two failed calls' usage unknown, US$0.12629325 committed/reserved after reconciliation, US$1.87370675 available at this checkpoint. Separate ledger: ignored scratch/intake-playground/usage.sqlite3; geography ledger untouched. No held-out or broad NLP acceptance, desktop visual QA, real-data permission, company validation parity or production completion is claimed. Actual screen-reader behavior remains untested. Product README reviewed; no application behavior or setup command changed. Dashboard intake/correction items remain white; only their evidence references the experiment.

See experiments/intake-playground/README.md for exact commands, limits and current-source verification scope. Workspace publication is on codex/single-order-intake-discussion, not shared-main integration. Application remains 6f2d2757c8c1449e45975b6e225e651d7f9f232b. Intention f63fb2a preceded implementation; read the final workspace commit SHA from Git.

## Intake address clarification — accepted 2026-10-28

Accepted intake guidance, 2026-10-28: expect an identifiable city/town/area plus useful detail locating the intended destination within it. A specific landmark, building or useful directions may substitute for a named street. A named street is not mandatory, and component presence alone does not prove adequacy. Do not require separately entered address fields or an exact building in every context. Question broad/ambiguous addresses; ordinary adequacy means enough detail to attempt geographic checking, not verified existence or deliverability. The explicit-no-more-detail fallback remains separate. Assess this contextual judgment using owner-supplied conversations and real LLM tests, not invented company requirements.

The owner requires the intake agent to question an address too broad or ambiguous to identify the intended delivery destination. The owner's example is "Beirut" alone. Nonempty address text and nonblocking geographic uncertainty do not justify silent readiness. Intake communicates with the merchant; the resolver only returns findings. Missing internal branch/route assignments alone do not require a merchant question.

Owner accepted the fallback on 2026-10-28: after the agent asks for useful destination detail, an explicit merchant statement that no more useful detail is available allows progression with the unresolved address and operations-review flag. Tell the merchant that the address remains insufficient; do not imply company acceptance or completed operations delivery. Silence is not this statement. No arbitrary attempt cap or silent fallback is accepted. This qualifies older blanket no-clarification wording. See core_order_intake_discussion.md and single_order_intake_spec.md. This is accepted future behavior, not implementation or company evidence. Geographic code/providers/prompts/evaluations remain paused; development uses supplied/simulated results. No product behavior, README capability, tracked item inventory or dashboard completion changed.
## Reusable workspace experiment — 2026-10-28

The workspace task comparison and main consolidation are recorded in [PR #1](https://github.com/haf330/WASEL-workspace/pull/1), preserving main's geographic pause. Only workspace files are included. The application task remains `ecb8765`, separately published from application main `03fb2e6`; no application file or branch changed during this integration.

`experiments/stage2-span-grounding/` contains the offline prototype, the original 30 synthetic Lebanese intake cases, 12 additional conversations and 117 proper prefixes, a candidate evaluator, two pytest modules/runner and a portable README. It imports the unchanged application source from `WASEL/src`. Generated reports, input/schema exports and test temporary files go to ignored `scratch/stage2-span-grounding/`; environments and original scratch copies remain local. This directory is experimental workspace material, not application source or an alternative product checkout. `latest/workspace_intentions.md` records the standing intention-commit rule and this preservation task. No application layout or whole-project completion count changed.

## Stage 2 checked WhatsApp order review/confirmation — 2026-10-27

Application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf` is published on paired `codex/order-review-confirmation` task branches, based on application `03fb2e6` / workspace `d66dea0`. Reservation `70f3b7f` and clarified scope `6014b2e` were published on workspace main before product edits. Shared main integration is not claimed. Stage 1 live verification and resolver/provider work remain separately owned; neither was changed.

`OrderReviewer` accepts one complete WhatsApp request/matching checking result and trusted recipient/conversation. It sends a deterministic ordinary full summary through the existing messaging port, including exact price/currency and supplied optional details without internal routing. A trusted unambiguous approval correlated to the exact stored summary establishes presentation and approval together; separate read/display receipts are not mandatory. Delivery/acceptance alone never confirms. Structured synthetic events establish neither language interpretation nor message delivery/human viewing. Company website confirmation remains company-owned.

`OrderReview`, `ReviewKey`, `SummaryReply` and `OrderReviewStore` are new records/seam; `SQLiteOrderReviews` persists latest complete review state with revision comparisons and atomic metadata audit. Explicit schema v3 migration adds one table and preserves prior records. Existing databases require explicit `db-upgrade`. Real-data storage remains disabled. Explicit invalidation survives restart; only new checker execution can install checks through the workflow after invalidation. Caller/integration owns reporting external staleness and dependencies own actually current evaluations. No expiry or caller-supplied freshness timestamp is invented. Unchanged business approval survives geography/context refresh but its use remains gated on matching nonblocking checks. Business corrections clear approval/summary, recheck and require a new full summary and approval.

Failure handling: blocking/invalidated checks and uncorrelated replies are explicit refusals; geographic uncertainty stays nonblocking. Save summary association before sending; unknown/interrupted sends never automatically resend. A trusted exact correlated reply can settle an unknown send acknowledgment. A definitive failed send can be explicitly attempted once again with a new message; there are no hidden retries. Concurrent invalidation/correction prevents stale in-flight writes. Cancellation/programming errors propagate and leave checking invalid. Existing storage conflict/unavailability/corruption/unknown-commit categories remain distinct; audit/state writes are atomic.

Verification: 67 new integration tests pass, covering existing checker/company HTTP, recording messaging and actual SQLite restart, corrections, binding, migration, concurrent revisions, rollback and lost acknowledgment. Runnable `python -m wasel_runtime.order_review` demonstrates restart gating and optional complete price correction in temporary synthetic state. All 957 tests, Ruff lint/formatting, eleven README examples and offline source/wheel builds pass locally; [remote run 40577362622](https://github.com/haf330/WASEL/actions/runs/40577362622) passes Python 3.12/3.13 checks and package builds for this exact application SHA. Dashboard **26/58** splits completed structured review from unimplemented natural-language conversation; source/export regenerated and structurally checked, without visual browser QA.

No collection, incomplete retention, free-text/LLM interpretation, live WhatsApp integration, creation/recovery, batches, framework or replacement architecture is added. Confirmation evidence is for the later automatic-submission workflow, without an additional merchant submission step. T001/company integration/retention gaps remain open. Reconciliation remains cancelled and archived insights add no scope. The historical learning map remains pinned to `51a9afb`.

Current review additions: `src/wasel_core/domain/{order_review,order_summary}.py`, `checking/review.py`, `ports/order_review.py`, `memory/order_reviews.py`, exports and the v3 migration in `memory/database.py`; `src/wasel_runtime/order_review.py`; `tests/integration/test_order_review.py`; `docs/order-review.md` and the product README. Existing checking fixtures are reused. No resolver/provider source or original order/confirmation schema changed.

## Stage 2 shared complete-order checking — 2026-10-27

Integrated application `03fb2e61510b744e8efb06b73d97ce790b79d8c0` on shared `main`; [GitHub run 40556437561](https://github.com/haf330/WASEL/actions/runs/40556437561) passed Python 3.12/3.13 checks including package builds for this exact SHA. Both completed task branches were integrated by fast-forward on 2026-10-27; workspace integration closure is in `team_handoff.md`. No source/layout changes accompanied integration.

New application files: `src/wasel_core/domain/order_checking.py` (immutable complete request/result, exact-input matching and derived gates), `src/wasel_core/checking/{__init__,orders}.py` (existing-port coordinator), `src/wasel_runtime/order_checking.py` (explicit synthetic loopback demonstration), `examples/order-checking/{request,resolved,unresolved,failed}.json` plus fixture README, `docs/order-checking.md`, and `tests/integration/test_order_checking.py`. Domain exports and product README are updated. No dependency, existing schema, resolver/provider or simulator-module change is made.

The coordinator accepts established context, invokes geography then WhatsApp company validation, and preserves the company-owned portal/warehouse path. Full-request binding includes supplied company definitions; matching findings and nonblocking geographic partial results survive company failures. Invalid returned reports become safe bound failures; cancellation/programming exceptions propagate. The demo creates/discards temporary isolated synthetic state and uses the existing HTTP client/server. Scripted/replayed geography is not live reasoning evidence.

Verification: 890 tests (50 new), eleven README Python examples and Ruff lint/formatting pass locally. Stage 2 collection/confirmation/creation and live integration remain unimplemented; Stage 1 live acceptance stays reserved elsewhere. Published reservation `8c1ba99` precedes product edits on paired `codex/shared-order-checking` branches, based on integrated application `7e3f0ca` / workspace `9f3b1ef`. Dashboard source/export now separate the completed checking increment from correction conversations: **25/57**, structurally verified without new visual browser QA. The older inventory below remains historical; these files are additional current application files.

## Simulator text portability correction — 2026-10-27

Application `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b` on `codex/fix-simulator-utf8` changes existing `src/wasel_runtime/settings.py`, `simulator/fixtures.py` and `__main__.py` to use explicit UTF-8 file reads and ASCII-safe console JSON. New `tests/unit/test_runtime_encoding.py` covers four Arabic input boundaries and an actual `sim-scenarios` command on legacy stdout. All five regressions fail before the correction and pass afterward; the full suite passes 840 tests, eleven README examples and Ruff checks. README documents the file/output format. No package, dependency, layout, domain or permission contract changes. Reservation `0a5dfef` preceded implementation; this task branch includes the earlier geography fix and awaits main integration.

## Stage 1 code checkpoint — 2026-10-27

UTF-8 correction — 2026-10-27, application `fff658228075a19a6a8eed8f260cf6f6c3f21e1f` on `codex/fix-geography-utf8`: `src/wasel_runtime/geography/{cli,settings}.py` explicitly reads UTF-8 text and writes UTF-8 reports; console JSON preserves values through ASCII escapes. `tests/unit/test_geographic_cli_encoding.py` adds five offline regressions for legacy file/console encodings, and the existing reference-suite test reads its UTF-8 fixtures explicitly. Verification: 835 tests, eleven README examples and Ruff checks pass. Product `docs/geography.md` and README describe these boundaries. No package/dependency/layout or domain contract changed. Reservation `47e2737` preceded implementation; this task branch awaits integration into shared `main`. The separate live-verification reservation reports credentials supplied; Stage 1 live acceptance remains incomplete.

The owner explicitly said “implement” after settling the Stage 1 discussion. Reservation `1a6c3bd` was published before product edits, from application `f800d39` and workspace `c9a90b7`. The resolver, OpenRouter/Google connectors, configurable execution limits, durable shared US$10 usage reservations, safe diagnostics and local resolve/screen/evaluate tools now exist. Existing geographic request/result/port contracts remain unchanged. `httpx` is the only added runtime dependency.

Local verification: **830 tests**, Ruff lint/formatting, eleven README Python examples and offline sdist/wheel build pass. New checks cover the real execution code with controlled HTTP responses, SQLite concurrency, cancellation, output correction, retry/deadline/call ceilings, input preservation and incomplete-report rejection. They do **not** establish live LLM reasoning or Google behavior. The owner confirmed that API keys are not yet available and requested exact setup requirements; see `WASEL/docs/geography.md`.

Stage 1 remains **incomplete**. Both keys, actual model/provider screening, live country/link/endpoint/privacy/attribution checks and independent review/expansion of held-out reference cases are pending. Shipped fixtures contain three screening and 32 final starter cases with synthetic company mappings; review flags remain false. No paid calls ran. Company data authority/applicability, T001/real retention and T002/T006 remain open. No intake/submission/channel workflow, company-data loader, production rollout or cross-evaluation cache was added. Future caching remains recorded behind replaceable dependencies, without a dormant implementation.

Dashboard remains **24/56**: geographic reasoning and provider items stay white because required live verification is absent. Source/export are regenerated and checked structurally; no visual browser QA is claimed. The older Stage 0 checkpoint below is historical evidence, not the current Stage 1 implementation inventory.

## Verified Stage 0 baseline — 2026-10-27

The accepted Stage 0 foundation is implemented, verified and published at application `f800d39c1c08e8b0c4b74821f4efb3c5e35eb74f`. [GitHub checks](https://github.com/haf330/WASEL/actions/runs/40409657037) passed on Python 3.12 and 3.13: each job passed 710 tests, lint/formatting, eleven README examples and the sdist/wheel build. The earlier GitHub workflow-permission blocker was resolved after the owner refreshed access. This completes the accepted synthetic foundation; it does not establish live-company or LLM behavior.

All 100 answers are in `stage_0_completion_discussion.md`; question 100 confirms answers 21–30. Implemented scope: existing order/geography/case/account/validation/creation/lookup/storage contracts plus complete transient batch/single inputs, delivery-problem records, status/custody reads, plain-text messaging/delivery records and policy/memory interfaces; strict immutable TOML settings; synthetic SQLite cases, conversations/messages, receipt deduplication, audit and request/attempt journals; explicit lifecycle/admin commands; modular synthetic company with persistent state and loopback HTTP/client; local integration/package checks. Existing order/case/company contract schemas remain intact.

Verification: **710 tests**, eleven README Python examples, Ruff lint/format checks, an offline locked clean install, sdist/wheel build and installed-wheel imports/tests pass. Tests exercise actual SQLite restart/concurrent writers/migrations/corruption/lock/unknown commitment/rollback, and actual loopback HTTP loss after creation, delayed visibility, current fake permissions, protected/unprotected duplicates and result binding. Local HTTP checks needed socket permission. No real company, WhatsApp or LLM call ran. No LLM-powered behavior was implemented; real LLM evaluation remains required for Stage 1/2 reasoning.

Runnable Stage 0 uses invented data only. `real_data_enabled=true` is rejected and real connection mode cannot silently fall back to simulation. A caller's synthetic-data label cannot prove that arbitrary text contains no real data. T001, real retention periods and company contracts remain open. No automatic retention scheduler or live-data policy is invented. Stages 1–4 execution, real authentication, website/WhatsApp integration, geographic reasoning, recovery, pickup/exception handling, general order search and amendments remain future work. Delivery-problem persistence is Stage 4; batch spreadsheet parsing/uploads are Stage 2.

The implementation replaces the proposed SQLAlchemy/YAML/FastAPI stack with standard-library SQLite/TOML/loopback HTTP for this local foundation. A company-specific Talabetak connector and unconfirmed 72-hour rules are not Stage 0 implementations. Scenario data is replaceable; capabilities remain separate modules behind existing interfaces. Production traffic scale/PostgreSQL/hosting are unverified.

Dashboard: **24 of 56 whole-project items** complete. CI publication/execution is verified and green. Contract completion, local simulation and unimplemented live workflows are separate. Dashboard source/export, JavaScript syntax, graph inventory and references are checked structurally; no visual browser QA is claimed. The separate historical learning map stays pinned to `51a9afb`.


## Stage 1 application additions — code present, live verification pending

- `src/wasel_core/geography/`: `execution.py` (limits/context/budget seam), `reasoning.py` (runtime prompt/internal action schema), `resolver.py` (bounded execution returning existing GeoResolution), package exports.
- `src/wasel_runtime/geography/`: `settings.py`, `http.py`, `openrouter.py`, `google.py`, `usage.py`, `evaluation.py`, `cli.py`, package/module entry points.
- `.env.example`, `examples/geography.toml`, `examples/geography/{request,screening,final}.json` and fixture README. No credentials or real company assignments are included.
- `docs/geography.md` documents setup, behavior, limits, commands and acceptance gaps; main product README links it.
- Unit-test modules cover resolver execution, Google, OpenRouter and evaluation/setup; `test_geographic_cli_encoding.py` adds portable text-I/O regressions. `tests/integration/test_geographic_execution.py` composes production connectors over controlled HTTP. These are not live provider tests.

Planning/research/dashboard remain in this workspace. Runtime prompts, settings, tests and sanitized examples belong to the application. Credentials, diagnostic logs, SQLite budget ledger and run reports stay ignored. Historical inventory below describes the Stage 0 baseline; these new modules are additional current files. No Stage 1 acceptance is claimed.

## Actual application files — 2026-10-26

The runtime includes both `wasel_core` and `wasel_runtime` in the built wheel. Product examples are under `WASEL/examples/`; CI is `.github/workflows/checks.yml`; README verification is `scripts/check_readme_examples.py`. Runtime databases/build outputs remain ignored. Current source inventory:

```text
src/wasel_core/__init__.py
src/wasel_core/adapters/__init__.py
src/wasel_core/adapters/recording_messaging.py
src/wasel_core/domain/__init__.py
src/wasel_core/domain/accounts.py
src/wasel_core/domain/case_storage.py
src/wasel_core/domain/cases.py
src/wasel_core/domain/creation.py
src/wasel_core/domain/enums.py
src/wasel_core/domain/exceptions.py
src/wasel_core/domain/geo.py
src/wasel_core/domain/geographic_evidence.py
src/wasel_core/domain/geographic_resolution.py
src/wasel_core/domain/intake.py
src/wasel_core/domain/logistics.py
src/wasel_core/domain/lookup.py
src/wasel_core/domain/memory.py
src/wasel_core/domain/messaging.py
src/wasel_core/domain/models.py
src/wasel_core/domain/policy.py
src/wasel_core/domain/records.py
src/wasel_core/domain/validation.py
src/wasel_core/memory/__init__.py
src/wasel_core/memory/cases.py
src/wasel_core/memory/database.py
src/wasel_core/memory/operations.py
src/wasel_core/ports/__init__.py
src/wasel_core/ports/accounts.py
src/wasel_core/ports/case_storage.py
src/wasel_core/ports/creation.py
src/wasel_core/ports/geographic_evidence.py
src/wasel_core/ports/geographic_resolution.py
src/wasel_core/ports/logistics.py
src/wasel_core/ports/lookup.py
src/wasel_core/ports/memory.py
src/wasel_core/ports/messaging.py
src/wasel_core/ports/policy.py
src/wasel_core/ports/validation.py
src/wasel_runtime/__init__.py
src/wasel_runtime/__main__.py
src/wasel_runtime/settings.py
src/wasel_runtime/simulator/__init__.py
src/wasel_runtime/simulator/accounts.py
src/wasel_runtime/simulator/client.py
src/wasel_runtime/simulator/company.py
src/wasel_runtime/simulator/creation.py
src/wasel_runtime/simulator/fixtures.py
src/wasel_runtime/simulator/http.py
src/wasel_runtime/simulator/lookup.py
src/wasel_runtime/simulator/state.py
src/wasel_runtime/simulator/validation.py
```

## Historical Stage 0 completion checkpoint 3 — 2026-10-26

The modular synthetic company now executes account lookup, validation, creation and original-submission lookup through existing ports, both directly and over loopback HTTP. Its separate SQLite file persists fake orders/permission overrides/forward-clock offset across restart. Startup fixture snapshots are strict; scenario data selects normal/partial/error/unavailable/refused/lost-reply/delayed/unprotected outcomes. Creation rechecks current synthetic access. Protected repeated requests preserve a number; changed inputs under one reference are refused. Multiple/hidden/empty matches remain inconclusive. Recorded final fake noncreation is explicitly synthetic evidence. Reset changes the order-number namespace and cannot reset the WASEL application file.

`sim-init`, `sim-scenarios`, `sim-serve`, `sim-advance`, `sim-permissions` and `sim-reset` module commands now exist. Transport contains no company rules. The HTTP client validates results against requests, disallows redirects/proxies/non-loopback origins, bounds account/validation retries and never hides creation or lookup retries. No real connector, menu, intake, pickup, exception handling, LLM reasoning or recovery executor is added. Retention/T001 remain open; real-data saving stays disabled.

Verification: 708 tests and Ruff checks pass, including actual loopback HTTP calls, a connection dropped after creation commit, current-permission changes, concurrent protected creation, persistence/reset, malformed result matching, bounded reads, no hidden write/lookup retries and SQLite/journal/case composition. Local HTTP tests required sandbox escalation and passed with loopback socket access. CI and final package/documentation checks remain next. Dashboard 23 of 55; source/export and JavaScript are checked structurally without visual browser QA.


## Historical Stage 0 completion checkpoint 2 — 2026-10-26

SQLite persistence now implements the existing complete-case contract with scoped latest reads, atomic revision replacement, safe failures, corruption checks and no hidden write retries. Related case/journal/attempt and metadata-audit writes commit together. Operation memory persists exact synthetic messages/reply/file references, one active actor/channel operation, separate merchant contexts, duplicate-ID tombstones, closure and scoped message deletion. Original request/translated-parameter journals are immutable; attempt events remain separate. These records do not prove dispatch or implement recovery.

Explicit module commands now exist: `python -m wasel_runtime --settings examples/simulator.toml config-check`, `db-init`, `db-upgrade`, `history-delete` and `journal-inspect` (see application README for arguments). Missing/outdated databases fail normal opening; initialization cannot overwrite an existing file. Schema v1-to-v2 upgrade preserves cases. Runtime storage accepts synthetic mode only; this label is a caller obligation, not an automatic detector of real data. T001 and real retention periods remain open, and no real-data expiry policy is invented.

Verification: 682 tests, Ruff lint/formatting and eleven README examples pass. New checks use actual SQLite files for restart, scope, two concurrent writers, corruption, audit rollback, locks, lost commit acknowledgment, journal binding, deduplication and explicit setup/upgrade. Simulator/HTTP and CI remain next. Dashboard: 22 of 55; synthetic memory/audit/journal execution is separate from unimplemented conversations, field-change history and recovery workflows. No visual browser QA or live company/LLM verification is claimed.


## Historical Stage 0 completion checkpoint 1 — 2026-10-26

Accepted scope is recorded in `stage_0_completion_discussion.md` (all 100 answers). Implemented new complete single/batch inputs, delivery-problem snapshots, status/custody, plain-text messaging/delivery, policy and operation-memory contracts, and strict TOML startup settings with separate synthetic resources. A recording messaging adapter accepts synthetic messages without contacting people. Existing order/geography/case/account/creation/lookup/storage schemas remain unchanged.

Verification: 670 tests pass, plus Ruff lint/formatting. The 17 new cases cover batch bounds/scope/identity/order, custody unknown/denied shape, closure, message matching, configuration guards and memory-record validation. No live company/WhatsApp/LLM calls execute. SQLite persistence, migrations/admin commands, simulator/HTTP and CI are the next increments. No Stage 1–4 workflow is implemented. Real-data saving is rejected; retention durations and T001 remain open. SQLite/TOML/standard-library HTTP replace the proposed SQLAlchemy/YAML/FastAPI stack for this initial local foundation; that is an implementation choice, not a company contract.

Dashboard: 18 of 52 whole-project items are complete, splitting five new contracts from their unimplemented workflows and marking supplied-settings/interface scope complete. Verified contracts are not integration evidence. The historical learning map stays pinned to application `51a9afb`.


## Historical workspace baseline — before Stage 0 completion

`WASEL/` is an independent local Git repository. Implemented files now include `pyproject.toml`, `uv.lock`, `README.md`, `.gitignore`, `src/wasel_core/__init__.py`, `src/wasel_core/domain/{__init__,enums,models,geo,geographic_resolution,geographic_evidence,case_storage,cases,accounts,validation,creation,lookup}.py`, `src/wasel_core/ports/{__init__,accounts,validation,creation,lookup,geographic_resolution,geographic_evidence,case_storage}.py`, and `tests/unit/{test_order_draft,test_geo_resolution,test_order_case_file,test_account_context,test_company_validation,test_company_creation,test_company_lookup,test_geographic_resolution,test_geographic_evidence,test_case_storage}.py`. `CanonicalOrderDraft`, the separate `GeoResolution` result contract, `OrderCaseFile`, its confirmation/submission records, the account-context, company-validation, company-creation, company-lookup and complete-case storage records/ports, and their supporting enums are implemented. The local `.venv/` and generated caches are ignored. The target tree below still includes future components; it is not the current file inventory.

The parent workspace is now the fresh private `haf330/WASEL-workspace` repository. It holds authoritative `AGENTS.md`, the three living design documents, company questions, decision/discussion notes and the new `team_workflow.md`/`team_handoff.md` in `latest/`, plus historical reference material in `archive/`. Planning documents and coding-agent instructions stay outside `WASEL/`; production code, tests, runtime configuration and product documentation belong inside that independent application checkout. The workspace ignores `WASEL/` and has no submodule/subtree or application history. The legacy parent's full Git metadata, local patches/refs and original hashes are preserved in ignored `archive/local-only/2026-10-26-workspace-setup/`, not published to the new remote.

Application version control is active: baseline commit `51a9afb` is pushed to private [haf330/WASEL](https://github.com/haf330/WASEL); `origin` uses `https://github.com/haf330/WASEL.git`, and `main` tracks `origin/main`. The original 26-file baseline is supplemented by geographic-operation domain/interface/test files; local environments, caches, secrets, runtime databases/logs and preview/session artifacts remain excluded. Workspace setup leaves the application working tree and history unchanged. `AGENTS.md` is shared through the workspace repository, not the application repository. It requires explicit assumption checking for unsettled behavior, narrow implementation scope, focused commits, staged-content review and the two-repository collaboration protocol. Each agent records and publishes task ownership and a reviewed application checkpoint; file sync alone cannot synchronize an agent's understanding.

Cleanup is reversible: identical `transfer/` and `transfer.zip` exports and local agent/cache artifacts were moved into the ignored recovery archive. Root files remain authoritative; no duplicate transfer editing is required. The historical course PDF with a colon-containing name was renamed `archive/2026-10-22-before-implementation/course-project-brief.pdf` without changing content, with the old path/hash retained locally. Reviewed historical references remain shared; OS metadata, caches and archived temporary previews are excluded. The workspace README documents fresh-clone setup without developer-specific paths.

`latest/implementation_progress.html` is the browser-ready planning visualization outside the application repository. `latest/implementation-progress-source.html` holds its editable inline source; regenerate the browser page after source edits. The standalone wrapper supplies the theme and utilities needed when opening the map directly in a browser. It maps the proposed order flow, shared support work, pickups and exceptions. Green status is based on verified implementation; white denotes future work. The source item data drives the diagram and item-count progress bar. Update the snapshot alongside completed increments; it does not inspect the repository automatically or form part of the product runtime.

The application serves one company per separately hosted deployment. Company adapter modules support portability across deployments, not request-time company selection. See `Architecture.md` for the confirmed deployment boundary. Single-order and batch-order intake are required; batch intake is a workflow over at most 10 individual orders, without a persisted batch model or ID.

Implemented model responsibilities include order price excluding delivery charge, parcel count, merchant-versus-staff entry provenance, geographic result validation, address-input fingerprints, case/confirmation/submission validation, business-content fingerprints, and frozen submitted core inputs. The geographic result uses one status covering locality plus branch/route assignment. Address reasoning, company mapping lookup/validation, receipt-time fee calculation, and company-specific phone formatting remain future work behind reusable workflow and deployment policy/integration boundaries; exact external contracts remain to verify.

## Complete-case storage files — implemented 2026-10-26

`domain/case_storage.py` adds `OrderCaseKey`, `StoredOrderCase`, `OrderCaseReplacement`, `OrderCaseLoadResult` and `OrderCaseWriteResult`. `enums.py` adds `OrderCaseLoadStatus`/`OrderCaseWriteStatus`; domain exports include them. `ports/case_storage.py` defines `OrderCaseStoragePort` with async create/load/replace and is exported by the ports package. `test_case_storage.py` adds 68 contract cases and an explicitly synthetic, non-durable double. Verification: 653 tests, Ruff checks and eleven README examples pass; dashboard 11 of 47.

The complete case is reused without schema changes; revisions and exact-input write matching remain storage metadata. Merchant/draft scoping, latest-only access, explicit failures and uncertain acknowledgments are defined. Future adapters must enforce atomic revision comparison; tests establish no real database durability. No `memory/` implementation, database/ORM dependency, history, retention/deletion, conversation/audit store, request journal or recovery workflow is added. Product README documents the implemented boundary and synthetic example. T001, all geographic contracts and external company gaps remain unchanged.

## Geographic evidence files — implemented 2026-10-26

`domain/geographic_evidence.py` adds frozen `GeoEvidenceRequest`, `GeoEvidenceFinding` and `GeoEvidenceResult`; `enums.py` adds `GeoEvidenceStatus`. `ports/geographic_evidence.py` defines async `GeographicEvidenceProviderPort.lookup_evidence`. Domain/port exports and `test_geographic_evidence.py` cover them. Verification: 585 tests (61 new), ten README examples and Ruff lint/formatting pass. Existing order/case/geographic schemas and dependencies are unchanged; dashboard 10 of 46.

Requests carry minimal text OR one map link, explicit nullable country restriction and positive finding limit. Findings/report records preserve source evidence and partial failures. `matches_request` checks full input binding, count and known country; it does not prove truth/freshness. The resolver still combines sources/company definitions and returns one existing GeoResolution. Adapters own bounded transport retries; resolver owns evidence strategy; caller owns full reevaluation. No provider/resolver/retry execution, persistence or channel integration exists. See Architecture and the decision ledger for accepted behavior and remaining evidence gaps. The learning map stays pinned to `51a9afb`.

## Geographic operation files — implemented 2026-10-26

`domain/geographic_resolution.py` implements four immutable records: `CompanyGeoAssignment`, `CompanyGeoArea`, `CompanyGeoSnapshot` and `GeoResolutionRequest`. `ports/geographic_resolution.py` defines only async `GeographicResolutionPort.resolve_geography(request) -> GeoResolution`. Domain/port package exports include them. `test_geographic_resolution.py` adds 59 synthetic cases, including compatibility with existing case/validation/creation/lookup records across entry channels. At that increment, verification totaled 524 tests and nine README Python examples, plus Ruff lint/formatting; dashboard 9 of 45. Current evidence-contract totals are above.

The snapshot supplies explicit source/scope/coverage completeness, optional mapping version, area definitions and permitted assignment combinations. Request result checks enforce address/context matching, supplied version and referenced assignment combinations; they cannot verify geographic truth, authority, applicability, exclusion or freshness. Company data loaders and applicability selection remain future integrations. That operation increment added no provider interface; the subsequent evidence interface is implemented above. Strict supplied policy/settings, synthetic persistence and local transport now exist above. Live providers, LLM/workflow execution, real integration retries and operations delivery remain future work. The separate `system-map/` learning artifacts stay pinned to application baseline `51a9afb`, so their inventory is historical rather than the current geographic-operation inventory.

## Older proposed future application layout — actual implementation is listed above

Workspace learning artifacts — 2026-10-26: `latest/system-map/` contains the interactive `wasel-system-map.html` fragment, rendered `preview.html`, complete `reference.md`, machine-readable `inventory.json`, and their maintainable sources `generate.py`, `template.html`, and `guide.md`. These files belong to this workspace, not `WASEL/`. The generator reads all production Python declarations and a separate test evidence index without changing application source. The map is pinned to application `51a9afb` and labels proposed layouts/workflows separately from implemented contracts. Source hashes and line references support checking the snapshot; it does not inspect a running deployment.

`latest/core_order_intake_discussion.md` records accepted future core flows and the completed case-model discussion. `domain/cases.py` implements only data contracts: a case reuses its nested draft UUID, holds optional matching geography and confirmation/submission records, and links an official company number. The current/submitted snapshots are separate. Confirmation evidence and business-content matching, submission outcomes/reasons, UTC event ordering, immutable nested records, and derived operations review are tested in `test_order_case_file.py`. No extra case identity, batch entity, conversation/audit storage, or persistence has been added.

Both WASEL-submitted and website/company-created cases are supported as data. Website cases do not need invented WASEL confirmation/submission history. Intended future website integration calls shared checks/geographic reasoning before company-owned creation and then links the creation result to the WASEL case. Actual company hooks/lookup remain unverified; synthetic case/operation persistence is implemented above. Shared checks and reasoning coordinate company-provided policy/adapters; merchant-specific restrictions remain company-owned. T002/T005/T006/T007 track external contracts.

`domain/validation.py` implements company-validation request, issue, unavailable-check, and result records; `ports/validation.py` implements the single async Protocol interface `CompanyOrderValidationPort.validate_order`. Requests check order/account identity consistency and optional geographic matching. Reports distinguish execution/failure status, errors/warnings, required versus optional unavailable checks, and derived submission blocking. Full-request fingerprints detect changed inputs, including metadata/account/geographic snapshots. Results are separate from the case. `test_company_validation.py` adds 63 synthetic contract cases; at that increment 316 total tests and six README examples passed, plus Ruff lint/formatting. The map had 6 of 42 items complete at that increment. Website entry keeps company checks company-owned and requests WASEL checks/geography; WhatsApp additionally needs company validation. Real check execution, adapter retries, authentication, workflows, and integrations remain unimplemented.

`domain/creation.py` implements immutable confirmed creation request/result records. `ports/creation.py` defines only async `CompanyOrderCreationPort.create_order(request)`; `CompanyOrderRejectionKind` distinguishes input rejection and denied authorization. The result reuses existing OrderSubmission and CompanyValidationIssue records and links the company number on acceptance. Full-request fingerprints and exact submitted-input/time matching check content consistency, not company correlation, idempotency or external truth. Workflow-owned check gating does not pass the earlier validation report. Creation retries/reconciliation are workflow-owned; lookup has the separate contract below and may later become an agent tool. Company website creation remains company-owned. `test_company_creation.py` added 66 synthetic contract cases: at that increment 382 total tests and seven README examples passed, plus Ruff lint/formatting, and 7 of 43 dashboard items were complete. No real adapter, company call, lookup, retry, workflow or persistence was added.

`domain/lookup.py` implements immutable `CompanyOrderLookupRequest`/`CompanyOrderLookupResult`; `ports/lookup.py` defines only async `CompanyOrderLookupPort.lookup_order(request)` and `enums.py` adds `CompanyOrderLookupStatus`. Requests reuse the exact original creation request and lookup-operation account context, with matching merchant and no required creation result. Original and later account snapshots remain separate; company authorization stays authoritative. Results distinguish found with official number, definitive noncreation with an evidence explanation, inconclusive evidence, denied access, temporary unavailability and invalid company data. Negative search alone proves nothing about creation. All non-found outcomes require a safe reason and forbid an order number. Full-input fingerprints/reference/time matching check supplied consistency, not company facts or retry safety. Reports remain outside the case/submission schemas. The later workflow triggers lookup after unknown creation or when resuming an interrupted unfinished submission, and owns repeated attempts/waits. No trigger, lookup, persistence, tool or recovery execution is implemented. `test_company_lookup.py` adds 83 synthetic cases: 465 total tests and eight README examples pass, plus Ruff lint/formatting. At that lookup increment the dashboard had 8 of 44 items complete, tracking lookup contracts separately from recovery; the subsequent geographic operation contract made the count 9 of 45; the evidence contract now makes it 10 of 46. Real company guarantees remain unverified under T007.

Submission UUIDs identify requests separately from logical order UUIDs. Stored submission snapshots preserve core order/geography/context, not raw company payloads or credentials. Future adapters must preserve translated parameters for safe retries. The models check supplied current records, not transition history or authorization. Account-context, company-validation, company-creation and company-lookup records/ports are implemented; actual company checking, account/order lookup, conversation execution, check-result orchestration, retry/reconciliation workflows, and operations notifications remain future work.

This is a proposed target layout, to be revised as implementation proceeds. The proposed dependency boundary keeps `wasel_core` independent of `adapters`.

`domain/accounts.py` implements `AccountContextRequest`, `AccountOrderDefaults`, `MerchantChoice`, `AccountContext`, and `AccountContextResult`; `enums.py` adds `DefaultSource` and `AccountContextStatus`. `ports/accounts.py` defines the single async `AccountContextPort` Protocol method, exported by `ports/__init__.py`. `test_account_context.py` supplies 64 focused cases and small synthetic adapters; they are not production integrations or a simulator. Final context fields, automatic single-merchant selection, and failure categories were accepted after the questionnaire. The contract records trusted website context or WhatsApp account/merchant choices; it does not authenticate them. Deployment fallback defaults belong in future company configuration, not core model defaults. Future company adapters own bounded temporary account-lookup retries; limits/timing remain open. No account database, menu renderer, retry implementation, or full company interface is added.

```text
WASEL/
├── pyproject.toml                 # Dependencies: fastapi, langgraph, pydantic, sqlalchemy, httpx, pytest
├── .env.example                   # API keys (LLM, Maps, WhatsApp, Database URL)
├── docker-compose.yml             # PostgreSQL + Redis (optional) + WASEL API server
├── README.md                      # Current product behavior, setup, and verification
├── .gitignore
│
├── src/
│   ├── wasel_core/                # 🔒 100% COMPANY-AGNOSTIC ENGINE (Zero Talabetak imports!)
│   │   ├── __init__.py
│   │   ├── domain/                # Pure Pydantic models & enums
│   │   │   ├── models.py          # Implemented complete order draft; no batch entity
│   │   │   ├── geo.py             # Implemented GeoResolution contract and input fingerprint
│   │   │   ├── geographic_resolution.py # Implemented request/company snapshot and result checks
│   │   │   ├── case_storage.py    # Implemented latest-case/revision/result contracts only
│   │   │   ├── cases.py           # Implemented case, confirmation, submission contracts
│   │   │   ├── accounts.py        # Implemented account request/context/default/choice/result records
│   │   │   ├── creation.py       # Implemented company-creation request/result and exact matching
│   │   │   ├── lookup.py          # Implemented specific-creation lookup request/result and matching
│   │   │   ├── validation.py     # Implemented company-validation request/issues/unavailable/result
│   │   │   ├── enums.py           # Implemented order/geo/submission/account/validation/rejection/lookup enums
│   │   │   └── events.py          # InboundEvent, OrderSubmitted, CancelRejectedEvent, SLABreachEvent
│   │   │
│   │   ├── ports/                 # Account-context, company-validation, creation and lookup Protocols implemented
│   │   │   ├── __init__.py        # Exports account-context, validation, creation and lookup ports
│   │   │   ├── accounts.py        # Implemented single async account-context operation
│   │   │   ├── validation.py      # Implemented single async company validate_order operation
│   │   │   ├── creation.py        # Implemented single async company create_order operation
│   │   │   ├── lookup.py          # Implemented single async lookup_order for one creation request
│   │   │   ├── geographic_resolution.py # Implemented shared resolve_geography interface only
│   │   │   ├── case_storage.py    # Implemented async create/load/replace interface only
│   │   │   ├── logistics_port.py  # Proposed remaining operations: general search, custody, etc.
│   │   │   ├── policy_port.py     # Abstract methods: validate_fields, get_sla_rules, get_zone_map
│   │   │   ├── messaging_port.py  # Abstract methods: send_text, send_confirmation_card, ask_question
│   │   │   └── geographic_evidence.py # Implemented evidence records are in domain/; provider Protocol here
│   │   │
│   │   ├── memory/                # Shared Order Case File persistence
│   │   │   ├── repository.py      # CRUD for OrderCaseFile, ConversationThread, AuditLog
│   │   │   └── checkpointer.py    # LangGraph state checkpointer for Human-in-the-Loop pauses
│   │   │
│   │   ├── tools/                 # Agent-callable tools (bound to Abstract Ports)
│   │   │   ├── geo_tools.py       # search_lebanese_landmark, check_zone_coverage, detect_ambiguity
│   │   │   ├── order_tools.py     # validate_order_draft, commit_confirmed_order
│   │   │   ├── pickup_tools.py    # get_merchant_confirmed_orders_today, notify_pickup_coordinator
│   │   │   └── exception_tools.py # query_last_holder, record_party_statement, send_branch_report
│   │   │
│   │   └── agents/                # Stateful LangGraph Workflows
│   │       ├── supervisor.py      # Top-level router (routes WhatsApp/Webhook events to the right graph)
│   │       ├── intake_geo_graph.py       # Stage 1 & 2: Order parsing, Geo disambiguation, Confirmation
│   │       ├── pickup_graph.py           # Stage 3: Merchant pickup intake & Branch/CS notification
│   │       └── exception_mediator_graph.py # Stage 4: Rejected-Cancel & Delay detective + Report builder
│   │
│   ├── adapters/                  # 🔌 PLUGINS & EXTERNAL INTEGRATIONS
│   │   ├── companies/
│   │   │   ├── company_config.py  # Load this deployment's single company configuration
│   │   │   └── talabetak/         # Talabetak-Specific Plugin
│   │   │       ├── config.yaml    # 72h SLA rules, required fields, status mappings, pilot branch zones
│   │   │       ├── api_client.py  # Implements LogisticsSystemPort against Talabetak's REST APIs
│   │   │       ├── mapper.py      # Translates Talabetak JSON <-> WASEL Canonical Models
│   │   │       └── webhooks.py    # FastAPI routes receiving Talabetak webhooks (Cancel Rejected, Delay)
│   │   │
│   │   ├── channels/
│   │   │   ├── whatsapp_cloud.py  # Implements MessagingPort for WhatsApp Business API
│   │   │   └── portal_chat.py     # Implements MessagingPort for Warehouse Data Entry / Web Portal
│   │   │
│   │   └── geo/
│   │       ├── google_places.py   # Implements GeoProviderPort using Google Maps Places/Geocoding API
│   │       └── lebanon_gazetteer.json # Local cache of Lebanese towns, duplicate names & common aliases
│   │
│   └── api/                       # 🚀 FASTAPI ENTRYPOINT
│       ├── main.py                # Bind one company adapter at startup (Talabetak first)
│       ├── routes_validation.py   # Synchronous/Async endpoint for Portal & Data Entry validation
│       └── routes_simulator.py    # Local Mock Server simulating Talabetak APIs & WhatsApp for testing
│
└── tests/
    ├── unit/                      # Tests `wasel_core` using Fake/In-Memory Ports
    ├── geo_cases/                 # Test suite of tricky Lebanese addresses ("Beirut, Saidaliyyat Safa")
    └── integration/               # End-to-end tests of Intake -> Pickup -> Rejected Cancel
```

## Company-first resolver integration — 2026-10-31

Implemented: company retrieval compares area names, legacy city context and route
labels; fuzzy area candidates remain available beside exact broad matches. Model
clues retain exact source excerpts and may carry up to four bounded search variants.
Variants are unverified search hypotheses and do not edit the saved address. The model
compares combined company context before choosing a Google lookup; clue labels alone
no longer force an initial lookup. Focused model lookup questions are preserved with
useful address context. Existing source, country, assignment, clue-relationship,
parcel-service eligibility and partial/unresolved gates remain in force.

Open work: Google fallback has not demonstrated an independently verified successful
company-area disambiguation. Existing Google grounded evidence adapter remains; the
experimental direct Places and nearby search programs are not production adapters.
Do not interpret a place address as company coverage. Candidate noise, model action
reliability, shortlist completeness and weak-spelling stability need further work.
Unknown parcel category still cannot select a normal route in a dual-service area.
An integrated synthetic Marj probe returned unresolved, retaining locality and Bekaa
branch with route omitted. This is integration evidence, not geographic acceptance.
Verification: application suite 1,756 tests passed; routing baseline keeps historical
observations and records one current retrieval change (092 adds the specific fuzzy district). General geography acceptance remains incomplete.

Final integration verification: 1,756 full application tests, 121 focused resolver/
reference/runtime checks and 64 intake/submission host tests pass; Ruff passes.
Four real synthetic integrated evaluations were run under separate temporary usage
accounting (reservation total $0.1395660, not billing; existing ledger unchanged).
Marj retained locality and Bekaa branch with unresolved route in both trials. Tripoli
resolved to TR05 in one trial and failed after invalid model actions in another.
These observations keep general reasoning and Google effectiveness explicitly open.
