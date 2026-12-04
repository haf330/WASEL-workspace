# WASEL — Portable Agentic Logistics Brain Architecture

## Current architecture — 2026-11-15

Dated status entries up to this date were moved unchanged to
`latest/history/Architecture-log-to-2026-11-15.md`. This section describes what exists now;
the sections below keep the accepted contracts, terminology and design philosophy. Add new
status entries as short sections under this one.

**Case agent action rules (2026-12-04).** App `fee62c8` separates three kinds of waiting in
code. A timer records what it waits for (a reply, the manager's decision, a promise, a check).
The case file shows when that has ended, and a wake replaces an ended wait. Each person carries
"nothing usable" (silence past a reminder, "idk", a brush-off, cursing, no step). A delay where
the driver and the merchant both have nothing usable is shown as blocked. More questions to
them and plain waits are then refused, so the agent reports. A later manager instruction
amends an approved plan. A second report needs evidence that the decided step failed. Design:
`case_action_rules_design_2026-12-04.md`.

**Case checkpoints and stalled delays (2026-12-04).** The shared case agent checks a
date-only future promise around the time of its source reply on the named day, within
Beirut working hours. This is a record check. The case instructions require a manager report
in the same turn when the watched delay is unchanged, the current holder has no workable step,
and no routine attempt is due. A new holder or new progress is assessed from the latest record.

**Page tours (2026-12-04).** Five grader pages carry a short guided tour. One shared
script draws it from steps listed per page; it reads the page and changes nothing.

**Custom Playground stories (2026-12-04).** The grader copies a prompt into an AI of their
choice and pastes a late-delivery or refused-cancellation story back into the Playground.
Code validates the story before starting an order in the grader's simulated shop through
the usual story path. The case agent sees the company record and chats. The grader's
role notes and expected result stay in the Playground's story card.

**Grader view scope and recorded history (2026-12-04).** With the pretend company on, every
operations page reads through temporary SQLite views chosen per request (`viewer_scope.py`, set
through `database.READ_VIEWS`). A grader sees the recorded history shop (55 tuning plays,
reloaded hourly as a snapshot frozen at now: finished plays across the 4 weeks before, the 6
unfinished ones open with their next check ahead; the agent never acts on that shop) and their own shop's cases since their
session began; staff see real merchants only. Starting a story, a new shop, sign-out and an
expired session close the shop's open cases ("Playground: …" reason). Each grader shop has its
own manager and staff (a per-shop branch id `<branch>--<shop>`). Not yet hosted.

**Playground agent timeline (2026-12-04).** Beside the chats, the Playground shows the
newest case's agent steps and problems from the same saved trace as the case page: wakes,
manager reports, watches, timers, notes, handoffs and the close; blocked actions, step-limit
stops and failed wakes as problems. No message text. It refreshes with the page's poll, so
steps appear while a wake runs. Suggested replies ("reply ideas", "Try a twist") are gone.

**Playground clocks (2026-12-04).** Each grader's assigned synthetic shop starts at
10:00 Beirut on sign-in or Start fresh. Shop time drives order and case work. Burst collection
and retries use elapsed time. The simulator keeps the shop offset in its existing metadata.

**Grader OpenRouter keys (2026-12-03).** The hosted Playground checks and keeps pasted keys
in process memory. Queued turns and cases reference their owning lease without storing a key.
The default server key drives HTTP and Operations readiness independently of grader keys.

**Playground order references (2026-12-03).** Shared reply attribution recognizes the short
labels the simulator displays, such as `#000009`. A unique eligible label can settle a held
reply by code. Ambiguous labels and conflicting order references still block attachment.

**Scheduled case contact (2026-12-03).** The coordinator checks Beirut working hours when
it runs due work. It moves an overdue follow-up to opening and keeps the timing rule on
resumed wakes. The case messenger checks the same rule before claiming an outbound message.
At opening the coordinator reads the current company record before acting.

**Data retention decided (2026-12-03).** Owner delegated it. Closed cases are kept for 2 years, then
names, phones and addresses are removed. Unfinished orders are kept for 30 days, traces and
model logs for 90 days, and backups for 30 days. A deletion request is handled within 30 days.
Details are under T001 in `questions_for_talabetak.md`. Not enforced in code yet: no real data
exists until a real message channel is connected.

**Operations monitoring steps 4–6 (2026-12-03).** App `0c17ecb`: `wasel_runtime/case_sample.py`
grades closed released-version cases with the release judge panel. It grades every hand-off,
every case that came back and every safety note, plus a fixed 20% of the rest. It asks only the
questions that need no story, and stops hard at USD 1 per Beirut week. Results go in
`judge-sample.sqlite3` beside the application database, so the schema is unchanged. It runs on
command for now (no timer). Talabetak allows grading real cases (owner, 2026-12-03); none exist
until a real message channel is connected.
`quality_signals.py` counts leading signs per case and case mix against the tuning stories.
`weekly_review.py` builds the Weekly review's closing loop. `monitoring.py` sends seven new
gauges and `local_alerts` checks every rule without Grafana; `targets.py` adds a 6-hour window.
`deploy/grafana/monitoring.toml` has seven new rules, and every rule now carries a "check first"
line. Grafana is not wired on the Azure host: the compose file passes no `GRAFANA_*` keys.

**Operations monitoring steps 1–3 (2026-12-03).** App `a8cbc5c`: `wasel_runtime/metrics.py`
is the one registry of shown metrics (question, how counted, target, minimum count, what to do
when off). Pages, the "?" help and Grafana alert descriptions read it. Shares under 5 cases say
"too few to judge"; under 30 they carry a Wilson range. The sidebar is grouped by question:
Outcomes (`/operations/outcomes`), Agent quality (`/operations/quality`, which now holds
ratings), Service health, Testing and releases, Weekly review. Old addresses redirect (308).
Each page opens with at most four linked numbers (target, comparison, sparkline), then trend
charts with target, previous period and release markers. Outcomes adds the case flow, solved
alone vs held 7 days, time to close by kind and opened vs closed; the Overview adds open cases
by age. The release judge's figures are copied from the release report, not measured in the app.
Read-only; no model calls.

**Playground order-read evidence (2026-12-03).** The case-agent trace keeps a small snapshot
of the order details returned by a read. The grader's case panel reads those saved values
for its own shop and lease, including the read before the most recent sent question.

**Model budget settlement (2026-12-03).** Intake and OpenRouter calls reserve an upper bound
before dispatch. A valid cost reported by the expected provider settles the individual
reservation once. Unknown costs and historical ledger totals retain their upper bounds.

**Recorded runs (2026-12-03).** App `7b97d5e`: `wasel_runtime/recorded_runs.py` serves
`/operations/playground/recorded/<key>` (any signed-in viewer) from the packaged
`recorded_runs.json`: messages by role, the case and the company record. No database, model or
case access. Since 2026-12-04 the file holds the owner's three praised self-played stories,
made by the workspace's `experiments/playground-records/export_praised_plays.py`.

**Scripted driver turn (2026-12-03).** App `95f1a3c`: the playground sends one scripted driver
message through the normal test-chat event with message id `pg-sim-driver-<case id>`; the
service already drops a repeated id, and `TestChat.typed` now shows it once. The playground's
live case adds `pending_solution` (the pending proposal's saved words). No agent change.

**Blocked actions in the case view (2026-12-03).** App `0e23859`: `case_views` turns saved
case-agent trace events (`case_tool_refused`, `reader_rejected`, `reader_failed`,
`case_wake_failed`, `wake_failed`, `deadline_blocked`, `company_back`) into timeline rows with
stable ids. The case detail adds `blocked` (latest block with nothing visible after it) and
`outcome` (closing company step, handoff or open), which the playground links to. Read-only; the
agent, its gates and model calls are unchanged.

**Playground delivery reply (2026-12-02).** The driver can say they delivered and will mark it
in the app. A hint points to the existing Mark delivered action after that reply. The chat
and simulator actions remain separate, so the case agent closes on the recorded company step.
Mark delivered now sends the existing order-change wake as soon as the simulator records
delivery, including after hours (2026-12-04). Scheduled checks still wait for opening.

**Handling instructions in order reads (2026-12-02).** App `1ea0a1c`: `OrderDetails` carries
optional `special_instructions` (excluded when empty); the simulator's submitted-order projection
fills it, so the case agent's `read_order_details` shows exchange or no-opening instructions.

**Phone quote check (2026-12-02).** App `51ddae8`: intake grounding now covers
`customer_phone` and `alternative_phone`. The proposed number must equal, after the same
normalization, a number written in one cited merchant quote (digit groups joined, never split);
otherwise the field is held and no summary is shown, also during a semantic-reviewer outage.
Price meaning and handling instructions are unchanged.

**Case-agent course demo and staff status (2026-12-02).** The local playground can select the
frozen case agent through the service launcher. The case view reads the latest approved or
changed plan, the sent instruction, and the pending check to show the agreed step and its owner.

**Case-agent quiet watch, verified reads and wake dedupe (2026-11-29).** App `5c6a92c`:
`CaseAgentLoop` now runs `quiet_first_move` for low-risk first delays before waking the model;
failed or mismatched `read_order_history` calls raise `company_read_failed` (M218 retry/flag)
instead of falling back to stale `wake.history`, `CaseAgentCoordinator` checks readability
before firing `wake:`/`promise:` checks, and `CaseWake` reports consumed mid-wake news so
`CaseCoordinator._wake_traced` does not launch a redundant `reply` wake. Offline tests only.

**Case-agent manager approval (2026-11-29).** The saved report and follow-up messages carry
a plan association. The case file shows linked quote numbers. The wake checks the manager's
reply against the delivered current proposal before it saves a decision.

**Case-agent story evaluation (2026-11-29).** The scorecard reads delivered question messages
and saved promise checks. Each try records the models used for the case agent's decisions.
The close gate checks new pickup or return evidence against the saved watch or approved
plan. The simulator clock and case-agent close gate recognize the documented status/detail
pairs while storage and scorecard summaries retain both raw fields. First warehouse
custody as registration is a simulator rule.

**Case agent checks before sending (2026-11-29, loop rework step 6, offline only).**
`case_agent/reader.py`: a code screen (internal ids, other orders, the manager's words), then a
second reader (Luna low) that sees the draft and its grounds but not the agent's reasoning and
also catches followed malicious instructions and safety problems (`safety_flag` traces).

**Case agent live model (2026-11-29, loop rework step 5, offline only).**
`wasel_runtime/case_agent_model.py` runs the case agent on OpenRouter with built-in tool
calling at high effort, on the investigator's settings, ledger and provider order (OpenAI,
Azure, Claude Haiku). Tested on mocked HTTP and one paid smoke play (2026-11-29); selected in the grader playground through service.coordination_design.
`read_order` now gives the order's current and first-submitted details.

**Case agent instructions (2026-11-29, loop rework step 4, awaiting owner reading).**
`case_agent/instructions/`: an always-on charter (about 1,800 words, against about 54,000
characters of prompts today) plus guides code picks by case kind, recorded reason and stage;
`case_agent/skills/` holds the two extras the agent opens. `instructions.py` assembles them and
names a version. No numbers or durations in the texts. The grader playground uses these instructions.

**Case agent wake (2026-11-29, loop rework step 3 done).** `case_agent/wake.py` runs one wake
against a model port: steps of tool calls, each gated and carried out by `act.py` on the saved
records; 8 steps, 3 refusals or 2 capped wakes hand to staff; news arriving mid-step holds that
step's messages and the agent decides again; a failed wake resumes with the same id and never
sends twice. `people.py` lists who may be contacted (never a customer). The hosted grader configuration selects this wake loop.

**Case agent tools and gates (2026-11-29, loop rework step 3, first part).**
`coordination/case_agent/`: `tools.py` (15 tools for built-in tool calling, sent in full and in
the same order every call, with a version), `gates.py` (the seven hard limits and 3 messages a
wake, checked against the case file with fixed refusal codes) and `times.py` (time words to
deadlines in code; no calculator). Not used by any agent yet. Still to come in step 3: running
the calls against the records, resumable wakes and new events joining a running wake.

**Case file and time labels (2026-11-28, loop rework step 2).** `coordination/case_file.py`
builds the new case agent's working memory from saved records on every read (rebuildable, no
writes): company steps with Beirut time and "how long ago", each person's whole conversation
(only long cases drop the oldest uncited lines), their state, silence and message-pace counts,
facts with their source message, a question log with the reply each message expects, numbered
plans that go out of date when the record moves, pending timers, the agent's latest note, earlier
cases on the order, and what changed since the last wake. Older cases contribute settled points
as facts. `coordination/time_labels.py` turns September aggregates in `usual_times.json` into
plain "within / longer than usual" labels; the agent never sees the numbers. Not used by any
agent yet; today's investigator is unchanged. Plan: `agent_loop_rework_plan.md`.

**Scorecard speed and the silent driver-held clock (2026-11-28, proposal 6).** App `55aab7d`:
`runner.speed` reads each try's record for story-clock hours from the case opening to the first
agreed plan, first report, first decision and close; `scoring.speed_result`/`speed_totals` show it
per story and across stories in `report.md`, the command output and the Test results run page.
Reported only, never gating. The existing no-action clock already opens a case for a parcel silent
72 hours with a driver (status-blind, from the last step); now covered by a test. 72 hours is
WASEL's working assumption (T009).

**Delay triage (2026-11-28, owner option A).** App `cfb4132`: `investigation/triage.py` reads the
low-risk table `investigation/delay_risk.json` in code. A first delay labelled Request Postpone,
سيتم توصيله في المرة الثانية or Transfer gets a quiet `DelayWatch` (`quiet: true`, no sources)
before any model call: Delivered closes it in code; a new delay, a cancel request or 48 hours
ends it and the same wake investigates, with no forced manager report. Every other delay is
investigated at once. Competing wakes go high risk first (`case_rank`). Offline tests only.
Revised 2026-11-28 (owner "Yes, 24 h once", app `a1eeaee`): Delivered & Return also
closes and Cancel Confirmed also ends the watch; a new attempt (raw `Picked Up` with detail
`To Be Delivered`) recorded at hour 48 extends the watch once by 24 h (trace
`quiet_watch_extended`; `_followed_up` treats it as a new check time so hour 72 still wakes).
Status and detail stay separate; the simulator also accepts `Cancel Confirmed` and
`Delivered & Return`. Older stories still use `In Warehouse`/`In Return` as statuses.

**Approval scope and authorized timing changes (2026-11-28, M221).** App `d89e96a`:
`investigation/plan_authority.py` checks `earlier_plan_reply` in `_after_report` so a reply
linked or matching only a superseded proposal asks about the current plan without recording
an approval. During an active decision watch, `_coordinate_approved_time` updates the
`DECISION_NOT_SEEN` check when the same assigned driver confirms a customer-agreed time
inside an explicit single-day delivery window (`delivery_window` / `agreed_delivery_time`);
new drivers or times outside the window still report for manager approval.

**Saved-order switch, experiment only (2026-11-25).** `CaseAgentBase.saved_orders` is None by
default. When the scorecard sets it (`--saved-order`), `read_order_details` adds a
`wasel_saved_order` section, labelled not proof, with its differences from the company record.
With `saved_order_at_start` the same section is in the agent's opening view. Production code
never sets either, and no production reader exists. Not adopted (owner decision M192, 2026-11-25).

**Sign-in and playground (2026-11-25, GA1–GA4).** Implemented, not yet hosted. With
`service.sign_in` set (the hosted settings only) `wasel_runtime.access` replaces the
this-machine-only guard: a signed session cookie, staff accounts from the environment and one
shared grader account. A grader's copy of each page has no form that changes something; the
server refuses staff actions too. The playground (`/operations/playground`) drives the test
chat's endpoints, limited to one invented shop per grader session (least recently used of a
generated pool of 30). Local runs are unchanged. 26 Nov (GA5–GA7): the hosted shops sit in a
pretend company of 7 branches, 61 routes and 96 invented drivers; a story's order goes to the
route driver of the customer's area, and a service thread runs other shops' orders in the
background (the agent does not watch them).

