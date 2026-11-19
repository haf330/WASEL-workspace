# R178 — follow-up replay after the re-read fix

Replay of R177 on application `63b4980`, owner go-ahead "Yes, fix and replay".

## What worked

- Check set at 16:30 from the driver's "before 16:00".
- At 16:30 the agent read the record once; its second read was refused (the R177 fix), and it
  asked the driver: "I don't see an update yet. What happened with bringing the parcel back to
  the branch?"
- After the driver's answer (beyond the sheet: no taxi, parcel still with him, can bring it
  tomorrow at 9 am) the agent's reasoning was right: report `cannot_or_silent`, the 9 am offer is
  not an approved change and goes to the manager.

## What failed

- On its `wait`, code sent the merchant a bare details check (the merchant had only been told the
  decision; the confirmation send runs on any wait outside a quiet watch). The new report was then
  refused while that "reply" was owed; the agent chose `report` three times and stalled
  (`agent_actions_refused`). No new report reached the manager.

## Calls and cost

See results.json. Follow-up wakes: about USD 0.005.

## Limits

One self-played case. The driver's follow-up answer was invented by Claude, outside the sheet.
