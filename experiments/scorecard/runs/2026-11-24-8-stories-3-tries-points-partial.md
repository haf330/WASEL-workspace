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

## Upstream block on the remaining 3 stories (later completed by M189 OpenAI-first run)
OpenRouter's `azure` provider (`candidates[0]` in `examples/coordination-decision.toml`) switched
from returning `HTTP 502` (`temporarily_unavailable`, which fell back to `openai`) to returning
**`HTTP 403` (`provider_access_denied`)**. The OpenRouter key itself is valid (`HTTP 200`,
`limit_remaining = USD 44.58`). Because `http.py:118` treats `401/403` as non-temporary
(`temporary=False`), `LiveCoordinationModel.complete` stops on `azure` instead of falling back to
`openai` (`candidates[1]`).

## Completed 8-story × 3-try `points` baseline (combining `points-8-3try-fcfedac` + `points-m189-openai-first`)

After owner approval to put OpenAI first, Moustafa's M189 session ran the exact remaining 3 stories
× 3 tries on the same `fcfedac` code (`points-m189-openai-first/`, run
`2c91cc6d-7ef3-4606-a80b-045b5ad535ac`, `USD 0.1472`; see
[`2026-11-24-m189-points-question-limit.md`](2026-11-24-m189-points-question-limit.md)), so no
duplicate paid run was needed after `16ec0f6`. Combining the 5 stories in `points-8-3try-fcfedac`
(`USD 0.0913`) and the 3 stories in `points-m189-openai-first` (`USD 0.1472`):

- **Total passing tries:** **18 of 24** (`5 of 8` stories pass 3/3) vs **10 of 24** (`2 of 8`) in
  the frozen `notes` baseline (`bb75791`).
- **Cause A across all 8 stories:** dropped from **7 of 7** (`self-call-again-request` 3,
  `self-wrong-entrance` 3, `unclear-vague-tomorrow` 1) to **0 of 7**.
- **Total cost:** `USD 0.2385` for the 24 finished tries (`USD 0.2695` cumulative with the 3 aborted
  attempts).

| Story | `notes` (`bb75791`) | `points` (`fcfedac`) | `points` failed checks (per try) | `points` USD |
| --- | --- | --- | --- | ---: |
| `self-call-again-request` | 0/3 | **3/3** | — | `0.0166` |
| `self-wrong-entrance` | 0/3 | **2/3** | T3: `not_stuck` (`agent_stalled` before closing) | `0.0201` |
| `twin-wrong-entrance-address-change` | 3/3 | **3/3** | — | `0.0205` |
| `self-handover-later-today` | 2/3 | **3/3** | — | `0.0116` |
| `self-merchant-confirms-details` | 0/3 | **3/3** | — | `0.0225` |
| `unclear-merchant-says-ok` | 0/3 | **0/3** | T1: `question_budget` (driver 3); T2–T3: `ending`, `not_contacted`, `question_budget` | `0.0890` |
| `unclear-vague-tomorrow` | 2/3 | **3/3** | — | `0.0176` |
| `refused-both-firm` | 3/3 | **1/3** | T2–T3: `question_budget` (driver 3) | `0.0406` |
| **Total** | **10/24 (2/8 3/3)** | **18/24 (5/8 3/3)** | — | **`0.2385`** |
