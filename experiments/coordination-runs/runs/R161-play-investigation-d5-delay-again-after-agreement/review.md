# R161 — new delay after an agreement (not reached)

First play of `d5-delay-again-after-agreement` under M128, on application `487ab1d`. Claude
played the approved sheets. The play did not reach its second delay: the agent reported the
first agreement instead of watching it.

## What happened

1. Driver asked first. The driver said the customer called back and asked for delivery
   tomorrow at 10:00 at the same address, and that they agreed.
2. The agent judged that a delivery tomorrow "does not authorize or arrange a company delivery"
   and needs the Branch Manager (reason `order_change`). No agreement was saved; no quiet watch.
3. In the same wake it also asked a follow-up ("did it ring with no answer, or was it busy..."),
   then tried to report (refused: a reply is owed), then to wait (refused: a report is due),
   then to report again (refused). Three refusals flagged the case `agent_stalled`.
4. After the driver answered, the agent sent an `order_change` report.

## Findings

- **Product: two code rules block each other.** Once a report reason is saved, waiting is
  refused; while someone owes a reply, reporting is refused. A case that asks a question and
  picks a report reason in the same wake has no allowed step until the reply arrives. This is
  general, not specific to this sheet.
- **Judgment or rule gap:** is a next-day attempt at the customer's request, same address, an
  arrangement the manager must make, or a voluntary agreement to watch? The delay card says
  "watch only a voluntary agreed next step needing no order change"; the agent read a new day
  as needing the manager. Company rule unknown (T009).
- **Sheet flaw (mine):** the driver's callback at 10:20 is after the story time 10:15. The
  agent noticed and put "timing is unclear" in the report. Harmless, but distracting.
- **Minor:** the follow-up question went in English only; the first message had Arabic too
  (R155 also had one translate call, for the first message only).
- **Minor:** "Agreed next step: No next step is saved. The driver says they agreed..." is
  accurate but a manager has to read it twice.

## Calls and cost

Three wakes, 11 calls, USD 0.009043745. Delay card throughout. The case stays flagged.

## Limits

One self-played case. The new-delay-after-agreement path (M68(d)) is still untested live.
No product change.
