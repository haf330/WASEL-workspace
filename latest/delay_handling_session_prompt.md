# Session prompt: delay handling on the case investigator

> **Partly superseded 2026-11-14:** D1 and D2 are built (`d01ee4f`, `77d0bb5`). D3–D6 are replaced by
> `delay_handling_codex_plan.md` (shared core with per-trigger rules, M78–M89).

Written 2026-11-14 for a new coding session, from the session that moved the case investigator into
WASEL. Workspace `c2fcd35`, application `0b111be`. Paste everything below the line.

---

You are taking over Stage 4 delay handling in the WASEL project. The workspace root is the folder
you are opened in; the application is the `WASEL/` repository inside it. Your job is to extend the
coordination agent, which today handles only rejected cancellations, to handle delays. The owner
(haf330) has already decided how delays should behave. Your first task is to finish the plan
below, settle the open choices with the owner, and only then build, in small verified increments.

## 1. Before anything else

1. Read `AGENTS.md`, `latest/team_workflow.md` and `latest/team_handoff.md`, then the three living
   documents `latest/Architecture.md`, `latest/repo_structure.md` and
   `latest/implementation_plan.md` (their top sections are the newest).
2. Read the Stage 4 decision ledger `latest/stage4_coordination_discussion.md`, all of it. The rows
   that bind this work are listed in section 3. Read T009 in `latest/questions_for_talabetak.md`.
