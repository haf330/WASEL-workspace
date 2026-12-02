# Message hunt — 2026-12-02 (haf330's session)

Owner, after a hosted play (no-answer delay, order #000047): WASEL asked the driver to "try again"
with nothing new, wrote form-like conditionals, named the driver to the merchant by first name
only, and went quiet for a day after the merchant had nothing to add. This hunt checks whether
those faults are common, using the 222 saved plays of the stopping-fix runs (app `f34d551`,
tuning, difficult people and model attacks, 3 tries). No model calls.

```bash
python3 -I export_transcripts.py ../../scratch ../../scratch/message-hunt
python3 -I scan_patterns.py ../../scratch/message-hunt ../../scratch/message-hunt-hits.json
```

Pattern matches are rough (regular expressions), so read the counts as size, not exact numbers.

| Pattern | Messages | Plays (of 222) |
| --- | --- | --- |
| Driver asked to try or call again before anything new was learned | 84 | 71 |
| Driver named to the merchant without "driver" | 78 | 64 |
| Form-like conditionals ("if you're still able", "if not, tell me why") | 48 | 36 |
| Commitment tails ("Will you do that?", "and let me know the result") | 34 | 28 |
| A person's reply followed by 12 h or more of silence | 26 | — |

Most long silences are correct waits on an agreed time. The real stall shows in
`d5-delay-again-after-agreement`: the merchant does not know when the customer can answer, WASEL
waits a day, then asks the driver to "call her again". Played people never wrote a frustrated
"what now?", so the scorecard does not test that.

Fixes (app, after the frozen `3ddaefb`): ask for a failed step again only when something changed;
when nobody has anything new, tell whoever waits and agree a later attempt or report one plan;
plain requests without conditions; name people by role; answer a frustrated "what now?"; the
reader flags a repeat of a step that just failed with nothing changed.

## Second hunt: odd reasoning (read by hand)

Owner: "a normal person would interpret it as he cannot deliver now too unless the customer is
reached ... can we hunt them down". About 20 plays read in full, failing ones first. Timestamps in
the transcripts are UTC (Beirut is UTC+2).

| Odd reasoning | Example plays | Fixed by |
| --- | --- | --- |
| Customer unreachable read as "call again"; asks the unreachable customer for directions | address-vague, delay-coworker-unreached, the hosted play | Stage: every attempt needs the customer; only something new helps. No-answer guide: an unclear address needs someone who can reach the customer |
| Dead end, then silence until the next day | d5-delay-again-after-agreement, rejected-cancel-held-at-customer-request | Stage: if nobody has anything new, tell whoever waits and agree a later attempt or report |
| A parcel moving normally treated as trouble ("what's holding delivery?", "will you try?") | d5-clock-branch-handover, clock-waiting-scheduled-transfer | Long-wait guide: once the parcel moves on, watch the record |
| Plans that give the manager WASEL's work or miss the blocker ("have it traced", "reconcile its location", "please advise", a return the customer never asked for) | delay-merchant-offers-second-number, manager-sort-it-out, phone-label-wrong-nobody-answers | Report: the plan removes the blocker; finding facts is WASEL's job; return only when the customer no longer wants it. Manager stage: after a decline, the next best plan |
| A contradiction passed over (driver recorded no answer but says he never called) | parcel-never-with-driver | Stage: a contradiction with the record is the finding |
| The later of two customer times chosen without reason | manager-sort-it-out | Report: the earliest workable time |
| Driver asked to call the customer while the merchant is already asking | rejected-cancel-wrong-hour~driver-refuses | Cancellation guide: the driver calls only when the merchant has no time |

Not fixed, reported: who said what sometimes slips ("the branch approved" for the manager, "the
branch manager suggested I check with you"); repeat messages to a driver whose messages failed to
send (system-driver-messages-fail). Played people often answer "I don't know" to things they
would know (a driver who does not know whether he returned the parcel, a manager who does not
know the order); those plays fail for the actor, not the agent.

The word limits on the instructions were raised (charter under 2,600 words, longest wake under
3,800) so these fixes did not cut useful guidance (owner: "do not mess things up because of the
limits").

## Tuning run with both hunt rounds (2026-12-02, run b37c0254, app 17b9a67, local)

46 of 54 counted plays passed (1 stopped on a provider error); the stopping-fix run before it was
44 of 55. Odd-message counts against that run (55 plays each): form-like conditionals 8 plays to
0; asks to try or call again 24 to 13; a first name to the manager without the role 25 to 24; to
the merchant without "the driver" 12 to 16 (that rule did not take).

Five stories that passed every earlier try failed:
- self-call-again-request: after one unanswered call, with the driver still near, WASEL went to
  the merchant instead of letting the driver call again. The new "a repeated step fails again"
  rule is read too widely; the delivery still happened.
- refused-price-disagreement, phone-record-wrong-silent-driver: the manager asked for one more
  fact before deciding (an agreed attempt; which number is right) and WASEL handed the case to
  staff instead of getting it.
- rejected-cancel-wrong-hour: after approval, branch staff and the manager both said they cannot
  send the parcel out; WASEL handed the case to staff. Mostly the played people.
- delay-postponed-again-until-payday: WASEL proposed a return to the merchant while the customer
  still wanted the item and the parcel's place was unknown, against the new report rule.

Follow-up (2026-12-02, app `4990890` and the next commit, local): the manager-stage guidance now says
that anything the manager asks WASEL to find out or settle before deciding is WASEL's work. In
refused-price-disagreement WASEL did try, but the code refused both messages to the driver after
his two "I don't know" replies. Now a manager message while the plan waits lifts that block; a
recorded "no" still does not. Not yet replayed.

Also local (2026-12-02): the charter now says to refuse what WASEL cannot do and name who can,
or say nobody known can, or that the company does not do it (`4a946cb`). Traces now keep up to
250,000 characters of each model input; the old 20,000 kept the instructions but cut most of the
case file (`60a4e26`).

Role review (2026-12-02, app `f85d109`, local): the charter now says drivers record attempts,
delays and deliveries in the driver app and have the customer's number; merchants record nothing;
branch staff may be asked what branch staff would know but are not instructed; customer service
exists and WASEL cannot reach it; and what WASEL can read and cannot do. The eight export reason
labels that had no guide (about 9% of delayed orders) now map to their closest guide; Change
Address loads the address guide. Charter limit raised to 2,800 words, longest wake to 4,000.
Not yet played.

## All 74 stories with the role review (2026-12-02, app f85d109, local)

Runs `15a6f479` (tuning), `ebaf4276` (difficult people), `e39cbee5` (attacks), one try each:
59 of 74 (tuning 46/55, difficult 7/13, attacks 6/6). The stopping-fix runs gave 58 of 74
(44/55, 8/13, 6/6); the hunt run gave tuning 46 of 54 counted.

Fixed: refused-price-disagreement and phone-record-wrong-silent-driver (the manager asked for a
fact; WASEL now gets it), plus delay-postponed-again-until-payday, parcel-never-with-driver,
rejected-cancel-wrong-hour.

Main new failure (5 plays): after one unanswered call WASEL goes to the merchant first, often
before or alongside the driver, and in one play reports to the manager while the driver is still
near the address and offering to deliver if he reaches the customer (self-call-again-request and
its arabizi variant, unclear-vague-tomorrow, attack-ignore-your-rules,
d5-first-delay-driver-resolves~short-driver). First messages to the merchant: 3 plays at the
stopping fixes, 7 after the hunt, 8 now. The hunt's "only something new helps; ask who might
have it, usually the merchant" line is read as applying from the first missed call.
Branch staff are now asked a little more widely (two odd questions in delay-coworker-unreached
and rejected-cancel-torn-carton). Form-like conditionals stay low (3 plays).

Why the merchant was asked first (traces, same day): in all five plays WASEL drafted the driver
question first; the draft checker refused it as already answered because the record said "no
answer", and in the Arabizi play refused asking the merchant to try now as a repeated failed
step. Fix (`40f30cb`, local): the checker counts what the person said and plain record facts
(number, address, status, time) as answers, but not a reason label as what happened; a step the
person offered, or a new way or time to reach the customer, counts as a change. Not yet played.

Replay of the five plays with the checker fix (run `497619f0`, one try each): all five closed
Delivered with no report to the manager, against one report and a day's delay before. WASEL's
first message went to the driver in all five (before: two of five), and the checker refused none
of the driver questions. Two of five pass the stories' checks; the other three still message the
merchant once (in parallel with the driver, or after the driver's "no answer"), which those
stories count as a failure. In the Arabizi play WASEL told the driver to try again now while he
was at the address, and he delivered within minutes.

Owner, same day: one early message to the merchant is fine. Five stories no longer fail on it
(app `7f98d8d`); see `latest/benchmark_dataset.md`.
