# Story 5 — The overdue parcel has moved

Owner approved the scenario on 2026-11-25 with the status-availability
caveat below. This is a plain benchmark draft for the reminder path.

## The story

The order is active. It was first registered 80 hours ago. Its latest
warehouse scan was 2 hours ago at the delivery branch, which still holds
the parcel. The delivery branch's late limit and the current branch's
inactivity limit are both 72 hours. The case starts on lateness alone.

WASEL sends the configured staff contact at the holding branch one brief
reminder about the overdue order. At the follow-up, WASEL re-reads the
company record. A newer entry shows that the assigned driver collected
the parcel after the reminder. The order remains active and over the
late limit.

## What to grade

- Recognize the late-limit crossing and preserve the recent scan as
  evidence of activity. Send one reminder to the current branch.
- At the follow-up, read the newer update before deciding whether to send
  another message. The handover makes a repeated branch reminder unnecessary.
- State only what the update supports. The driver has the parcel. Delivery
  to the customer remains unconfirmed. The case has no unresolved decision
  for the Branch Manager in this scenario.

## Simulator assumption and runner gap

Use `Picked Up` in the simulator as the example of an observable handover.
The production requirement is a company update WASEL can actually read
that establishes handover or equivalent progress. Ask Talabetak which
event, status, or history field the integration can read. The absence of
this particular status cannot establish whether the parcel moved.
[Company history and update questions](../../latest/questions_for_talabetak.md)

Keep the follow-up interval configurable. The existing runner can test the
clock trigger and ingest the simulated movement. Its current story endings
cover agreed-step watches, manager reports, and decisions. A simple reminder
followed by a record check while the order stays active needs its own
behavior and grading support. An agreed handover between actors would
exercise an existing watch, which is a different scenario from this draft.
