# Workspace intentions

## How this file is kept — 2026-11-15

Completed entries up to 2026-11-15 were moved unchanged to
`latest/history/workspace_intentions-2026-10-31-to-2026-11-15.md`; older ones are in
`latest/history/workspace_intentions-to-2026-10-30.md`. Record each new intention at the top
before substantive work, then add a short result to that entry when it finishes.

## Decisions zero-retention check (M119) — intention, 2026-11-15

Bases: application `00559df`, workspace `0559a8e`. Add
`experiments/coordination-decisions-check/check.py`; make exactly two calls (Azure, OpenAI),
`zdr: true`, `data_collection: deny`, no fallbacks, invented text; save responses (no key)
in ignored scratch and a short result in the folder README. No product change.

**Result:** Both refused before any model ran. Azure: BYOK-only. OpenAI: no endpoint matching zero
data retention. Nothing charged. Under M118 the single-order path falls back to the Luna
structured call. Result in `experiments/coordination-decisions-check/README.md`.

## Reply attribution research — intention, 2026-11-15

Owner agreed to give the router each case's own conversation and relax the gate to M17,
but asked first for research on how others attribute a reply to one of several open cases
and when they ask. Bases: application `00559df`, workspace `ec4814e`. A background agent
reads primary sources (WhatsApp Cloud API, helpdesk docs, email threading specs, research on
abstention and clarifying questions) and writes `latest/reply_attribution_research_2026-11-15.md`.
No product change; the router design follows after the owner reads the findings.

**Result:** `latest/reply_attribution_research_2026-11-15.md` (background agent, primary
sources). Spot-checked against Meta: interactive replies carry `context.id` of the message
holding the button/list; list rows 10, title 24, description 72, ID 200 characters. Not
verified from Meta: `context.id` on a free-text swipe reply. No product change.

## Living-document cleanup and Talabetak list — intention, 2026-11-15

Owner approved (M116). Bases: application `00559df`, workspace `15a239a`. Move the dated
log entries of `team_handoff.md`, `workspace_intentions.md`, `Architecture.md`,
`implementation_plan.md` and `repo_structure.md` unchanged into `latest/history/`, and
replace them with short current-state sections; keep structural sections and the active
task table. Add a resync note to AGENTS.md for Moustafa's session. Then draft one
prioritised Talabetak question list from T001–T009 (coordination first). Workspace only;
no product change.

## Older entries

Entries dated 2026-10-30 or earlier, and closed historical ownership tables, were moved unchanged to [history/workspace_intentions-to-2026-10-30.md](history/workspace_intentions-to-2026-10-30.md) on 2026-11-01.