**Operations pages by evaluation space (2026-11-25, EV1, EV18–EV19).** `wasel_runtime.spaces`
works out each space's numbers when read (saved test runs; production cases by
`releases.case_version`; spans, targets and service health) and `space_pages` draws them with
`charts` (server SVG). Spaces never mix: test runs only on Testing, real cases of released
versions only on Production agent, service steps on Service health. `targets` has a fifth target,
company system reads that work (2%). Navigation: Operations, Evaluation (three spaces, weekly
report, ratings), Administration (System page).

**Agent versions, production and development (2026-11-25, AV1–AV7).** Every running setup and
the scorecard play the `points` design (the code default stays `notes` for older scripted tests).
Agent versions 0.1, 0.2, … (beta below 1.0) come from `agent-v0.N` Git tags
(`wasel_runtime.agent_versions`); `python -m wasel_runtime.agent release` records a release with
its note and tags the commit, `agent production` runs the service from a worktree of the tag, so
production stays frozen while development continues in the checkout. Releasing needs every
approved story; every run is compared with production story by story. Scorecard tries play in
parallel processes (`evaluation/play.py`) with the invented people on
`examples/scorecard-people.toml`. Plan: `agent_versions_plan_2026-11-25.md`.

**Changing a sent order, step 1 (2026-11-23).** A company port `CompanyOrderChangePort`
(list the merchant's open orders, change one order once per reference, look a change up) is
implemented only by the simulator and its HTTP client. Statuses and rules are assumed
(AM1-AM9, T003): New Order only, at least one parcel, only WASEL-created orders carry the six
changeable details. Her orders still being sent are listed too, and a pick keeps her words
until the result (AM17-AM18). After `FrontDoor.report_result`, the active task may act on it
(`result_arrived`): created runs the change chat with the kept words, not created closes. Step 2 adds a
third menu task, `TopicKind.CHANGE` ("Order change"),
which lists her orders, always asks which one and reads its status on the pick; like a
pickup it is closed, not kept, when unfinished (AM10). Step 3 runs the order chat on a copy
of the current order (`ChangeHost`: six editable details, the new address replaces the old,
added instructions); the shared intake gains a `cancel_order` reading allowed only there
(AM11), and a short "(was: …)" message precedes the unchanged summary (AM12). Step 4: a
confirmed change becomes a durable `ChangeJobs` job (own table in the application database)
run by the background worker: re-read (New Order, unchanged details), claimed single send,
result under the topic, one saved lookup for an unknown result, never a resend. A stopped
change job (manual check, unconfirmed result message, unexpected error) is listed under
System's "Stopped order changes", where staff record a checked outcome (WASEL tells the
merchant once), resend an unconfirmed message once or mark it told, or close an error with a
reason (AM14-AM16). Plan:
`order_amendments_build_plan_2026-11-23.md`.

