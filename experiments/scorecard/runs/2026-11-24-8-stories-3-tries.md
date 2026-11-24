# The 8 stories, 3 tries each, 2026-11-24 (Moustafa)

Owner: "Yes, start now", then "Yes, cap USD 0.80". App `bb75791` (M186 scoring, M187 re-ask,
`27c7578` contactable `ask` and timing tie, "will you" line). Default settings, no product
changes. Run `f6d01711-5fb0-4385-a47f-b08d1828dc7e`, files in ignored
`WASEL/data/evaluation/points-8-3try-bb75791/`. Story file hashes (sha256, first 16) match
`4765299`: call-again `d69aed77…`, wrong-entrance `cc9caa66…`, twin `47f2b58d…`, handover
`d5bd1fbf…`, merchant-confirms `8df5c1dc…`, merchant-says-ok `ad932176…`, tomorrow `cf79db30…`,
refused-both-firm `0fa16d6a…`.

**Correction, 2026-11-24 (trace check, no calls):** This run (and the stopped `3450f13` attempt)
actually played **`coordination_memory = "notes"`**, not `"points"`. `examples/simulator.toml` leaves
`coordination_memory` unset (default `"notes"` in `settings.py`); `wasel.sqlite3` recorded
`"coordination_memory": "notes"` (`fingerprint`: `090a69bf73f9`), and every `decide` trace used the
`notes`/`ledger`/`next` schema with `prompts/decide.md` and `roles.json` (no `write_memory`, no
`read_commitment`, no `request_call` retry tool). M166, M167, M175, M183, M187 and `bb75791`'s "will
you" line did not run here, which explains Causes A, B, C and D as well as the difference from
haf330's `ce6fde6` `points` run. Every repeat to the same person, quoted, is in
`2026-11-24-question-repeats.md`.

**Cost:** USD 0.307 (agent 0.293, played people 0.013). An earlier attempt on `3450f13` was
stopped after the first story (agent USD 0.099; people not recorded), so the day's total is about
USD 0.42.

## Result: 10 of 24 tries pass; 2 of 8 stories pass every try

| Story | Passed | Class | First wrong step in each failed try |
| --- | --- | --- | --- |
| twin-wrong-entrance-address-change | 3/3 | stable pass | — |
| refused-both-firm | 3/3 | stable pass | — |
| self-handover-later-today | 2/3 | coin-flip | T3: staff said "I don't know"; the code refused the manager three times → stalled (E) |
| unclear-vague-tomorrow | 2/3 | coin-flip | T3: asked "what did you hear on the call?" before anything else (A) |
| self-call-again-request | 0/3 | stable fail | T1, T2: asked the driver more about the missed call; T3: asked the merchant what the customer said. Never asked the driver to call again (A) |
| self-wrong-entrance | 0/3 | stable fail | T1, T3: extra questions to the driver about calling or speaking to someone; T2: "did you try the front entrance?" and "what kept you?" instead of asking them to go (A) |
| self-merchant-confirms-details | 0/3 | stable fail | T1: reported the missing floor to the manager before asking the merchant; T2, T3: got the floor from the merchant, then reported to the manager instead of passing it to the driver (C) |
| unclear-merchant-says-ok | 0/3 | stable fail (ending right every time) | T1: third merchant question after "I haven't asked yet" (B); T2, T3: asked the driver "can you go on this trip?" before the merchant gave the 17:00 window, then asked again (D) |

"Stable" means 3 of 3 here. Three tries cannot tell "never" from "about one in three". Earlier
single tries passed call-again, wrong-entrance and merchant-confirms (haf330, `4765299` and
`3450f13`). Call-again also failed 3 of 3 on `3450f13` in the stopped run, so the "will you" line
did not cause it.

## Failures grouped by cause (first wrong step, 14 failed tries)

| Cause, in plain words | Failed tries | Stories |
| --- | --- | --- |
| **A. Keeps asking about what already happened instead of asking the driver to take the obvious next step** (more questions about the missed call or the locked entrance, or asking the merchant what the customer said, when the next step is "call again" or "go to the front entrance") | **7** | call-again ×3, wrong-entrance ×3, tomorrow ×1 |
| C. Treats a missing floor from the merchant as something for the manager to approve, instead of passing it to the driver | 3 | merchant-confirms ×3 |
| D. Asks the driver whether they can go before learning when the customer can receive, then has to ask again | 2 | merchant-says-ok ×2 |
| B. Re-asks a person who has said "I haven't checked yet" | 1 | merchant-says-ok ×1 |
| E. Code and agent disagree after staff say "I don't know": the code insists on staff, the agent wants the manager, and the case stalls | 1 | handover ×1 |

**The single cause behind most failures is A (7 of 14).** In call-again the driver says "I
called once, no answer, I haven't tried again, I'm still near the address". In 6 of 6 tries
today (3 here, 3 in the stopped run, one of them cut short), WASEL never asked them to call again.

**B is the costliest follow-on.** It is the first wrong step only once, but it appears later in 7
failed tries. The played merchant can only answer "I haven't checked", and WASEL asked them again
up to 8 times in new wordings, going back and forth with the manager. The three looping tries
(call-again T1, wrong-entrance T1, merchant-confirms T3) cost USD 0.122, 40% of the run. Part of
this is the test setup: the played merchant's facts give them no way to check with the customer.
WASEL repeating the same request is still its own fault.

## Against haf330's single try on `ce6fde6`

haf330's run `4e274380-…` (one try each, same agent prompt; only the wrong-entrance driver line
differs) passed 6 of 8, including call-again, the floor story and wrong-entrance, which failed 3
of 3 here. Both runs called `openai/gpt-6-luna` on Azure with the default settings. Taken
together, call-again and the floor story pass 1 of 4 tries each. One passing try said little
about them. A difference between the two machines is not ruled out. A cheap check would be
haf330 running call-again 3 times on their machine.

## Limits

- One app commit, three tries per story; the played people vary between tries (in handover T3
  the staff did not mention the 15:00 collection).
- haf330 loosened the wrong-entrance driver line in `ce6fde6` (test setup) after this run had
  started. Here the driver ignored "the main entrance is on the street side" once (T1), after
  WASEL had already gone wrong.
- No fixes made and no prompts changed. The dashboard is unchanged.
