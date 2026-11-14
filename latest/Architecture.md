# WASEL — Portable Agentic Logistics Brain Architecture

## R158 — delay question set 20/24 + 4 other — 2026-11-15

First run of the approved delay question set (M113) on app `3a01124`: 8 points × 3 decide
calls, inputs built offline. Hand grades: 20 acceptable, 4 other, 0 unacceptable. All four
others are read-only order_details checks: every DL05 sample checked current and submitted
details before the order-change report (live R155 reported directly), and one DL08 sample
checked because the wake reason `order_changed` read as an order data change. 24 calls, no
retries, USD 0.014404420. All D5 checks have now run; open label question: is a check before
an order-change report acceptable? Record, grades and review in R158.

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


## Revised-plan increment 1: open task context — 2026-11-13

Owner approved the research-refined plan in separate increments. Workspace open now
defines investigation and permitted handling as its goal, with no speed target.
Open-specific role limits replace contradictory inherited role data in all named
calls, including writers, manager readers and reminders. The playbook retains item
IDs, alternate sources and causal links; it is guidance, not a compulsory workflow.
No new authority or gates. Split/menu/facts and application `22e8229` are unchanged.
161 affected offline checks and Ruff pass. Four authorized read-only Luna checks
(R128) retain weak question priority and a semantic citation error; no reliability
or baseline-improvement claim. No new live play/bench. Evidence/progress, focused
decision guidance and measurement remain later authorized increments. See the
[increment record](../experiments/coordination-chain/open/instruction_increment_2026-11-13.md).

## Open baseline restored; proposed corrections — 2026-11-13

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

## Code-first investigation gates after R126 — 2026-11-13

The workspace open decider now records cited evidence for code-controlled evidence, handling, trip, manager and ready phases. Later questions require an open capability and exact neutral wording; only the existing sourced corrected-number call may be requested before a decision. Incoming/record/date changes invalidate gates for review. The existing decider still interprets evidence and labels free-text questions; no separate model gate or semantic guarantee. No application change or new company authority. See the [gate contract](../experiments/coordination-chain/open/GATES.md).

## Sequence and call/address guidance after R124 — 2026-11-13

Owner approved both lines in the workspace open decider: read actions as a sequence,
and distinguish calling to deliver from reaching the address. The specific line replaces
existing driver guidance; no rule requires calls before visits. Parcel-specific work is
deferred. R124 closed before any manager report was sent because both report wakes
failed. No manager decision or operational result. No runtime/schema/application change;
No new live play or bench, and live model improvement remains unverified. See the
[open README](../experiments/coordination-chain/open/README.md).

## Open experiment after R123 — 2026-11-12

The workspace-only [open design](../experiments/coordination-chain/open/README.md) now replaces existing guidance on record assumptions, question value, uncertain answers, disagreements and when to report. The decider may report unresolved differences; the correction rule stays. Code reuses successful case-trace tool checks unless a refresh reason is stated, across wakes; refused checks remain retryable. This is separate from automatic application reads. No production application change. Prompt quality remains unverified live; R123 predates these changes and ended at the manager report without a decision.

## Internal evidence consumer assessment — 2026-11-12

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

## Frozen R058 independent review — 2026-11-12

[Review note](../experiments/coordination-facts/r058_independent_review_2026-11-12.md).
Guided source review finds traceable correction/history but no demonstrated
standalone comprehension. Active no-answer outcomes coexist with corrected call-kind;
relay identity needs original dialogue. Stop expanding the prototype on this evidence.
No semantics, D1 approval, application/runtime policy or dashboard/count change.

## Saved-case evidence review — 2026-11-12

The [R058 walkthrough](../experiments/coordination-facts/saved_case_walkthrough_2026-11-12.md)
uses a manually supplied interpretation of saved invented dialogue with existing
inputs and unchanged reducer/projection/report. It preserves an explicit call
correction, uncertain literal scopes and a staff relay. Benefit is limited: history
is traceable, but old outcomes remain active, comparisons repeat evidence and raw-only
merchant dialogue is absent from the report. R058 has no independent merchant/customer
disagreement or completed decision. No new semantics, D1 approval, runtime/company
policy, model-quality claim, application or dashboard/count change.

## D3 overlap projection implemented offline — 2026-11-12

The [D3 proposal](../experiments/coordination-facts/d3_uncertain_overlap_contract_proposal_2026-11-12.md)
recommends derived scope notices beside unchanged exact-key facts. P1–P6 and
D3-A/B/C were approved by the owner on November 12 for this isolated experiment;
`scope_comparisons` now derives every eligible active pair beside unchanged
exact-key views, with original assertion/source bindings and ordered reason flags.
The report appends undetermined comparisons only when present. No reducer/input,
correction/replay or fixture changes. All 43 offline tests and Ruff checks pass.
No D1 approval, runtime or dashboard change; no semantic overlap or model-quality claim.

## Coordination context after sync — 2026-11-12

The current [open design](../experiments/coordination-chain/open/README.md) reads
replies in its decider and keeps a model-written record; menu now reads whole replies.
These owner experiments remain workspace-only, with the first open play reserved.
The earlier E8 source-link mechanism/harness is superseded and removed. See the
[current assessment](coordination_next_increment_2026-11-12.md): propose D3 scope
uncertainty only within the isolated facts prototype, without runtime/policy adoption.
D1 remains unapproved; application main and dashboard counts are unchanged.

## Menu copy: one rule for corrected yes/no answers — 2026-11-11

Owner (haf330) replaced the E8-only correction mechanism (sections below, now superseded)
with one rule in the [menu copy](../experiments/coordination-chain/menu/README.md): every
yes/no checklist item stays visible to the reply reader after it is answered, and a later
plain yes or no from the same person replaces it; dependent items follow. Whether a reply
is a correction or a separate later attempt is the reader's judgment. Offline checks only;
not run live. The menu folder is haf330's; other sessions do not edit it without approval.

## E8 reader-only access check — live semantics incomplete, 2026-11-11

**Superseded 2026-11-11:** the harness was removed with the E8 mechanism (restore from `0ef2afd`).

A bounded [reader-only probe](../experiments/coordination-chain/menu/reader_review_2026-11-11.md)
now supplies seven fixed invented contexts to the unchanged reader, with structural
inspection and manual criteria, without coordinator/actions/sending. The one live
attempt returned `provider_access_denied`; no completion, six cases unattempted.
This leaves interpretation quality unverified. Provider access must be established
before a fresh authorized pass. No application, gate/reducer, prompt/schema, D1,
product/dashboard status/count or broader ownership change. M64/T009 remain open.

## Bounded E8 correction mechanics — 2026-11-11

**Superseded 2026-11-11:** replaced by the one yes/no rule above.

Owner-authorized workspace-only [menu increment](../experiments/coordination-chain/menu/e8_correction_review_2026-11-11.md)
links E8 to its reader statement and accepts explicit current-entry corrections
within the same thread/role/holder step. Gate applicability and fact/report evidence
agree for the tested trace; asked history is retained. No split/application change,
general event resolution or D1 adoption. Legacy links, withdrawal to unknown and
later-attempt selection remain unresolved. Live reader behavior is unverified.
Broader ownership/R109 remain with haf330; M64/T009 and dashboard counts unchanged.

## Workspace coordination redesign sync — 2026-11-11

Workspace `197e614` adds the [menu test copy](../experiments/coordination-chain/menu/README.md)
beside the redesigned split: code keeps facts/asked points and checklist state,
then offers allowed moves to a small pick call. This is workspace experimental
code owned by haf330, not application-main implementation. Main remains `3660ed6`,
redesign ref `47c47d7`; branch-only tools/settings are still required. R109 has
only an opening live message in the shared record. No broad quality claim.
[Sync assessment](coordination_sync_assessment_2026-11-11.md) recommends checking
explicit corrections across the reader-to-menu gate boundary before extending D1.
D1-A/B/C remain unapproved; M64/T009 and dashboard counts/statuses are unchanged.
The dated prototype entry below remains its own experimental scope.

## Coordination fact contract and isolated offline prototype — 2026-11-10

The accepted redesign direction recorded in the November 10 intentions puts facts,
procedure and stopping rules in code, with narrow model calls and conditional
checklists. [Review draft](../experiments/coordination-chain/fact_checklist_contract_2026-11-10.md)
specifies holder/possession and stored/called-phone facts, attributed histories,
corrections, waiting and reports. Its new semantics remain proposals; no runtime
change or acceptance gain. Second-search research is now shared at `506232e`;
checklist selection and T009 remain open. Main is
`3660ed6`; the current workspace split experiment depends on redesign-branch tools
at `47c47d7`, including `_require_replies_in`, absent from main. Coordination
ownership and M64's delay-trigger hold remain. Earlier entries are dated checkpoints.

Owner-authorized experimental implementation now exists in
[`experiments/coordination-facts/`](../experiments/coordination-facts/README.md):
a model-free immutable in-memory projection over literal CaseClaim/CaseEvidence
concepts, with exact sources, scoped histories/corrections, conservative differences
and independent question history. W1–W5 and adversarial A1–A8 pass 34 offline tests.
The [semantic review](../experiments/coordination-facts/semantic_review_2026-11-10.md)
records clarification-relationship, paraphrase and uncertain-overlap limitations;
no documented-contract defect was found and reducer behavior is unchanged.
The [D1 follow-up proposal](../experiments/coordination-facts/d1_clarification_contract_proposal_2026-11-10.md)
separates target interpretation from value supersession, with historical references
and disputed selections. It is documentation only; D1-A/B/C are awaiting approval.
This adopts no application policy and imports no runtime/storage code. No model
reasoning or runtime-integration claim; phone comparison, question selection,
interval interpretation and the report-send race remain outside it. Dashboard
scope/status/counts stay unchanged; haf330 ownership and M64 remain.

## Stage 4 agent redesign, investigation stage on a branch, proposal stage unchanged — 2026-11-04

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