**Order collection (2026-11-22).** The service reader, proposal form and semantic
reviewer share the owner's summary rule. Once name, phone, address and amount are
present, show the summary unless the merchant says more is coming. A correction
requires a fresh summary and subsequent approval.

**Operations home and System (2026-11-22).** The local-only `/operations` route renders the case
board, daily handling gauge, seven-day closure chart and activity. `/operations/system` groups the
existing maintenance views and takes the redirect from their action forms. The shared admin sidebar
nests Open cases under Overview and maintenance sections under System. It marks the section
selected by the URL fragment. The palette uses `page_style.STYLE`. The read-only pulse refreshes
charts from saved case records.
Active work and saved check times drive home motion. Staff flags, Calm and reduced motion suppress
case motion.

**Change requests (AM8, 2026-11-23).** Application schema 34 keeps the merchant's exact words,
order number, status when asked, merchant ID and request time. The System staff queue counts open
requests in the home page's Needs you total. Done stores the typed staff name and closure time
alongside the operations audit entry in one SQLite transaction. This queue does not wake a case.

**Staff actions on the case page, step 1 (2026-11-22).** `wasel_runtime.case_actions` adds six
recorded operations actions on one case (take over, hand back, clear the flag, move the next
check, close, record the manager's decision), applied under the coordinator's case lock. A hold is
the latest take-over/hand-back row in `operations_actions`; the coordinator's new `case_held`
gate (beside `may_act`) refuses wakes and checks on that case only while keeping the held case in
`_waiting_cases` within `WAITING_WINDOW` so a second plain reply is not filed under another open
case. Hand back drops only missed reminders (other missed checks run as usual) and schedules one
`WAKE` (`handed_back`), keeping a pending reply wake as that wake; on `handed_back` or
`decision_recorded_by_staff` wakes (and on unseen steps during a decision watch or before carrying
out a staff decision), the agent checks for a new company step first so a `Delivered` step is not
missed. `CaseProposal` gains `recorded_by` and `heard_by_phone` (M155: a phone decision cites typed
words, no message); the investigator carries out a staff-recorded decision through its
`read_decision` reader and `_carry_out_decision`, and flags `staff_decision_unclear` when the
reading disagrees. Hand-back notes reach the agent as `staff_notes` (attributed, not facts). No
schema change.

**Staff actions on the case page, step 2 (2026-11-22, S3, S4, S8, S10–S12).** Three more case
actions in `case_actions`: send as staff (`CaseMessenger.send` with a `staff:` key and no
follow-up plan, so no reply reminder; the merchant outbox holds it like the agent's messages),
re-send the report (the saved report text under `staff:report:<proposal>:<n>`, then
`schedule_silence(..., restart=True)` for the manager; refused when the first send is in
`unsent_outbound()`, within an hour, or when an inbound message or a company step
(`CaseCoordinator.company_history`) is newer than the report), and check now (a `WAKE` with
`check_now`, one of the coordinator's `STAFF_WAKES` that check a newer company step first).
`live_checks` and `ratings` skip `staff:` messages; `CaseTools.observation` marks them
`sent_by: staff`. Offline only; no schema change.

**Fewer odd questions (M166–M167, 2026-11-23).** In the points design `points.view` lists a
playbook test only once touched; `_ask_with_points` refuses a second question to the same
person on a point (`point_asked_before`) and a second try-again request unless
someone other than the driver replied since the last (`call_requested`, M168), and keeps `request_call` offered past the driver's rounds after
someone else's reply (`_retry_past_rounds`, M169); `request_call` asks the driver to try again on this trip (another call or a
detail someone gave), and `points_role_limits` gives the decider that role limit while
`roles.json` keeps the old one for "notes". A point written "A4: …" reads as A4; a free name on a
call request becomes a new point.

**Coordination agent instructions (M158, revised by M170–M179).** The points design's decide prompt is
built by `agent._points_decide` from `investigation/prompts/points/`: the shared `decide.md` plus
the current stage's section, picked by `decision_stage` from the case file (`stage`, and
`manager_instruction` for a manager task), filled from `points/cards.json`. The rules card and case evidence precede the turn request.
Before a points delay watch, `_commitment_refused` runs `read_commitment` on the cited words and
WASEL's preceding question (M183; a failed call still watches).
The delay card's watching section requires an accepted or volunteered commitment (M178) and
takes the deadline from that commitment's time (M179); the investigating section asks for current
evidence of driver ability before `request_call`.
Playbook advice is optional in points mode. "Notes" keeps `decide.md` and the cards, pinned by
a hash test.

**Playbooks (M159, 2026-11-22).** `playbook_for` and `delay_playbook_for` build both views from
the same parts as data: cause checks with unique test IDs, suggested actions, and delay-only
causes with real roles. The points versions follow the evidence and distinguish delivery details
for the same address from a record change.
`tests/unit/test_playbook_structure.py` checks the files.

**Coordination agent tools (M157, 2026-11-22).** With `coordination_memory = "points"` the
investigator decides with `investigation/actions.py`: thinking plus one action, chosen from
separate tool shapes in the existing structured answer (no native function calling).
`CaseInvestigator._offered` builds the tools for each decision from the stage, the points
limits and whether a reply is owed; `actions.decision_model` makes a schema with only those
tools. `_do` carries out the action and records `action_result` (done, refused or waiting, a
fixed code from `failures.REFUSAL_CODES`, the message number), which the next decision sees as
`last_action`. The decision writes no notes; the report writer reads the points, quotes and
messages. `actions.TOOLS_VERSION` is in the prompt version, the release fingerprint and each
`open_step`. The "notes" design is unchanged.

**Coordination memory, case points (M156, 2026-11-22).** `investigation/points.py` draws up a
case's points: core report facts per card, the playbook's tests and decider-added ones. Their
states are folded from append-only trace events (`point_asked`, `point_update`, `point_added`,
`memory_read`). `CaseInvestigator._read_replies` runs the `write_memory` call (Luna, low
reasoning) on new replies; code accepts updates only with a word-for-word quote from a new reply.
`_ask_with_points` keeps the question limits. In a manager task, `_task_rounds` counts each person's questions since
the latest task (M181: the question plus one follow-up). The points manager-task ask path also
uses the saved outbound send plans and replies to detect a repeated customer check across task
renewals. The comparison uses the recipient, resolved point, and wording of the check. New
settled case evidence reopens it. Completing the core points no longer removes
questions and allowed retries (M176). `_points_view` gives the Decider the points, the rounds
and a trimmed message list. `read_transcript` restores the full list. Selected by `CompanyPolicy.coordination_memory` (from the settings file; part of the
version fingerprint). The code default stays `"notes"`; every running setup and the scorecard set
`"points"` (AV1, 2026-11-25).

**Operations moments, step C (2026-11-22).** `lively.js` plays a closing moment before it swaps
in the new list (skipped for "needs you" and when motion is off). It gives sections a highlight
for release and run events and for a target turning met. It refreshes the wrapped
`#part-release`, `#part-targets` and `#part-test-results` parts, but holds any part whose form
fields changed until "show" is pressed.

**Operations motion, step B (2026-11-22).** `operations_pulse.events()` reads the latest
real events from saved cases, the trace (stage changes only), proposals, releases and test runs,
each with a stable id. `pulse()` adds counts, whether a turn or wake is running, target states and
a signature. `static/lively.js` asks `/operations/pulse`. When the signature changes it swaps in
server-made parts of the same page and animates only what changed. The case page replaces the
status badge, stage bar, Now card and timeline list from the same response. The timeline filter
stays selected. The script uses server-rendered HTML and keeps "needs you" still.

**Operations look, step A (2026-11-22; Overview decluttered 2026-12-03).**
`operations_pulse.today()` reads the Overview's counts (needs you, overdue checks, open, the
7-day share handled without staff) from saved cases, their trace and `operations_actions`, and
writes nothing. `case_pages` draws the top row, the needs-you list, the stage track, rows or
cards and the shared top bar.
The view choice comes from `?view=` or the `wasel_cases_as` cookie. There are still no scripts.

