# M126 baseline — held-out set, current instructions

Application `f8f00c1` (Luna only, 3 tries), 18 approved held-out items, 54 calls,
USD 0.0063585. Largest Luna output 263 tokens.

| | Each sample | All 3 must agree |
| --- | ---: | ---: |
| Correct | 28 | 8 items |
| Correct hold | 16 | 6 items |
| Unnecessary hold | 8 of 36 | 4 of 12 items (H01, H04, H12, H14) |
| Wrong | 2 (H07 twice) | 0 |

- Fails the bar: 4 of 12 asked (goal at most 1).
- Same two weaknesses as M123: replies saying where the parcel is or when it arrived are held
  although only one case asked that (H01, H04, H12, H14); and personal news ("I'm sick today,
  not working") was put into the "what happened when you tried to deliver" case on 2 of 3
  tries (like D10). The all-three rule caught it.
