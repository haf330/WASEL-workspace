> Superseded 2026-11-13: owner restored runtime/tests to `72f34e5`.
> This is historical documentation of the removed gate experiment, not current behavior.
> See [the fix proposal](../fix_proposal_after_audit_2026-11-13.md).

# Code-first investigation gates

Owner decisions, 2026-11-13, after R126. Workspace experiment only, not Talabetak
policy (T009 remains open). Implementation was authorized after discussion in chat;
intention `230e630` preceded code changes. Application redesign remains `22e8229`.

## Order and entry conditions

`investigation_gates.py` contains the source checks and phase rules. `OpenAgent`
loads them from the case trace and enforces them before sending messages.

| Phase | Code entry condition | Later capability |
|---|---|---|
| evidence | Default, partial evidence, or changed inputs | No handling, trip question or action request |
| handling | Incoming driver account, incoming customer account (driver relay allowed), incoming obstacle explanation, and completed order-details lookup | One exact neutral merchant question: what can be done about this problem |
| trip | Above plus a sourced unchanged-delivery path or corrected-number call path | Exact available driver-delivery/customer-today questions, only for missing answers |
| manager | Handling is marked needs-manager or unknown; or either trip answer is no or unknown | No trip question/action request; report the proposal and uncertainty |
| ready | Permitted path and sourced yes answers for both driver and customer | Only the existing corrected-number call exception; otherwise report |

A completed lookup may report missing details or no original submission; this is
not proof of a comparison or of the record's truth. Evidence questions, checks,
reporting and handoff remain available when later gates are closed. A report still
waits for already-requested replies or their silence deadline. One unanswered
question per person and three consecutive refused actions still apply.

A plain inability is not the obstacle explanation: the decider must establish what
prevents delivery when that can affect handling. This interpretation is instructed,
not mechanically inferred from the words. Unknown causes need not be invented to
report. Historical availability and limits volunteered in evidence can be retained;
the gate does not require asking again.

## What is recorded

`record_evidence` sends nothing. A `GateRecord` copies the current `gates.input_key`
and contains summaries supported by exact quoted excerpts from numbered incoming
messages. Source 0 is the actual opening merchant rejection, exposed as
`gates.opening_source`, so its evidence need not be asked again. Note refs retain
the existing positive message numbers. Driver evidence must come from a driver; a customer account may come
through the merchant or driver. Handling remains an attributed account or proposal.
Code verifies quote presence and speaker, not whether the excerpt proves the summary.
Current-trip driver availability must come from the current driver; later
capabilities cannot be redirected to a previous holder step. Only the latest
accepted record determines the phase; a failed record changes nothing.

The input key binds incoming messages, company steps, checked tool results, current
order values and local date. New incoming messages (including corrections), changed
record/check results or another local date close later gates until reviewed evidence
is recorded again. Prior evidence stays visible for review. Outgoing questions and
unchanged repeated checks do not invalidate it. A cached details result inconsistent
with current values cannot satisfy the lookup condition; refresh with a stated reason.
No new database schema is needed. `play.py trace` shows phase changes and full gate
evidence; saved `trace --json` also retains it.

## Authority and outgoing wording

Every question declares its purpose. Evidence questions remain free text. Handling,
feasibility and corrected-call purposes must match the role, kind and exact words
advertised by code in `gates.available_questions`; they are sent without a writer
rephrasing them. The handling question includes one exact quoted obstacle excerpt
with its speaker as context, so the merchant is not asked about an unexplained problem.
The question itself stays unchanged. Code preflights a whole batch before any part is sent.

The handling question is neutral. It cannot be replaced by asking someone to agree
to a price. The driver feasibility question asks about delivering the parcel, not
merely reaching an address. Before a manager decision, `tell` can update the manager;
it cannot send a proposed agreement/instruction to another person. Existing manager
decision/follow-through handling remains separate and unchanged.

The only pre-decision action is a corrected-number call, after both availability
answers. The corrected number must be in an exact merchant quote, and the different
previous number must come from checked details or the driver's quoted account.
The outgoing phone is normalized. A repeat request for the same corrected number
is blocked. A price, agreement, record change or other handling outside the existing
authority must be marked needs-manager and reported before feasibility; no amount
can be negotiated or changed through the later capabilities.

## Limits and verification

This is code-first gating, with no additional model gate. The existing decider still
interprets excerpts, chooses handling/authority labels and classifies evidence
questions. Code does not understand free text: a mislabelled negotiation or an
incorrectly labelled unchanged-delivery path can evade the intended semantic rule.
The translation call's meaning also remains model judgment. These limits are explicit;
this is not a complete semantic safety boundary or new company authority.

Offline tests exercise early/batched refusal, R126-shaped price handling, exact neutral
wording, mandatory sources, wrong-role/outgoing/altered quotes, partial evidence,
volunteered availability, stale records across coordinators, changed current values,
unknown availability, reporting before gates open, the corrected-number exception
and duplicate requests, plus opening-rejection reuse and current-driver identity.
Scripted interpretations establish mechanics only. All 36 open-design checks pass;
the affected suites contain 167 checks in total. Ruff lint and new-file formatting
checks pass. No new
live play or bench was authorized or run for this increment; live model behavior
remains incomplete. Do not use saved R126 as post-fix acceptance evidence.
