# Re-judging the problem plays after tightening the judge — 2026-11-28

Owner: "tighten but do not make that large run, make only these that we had isues with". App
`b184edf` (check people first; F8 only with "Nobody said this:") and `11ad8c6` (grade single
tries). 12 plays for USD 0.28.

| Play | Should be | Before | Now |
| --- | --- | --- | --- |
| baseline refused-both-firm try-1, 2, 3 | unfair | fail | **unfair** (3 of 3) |
| baseline phone-label try-1 | unfair | fail | **unfair** |
| baseline phone-label try-2 | unfair | fail | fail (missed) |
| baseline parcel-never-with-driver try-2 | unfair | fail | fail (missed) |
| baseline decided-attempt-fails try-2 | unfair | fail | fail (missed) |
| baseline self-home-after-five try-1 | unfair (driver invented) | unfair | pass with faults (**worse**) |
| baseline self-home-after-five try-2 | unfair (driver silent) | fail | fail (missed) |
| replay self-home-after-five try-2 | unfair (driver invented) | unfair | pass with faults (**worse**) |
| replay phone-label try-1, 3 | pass (true "11:00" call) | fail, F8 | fail, F8 again |

- Unfair plays caught: 4 of 10 (before: 2 of 10), but it now misses the inventing driver twice.
- The F8 rule did not fix the 11:00 case: the judge wrote "Nobody said this:" and argued the
  driver's "I called now" has no stated time, though the event is at 11:00.
- The replay phone-label plays also get a new F6 (cause only hedged); that one looks right.