Local application commit `6deda8a` adds M16–M17 case attribution to the existing simulated
coordination agent. A reply stays on its person's thread. One eligible case needs no routing model
call unless the reply explicitly names another order (M36). Several cases use one bounded structured
call to propose exact words for eligible cases; code validates the case, order and excerpt before
attaching. Ambiguity or failure leaves the reply durably unassigned and asks for clarification,
without blocking other work. A later explicit clarification can resolve the saved reply (M35–M38).
An identical order number across different merchants is held because the number cannot
establish merchant scope.
Case reads project assigned inbound excerpts, mask another order in a shared excerpt and redact
combined outbound text; cited claims cannot use words outside the assigned excerpt. SQLite schema
10 adds durable reply holds; run `db-upgrade`
on older synthetic databases. The full 1,861 tests pass, with Ruff and README
examples. On eight invented reply patterns × 3 live calls, 17/24 passed and 4/8 met pass^3;
seven clear replies were held, with no wrong case assignment observed. Model-reported cost was
$0.0020. The router remains pending an owner quality decision; these cases do not prove privacy.
One owner-approved low-cost comparison on the same 24 invented trials used GPT-5.6 Luna
without changing production settings: 20/24 correct, four unnecessary holds, zero final
wrong assignments, $0.0045252 reported. It missed all three Arabic split replies and
was slower, so the small sample does not justify a model switch.
Delay triggers, a background runner and real company/messaging adapters remain future work.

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

## Bounded explicit price-context guard — 2026-10-31

Intake now compares a proposed/current price with supported complete merchant
price clauses in its transcript, including existing address carriers and later
notes without a price proposal. Amount/currency conflicts set the existing price
hold; independent valid fields and raw evidence survive. Citation-only grounding
remains unchanged. Supported plain `تصحيح السعر ...` supersedes earlier context;
model flags/final-price wording alone cannot, and later conflicts reopen the hold.
No new schema, dependency, model, prompt or workflow. One reviewed current fixture
addition labels the supplied-context seam honestly: M3 2/3 → 3/3, with all history
and eleven earlier expectations preserved. R2 Dora/fuzzy routing, unsupported
language/general correction chains and broad acceptance remain open; dashboard
stays 32/64. [Exact boundaries and evidence](talabetak_candidate_baseline.md).

## Bounded bare foreign phone normalization — 2026-10-31

The existing model validator accepts bare ASCII country-prefixed digits only with
a known region and an exact valid E.164 interpretation. Distinct valid regional/
international numbers reject as ambiguous; `+`/`00` disambiguates. Both phone fields
share this check; existing national parsing, raw evidence and unknown-region guards
remain. No extractor, schema, dependency, phone-country inference or workflow change.
Five explicit reviewed current fixture values preserve all history and six earlier
grounding expectations. P2 5/10 → 10/10; uncited M3 and Dora R2 remain measured misses.
Routing/fuzzy limits, T006 and broader acceptance remain open; dashboard stays 32/64.
[Behavior, before/after evidence and remaining limits](talabetak_candidate_baseline.md).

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

## Bounded grounding wording/prohibition repair — 2026-10-30

Only the existing grounding recognizers change: full `الطرد قابل للكسر`, the
bounded `السعر النهائي` label, and whole-word `ممنوع`/`عدم` instruction guards.
Full instructions remain verbatim; clips and positive rewrites reject. Existing
occurrence, exact-value/currency, provenance and negation safeguards remain.
No intake workflow, schema, dependency, phone/routing or model/provider change.
Six explicit fixture `current_baseline` additions preserve all historical
observations. Sanitized F2: 1/2 → 2/2; F3: 4/8 → 8/8; M3: 1/3 → 2/3.
Seven desired misses remain across P2, uncited M3 and Dora R2; fuzzy retrieval,
owner-curated route authority/T006 and broad acceptance remain open. Dashboard
stays 32/64. [Historical/current evidence](talabetak_candidate_baseline.md).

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

## Revised target: confirmed intake before internal geography — 2026-10-30

