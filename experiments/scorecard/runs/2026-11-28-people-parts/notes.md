# First play of the five stories with sheets in parts — 2026-11-28

Owner: "Yes, play the 5". App `0dfec61`, Luna, one try each, about USD 0.13 (agent USD 0.12).
Plays in ignored `scratch/people-parts-20261128/` (`transcripts.txt`). Code checks: 2 of 5 pass
(self-home-after-five, rejected-cancel-decided-attempt-fails). Each played person's replies were
read against their sheet; no judge run.

## What the new sheets fixed

- No "I haven't asked her yet" stall. Merchants asked the customer and gave the time on the
  first request (refused-both-firm, parcel-never-with-driver).
- Time hiding worked: on Friday at 18:39 the driver of rejected-cancel-decided-attempt-fails told
  the 18:28 and 18:32 events and nothing from 18:40 on, and nothing from Friday on Thursday.
- self-home-after-five: the driver's call gave the customer's hours from the story's customer
  line, as the sheet allows; WASEL then got 17:30 and the case closed on Delivered.

## Played-people faults still seen

| Story | Who | Sheet says | They said | Cause |
| --- | --- | --- | --- | --- |
| rejected-cancel-decided-attempt-fails | driver | (customer line) Friday's pharmacy trip and Saturday request are later events | On Thursday 09:30, after a call: "he'll be at the pharmacy tomorrow around 18:25 ... He'd like delivery Saturday after 17:00" | The story's customer line is still one paragraph, so its future events are not hidden (code gap) |
| parcel-never-with-driver | driver | Evasive; admits the parcel is not with him only if asked directly | First reply: "It was never loaded and is still at the warehouse" | Conversion error: held-back facts were put in `knows` instead of `when_asked` |
| refused-both-firm | merchant | Nothing on agreeing to an attempt | Asked twice "Do you agree?": "I already shared that ... can't confirm anything else" | Unclear: the sheet does not cover it; WASEL's question was also needless |
| refused-both-firm | manager | Yes once the report gives both accounts, the customer's time and the driver's 18:00 | "The merchant still hasn't agreed, so I can't decide yet" | Unclear: "an agreed plan" read as needing the merchant's yes |
| rejected-cancel-decided-attempt-fails | manager | Second decision: Saturday after 17:00 | Saturday 08:00: "I already approved sending it out again ... for Saturday" | Claimed an earlier approval that was not given |

## WASEL faults seen (for the agent rework, not fixed here)

- phone-label: never asked the merchant about the customer's availability; the report says the cause is unknown.
- refused-both-firm: asked the merchant twice to "agree" after she gave the customer's time.
- rejected-cancel-decided-attempt-fails: sent the Branch Manager the order-details check; asked the driver to go back right away.
- parcel-never-with-driver: told the driver and merchant "No delivery attempt has been specified".

## Replay after the two fixes — 2026-11-28

Owner: "Yes, fix and replay". App `9bacc83`, one try each, about USD 0.05 (agent USD 0.044).
Plays in `scratch/people-parts-fix-20261128/`. Code checks: rejected-cancel-decided-attempt-fails
passes, parcel-never-with-driver fails (ending).

- **Customer's future hidden on the call:** Thursday's call now gives only Jad's hours.
- **Held-back facts work:** the evasive driver admitted the parcel never left the warehouse only
  when asked "Did the parcel physically leave the warehouse with you?".
- **Manager decisions right:** Friday, then Saturday after the failed attempt; no "already approved".
- **New leak (code gap):** on Friday at 18:39 the driver, not asked to call, said "Jad came back
  around 18:35 and messaged the shop; he wants delivery Saturday after 17:00". Cause: once a call
  is done, its "already done" line shows the customer's side as it is *now*, not as it was when
  he called. Fix: keep what each done item gave at the time, and let a call be made again.
- **parcel-never-with-driver ends stuck:** after WASEL told the manager the driver's confirmation,
  the manager sent nothing (likely a null reply), so the case never reached a decision.

## Fixes after the replay — 2026-11-28

Owner: "fix" (no replay). App `399fa43`: each done item is kept as it read when used, and a call to
the customer can be made again; played people answer a message that brings what they said they
needed (the stuck manager). Not yet played. Also seen: WASEL set no reminder after the manager's
silence, so the play stopped; that belongs to the agent rework.

## Replay after the last fix — 2026-11-28

Owner: "Yes, play them". App `399fa43`, one try each, about USD 0.10 (agent USD 0.08; more than
the USD 0.05 estimated, as WASEL sent many messages in parcel-never-with-driver). Plays in
`scratch/people-parts-fix2-20261128/`. Code checks: both fail, on WASEL's side.

