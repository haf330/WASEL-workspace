# Open design test copy

> **Historical since 2026-11-14.** The open design now lives in the application as the case investigator
> (`WASEL/src/wasel_core/coordination/investigation/`, owner decision). The old application agents this code
> builds on were removed, so this copy and its tests no longer run. It is kept as a record. The question set
> (`open/question_set/`) and the play tool (`experiments/coordination-play/`) now use the application's
> investigator.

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

[Implementation and limits](remaining_plan_implementation_2026-11-13.md)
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


Current baseline: `72f34e5` restored on 2026-11-13, followed by the first owner-approved
[revised-plan increment](instruction_increment_2026-11-13.md): coherent task, role
limits and readable playbook links. Speed is removed as a quality goal. Open uses
its own `roles.json` for decider, writers, manager readers and reminders; split/menu
are unchanged. Existing accounts need not be requested again. Report topics are
not a required interview. Handling proposals are not execution authority.

The later investigation gates remain removed. R127 is closed at the manager report
with no decision or operational result. Saved plays/audits remain. All 161 affected
offline checks and Ruff pass. Four owner-authorized read-only Luna checks (R128)
show remaining weaknesses in question priority and source citation; this is not
reliable-reasoning acceptance. No new live play/bench. Evidence, progress, decision
guidance and measurement [increments](../fix_proposal_after_audit_2026-11-13.md) are
authorized but remain to implement separately. Application code is unchanged.

Built on 2026-11-12 at the owner's request, then revised the same day with the joint plan worked out with GPT-6 Astra
([research and plan](../research_playbook_limits_2026-11-12.md)). Not product code: the application is unchanged. It sits
next to the split and the menu copy and imports both.

## How it works

1. Code sends each person the order details to confirm with the first message to them, and keeps every message, with
   its number and who sent it.
2. The decider (one Luna call per step) sees the case, every message word for word, the playbook for the recorded
   reason (what is often worth finding out, possible causes, what a delivery on this trip needs), its own notes and the
   questions asked. It writes `notes` (its case record, each note citing message numbers), a `ledger` reading of the
   questions that got replies, `thinking`, then one action: check a tool, ask, tell, report, hand off, wait or close.
3. A question goes out exactly as the decider wrote it. Code adds the order number and fixed parts (the details to
   confirm, a fixed bilingual line asking to confirm them); a translate call only translates, when the person's language
   is not known yet.
4. The report writer fills fixed parts, each with content or "Unknown": the record and rejection, the driver's account,
   the customer's account and who passed it on, why it failed, this trip, requests made and their results, limits for
   the next step, and what the manager needs to decide. Code adds what each person said, word for word.

## After R124 (owner approved, 2026-11-13)

R124 is closed before a manager report was sent: both report wakes failed with
`unsupported_provider_request`. The decider accepted an uncertain warehouse location
without repeating the question and left the call disagreement open. Possession still
came from the owner driver; this is not a pass or an operational result.

The owner defers parcel-specific work. Two approved lines are kept separately in the
existing decider prompt: read actions as a sequence, and distinguish calling to deliver
from reaching the address. The latter replaces the previous driver no-assumption sentence.
Failed contact can explain no visit; a visit question still needs a consequence for the
explanation or next step. This does not impose a call-before-visit company rule.
Offline checks only; no new live play or bench. Live improvement remains unverified.

## After R123 (owner approved, 2026-11-12)

R123 stopped at the Branch Manager report, with no manager decision or operational resolution. It reported no parcel
with the driver, but that fact came from the owner's explanation rather than a direct possession question. The driver
was unsure of the parcel's location. A repeated location question and duplicate order-details checks were observed.
One failed report wake retried within the same play. No code or prompt changed during the play.

Existing prompt lines now say to check assumptions behind the next step when accounts do not explain the failure,
use uncertain answers without asking the same point again, and ask only when answers could change the explanation or
next step. Accounts about different events or times need not conflict; unresolved differences can go to the manager.
The existing correction rule stays. These are general judgment instructions, not code checks of a question's value.
No parcel-specific question or new mandatory checklist was added. This revises the earlier decision to defer assumption
guidance after R122. The prompt changes have not been checked live; no further play or bench was run.

Code reuses a successful `check` result saved in the case trace, including across wakes. A nonblank `refresh_reason`
allows a fresh read, for example after staff report a change. The decider judges whether the reason is useful; code
only requires it to be stated. Refused checks can be retried; they do not replace successful results in `tool_results`.
Reuse and refresh are traced. All 147 affected offline checks and Ruff pass. This does not cache the application's automatic reads at the start of a wake.

## Owner decisions in it (2026-11-12; test rules, not Talabetak facts, T009 open)

- Before the manager decides, the only request allowed is calling a corrected number after something changed.
- One open question per person; the other person may still be asked when the question does not depend on the reply.
- A clear customer account passed on by the driver is enough, unless something important is missing.
- After one useful clarification, an important open point goes to the manager, unless new information makes another
  question worth it.
- A fact nobody else can give is named in the report for the Branch Manager.
- No live tests unless the owner runs or asks for them.

## What code enforces, and why

| Limit | Why |
|---|---|
| The right people and case; the case stages; a real manager message before a decision | Who may be contacted and when is not the model's call (split, application) |
| The question is sent as written | A rewording changed a question's meaning in R114 |
| One open question per person | Limits what one person is asked at once, without stopping questions to the other |
| Notes cite existing message numbers; code adds who sent each | Keeps the record tied to real messages and the right person. It does not check the meaning |
| The report fills every part, or says "Unknown" | No part is silently left out. Whether a part is right is still judgment |
| Three refused actions in a row stop the wake and flag the case for staff | No endless loop; no question chosen for the agent |
| Successful tool checks are reused unless a refresh reason is stated | Stops duplicate reads without blocking a justified refresh |
| No duplicate sends; a report waits while someone owes a reply, unless their silence deadline passed | Split and application |

Model judgments (what a reply means, whether a question is answered, whether two time windows fit, the cause) stay
judgments: they are shown as the decider's, never as code-checked facts.

```bash
uv run --project WASEL python experiments/coordination-play/play.py start no-answer-bad-hour --agent open --change "Why."
```

```bash
uv run --project WASEL pytest experiments/coordination-chain/open/test_open.py -q
```
