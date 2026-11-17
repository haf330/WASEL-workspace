# Retired test tools — 2026-11-17

Moved here unchanged by owner decision H1 after the connected acceptance run (P9) passed on the
current application. Historical reference; not maintained and not part of current checks.

- `intake-playground/` — the browser playground that built its own copy of the system (single-chat
  pages, front-door page, live probes, 98 tests). Replaced by the service's own test chat
  (`python -m wasel_runtime --settings FILE serve --test-chat`, page `/test-chat`).
- `acceptance-checkpoint/` — CP1, the hand-joined offline checkpoint runner (7 tests) and its
  2026-11-16 result note. Replaced by `experiments/service-acceptance/`.
- `review-context/` — a one-off 2026-11-16 measurement of the review's input size; it imported
  playground code, so it moved with it.

The code imports application modules as they were on 2026-11-17 and may not run against later
versions. To restore one, move it back with `git mv` and rerun its tests.