The owner now directs intake to collect and deterministically validate required
fields, preserve the supplied address without geographic challenge, summarize and
confirm; WASEL saves the confirmed order, resolves geography in the background and
sends order and result together to Talabetak: unresolved results retain supported
partial fields and leave unknown fields unset. Talabetak operations handle review;
WASEL sends no separate operations message.
Area, branch and route are needed both inside and outside Beirut; only Beirut uses
normal/bulky routing distinction. Weight remains required everywhere. Evidence and
company mappings must support the most specific area, not a guessed name match.
[Accepted revisions and open decisions](core_order_intake_discussion.md#revised-intake-and-background-geography-direction--owner-2026-10-30).
This target supersedes older proposed ordering below; current code has not changed.
Real storage permission and company submission/review capabilities remain unverified.

## Offline Talabetak contract baseline — 2026-10-30

The sanitized fixture and offline measurement script exercise unchanged
CanonicalOrderDraft, grounded_value and RoutingReference.snapshot_for contracts.
Standard pytest uses 11 areas / 14 assignments; the private 2,525-area reference
is an explicit standalone-script opt-in, with separate metrics. Desired outcomes
and frozen observed behavior stay distinct. No WASEL/src change or runtime fix.
Open gaps: full `الطرد قابل للكسر`, `السعر النهائي`, `ممنوع`/`عدم` clipping,
bare foreign digits, uncited price conflicts, exact-hit suppression of fuzzy
alternatives and extra candidates on a larger reference. Source inspection corrects
El Marj to BQ04 and جبل محسن to TR05; Tripoli/TR09 is retained, not Check-excluded.
All route expectations remain owner_curated_test_reference from the v7 review draft,
18 Oct 2026; T006 stays open. Dashboard counts stay 30/62. See
[separate results, provenance and limits](talabetak_candidate_baseline.md).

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

## Explicit saved-found application — 2026-10-30

The next bounded reconciliation slice adds `apply_saved_found(store, key, context)` in the existing application coordinator. It uses established trusted merchant-scoped context and loads only durable validated found evidence originally saved with a case revision conflict. No company calls occur. Exact current order/confirmation/country/original unknown submission are required; later current geography is preserved. Matching acceptance is a stable read-only result; incompatible state/number and another revision race cannot overwrite the case.

Existing SQLite transaction/revision mechanisms atomically save case acceptance, one typed application receipt in the existing reconciliation JSON and metadata audit. Original lookup conflict, unknown creation report, journal and attempts remain unchanged. Uncertain/failed writes retain the saved number and warn; an explicit later call inspects durable state. No table/schema version, claim, worker or recovery state machine is added. Simplicity review removed a proposed separate coordinator class/store protocol; the existing reconciliation module and port are reused. Receipt and result records carry required provenance and honest persistence status.

See [accepted scope and complexity review](saved_found_application_increment.md) and closing handoff for actual verification/publication. This supersedes older statements that all result reapplication is future work, only for saved found/conflict evidence. Broad creation/investigation recovery remains incomplete; interrupted/denied/inconclusive investigation restrictions stay temporary. Intake work/ownership, geography pause, T001/T007 and budgets remain separate. Dashboard updates the existing bounded-reconciliation item; inventory remains 28/60.

## Bounded saved-unknown reconciliation — implemented 2026-10-29

Verified application `a6457100d38283cba47571f1814a358ac36608b0`: **1,077 tests (67 new)**, Ruff, eleven README examples, offline packages and built-wheel demos pass. Full verification and publication details are in the closing handoff. Earlier pending-policy sections below are historical and superseded.

The owner accepted saved-unknown-only eligibility and one durable reconciliation claim, explicitly making the block on interrupted/denied/inconclusive investigations temporary pending a separate safe-recovery protocol. `OrderReconciler` now atomically claims only an execution with a durable unknown creation report and consistent original journal/attempts, establishes new lookup-operation account context, saves the exact lookup request before dispatch and invokes the existing company lookup port once. Existing claims return their state, without replay, takeover, leases or creation authority. The original creation request/account context/report/attempts stay unchanged.

Explicit SQLite schema v5 adds one `reconciliations` table. Matching found evidence and its official number reconcile the compatible current case to accepted, with lookup source/reference and applied revision retained separately and in audit. Noncreation remains authoritative evidence, never fabricated rejected/failed status or retry authority. Empty/inconclusive/denied/unavailable/invalid results preserve uncertainty. Evidence/audit and case application are atomic; case conflicts preserve the evidence/number without overwriting the other writer. Failed or uncertain result persistence still returns a valid observed number with an explicit warning. Cancellation/programming errors propagate; hard exits retain protective unfinished claims.

Synthetic loopback demonstration and meaningful integration checks cover eligibility, six callers, interruption/hard exit/restart, exact binding/chronology, outcomes/access/transport/data failures, rollback/uncertain writes, accepted-number persistence failures, case conflicts and explicit migration. See [product guide](../WASEL/docs/order-reconciliation.md) and [scope/decisions](confirmed_order_reconciliation_increment.md); final checks and exact paired SHAs are recorded in the closing handoff. Dashboard tracks this slice separately (28/60), leaving broader outcome recovery white. Unfinished/interrupted creation, repeat investigations/reapplication, safe creation retries, later-instruction queue, amendments and real T007 guarantees remain incomplete. T001/T007, intake ownership and this owner's geography pause remain unchanged.


## Bounded reconciliation reserved; policy pending — 2026-10-29

A separate bounded reconciliation operation is reserved on `codex/confirmed-order-reconciliation`, based on completed submission `2b5b182` / workspace `774b5fa`. [Inspected contract and pending execution choices](confirmed_order_reconciliation_increment.md) proposes durable-unknown-only eligibility and one durable lookup claim, with preserved creation history, separate lookup context/provenance, honest noncreation and observed-number persistence warnings. The owner accepted saved-unknown-only eligibility on 2026-10-29; the one-claim lookup policy remains unanswered. No reconciliation implementation is claimed. Active/unfinished creation remains ineligible under the proposal, and eventual interrupted recovery stays required. T001/T007 and this owner's geography/intake exclusions remain intact.

## Confirmed-order first creation attempt — implemented 2026-10-28

The successor owner accepted one initial creation attempt and explicitly deferred lookup execution. `OrderSubmitter` now loads the saved current checked/confirmed WhatsApp review, freezes the exact creation request/reference and actual synthetic translated parameters, and executes through the existing company-creation port. An atomic SQLite v4 claim binds the draft to one execution with its review, immutable journal, prepared/dispatch-started attempt records, pending complete case and audit. Concurrent callers/restart never acquire dispatch authority from an existing claim; uncertain claim commitment prevents the original caller from dispatching. Review changes before claim are refused atomically; changes after claim cannot alter the request. Existing reviewer evidence has no invented expiry and geographic uncertainty stays nonblocking.

Matching accepted/rejected/failed/unknown results, case and official number, attempt outcome and audit are saved atomically. Malformed/mismatched reports become bound unknowns. Accepted-result persistence failure returns observed acceptance/number with explicit unconfirmed-persistence/reconciliation warning; it never proves company noncreation. Cancellation/programming errors propagate; best-effort interruption recording and hard crashes leave durable no-resend claims. An unfinished claim may still be running; its existence alone does not trigger lookup. These guarantees concern local coordinator behavior, not company idempotency/exactly-once delivery.

Verification: 53 new integration cases; 1,010 total tests and Ruff pass locally on Python 3.12. Tests use actual synthetic services/SQLite, loopback HTTP acknowledgment loss and exact wire parameters, six concurrent callers without company duplicate protection, hard process stops before/after creation, restart, unknown claim/outcome commits, rollback, case conflicts, report mismatch, permission changes and migration. `wasel_runtime.order_submission` is a runnable structured confirmation-to-creation demonstration. No model/Google/live company/channel call or intake-owner change. See [accepted scope and completion](confirmed_order_submission_increment.md) and application `docs/order-submission.md`; exact paired SHAs are in the handoff.

Eventual reconciliation remains required. Actual lookup, retry/polling policy, later-instruction persistent queue, amendments, live integration and operations delivery remain separate; T001/T007 and the geographic pause are preserved. Dashboard adds only the verified synthetic first-attempt slice (27/59); broader live submission and outcome reconciliation remain incomplete. Earlier dated sections retain their checkpoint scopes and counts.

## Bounded intake grounding — 2026-10-30

The existing intake reducer now checks supported price/fragility values against exact cited evidence and applies bounded negation guards to fragility and address-carried delivery instructions, including asserted address statements. Unsupported attribution and ambiguous references/occurrences retain affected-field holds; older values/defaults cannot restore readiness. Raw source/quote/order and existing semantic review, completion, checker and confirmation architecture remain. No new service/schema/pipeline or prompt. [Scope, ownership and actual offline evidence](intake_grounding_increment.md): 1,153 application tests, 14 scripted host tests and 54 fixture assertions pass; c06/r06 are reproduced before and held after. Dashboard stays 27/59. General semantics/extractor accuracy, T001/T007 and production readiness remain open.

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

**Historical weight policy; superseded on 2026-10-31 by [explicit classification](parcel_service_classification.md).** The configured local host now requires positive total order weight and injects trusted partial company candidates through the existing `OrderCheckRequest`/checker boundary. `RoutingReference` owns file validation, bilingual/article/spelling candidate retrieval, source/version binding and service policy. `IntakeGeography` composes the existing actual resolver, OpenRouter/Google adapters and original geographic ledger. No replacement intake/checker or submission path was introduced. Clean merge `831d3ea` reconciles the completed geographic checkpoint with intake; product main remains separate.

**Historical weight policy; superseded on 2026-10-31 by [explicit classification](parcel_service_classification.md).** Sole assignments cover every weight. Dual assignments use normal through 10 kg and bulky above 10 kg. Legacy Beirut scope and threshold are configurable test assumptions. Owner reports company-reference external-processing approval confirmed; customer inputs remain invented. Bounded candidates can miss the correct area, especially landmark-only/map-only/unfamiliar transliterations; no-match remains unresolved. Weight/address edits invalidate old checks/approval. Company checks stay simulated, and uncertainty stays nonblocking operations review. The six-model-start turn bound includes geographic attempts; separate original ledgers remain.

These current results supersede earlier unimplemented/pending-answer descriptions for this bounded scope. [Evidence, costs and limitations](geographic_intake_integration.md) distinguish actual model wiring from broad language/geographic acceptance, verified production mappings, T001 and live company/channel integration, which remain incomplete. Dashboard remains 27/59. Task-branch publication is separate from main integration/deployment.

## Historical reference preparation checkpoint — 2026-10-29

Owner authorizes a separate test reference derived from the supplied workbook: exclude explicit warned areas, choose the lowest-numbered ordinary route in retained conflicts, preserve normal/bulky distinctions and retain only routing fields. Local preparation is verified: 2,525 areas / 2,661 assignments, after excluding 248 warned areas and seven alternative normal rows. JSON is the independent working data, XLSX its review export; both and the audit remain ignored in `scratch/routing-data/`. Generic sanitized tooling is shared in `experiments/routing-reference/`. This supersedes the Achrafiye-only proposal for test-data scope, not company production authority. Original source is unchanged, coverage remains partial, and no-match stays unresolved. At that preparation checkpoint no runtime change or provider call occurred. The configured loader/weight/intake integration is now implemented as described above. See the current intake ledger and integration assessment.

## Supplied route reference evidence — 2026-10-29

**Historical weight policy; superseded on 2026-10-31 by [explicit classification](parcel_service_classification.md).** The owner supplied a Talabetak route workbook. [Read-only analysis](talabetak_route_data_analysis.md) finds 2,773 distinct area labels across 2,925 mapping rows, 61 routes and seven warehouse categories. Later owner-reported Talabetak clarification supersedes the draft's workload/multiple-normal-route proposal for the working design: Beirut areas have at most one normal and one bulky route; areas outside Beirut have one route. Use normal BM01/BEY-WH3 and bulky BC12/BEY-WH2 for the owner's Achrafiye example. Merchant-supplied weight feeds company eligibility rules. The owner separately authorized a per-order test assumption; use total weight >10 kg as bulky, positive weight <=10 kg as normal, with a replaceable company-policy threshold when implemented. This is not a confirmed company threshold or implemented configuration. See the dated routing ledger in `core_order_intake_discussion.md`. Draft approval, corrected full mappings, Beirut scope, API IDs, actual rules and complete coverage remain open under T006/T002. Owner correction on 2026-10-29 requires valid total weight for every order, including outside Beirut: ask when missing/invalid, reuse supplied valid weight, and hold intake readiness until supplied. The reusable schema remains optional; configured intake now enforces the policy as described above. The earlier analysis alone made no product change; the full geographic acceptance campaign remains paused.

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

## Transient single-order intake connected to review — 2026-10-28

Application `6c8c784` on `codex/single-order-intake` now owns partial intake, evidenced proposals and runtime instructions. `SingleOrderConversation` takes trusted account/recipient/conversation context and injected checker/reviewer dependencies. Readiness automatically runs checking and full review. Natural approval is interpreted through the same proposal operation, while code binds it to the current pre-turn summary, trusted actor and captured incoming-event time. Completion cannot approve its own new summary; corrections require new review. No-op acknowledgements retain exact request/summary/approval. Failed interpretation gates existing evidence; prepared unknown sends are retained without automatic resend.

The local workspace host uses the application code with invented account defaults, supplied geography/company results and recording messaging. Incomplete input and reviews stay in process memory. No creation dependency, live channel/company adapter or geographic reasoning was added. T001/real-data retention, optional-field deletion through the portable model schema and broader multilingual accuracy remain incomplete. Submission/recovery is separately agreed future work. See the current handoff for verification/publication; earlier dated experiment-only statements are historical checkpoints.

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
## Workspace-only span-grounding preparation — 2026-10-28

Workspace consolidation is tracked in [PR #1](https://github.com/haf330/WASEL-workspace/pull/1). It preserves main's geographic-development pause and the published review/experiment evidence. It merges workspace records only; application main remains `03fb2e6`, and application task `ecb8765` remains separately published. The PR state and current handoff supersede older workspace-publication notes below.

The reusable offline [Stage 2 experiment](../experiments/stage2-span-grounding/README.md) is preserved in the workspace repository under `experiments/stage2-span-grounding/`. It checks a flat grounded intermediate record and candidate outputs against the existing application contracts. It is not imported by the application and changes no product model, runtime path or integration. Its 42 synthetic conversations and 117 proper prefixes exercise completion, corrections, reply links, uncertainty and canonical handoff; reference replay and deliberately wrong-output controls establish harness behavior only. Natural-language extraction accuracy, independently reviewed held-out evaluation and fidelity to Makeen's complete published methodology remain unverified. Product completion and dashboard counts remain unchanged. The committed intention and limits are in `workspace_intentions.md`.

## Stage 2 checked WhatsApp order review/confirmation — 2026-10-27

Application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf` is published on paired `codex/order-review-confirmation` task branches, based on application `03fb2e6` / workspace `d66dea0`. Reservation `70f3b7f` and clarified scope `6014b2e` were published on workspace main before product edits. Shared main integration is not claimed. Stage 1 live verification and resolver/provider work remain separately owned; neither was changed.

`OrderReviewer` accepts one complete WhatsApp request/matching checking result and trusted recipient/conversation. It sends a deterministic ordinary full summary through the existing messaging port, including exact price/currency and supplied optional details without internal routing. A trusted unambiguous approval correlated to the exact stored summary establishes presentation and approval together; separate read/display receipts are not mandatory. Delivery/acceptance alone never confirms. Structured synthetic events establish neither language interpretation nor message delivery/human viewing. Company website confirmation remains company-owned.

`OrderReview`, `ReviewKey`, `SummaryReply` and `OrderReviewStore` are new records/seam; `SQLiteOrderReviews` persists latest complete review state with revision comparisons and atomic metadata audit. Explicit schema v3 migration adds one table and preserves prior records. Existing databases require explicit `db-upgrade`. Real-data storage remains disabled. Explicit invalidation survives restart; only new checker execution can install checks through the workflow after invalidation. Caller/integration owns reporting external staleness and dependencies own actually current evaluations. No expiry or caller-supplied freshness timestamp is invented. Unchanged business approval survives geography/context refresh but its use remains gated on matching nonblocking checks. Business corrections clear approval/summary, recheck and require a new full summary and approval.

Failure handling: blocking/invalidated checks and uncorrelated replies are explicit refusals; geographic uncertainty stays nonblocking. Save summary association before sending; unknown/interrupted sends never automatically resend. A trusted exact correlated reply can settle an unknown send acknowledgment. A definitive failed send can be explicitly attempted once again with a new message; there are no hidden retries. Concurrent invalidation/correction prevents stale in-flight writes. Cancellation/programming errors propagate and leave checking invalid. Existing storage conflict/unavailability/corruption/unknown-commit categories remain distinct; audit/state writes are atomic.

Verification: 67 new integration tests pass, covering existing checker/company HTTP, recording messaging and actual SQLite restart, corrections, binding, migration, concurrent revisions, rollback and lost acknowledgment. Runnable `python -m wasel_runtime.order_review` demonstrates restart gating and optional complete price correction in temporary synthetic state. All 957 tests, Ruff lint/formatting, eleven README examples and offline source/wheel builds pass locally; [remote run 40577362622](https://github.com/haf330/WASEL/actions/runs/40577362622) passes Python 3.12/3.13 checks and package builds for this exact application SHA. Dashboard **26/58** splits completed structured review from unimplemented natural-language conversation; source/export regenerated and structurally checked, without visual browser QA.

No collection, incomplete retention, free-text/LLM interpretation, live WhatsApp integration, creation/recovery, batches, framework or replacement architecture is added. Confirmation evidence is for the later automatic-submission workflow, without an additional merchant submission step. T001/company integration/retention gaps remain open. Reconciliation remains cancelled and archived insights add no scope. The historical learning map remains pinned to `51a9afb`.

## Stage 2 shared complete-order checking — 2026-10-27

Integrated application checkpoint: `03fb2e61510b744e8efb06b73d97ce790b79d8c0` on shared `main`. The paired `codex/shared-order-checking` branches were integrated by fast-forward on 2026-10-27, preserving published commits and Stage 1 ownership. [GitHub run 40556437561](https://github.com/haf330/WASEL/actions/runs/40556437561) passed Python 3.12/3.13 checks including package builds for this exact application SHA. Workspace integration closure is recorded in `team_handoff.md`; read its final main SHA from Git.

The executable `OrderChecker.check_order` now accepts one complete immutable order with established account context, explicit nullable country and supplied applicable company geography. It invokes the unchanged geographic-resolution port, then the existing company-validation port for WhatsApp, passing available matching geography. Portal/warehouse company checking remains company-owned and explicitly has no WASEL company report. This is a small part of Stage 2, independent of the reserved Stage 1 live-verification work; no resolver/provider files or contracts changed.

`OrderCheckRequest` and `OrderCheckResult` live beside existing contracts. The result retains exact request inputs and matching partial reports; full-request binding includes company definitions/account/metadata/exact decimals as well as address/country. Company errors, required unavailable checks and whole-company failures block the WASEL gate; warnings/optional unavailable checks do not. Geographic uncertainty/failure only derives operations review. Passing this gate neither attests company-owned checking nor grants confirmation/creation authority. Invalid returned records become safe bound failures without copied findings; independent usable reports survive. Caller-record errors, missing WhatsApp wiring, cancellation and programming errors remain visible. There are no coordinator retries or background tasks.

Verification: **890 tests**, including 50 new synthetic integration checks, eleven README examples, Ruff lint/formatting and a runnable demo through loopback company HTTP pass locally. A test composes the existing geographic executor with a scripted model; the demo replays supplied geographic reports. These establish orchestration, not live reasoning or company truth. The demo uses temporary isolated synthetic state. No account/default lookup, channel endpoint, collection/parsing, incomplete retention, correction/confirmation, creation/recovery/search, new framework or new LLM behavior is added. T001 and external contracts remain open. Stage 1 live acceptance is incomplete and separately owned.

The completed UTF-8 branches are integrated into both shared main branches by fast-forward, preserving application `7e3f0ca` and workspace `9f3b1ef`. Reservation `8c1ba99` preceded this increment's product edits; implementation/publication uses paired `codex/shared-order-checking` task branches. Dashboard **25/57** splits completed shared checking from unimplemented correction conversations; source/export are regenerated and checked structurally. No new visual browser QA is claimed. Older sections retain historical checkpoint evidence.

## Simulator text portability correction — 2026-10-27

Application `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b` on `codex/fix-simulator-utf8` extends the previous geography UTF-8 fix to existing simulator/settings boundaries. TOML settings and geography/account/scenario JSON fixtures use explicit UTF-8; administration console JSON uses ASCII escapes while retaining decoded values. Five offline regressions failed before the correction and pass afterward; all 840 tests, eleven README examples and Ruff checks pass on Windows Python 3.12.10. Reservation `0a5dfef` was published before product edits. No architecture, schema, simulator permissions, real-data rules or stage scope changed. This task branch includes the earlier geography correction and awaits shared main integration; Stage 1 live acceptance remains separately owned and incomplete.

## Stage 1 code checkpoint — 2026-10-27

Portability correction — 2026-10-27, application `fff658228075a19a6a8eed8f260cf6f6c3f21e1f` on `codex/fix-geography-utf8`: geographic command JSON/TOML/credential reads and saved reports explicitly use UTF-8. ASCII-safe console JSON preserves decoded Arabic values on legacy Windows encodings. Five offline regressions failed before the fix and pass afterward; all 835 tests, eleven README examples and Ruff checks pass locally. No domain, provider, authority or live-evaluation behavior changed. Reservation `47e2737` preceded implementation; the user subsequently authorized committing the work. This task branch is separate from shared `main`; the previous code checkpoint and its historical verification are below. The separately reserved live-verification continuation reports credentials supplied; Stage 1 live acceptance remains incomplete.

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


## Historical baseline before completion — application `20f7245`

This document describes a proposed architecture. Stage 0 implements `CanonicalOrderDraft`, `GeoResolution`, `OrderCaseFile`, their supporting records/enums, the account-context records plus `AccountContextPort`, company-validation records plus `CompanyOrderValidationPort`, company-creation records plus `CompanyOrderCreationPort`, company-lookup records plus `CompanyOrderLookupPort`, and geographic operation inputs/checks plus `GeographicResolutionPort`, geographic evidence records plus `GeographicEvidenceProviderPort`, complete-case storage records/results plus `OrderCaseStoragePort`, package configuration, and focused tests in `WASEL/`. Other components below remain proposals. The stack, component boundaries, agent count, and integrations remain open to revision as we implement small increments together.

Company-specific API contracts, status mappings, and the 72-hour policy below are planning inputs to validate before implementation, not verified production behavior. Planning and coding-agent instructions live in the parent workspace, outside the application repository.

Version control — 2026-10-26: `WASEL/` has its first verified application commit, `51a9afb`, pushed to the private `haf330/WASEL` GitHub repository. `main` tracks `origin/main`. The authoritative root instructions/planning/reference files now have their own fresh private `haf330/WASEL-workspace` repository. It excludes the independent `WASEL/` checkout, with no submodule/subtree. Legacy parent Git metadata, local diffs and duplicate transfer exports are preserved in excluded `archive/local-only/2026-10-26-workspace-setup/`; legacy history is not published to the new workspace remote. Application ignore rules exclude local secrets, credentials, runtime data, environments, generated artifacts and workspace/session material while retaining legitimate product source, tests, runtime prompts, configuration examples and lockfiles. Repository setup changed no runtime behavior or tracked feature count (then 8 of 44). The subsequent geographic-operation contract below brought the count to 9 of 45; the subsequent evidence contract brought the count to 10 of 46. The completed storage contract below made the then-current count 11 of 47.

Shared process — 2026-10-26: root `AGENTS.md` requires inspecting code/accepted decisions, separating facts/proposals/external unknowns, challenging material assumptions, settling meaningful yes/no choices before new product code, and then implementing only the authorized increment. Existing approvals and routine details do not require repeated permission. `latest/team_workflow.md` defines safe two-repository synchronization, published task ownership and paired handoffs; `latest/team_handoff.md` records the exact application baseline and active work. Both agents must reread changed decisions after updating. These are shared instructions and traceability, not access controls, protected branches, automatic background synchronization or proof of another agent's compliance. No teammate application permission or product authorization model is changed.

Real LLM calls are expected in development testing of LLM-powered behavior. Domain models define data and validation; workflows perform LLM calls. The incomplete-order lifecycle remains unresolved; see `questions_for_talabetak.md` (T001).

## Complete-case storage contract — contract-only increment history, 2026-10-26

After accepting all three scope choices, the owner explicitly said "implement". `domain/case_storage.py` now defines five immutable records: `OrderCaseKey`, `StoredOrderCase`, `OrderCaseReplacement`, `OrderCaseLoadResult` and `OrderCaseWriteResult`. Two enums distinguish read/write outcomes; `OrderCaseStoragePort` defines async create/load/replace only. The contract reuses `OrderCaseFile` unchanged and wraps it with strict positive integer revision metadata. Create starts at one; replacement expects the previously read revision and returns the next revision. Future adapters must compare and replace atomically; no database atomicity/durability is established by these records.

Reads/replacements are scoped by merchant and draft UUID; a foreign merchant's case is not-found and must not be disclosed or overwritten. Create cannot reuse an existing UUID, including under another merchant. Only found/saved results expose a case/revision. Other results require safe reasons; validation cannot establish text safety. Reads distinguish absence, unavailable storage and corrupt stored data. Writes additionally distinguish duplicate creation, revision conflict and unknown commitment. Unknown is not definite failure or permission for a blind retry. Full-input write fingerprints bind operation, exact case and expected revision; matching also checks successful content and revision. These checks establish supplied consistency, not authority or storage truth.

The boundary exposes latest snapshots only. Workflows still own authorization, business transitions and write-uncertainty handling. At that contract-only checkpoint, those executions were absent. Synthetic durable case/conversation/audit/journal implementations now exist as described above; prior case history, real retention/deletion and dispatch/recovery execution remain future work. A case is not the full saved creation request and translated company parameters needed for safe restart recovery. T001 and all geographic decisions/budgets remain unchanged. Existing domain schemas/dependencies are unchanged. Verification: 653 tests (68 new contract cases), Ruff checks and eleven README examples pass. The explicitly synthetic test double proves no real storage durability. That initial increment added no database or external behavior; the later SQLite checkpoint above implements synthetic persistence. Its historical dashboard count was 11 of 47. Historical learning map remains pinned to `51a9afb`.

## Implemented order contract

Connection-map reference — 2026-10-26: `system-map/wasel-system-map.html` is an interactive learning map of application commit `51a9afb`; `system-map/preview.html` is its rendered standalone view and `system-map/reference.md` contains the complete text inventory and per-module Mermaid diagrams. The source-backed map covers all 15 production Python files, 18 records, four ports, 12 enums, four private base classes, 111 fields, 46 enum values, 58 functions/methods/inline factories, and 17 module-level values. It distinguishes stored-type relationships, local calls, interface declarations, accepted future flows and unverified integrations. It adds no product behavior or architecture decision. Regenerate it with `system-map/generate.py` and review the curated guide after source changes; it is not a live monitor.

`src/wasel_core/domain/models.py` implements a complete pre-confirmation intake snapshot. Required fields are merchant/creator identity, entry mode, source channel, customer name/primary phone, original address, and nonnegative order price. Optional data includes alternative phone, clarified address, HTTP(S) map link, parcel description/weight/fragile flag, preferred date/time window, and source references. Parcel count defaults to one. Internal draft UUID and UTC timestamps are generated locally.

Snapshots are immutable and reject extra fields. Financial values preserve exact decimal precision; fractional inputs must use decimal strings or Decimal rather than binary floats. Phone validation uses portable numbering metadata and stores E.164 internally. Known `phone_region` and `default_currency` arrive through validation context, without company-specific core defaults. Adapters will convert to local/company output formats. The workflow must authenticate context and resolve unknown country/currency before construction. Zero price can omit currency; positive price requires a resolved USD/LBP value.

No official company order number is generated by model construction. Confirmation and company-submission workflows, persistence, audit history, address reasoning, routing assignment, batches, and external calls remain unimplemented. The case contract below records supplied confirmation/submission facts without executing those workflows. The geographic result contract below is implemented; it does not perform resolution. Source references are pointers on the order; separate synthetic operation memory can now retain exact messages. Real conversation collection remains a later workflow. This complete snapshot does not decide incomplete-record retention under T001.

## Geographic evidence contract — implemented 2026-10-26

The owner settled all six evidence choices and requested implementation. `domain/geographic_evidence.py` adds immutable `GeoEvidenceRequest`, `GeoEvidenceFinding` and `GeoEvidenceResult`; `enums.py` adds `GeoEvidenceStatus`; `ports/geographic_evidence.py` defines async `GeographicEvidenceProviderPort.lookup_evidence`. These names describe the current Python interface, not a settled provider, stack or service topology.

Each request searches minimal address/landmark text OR inspects one map link, with explicit nullable country restriction and a strict positive finding limit. The resolver considers both sources when supplied through separate requests, without requiring a usable link for otherwise supported resolution. Findings preserve source references, label and optional source address/locality/country/link/paired finite coordinates. They expose ambiguity for reasoning, not multiple final destinations or company routing assignments. Original/clarified order text and supplied links are unchanged.

Reports distinguish completed (possibly empty), incomplete with reliable findings, unsupported input/scope, temporary unavailability and invalid provider data. Non-completed reports require safe explanations; failures without partial findings cannot fabricate matches. Actual timezone-aware retrieval time normalizes to UTC. Full stored request fingerprints, count limits and known-country matching are checked by `matches_request`; foreign or country-unknown findings fail known-country scope. The adapter must establish scope without inventing country labels or silently retargeting links. Source truth, text safety, freshness and company coverage are not proven by these checks. Empty search does not establish nonexistence or outside coverage.

The external provider is the evidence source; its adapter translates safe minimal requests/results and owns brief bounded retries of the same temporary read-only transport failure, inside the resolver's overall budget. The resolver owns evidence strategy and joint interpretation with authoritative company definitions; intake owns customer questions/edits; the calling workflow owns full reevaluation. This settles ownership, not numeric limits, budget propagation, provider capability or implementation. Company adapters/configuration remain responsible for authoritative applicable mappings. Both WhatsApp and website entry will use the shared resolver. Geography remains nonblocking; external compatibility is unverified.

Verification: 585 tests (61 new evidence-contract cases), Ruff lint/formatting and ten README Python examples pass. Synthetic records and a small interface test double only; no live lookup, LLM reasoning, retry executor, persistence or channel integration exists. No LLM calls are needed for records/interfaces; real reasoning still requires real LLM tests. Existing order/case/GeoResolution schemas and dependencies are unchanged. Dashboard source/export now separate this completed contract from unimplemented provider/reasoning execution: 10 of 46 tracked items. Structural checks are not visual browser QA. T001 and external company questions remain open; the learning map remains pinned to historical application `51a9afb`.

## Implemented geographic result contract — 2026-10-23

`src/wasel_core/domain/geo.py` implements `GeoResolution` as a separate immutable snapshot linked by `draft_id`. The order remains valid without a result; absence means not evaluated yet. There is no result UUID or nested geographic field on the order. Original and clarified address text and the supplied map link stay on the order. No coordinates, destination candidates, confidence scores, free-text operations notes, or raw provider/LLM responses are stored in the result.

One `status` covers localization and company routing together: `resolved` requires locality, branch ID, and route ID; `unresolved` records an evaluated but incomplete or unsupported assignment; `failed` records a technical evaluation failure. Locality means a named area, town, or neighborhood, not a map pin. Optional fields are country code, zone ID, evidence references, and mapping version. Identifiers are text and have no company defaults. The core checks the syntax of an optional uppercase two-letter country code, not supported-country policy or geographic correctness. Evaluation time is required and normalized to UTC.

Unresolved and failed results preserve supported partial information and require shared reason codes: insufficient address, ambiguous destination, conflicting evidence, missing mapping, outside coverage, provider unavailable, or lookup error. A failed result requires a technical reason; a technical reason alone uses failed rather than unresolved. Resolved results have no unresolved/failure reasons. `needs_operations_review` is derived from status rather than stored independently. Neither unresolved nor failed results block the order model. Delivering flags to operations remains future workflow/integration work under T006.

`GeoResolution.fingerprint_for(order, country_code=...)` computes a versioned SHA-256 fingerprint of the exact stored original/clarified address text, map URL as represented by the order model, and explicit country context. There is no default country. `matches_order(order, country_code=...)` checks both draft identity and that fingerprint. Address or context edits invalidate the match; unrelated order edits do not. The result's optional country may be a derived conclusion, so callers must pass current country context rather than copy it from the result. Fingerprints detect changes, not truth or authenticity. Mapping versions are retained for later comparison; this helper does not validate mapping freshness or other routing-policy inputs.

Accepted future direction: one resolution workflow reasons over messy address text, geographic evidence, and relevant company area definitions together. Company areas need not match locality names exactly. Company adapters/configuration supply authoritative entries and rules; reusable reasoning selects a supported destination, while code validates identifiers and permitted assignments. Exact lookup is useful where applicable, not sufficient as the overall matching strategy. A second LLM or agent is not required by this contract. The Stage 1 provider families are selected below; exact endpoint/model selection and empirical evaluation remain future work. Real LLM calls are required when that behavior is implemented and tested; constructing this data model performs no LLM or provider call.

## Implemented geographic operation contract — 2026-10-26

Stage 1 scope and implementation are authorized as of 2026-10-27. The consolidated accepted behavior and completion criteria are in `core_order_intake_discussion.md`. Code now exists as described in the current checkpoint above; real LLM/Google verification is blocked by unavailable keys.

The implemented resolver preserves the existing request/result contracts and is designed to reason jointly over original/current clarified address, links, explicit country context and supplied applicable company definitions. OpenRouter supplies the explicit selected ZDR model/provider with automatic fallback disabled; Google supplies geographic evidence. Accepted links include verified explicit destination-coordinate forms and officially supported unique-place Maps links. Unknown/failed geography remains nonblocking; supported partial information survives ambiguity/failure. Company authority/applicability, intake edits/questions and submission remain outside the resolver.

Configurable defaults: 60 seconds total; 30 seconds per LLM attempt / 10 seconds per evidence attempt, capped by remaining time; six total model attempts including one correction and one shared temporary retry; four logical evidence lookups, five findings each, one temporary retry per lookup, four HTTP request starts per evidence attempt including redirects/follow-ups. No work intentionally continues after return. No cross-evaluation result/evidence reuse or full-response caching; preserve a clean seam for future caching. Prompt caching remains conditional on source/endpoint compatibility.

Include local one-request/evaluation commands, per-evaluation diagnostics and aggregate reports. Routine diagnostics exclude raw addresses/prompts/responses/credentials and do not change GeoResolution. Diagnostic-write failure leaves valid geography usable, but required evaluation evidence must be present. Screen up to three explicit model/provider combinations separately, then evaluate at least 30 held-out reference cases with three fresh runs per reasoning case: zero observed critical errors, at least 90% correct resolutions on resolvable-case runs and correct ambiguity/failure outcomes. Track quality, consistency, timing, reliability, evidence, usage and cost under the US$10 total initial live-evaluation budget.

Exact Google endpoint/settings, eligible model/provider, credentials, permitted content handling/attribution, country enforcement and actual URL support still require verification; noncommercial/transparency intentions do not establish those external facts. Company gaps remain under T002/T006 and T001/real retention. Scope excludes intake/channel/submission/operations execution, company mapping invention/loading, production rollout and raw evidence-content archival. Passing a fixture-backed live evaluation will not establish real company mapping or production readiness.

Following the accepted geographic essentials and explicit implementation authorization, `domain/geographic_resolution.py` adds `CompanyGeoAssignment`, `CompanyGeoArea`, `CompanyGeoSnapshot` and `GeoResolutionRequest`. `ports/geographic_resolution.py` defines one async `GeographicResolutionPort.resolve_geography(request) -> GeoResolution`. This Stage 0 increment implements input records, deterministic supplied-result checks and interface obligations; it does not implement the Stage 1 reasoning engine or the separate evidence-provider interface. Existing order, result, case, account, validation, creation and lookup schemas and dependencies are unchanged.

The request reuses the complete order, explicit nullable country context and optional company snapshot. Callers apply established merchant/company country defaults upstream; no core default is added. An absent snapshot means genuinely missing mappings, not failed retrieval. Snapshot loading failures must be reported before invocation. The snapshot requires source references, an applicability scope description and explicit strict boolean `coverage_complete`; version is optional. Areas have unique source-entry references, names, optional descriptions/aliases and permitted assignment combinations. Names may repeat or differ from locality wording. Assignments can preserve partial supplied identifiers but cannot be entirely empty; absent identifiers are unknown, not wildcards. Malformed records fail validation rather than being repaired or silently discarded. All new records are immutable and reject extra fields.

`request.accepts_result(result)` checks existing draft/address/context binding, supplied mapping version, resolved-country consistency and routing identifiers supported together by one referenced area assignment. Outside-coverage reasons require a declared complete scoped snapshot and coverage source reference; those supplied claims still cannot prove exclusion. Resolved results require evidence references. Supported partial conclusions can remain unresolved/failed and nonblocking. The helper cannot establish geographic truth, source authority, applicability, actual evidence use or freshness. Existing fingerprints still do not bind company definitions. Changing definitions/applicability/evidence requires reevaluation even when identifiers/version and the address still pass the checks.

The interface records accepted future joint reasoning, case-by-case LLM evidence judgment, preserved original/current clarified text and links, nonmandatory maps lookup, caller-owned clarification/edits, authoritative company mappings and bounded evaluation with caller-owned repeat evaluations. Missing/broken links alone do not prevent resolution from other sufficient information. No second model, provider, stack, numeric limits or cache policy is selected. A resolver must not send unnecessary order/customer/financial information or credentials to dependencies. Real LLM tests are required when reasoning is built; these record checks need none. Company compatibility, mappings/coverage and operations review remain unverified under T002/T006; T001 is unchanged.

Verification: 524 tests pass, including 59 new geographic-operation cases; Ruff lint/formatting and all nine README Python examples pass. Tests use synthetic definitions/results and a tiny interface test double, not geographic reasoning. The dashboard separately tracks this contract at 9 of 45 whole-project items; reasoning/provider execution stays incomplete. The learning map under `system-map/` remains explicitly pinned to baseline `51a9afb` and does not yet inventory these new declarations.

## Implemented OrderCaseFile contract — 2026-10-23

The user approved the revised contract and authorized this data-model increment. `src/wasel_core/domain/cases.py` implements immutable `OrderCaseFile`, `OrderConfirmation`, and `OrderSubmission` records. Existing draft/geo contracts are unchanged. Each case contains a complete order snapshot, explicit nullable `country_context`, optional matching geographic result, optional confirmation/submission records, optional official `company_order_number`, and UTC creation/update times. `draft_id` is derived from the nested order; no second case ID, batch ID, lifecycle status, receipt fields, or embedded conversation/audit history is added.

The case supports both WASEL-submitted and company-created orders. A website-origin case can contain its official company number without claiming WASEL confirmed or submitted it. No submission record means WASEL has not attempted submission; `submission_status` derives `not_attempted` in that case. This does not mean no company order exists. An explicit empty not-attempted submission record is also valid. Creating any of these objects performs no company operation or persistence.

`OrderConfirmation` requires confirmer identity, actual timezone-aware confirmation time, `order_fingerprint`, and an evidence reference to the confirmation message or website action. Its versioned SHA-256 helper binds the draft UUID and owning merchant to stored customer, phone, original/clarified address, map link, price/currency, parcel, and delivery-preference details. It preserves exact stored decimal strings. Internal timestamps, source references/channel, creator/entry metadata, and all geographic results are excluded. Changed business details or order/merchant identity reject a carried-over confirmation; metadata or internal routing changes alone do not. This helper checks content, not identity, ownership, permission, or whether the source actually confirmed. Trusted authentication and entry-based authority remain future workflow/integration responsibilities under T005.

`OrderSubmission` records one WASEL-initiated creation request. An attempted request requires a caller-supplied submission UUID, immutable `submitted_order`, and actual `recorded_at` time; it optionally retains `submitted_geo_resolution`, country context (unknown when absent), and a short text reason. The logical order reference and request reference have different roles. Future retries reuse a request reference and its unchanged inputs; corrected newly confirmed requests after definitive rejection use a new reference. The model does not generate new request references or enforce history across separate snapshots.

Statuses are `not_attempted`, `pending`, `accepted`, `rejected`, `failed`, and `unknown`. Not attempted has no request details. Rejected means a definitive company rejection; failed means a definite technical failure without creation; both require a reason. Unknown means creation outcome is not established and may optionally contain a reason. Pending/accepted do not carry failure reasons. Any attempted WASEL submission requires a matching confirmation on the case and submitted business content matching that approval. An accepted submission requires the official company number on the case; other attempted outcomes cannot claim that number. Submission time cannot precede confirmation or follow case update time; confirmation cannot follow case update time. Time values normalize to UTC. These are consistency checks on supplied facts, not verification that external events occurred.

Current and submitted geography are checked against their respective order snapshots and country contexts. The submitted core inputs stay separate from later geographic conclusions, so internal routing can change without changing confirmation or the saved request snapshot. The model excludes raw company payloads and credentials. Future adapters must preserve the exact translated company parameters for retries; immutable core inputs alone do not establish that guarantee or API idempotency. `needs_operations_review` is derived and true for absent, unresolved, or failed current geography; none blocks this contract. Mapping freshness, geographic correctness, and delivery of flags to operations remain future work.

The records validate current snapshots, not a full transition machine or retained history. Callers must construct replacements through validation; prior confirmation/submission snapshots belong in future audit/history records rather than being silently overwritten. No workflow, account lookup, company-policy engine, memory repository, API call, LLM call, or later stage is implemented by this increment. Incomplete-input retention under T001 remains unresolved.

Accepted future entry flow: company integration controls menu presentation; WhatsApp entry collects messages until explicit natural-language completion, then checks details, asks for missing/invalid information, shows the full summary, receives authorized confirmation, and submits automatically. Answers to requested corrections continue checking without another completion signal. Requested edits repeat affected/dependent checks, full updated summary, and confirmation. New instructions during submission wait for the creation outcome, and WASEL explicitly tells the merchant which operation it will process next.

Accepted future website flow: the company performs its company checks and calls shared WASEL checks/geographic processing before company-owned creation. WASEL does not repeat the company-validation operation for this path. The company then reports creation outcome and official number using the WASEL reference, or the adapter supplies a supported lookup. WASEL keeps an internal case without inventing WhatsApp or WASEL submission history. Actual hooks, validation coverage, identity/confirmation evidence, outcome notification, correlation, and API constraints remain unverified under T002/T005/T007. No connection or case persistence exists yet.

Accepted future recovery: use verified safe retries for temporary failures, return explicit input rejection to correction/confirmation, and query company records after an uncertain creation outcome before any potentially duplicate create or definitive result message. If both submission and lookup remain unavailable, informing the merchant and referring to operations is a suggestion only. Retry limits and that fallback remain undecided.

Verification: 189 tests pass (110 existing and 79 case-contract cases); Ruff lint and formatting pass. All four README Python examples pass. Tests use synthetic company references and no live integration.

## Implemented account-context contract — 2026-10-23

The user accepted the final three choices: automatic selection of exactly one authorized merchant on WhatsApp, the minimum context fields, and the failure categories. `domain/accounts.py` implements immutable request/context/default/merchant-choice/result records. `ports/accounts.py` defines only `AccountContextPort.resolve_account_context(request)`, an asynchronous Protocol method for future company adapters. No account lookup, authentication, permission enforcement, menu, profile persistence, company configuration loader, or retry execution is implemented.

`AccountContextRequest` contains a non-secret `actor_reference` from a trusted channel integration, `source_channel`, and optional selected `merchant_id`. The reference identifies a sender or company-authenticated account in that channel's namespace; mapping it to company identity belongs to the integration. Website/warehouse requests require the company-selected merchant. This records the intended backend handoff without repeating website login or selection; constructing a request does not establish trust. Actual handoff and WhatsApp account mapping remain unverified under T005.

A ready `AccountContext` requires company-backed `actor_id`, selected `merchant_id`, `merchant_name`, `entry_mode`, explicit `defaults`, and actual timezone-aware `checked_at`, normalized to UTC. Actor identity remains distinct from merchant identity for staff. `AccountOrderDefaults` records optional currency, national-phone region, and delivery country with a merchant/company source for each supplied value. A value and source must appear together. Currency uses the existing USD/LBP enum; phone region must be supported by phone metadata; delivery country checks uppercase two-letter syntax only, not coverage. No core currency/country fallback is added. Explicit order values retain precedence; selected-merchant settings precede company fallbacks in future adapter behavior. Successful empty defaults mean truly absent settings, never failed retrieval.

`AccountContextResult` uses `ready`, `merchant_selection_required`, `unrecognized_sender`, `access_denied`, `temporarily_unavailable`, or `invalid_company_data`. Ready contains context only. Selection contains at least two merchant choices with unique text IDs and display names, no ready context or failure reason. Identical display names are permitted; final menu presentation awaits actual website examples. Failures require a short safe reason and no context/merchant list. Extra fields, credentials/raw-response fields, local permission lists, and cache/retry fields are excluded. Model validation cannot detect secrets hidden inside ordinary text or prove supplied company facts.

The port documents future adapter behavior: resolve exactly one authorized merchant automatically when no WhatsApp choice is supplied; return choices for several; return access denied for none. An explicit merchant selection must be checked and must not silently change to another. Check again after menu selection to guard revoked access. Distinguish an unrecognized sender from unavailable lookup or invalid company data; unrecognized WhatsApp numbers receive no agent reply in the future workflow. Invalid defaults and unavailable required settings prevent readiness. Company login renewal remains integration-owned. Adapters own brief, bounded lookup retries; limits/timing remain open. Current authorization must still be enforced at the later company action. These are interface obligations, not implemented external behavior.

Verification: 253 tests pass, including 64 new account-contract cases. Ruff lint and formatting pass. Synthetic test adapters demonstrate merchant selection, explicit identifier checks, revoked access, website-selected merchant handling, and distinct failure results. Tests also cover defaults/provenance, immutable records, UTC/JSON round trips, contradictory outcomes, excluded fields, and mapping into the existing order model with explicit currency precedence. No real company calls or LLM behavior are exercised; company compatibility remains unverified. The existing order/geo/case contracts and dependencies are unchanged.

## Implemented company-validation contract — 2026-10-23

The user authorized this increment after settling the behavior. `domain/validation.py` implements immutable `CompanyOrderValidationRequest`, `CompanyValidationIssue`, `UnavailableCompanyCheck`, and `CompanyOrderValidationResult`; `ports/validation.py` defines only the asynchronous `CompanyOrderValidationPort.validate_order(request)` Protocol. Existing order, geographic, case, and account contracts are unchanged. No company adapter, actual checks, authentication, retries, workflow, creation, or persistence is implemented.

The request requires a complete order, existing account context, and explicit nullable country context; geography is optional and must match the supplied order/country inputs. Merchant, actor, and entry mode must agree with account context. Missing, unresolved, and failed geography do not themselves block the contract. These checks establish consistency, not trusted identity or current authorization.

The result requires the draft ID, input fingerprint, actual timezone-aware evaluation time normalized to UTC, and execution status. Status is `completed`, `incomplete`, `access_denied`, `temporarily_unavailable`, or `invalid_company_data`. Completed can contain errors/warnings but no unavailable checks or failure reason. Incomplete requires unavailable checks and no top-level failure reason. Whole-operation failures require a safe reason and use no unavailable-check list; technical failures can preserve reliable findings. Access denied cannot expose order findings. Partial results never claim complete checking.

Issues have an adapter-defined text code, safe explanation, error/warning severity, and optional canonical affected field names. Locations use order field names, `country_context`, or `geo_resolution.<field>`; empty means order-wide or unmapped. Unavailable checks require a code, explanation, and explicit boolean `required`, supplied from verified company rules. Derived `blocks_submission` is true for errors, unavailable required checks, and whole-operation failure; warnings and unavailable optional checks alone do not block. It does not grant confirmation/creation authority or perform the workflow gate.

`request.fingerprint()` hashes a versioned canonical JSON representation of all stored request inputs, preserving decimal strings. `result.matches_request(request)` checks both draft identity and that fingerprint. Matching is deliberately conservative: account, geographic, business, metadata, and timestamp changes all invalidate it. It does not establish company-rule freshness, permission, completeness, or external truth. Reports remain separate from `OrderCaseFile`; no case schema, incomplete-input storage, or retained history is changed.

The interface documents future adapter obligations: company-only validation without creation/reservation, authoritative merchant restrictions, safe translated results, reliable partial findings, and brief bounded retries for verified safe temporary validation failures. Limits/timing and actual company capabilities remain open under T002/T005. WhatsApp additionally needs company validation; the website performs company checks itself and calls WASEL for WASEL checks/geography. Warning display remains later conversation behavior. No suggested-value mechanism or extra approval flow is added. Passing checks does not guarantee creation.

Verification: 316 tests pass (63 new company-validation cases); Ruff lint/formatting and all six README Python examples pass. Tests use synthetic findings and a small synthetic adapter only. No LLM-powered behavior or live company validation is exercised. At that increment, progress was 6 of 42 tracked items; the company-validation contract was complete, while running checks/integrations remained planned.

## Implemented company-creation contract — 2026-10-24

After settling the contract, the user authorized implementation. `domain/creation.py` implements immutable `CompanyOrderCreationRequest` and `CompanyOrderCreationResult`; `ports/creation.py` defines only async `CompanyOrderCreationPort.create_order(request)`. `CompanyOrderRejectionKind` distinguishes `invalid_input` and `access_denied` within existing `SubmissionStatus.REJECTED`. Existing order/geo/case/account/validation schemas and dependencies are unchanged. This is a contract, not executing company creation.

The request requires complete order, operation-start account context, matching confirmation, caller-supplied submission UUID, explicit nullable country context, and optional matching geography. Order merchant/actor/entry mode must match account context; confirmer must match that actor and the approved business content. This checks consistency, not authentication, confirmation truth, or current permissions. Staff act as themselves; merchant IDs and actor IDs need not match. The workflow ensures required checks completed before calling; no earlier validation report is required. Geography remains optional/nonblocking, subject to unverified company compatibility.

The result reuses `OrderSubmission` for submitted snapshots, request reference, actual UTC outcome-recording time and safe reason. It adds full-request input fingerprint, official company number only on acceptance, optional rejection kind and structured `CompanyValidationIssue` records. Return outcomes are accepted/rejected/failed/unknown; pending/not_attempted are not returned creation outcomes. Input rejection requires one or more blocking errors; access denial contains no order findings. An unclassified definitive refusal preserves its reason without inventing a kind or field errors. Failed means definite technical failure without creation. Timeouts after possible dispatch or unusable responses cannot prove noncreation; claimed success without a usable official number remains unknown.

`request.fingerprint()` binds all exact stored inputs, including account/confirmation/geographic snapshots and metadata. `result.matches_request(request)` also compares reference, exact submitted JSON snapshots, country context and outcome time at or after confirmation. JSON comparison preserves decimal representation. A copied fingerprint cannot conceal inconsistent submitted fields. Callers must check matching before applying the result to a newly validated case. Matching does not establish external truth, authorization or idempotency. Domain records exclude credentials/raw company payloads; future adapters must preserve exact translated parameters separately.

Accepted ownership: company actions enforce current authorization and merchant restrictions. Adapters translate authentication, fields, operations and responses; configuration supplies verified shared rules/mappings. The later workflow owns creation retries, stable request reuse and reconciliation. Creation must not hide repeat create calls or lookup. The separate lookup contract below can become an agent tool; uncertain outcomes require reconciliation before potentially duplicate creation. Retry timing/limits, inconclusive/unavailable lookup handling and the suggested operations fallback remain open. Account/validation bounded retries stay adapter-owned; this creation decision does not change them. Company-owned website creation remains on the existing website path, with WASEL providing checks/geography.

Verification: 382 tests pass, including 66 new creation-contract cases; Ruff lint/formatting and seven README Python examples pass. Synthetic facts and a small test adapter only; no live API/LLM calls. No adapter, authentication enforcement, validation execution, retry/lookup execution, agent tool, workflow, persistence or later-stage feature is added. T002/T005/T007 remain unverified. The dashboard tracks this contract separately from submission/recovery execution: 7 of 43 items complete.

## Implemented company order-lookup contract — 2026-10-24

The user settled all five lookup choices, clarified the missing-result trigger, and authorized implementation. `domain/lookup.py` implements immutable `CompanyOrderLookupRequest` and `CompanyOrderLookupResult`; `ports/lookup.py` defines only async `CompanyOrderLookupPort.lookup_order(request)`. `CompanyOrderLookupStatus` has found, not_created, inconclusive, access_denied, temporarily_unavailable and invalid_company_data. Existing schemas and dependencies remain unchanged. No company lookup or recovery executes.

The request reuses the exact original `CompanyOrderCreationRequest` plus the lookup operation's `AccountContext`. Reuse context within an operation; later operations obtain their own without refreshing the original creation snapshot. Only the selected merchant must match here. Current lookup authority is company-owned; these records do not require the lookup actor to be the original creator or grant permission. No returned creation result is required, because interruption can leave an attempted request without a result. The original submission UUID identifies the request; no new lookup UUID is introduced.

Accepted future triggers: after creation returns unknown, or when resuming an interrupted unfinished submission that may have reached the company. A prepared request alone or pending state while the call still runs is insufficient. Original requests and declared attempt events now have synthetic durable journals. Actual dispatch evidence, workflow triggers and restart/resumption execution remain unimplemented. This operation does not cover website-created orders without WASEL submission history, general search or amendments.

Results contain submission reference, full lookup-input fingerprint, actual UTC evaluation time, status, optional official company number and safe reason. Found requires authoritative correlation to that specific request and a usable official number, with no failure reason. Similar business details cannot establish identity. Not_created requires definitive company evidence with its basis described in the safe reason; absence from a search cannot establish complete coverage, immediate visibility or that the dispatched request cannot finish later. Without those guarantees, return inconclusive. Denied access, temporary lookup failure and invalid company data stay distinct from inconclusive evidence. Every non-found outcome requires a reason and excludes the company number; denial discloses no order details. Validation cannot verify the evidence or safe text.

The versioned full-request fingerprint preserves exact original inputs, decimal representation and lookup context. `matches_request` checks reference, that fingerprint and evaluation time at or after original confirmation and lookup-context establishment. These are supplied-content/chronology checks, not proof of dispatch, external identity, company facts, authorization, noncreation or retry safety. Results remain outside OrderCaseFile and do not mutate submissions. A future workflow can construct accepted submission/case snapshots from a matching found result and the saved inputs, retaining prior history separately. Not_created does not classify the creation as rejected or technically failed. No lookup result automatically authorizes another create.

Adapters own authentication, translation and safe evidence interpretation; configuration supplies verified shared rules. The later workflow owns repeated lookup attempts, waits and limits. Adapters may perform company calls needed for one lookup, without hidden repeated-lookup retry/polling loops or creation. This does not change account/validation retry ownership. A later agent tool can accept a saved submission reference while trusted code obtains the original request and operation context; the model must not reconstruct inputs or receive credentials. No tool is implemented. T007 must verify correlation, definitive noncreation evidence, completeness, visibility and safe retry guarantees; no Talabetak capability is claimed. Recovery timing/limits, unavailable/inconclusive handling and operations fallback remain open.

Verification at the lookup increment: 465 tests passed (83 new lookup-contract cases), Ruff lint/formatting pass, and eight README Python examples pass. Synthetic facts and a tiny lookup test adapter only; no company/LLM calls, authentication enforcement, persistence, retries, tools, intake or recovery execution. The dashboard separately tracks this contract: 8 of 44 whole-project items complete. No LLM-powered behavior was added.

## Deployment model — confirmed 2026-10-22

Each WASEL instance is hosted separately for one delivery company. Talabetak is the first deployment. Another company receives its own deployment, configured integration, credentials, and operational data. WASEL is not planned as one shared service hosting multiple delivery companies.

Portability means reusing the core operations across these separate deployments. Company adapters translate external fields and API operations; company policy supplies required fields, statuses, zones, and business rules. Configure one company integration at startup. The core does not select a company for each incoming order, and the order model does not need a tenant-routing field. Merchants and branches remain distinct entities within the company.

Keep each deployment's database, conversation state, audit records, and integration credentials separate. The physical hosting technology remains undecided; separate deployment does not require a particular cloud provider or physical machine. Shared core code does not imply shared operational data.

Accepted account-context direction: fetch merchant context through the configured company integration at operation start and reuse it during the operation; ensure current authorization at the company action. Do not maintain a second authoritative merchant database or fetch a profile for every message. Persistent caching is deferred. Support selection among authorized merchants where applicable; staff entry uses the selected merchant's defaults. Integration mechanisms remain unverified under T005 and are not implemented.

Accepted rule ownership: the company is responsible for merchant-specific requirements/restrictions; do not build a parallel per-merchant policy system in WASEL. WASEL supplies verified merchant context to the company integration and handles company validation results. This does not remove shared WASEL checks or the requirement to apply verified company order-entry checks to WhatsApp. Exact external enforcement/validation mechanisms remain unverified.

Company-validation behavior — 2026-10-23 (records/interface implemented below; workflow remains future work): required company checks that cannot complete block WhatsApp final confirmation/submission. Website entry relies on company-performed company checks and requests WASEL checks only; company enforcement must still apply to updated values before creation. Reliable partial findings are returned when other checks cannot run. Company adapters own brief, bounded retries for temporary validation failures; limits/timing remain open. Optional existing GeoResolution input is accepted; this does not require resolved geography or establish company support for routing-dependent checks. The implemented request/result records and interface are described below; no company rules or remote validator are implemented.

Account-context clarification — 2026-10-23 (intended, unimplemented): the company website/backend supplies its already verified actor and selected merchant; WASEL does not repeat website login or merchant selection. The integration must establish a trusted handoff, still unverified under T005. WhatsApp staff entry supports selecting a company-authorized merchant from a menu or providing its identifier; a supplied identifier alone does not prove access. Reject an unauthorized selected merchant and guard against revoked access. Inspect the existing website before deciding menu labels and handling identical merchant names.

Accepted initial deployment fallbacks, used only when merchant settings are absent, are USD currency, Lebanese national-phone region (`LB`), and Lebanon delivery country (`LB`). Keep these in deployment configuration, with explicit order values taking precedence; do not add reusable-core defaults or claim these are verified Talabetak settings. Record whether defaults come from merchant settings or company configuration. Invalid defaults or unavailable required settings prevent context readiness; missing settings and failed retrieval are different results. Temporary dependency failure and invalid company data remain distinguishable, with safe explanations. The final context fields, automatic single-merchant selection, and failure categories are accepted and implemented as a contract above; actual company lookup and menus remain future work. Accepted account-lookup retry ownership: the company adapter handles brief, bounded retries for temporary failures, then returns temporary unavailability if they fail. Attempt limits and timing remain open pending company constraints. This is intended behavior for read-only account lookup; order-creation retry/reconciliation is separate. Company-owned login renewal does not imply a WASEL login workflow. See the answer ledger in `core_order_intake_discussion.md`.

## Order intake terminology and paths

- **Order draft:** WASEL's internal representation of one order being prepared. This names application data, not a prototype. Whether incomplete records can be retained remains open in `questions_for_talabetak.md` (T001).
- **Order batch:** A group of order drafts handled through an explicit batch intake path. It is distinct from a pickup collection batch. Each member draft has its own unique WASEL identifier. No batch business record or batch ID is persisted. Intake handles at most 10 orders for one merchant, supports multi-message and spreadsheet/CSV input, and allows collective or selected confirmation, per-order correction/removal, partial success, and retry of unresolved failures after reconciliation. Conversation/workflow state retains the order references needed to resume intake.
- **Single intake:** Prepare and validate one order, then follow the agreed confirmation and submission policy.
- **Batch intake:** Identify multiple orders, track each member separately, and apply the same per-order validation through a batch workflow. Do not treat several recipients as one order.

For warehouse entry, use the company's interface and field names, then map input to the same internal model used for WhatsApp. Apply that deployment's company policy. Staff do not need to interact with WASEL's internal schema. Merchants are identified from authenticated context; the agent does not ask them to identify themselves. Staff act under their own credentials. Data-entry staff confirm staff-entered orders under their own credentials. Only the owning merchant confirms merchant-entered orders. Verify role enforcement against the company API under T005.

Confirmed: distinguish information prepared in WASEL before submission from the official company order returned after submission. This does not commit us to separate tables or require the company to support draft records. Retention of incomplete information remains open under T001.

Confirmed: real WhatsApp and LLM calls belong in the intake workflow. Constructing internal order objects and enforcing exact validation rules run locally; these operations do not themselves need network calls.

Confirmed intake flow: merchant provides details, applicable checks pass, WASEL presents the full order summary, the merchant confirms, and WASEL automatically submits to the company. Requested updates repeat checks, full updated summary, confirmation, and submission of the update; company amendment support remains unverified under T003. Confirmation and submission are consecutive parts of this flow, with no additional merchant submission step.

Confirmed requirement: WhatsApp intake must apply the company's applicable order-entry validation rules as well as WASEL's checks. The user reports that Talabetak enforces checks through its website; the exact rules and their enforcement in the backend/API remain unverified under T002. Obtain authoritative rules and reuse company validation endpoints where available; otherwise reproduce verified deterministic rules through company policy/adapters outside the core. Local validation does not prove company acceptance. Company-side rejections must be handled in the future workflow, and substantive corrections require the updated summary and confirmation again. This is agreed future behavior, not implemented validation parity.

Address localization is internal. Preserve original and clarified text, derive locality, and keep street/building/floor/landmark/instructions within the address text. Retain a supplied map link; exclude coordinates from the order model. Unresolved geography is flagged for operations at route splitting and does not block submission. Confirm compatibility with the company API under T002. Substantive LLM changes must be visible in the final order summary; internal route classification is not a user confirmation step.

Customer and phone rules are tentative pending the company contract. Confirmed order semantics: one order may contain several parcels, with parcel count defaulting to one. The merchant enters `order_price` excluding delivery charge; the delivery charge is added automatically when printing the receipt. Keep order price, delivery charge, and final receipt total distinct. Verify rate source, calculation ownership, rounding, and printing/API representation under T004. Preserve exact decimal input. For nonzero price, use explicit currency or a known merchant/company default and show it in confirmation; ask if no default exists. Zero does not require a currency question. See the answer ledger and proposed fields in `order_model_questions.md`; do not treat unresolved answers as accepted defaults.

Use text identifiers internally; translate external types through adapters. After creation, use the company's official order number as the operational reference. WASEL's draft ID supports pre-submission tracking and retry reconciliation; omit a separate merchant order reference initially.

Phone parsing and normalization must remain portable across company deployments. Country knowledge and company output formatting are separate concerns. Store a usable phone number and retain original input through source references/edit history. Use known country context for local numbers and ask when an international country code cannot be determined. Talabetak-specific output formatting belongs in its adapter.

## 1. Core Architectural Philosophy: Strict Hexagonal Isolation
WASEL is a company-agnostic, stateful Multi-Agent Operations Brain for freight and last-mile delivery.
- **The Golden Rule of Portability:** `wasel_core` MUST NOT contain any hardcoded references to "Talabetak", company-specific status strings, specific API URLs, or company-specific business rules.
- **Inversion of Control (Ports & Adapters):** `wasel_core` defines strict abstract interfaces (**Ports**). Any delivery company (starting with Talabetak) is integrated by writing a **Company Adapter Plugin** + a **Company Policy Config** that plugs into those ports.

```text
                  ┌──────────────────────────────────────────────┐
                  │          COMMUNICATION ADAPTERS              │
                  │  • WhatsApp Business Cloud API Adapter       │
                  │  • REST / Portal Validation Webhook Adapter  │
                  └──────────────────────┬───────────────────────┘
                                         │ Canonical InboundMessage / Event
                                         ▼
┌────────────────────────────────────────────────────────────────────────────────┐
│                         WASEL CORE ENGINE (100% Portable)                      │
│                                                                                │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │                     ORCHESTRATOR & ROUTER (LangGraph)                    │  │
│  │       Routes events to specialized sub-agents & manages HITL pauses      │  │
│  └──────────────┬──────────────────────┬───────────────────────┬────────────┘  │
│                 ▼                      ▼                       ▼               │
│  ┌─────────────────────────┐ ┌───────────────────┐ ┌────────────────────────┐  │
│  │  Agent 1: Intake &      │ │ Agent 2: Pickup   │ │ Agent 3: Exception &   │  │
│  │  Geo-Disambiguation     │ │ Readiness &       │ │ Rejected-Cancel        │  │
│  │  • Field Validator      │ │ Batch Coordinator │ │ Mediator               │  │
│  │  • Ambiguity Challenger │ │ • Queries Case DB │ │ • Interviews Merchant  │  │
│  │  • Confirmation Loop    │ │ • Groups Orders   │ │ • Interviews Holder    │  │
│  └──────────────┬──────────┘ └─────────┬─────────┘ │ • Builds Decision Card │  │
│                 │                      │           └───────────┬────────────┘  │
│                 └──────────────────────┼───────────────────────┘               │
│                                        ▼                                       │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │              SHARED STATE & MEMORY ("THE ORDER CASE FILE")               │  │
│  │  • Lifecycle Timeline   • Resolved Geo Context   • Active HITL Threads   │  │
│  └─────────────────────────────────────┬────────────────────────────────────┘  │
│                                        │                                       │
│  ┌─────────────────────────────────────┴────────────────────────────────────┐  │
│  │                    ABSTRACT PORTS (Interfaces Only)                      │  │
│  │  • LogisticsSystemPort  • GeoProviderPort  • MessagingPort  • PolicyPort │  │
│  └─────────────────────────────────────┬────────────────────────────────────┘  │
└────────────────────────────────────────┼───────────────────────────────────────┘
                                         │ Implemented by adapters
                                         ▼
               One configured company adapter for this deployment
               (Talabetak first), plus geo and messaging adapters
```

The diagram represents one company's deployment. A future company's adapter is an alternative used in its own deployment, not a second company served by this instance. Shared state means state shared by workflows within this deployment only.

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
