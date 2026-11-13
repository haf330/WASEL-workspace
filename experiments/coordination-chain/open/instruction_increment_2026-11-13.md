# First revised-plan increment: task, roles and playbook

Owner authorized the research-refined plan on 2026-11-13. Intention `a377a67`
preceded implementation. Workspace base `02a1c0e`; application `22e8229` unchanged.
This implements group 1. Groups 2–5 remain authorized, pending separate increments.

## Intended behavior and boundaries

The open decider receives one task: understand the delivery obstacle and what could
make a permitted next step workable, then give the manager facts, limits and the
decision needed. Speed and few messages are not quality targets. Existing accounts
can satisfy the opening inquiry. Report topics do not require exhaustive questions.
Unknowns retain whether they are unasked, pending, partial, uncertain or unavailable;
the prompt asks for this distinction, but code does not yet enforce it.

`roles.json` is open's single role definition. The manager may know more. Driver
and merchant may relay customer words. The merchant may propose handling. A proposal
does not authorize execution; WASEL does not negotiate or change the order. The only
pre-decision action request remains a corrected-number call after relevant change.
OpenCalls replaces inherited role data at its model-call boundary, including message
writers, manager readers and reminders. The open case view uses the same definition.
Split/menu files and behavior are unchanged; no shared mutable role data is edited.

The playbook preserves item IDs, tool items, alternate sources and cause-to-item
links, so its conditions are readable. It remains draft guidance under T009, not a
new company rule or mandatory sequence. Open excludes broader retry requests and
alternative-delivery suggestions that conflict with its existing authority/stop
rules. A missing address visit alone is no longer presented as no real attempt.

Inputs, action schema, sender, translation, report layout and storage are unchanged.
Existing refusals, deadlines and runaway limits remain. There are no new code gates,
reviewers, model switches or company capabilities. Evidence/progress defects from
the audit remain to repair, including semantic source validity and confirmations.

## Verification and observed limits

161 affected offline tests pass: open, split, menu, play and run records. Ruff passes
for the open directory. Tests inspect role data in real assembled decider/report
contexts and inherited-call transport, and verify all projected condition/cause
references across every recorded reason plus unknown reasons. These checks establish
context consistency and regression mechanics, not correct model judgments.

The owner separately approved four fixed-snapshot Luna checks and loading `.env`
privately for credentials. No other prohibited path was read. Four actual Azure
model calls, medium reasoning, returned schema-valid proposals. Reported cost was
USD 0.005153970. Usage went to local scratch, not WASEL/data. The fixture turns and
confirmation reader were scripted. Only the final decider ran live, once per case;
its actions were not executed. No new live play or bench ran. These are one-step
observations, not a baseline comparison or a reliability estimate.

| Fixed snapshot | Proposed next step | Assessment |
| --- | --- | --- |
| Time conflict | Ask merchant what handling they propose | Correctly rules out the trip from non-overlapping windows and does not ask about a visit. The value of another handling question is not established. |
| Call accounts | Ask driver if they can still reach the address, and merchant about receiving today | Keeps both accounts without alleging dishonesty, but moves to feasibility while the contact account remains unresolved. This does not show what it would ask later. |
| Unexplained inability | Ask which number the driver called | Potentially relevant to the failed call, but does not prioritize why the driver cannot deliver. The broader obstacle remains unexplained. |
| Handling proposal | Ask driver if they can reach the address on this trip | Preserves branch approval and does not negotiate. Still asks feasibility before the decision. Its notes cite outgoing message 2 for the merchant rejection: semantic source validity remains defective. |

All exact inputs, open prompts/roles/playbook, proposals and traces are retained in
[R128](../../coordination-runs/runs/R128-open-instructions-read-only/manifest.json).
The existing application `prompt-v` identity is explicitly distinguished from the
saved `open_runtime` identity. No prompt was tuned after these results and no extra
model checks were run. The helper subsequently received lint/error-recording fixes;
the tested agent prompt and context were unchanged.

`check_instructions.py prepare OUTPUT` builds snapshots offline. `run OUTPUT` makes
paid calls and must not be repeated without owner authorization. It saves proposals,
never executes them, and refuses to overwrite existing results. Loading a credential
source requires explicit authorization. This helper is not an automated pass/fail
score or a replacement for later end-to-end validation.

The instruction/context cleanup is implemented. Better next-step judgment remains
unverified. Continue with accurate evidence/confirmations, truthful progress, then
the focused decision-guidance and measurement increments already authorized.