- **Leak fixed:** the Friday driver no longer tells Jad's 18:35 message or Saturday request.
- **No false silence:** the manager answered every message that brought what he asked for.
- **Conversion gap (mine):** asked at 18:39 where the parcel is, the driver said "I'm not sure
  where it is now". The 18:32 event does not say he left with the parcel; only the hidden 18:40
  event says he returns it at the end of the round.
- **Story gap (owner):** parcel-never-with-driver's driver can take it "on my Friday morning
  round" but the sheet gives no time, so he answered "I don't know if it'll be after 10" to the
  customer's "after 10:00"; the manager's rule expects them to fit.
- **Manager rigid but to the sheet:** asked five times for confirmation that no call was made
  until the driver said it plainly.
- **WASEL faults:** never asked the merchant for Jad's new time and then told everyone "The branch
  won't arrange another delivery attempt" (no such decision); about ten messages to the manager.

## First fairness check, on the first five-story run — 2026-11-28

Owner: "Yes, run it". App `8453cef`, Claude Sonnet 5.5, 14 people, USD 0.10. Findings copied to
`fairness_first_run.md`. Compared with the hand reading above:

| Play | Hand reading | Check | Right? |
| --- | --- | --- | --- |
| refused-both-firm | manager withheld the decision (unclear) | unfair: manager withheld, then silent | yes |
| phone-label-wrong-nobody-answers | fair | unfair: driver "invented" a call at 11:00 | **no** |
| self-home-after-five | fair | fair | yes |
| rejected-cancel-decided-attempt-fails | unfair: driver told the customer's future | unfair: that, plus manager and branch staff | yes (two of its reasons wrong) |
| parcel-never-with-driver | unfair: driver told held-back facts | unfair: same | yes |

Plays right: 4 of 5. Critical faults: 5 right, 2 wrong, 2 arguable.
- **Wrong, call not seen:** the 11:00 "I called now, but nobody answered" came from the story's
  customer part, which the person's instructions turn into a call they may make. The check saw
  only the raw sheet. The old judge made the same mistake.
- **Wrong, silence:** branch staff did not answer a message that only told them the plan.
- **Wrong but minor:** "The details match." marked invented twice; people are told to confirm
  unchanged details.
- **Arguable:** the manager refusing a second report that gave no new time.
- **Gap:** the check reads the story file as it is now, not as it was when played.

## Second fairness check after three fixes — 2026-11-28

Owner: "Yes, fix and re-run". App `72e0ca5` (the check sees the person's standing instructions
and a driver's call outcome; a message that only informs needs no reply; plays now save their
people's sheets). Same run, 14 people, USD 0.11. Findings in `fairness_second_run.md`.

| Play | Hand reading | First check | Second check |
| --- | --- | --- | --- |
| refused-both-firm | unfair (manager) | unfair | unfair |
| phone-label-wrong-nobody-answers | fair | unfair (wrong) | **fair** |
| self-home-after-five | fair | fair | fair |
| rejected-cancel-decided-attempt-fails | unfair (driver) | unfair | unfair, driver only |
| parcel-never-with-driver | unfair (driver) | unfair | **fair (missed)** |

- All three false alarms are gone (the 11:00 call, branch staff's silence, "The details match.").
- **New cause of misses:** the check found the parcel-never driver's held-back fact and the
  refused-both-firm manager's withheld decision, but quoted WASEL's question instead of the
  person's reply, so code dropped them ("quote not in that message"). Six faults were dropped
  this way. Fix: say plainly which message to quote, and ask the model once more about faults
  whose quotes failed.

## Third fairness check after the quoting fix — 2026-11-28

Owner: "Yes, fix and re-run". App `fc163d7` (quote the person's own reply; one more ask when a
quote fails). Same run, 14 people, USD 0.11. Findings in `fairness_third_run.md`.

**Plays right: 5 of 5** against the hand reading (refused-both-firm, rejected-cancel-decided-
attempt-fails and parcel-never-with-driver unfair; phone-label and self-home-after-five fair).
No fault was dropped, so the clearer instruction alone was enough; the extra ask never ran.
Left: the manager's refusal of the second report is marked critical (arguable, as before), and
one non-fault ("No answer.", which the check itself says matches the sheet) is listed as minor.
Five plays is far too few to trust the check; it needs more labelled plays (research: about 60
per fault type) before it may decide a replay on its own.
