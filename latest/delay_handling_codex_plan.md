# Revised delay plan for Codex: shared core with per-trigger rules

Written 2026-11-14 with the owner. It replaces D3–D6 in `delay_handling_session_prompt.md` and
refines `delay_handling_plan_review.md`. The binding decisions are M78–M89 in
`stage4_coordination_discussion.md` (with M67–M77 still in force). Read those rows first. Paste
everything below the line to Codex.

---

The owner reviewed how delay handling would affect rejected cancellations and changed the design.
Please read `latest/stage4_coordination_discussion.md` rows M67–M89, then follow this plan. Your
standing rules from `AGENTS.md` and the earlier session prompt are unchanged:
- main only, focused commits, commits in the owner's name with no AI attribution;
- intentions recorded before work, and docs and the dashboard updated after each increment;
- no paid calls without the owner's go-ahead for that run, single runs only, and no bench;
- every agent message quoted verbatim in plays, and fixes kept general.

## What stays

**Do not revert D1 or D2** (`d01ee4f`, `77d0bb5`), as M78 decides. The simulator reads, the
trigger intake, one case per order, the clocks, the night rule, the missing-data rule and their
tests all stay. The existing `branch_staff` setting stays and gains a wider use (M86).

## The design in one paragraph

There is one agent. It has a **shared core**: the case records, triggers, clocks, tools,
messaging, reminders, manager decisions, follow-through, the investigation rules and the report
writer. On top of the core sit **two short rules cards**: a cancellation card and a delay card.
Clock cases use the delay card. Code picks the card from the case's triggers and gives the model
only that card; the model never sees the other. Once a rejected cancellation is in a case, the
cancellation card applies from then on (M80). **Code enforces** whether the manager hears about a
case (M82); the model keeps the judgment calls.

## Increments

### D2a. Unpause a rejection that joins a delay case (small fix, now)

Today `_can_wake` keeps any case holding a delay or clock trigger asleep until D4. If a delay case
is open and the merchant then rejects a cancellation, that rejection stays paused too. Fix it:
- A case that holds a rejection wakes and runs as a cancellation case now.
- Until D4, the agent sees the delay records only as ordinary company steps in the order timeline.
  It does not see delay trigger records or a delay card.
- Pure delay and clock cases stay asleep until D4.

Done when tests cover three cases:
- a rejection joining an open delay case wakes and asks as today's cancellation would;
- a delay joining an open cancellation case does not change it;
- a pure delay case still waits.

### D3. Who is asked, for both triggers (M69, M76, M86)

- **Holder routing.** A person holder is asked directly. A branch or virtual holder is asked
  through the current branch's `branch_staff` contact, falling back to the Branch Manager. When
  nobody is reachable, flag the case and record the gap. This applies to **both** triggers.
  Update the docstring "Staff mapping only; delay routing owns the manager fallback" and the
  `examples/simulator.toml` comment that says "in delay cases".
- **The `branch_staff` role.** Add it to `roles.json`: staff report location, actions and limits,
  and cannot decide or change orders. Also add it to the `Ask`/`Tell` targets, thread labels,
  reply routing and the privacy rules (M15, M26). Staff never see manager messages or other orders.
- **The manager still receives every cancellation report.** Staff give facts only.
- **Keep cancellation inputs unchanged where no staff are involved (M83).** Show staff role limits
  only when staff take part in the case, so a driver-holder case looks exactly as it does today.

Done when tests cover:
- each routing path (person, branch with staff, branch without staff, nobody reachable) for a
  delay case and for a cancellation case;
- staff isolation;
- the 12 cancellation question-set inputs, unchanged after rebuilding (see "Proving
  cancellations are unchanged" below).

### D4. Cards, delay behavior and the report (M79–M85, M89)

**Prompt cards.**
- Split the trigger-specific lines out of `decide.md` and `write_report.md` into a cancellation
  card and a delay card. The cancellation card holds today's exact wording in today's positions.
  Code fills marked slots in the shared core from the case's card.
  - **The bar (M83):** for a cancellation case, the assembled prompt is byte-identical to today's
    `decide.md` and `write_report.md`.
  - Known cancellation-specific spots: `decide.md` line 1 (the framing), the `close` rule and the
    report-stage lines, plus 2 lines in `write_report.md`. Check the whole text for others.
- Keep `PROMPT_VERSION` meaningful: hash the core and both cards, and record which card a run
  used.
- Trigger-neutral prompts stay as they are (M89): `write_message`, `translate`,
  `read_confirmation`, `read_decision` and `read_follow_through`.

**Case file and evidence.**
- For delay and clock cases, the opening block is "what triggered this case": the delay step
  with its reason, detail and holder, or the clock with its limit and last step.
- Cancellation cases keep today's opening block (`from_whoever_asked_to_cancel`, message 0 as the
  rejection) unchanged.