**Coordination case views (G8, 2026-11-21).** The operations page reads open cases from
the application database, including when the coordinator is offline. The detail view joins
case-scoped words, company steps, decisions and proposals from saved records. Trace links
use matching case spans in the local tracing database.

**The case carries on after staff confirm a send (G7, 2026-11-21).** Each case message is
claimed with its `follow_up` (JSON on the saved `OutboundMessage`): who it went to, whether
the reply reminder and silence start, a decision's commitment, and the agent's own trace
records. `CaseCoordinator.resend_message()` / `mark_message_sent()` (called by the operations
view) apply it from the staff action with `schedule_silence()` and no model call, trace
`send_confirmed_by_staff`, and clear `send_outcome_unresolved` / `proposal_not_sent` once none
of the case's messages waits for staff. `store.staff_confirmed()` lets readers count a resend
or marked message as the one it stands for.

**Coordination messages that may not have arrived (2026-11-21).**
`SQLiteCoordinationStore.unsent_outbound()` lists claimed, unknown and failed case messages
about open cases, not marked as sent (`coordination_marked_sent`, schema 29) and not resent;
`Service.unsent_coordination()` leaves out claims whose person lock is held (being sent now).
The operations view shows them; `CaseMessenger.resend()` claims the one resend under
`resend:<message id>` and sends it through the usual outbox. Nothing resends automatically.

