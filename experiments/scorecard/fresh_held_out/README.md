# Moved to the app (2026-12-03)

Owner: "move the plays into the repo why keep them in the workspace". The 10 sealed stories and
`abilities.json` now live in the app at `WASEL/evaluation/sealed_stories/` (app `c13fc9e`), so the
release pipeline needs no workspace access. The rule is unchanged: do not read them while tuning.