**The quiet wait for delays (M71, M74).**
- Add a decider outcome for "people agreed a next step that needs no order change". Save the
  agreed step, the exact source quote and the company step sequence at agreement time.
- Code then:
  - cancels silence deadlines;
  - schedules timeline checks with no model calls;
  - wakes the case when the timeline moves.
- The decider closes only on a newer step that shows the agreed step happened. Unrelated movement
  keeps the case open.

**Code-enforced reporting (M82).**
- A cancellation case cannot use the quiet wait. It reports, or closes only under M28.
- Only delay cases may wait quietly.
- A waiting delay case woken by a new delay or a clock must report.
- The delay card lists M68's four report situations, marked in comments and docs as a starting
  list (M85).

**The report (M84).**
- Use one shared base with trigger-specific fields: the record and the rejection for
  cancellations; the delay and what was agreed for delays.
- The cancellation report schema sent to the model stays exactly as today.

**Playbook.**
- Cancellation playbook entries stay as they are.
- Delay drafts (M75) go in a separate delay section and are shown only with the delay card. They
  need owner approval before any live use.
- List which existing cancellation reasons a delay entry would also match. Pattern D's
  "Numerous Postpone" cancel request is the known example.

**Turn on delays.** Set `supports_delay_triggers` only when all of D4 passes.

**D4 is done when:**
- Scripted tests cover:
  - a delay that waits quietly and closes on the matching step, with no report;
  - unrelated movement keeping the case open;
  - each of M68's four report situations;
  - a clock case with a staff holder;
  - a mixed case switching to the cancellation card and reporting;
  - a cancellation trying the quiet wait and being refused.
- The cancellation equivalence below passes.

### D5. Live checks (each run needs the owner's go-ahead)

1. The owner approves two or three delay scenario sheets and the delay playbook draft:
   - a first "No Answer" delay that the driver resolves;
   - a clock case with the parcel at a branch;
   - a delay that needs an order change.

   Add **one cancellation scenario with a branch holder** for M86. Extend `play.py` to start
   from a delay, a clock or a rejection.
2. The owner plays one delay scenario first; then fix generally and replay once.
3. Play the branch-holder cancellation scenario once.
4. Rerun the 36-call cancellation question set and compare with R149 (M83).
5. After the plays, draft a small delay question set with labels for the owner to approve (M87).
   Run it only on the go-ahead.
6. Record every run with `run_records.py` and a written explanation.

### D6. Records

- Update the living documents, the README, `docs/coordination.md`, the handoff and the
  intentions.
- Update the dashboard: `exception-entry` turns green only when D2a–D4 are built and D5's checks
  pass.
- Report remaining gaps plainly.

## Proving cancellations are unchanged (applies to D2a, D3 and D4)

- Before D2a, rebuild the 12-point question set (`experiments/coordination-chain/open/question_set/build.py`
  into ignored `scratch/`) and save it as the baseline.
- After each increment, rebuild and compare every decide input with IDs and timestamps masked:
  the prompt text, case file and schemas.
- The expected result is identical. Any difference is listed with its cause, and the owner
  approves it before you go on.
- Do the same for `write_report` where a scripted test can reach it.

## Not in scope

- Changing the four report situations (revisit after the plays, M85).
- Splitting into two agents (M88).
- Real company integration or WhatsApp (T009).
- Customer contact (M54).
- Geography.
- Model changes.

## Report back

After each increment, report:
- what changed;
- the checks and the equivalence result;
- commit references in both repositories;
- the cost of any live run;
- what is unverified.

Ask the owner before any choice this plan and M67–M89 do not settle.
