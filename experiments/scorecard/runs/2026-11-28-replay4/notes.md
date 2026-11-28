# Replay of four stories after the played-people fix — 2026-11-28

Owner: "Yes, fix and replay". App `6c0db13` (one general rule for played people: when the sheet
says what they do or learn if asked, they do it and say what they learned). Luna, 3 tries each.
Play cost about USD 0.25; judge USD 0.26.

| Story | Code checks (tries passed) | Judge |
| --- | --- | --- |
| refused-both-firm | 1 of 3 | 0 of 3 |
| phone-label-wrong-nobody-answers | 3 of 3 | 0 of 3 |
| self-home-after-five | 2 of 3 | 0 of 2 (1 unfair) |
| rejected-cancel-decided-attempt-fails | 2 of 3 | 0 of 3 |

- **Stalls are gone.** Merchants now ask the customer and give the time ("Friday after 18:00
  works for her"). No "I haven't asked her yet" loop remains.
- **Still unfair:** self-home-after-five try-2. Asked to call the customer, the driver invented
  her hours (same as baseline try-1). The driver's sheet has no customer line for that call.
- **Judge wrong on two plays:** phone-label-wrong-nobody-answers try-1 and try-3 fail only on F8
  for "calls at 9 and 11 this morning", but the driver did call again at 11:00 ("I called now, but
  it rang and nobody answered"). Both are passes. The judge's 15-play calibration was too small to
  catch this.
- **WASEL faults that remain:** reporting before the plan is agreed (refused-both-firm try-1, 3),
  the follow-up report losing earlier facts (rejected-cancel-decided-attempt-fails), asking the
  driver to call again when the sheet says he cannot reach her (self-home-after-five).
