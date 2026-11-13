# Proposed fixes from the restored open baseline — 2026-11-13

Status: all five groups are implemented in the workspace open experiment, through
separately checked increments. [Implementation and limits](open/remaining_plan_implementation_2026-11-13.md):
174 affected offline checks and Ruff pass; six final authorized read-only model checks
retain weak next-question judgment. This is not reliable-behavior acceptance.
Owner previously restored open runtime/prompts/tests
to `72f34e5` and removed speed as a quality objective. R127 ended at the manager report;
there was no manager decision or operational result. Saved plays and audits remain.

Owner requested retaining all five groups as pending work before deciding the
instruction approach. [Published-system research](research_agent_instruction_design_2026-11-13.md)
supports stronger task and judgment guidance alongside the playbook, rather than
more scenario patches. It refines groups 1 and 4. Subsequent owner authorization is
"ok let's start implementing the revised plan then". Evidence/state/effect repairs
remain necessary even with better instructions; authorization is not completion.

## Accepted direction

Speed and a small number of messages are not quality targets. Useful investigation
may take more turns. Avoid unnecessary questions because they do not help the case,
not because the agent must finish quickly. Technical ceilings that stop runaway
calls and silence deadlines remain; removing them is not part of this direction.
Do not negotiate a price, invent company permission or add scenario scripts.

## 1. Give the model one consistent task and readable guidance

Replace conflicting guidance in place rather than adding more rules:

- Remove pressure to finish quickly or reach a report in few messages from active
  instructions. Keep scope distinct from urgency: a possible same-trip remedy can
  still be considered, within the existing narrow action authority.
- Proposed goal wording: "Understand what prevented delivery and what would make a
  next step workable. Take only actions WASEL is already allowed to take. Give the
  Branch Manager the facts, limits and decision needed."
- Reconcile the role file with the core prompt. The manager may know missing facts;
  the driver may relay customer words; the merchant may state the agreement and
  propose handling. WASEL does not propose a concession or treat a proposal as
  authorization to change the order or instruct delivery.
- Repair the playbook's dangling E/F references and preserve useful links between
  a possible explanation and the facts that support or weaken it. Do not turn it
  into a required list. Do not describe a missing visit as proof of no real attempt.

Checkable result: inspect the exact assembled context, not only individual prompt
files. It has no contradictory role statements, undefined condition IDs or speed
target. Mechanical checks do not establish improved model reasoning.

## 2. Keep the evidence accurate through interpretation and memory

- Confirmation concerns the details actually sent, with their version. A quoted
  customer claim is not the sender correcting those details. Later corrections
  must not leave an old confirmation displayed as current.
- Keep raw messages primary and show which interpretations are current, corrected
  or uncertain. Do not present a refused action as completed work. Distinguish
  not asked, waiting, partial, uncertain and unavailable answers where behavior
  depends on that distinction.
- Use stable message identities so late attachment cannot move a source reference
  to another message. Keep which driver/person a claim belongs to.

Checkable result: saved price-attribution, correction and late-reply examples retain
their owner, time and support. Do not build a general fact engine in this increment.

## 3. Make progress and effects match what actually happened

- A failed/uncertain send is not a successfully asked question. Keep at-most-once
  delivery and make its unresolved outcome explicit.
- Make tool freshness consistent: if a result is stale, a required fresh check must
  not silently reuse it and say done. Stop identical internal work consuming a wake.
- Select the intended holder consistently. Keep historical custody distinct from
  the current delivery person. The new gate code is removed by the restoration;
  do not rebuild its incompatible holder restrictions.
- Refused follow-through returns to the manager; it must not be treated as a
  successful reason to close. A new company step is not automatically resolution.

Checkable result: meaningful offline checks exercise failures and actual control
paths. These are mechanical repairs, not evidence that question selection improved.

## 4. Improve the decision step without another compulsory workflow

Replace the existing overlapping thinking/pacing instructions with one compact
requirement: explain what the latest answer changes, what it rules out, and which
remaining fact matters to the next decision. If asking, state the concrete consequence
of the missing answer. If reporting, state why further reachable information would
not change the useful next step, or why a manager decision is needed now.

Do not add mandatory if-A/if-B fields, persistent scenario trees, another broad
reviewer, or code labels that certify understanding. Earlier research shows the
model can fill such fields without improving its choice.

The intended distinction is general: do not fill every report slot by questioning,
but do not use "cannot deliver" as an explanation if its reason changes handling.
Use an already supplied answer; do not force another question. The report writer
should preserve this decision basis and its sources rather than invent a new plan.
Source-backed uncertainty is valid. Feasibility must retain actual time limits;
today and an overlapping time window are not interchangeable.

Checkable result: inspect choices at existing R120/R121/R123/R125/R126 decision
points. Useful behavior is not defined as one exact sentence or a fixed number of
turns. A new model call or scored evaluation still requires owner authorization.

## 5. Repair measurement before claiming success

Read the report's structured result instead of an old heading to classify unknown
cause. Keep runtime/prompt/config identity separate from scenario/test identity.
Judge cause, attribution, question relevance, stopping, authority and human burden
separately. Keep the same saved inputs for comparisons and preserve full failures.

Do not upgrade the model or add a reviewer by assumption. If the cleaned-up system
still makes the same choices, a controlled model comparison becomes useful. Neither
restoration nor offline test counts establish reliable reasoning.

## Recommended order

Start with 1, then 2–3 in separate small increments, then 4–5. Do not apply all 48
audit entries as individual prompt patches. Some entries disappear with the removed
gates; others are manifestations of the same inconsistency. Each increment should
have one clear result and be checked before adding the next.

Nothing in this plan creates new company capabilities or expands WASEL authority.
No live play or bench is authorized. The owner separately approved four read-only
Luna checks of fixed invented case snapshots, then six final checks, and loading `.env` for their credentials.
Those checks return proposals without executing them; they do not prove reliability.
