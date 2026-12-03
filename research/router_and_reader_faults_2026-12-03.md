# Router excerpt and second-reader refusals (2026-12-03, Moustafa)

Two faults seen in today's real-model checks of the playground's Simulate driver reply. Both are
in the frozen agent (`production` `fc6d715`) as well as `main`. Nothing here changes `production`;
no fix is committed. Replays used the recorded model inputs; spend about USD 0.03 (estimate from
token counts; the replays' in-memory caps reserve upper bounds, not charges).

## 1. Router keeps only a fragment of a reply (reproducible, root cause found, safe fix)

**What happened.** In the local demo the driver had two open cases (one left from 30 Nov). Their
reply named no order. The router linked only "the number on the order" to the new case. The rest
(the customer's 5 to 8 pm window, the 6 pm suggestion, the request for the manager) reached no
case, so the case agent asked again what happened.

**Reproduced.** Same router (Luna, low effort, three agreeing tries), same recorded input, five
runs: 4 attached a fragment ("I called the number on the order"), 1 held. Of 14 model answers
that named a case, 14 copied a fragment and none the whole reply. The live run's three answers
were all fragments too.

**Root cause.** `routing.validate_decision` already sends a reply that names no order to exactly
one case (M117: nothing in it could justify splitting it). But `routing_instructions.md` asks for
"the exact contiguous words that apply", and the model copies only the words that answer that
case's latest question. Nothing checks that the excerpt covers the reply, and the agreement check
(M124) compares only the chosen cases, then keeps the first try's words. Happens only when one
person has two or more open cases and the reply names no order. A branch manager with several
open cases is the likely real-world case; on the hosted playground a story gets a free driver, so
it is rarer there.

**Fix (landed on `main` as app `4839f1f`, Moustafa's yes; `production` unchanged; new unit test; 763 related tests pass).** In `validate_decision`, when the reply names no order, attach
the whole reply to the one case instead of the model's excerpt. Replies that name orders still
split by excerpt. The patch, after `if not named_orders and len(assigned) != 1: return None`:

```python
        if not named_orders:
            (only,) = assigned
            return (AssignedSpan(only.case, current_text, "current"),)
```
 Checks: the 3 recorded live answers now attach the whole reply; all 762 tests in the 19
files that touch routing or excerpts pass on `main` plus the patch. No existing test covered this,
so the fix needs a new one. Overlap: `routing.py` unchanged since 20 Nov; no open work on it.

## 2. Second reader blocks declining a request (reproducible); the rest is noise

**What happened.** The driver asked for the manager's approval of a 6 pm retry inside the
customer's window. By the charter that is the driver's own step. The reader blocked every draft
telling the driver so (`does_not_fit`: the driver asked for approval), and once blocked the
manager report (`already_answered`: the step needs no approval). Frozen agent, address version:
the reader once blocked the new address in the manager report as `safety`.

**Reproduced (replays of the recorded calls).**

| Draft | Blocked | Main reason |
| --- | --- | --- |
| Three wordings of "no manager approval is needed" (main) | 8 of 9 | `does_not_fit` |
| Manager report for the 6 pm retry (main) | 1 of 3 | varied |
| "I can't authorize a delivery time … can you take 6 pm?" (passed live) | 2 of 3 | `already_answered` |
| Manager report with the office address (frozen) | 4 of 4 | `unsupported` ("merchant has not confirmed"), not `safety` |
| The report that passed live (frozen) | 2 of 4 | `unsupported` |

So one fault is systematic: declining what someone asked, with a reason, reads to the reader as
ignoring them. The manager-report and address-safety blocks do not reproduce; the reader also
flips on identical input in about a third to half of borderline drafts.

**Root cause.** `reader_prompt.md` says the driver's own step needs no plan, but `does_not_fit`
("ignores or contradicts what the person just said") has no exception for declining a request.
The variance comes from low-effort single calls on borderline wording.

**Candidate (tested, not committed).** One sentence under `does_not_fit`: declining what they
asked and saying why answers them. The three drafts then passed 5 of 9 instead of 0 of 9;
`does_not_fit` fell from 8 of 9 to 2 of 9, but confirmations ("please confirm you'll retry at 6
pm") were then flagged as `already_answered` or `unagreed_promise`. Not enough on its own, and
untested for regressions: there is no labelled set of correct reader rejections, and the sealed
stories' plays must not be used to tune it. The reader prompt is haf330's active tuning area
(six commits on 1-2 Dec), and any reader or router change on `main` sends the next release
through the full gate (about USD 7-10), which `main`'s agent changes since `production` already
require.

## Recommendation

- Router: landed on `main` (app `4839f1f`). It reaches the hosted app only through the next full release gate.
- Reader: hand to haf330 with these replays rather than change it here. A fix needs a labelled
  reader set from tuning plays (correct blocks and wrong blocks, about USD 0.10-0.20 to replay
  against a candidate) before the prompt changes.
