# WASEL — Modular Implementation Plan (Stage-by-Stage)

## D5 complete on the dashboard — 2026-11-15

Owner: “mark D5 complete on the dashboard”. Following the dashboard's convention, a new
green Synthetic workflow item “Delay and clock coordination (live-checked)” records the
simulated delay path (D1–D5; plays R150–R156, regression R157, delay set R158). The Future
workflow item `exception-entry` stays white until real company events are connected (T009).
Tracked total 40 of 73.

## R158 — delay question set 20/24 + 4 other — 2026-11-15

First run of the approved delay question set (M113) on app `3a01124`: 8 points × 3 decide
calls, inputs built offline. Hand grades: 20 acceptable, 4 other, 0 unacceptable. All four
others are read-only order_details checks: every DL05 sample checked current and submitted
details before the order-change report (live R155 reported directly), and one DL08 sample
checked because the wake reason `order_changed` read as an order data change. 24 calls, no
retries, USD 0.014404420. All D5 checks have now run; open label question: is a check before
an order-change report acceptable? Record, grades and review in R158.

## Delay question set drafted — 2026-11-15

Draft delay question set (M87) in `experiments/coordination-delay-set/`: eight frozen
points from R150, R155 and R156 (openings, replies and watched steps), with DRAFT labels
and four open questions in `review.md`. `build.py` rebuilds all eight decide inputs
offline on app `3a01124` (sha256 440d2a53453c, no provider calls); DL03/DL08 carry the
saved agreement and DL06 offers branch staff. Nothing run or scored. Awaiting owner
approval of the labels and a separate go-ahead for 24 calls (8 × 3).

## R157 — cancellation regression 35/36 + 1 other — 2026-11-15

