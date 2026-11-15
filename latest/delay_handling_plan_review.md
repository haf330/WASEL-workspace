# Delay handling planning review — 2026-11-14

Planning only. No application changes or paid calls. Read this with
[the takeover plan](delay_handling_session_prompt.md) and the binding
[Stage 4 ledger](stage4_coordination_discussion.md), through M71.
Intention/reservation: `f8ebc69`. Starting workspace `29bccbb`; application
`0b111be`. Both main branches were pulled successfully before planning.

## Intended behavior and boundaries

The same investigator will receive rejected cancellations, Delayed steps and the
two per-branch clock triggers. Every Delay acts immediately. Clock expiry during
21:00–08:00 Beirut time is deferred to 08:00. Late age uses first registration and
the delivery branch; inactivity uses the latest step and current branch. Missing
late-clock inputs skip that clock with a diagnostic (M44).

One open case per merchant/order records new triggers and wakes again (M41).
Delay and clock investigations start with the holder's account. Branch and virtual
holders use staff from settings, then the manager as fallback (M69–M70).
The merchant joins only when needed. Claims keep their source. WASEL never contacts
customers or changes company records. A delay report is limited to M68's four
conditions. An agreed next step without an order change remains open and quiet
until a company change, a fresh trigger or a reply requires work (M71, M13).

Company reads and messaging remain simulated. Real event delivery, staff contacts,
status meanings and clock inputs remain unverified under T009. Geography,
`WASEL/data/`, private company sources and the root workbook are excluded.

## Code facts checked at application 0b111be

- `CompanyCoordinationPort` exposes history, details and cancellation rejections;
  no delay stream or active-order sweep exists.
- `SimulatedCoordination.add_step` already stores Delayed status, reason, detail,
  holder, branch and time. Adding the delay event read must reuse these step facts.
- `CaseCoordinator.poll_rejections` makes the merchant a participant and saves
  their rejection as the opening claim. Delay openings cannot reuse that assumption.
- `SQLiteCoordinationStore.open_case` deduplicates by merchant/trigger reference,
  not by open merchant/order. A recorded trigger is separate from a new case.
- Timeline checks require an approved or changed proposal. M71 needs durable watch
  state independent of proposals, including the agreement and its source.
- Company-step closure currently checks only that a cited step is newer than the
  case opening. A watched agreement also needs evidence after that agreement.
- The case file, message 0, report schema, roles and prompts assume cancellation.
  These changes affect the common investigator and require cancellation regression.
- The 12-point builder captures decide content with scripted models. Its output
  does not by itself prove shared instructions or schemas are equivalent.

## Six choices accepted by the owner

Asked and explicitly accepted on 2026-11-14 as M72–M77 in the Stage 4 ledger.
Draft cause approval and paid-run authorization remain separate.

1. Poll merchant-scoped Delayed events after a sequence; sweep active orders for
   clocks through separate reads. Recommend yes; real push/poll support stays T009.
2. Add branch_staff role and per-branch contacts with reporting-only authority.
   Recommend yes; preserve existing cancellation routing.
3. Close a watched case when a newer step demonstrates the agreed next step.
   Recommend yes; unrelated movement alone does not resolve that agreement.
4. Reuse matching reasons and draft postponed/next-time and no-reason/clock entries.
   Recommend yes to drafting; owner approval of the actual causes precedes live use.
5. Ask the current holder for clock cases, using current-branch staff then manager.
   Recommend yes; flag and record when no authorized contact is reachable.
6. Compare all 12 cancellation decide inputs offline, then separately authorize the
   36-call live regression. Recommend yes; this grants no credential or paid-run use.

## Refinements to D1–D6

These are proposed completion checks, not additional accepted company rules.
Keep the existing increment order and publication/check requirements.

- D1: define the simulator's active-order status set explicitly before the sweep.
  Do not infer completion from Paid alone: the ledger notes it can precede delivery.
  Keep first In Warehouse as a labelled simulator assumption. Preserve missing
  inputs rather than substituting creation time or another branch. Define behavior
  for missing current branch or step time before clock implementation.
- D2: identify each Delay by its recorded event/step. Give each clock expiry a
  durable identity tied to its basis, so polling an already-expired threshold does
  not repeatedly wake or reopen a case. Define what counts as a fresh expiry when
  a step or limit changes before implementation. Record trigger attachment and
  pending wake durably; test interruption at each boundary and replay after restart.
  Test both clocks expiring together, two workers opening the same order, and a
  fresh trigger after closure. A repeated old trigger must not reopen it.
- D2/D3: keep the new paths under scripted checks until D4 supplies trigger-aware
  evidence and prompts. Do not run the cancellation-only investigator live on an
  incomplete delay opening. Re-read the timeline before contact so a later company
  step can supersede the trigger evidence.
- D3: distinguish staff reached for facts from the manager asked for a decision,
  even when manager fallback uses the same contact. Preserve role-based message
  visibility, merchant scope and other-order isolation.
- D4: save the agreed step, exact source quote and agreement-time company sequence.
  No pending silence reminders should survive settlement. Repeated timeline reads
  without movement make no model calls or messages. A step predating the agreement
  cannot establish that it happened; a new delay/clock must survive as a trigger,
  not be flattened into a generic order_changed wake. Verify restart while watching.
- D4: make old cause actions such as “then report” consistent with M68 for delays;
  adding only a prompt introduction will leave conflicting instructions. Preserve
  cancellation policy. Compare saved decide content separately from prompts,
  role/playbook data and schema changes. Review all intended differences explicitly;
  stable saved content cannot prove equivalent model behavior.
- D5: owner approves scenario sheets and actual playbook drafts first. Authorize
  each paid run and private credential loading separately. Start with one play,
  quote every agent message verbatim, record versions/cost/explanation under M53,
  and request wider testing only after reviewing that result. No 15-scenario bench.
- D6: update affected current statements and dashboard evidence after each built
  increment; exception-entry stays incomplete until D1–D4 and authorized D5 pass.
  Record local versus published commits and every remaining verification gap.

Judgment: 8/10. The plan reuses the right core and has checkable increments. Durable
trigger consumption, agreement-relative closure and the boundary between content
regression and prompt regression need the explicit checks above. The current
review does not claim 1,910 tests were rerun or any LLM behavior was verified.
