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
