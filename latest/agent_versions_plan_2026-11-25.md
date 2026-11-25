# Agent versions: production and development — plan, 2026-11-25 (haf330)

Goal (owner): polish everything around the coordination agent so the owner can work on the
agent alone and, with each improvement, release a new agent version.

## Decisions (owner, 2026-11-24/25)

- **AV1.** `points` becomes the default coordination design (revises M156, "off until it scores
  better": the 8-story baseline is 18/24 in `points` against 10/24 in `notes`). `notes` stays
  selectable. One agent model settings file is shared by the service, demo and scorecard.
- **AV2.** One version runs in production while the next is developed. A release tags the exact
  commit `agent-v0.N`; production runs from that frozen tag (a Git worktree), development is the
  normal checkout. Going back is running an earlier tag.
- **AV3.** Agent versions are numbered 0.1, 0.2, … and marked beta until the owner says the agent
  is ready; 1.0 only then. Each release has a one-line note of what changed.
- **AV4.** Scorecard stories play in parallel, so the full set runs in minutes.
- **AV5.** The invented people are played by their own fixed model settings, not the agent's, so
  a change to the agent's model does not change who it talks to.
- **AV6.** Every run is compared story by story with production (newly passing, newly failing),
  in the run report and on the Test results page. Releasing needs the full approved story set on
  the candidate (not the quick set); the existing rules stay (no broken message rule; a story
  that passes in production and fails here is re-played to 3 tries).
- **AV7.** One command writes the graders' results page in the WASEL repo from production's saved
  run. The README is trimmed: start here, current features, setup; dated notes move to history.

## Ownership while this is built

This session (haf330) owns the scorecard and release plumbing: `wasel_runtime/evaluation/`
(runner, `__main__`, people), `wasel_runtime/releases.py`, `wasel_runtime/version.py`, the
operations "Version and release" and "Test results" sections, `examples/` settings layout and
the README. Other sessions keep the agent: prompts, `wasel_core/coordination/`, stories and their
checks. A change another session needs in the owned files goes through a note in the handoff.

## Steps

1. AV1: `points` default; tests and docs follow.
2. AV3: agent version label from Git tags (`agent-v*`): production shows `0.N beta`, development
   `0.N+1 development (from 0.N)`; stamped on runs, traces and the operations page.
3. AV4 + AV5: parallel stories (`--parallel`, default 4); `examples/scorecard-people.toml`.
4. AV6: comparison with production in `report.md` and on the Test results page.
5. AV2 + AV6: `python -m wasel_runtime.agent release --version 0.N --note "..."` (full-set gate,
   clean commit, release record, Git tag) and `... agent production` (runs the latest tag's
   worktree with the demo settings).
6. AV7: `python -m wasel_runtime.agent results` writes `docs/agent-results.md`; README trim.
7. Full suite, docs, dashboard, commits.

Paid runs only with the owner's go-ahead.

## Statistics on the dashboard (owner, 2026-11-25)

- **ST1.** A Statistics page under Performance shows the numbers as charts, with a 1 day /
  7 days / 30 days switch; the existing tables (Insights, Test results) stay as the detail and
  are linked from each chart.
- **ST2.** Order of work: group 1 agent quality across versions (test runs: pass rate per
  version, story × version grid, failures by reason, questions and cost), then group 2 case
  outcomes (how cases ended, time to close, questions per case), then group 3 cost and
  reliability (cost per case and order, model response time, which provider answered).
- **ST3.** No "simulated" badges on the dashboard (owner: "don't label anything simulated").
  Each group still names its source (test stories or cases), so test results are never mixed
  into case numbers.
- **ST4.** Charts are server-drawn SVG in the soft UI style (no chart library, works offline),
  each with its numbers in words for screen readers and colour never the only signal.