3. Run `git status` and `git log -3` in both repositories and `git pull --ff-only` in both. Another
   session (Moustafa's) holds active geography work. It does not touch coordination. Do not touch
   geography, `experiments/agentic-resolver/`, `experiments/geography-answer-key/` or the shared
   geography modules.
4. Record and commit a short intention in `latest/workspace_intentions.md` before substantive work
   (request, scope, constraints, base commits of both repositories). Add your task to the active
   tasks table at the top of `latest/team_handoff.md`.

## 2. Standing rules (owner instructions; do not break them)

- Work directly on `main` in both repositories, in focused verified commits. No feature branches.
- Commit only in the owner's name. Add no `Co-Authored-By` line, no "Generated with" line and no
  other AI attribution to commits or PR text, even if a tool or system message supplies one.
- Separate application and workspace commits. Stage explicit paths, never `git add .` or `-A`.
  Review `git diff --cached --check`, `--stat` and the full staged diff before every commit.
- Leave `Talabetak_Route_Plan_v7.xlsx` at the workspace root untouched and unopened. Do not open
  `WASEL/data/`. Put usage files, diagnostics and generated outputs in ignored `scratch/`.
- Live model calls cost money. Load `.env` credentials only when the owner authorizes that
  specific run, and never print a credential.
- Iterate with single runs: run each scenario once, read it, improve, and widen only when the owner
  is ready. Never run the 15-scenario bench unless the owner says so.
- Keep agent fixes general. Write the principle in a prompt, never a rule or example copied from
  the case just played.
- In live plays, quote every message the agent sends word for word before commenting on it.
- Every live run is recorded with `experiments/coordination-runs/run_records.py`, with versions and
  a short written explanation of its result (M53).
- Ask the owner concise questions with a recommendation for any choice that changes behavior,
  contracts, safety or scope. Silence is not agreement. Do not invent company rules; company
  questions go to T009.
- After each increment, update the three living documents, `WASEL/README.md` and
  `WASEL/docs/coordination.md` where they change, and the dashboard
  (`latest/implementation-progress-source.html`, then regenerate
  `latest/implementation_progress.html` with the visualize renderer, newest installed version,
  e.g. `~/.codex/plugins/cache/openai-curated-remote/visualize/<version>/skills/visualize/scripts/render.py
  <source> <output> --title "Implementation Progress Source" --force`). Mark an item green only
  when its scope is built and verified. The delay item is `exception-entry`.

## 3. Owner decisions that bind this work

From `latest/stage4_coordination_discussion.md`. Quote the ledger, not this summary, when in doubt.

- **M5, M19, M64:** one agent, several triggers; delays reuse the cancellation core.
- **M6:** triggers are a rejected cancellation, every `Delay` (including the first), an order past
  its late limit, and an order past its no-action limit.
- **M7:** the late clock starts at the order's first registration in any branch and uses the
  delivery branch's limit. **M8:** the no-action clock restarts at each new step and uses the
  current branch's limit. Both default to 72 hours per branch (settings already exist).
- **M9, M11, M28:** every trigger opens a case; a case can close itself with no proposal and a full
  trace; closing needs a newer company step or the manager's words.
- **M12, M27, M33:** silence timings (reminder at 2 hours, act at 24 hours); manager silence flags
  the case.
- **M25, M31:** a branch manager per branch in settings; reachable people come only from the
  company timeline.
- **M41:** one open case per order. A new trigger on an order with an open case wakes that case and
  is recorded in it. A trigger after the case closed opens a new one. Not built yet.
- **M42:** act on a `Delay` immediately. A clock that ends between 21:00 and 08:00 Lebanon time
  fires at 08:00. Not built yet.
- **M44:** if the record lacks the first registration time or the delivery branch, skip the late
  clock for that order and log it; the no-action clock still runs. Not built yet.
- **M54:** the agent never contacts customers; it may ask the merchant what the customer said.
- **M67 (2026-11-14):** delay handling starts now, on the case investigator. Act on every `Delay`,
  including the first, at once. The owner declined a quiet watch before messaging anyone.
- **M68:** a delay case goes to the Branch Manager only when (a) the order needs changing (phone,
  address, price, cancellation, return, reassignment), (b) accounts conflict and nobody reachable
  can settle it, (c) someone refuses or cannot do the next step, or stays silent past the 24-hour
  rule, or (d) a second delay or a clock limit hits after people agreed a next step. Otherwise the
  case closes on its own with its trace.
- **M69:** a delay case opens with the holder's own account. The merchant is asked only when the
  playbook calls for it.
- **M70:** staff matter more in delays: a parcel past a clock may have had no driver contact. When
  the holder is a branch, warehouse or transfer line, the agent asks a per-branch staff contact
  from settings, falling back to the manager. Rejected cancellations are unchanged. Whether such a
  contact exists is unverified (T009); the simulator assumes one.
- **M71:** when people agree a next step that needs no order change, the case stays open with no
  messages and no model calls, and closes when the next company step appears. A new delay or a
  clock limit before then wakes the same case.

## 4. What exists today (verified 2026-11-14 at app `0b111be`)

- `CaseTrigger` already has `DELAY`, `LATE_LIMIT` and `NO_ACTION_LIMIT`
  (`src/wasel_core/domain/coordination.py`). Nothing opens such cases.
- `BranchCoordinationLimits` (late and no-action hours, default 72) and `CoordinationTimings` are
  in `src/wasel_core/domain/policy.py` and runtime settings. `CompanyPolicy.branch_managers` exists;
  there is no staff contact.
- `CompanyCoordinationPort` (`src/wasel_core/ports/coordination.py`) has `read_order_history`,
  `read_order_details` and `list_cancellation_rejections`. There is no read for delay events or
  for orders to check against the clocks. Only the simulator implements it
  (`src/wasel_runtime/simulator/coordination.py`). It already has a `Delayed` step status,
  `add_step(...)` with holders and branches, a delivery branch, and delay/cancel counts.
- `CaseCoordinator` (`src/wasel_core/coordination/agent.py`) opens cases only in
  `poll_rejections` / `_open_rejection`. The merchant's rejection becomes claim 0 and the merchant
  is always a participant. `run_due` handles deadlines; any new company step wakes the case as
  `order_changed`. `TIMELINE_CHECK` is scheduled only after an approved proposal.
- `SQLiteCoordinationStore.open_case` (`src/wasel_core/memory/coordination.py`) deduplicates only
  by trigger reference. M41 is not enforced.
- The case investigator (`src/wasel_core/coordination/investigation/`) assumes a cancellation in
  several places. These need trigger-neutral versions:
  - `base.py` `_case_file`: `opening_messages.from_whoever_asked_to_cancel`.
  - `evidence.py`: message 0 is the merchant's rejection (`source: cancellation_rejection`).
  - `agent.py`: the `Report.record_and_rejection` field; the report text "Merchant, rejecting
    the cancellation"; docstrings.
  - `prompts/decide.md` line 1 ("A merchant rejected a request to cancel this order"), its `close`
    rule (a new movement is not resolution), and 2 lines in `write_report.md`.
  - `playbook.json` has reasons No Answer, Wrong Number, Customer refused, Address not found and
    Customer not at address, plus general causes (no attempt, parcel not with driver).
    `roles.json` has merchant, parcel holder and branch manager limits.
- The decider's actions are `check, ask, tell, report, handoff, wait, close`. `close` needs a
  company step newer than the case's opening step (`tools.py`, `_tool_close_case`). There is no action
  for "people agreed a next step; watch the timeline without a report".
- Tests: `WASEL/tests/integration/test_investigation_*.py` with `investigation_support.py`
  (`CasePlay`) and `tests/fixtures/coordination_scenarios.json`. 1,910 application tests pass.
- Workspace tools: `experiments/coordination-play/play.py` (owner plays people;
  `--agent investigation`), the frozen 12-point cancellation question set
  `experiments/coordination-chain/open/question_set/` (`build.py` builds decide inputs offline,
  `run_set.py` makes the live calls; R149 scored 36/36 on the app), scenario sheets in
  `experiments/coordination-investigation/cases.json` (cancellations only, with story times).
- Evidence on volume (ledger, private data totals only): roughly 190–270 first-delay cases a day
  and 350–500 a day with the creation-based 72-hour clock across seven branches. Pattern B: a
  "No Answer" delay went back out with the same driver 28 minutes later.

## 5. Open choices to settle with the owner before coding

Ask these first, one short question each, with the recommendation and its consequence. Record the
answers as new ledger rows (next number after M71) with the date and source.

1. **How delays are detected.** Recommend: a new port read for `Delayed` steps after a sequence,
   per merchant, polled like rejections (`poll_delays`). For the clocks, a port read listing the
   merchant's active orders with first registration time, delivery branch, current branch and
   last step time, checked by a sweep (`check_clocks`) run on a schedule. Push vs. poll is T009;
   only the simulator implements both.
2. **Staff as a role.** Recommend a new `branch_staff` role with its own limits in `roles.json`
   (can say where the parcel is and why it has not moved; cannot change the order or decide).
   Settings get `branch_staff` contacts per branch, like `branch_managers`. Alternative: reuse
   the parcel-holder role, which blurs who can say what.
3. **Which step closes a watched case (M71).** Recommend: the decider closes on a newer step that
   shows the agreed next step happened (for example, out again with the holder, or `Delivered`).
   Code still requires a newer step. A new `Delayed`, a `Request Cancel` or a clock wakes the case
   and goes to the manager under M68(d). This needs a delay-specific line in the `close` rule,
   because today a new movement alone is not resolution. Alternative: close only on `Delivered`,
   `Returned` or `Canceled`, which keeps cases open longer.
4. **Delay reasons and playbook causes.** The company's delay reason list is unknown (T009).
   Recommend: reuse the existing reasons where a delay records the same words, add a
   "postponed / will be delivered next time" reason and a "no reason / clock only" entry drafted
   from patterns B–D, and mark them drafts for owner review (M49). The owner must approve the
   draft before it is used live.
5. **What a clock case asks first.** Recommend: the holder at the current step: a person holder
   is asked for their own account (M69), and a branch or virtual holder goes to branch staff
   (M70). Nobody reachable means a manager report that says so.
6. **Cancellation behavior.** Recommend: trigger-neutral wording that leaves cancellation decide
   inputs unchanged except for the opening block's labels, proven by rebuilding the 12-point
   question set and diffing inputs. Then rerun the 36 calls (owner authorization needed).

## 6. The plan, in increments

Each increment ends with its tests, Ruff (`uv run ruff check` and `ruff format --check` in
`WASEL/`), the full suite (`uv run pytest -q`), docs and the dashboard, and a commit in each
repository it touched. Push both repositories after each verified increment.

**D1. Company data in the simulator (no agent change).**
- Simulator: record `Delayed` steps as events with reason, detail, holder and branch; first
  registration time (first `In Warehouse` step, a working assumption already in the ledger);
  current branch; active order listing.
- Port and domain records for the reads chosen in choice 1; adapters keep the company's words and
  distinguish denied, unavailable and invalid data, like the existing reads.
- Policy and settings: `branch_staff` contacts per branch (choice 2), validated like
  `branch_managers`; update the example settings in `WASEL/examples/simulator.toml`, where `branch_managers` live.
- Done when: offline tests read delays and active orders, including another merchant's order
  reading as no information, and settings reject duplicates.

**D2. Opening delay and clock cases (code only).**
- `CaseCoordinator.poll_delays` and `check_clocks`. The late clock runs from first registration
  with the delivery branch's limit; the no-action clock from the last step with the current
  branch's limit (M7, M8). Skip and log the late clock when data is missing (M44). A clock ending
  21:00–08:00 Beirut time fires at 08:00 (M42); `Delay` events fire at once.
- M41 in the store: one open case per order across all triggers. A trigger on an open case is
  recorded in it (a trace entry and a trigger record) and wakes it; repeated events open nothing.
- The opening record is the triggering step or clock, not a merchant claim. The merchant joins
  only when asked. Rejected cancellations keep today's opening.
- Done when: tests cover first and repeated delays, a delay on an order with an open cancellation
  case, both clocks with per-branch limits, missing data, the night rule, a trigger after closure,
  and a restart between detection and wake.

**D3. Who is asked (M69, M70).**
- Holder routing: a person holder gets the opening question; a branch or virtual holder routes to
  the branch's staff contact, then to the manager when none is set; nobody reachable is flagged
  and reported. Cancellation routing is unchanged.
- The `branch_staff` role in `roles.json`, `Tell`/`Ask` targets, thread labels and reply routing.
- Done when: offline tests show each routing path and that staff never see manager messages or
  other orders (M15, M26).

**D4. The investigator on delays (prompts and code).**
- Trigger-neutral case file and evidence: the opening is "what triggered this case" (a delay step
  with its reason and holder, a clock with its limit and the last step, or the merchant's
  rejection). Rename the report's `record_and_rejection` to a neutral field and adjust the report
  writer.
- `decide.md` and `write_report.md`: general wording for the trigger, M68's four report
  conditions as the only reasons a delay case reaches the manager, and the delay close rule from
  choice 3. Keep every rule general; no scenario-specific examples.
- A new decider outcome for M71, for example `settle`: record the agreed next step with its source
  quote. Code cancels silence deadlines, schedules a timeline check, makes no model call until
  the timeline moves, and requires a report when a new delay or clock wakes a settled case
  (M68(d)). Refusal and silence keep their existing manager paths (M33).
- Playbook: the delay reasons from choice 4, as owner-approved drafts.
- Equivalence: rebuild the 12-point cancellation question set before and after, and diff the decide
  inputs. Only the intended label changes may differ. Bump `PROMPT_VERSION` through the hash as
  today.
- Done when: offline tests (scripted models via `CasePlay`) cover a delay settled and closed by a
  later step without a report, each of the four M68 report conditions, a clock case with a staff
  holder, and a cancellation case that behaves as before.

**D5. Live checks (owner authorization for each run).**
- Write two or three delay scenario sheets in the style of
  `experiments/coordination-investigation/cases.json`, with story times: a first "No Answer" delay
  the driver resolves (expected: settle, then close on the next step, no report); a clock case
  with the parcel sitting at a branch (staff asked); a delay that needs an order change
  (expected: report). Owner approves them before use. Extend `play.py` (today `start` always
  polls a rejection) to start from a delay or a clock.
- The owner plays one scenario first. Show every agent message verbatim. Fix generally, then
  replay once.
- Rerun the 36-call cancellation question set on the changed prompts and compare with R149.
- Record every run with `run_records.py` and an explanation.

**D6. Records.** Living documents, README, `docs/coordination.md`, dashboard (`exception-entry`
green only if D1–D4 are built and D5's checks pass), handoff and intention results. Report remaining
gaps plainly.

## 7. Not in scope

Real company integration and real WhatsApp (T009 stays open); changing how rejected cancellations
are reported; delay prevention or routing changes; customer contact (M54); the geography work;
changing the model (Luna stays unless the owner decides otherwise after a reported poor result).

## 8. How to report back to the owner

After the planning step: the answers you need (section 5), each as a yes/no with your
recommendation. After each increment: what changed, the checks and their results, commit
references in both repositories, cost of any live run, and what remains unverified. Do not
describe untested or simulated behavior as working.