**Bounded concurrency & keyed locks (M139, 2026-11-18).** `wasel_core/concurrency.py`
provides runtime-checked `KeyedLocks` enforcing `LEVEL_POLL -> LEVEL_CASE -> LEVEL_PERSON`.
`FrontDoorRuntime` runs distinct people's bursts/turns concurrently across
`max_turn_workers` (`8` default) while keeping same-person state, `MB1` burst holds, staff
takeover, `FrinzoChannel` apology/sends, and `MerchantOutbox` releases ordered per person
(`FrontDoor` releases `person_lock` before dispatch). The service saves a due wake with the
replying role before dispatch and lets the intake worker return. `CaseCoordinator` runs
reply-triggered and scheduled cases in one pool (`max_coordination_workers`, `4` default), batches
cross-merchant poll wakes, re-checks `case_watermark` mid-wake, and serializes only shared
recipient sends (`CaseMessenger`, `MerchantOutbox`) and silence timers. A delay watch lets
an attached reply through even if the company timeline and the mid-wake watermark are stable.
`Service` enables SQLite `WAL` + `5 s` busy wait (`BEGIN IMMEDIATE` on direct connections) while keeping the
single-process `.wasel.sqlite3.serve.lock` and surfacing worker/queue/`lock_wait_failures`
counts on `/health` and `/operations`.

Local candidate `f03fa10` routes a plain reply with one open case and no attribution
signals or held clarification using local records. Its case wake still reads fresh company
details. The merchant receipt guard missed on published base `63b4980`, so publication is held.

**Service reliability (2026-11-19, app `6744d00`).** Staff takeover is atomic against held burst text
(`SQLiteTopicMemory.hold_for_staff`, `hold_inbound(check_staff=True)`; flushes re-check the hold).
`/health` reports draft and burst timer liveness and returns 503 when any managed thread stops;
transient reply-wake errors clear once coordination works; `Service.stop()` clears thread handles.
Operations actions use the stored person channel and the person lock; job `.lock` files are removed
on release.

