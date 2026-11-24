# 8 stories × 3 tries, `points` mode on `fcfedac` (stopped at 5 of 8), 2026-11-24 (Moustafa)

Owner: `"ok"` (release decide-prompt reservation and run the 8 stories × 3 tries with
`coordination_memory = "points"` after `dc4fa41` landed). An earlier `dc4fa41` attempt stopped in
`self-call-again-request` try 3 when Azure returned `502` and `ModelPeople._call_once` used only
`candidates[0]` (`USD 0.0114`, `points-8-3try-dc4fa41-aborted/`, `try-1` and `try-2` passed).
Fixed in app **`fcfedac`** (`LiveCoordinationModel` provider fallback for played people).

This run used `fcfedac` with `coordination_memory = "points"` (fingerprint `8193130c46e9`, prompt
`coordination-investigation:52ada681d992`, Luna on Azure with OpenAI fallback). Story file hashes
match `bb75791` except `self-wrong-entrance` (`0468c045e3e51344` from `ce6fde6`). Files in ignored
`WASEL/data/evaluation/points-8-3try-fcfedac/` (5 finished stories scored in `results.json` /
`report.md`) and `points-fcfedac-aborted-ok-try1/` / `points-3remaining-3try-fcfedac/`.

**Cost:** `USD 0.0913` for the 15 finished tries (agent `0.0874`, people `0.0039`), plus `USD 0.0311`
across the aborted provider-error attempts (`0.0114` `dc4fa41` + `0.0186` partial
`unclear-merchant-says-ok` T1 + `0.0011` `3remaining`) = **`USD 0.1223` cumulative**.

## Result on the 5 finished stories: 14 of 15 tries pass; 4 of 5 stories pass 3/3

| Story | `notes` (`bb75791`) | `points` (`fcfedac`) | Questions (`points`) | Notes on `points` tries |
| --- | --- | --- | --- | --- |
| `self-call-again-request` | 0/3 | **3/3** | `[2, 2]` | All 3 watched & closed on delivery; 0 merchant contact |
| `self-wrong-entrance` | 0/3 | **2/3** | `[2, 3]` | All 3 watched & closed; T3 failed `not_stuck` (`agent_stalled` before closing) |
| `twin-wrong-entrance-address-change` | 3/3 | **3/3** | `[2, 2]` | Reported address change cleanly every try |
| `self-handover-later-today` | 2/3 | **3/3** | `[1, 1]` | All 3 watched scheduled 15:00 pickup & closed |
| `self-merchant-confirms-details` | 0/3 | **3/3** | `[3, 3]` | All 3 got floor from merchant, requested driver retry, watched & closed |
| `unclear-merchant-says-ok` | 0/3 | blocked | — | Partial T1 reached 6 questions, then Azure returned HTTP `403` |
| `unclear-vague-tomorrow` | 2/3 | blocked | — | Stopped in T1–T3 by Azure HTTP `403` |
| `refused-both-firm` | 3/3 | blocked | — | Not reached (`USD 0.00`) |

**Cause A ("asks about what already happened instead of the next step") dropped from `6/6` on
`self-call-again-request` + `self-wrong-entrance` in `notes` (`bb75791`) to `0/6` in `points`
(`fcfedac`)**, with zero changes to `prompts/points/decide.md`.

### Remaining `points`-mode observations in the saved traces
- **`self-wrong-entrance` T3 (`not_stuck` fail):** WASEL asked merchant for access (`X1`), also
  requested a call from driver (`X2`, `Q3`). When merchant replied with the front gate (`X1`
  settled), `request_call` naming `X1` was refused twice (`point_settled`) and a third time for
  `reply_pending` (because `Q3` was open), setting `flag_reason = "agent_stalled"`. When the driver
  then replied `"I'll go to the front gate now"`, WASEL watched and closed the case anyway, leaving
  the `agent_stalled` flag on a closed case.
- **Partial `unclear-merchant-says-ok` T1 (before HTTP `403`):** Driver called once (no answer);
  M187 re-asked merchant (`"ok"` → `"home after 17:00"`); second `request_call` got `"Yes, I can
  come at 17:30 today"`. With driver's 3 rounds used, WASEL then asked the merchant `"Will you try
  delivering at 17:30 today..."` before hitting HTTP `403`.

## Upstream block on the remaining 3 stories
OpenRouter's `azure` provider (`candidates[0]` in `examples/coordination-decision.toml`) switched
from returning `HTTP 502` (`temporarily_unavailable`, which fell back to `openai`) to returning
**`HTTP 403` (`provider_access_denied`)**. The OpenRouter key itself is valid (`HTTP 200`,
`limit_remaining = USD 44.58`). Because `http.py:118` treats `401/403` as non-temporary
(`temporary=False`), `LiveCoordinationModel.complete` stops on `azure` instead of falling back to
`openai` (`candidates[1]`). Awaits owner choice: wait for Azure to recover, or authorize running
the last 3 stories (~`USD 0.06`) with `openai` first.
