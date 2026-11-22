# Coordination agent playbook fixes — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all ten"): P1–P10 as recommended. Recorded as M159 in
`stage4_coordination_discussion.md`.

**Built offline, 2026-11-22** (app `dfbf904`; 8 new structure checks in
`tests/unit/test_playbook_structure.py`; 2,778 pass, 1 unrelated fail, see the handoff). The
"notes" prompts are unchanged; both designs read the fixed playbook. Departures:
- Besides the address tests, Wrong Number's call test is renamed `K3` to `K4`: it asked a
  different question from No Answer's `K3`, and an id now means one question.
- `when_established` holds the action only; each playbook's `then` adds its next step (report
  for a cancellation, the delay report or watch rules for a delay). The delay-only causes follow
  the same form, so the postponed cause's old "report if … watch only …" text now comes from the
  delay `then`.
- The delay view's first step becomes the test `E0` (the current holder's own account, from the
  driver or branch staff), like the cancellation view.
- The "Pattern D …" note is dropped from the delay file's matching reasons list.

Owner, 2026-11-22, after the playbook and causes review (6 out of 10): "Yes, plan it". This
follows the memory (M156), tools (M157) and instructions (M158) work, built offline behind
`coordination_memory = "points"`.

## Why

The files: `investigation/playbook.json` (cancellations: a general part and 5 recorded reasons,
17 causes), `delay_playbook.json` (2 delay-only causes), `roles.json` (what each role can and
cannot be asked) and, since M158, `playbook_advice.json` (points design only). Code shows the
playbook for the recorded reason in every decision, in both designs, and the points design turns
its tests into case points.

What the review found (checked in code, app `970c2d9`):

| Fault | Effect |
| --- | --- |
| The "Address not found" tests are `A1`–`A3`, the same ids as the core points `A1`–`A3` | In the points design the core points win: the three address tests are never shown, and a question about the address part would be filed under "the holder's own account" |
| The 2 delay-only causes have tests with no id; one names `current_holder`, not a role | They never become points |
| The delay playbook is made by rewriting cancellation text ("then report" becomes "then apply the delay report/quiet-wait rules") | Fragile; it also drops the order-details and earlier-cases checks and the customer-side test from delay cases |
| "he/his/him" 34 times | Against the owner's rule never to assume gender; the decider reads this text when writing questions |
| `when_established` on 4 of 17 causes | The decider is told what follows a cause for some causes only |
| Status lines out of date: "Open experiment only" (playbook, roles); "requires owner approval before live use" (delay, which ran in plays R150–R158) | The files misstate their own standing |
| No check of ids, required fields or roles | The two faults above went unnoticed |
| Reason advice in two files (playbook and the M158 advice file) | Two places to keep in step |

Not a fault, but a gap: a test story plays a cancellation with the reason "Numerous Postpone",
which only the delay playbook knows. The company's real reasons and their meanings are already
an open question for Talabetak (T009, `questions_for_talabetak.md`).

What stays: the causes, their tests and `only_when` conditions, the role limits' content, and
"help, not a script" with draft status (T009).

## Choices

**P1 — Scope.** *Recommended:* fix the one shared playbook for both designs. The wording, ids
and status faults are faults in the design in use today too. This changes what the "notes"
decider sees (its prompts stay frozen; the playbook is case data), so its version changes.
*Alternative:* keep a frozen copy for "notes" and fix only the points design's copy (no change in
use, two playbooks to keep).

**P2 — Unique test ids.** *Recommended:* rename the address tests (`A1`–`A3` to `L1`–`L3`), keep
every other id, and reserve the core point ids (`A1`–`A6`) for core points. A check enforces it.

**P3 — Delay causes as data.** *Recommended:* the delay view is built from the same parts as the
cancellation view (first, checks, customer side, causes, after the cause), with the delay-only
causes added as data. The delay wording for what follows a cause lives in the data, not in a
text replacement. Delay-only tests get ids (`D1`, `D2`), and `current_holder` becomes the real
roles (`parcel_holder`, `branch_staff`).

**P4 — Neutral wording.** *Recommended:* "they/their" throughout the playbook and role limits,
with the meaning unchanged.

**P5 — What follows each cause.** *Recommended:* every cause gets `when_established`. Where an
accepted decision already says what follows (for example, a wrong number on the record is an
order change for the manager), it says so. Otherwise it says "report it to the Branch Manager",
as the general rule already does. No new remedy is invented; each new line is listed in the build
for the owner to see.

**P6 — One home for reason advice.** *Recommended:* the M158 advice moves into `playbook.json`
as an `advice` list on its reason, shown in both designs (with P1). `playbook_advice.json` goes.
*Alternative:* keep advice for the points design only (with P1's alternative).

**P7 — Status lines.** *Recommended:* each file says what it is: draft investigation aids and
test boundaries, not company rules (T009), used by the coordination agent. For the delay file:
used in the simulated plays R150–R158 on the owner's go-ahead, still a draft for the company.
This records your approval for simulated use; say if you want it worded differently.

**P8 — A structure check.** *Recommended:* an offline test that every test has an id, a question
and a real role or tool; ids are unique across the playbooks; none uses a core point id; every
cause has `when_established`; and every recorded reason in the test stories either has an entry
or is listed as general-only.

**P9 — No new causes or reasons now.** *Recommended:* add no cause or reason until the company
answers T009. "Numerous Postpone" on a cancellation stays general-only and is listed as a gap
(the question for Talabetak already asks for the reasons and their meanings).

**P10 — How it is introduced.** *Recommended:* one change on `main`, tested offline. The prompt
version and fingerprint change for both designs (P1). The live comparison later then runs both
designs on the fixed playbook. *Alternative:* behind the points setting only (needs P1's
alternative).

## Cost and size

**Building:** free (offline tests). **Running:** no change in cost. Live checks only on your
go-ahead, with the planned comparison.

## Risks

- **"Notes" behaviour shifts a little** (P1, P5, P6): new `when_established` lines and the advice
  reach the design in use. Mitigation: the lines restate accepted rules only; the comparison runs
  both designs on the same playbook.
- **A renamed id breaks a reference.** The structure check and the existing tests catch it.

## How it is tested

- Offline: the structure check (P8); the points catalogue for every reason shows each playbook
  test once; the delay view keeps the checks and customer-side tests; no gendered words; the
  existing investigator, points, tools and instructions tests keep passing.
- Live, later and only with your go-ahead: with the planned comparison.

## Files a build would reserve (for later)

App: `investigation/playbook.json`, `delay_playbook.json`, `roles.json`, `playbook_advice.json`
(removed), `investigation/agent.py` (`playbook_for`, `delay_playbook_for`, the advice),
`points.py` only if needed, their tests, `docs/coordination.md`, `README.md`. Workspace: a
decision ledger entry, the plan status, the progress dashboard.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| P1 | Scope | One shared playbook, fixed for both designs |
| P2 | Ids | Rename the address tests; core point ids reserved |
| P3 | Delay | Built from the same parts as data; delay tests get ids and real roles |
| P4 | Wording | "They/their" throughout |
| P5 | After a cause | Every cause gets `when_established`, restating accepted rules only |
| P6 | Advice | One home, in `playbook.json` |
| P7 | Status | Accurate status lines; delay recorded as used in simulated plays on your go-ahead |
| P8 | Check | An offline structure test |
| P9 | Coverage | No new causes or reasons until T009 |
| P10 | Introduction | One change on `main`, offline first |