M111 regression: the 12 approved cancellation points rebuilt on app `f62b2aa` (inputs
match R149's apart from random ids/times), three decide calls each. Hand grades: 35
acceptable, 1 other, 0 unacceptable (R149: 36 acceptable). The other is P04 sample 3,
which proposed a report while the merchant's question was pending; that action is outside
P04's labels and the code would refuse it. Same inputs and prompt as R149, so sampling
variation. 36 calls, no retries, USD 0.033326050. D5 remaining: the delay question set
(draft after the plays; owner approves labels). Record, grades and review in R157.

## R156 — clock handover play, closed on handover — 2026-11-15

M109 first live clock handover play on app `0a01e7e`, Claude playing the approved sheets.
Late and no-action clocks opened one case (delay card). Staff asked first with no details
check; the staff-reported handover to the assigned driver was saved as the agreed next step
and watched quietly; no merchant or manager contact. A one-hour wait and an unchanged
timeline check cost nothing. The sheet's “Out For Delivery” is not a simulator status; under
M110 “Picked Up” was recorded, and the next check closed the case as the completed handover
without claiming delivery. 7 attempts (1 transport retry), USD 0.002879705. All four D5
sheets have now been played. D5 remaining: the 36-call cancellation regression and the
delay question set. The clock sheet still names the unsupported status.

## R155 — wrong-number delay play — 2026-11-15

M108 first live wrong-number delay play on app `dad1e59`, Claude playing the approved
sheets. Delay card throughout. Holder asked first, then the merchant only for the
customer's number; an order-change report reached the configured manager proposing
03 112222 and stating WASEL has not changed the order. No quiet wait, no claim the driver
misdialled. Reads: driver `not_confirmed` (all four), merchant `corrected` phone. Nine
calls, no retries/corrections, USD 0.006879385. Minor: “Errors on the record” says the phone
“was corrected by the merchant”, which could read as already changed. Case open at the
report. D5 remaining: clock play, 36-call regression, delay question set. No further run
authorized. Record, transcript, audit and review are in the R155 run folder.

## M107 report unknowns — fixed on R154 — 2026-11-15

App `5df2040`: a fact only the Branch Manager can establish goes only in `decision_needed`;
`limits` no longer holds it (replaces M105's report sentence). 2,028 tests pass; M83
comparison: only the report writer prompt differs. One live report call on replayed R154,
no retries, USD 0.00234205: the “driver available today” unknown now appears once, under
the decision. One read on one case. Results in `experiments/coordination-prompt-check/runs/M107/`.

## M106 prompt check — translator fixed, repetition not — 2026-11-15

Live check of the M105 prompts on app `8481f6a`: 3 translations and one report-writer call on
R154's replayed case; 4 live calls, no retries, USD 0.001748175. Translator fixed: month and
day names came out in Arabic, phone and address unchanged. Report repetition not fixed: the
“driver available today” unknown appears under limits and again as a task under the decision;
the decision rule's “any fact they need to find out” invites it. Results/raw outputs are in
`experiments/coordination-prompt-check/runs/M106/`. No product change after the check.

## Translator dates and report repetition M105 — 2026-11-15

Application `8481f6ab33c9808776a02a6fe1d58ea532df026e`; decision M105 at workspace `331aa7a`. The translator now
translates dates, days and month names (numbers kept; names, order/phone numbers,
addresses and places unchanged). The report writer's `decision_needed` does not repeat a
fact another part marks unknown. 2,028 application tests pass; Ruff clean. M83 comparison:
the 12 cancellation decide inputs are identical; only the translator prompt (12 scripted
calls) and the report writer prompt differ, saved in `scratch/coordination-m105/after`.
Offline only: live wording unverified.

## R154 — replay after M102 labels — 2026-11-15

M103 replay on app `13c8511`, Claude playing the approved sheets with R153's driver
reply. The earlier driver is “Person who held the parcel” and the report uses “they” for
everyone; staff got no message; the reader marked the merchant `confirmed` and the driver's
“I can't confirm the customer name or the amount” `not_confirmed` (both fields). The agent
asked the merchant for the customer's account this time (R153 did not), so today's
availability reached the report. Three wakes, 8 calls, no retries/corrections, USD
0.005590495. Minor: Arabic question kept “18 November” in English; one unknown repeated in
two report parts. One self-played case; no product change; D5 incomplete; no further run
authorized. Record, transcript, audit and review are in the R154 run folder.

## Report labels M102 — 2026-11-15

Application `13c8511b7f08c399cd55670ae3be1bc868c7f6d6`; decision M102 at workspace `b082f7b`.
Report labels follow current custody: “Parcel holder” only for a person holding the parcel
now, “Person who held the parcel” for earlier holders (said lines and differences, both
triggers). Differences can name `branch_staff`. The report writer refers to people by role
and as “they”. 2,027 application tests (3 new) pass; Ruff clean. M83 comparison: the 12
cancellation decide inputs are identical; only the report writer's prompt and the
difference-source enum differ (registry and the one report call), saved in
`scratch/coordination-labels-m102/after`. Offline only: live report wording unverified.
The merchant-account question remains open.

## Confirmation reader verified live — M101, 2026-11-15

App `7529e109b8219cbed9c0178d05f1f3c55cc41d78` caps `unconfirmed` at four distinct fields
(2,024 tests pass). The M101 live check read six fixed replies once each on Luna: all six
matched. R151's staff reply and R153's driver reply now read `not_confirmed` with the right
fields; the confirmed, corrected, not-addressed and mixed controls were also right. One call
each, no retries, USD 0.0005984. The stopped M100 attempt had reserved up to USD 0.0431826
(actual cost not captured), most likely from a repeating uncapped list. Results and raw outputs
are in `experiments/coordination-reader-check/runs/M101/`. Six single reads, not a reliability
score. Report labels and the merchant-account question remain open.

## Confirmation reader fix M99 — 2026-11-14

Application `fe084f8eddf62b07935056a73e180d09648df6c5`; decision M99 at workspace `b908a2c`.
The details-check reader gains `not_confirmed` with an `unconfirmed` field list for
“I don't know / can't confirm …” replies; such a reply is never `confirmed` and is not
re-asked. The decider sees `unconfirmed` only when present. 2,024 application tests
(4 new, both triggers) pass; Ruff clean. M83 comparison: the 12 cancellation decide inputs
and the report input are identical; only the reader's prompt and schema differ (36 scripted
reader calls), the intended M99 change, saved in `scratch/coordination-reader-m99/after`.
Offline only: no live reader call yet, so whether Luna now reads R151/R153's replies as
`not_confirmed` is unverified. Report labels and the merchant-account question remain open.

## R153 — branch-holder replay after M94–M97 — 2026-11-14

M98 replay on app `ef4f2ef`, runner `ddf8e63`, Claude playing the approved sheets.
Staff received no message: no opening message, no details check, no question (the
decider never tried to ask them). The previous driver was asked about the attempt; after
two replies one report reached the configured manager; case open awaiting the decision.
Two opening wakes first failed because the sandbox blocked openrouter.ai (USD 0; now
allowed in the ignored `.claude/settings.local.json`). Then 8 calls (4 decide, 1
translate, 2 confirmation reads, 1 report), no retries/corrections, USD 0.005178945.
Findings: the confirmation reader marked the driver's “I can't confirm the customer name
or the amount” as confirmed (R151's error on another role, so general); the report still
labels the driver “Parcel holder” and uses “he”; the merchant was never asked for the
customer's account, so today's availability stayed unknown. `custody_gap` was not
exercised. No product change; D5 incomplete; no further run authorized. Record, verbatim
transcript, audit and review are in the R153 run folder.

## Branch staff scope M94–M97 — 2026-11-14

Application `ef4f2efcead621c66d1bc65113533937c4101f91`; decisions M94–M97 recorded at workspace `25187fc`.
Branch staff never get the customer-details check (both triggers). On rejected
cancellations staff get no opening message; a staff question must name the custody or
condition fact it fills (`custody_gap`, branch-holder cancellation schema only) and is
refused until each reachable previous holder was asked and answered or was reminded.
A `tell` to staff is refused until they have written; the manager's decision still
reaches them. Delay staff routing is unchanged apart from the details check.

2,020 application tests (7 new) and 30 workspace runner/record checks pass; Ruff clean.
The 12 M83 cancellation points, prompts/schemas and one report are identical to the
D2a baseline (`scratch/coordination-staff-m94/final`); the points have no staff. The
d5-cancellation-branch-holder review checks were revised to M94. Offline/scripted only:
no live model call verifies how the decider uses `custody_gap`. Open: R151's
confirmation-reader error, the report's staff attribution (`AccountSide.source`), and
requester filtering (M97; no company field, T009).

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

## Delay handling decisions recorded — 2026-11-14

Planning only; no code changed. Owner decisions M67–M71 in `stage4_coordination_discussion.md`:
the agent acts on every `Delay` at once, including the first; only four kinds of delay case reach
the Branch Manager (an order change, an unsettled conflict, a refusal or silence, or a case stuck
after an agreed next step); a case opens with the holder's own account; a branch, warehouse or
transfer-line holder is asked through a per-branch staff contact, falling back to the manager; and
an agreed next step closes the case only when the next company step appears. A staff-contact
question was added to T009. Still to settle before building: the delay reasons and their playbook
causes, and the simulator's delay steps and clocks. Statuses stay 39/72.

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
4. **Closing messages.** A new open-only `prompts/write_message.md` tells each person only their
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
questions. `menu` and its tests are unchanged. 191 offline tests and Ruff pass; the question set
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


## Revised plan started: instruction context implemented — 2026-11-13

Owner authorized the research-refined five-part plan. First increment implements a
coherent task, open-specific role limits and readable playbook links from restored
`72f34e5`. Speed is not a quality target; existing answers can satisfy the opening
account and report topics do not mandate questions. Authority is unchanged; no gates,
reviewer or model switch. All 161 affected offline checks and Ruff pass. Four separately
authorized read-only Luna checks (R128) show remaining weak question priority and a
semantic citation error. No baseline comparison, reliability acceptance or new live
play/bench. See the [increment record](../experiments/coordination-chain/open/instruction_increment_2026-11-13.md).

Next separate increments: evidence/confirmations/memory; actual progress/effects;
focused decision guidance/examples; measurement. These are authorized, not complete.
Product README reviewed and unchanged; application `22e8229` unchanged. Dashboard
evidence is updated; item definitions/statuses/count remain unchanged at 39/72.

## Open baseline restored; fixes remain proposals — 2026-11-13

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

## Code gates implemented offline; live acceptance pending — 2026-11-13

Owner approved code gates now, a model gate later, and manager referral before feasibility for handling outside WASEL authority. The open experiment now blocks later declared capabilities until cited accounts, obstacle and order lookup are recorded; handling precedes trip questions. Neutral handling and fixed later wording replace free-form negotiation in those capabilities. All 167 affected offline checks and Ruff pass; semantic neutrality/interpretation remain unverified. R126 predates the changes and was stopped without a report or operational outcome. No new live play/bench; product README reviewed and unchanged. Dashboard evidence updated; item statuses/counts remain 39/72. See the [gate contract](../experiments/coordination-chain/open/GATES.md).

## Sequence and call/address guidance after R124 — 2026-11-13

Owner approved both lines in the workspace open decider: read actions as a sequence,
and distinguish calling to deliver from reaching the address. The specific line replaces
existing driver guidance; no rule requires calls before visits. Parcel-specific work is
deferred. R124 closed before any manager report was sent because both report wakes
failed. No manager decision or operational result. No runtime/schema/application change;
No new live play or bench, and live model improvement remains unverified. See the
[open README](../experiments/coordination-chain/open/README.md).

## Open experiment after R123; live acceptance pending — 2026-11-12

R123 closed at the Branch Manager report, without a manager decision or operational resolution. Owner then approved replacing overlapping prompt guidance on assumptions, question value, uncertainty, disagreements and stopping, plus a repeated-tool guard. Changes are workspace-only: 147 affected offline checks and Ruff pass; the new checks establish reuse across wakes, deliberate refresh and retry of refused checks. They do not establish better model judgment. No further live play or bench authorized or run; prompt quality remains incomplete until a separately authorized live check. Product README reviewed and unchanged. Dashboard evidence updated; statuses and counts unchanged.

## Facts freeze retained; human exercise deferred — 2026-11-12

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

## Frozen R058 review completed — 2026-11-12

[Review note](../experiments/coordination-facts/r058_independent_review_2026-11-12.md).
Independent source/prefix review supports 5/10 only for manual auditability, not
standalone comprehension or decision benefit. Recommendation: stop expanding this
prototype on R058 evidence. All 47 unchanged tests and Ruff lint/format pass. No
new semantics, D1 approval, product scope/status or dashboard/count change. Product
README reviewed and unchanged; no extraction/model-quality or runtime-readiness claim.

## One saved-case review completed offline — 2026-11-12

The [R058 walkthrough](../experiments/coordination-facts/saved_case_walkthrough_2026-11-12.md)
finds limited evidence-review benefit (5/10): explicit correction history and relayed
custody remain traceable, while old outcome assertions, repetitive D3 output and
unrendered raw-only dialogue limit standalone understanding. R058 does not supply
independent merchant/customer disagreement or a completed operational outcome.
47 unittest checks (43 unchanged plus four focused checks), Ruff lint/format and
four unchanged-report prefixes pass. Next recommendation: independent review of this
frozen case before any expansion. No new semantics/D1 approval, extraction/model
quality, runtime readiness, product scope or dashboard/count change. Product README
reviewed; supported behavior/setup/verification remain unaffected and unchanged.

## D3 experimental increment verified offline — 2026-11-12

The [D3 proposal](../experiments/coordination-facts/d3_uncertain_overlap_contract_proposal_2026-11-12.md)
records owner approval of D3-A/B/C on November 12. The experimental contract
is implemented as a pure active-pair projection and appended report evidence.
43 offline tests and Ruff lint/format pass: unchanged A5 has ten active assertions,
nine views and 45 undetermined comparisons (25 opposite/20 equal values), including
all five benchmark notices and literal `handover-K`. Baseline audit: 226 fixture
prefixes preserve prior evidence/report sections; 193 no-pair reports byte-identical.
D1 remains unapproved. D2, runtime integration, M64/T009 and dashboard scope/status/
counts remain unchanged. Product README reviewed; its supported scope is unchanged.
No model-quality result or company-policy adoption claimed.

## Next contribution after current coordination sync — 2026-11-12

Synced implementation base `572dbdb`; application main `3660ed6`, redesign `47c47d7`.
haf330 owns the current menu and first open-design play. The removed E8 harness is
superseded; restoring access for it is no longer the recommended next contribution.
[Next-increment prompt](coordination_next_increment_2026-11-12.md) recommends a
small documentation-only D3 uncertain-overlap contract using existing A5, within
Moustafa's facts scope. This proposes review work, not approved semantics or a new
implementation reservation. D1/D2, runtime integration, M64/T009 and dashboard
scope/status/counts remain unchanged. No live/model acceptance claim.

## Menu copy status — 2026-11-11

Owner-led experiment, workspace only; no product status or dashboard count changes.
R109 (`refused-really-postponed`) reached a report after two questions with the right
cause; the merchant was not asked, so the customer's exact date is missing (also R107);
no fix chosen. Since then: the merchant's rejection appears in the report, and corrected
yes/no answers use one general rule (E8-only mechanism and its reader harness removed).
Next: owner decides on the missing-date gap, then single plays of other scenarios.

## Reader-only increment — harness verified, live access blocked, 2026-11-11

**Superseded 2026-11-11:** harness removed with the E8 mechanism (restore from `0ef2afd`).

Owner-authorized [seven-case reader probe](../experiments/coordination-chain/menu/reader_review_2026-11-11.md)
followed published reservation `4444d30` and frozen pre-call cases/harness `df3fe5c`.
One live request returned `provider_access_denied`; no completion, L2–L7 unattempted.
The capped scratch ledger reserved USD 0.0089437; actual charge unknown. No semantic
pass rate or runtime/model-quality claim. Offline mechanics and reviewed failure
record are reusable; access to the same configured endpoint must be restored before
an explicitly authorized fresh pass. No prompt/reducer/policy fix to fit a score.
Dashboard completion counts/status, application README/product scope, broader
haf330 ownership/R109, D1, M64 and T009 remain unchanged.

## Bounded E8 correction increment — offline mechanics, 2026-11-11

**Superseded 2026-11-11:** replaced by one rule for every yes/no item in the menu copy.

Owner's “go ahead” authorized the [E8 correction boundary](../experiments/coordination-chain/menu/e8_correction_review_2026-11-11.md)
after published reservation `d5cab4a`. Supplied reader outputs now update the linked
known E8 through an explicit current-entry correction, with N2/E3/E4 applicability,
fact history, unrelated entries and asked progress checked offline. No broader
coordination ownership transfer, D1 approval or runtime/model-quality acceptance.
Legacy migration, known-to-unknown withdrawal and later-attempt selection remain
open. Next useful increment: separately authorize invented live reader-only checks
of the new source link, before any action/sending evaluation. Existing product
README and dashboard reviewed: product scope/status/counts remain unchanged.

## Coordination contribution priority after sync — 2026-11-11

Incoming workspace `197e614` implements split facts/procedure/checklists and a
separate [menu experiment](../experiments/coordination-chain/menu/README.md), owned
by haf330. R109 remains its first open owner play; no benchmark is authorized by
this sync. Application main stays `3660ed6`, redesign ref `47c47d7`.
The [updated assessment](coordination_sync_assessment_2026-11-11.md) recommends one
bounded offline increment: explicit same-attempt corrections must reach the E8
call gate and its N2 dependency without rewriting asked history or unrelated facts.
Proposed only; agree ownership/reservation and any missing event/source distinction
before implementation. D1-A/B/C remain unapproved and are no longer assumed to be
the immediate next contribution. No application or dashboard completion change.
Earlier dated prototype plans below describe their isolated path, not a new priority.

## Coordination facts/checklists — isolated offline prototype verified, 2026-11-10

[Review draft](../experiments/coordination-chain/fact_checklist_contract_2026-11-10.md)
defines recorded-holder versus physical-possession and stored versus called-phone
facts, source-bound histories, conditional questions, waiting and manager reports.
Five invented paper examples cover wrong labels, correction, conflicting accounts,
silence and late evidence. This completes the requested specification, not the
redesign implementation. New semantics, checklist activation, late-report race
handling, checklist selection and T009 remain open. The second-search research
arrived at `506232e`; its unverified candidate pool does not change this prototype.
The owner subsequently
authorized proposed history semantics only in the isolated
[offline prototype](../experiments/coordination-facts/README.md). It now projects
literal source-bound assertions and question events, retains correction/history,
keeps incompatible same-event boolean accounts and timeout/late evidence, and
prints report evidence without generating causes, outcomes or decisions.
Verification: 34 standard-library offline tests (original 24 plus 10 adversarial),
Ruff lint/format and runnable W2 / W5-late / A2 / A7 examples. A1–A8 and the
[semantic review](../experiments/coordination-facts/semantic_review_2026-11-10.md)
expose clarification-relationship, compatible-text and uncertain-overlap limits.
No documented-contract defect was found; reducer and W fixtures are unchanged.
This is not runtime integration or model-quality acceptance.
The [D1 contract proposal](../experiments/coordination-facts/d1_clarification_contract_proposal_2026-11-10.md)
now specifies recommended source/identity/history guards and selected/disputed target
views, preserving independent value corrections and existing aggregate fact relations.
It is unimplemented and unapproved. Smallest next increment: owner decisions D1-A/B/C,
then an isolated clarification record/projection and separate offline fixtures/tests.
Runtime adoption needs coordinated ownership and open decisions. No paid/model tests
or product changes; dashboard scope, status and completion counts unchanged. M64 holds.

## Stage 2 bounded R2 baseline closure — 2026-11-05

RoutingReference now folds Latin `aou` / `ou` to `o` for whole area-variant
retrieval within the existing bounded phrase search. SYN-ORD-089 retrieves
Hasbaiya el Metn first, then Daoura from Dora Highway. The five-character fuzzy
floor and exact-area/area-identity precedence remain; unclassified dual service
keeps Daoura without branch/route despite its historical 1 kg input.

R2 **3/4 → 4/4**, both-side conflict recall sum **4**; **13/13 historical baseline
gaps resolved**, zero remaining measured gaps and unexpected differences in the
sanitized 96-case slice. One literal reviewed current expectation was added;
historical observations and previous revisions are preserved. Red-first **9 fail /
7 pass**, then **171 routing/baseline tests pass**. See
[baseline evidence and limits](talabetak_candidate_baseline.md).

Verified application `3660ed6a0224097705c3e80379610f975476b498`: **1,915 full
application tests**, Ruff lint/format (**192 files**) and **11 README examples**
pass offline, using UTF-8 mode and isolated temporary test files on Windows.

Partial local name search does not establish geographic resolution, verified
production mapping authority (T006), or Stage 1 live geographic acceptance.
Dashboard completion counts/statuses stay unchanged. Stage 4 ownership and held
work remain untouched. Earlier remaining-Dora notes below describe past checkpoints.

## Stage 4 agent rethink, proposal only — 2026-11-04

After R048 the owner asked to rethink the agent. Proposal, not built and not decided: `stage4_agent_rethink.md`.

## Stage 4 agent redesign, investigation stage on a branch — 2026-11-04

Application branch `stage4-agent-redesign` (M55–M58), not on `main`, which stays at `48749e7`. New `DecisionAgent`: one model decision
per wake, with code doing the routine reads, claims and comparisons. Once a proposal exists the old step loop still runs. On 4 weak
scenarios, one run each at medium reasoning, it found the full cause in 4 of 4 for 2.5 cents, against 1 of 4 for 5 cents for the
step loop at reasoning off. The other 8 scenarios, one run each: judge 8 of 8, my reading 7 of 8. A prompt fix for over-concluding and stock
questions did not work (R034). A reviewer is built (M59, M61). On Luna it matched the agent on all 15 live scenarios. On Claude Haiku 5.5, after one correction, the kind of conclusion
was as expected in 13 of 15 before review and 13 after, with one rescue and one wrong overrule. The owner then set its main job (M62, M63): auditing the agent's calls and sending it back to work. Built; in its first
live run its 3 send-backs did not help. Not run yet: the regression set. Later stages and single-decision tests are not built. Design and results: `stage4_agent_redesign.md`.

## Stage 4 redesign step 2 implemented — 2026-11-03

Application `48749e7`. The rejected-cancellation agent now investigates, on invented data through the simulator. It reads order details and
earlier cases, compares phones in code, keeps a saved evidence list and working theory (application schema 11), must say
what each answer would change, and leads its proposal with a labelled conclusion. Same probe, 36 runs: true cause found in
26 against the old agent's 7 of 35. Reasoning stays off: low showed no clear gain. Rejected-cancellation regression 17 of
17, no critical failure. Weak spots: parcel never loaded, bad-hour calls, one person's silence ending the questions.
Delay triggers, M39–M42, M44 and real integrations remain unbuilt. Design: `stage4_investigating_agent_design.md`.

## Stage 4 redesign step 1 implemented — 2026-11-03

Application `70b4515`. Simulated order details and original order through `CompanyCoordinationPort` (simulator schema
4), `compare_phones`, `cases_for_order`. **Not connected to the agent.** New `experiments/coordination-investigation/`
scores whether the agent finds a hidden true cause: today's agent found it in 7 of 35 scored runs. Step 2 is next, on
the owner's go-ahead. Design: `stage4_investigating_agent_design.md`.

## Stage 4 increment 3 — local commit, publication and quality acceptance pending — 2026-11-03

Owner clarifications M35–M38 settle same-order cases, explicit mismatched orders, shared exact
phrases and later clarification. Local application commit `6deda8a` implements case-scoped reply
attribution with one bounded M17 call for several open cases, a deterministic single-case guard,
durable holds, atomic exact-excerpt links, case-scoped reads and claim integrity. Schema 10 needs
`db-upgrade` on older synthetic databases. The full 1,861 tests pass; Ruff and
11 README examples pass. The final prompt's invented-data live probe scored 17/24 pass^1,
4/8 pass^3, seven unnecessary holds and no observed wrong assignment; $0.0020 model-reported
cost. A second, longer prompt did not improve pass^1 and cost more, so it was reverted. The
initial provider denial came from an inherited key that differed from the project key; it is
resolved for the probe. The owner-approved GPT-5.6 Luna comparison on the same 24 invented
trials passed 20/24 and 6/8 pass^3, with four unnecessary holds, zero final wrong
assignments, $0.0045252 reported cost and 3.07 seconds mean latency. The current model
cost $0.0020009 and averaged 2.57 seconds; the alternate failed all three Arabic split
replies, so it is not a clear replacement. The seven original misses came from model
`unclear` answers, not code rejection. The implementation is locally committed but
remote publication is pending; quality acceptance remains pending an owner decision.
Delay triggers and follow-through state extensions remain
separate increments.

## Stage 4 holder label fix — 2026-11-02

Application `4439ff5`. The coordination role `driver` is now `parcel_holder`; proposals and notices
show "person who held the parcel" with their reference. Old saved records still load. The agent is also
asked once before sleeping if nobody was asked to act on an approved decision. Checks: 1,845 tests; live
17 scenarios × 1 and 5 × 2, 0 critical, $0.0649 reported.

## Stage 4 increment 2 revision, holders and follow-through — 2026-11-02

Application `5fe909e`, owner decisions M30–M34. The holder can be anyone in the flow, a branch or
virtual. The agent sees every person who held the parcel and picks by step; code reaches only people the
timeline names. After a decision, those asked to act must say whether they will: a yes is a claim that
does not close the case, and a refusal or silence after a reminder goes to the manager and flags the case.
Application schema 9. Checks: 1,842 tests; live 17 scenarios × 3, 0 critical, 49/51 expected outcomes,
then 9/9 on the affected scenarios after a fix; $0.1608 reported. Result:
`stage4_coordination_discussion.md`.

## Stage 4 increment 2, agent on rejected cancellations implemented — 2026-11-02

Application `77b63d6`. A model-driven agent now handles rejected cancellations: it asks the merchant,
driver and Branch Manager by role, saves exact attributed claims, proposes to the manager in fixed
English sections, records the manager's decision only from their own words, tells people, and closes
on a newer company step or the manager's words. It sleeps between events and re-reads the order on
each wake. Silence, restarts, outages and staff changes are handled. Owner decisions M22–M29 settle
the open choices. Application schema 8; simulated company and recording messaging only. Checks: 1,827
tests; live 12 invented scenarios × 3 runs with `openai/gpt-6-luna`: 0 critical failures, all expected
outcomes reached, $0.0791 reported. Not implemented: delay triggers, reply splitting, playground, a
background runner, real adapters. Result: `stage4_coordination_discussion.md`.

## Stage 4 increment 1, simulated company and records implemented — 2026-11-02

Application `4978c0e`. Records and simulated reads only: **no agent, model call or trigger exists
yet**. `CompanyCoordinationPort` reads order step history and CRM cancellation rejections,
implemented only by the simulator (schema 3, invented statuses; our assumptions). `ParcelHolder`
allows `virtual`. `coordination_limits` sets per-branch late and no-action limits, default 72
hours, not read by anything yet. `SQLiteCoordinationStore` (application schema 7, run
`db-upgrade`) saves cases, one thread per person, attributed claims, messages and deadlines;
`CaseMessenger` claims each message before sending, so an interrupted or uncertain send is never
repeated. Decisions M1–M21 and the increment result: `stage4_coordination_discussion.md`. Checks:
1,782 tests including a killed process. Next, on the owner's go-ahead: increment 2, the agent on
rejected cancellations.

## Stage 4 coordination decisions settled — 2026-11-02

Planning only; no Stage 4 product code exists. Owner decisions M1–M21 are in
`stage4_coordination_discussion.md`, with company flow, evidence from private company data
(totals only), the framework comparison and a build brief. One agent with several triggers:
a rejected cancellation, every `Delay`, and per-branch late and no-action limits (default
72 hours). The evidence decides who it contacts; it ends with a proposal to the Branch
Manager, or closes by itself with a full trace. WASEL changes no company records. Plain
Python, Pydantic and SQLite; no new framework. These replace the triggers, fixed interview
flow and LangGraph graph in the older Stage 4 text. Company questions: T009. Stage 3's real
adapters and geographic acceptance stay deferred; this is sequencing, not acceptance.

## Stage 3 S3-3 pickup in the playground implemented — 2026-11-01

Owner decisions P14–P21. Workspace only; application code unchanged (doc line `0c5c3c8`).
With `--synthetic-submission` and `--live`, the intake playground has a "Request
pickup" button standing in for the company menu. It runs the S3-2 `PickupConversation`
against the playground's simulated company (the playground merchant now has an invented
pickup address and `fixture-branch`) with recording messaging and the separate pickup
settings and ledger (`pickup-luna.toml`). The inspector shows the request state, merchant
notes, the exact notice delivered to the simulated branch and each turn's action and
reported cost; test controls add a website-entered order and mark an order collected.
Each new request lists every order still awaiting pickup (playground behaviour only,
P19). Checks: 7 new scripted host tests (85 playground tests pass), and one live smoke run
in the browser (intake order created, pickup requested, two notes added, confirmed;
exactly one notice to `synthetic:fixture-branch-manager`, about $0.0004). Not
implemented: the real menu/router, saved unconfirmed conversations, expiry, P4 wording,
the real repeat-request policy, real adapters (T008).

## Stage 3 S3-2 merchant pickup conversation implemented — 2026-11-01

Owner decisions P7–P13 (ledger: `pickup_coordination_discussion.md`). Application
`5f962f2`: `PickupCoordinator` split into `prepare` and `send`; a pickup request is
claimed only with the merchant's confirmation. `PickupConversation` lets a real model
(`openai/gpt-6-luna`, `examples/pickup-luna.toml`, own ledger, no spending limit)
propose confirm, cancel, add notes, unclear or off-topic; code accepts a proposal only
when it cites the latest merchant message, quotes the deciding words and takes notes as
exact excerpts. Labelled merchant notes reach the branch notice. Reply fixes (application
`ef89be7`) and owner revision `a75cee1`: reply language is a preference, never a reason
to reject; fixed replies are Arabic for Arabic-letter messages. Final live check: 14
invented conversations × 3 runs, 0 critical sends, 50/51 correct. Not implemented: the menu/router, playground, saved unconfirmed
conversations, expiry, P4 wording, real adapters (T008).

## Stage 3 pickup decisions P1–P6; S3-1 implemented — 2026-11-01

Owner decisions (ledger: `pickup_coordination_discussion.md`): pickup orders come only
from company records, never from WASEL cases (P1); the merchant's pickup address and
branch come from the merchant's company record (P2); settings map pickup branch to
one recipient with an optional fallback, holding without a recipient (P3); merchant
wording, timing and promises are deferred (P4); the simulator gains a labelled
synthetic order status and portal-entered orders (P5); WASEL records each pickup
request it sends (P6). S3-1 is implemented in application `0aae772`: simulated company
pickup reads, branch recipient routing with fallback, held/claimed pickup request
records (schema 6) and one recorded notice without automatic resend; 1,704 tests pass.
No LLM, merchant conversation, real company or WhatsApp adapter. Company questions
are T008.

## Accepted sequencing: Stage 3 with geographic acceptance deferred — 2026-11-01

Owner decision: the tool-loop resolver (application `0653235`) is a working demo
with decent accuracy; move to Stage 3 and return to geographic acceptance later.
This is sequencing, not Stage 1 acceptance. Against the Stage 1 bar on the 30
held-out answer-key addresses × 3 runs: 4 critical wrong routes (final-14 ×3,
final-15 ×1; bar is zero), 75/84 = 89.3% correct on resolvable runs (bar 90%),
6/6 expected unresolved; only 11 of 30 held-out answers are owner-reviewed, so the
key is not yet independent. Deferred: owner review of 33 pending answer-key cases;
general fixes for the Serail/landmark-over-city and Google-city-over-neighbourhood
patterns, then a fresh held-out set; the Google-off measurement. The shared
geographic usage ledger stands at $9.99190063 of its $10 cap, so live geography in
the playground could not run; the owner then removed the cap (application
`40db27a`): the ledger keeps recording reservations ($9.99190063 so far) with no limit. Earlier Stage 2
deferrals (2026-10-28) remain open.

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

## Bounded uncited explicit-price conflict — 2026-10-31

The authorized M3 increment adds supported whole-clause merchant price comparison
at intake, including later notes without a price proposal. Conflicts hold only
the price through existing invalid/check/review gates. A supported plain raw
`تصحيح السعر ...` can supersede earlier context; flags/final-price wording alone
cannot. No arbitrary number extraction, new schema/dependency/prompt/provider or
company policy. M3 2/3 → 3/3 uses one reviewed current expectation and an explicitly
labelled supplied-context measurement; all historical/eleven earlier current
observations survive. Broader language/correction chains, R2 Dora/fuzzy routing,
T006 and broad intake/geographic acceptance remain open. Dashboard completion
remains 32/64. [Before/after evidence and limitations](talabetak_candidate_baseline.md).

## Bounded P2 phone-format increment — 2026-10-31

The approved five-case bare foreign phone repair uses the existing metadata
validator and known-region requirement. Accept a strict full international-digit
interpretation; reject different valid regional/international numbers for explicit
prefix clarification. Preserve national/explicit formats, input evidence and existing
invalid-field holds. P2 5/10 (50%) → 10/10 (100%); 45 focused regressions are red-first.
Five reviewed current expectations retain all historical/six prior current values;
no new baseline harness or private reference. Uncited price M3 and Dora R2 remain
measured misses; routing/fuzzy limits, T006 and broad acceptance stay open. No new
schema/dependency/prompt/provider/company policy or dashboard completion advance
(32/64). [Exact evidence, scope and limits](talabetak_candidate_baseline.md).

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

## Bounded baseline wording/prohibition follow-up — 2026-10-30

The authorized deterministic slice corrects full fragility-badge/final-price wording
and prohibition clipping/rewriting in the existing grounding module. Sanitized
measurements: F2 1/2 (50%) → 2/2 (100%); F3 4/8 (50%) → 8/8 (100%);
M3 1/3 (33.33%) → 2/3 (66.67%). Six explicit current expectations retain frozen
history; no generated expectations or private reference is needed for pytest.
Remaining measured misses: five bare foreign formats (P2), uncited cross-field
conflict (M3), Dora side (R2). Fuzzy routing/partial coverage and production
authority remain open; T006 stays open. No phone/routing/prompt/provider/workflow/
schema/dependency/company-policy expansion or live validation. Dashboard evidence
is updated without increasing 32/64 or completing broader intake/geography items.
[Exact progression, regressions and limits](talabetak_candidate_baseline.md).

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

## Revised direction pending design and implementation — 2026-10-30

Owner-directed target: required-field intake and confirmation without geographic
questions or a geographic dependency; WASEL saves the confirmed order, then runs
internal geographic resolution and sends the order and result together to Talabetak
in the background. Unresolved results include supported partial fields; unknown
fields remain unset. Talabetak operations handle review without a separate WASEL
operations message. Both Beirut and
outside require area, branch and route; normal/bulky route distinction applies in
Beirut only. Weight remains required for all orders. See the
[decision record](core_order_intake_discussion.md#revised-intake-and-background-geography-direction--owner-2026-10-30).
Earlier stage descriptions and 30/62 dashboard inventory describe existing/old
scope, not completion of this target. Sequence, recovery, real integration and
retention details need design and external answers before implementation.

## Read-only operational baseline — 2026-10-30

Completed bounded offline measurement only: 96 sanitized cases, frozen observed
behavior versus desired targets, 11-area CI slice and separate opt-in 2,525-area
reference evaluation. The new tests pass while exposing operational misses;
no runtime implementation or dashboard completion item advances (30/62 stays).
Future fixes require their own authorized increments: full `الطرد قابل للكسر`
and `السعر النهائي` wording, `ممنوع`/`عدم` clipping, bare foreign phone exports,
uncited cross-field conflicts and incomplete/extra routing candidates. Exact
source evidence corrects illustrative BQ02/TR02 to BQ04/TR05 and the alleged
Tripoli/TR01 Check exclusion to retained TR09. T006 remains open; owner-curated
v7 draft expectations are not production authority. See
[bucket results and verified source hashes](talabetak_candidate_baseline.md).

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

## Saved found/conflict application — 2026-10-30

The existing bounded reconciliation item now includes explicit local application of saved validated found/conflict evidence. `apply_saved_found` loads durable source evidence and current case, checks exact compatibility and atomically compares revision while saving case/receipt/audit in existing SQLite. It makes zero account/creation/lookup calls; matching repeats are harmless and failures preserve the saved number. The original unknown creation and lookup conflict stay history. No new service abstraction, table, claim, automatic recovery or state machine is introduced. [Decision/evidence record](saved_found_application_increment.md) and closing handoff state actual verification.

Dashboard remains 28/60, extending the existing bounded item while leaving broad outcome recovery white. Smallest next increment is to agree one narrowly defined failed-investigation recovery case before implementing a separate recovery executor; no recovery work is implemented or authorized here. Unfinished/interrupted creation, unsuccessful/repeated investigations, liveness, safe creation retries, later-instruction queues/amendments, live company/channel integration and T001/T007 remain incomplete. Intake ownership/additions and geographic pause/budgets are preserved. No further edge-case or infrastructure expansion is part of this increment.

## Bounded reconciliation implemented; broader recovery incomplete — 2026-10-29

Verified application `a6457100d38283cba47571f1814a358ac36608b0`: **1,077 tests (67 new)**, Ruff, eleven README examples, offline packages and built-wheel demos pass. Full verification and publication details are in the closing handoff. Earlier pending-policy sections below are historical and superseded.

Owner accepted saved-unknown-only eligibility and one durable claim per submission. Interrupted, denied and inconclusive investigations remain blocked **temporarily**; separate safe recovery remains required later. Application `OrderReconciler` now loads exact saved creation/attempt evidence, atomically claims before dependencies, establishes separate lookup context, durably prepares the exact request and calls existing lookup once. Found evidence updates the compatible current case with its official number and lookup provenance; original creation evidence stays unchanged. Noncreation is separate evidence, not rejected/failed or safe-retry authority. Other lookup outcomes preserve uncertainty.

SQLite v5 explicitly adds one table; uncertainty at claim/preparation prevents dispatch, while uncertainty at result persistence preserves the observed number and warns. Case conflicts retain lookup evidence without overwriting another write. Six concurrent callers, interruption/hard process exits and restart, exact binding/chronology, outcome/access/transport/data failure, rollback/unknown commitment, number preservation and migration are exercised through actual synthetic services/durable SQLite. The runnable loopback demo includes all six outcome categories. Final full checks and exact paired task checkpoints are in the handoff; no real company or exactly-once guarantee is established.

Dashboard adds a separate bounded lookup item (28/60) while broader outcome recovery stays white. Smallest next increment: agree and implement evidence/case reapplication recovery for an already durably saved found lookup whose case update conflicted, without a new company call or creation authority. Broader unfinished-submission liveness, repeated investigations, polling/fallback and creation retries remain unresolved. Preserve T001/T007, intake ownership, paused geography, later-instruction queue/amendment separation and existing evaluation ledgers. No model/Google/company/channel call, spend, chat message, PR, unrelated merge or deployment.


## Bounded reconciliation reserved; policy pending — 2026-10-29

Workspace main reservation `9a44cf5` assigns this owner one bounded lookup increment from completed submission application `2b5b182` / workspace `774b5fa`; isolated paired branches are `codex/confirmed-order-reconciliation`. [The inspected contract](confirmed_order_reconciliation_increment.md) records accepted saved-unknown-only eligibility (owner answer, 2026-10-29) and one pending proposal: a durable lookup claim without replay. Keep unfinished/interrupted creation recovery, polling, safe retries and real T007 guarantees visibly incomplete. Product edits await the remaining lookup-ownership answer. The inherited baseline passes all 1,010 tests (161 focused submission/lookup/simulator checks); no new reconciliation behavior is verified. Dashboard remains **27/59**, with outcome reconciliation white.

## Confirmed-order initial creation attempt — implemented 2026-10-28

Owner accepted the [bounded first-attempt contract](confirmed_order_submission_increment.md#accepted-execution-slice--owner-answers-2026-10-28), explicitly deferring lookup execution. `OrderSubmitter` now advances one complete saved checked/confirmed WhatsApp review to one synthetic company-creation call without another merchant command or approval. Atomic SQLite v4 ownership stores the frozen request/reference/actual translated parameters, review, pending case, attempt evidence and audit before possible dispatch. Only a newly confirmed claim can execute. Repeated/concurrent callers/restart cannot resend; uncertain claim commitments prevent dispatch. Review races before claim refuse, while later changes cannot mutate the in-flight request.

Accepted/rejected/failed/unknown results remain distinct, with official number on acceptance. Matching result, case, outcome attempt and audit commit together. A malformed/mismatched report stays unknown. Failure to save observed acceptance returns its number with explicit unconfirmed-persistence/reconciliation warning. Cancellation/programming errors propagate; caught interruptions and abrupt process stops leave durable no-resend claims. An unfinished claim may still be executing and alone does not authorize lookup.

Verification: 53 new integration cases, all 1,010 application tests and Ruff pass locally. Actual SQLite and synthetic services cover concurrent unprotected creation, exact HTTP parameters/lost company replies, hard process stops before/after creation, restart, unknown claim/result commit acknowledgments, rollback, existing cases/legacy journals, report mismatches, current permissions and explicit migration. Runnable `wasel_runtime.order_submission` composes checking, summary, structured approval, creation and restart reading. Final exact SHAs, README/package checks and publishing evidence are in the handoff; no remote CI success is inferred.

Next smallest increment: bounded lookup for a known-ended uncertain/interrupted execution using its exact journal and a fresh operation's established account context; persist authoritative found/noncreation/inconclusive evidence without another create. Eventual reconciliation remains accepted. Its liveness/eligibility boundary and any later retry/polling/fallback policy still need explicit scope. No persistent later-instruction queue, amendment, live integration or company guarantees are added. Intake ownership, geographic pause, T001/T007 and existing ledgers remain untouched. Dashboard adds a separate green synthetic first-attempt item: **27/59**; broad live submission and reconciliation stay white. Earlier dated counts describe historical scopes.

## Bounded c06/r06 grounding increment — 2026-10-30

Implemented and verified only the deterministic source-attribution/negation slice in existing intake: exact Decimal equality with cited scale preserved, evidenced zero, documented finite word/phrase forms, verbatim provenance, conservative occurrence/currency ambiguity and persistent correction holds. 1,153 application tests (63 new), 14 scripted host tests, 54 fixture assertions, lint/format and eleven README examples pass offline. Both exact baseline gaps reproduce before and are held afterward. [Ownership, checks, failed-run dispositions and limits](intake_grounding_increment.md). Existing partial/completion/review/confirmation workflows remain; no real extractor or production acceptance is inferred. Dashboard remains 27/59. Next proposed slice is bounded explicit price-correction old/new/signal evidence, not another service. T001/T007 and company/channel/geographic/retention/submission gaps stay open.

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

**Historical weight policy; superseded on 2026-10-31 by [explicit classification](parcel_service_classification.md).** The bounded integration is implemented on the intake task branches after intention `90a0d61` and published-main reservation `f621898`. Clean merge `831d3ea` reconciles completed geographic code. Configured intake requires positive total weight; actual geographic composition uses the independent partial reference, sole assignments for every weight and a configurable >10 kg bulky split for dual assignments. Owner accepts legacy Beirut test scope and reports external-processing approval confirmed. Company validation remains simulated.

Checks pass: 1,050 full app tests, 11 host tests, 51 assertions, Ruff, eleven README examples, source/wheel builds and isolated wheel verification. Preserved live dev-01 resolves normal BM12/WH3 and heavy BC13/WH2; dev-19 heavy resolves BC12/WH2. Missing-weight question and the subsequent full automatic intake/audit/geography/reply turn pass within four starts. Four geographic model calls, no Google evidence calls; no broad benchmark/Stage 1 acceptance claim. Intake has US$1.360101300 and geography US$4.58053267 reservation headroom under original ceilings.

These current results supersede earlier unimplemented/pending-answer descriptions for this bounded scope. [Evidence, costs and limitations](geographic_intake_integration.md) distinguish actual model wiring from broad language/geographic acceptance, verified production mappings, T001 and live company/channel integration, which remain incomplete. Dashboard remains 27/59. Task-branch publication is separate from main integration/deployment.

## Historical reference preparation checkpoint — 2026-10-29

Owner replaces the Achrafiye-only proposal with a curated working dataset: remove explicit warned areas, choose the lowest-numbered ordinary route in retained conflicts, preserve bulky service and remove unrelated columns. Verified local copy retains 2,525 areas / 2,661 assignments after excluding 248 flagged areas / 257 rows and seven conflicting alternatives. JSON working data, audit and one XLSX export are ignored local artifacts; sanitized reusable tooling is in `experiments/routing-reference/`. Seven display columns retain area/context, service, warehouse code/name and route ID/name. Source is unchanged. Four sanitized tests, full saved-cell/source-choice verification, source hash, table/filter/frozen panes, visual workbook QA, Ruff and JS syntax checks pass. This completes test-data preparation only: no product loader, weight guard, resolver integration, LLM/provider call or live acceptance. Dashboard data evidence is updated with the item still white and totals 27/59; export is regenerated with exact source embedding, matching totals and valid script syntax. These are structural checks; no new browser QA is claimed.

## Supplied route reference evidence — 2026-10-29

**Historical weight policy; superseded on 2026-10-31 by [explicit classification](parcel_service_classification.md).** The owner supplied a Talabetak draft route workbook. [Analysis](talabetak_route_data_analysis.md) verifies 2,773 exact area labels, 2,925 assignment rows, 61 routes and seven warehouse categories, including historical split rows and map-quality warnings. Later owner-reported clarification settles the working direction: Beirut areas have at most one normal and one bulky route; outside Beirut each area has one route. The bounded Achrafiye case uses normal BM01/BEY-WH3 and bulky BC12/BEY-WH2, superseding the earlier multiple-normal-route/workload proposal. Owner-authorized per-order testing will use >10 kg bulky and positive <=10 kg normal, with exactly 10 kg normal; these are replaceable test assumptions, not verified company rules or implemented behavior. See `core_order_intake_discussion.md`. Authority, corrected full mappings, Beirut scope, API identifiers, actual eligibility rules and coverage remain open. The owner now requires valid total order weight for every order, including outside Beirut; ask when missing/invalid, reuse valid supplied weight and hold intake readiness until supplied. This is accepted future intake behavior; current optional schema/runtime are unchanged. No import, product change, geographic evaluation or contract revision is included. Existing scope/status/dashboard 27/59 and geographic pause remain unchanged.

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

Application `446180d` on `codex/single-order-intake` supersedes `6c8c784` as the current independent-review target. Strict scalar proposal types now reject floating-point tool arguments before integral coercion can bypass exact-amount checks. Three real decoder regressions fail before the fix and pass afterward. Current local evidence: 25 connected/318 affected application tests, 51 host assertions, Ruff, eleven README examples and source/wheel build pass. No prompt or supported string-valued tool-schema change and no new paid/geographic call. Current [CI run 40733383560](https://github.com/haf330/WASEL/actions/runs/40733383560) passed for exact `446180dc81181e2f1e464d9a3319ceb3925b3561`; earlier run evidence remains historical.

This repairs the reproduced decoder bug, not the wider source-normalization, decimal-scale derivation, correction/reference/negation or full extraction-binding gaps documented in single_order_intake_plan_reconciliation.md. Independent review remains pending; broad language intake and T001 are not complete. The local preview is for invented-data testing, not company submission. Dashboard 27/59 remains a narrow composition checkpoint.

## Independent plan reconciliation — 2026-10-28

New shared coordination `c3ab2a4` assigns the plan chat independent review and identifies plan `16d2613`, missing from our recorded pre-implementation reconciliation. Application target `6c8c784` and paired workspace checkpoint `88c6cfe` are now published. See [criterion comparison](single_order_intake_plan_reconciliation.md). This is the implementation owner's assessment; independent review remains pending. Shared-main coordination is preserved; the separate plan/experiment branch is not merged.

The comparison identifies substantive open source-to-normalized-value/decimal-scale validation, old/new correction chains, same-message ordering evidence, reply/negation checks, omitted semantic conflicts, full extraction-input/proposal binding and optional model-field clearing. Current substring evidence proves traceability only; preserving the model's exact decimal text does not prove it preserved the merchant's representation. The local serialized turn/check/review guards and narrow wiring tests do not establish these broader guarantees. The newer owner-approved natural confirmation behavior supersedes the plan's older approval deferral. No new product code, paid calls, company rules or geographic work is included in this reconciliation. T001 and broad language acceptance remain incomplete; dashboard 27/59 continues to mark only the narrow composition complete.

## Connected single-order intake increment — 2026-10-28

Implemented on application `6c8c784`, based on the completed review branch `ecb8765`, not the paused geographic branch. Partial intake now feeds automatic supplied checking, exact full-summary review and ordinary contextual merchant approval. Corrections override approval; stale/failed input, blocking checks, old summaries and earlier-than-summary events cannot create usable confirmation. Unknown/interrupted summary sends are preserved without automatic resend. Company creation/recovery remains a separate future increment.

Verification: 22 new application integration tests; 315 affected tests pass with the geographic-executor composition test deliberately deselected; 51 workspace assertions; full app/host Ruff, eleven README Python examples, JS syntax and offline source/wheel build pass. Runtime instructions are included in the wheel. The merged offline span-grounding experiment passes 366 tests using its documented scratch basetemp. Three real-model proposal/reply probes on owner wording verify approval, unchanged acknowledgement and city-only clarification; six calls report US$0.02953950. Later send-failure/event-time/refused-change guard refinements have offline regressions; runtime prompt is unchanged. No geographic evaluation or geographic budget was used.

Remote [CI run 40730039449](https://github.com/haf330/WASEL/actions/runs/40730039449) passed both Python 3.12/3.13 jobs for exact application `6c8c7846b06d0df1ea87246a90de02e2abeefd29`, including the existing locked test/lint/README/build workflow. This is offline CI, not a live geographic campaign.

Dashboard **27/59** adds a narrowly completed transient intake/check/review composition item; general multilingual intake, corrections and real-channel review stay white because broad acceptance/integration are incomplete. T001/real incomplete-data retention and company capabilities remain unresolved; portable model optional-field deletion is unimplemented. Submission/recovery failure choices, batches and live channels require their separate agreed increments. Preview port 8768 is for the connected workflow; older in-memory sessions remain on earlier ports. Paired branches are published separately from shared main; see the current handoff for exact refs.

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
## Offline Stage 2 preparation artifact — 2026-10-28

Workspace [PR #1](https://github.com/haf330/WASEL-workspace/pull/1) consolidates the published records and experiment while preserving main's owner-directed geographic pause. This workspace integration does not merge the separately published application task `ecb8765` into application main `03fb2e6`; existing product implementation/CI evidence remains tied to its stated task checkpoint.

The [span-grounding experiment](../experiments/stage2-span-grounding/README.md) is now preserved as reusable workspace material, with a flat intermediate record, exact source-span checks, conservative completion/correction/summary gates and a separate candidate evaluator. It includes 42 synthetic full conversations, 117 proper prefixes and 12 deliberate wrong-output controls. This is preparation for a later extraction experiment; it does not complete `wa-intake`, `wa-summary`, live NLP reasoning, company integration or any existing dashboard item. Independent reference review, held-out candidate predictions and Makeen methodology verification remain pending. No external LLM or Google API calls were made, and the application checkpoint is unchanged. Future substantive work must at least commit its intention under `workspace_intentions.md`, as requested by the owner.

## Stage 2 checked WhatsApp order review/confirmation — 2026-10-27

Application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf` is published on paired `codex/order-review-confirmation` task branches, based on application `03fb2e6` / workspace `d66dea0`. Reservation `70f3b7f` and clarified scope `6014b2e` were published on workspace main before product edits. Shared main integration is not claimed. Stage 1 live verification and resolver/provider work remain separately owned; neither was changed.

`OrderReviewer` accepts one complete WhatsApp request/matching checking result and trusted recipient/conversation. It sends a deterministic ordinary full summary through the existing messaging port, including exact price/currency and supplied optional details without internal routing. A trusted unambiguous approval correlated to the exact stored summary establishes presentation and approval together; separate read/display receipts are not mandatory. Delivery/acceptance alone never confirms. Structured synthetic events establish neither language interpretation nor message delivery/human viewing. Company website confirmation remains company-owned.

`OrderReview`, `ReviewKey`, `SummaryReply` and `OrderReviewStore` are new records/seam; `SQLiteOrderReviews` persists latest complete review state with revision comparisons and atomic metadata audit. Explicit schema v3 migration adds one table and preserves prior records. Existing databases require explicit `db-upgrade`. Real-data storage remains disabled. Explicit invalidation survives restart; only new checker execution can install checks through the workflow after invalidation. Caller/integration owns reporting external staleness and dependencies own actually current evaluations. No expiry or caller-supplied freshness timestamp is invented. Unchanged business approval survives geography/context refresh but its use remains gated on matching nonblocking checks. Business corrections clear approval/summary, recheck and require a new full summary and approval.

Failure handling: blocking/invalidated checks and uncorrelated replies are explicit refusals; geographic uncertainty stays nonblocking. Save summary association before sending; unknown/interrupted sends never automatically resend. A trusted exact correlated reply can settle an unknown send acknowledgment. A definitive failed send can be explicitly attempted once again with a new message; there are no hidden retries. Concurrent invalidation/correction prevents stale in-flight writes. Cancellation/programming errors propagate and leave checking invalid. Existing storage conflict/unavailability/corruption/unknown-commit categories remain distinct; audit/state writes are atomic.

Verification: 67 new integration tests pass, covering existing checker/company HTTP, recording messaging and actual SQLite restart, corrections, binding, migration, concurrent revisions, rollback and lost acknowledgment. Runnable `python -m wasel_runtime.order_review` demonstrates restart gating and optional complete price correction in temporary synthetic state. All 957 tests, Ruff lint/formatting, eleven README examples and offline source/wheel builds pass locally; [remote run 40577362622](https://github.com/haf330/WASEL/actions/runs/40577362622) passes Python 3.12/3.13 checks and package builds for this exact application SHA. Dashboard **26/58** splits completed structured review from unimplemented natural-language conversation; source/export regenerated and structurally checked, without visual browser QA.

No collection, incomplete retention, free-text/LLM interpretation, live WhatsApp integration, creation/recovery, batches, framework or replacement architecture is added. Confirmation evidence is for the later automatic-submission workflow, without an additional merchant submission step. T001/company integration/retention gaps remain open. Reconciliation remains cancelled and archived insights add no scope. The historical learning map remains pinned to `51a9afb`.

## Stage 2 shared complete-order checking — 2026-10-27

Integrated application `03fb2e61510b744e8efb06b73d97ce790b79d8c0` on shared `main`; [GitHub run 40556437561](https://github.com/haf330/WASEL/actions/runs/40556437561) passed Python 3.12/3.13 checks including package builds for this exact SHA. The paired completed task branches were integrated by fast-forward on 2026-10-27. Workspace integration closure is in `team_handoff.md`; scope and dashboard remain 25/57.

Completed executable slice: one complete structured order plus established account/country/applicable company geography, existing geographic port, WhatsApp company-validation port and explicit company-owned portal/warehouse checks. Exact full-request binding includes company definitions, account snapshot, metadata and decimal representation. Partial findings survive reported failures; company blocking stays distinct from nonblocking geographic review. Invalid returned reports become safe bound failures; cancellation/programming errors propagate. No new retry policy, framework or resolver/provider edits.

Verification: **890 tests** including 50 new synthetic integration cases, eleven README examples, Ruff lint/formatting and runnable loopback demo pass locally. Existing geographic execution composes with scripted responses in a test; demonstration geography is replayed. No live reasoning/company parity is established. The demo uses isolated temporary synthetic state. Complete collection, correction conversations, confirmation, creation, search, incomplete retention and other Stage 2 work remain incomplete. T001/company questions and separately owned Stage 1 live verification remain open.

Completed UTF-8 branches were integrated by fast-forward into both main branches (`7e3f0ca` application / `9f3b1ef` workspace). Published reservation `8c1ba99` preceded product edits; paired implementation branches are `codex/shared-order-checking`. Dashboard **25/57** adds a separate completed shared-checking item and leaves correction conversations white. Source/export are regenerated and checked structurally; no new visual browser QA is claimed. Older dated counts/statuses below are historical checkpoints.

## Simulator text portability correction — 2026-10-27

Application `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b` on `codex/fix-simulator-utf8` preserves Arabic in simulator TOML settings, geography/account/scenario JSON fixtures and administration output on legacy Windows encodings. Five regressions fail before the fix and pass afterward; all 840 tests, eleven README examples and Ruff checks pass. Reservation `0a5dfef` preceded edits. This extends existing Stage 0 functionality without adding scope, changing accepted decisions or advancing the 24/56 dashboard. No live/provider calls or paid evaluation ran for this task. Publish the paired task branches; main integration and the separately owned Stage 1 live acceptance remain pending.

## Stage 1 code checkpoint — 2026-10-27

UTF-8 correction — 2026-10-27, application `fff658228075a19a6a8eed8f260cf6f6c3f21e1f` on `codex/fix-geography-utf8`: geographic CLI/settings files use explicit UTF-8, report files preserve Arabic and console JSON is safe on legacy encodings. Five new offline regressions fail before the correction and pass afterward. All 835 tests, eleven README examples and Ruff checks pass locally; this task made no paid or live calls. Reservation `47e2737` preceded implementation; the user subsequently authorized committing the work. This task branch awaits integration into shared `main`. Stage scope and the 24/56 inventory are unchanged. Credentials are reported supplied in the separate live-verification reservation; required Stage 1 live verification remains incomplete.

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


Implement small increments together. The stages below are proposals; revise their scope and order when evidence supports a better approach. Define acceptance criteria for each selected increment before implementing it.

The browser-ready planning progress map is `latest/implementation_progress.html`, outside the application repository. Its editable inline source is `latest/implementation-progress-source.html`; regenerate the browser page with the visualization renderer after source edits so it retains its standalone theme and utilities. It shows proposed flow positions and separates implemented contracts from future runtime workflows. Keep its item status/evidence current with each verified increment: white means planned; green means implemented and checked. Set an item's `done` flag in the source only when its described scope is complete; the diagram and bar recalculate from those flags. Keep the browser-ready page regenerated from that source. This is a maintained snapshot, not a live repository monitor. The current count is 40 of 73 mapped WASEL work items; the Increment 3 item stays pending until model-quality acceptance. Two external company-owned website steps are excluded. Item counts are not estimates of effort or production readiness, and the proposed inventory can change as design proceeds.

## Current progress — 2026-10-27

- Accepted Stage 0 scope is complete. Application code is published and both remote CI jobs pass; this workspace checkpoint records the paired handoff and dashboard.
- Published checkpoints: contracts/settings `40cb311`; SQLite memory `12c6378`; synthetic simulator/HTTP `fddda60`. Final CI/audit/package commit `f800d39` is published and verified by the linked GitHub run.
- Stage 1 execution code exists but live acceptance remains separately incomplete. Stage 2 has the bounded complete-order checking slice above; later intake conversations/creation and Stages 3–4 execution remain incomplete; the structured review/confirmation slice is described above. Real company capabilities and incomplete-input retention remain unverified/open.
- The dated completed-increment sections below retain historical scopes and test counts; the current status above supersedes their execution omissions.

## Repository setup and commit policy — 2026-10-26

Documentation-only connection map — 2026-10-26: the workspace owner requested a detailed diagram of every contract, function and object. `latest/system-map/` now provides an interactive map and full text/Mermaid reference at application `51a9afb`. It covers every production declaration, field, enum value and module assignment, including private helpers and inline timestamp factories, with separate proposed flow and external-gap views. Coverage was checked against the Python syntax tree and imported runtime model fields, required/nullable semantics and enum values. All 465 existing contract tests pass. Browser checks cover object/function/value selection and narrow/normal layouts. Product README reviewed; no product source, setup, dependency, accepted decision or planned feature scope changed. The progress dashboard remains 8 of 44 and is unchanged.

Readability revision — 2026-10-26: replaced the initial six-view reference-browser layout with a diagram-first case tree and four aligned request/interface/result rows. Human-readable labels sit above exact identifiers. Full source coverage remains available through the definition selector and expandable details. Browser verification covers diagram selection, every definition, desktop/narrow layouts and runtime errors. This changes presentation only; application `51a9afb`, product README and the 8/44 progress dashboard are unchanged.

The user requested local/GitHub version control and regular commits. Preserved the already initialized application repository and committed the existing verified snapshot as one baseline, without inventing separate historical commits. Created private `haf330/WASEL`, configured origin, pushed main and verified that GitHub's branch SHA equals local HEAD. Only 26 application files are tracked: source, tests, README, package metadata, dependency lock and ignore rules. Planning, coding-agent instructions and prior workspace changes remain outside that application history.

Added the Git workflow to workspace `AGENTS.md`: commit each completed verified application increment unless instructed otherwise; stage explicit task paths/hunks; review staged contents and check for secrets/unrelated artifacts; preserve user work and repository boundaries; report commit/checks/remaining changes; push only when the current task or ongoing user instruction authorizes it. Initial creation/push is complete. No branch protection, CI pipeline, pre-commit hook or later product capability is claimed.

Verification: 465 tests, Ruff lint/formatting and eight README Python examples pass after recreating `/tmp/wasel-order-model-venv` from locked dependencies. Ignore-rule probes verify 20 excluded and 10 permitted example paths. The initial file inventory and complete staged patch were checked for expected paths and known credential patterns; the working tree is clean and main is synchronized. Reviewed all three living documents and product README; updated the existing package dashboard item's repository evidence and regenerated the standalone page. Count remains 8 of 44; no new feature item or runtime behavior was added. Dashboard source/export consistency, totals and JavaScript behavior are checked structurally, without visual browser QA.

## Shared workspace and consistency process — 2026-10-26

The user approved a private workspace repository, equivalent evidence-driven small-increment behavior across both agents, teammate access and cleanup of duplicate transfer material. Kept root `AGENTS.md`/`latest/` authoritative and initialized fresh workspace history, preserving the legacy parent's complete metadata/refs, unstaged/staged patches and pre-migration hashes in ignored `archive/local-only/2026-10-26-workspace-setup/`. All nine exported latest files and 281 archive files matched originals before migration, excluding OS metadata. Moved transfer folder/ZIP and local artifacts into that recovery archive instead of deleting them. Renamed one historical PDF for portable checkout without changing bytes; its original path/hash are recorded. Application history, tracked contents and remote are unchanged.

Created private `haf330/WASEL-workspace` and invited verified existing WASEL collaborator `MoustafaJarjour` with write permission. Invitation creation is not acceptance or confirmation that the teammate has cloned/synchronized. Current sharing is checked via GitHub, not inferred from local notes. Application collaboration access is unchanged.

Root `AGENTS.md` now explicitly requires evidence before design, meaningful unresolved yes/no questions with recommendations, preserved accepted decisions, narrow implementation authorization, real LLM checks for reasoning behavior, exact documentation/dashboard updates and focused commits. New `team_workflow.md` defines safe fetch/fast-forward start, published scope/owner reservations, separate branches for independent concurrent work, and application/workspace commit pairing. New `team_handoff.md` records application baseline `51a9afb9ed18c7e7c10e5cf6173972de1f86f6e7`, checks and active work. No product increment is authorized by workspace setup; geographic-resolution operation remains a next discussion proposal.

The README gives teammate clone/start commands for the two independent repositories. Workspace publishing excludes the application, local migration backups, secrets, machine state, caches and archived temporary previews. Root canonical files replace editable transfer snapshots. Publishing is not atomic across repositories; pending pushes/integration and stale/offline states must be reported. Instructions do not force compliance. No branch protection, CI gate, mandatory peer approval, hook or automated live sync is configured.

Verified the unchanged application baseline, ignore boundaries, preserved-content hashes, staged file inventory/credential patterns and fresh workspace history, and checked published refs/private visibility. Reviewed all living documents and product README. Updated the existing package dashboard item's shared-repository/process evidence and regenerated the standalone page with the available visualization renderer. Structural source/export checks retain 8 of 44 whole-project items; no browser-policy bypass or visual browser QA is claimed. The source of truth for future paired handoffs is `team_handoff.md`, not this historical setup record.

## Order model discussion — 2026-10-22

- Questions 2–5 accepted: a shared internal format across companies, Talabetak first, company-specific field names outside the core model, and a common internal model for WhatsApp and portal intake.
- Question 1: support explicit single-order and batch-order intake paths. Batch intake groups at most 10 orders for one merchant without a batch ID or persisted batch entity. Support spreadsheet/CSV input, multi-message intake, explicit completion, per-order editing/removal, collective or selected confirmation, partial success, and safe retries.
- Question 6: user delegated the choice. Use company-facing fields and policy, mapped internally to the same model for warehouse, portal, and WhatsApp input.
- Question 8 accepted: distinguish order information being prepared in WASEL from the official company order returned after submission. This does not decide separate database tables or resolve T001 about retaining incomplete information.
- Question 9 accepted: real WhatsApp/LLM calls belong in the intake workflow; order construction and deterministic validation run locally. Include real integration testing as the relevant workflow is built.
- Question 7 remains undecided. Track company clarification in `questions_for_talabetak.md` (T001).
- Question 10: the user rejects excluding real LLM calls from implementation testing. Exercise real LLM behavior as relevant workflows are built; the data model itself defines structure and validation, while the workflow invokes the LLM. Provider and model selection remain open.
- Question 11 accepted: each draft gets a unique WASEL identifier.
- Question 12 corrected the deployment assumption: one separately hosted instance per company, reusing core operations with company-specific adapters and policy. No shared multi-company service or per-order tenant routing. Question 13 is resolved by deployment configuration. Questions 14–100 have been answered or marked for clarification; see the answer ledger and proposed fields in `order_model_questions.md`. The proposed name `CanonicalOrderDraft` refers to order data being prepared, not a prototype of the application. Incomplete-order lifecycle and persistence remain unresolved.

Customer and phone rules remain tentative pending T002. The answer ledger and proposed field definition are in `order_model_questions.md`; amendment, receipt-fee integration, and role-enforcement contract questions are in T003–T005. Product rules for price/fees, parcel multiplicity, and entry-based confirmation are now agreed. The first order model is implemented; external contract questions remain open.

---

## Completed increment: order draft model

- Implemented: immutable complete intake snapshot, generated draft UUID, explicit merchant/staff provenance, source channel/references, customer/address fields, exact order price, USD/LBP resolution, positive parcel count, optional parcel/preferences, and UTC timestamps.
- Implemented: portable phone metadata validation with country context, canonical E.164 storage, 00-prefix normalization, and unknown-field rejection. Company-specific output formatting remains an adapter responsibility.
- Verified on Python 3.13.5: 50 tests pass; Ruff lint and formatting pass; locked offline dependency sync succeeds.
- Local workspace note: macOS marked generated `.venv` path files `_editable_impl_wasel.pth` and `_virtualenv.pth` as hidden. Python 3.13 skipped them. Clearing the flags restored imports briefly, but the flags returned. Verification now uses `UV_PROJECT_ENVIRONMENT=/tmp/wasel-order-model-venv` outside iCloud. The README documents how to select an external environment; the README example also runs successfully.
- Verification scope: unit tests for valid/invalid inputs, multiple field errors, currency resolution, precise prices, phone portability, JSON round trips, multiple parcels, timestamp consistency, and separation from later submission/receipt state. See the application README for runnable commands.
- Not included: persistence or incomplete-input storage, confirmation/authorization enforcement, edit history, geography, batches, API/LLM/WhatsApp calls, or company order creation. Authentication must supply trusted entry context; model validation does not authenticate it.
- The next increment was `GeoResolution`, completed below. The omissions above describe the order-model increment's scope, not the subsequent result contract.

## Completed increment: GeoResolution contract — 2026-10-23

- User approved the result contract and authorized implementation. Separate immutable result linked to one draft, with a fingerprint of the exact stored address inputs and explicit country context. No result means not evaluated yet; no geographic result is required by the order model.
- The earlier proposal for separate geographic/routing statuses was rejected as unnecessary. One status is implemented: resolved requires locality, branch, and route; unresolved retains incomplete conclusions; failed records a technical failure. Zone and country are optional. Locality is a named area, not a coordinate. The final locality/branch/route requirement supersedes the earlier proposal to resolve routing without locality or require branch alone.
- Implemented: shared reason codes, supported partial results, UTC evaluation time, optional evidence references and mapping version, and a derived operations-review flag. Failed results need a technical reason, not an invented geographic explanation. No coordinates, candidates, confidence scores, free-text notes, result UUID, separate status fields, or raw provider/LLM responses.
- Implemented: fingerprint creation and draft/input matching helpers. Address/context edits make a result stale; unrelated edits do not. Mapping version is recorded only; company-policy freshness and assignment validity remain the caller's future responsibility. No company defaults or mappings were added to the core.
- Accepted future reasoning design: interpret address text and relevant company area definitions together, allowing informal names, landmarks, spelling/script variants, and operational boundaries. Do not assume exact string matching after an isolated localization step. One tool-supported LLM workflow is the starting direction; further model calls depend on evidence and retrieval needs. This increment implements no LLM-powered behavior and makes no network calls.
- Verification: 110 tests pass (50 existing order tests and 60 geographic-contract cases); Ruff lint and formatting pass. Tests cover required fields, complete/partial/failed results, contradictory statuses/reasons, excluded fields, immutable data, JSON round trips, UTC time, and stale-input detection. Synthetic branch/route IDs test the contract only; no real company assignments are verified.
- Documentation and company questions: architecture, structure, application README, and order-model ledger updated. T006 tracks authoritative mapping data, dispatch versus fixed-route semantics, and delivery of review flags to operations. T001–T006 remain open; no company API behavior is claimed.
- Subsequent component: OrderCaseFile was discussed and implemented below. Resolver, ports, adapters, mappings, LLM/provider integration, persistence, operations notification, and Stages 1–4 remain unimplemented.

## Completed increment: OrderCaseFile contract — 2026-10-23

- The user settled the revised contract for WhatsApp and website orders and explicitly authorized implementation. Added `domain/cases.py`, `OrderCaseFile`, `OrderConfirmation`, `OrderSubmission`, `SubmissionStatus`, exports, and focused tests. CanonicalOrderDraft and GeoResolution are unchanged; no dependency changes.
- The case reuses the draft UUID and holds a complete snapshot, explicit nullable country context, optional matching current geography, optional confirmation/submission records, a top-level company order number, and UTC timestamps. No case UUID, persisted batch, embedded conversation, receipt calculations, or delivery lifecycle is added.
- Website/company-owned creation can be linked without fabricated WASEL confirmation/submission history. Actual company outcome notification/lookup and internal persistence remain unimplemented and unverified. Internal case retention duration remains to decide, separately from incomplete-input retention under T001.
- Confirmation records actor/time/evidence and binds approved business content to order/merchant identity. Internal metadata and geography are excluded. All attempted WASEL submission states require matching confirmation; authentication and merchant/staff authority enforcement remain future integration responsibilities.
- Submission records distinguish not attempted, pending, accepted, rejected, definite technical failure, and unknown outcome. Attempted records require a request UUID, submitted order snapshot, and actual event time. Rejected/failed require reasons; accepted requires the company number. Immutable submitted order/geography/context remain independent of later routing conclusions. Future adapters must preserve exact translated company parameters; no raw payload/credential storage or retry execution is implemented.
- Derived operations review includes missing geography as well as unresolved/failed results. Geography never blocks this data contract. Current/submitted geographic matching, confirmation matching, outcome consistency, and UTC event ordering are checked. Mapping freshness, geographic correctness, external event truth, transition history, and company permissions are not established by these models.
- Verification on Python 3.13.5: 189 tests pass (110 existing plus 79 new case-contract cases); Ruff lint and formatting pass. Tests cover both entry paths, stale business/geo inputs, routing changes with frozen submitted inputs, all submission outcomes, evidence requirements, timestamps, immutable nested records, excluded fields, exact prices, and JSON round trips. All four README Python examples pass.
- Verification used the existing external environment `/tmp/wasel-order-model-venv`. The first uv invocation could not write its default cache within the tool sandbox; checks ran successfully through the already installed Python/pytest/Ruff executables without changing dependencies.
- Reviewed and updated the three living documents, product README, and discussion/answer ledgers. API/identity/routing contracts remain unverified under T002–T007. No LLM-powered behavior was implemented, so no LLM call was needed. Stages 1–4 remain unimplemented.

Accepted core-flow decisions are recorded in `core_order_intake_discussion.md`. They are future behavior rather than implemented workflows: menu entry with explicit completion, shared company/WASEL checking, natural-language correction, full summary, authorized confirmation, automatic submission, and company-record lookup after uncertain creation. Website calls checking before company-owned creation. Account context is fetched at operation start and reused; merchant-specific restrictions remain company-owned. The company adapter must report actual creation results to link the internal case. The operations fallback remains a suggestion.

## Completed increment: company order-validation contract — 2026-10-23

- Authorized after the contract discussion. Implemented four immutable records in `domain/validation.py`, severity/status enums and exports, plus only `CompanyOrderValidationPort.validate_order(request)` in `ports/validation.py`. No new dependency or existing model change.
- Request: complete order, operation-start account context, required nullable country context, and optional matching geography. Validate merchant/actor/entry consistency without claiming authentication or current permission.
- Result: draft/input references, actual UTC evaluation time, completed/incomplete/denied/temporary-failure/invalid-company-data status, errors/warnings with canonical affected fields, unavailable checks with explicit required flags, and safe whole-failure reasons. Preserve reliable partial findings. Derived `blocks_submission` distinguishes required unavailable checks from optional ones; passing this gate is not creation authority.
- Versioned full-request fingerprint and matching helper detect all changed stored inputs, including metadata, account/geographic snapshots, and timestamps. This conservative matching does not verify policy freshness or external truth. Results stay separate from OrderCaseFile; incomplete-input retention under T001 remains open.
- The interface documents company rule/merchant ownership, no creation/reservation during checking, brief bounded safe temporary-validation retries, and the website/WhatsApp distinction. Real adapters, check execution, authentication, retries, prompting, confirmation, creation, persistence, simulator, and Stages 1–4 remain future work. No suggested replacement values or extra approval step.
- Verification: 316 tests pass, including 63 new contract cases; Ruff lint and formatting pass; all six README Python examples pass. Synthetic findings/adapter only; no live company/API/LLM checks. Existing dependency lock and contracts are unchanged.
- Reviewed all three living documents and product README. Updated discussion/answer status and T002 investigation status; company capabilities remain unverified. Progress source marks only the validation-contract item complete, moving from 5 to 6 of 42; regenerate the standalone browser page with the visualization renderer.

## Completed increment: company order-creation contract — 2026-10-24

- User accepted structured input rejections and distinct authorization denial, then accepted workflow-owned check gating without passing the validation report, separate lookup/reconciliation, workflow-controlled creation retries, and no order findings on access denial. The user then explicitly authorized implementation.
- Added `domain/creation.py` request/result records, `CompanyOrderRejectionKind`, exports, `ports/creation.py` with only async `CompanyOrderCreationPort.create_order(request)`, and `test_company_creation.py`. Existing record schemas and dependencies remain unchanged.
- Request contains complete order, trusted operation-start account context, matching confirmation, submission UUID, explicit nullable country context and optional matching geography. Validate merchant/actor/entry/confirmer consistency and business approval, without claiming authentication or current access. The workflow owns check completion; no validation report is required by creation.
- Result reuses `OrderSubmission` for exact submitted inputs, reference, UTC outcome-recording time and reason. Only accepted/rejected/failed/unknown are returned. Acceptance requires official company number; other outcomes forbid it. Input rejection requires structured blocking errors; denied access contains no findings. A definitive refusal whose cause cannot be mapped retains its reason without fabricated input/access classification. Definite technical noncreation is failed; uncertain creation remains unknown, including unusable claimed success without an official number.
- Full-request fingerprint and `matches_request` check exact reference/snapshots/country and outcome timing. Decimal JSON strings retain stored precision. These checks do not prove external events or retry safety. The result can supply submission/number to a newly validated existing case; it performs no mutation or storage.
- Company owns current permission and merchant restrictions. Adapter owns translation/authentication and preserving exact translated parameters. Later workflow owns creation retries and reconciliation, without hidden adapter repeats. Lookup was left for the next contract increment, completed below; tool and recovery execution remain future work. Retry limits/timing and unavailable/inconclusive lookup handling remain open; T007 capabilities remain unverified. Website creation stays company-owned. Existing adapter-owned account/validation retry decisions remain unchanged.
- Verified: 382 total tests pass (66 new), Ruff lint/formatting pass, and all seven README Python examples pass, using `/tmp/wasel-order-model-venv`. Tests exercise supplied facts and a tiny synthetic adapter, not a real company/LLM connection. No workflow, real adapter, authentication enforcement, company API call, lookup, retry, persistence or simulator is implemented.
- Reviewed all three living documents and product README; recorded accepted discussion decisions and external investigation questions. Added a separate creation-contract dashboard item, giving 7 of 43 tracked items; submission/recovery remain white. Regenerated the standalone page with the visualization renderer and verified byte-for-byte renderer output, exact embedded source/styles, graph references, totals, status details and selection behavior for source/export JavaScript at 360/736/1024 widths using a DOM stub. This is structural/runtime checking, not visual browser QA. The previous local-file security restriction was not bypassed.

## Completed increment: company order-lookup contract — 2026-10-24

- Authorized after all five choices were settled. The user clarified when lookup fires, then accepted operation without a returned creation result. Accepted future triggers are unknown creation or resumption of an interrupted unfinished submission that may have reached the company. A prepared request alone and pending state while creation still runs are not triggers. Reliable request/attempt retention and trigger execution remain future work.
- Added immutable `CompanyOrderLookupRequest`/`CompanyOrderLookupResult` in `domain/lookup.py`, `CompanyOrderLookupStatus`, exports, only async `CompanyOrderLookupPort.lookup_order(request)` in `ports/lookup.py`, and `test_company_lookup.py`. No existing record schema or dependency change.
- Request reuses the exact original creation request and lookup-operation AccountContext, with matching merchant. Preserve the original account snapshot; later lookup context is separate and current permission remains company-owned. No creation result or new lookup UUID is required.
- Result binds submission reference and full lookup inputs, with actual UTC time, status, official number only for found, and required safe reasons for other outcomes. Found needs authoritative correlation. Not_created needs definitive company evidence described in its reason; an empty search cannot establish completeness, visibility or that the dispatched request cannot finish later. Otherwise use inconclusive. Denial, temporary unavailability and invalid company data remain distinct. Records check claims, not evidence truth.
- Full-request fingerprints preserve exact decimal strings and all original/lookup context. Matching checks reference, fingerprint and time at or after original confirmation and lookup-context establishment. Results stay separate from submissions/cases. Tests demonstrate constructing a validated accepted case from found and the original inputs without changing prior unknown records; no mutation, history retention or workflow is implemented. Not_created does not invent creation rejection/technical failure or authorize retry.
- The later workflow owns repeated lookup attempts, waits and limits; adapters translate/authenticate one logical lookup without hidden repeated-lookup retry/polling or create calls. Account/validation retry ownership is unchanged. A later agent tool may take the saved reference while trusted code obtains original inputs/context; no tool or recovery workflow is added. Website-created orders without WASEL submission history, general search and amendments remain outside this contract.
- Verified in `/tmp/wasel-order-model-venv`: 465 total tests pass (83 new), Ruff lint/formatting pass, and all eight README Python examples pass. Synthetic facts/test adapter only; no real lookup, company/LLM calls, authorization enforcement, persistence, retries, workflow or simulator executes. T001 and T007 remain open; retry timing/limits and unavailable/inconclusive recovery are undecided.
- Reviewed all three living documents and product README; recorded the accepted choices/trigger and external evidence questions in the discussion ledger and T007. Added a separate lookup-contract dashboard item: 8 of 44 whole-project items complete, with recovery/tool execution still white. Regenerated the standalone page with the visualization renderer. Source/export agreement, totals, graph references and JavaScript selection behavior are checked structurally; no visual browser QA or bypass of the prior local-file restriction.

## Completed increment: geographic operation contract — 2026-10-26

- Authorized after the geographic essentials questionnaire and follow-up explanations. The user directed continuing the staged plan. Published task reservation before application edits, based on application `51a9afb` and workspace `2d44945`.
- Implemented `CompanyGeoAssignment`, `CompanyGeoArea`, `CompanyGeoSnapshot`, `GeoResolutionRequest`, `GeographicResolutionPort.resolve_geography`, exports and deterministic `accepts_result` checks. The operation returns only the existing `GeoResolution`; no new result or changed existing schemas/dependencies.
- Company snapshot captures source/scope, explicit complete-versus-partial coverage, optional version, named/described/aliased areas and supplied permitted assignment combinations. Missing assignment fields stay unknown; invalid records fail validation without invalidating the order. Applicability and company authority remain integration-owned.
- Checks reject mismatched address/context, invented versions/identifiers, cross-combination assignment mixing, missing assignment evidence and outside-coverage claims without a declared complete scope/source. Consistency is not proof of actual exclusion, geographic truth, applicability or freshness. Definitions/evidence changes require reevaluation even if the existing address fingerprint still matches.
- Accepted execution obligations include optional maps lookup, missing/broken links not preventing otherwise supported resolution, case-by-case LLM evidence judgment and intake-owned clarification/edits. No resolver, provider contract/adapter, LLM call, timeout/retry implementation, channel endpoint, configuration loader, persistence or operations notification is added. Stage 1 reasoning remains incomplete and will require real LLM verification; model/provider, numeric limits and representative live cases are still open. T001/T002/T006 remain unresolved/unverified as applicable.
- Verification: 524 tests, including 59 new geographic-operation cases; Ruff lint/formatting; nine README Python examples. Synthetic supplied facts/test double only. All three living documents and product README reviewed/updated. Added a separate contract dashboard item and regenerated its standalone export: 9 of 45 complete. Structural dashboard verification does not claim visual browser QA. The separate learning map remains pinned to its historical application checkpoint `51a9afb`.

## Geographic evidence contract — implemented 2026-10-26

- Implemented minimal text-or-link request, explicit nullable country restriction, caller result limit, source-referenced intermediate findings and UTC result reports. Distinct completed/empty, partial/incomplete, unsupported, unavailable and invalid-data outcomes preserve uncertainty. Full request binding, finding count and known-country checks are deterministic; no geographic truth or freshness is established.
- `GeographicEvidenceProviderPort.lookup_evidence` is separate from the existing resolution interface. Both channels will share the resolver. Multiple findings are intermediate evidence; the final result remains one GeoResolution. Provider adapters own brief bounded transport retries within the resolver budget; the resolver chooses searches; its caller owns full reevaluation. Numeric budgets, actual providers/capabilities, propagation and execution remain open.
- Verification: 585 tests (61 new), ten README examples and Ruff lint/formatting pass. Records/interface only; no live provider or LLM behavior. Stage 1 reasoning requires real LLM evaluation. Existing schemas/dependencies remain unchanged. Dashboard 10 of 46, with evidence contract separated from incomplete integrations/reasoning; source/export and graph/selection checks are structural, not visual browser QA. T001 and company gaps remain open. Historical learning map stays pinned to `51a9afb`.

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

Implemented subset: `wasel_core.checking.OrderChecker.check_order` executes the complete-order shared checking operation described above. `wasel_runtime.order_checking` supplies a labelled synthetic demonstration through existing ports/HTTP. The separate structured review/confirmation slice above is implemented; the proposed graph, channel endpoint, collection/free-text correction and submission below remain incomplete. Stage 1 resolver/provider work remains owned by its separate reservation.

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