**Frinzo message connection (FZ1–FZ8, 2026-11-18).** `wasel_runtime/frinzo/` holds a
`FrinzoChannel` (a messaging port that also saves sent messages like the local channel) and a
pretend Frinzo. Schema 27 adds `frinzo_events` (saved incoming events, handled from the copy),
`frinzo_sends` (each send's last known result) and `frinzo_apologies`. `[service.frinzo]`
selects it in `serve`; the webhook is `/integrations/frinzo/events`. Only this package knows
the format, so Frinzo's real one replaces it there.

**Talabetak meeting changes (TM1–TM5, 2026-11-18).** `CanonicalOrderDraft.special_instructions`
(optional, left out of dumps when absent, so earlier fingerprints hold). Real geography sits
behind a switch read per checked order (`Service.geography_on`, recorded operations actions;
no schema change). Tasks can attach buttons to replies (`TaskReply.choices`); a tap on a
`topic:say:` button reaches the task as those words. Pickup holds a confirmation until the
ready time and vehicle are known.

**WhatsApp test bridge (SV60, 2026-11-18).** `wasel_runtime/whatsapp.py`: a test-only channel
(simulator mode, `serve --whatsapp`) that takes Meta's signed Cloud API webhook into the usual
channel events and sends WASEL's messages to real test phones, mapped to simulator people by a
private list. It saves sent messages like the local channel, keyed by Meta's message ID.
M191 static pins become coordinate URLs at the Meta boundary. The coordination reply path
uses the existing sender, message ID and quoted message reference to assign or hold the
message. Production location ingress through Frinzo awaits Talabetak evidence.

The points agent's pin relay follows a numbered inbound case reply. Code verifies
the cited words and takes the URL directly from that reply. The driver send uses the
recorded address. The report puts a changed destination and the source of its confirmation
into the Branch Manager's approval request.

**External coordination handover (proposal, 2026-11-17).**
`talabetak-coordination-package/` specifies requested external data, message/event
interfaces and operations answers. The contracts are review proposals; real company/
Frinzo adapters and production ingress remain unimplemented. No runtime change. (Superseded 2026-11-18 for messaging: see the Frinzo entry above.)

**Reply timings (SV38, 2026-11-17).** The front door reports each handled message or burst
(burst wait, duration) through an optional `record_turn` hook; the service writes them to
`turns.sqlite3` beside the usage records. Order-model calls record phase, seconds, route-check
seconds and reused prompt tokens. Recording only; no behaviour change. SV44: on plain order turns the reading call's
drafted reply is sent without a second call; other turns keep the separate reply call.

**Company connection (SV50, 2026-11-17).** An optional `CompanyEventFeedPort`
(`read_company_events`) gives coordination company updates from a saved position
(`CaseCoordinator.poll_events`, schema 25). `wasel_runtime.company_api` holds the client for
WASEL's proposed contract and a pretend company. SV53: `[service.company_connection]` makes
the service use it, with a saved connection state (schema 26) and the outage alert.

**Shape.** `wasel_core` holds the domain records, ports and agent logic; it imports no
company or channel code. Ports (`wasel_core/ports/`) cover accounts, validation, creation,
lookup, reconciliation, submission, order review, case storage, memory, messaging, logistics,
pickup, coordination, policy and geography. `wasel_runtime` composes them for local use. The
only company implementation is the simulator (`wasel_runtime/simulator/`, invented data,
loopback HTTP); the only messaging adapter records messages and sends nothing. Durable state
is SQLite (schema 23, `wasel_core/memory/`). Settings are strict TOML. Models are called
through OpenRouter with fixed model/provider candidates, budgets and a usage ledger.

**Order intake (Stage 2), synthetic.** Collection checks, shared complete-order checking,
company validation through the port, review/confirmation, confirmed background saving,
initial submission, bounded reconciliation and merchant outcome. Real company rules, API and
channel are unverified (T001–T007).

**Confirmed-order history (CH1), synthetic/offline.** Confirmation saves accepted field
changes, supporting merchant messages, recorded summaries and exact approval evidence before
handoff. The immutable archive survives task closure; draft copies follow draft cleanup.
A trusted local read joins existing submission evidence. Legacy checkpoints are marked
incomplete. CH2 adds a separate localhost browser viewer for owner/developer inspection, with a fixed
merchant scope, confirmed-order search and expandable business evidence. It uses a single
read-only SQLite snapshot per page and distinguishes initial submission from later saved
reconciliation. Legacy/missing evidence stays explicit; there are no action routes or model/
company calls. Real authentication and real-data retention remain unapproved. See
`order_change_history_discussion.md`.

**Order result path (OL1, 2026-11-16), synthetic/offline.** The background worker
(`ConfirmedOrders`) no longer has to bypass the front door: given `results=FrontDoorRuntime`
it reports through `FrontDoor.report_result`, which labels the message, links it to the order
topic and records the result state (`topic_results`). The front door answers replies to a
pending or created order with fixed text. An optional host `reconcile` callable gives one
follow-up after an unknown result. No model is involved. See `order_loop_discussion.md`.

**Single service (SV1, 2026-11-16), offline.** `wasel_runtime.service.Service` is the
composition root: it builds the stores, front door, order host per sender, background worker
and timers from the runtime settings, on one application database. The order host now lives
in the application. A FastAPI web entry (`wasel_runtime/http.py`) takes channel events in
our own neutral format on localhost with a shared secret, and a local channel adapter saves
sent messages. Pickup runs behind the same front door with its conversation saved per
topic. When staff write to a person from the same number, the front door holds that
person's conversation for staff until a hand-back (`shared_number_discussion.md`).
The existing case coordinator runs in the same service behind the merchant outbox, with a
driver thread for company events and deadlines, running distinct cases concurrently (`max 4`
workers) under per-case and per-person locks without blocking unrelated merchant turns. An
operations page (`wasel_runtime/operations.py`, P7) on this machine only lists stopped jobs
with their reason, failed bursts, timer errors, waiting coordination messages, staff-held
conversations and model spending, and offers only recorded actions (resend once, mark as
told, record an outcome after a manual check, pause, hand back). No sign-in. With
`serve --test-chat` the service also serves a simulator test chat (P8) that sends events as
any invented sender through the channel-event path and has simulator controls; the older
playground with its own wiring was retired to `archive/2026-11-17-retired-test-tools/` (H1). Real geography is an off-by-default service
option (`service.geography_settings`, J1): the worker then uses the real resolver. Failed
turns are retried by the front door with a team hand-off (K3), and the order model falls
back across zero-data-retention routes (K1, K2). S2 container packaging (2026-11-17, app
`0e2ca8b`) adds `ServiceSettings.host` (`0.0.0.0` option), `log_level` (`info`, `access_log=False`),
`operations_client_cidrs` (for host-loopback Docker bridge access to `/operations` while keeping
`Host` loopback checks), HTTP 503 on `/health` when managed worker/timer/coordination threads stop,
automatic missing-ledger init plus `serve --auto-init`, `Dockerfile`, `docker-compose.yml`
(named SQLite volume, `restart: unless-stopped`, `--test-chat` off by default, optional `sim-chat`
profile), `deploy/service.toml`, and `deploy/Caddyfile.example`. S2b (2026-11-18) adds online
SQLite backup (`wasel_runtime/backup.py`, `db-backup` via `sqlite3.Connection.backup()` and
`PRAGMA quick_check` across all existing configured SQLite databases), container-ready model
configs under `deploy/` (`deploy/pickup-luna.toml`, `deploy/coordination-decision.toml`,
`deploy/geography-luna.toml` persisting ledgers/logs under `/data`), early fail-fast schema
checks before model-endpoint verification (keeping `db-upgrade` explicit), and an in-container
`db-backup` check in CI. S2c (2026-11-18, app `60db56a`) adds a versioned backup
`manifest.json` (roles, relative paths, sizes, SHA-256 checksums, schema/package metadata),
offline `db-backup-verify` (`PRAGMA integrity_check`), safe `db-restore` (exclusive `serve`
OS lock file `.wasel.sqlite3.serve.lock` + `--confirm-stopped` + SQLite lock checks, schema
compatibility enforcement with `--allow-older-schema`, staged replacement, recovery directory
for replaced files, `-wal`/`-shm`/`-journal` sidecars, and unbacked-up configured SQLite files,
plus rollback/manual recovery reporting), optional `WASEL_COMPANY_TOKEN` forwarding in
`docker-compose.yml` / `.env.example` with a commented `[service.company_connection]` example
in `deploy/service.toml`, and the VPS operations/recovery runbook. The CI test image
includes the Dockerfile, Docker ignore file and Compose configuration for the deployment tests.
See `service_build_plan.md` and `WASEL/docs/service.md`.

**Message bursts (MB1, 2026-11-16), offline.** Optional at the front door. Text is stored
(`topic_pending`) without waiting for a running turn; a burst thread hands each person's
burst to the routing rules as one event once its wait ends. Tasks may take the messages
separately (`receive_many`), skip a stale reply, or stop before an irreversible action
(`NewerMessage`, `TaskReply.superseded`), leaving the burst held. Real-model reading of
multi-message order turns is not yet checked. See `message_bursts_discussion.md`.

**Connected offline checkpoint (CP1, 2026-11-16).** Existing front-door/background composition
and history viewer passed two fixed synthetic paths across eight fresh processes. No product
architecture changed. Evidence and limits:
`../archive/2026-11-17-retired-test-tools/acceptance-checkpoint/checkpoint_2026-11-16.md` (retired with CP1, 2026-11-17).

**Geography (Stage 1).** `wasel_core.geography.tool_loop.ToolLoopResolver`: company-area
search tool, Lebanon-only Google Places tool, finish accepted only on a searched area.
Nonblocking: unresolved geography never stops an order. Geography precision and specificity
changes are recorded at `d1e2fe2`; Google remains enabled by default. The existing-key
regression comparison and its limits are in [the geography review](geography_acceptance_2026-11-14.md).

**Pickup (Stage 3), synthetic.** Company pickup port, branch routing, merchant pickup
confirmation conversation (live-checked) and a playground button.

**Conversation routing (CR-1), synthetic.** `conversation/front_door.py` is one entry for every
incoming message, by code rules: the continue-or-save question, menu choices, replies and taps
to their topic, the active order or pickup, open coordination cases (through
`coordination/entry.py`), else a fixed menu reply. A per-person topic memory
(`memory/topics.py`, schema 13) keeps the current topic for restarts; messages carry topic
labels. A merchant outbox (`conversation/outbox.py`, schema 14) holds coordination messages to a
merchant busy in an order or pickup behind one notice and releases them as one numbered message,
restarting that merchant's timers (CR-2). Saved orders keep their task data as drafts with the
CR7 timings run by `FrontDoor.run_due()` (CR-3, schema 15). The workspace playground connects
real intake and pickup through this front door (CR-4a, live-checked). Order drafts save and restore
real conversation state (CR-4b step 1); `wasel_runtime/intake_turn.py` now owns the model/tool
loop and per-call usage records (step 2), with an unlimited application reservation ledger
supplied by playground startup. One post-move intake-only replay passed (CR13).
`wasel_runtime/order_task.py` now checkpoints active orders (`topic_order_state`, schema 16)
and restores real drafts; `wasel_runtime/front_door.py` orders turns per person across a bounded
worker pool (`max 8` workers) and runs a stoppable CR7/burst timer. The playground uses both. CR14 live-checked process restart/confirmation,
draft reopen and automatic reminder/deletion (9 calls, USD 0.004708780). The resulting
deadline-date correction is verified offline. CR15 moves a fresh ready summary's confirmation
request into code and explicitly hides internal routing status in other reply instructions;
ordinary questions/address clarification stay generated. The owner kept CR15 verification
offline; broader model reply behavior is not live-verified. Hosts still supply trusted accounts and integrations. See `conversation_routing_discussion.md`.

**Coordination (Stage 4), synthetic, live-checked — parked under M135 (see `coordination_parked_2026-11-15.md`).**
- *Entry:* simulated rejected cancellations, Delayed events and per-branch late/no-action
  clocks record triggers atomically into one open case per order (`coordination/agent.py`,
  `clocks.py`). A rejection makes the cancellation card permanent for the case.
- *Investigator:* `coordination/investigation/` — one decide loop per wake with a cancellation
  or delay rules card, a cause-based playbook, role limits (`roles.json`), a question ledger
  and cited notes. Separate calls write messages, translate, read the details check, read the
  manager's decision and follow-through, and write the report.
- *People:* merchant, people who held the parcel, current-branch staff (facts only; on a
  rejected cancellation asked last and only for a named custody fact, M94–M96) and the Branch
  Manager. One thread per person; replies saved as attributed claims; reply routing across
  open cases holds ambiguous replies.
- *Code-enforced guards:* one open question per person, attributed quotes, the manager's own
  words to decide, a newer company step or the manager to close, fixed reminders and silence
  deadlines, cancellation cases always report (in the points design an agreed plan goes in the
  report for the manager's yes or no, M190), quiet watching only on delay cases. On a rejected
  cancellation with the parcel at the branch, the last driver must be asked to call the customer
  for a time; the merchant may be asked beside or before that call (M193 as revised, an
  instruction, not a code guard). Its report never suggests a return or keeping the cancel
  request (M195). The short manager report
  adds "What WASEL tried": calls WASEL asked for and questions left unanswered (M194), written as
  WASEL's requests (M207); its suggestion never names someone who said they do not know (M210). When the driver says he has not called yet, the call gets one wait
  and then a report, and the merchant is asked at the latest then (M197, M209; instructions).
- *Outputs:* a fixed-section manager report (labels follow current custody, M102), bounded
  manager tasks, decision telling, and closure with a trace. In a decided delay case, a driver
  who confirmed the plan can give a replacement time before the company check. A report citing
  that reply opens a new decision. Approval retires the previous check in the same transaction.
Evidence and limits: see the coordination entries in `team_handoff.md` and the run records.

## Historical baseline before completion — application `20f7245`

This document describes a proposed architecture. Stage 0 implements `CanonicalOrderDraft`, `GeoResolution`, `OrderCaseFile`, their supporting records/enums, the account-context records plus `AccountContextPort`, company-validation records plus `CompanyOrderValidationPort`, company-creation records plus `CompanyOrderCreationPort`, company-lookup records plus `CompanyOrderLookupPort`, and geographic operation inputs/checks plus `GeographicResolutionPort`, geographic evidence records plus `GeographicEvidenceProviderPort`, complete-case storage records/results plus `OrderCaseStoragePort`, package configuration, and focused tests in `WASEL/`. Other components below remain proposals. The stack, component boundaries, agent count, and integrations remain open to revision as we implement small increments together.

Company-specific API contracts, status mappings, and the 72-hour policy below are planning inputs to validate before implementation, not verified production behavior. Planning and coding-agent instructions live in the parent workspace, outside the application repository.

Version control — 2026-10-26: `WASEL/` has its first verified application commit, `51a9afb`, pushed to the private `haf330/WASEL` GitHub repository. `main` tracks `origin/main`. The authoritative root instructions/planning/reference files now have their own fresh private `haf330/WASEL-workspace` repository. It excludes the independent `WASEL/` checkout, with no submodule/subtree. Legacy parent Git metadata, local diffs and duplicate transfer exports are preserved in excluded `archive/local-only/2026-10-26-workspace-setup/`; legacy history is not published to the new workspace remote. Application ignore rules exclude local secrets, credentials, runtime data, environments, generated artifacts and workspace/session material while retaining legitimate product source, tests, runtime prompts, configuration examples and lockfiles. Repository setup changed no runtime behavior or tracked feature count (then 8 of 44). The subsequent geographic-operation contract below brought the count to 9 of 45; the subsequent evidence contract brought the count to 10 of 46. The completed storage contract below made the then-current count 11 of 47.

Shared process — 2026-10-26: root `AGENTS.md` requires inspecting code/accepted decisions, separating facts/proposals/external unknowns, challenging material assumptions, settling meaningful yes/no choices before new product code, and then implementing only the authorized increment. Existing approvals and routine details do not require repeated permission. `latest/team_workflow.md` defines safe two-repository synchronization, published task ownership and paired handoffs; `latest/team_handoff.md` records the exact application baseline and active work. Both agents must reread changed decisions after updating. These are shared instructions and traceability, not access controls, protected branches, automatic background synchronization or proof of another agent's compliance. No teammate application permission or product authorization model is changed.

Real LLM calls are expected in development testing of LLM-powered behavior. Domain models define data and validation; workflows perform LLM calls. The incomplete-order retention is decided in `questions_for_talabetak.md` (T001, 2026-12-03); enforcing it waits for real data.

## Implemented order contract

Connection-map reference — 2026-10-26: `system-map/wasel-system-map.html` is an interactive learning map of application commit `51a9afb`; `system-map/preview.html` is its rendered standalone view and `system-map/reference.md` contains the complete text inventory and per-module Mermaid diagrams. The source-backed map covers all 15 production Python files, 18 records, four ports, 12 enums, four private base classes, 111 fields, 46 enum values, 58 functions/methods/inline factories, and 17 module-level values. It distinguishes stored-type relationships, local calls, interface declarations, accepted future flows and unverified integrations. It adds no product behavior or architecture decision. Regenerate it with `system-map/generate.py` and review the curated guide after source changes; it is not a live monitor.

`src/wasel_core/domain/models.py` implements a complete pre-confirmation intake snapshot. Required fields are merchant/creator identity, entry mode, source channel, customer name/primary phone, original address, and nonnegative order price. Optional data includes alternative phone, clarified address, HTTP(S) map link, parcel description/weight/fragile flag, preferred date/time window, and source references. Parcel count defaults to one. Internal draft UUID and UTC timestamps are generated locally.

Snapshots are immutable and reject extra fields. Financial values preserve exact decimal precision; fractional inputs must use decimal strings or Decimal rather than binary floats. Phone validation uses portable numbering metadata and stores E.164 internally. Known `phone_region` and `default_currency` arrive through validation context, without company-specific core defaults. Adapters will convert to local/company output formats. The workflow must authenticate context and resolve unknown country/currency before construction. Zero price can omit currency; positive price requires a resolved USD/LBP value.

No official company order number is generated by model construction. Confirmation and company-submission workflows, persistence, audit history, address reasoning, routing assignment, batches, and external calls remain unimplemented. The case contract below records supplied confirmation/submission facts without executing those workflows. The geographic result contract below is implemented; it does not perform resolution. Source references are pointers on the order; separate synthetic operation memory can now retain exact messages. Real conversation collection remains a later workflow. This complete snapshot does not decide incomplete-record retention under T001.

## Order intake terminology and paths

- **Order draft:** WASEL's internal representation of one order being prepared. This names application data, not a prototype. Incomplete records are kept in WASEL for 30 days after the last message (T001, decided 2026-12-03).
- **Order batch:** A group of order drafts handled through an explicit batch intake path. It is distinct from a pickup collection batch. Each member draft has its own unique WASEL identifier. No batch business record or batch ID is persisted. Intake handles at most 10 orders for one merchant, supports multi-message and spreadsheet/CSV input, and allows collective or selected confirmation, per-order correction/removal, partial success, and retry of unresolved failures after reconciliation. Conversation/workflow state retains the order references needed to resume intake.
- **Single intake:** Prepare and validate one order, then follow the agreed confirmation and submission policy.
- **Batch intake:** Identify multiple orders, track each member separately, and apply the same per-order validation through a batch workflow. Do not treat several recipients as one order.

For warehouse entry, use the company's interface and field names, then map input to the same internal model used for WhatsApp. Apply that deployment's company policy. Staff do not need to interact with WASEL's internal schema. Merchants are identified from authenticated context; the agent does not ask them to identify themselves. Staff act under their own credentials. Data-entry staff confirm staff-entered orders under their own credentials. Only the owning merchant confirms merchant-entered orders. Verify role enforcement against the company API under T005.

Confirmed: distinguish information prepared in WASEL before submission from the official company order returned after submission. This does not commit us to separate tables or require the company to support draft records. Retention was decided on 2026-12-03 (T001): incomplete orders stay in WASEL until complete, and are deleted 30 days after the last message.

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
