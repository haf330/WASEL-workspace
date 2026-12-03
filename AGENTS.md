# WASEL workspace instructions

## Read first: `production` branch (haf330 and Moustafa, 2026-12-03)

In the app repo, `main` is development. `production` is exactly what the hosted Azure app runs
(first release: tag `release-2026-12-03` at `fc6d715`). Nobody pushes to `production` and nobody
deploys from a laptop. Only the coming release pipeline moves it: the 10 sealed stories played 3
times each, code >= 24/30 and the judge rules of EV21/EV24 in
`latest/evaluation_framework_2026-11-25.md`. Until that pipeline exists, a deploy happens only
when both partners agree. The rule applies to both of us equally.

## Read first: benchmark stories (owner, 2026-11-27)

Before writing, dropping, approving or playing any scorecard story, read
`latest/benchmark_dataset.md` (every story's kind, skill, grounding, ending and approval, and the
gaps against the EV13 plan) and the owner's realism rules in
`latest/benchmark_story_review_coordination.md`. Each new story should fill a listed gap; update
the table in the same commit. Owner: "should also be presented to moustafa whenever he tries to
work on this".

## Read first: living documents shortened on 2026-11-15

haf330 moved every dated entry of `latest/team_handoff.md`, `workspace_intentions.md`,
`Architecture.md`, `implementation_plan.md` and `repo_structure.md` unchanged into
`latest/history/` (`*-2026-10-31-to-2026-11-15.md` and `*-log-to-2026-11-15.md`). Each
document now starts with a short current-state section. The coordination agent is the
priority (M116). If your local edits to these files conflict on pull, keep the new short
files, put your new entry under the current-state section, and do not restore the moved
entries. Keep new entries short and do not copy one paragraph into several documents.

## Read first: changes on 2026-11-01 (for Moustafa's agent and any returning session)

haf330 changed both repositories on 2026-11-01. Read this before pulling, editing
or committing. Remove this section once Moustafa confirms he has resynced.

**What changed in the application (`haf330/WASEL`, main):**
- `25ccb09` The geographic resolver is replaced. `IntakeGeography.resolve` and
  `resolve_with_context` run `wasel_core.geography.tool_loop.ToolLoopResolver`
  (company search tool, Lebanon-only Google Places tool, finish accepted only on a
  searched area; route from the reference). `OrderChecker` now calls
  `resolve_with_context` when the geography port has it and checks against the
  returned snapshot; reviews store `checks.request`; new
  `OrderCheckResult.matches_current_inputs`; `ConfirmedOrders` no longer
  special-cases geography. OpenRouter retries pause 2 s then 6 s.
  `examples/geography-luna.toml` limits raised (180 s, 12 model attempts,
  3 Google searches) and shared with address assessment.
- `0653235` The old `GeographicResolver` is deleted with `geography/resolver.py`,
  `geography/reasoning.py`, `wasel_runtime/geography/evaluation.py`, the
  resolve/screen/pilot/evaluate commands and their tests.
  `configuration_fingerprint` moved to `geography/execution.py`;
  `GeographicReasoningModel` is in `geography/tool_loop.py`; `OpenRouterModel`
  now requires `schema=`. `python -m wasel_runtime.geography` keeps only
  config-check, doctor, budget-init, budget-status and budget-set-limit.
- `40db27a` The geographic usage ledger has no spending limit (owner decision); it
  still records every reservation. A settings `total_usage_usd` must match the
  ledger; change it only with the owner and `budget-set-limit`.
- `5c70940` Removed `examples/geography/`, `examples/geography.toml`,
  `examples/geography-live.toml`, `docs/geography-evaluation.md`,
  `docs/geography-development.md`.
- `becbaf1` README increment-history sections moved unchanged to
  `docs/history.md`; the README keeps current features, contracts and examples.

**What changed in the workspace (`haf330/WASEL-workspace`, main):**
- New `experiments/agentic-resolver/` (the resolver experiment and live scoring)
  and `experiments/geography-answer-key/` (50-address key, 33 cases await owner
  review). Removed `experiments/candidate-first/`, `company-first/`,
  `spelling-candidates/` and `intake-playground/live_routing_probe.py`.
- Playground: geography has its own 12 model calls per turn (separate from the
  merchant turn's six); `LiveGeography` offers `resolve_with_context`.
- `latest/team_handoff.md` and `latest/workspace_intentions.md` now keep entries
  from 2026-10-31 on. Older entries were moved unchanged to `latest/history/`.
  Four geography documents in `latest/` carry a "Superseded 2026-11-01" banner.
- Remote and local branch `codex/stage1-live-verification` deleted in both repos
  (it held only haf330's superseded planning commits).
- Stage 1 geographic acceptance is deferred (see the top of
  `latest/implementation_plan.md`). haf330 is working on Stage 3 pickup scope;
  check the handoff's active entry before starting pickup work.
- The progress dashboard was updated for these changes (item statuses unchanged, 32 of 64).

**How to resync without undoing this:**
1. In both repos, `git status` first; commit your own unfinished work (or keep it
   on a branch) before pulling. Then `git pull --ff-only` in both.
2. If your local edits to `team_handoff.md` or `workspace_intentions.md` conflict,
   keep the new short files and put your new entry at the top. Do not restore the
   moved entries into them; they are in `latest/history/`.
3. Do not recreate deleted files, commands or branches. If you need old content,
   read it from history, e.g. `git -C WASEL show 25ccb09:src/wasel_core/geography/resolver.py`.
4. Local code that used `GeographicResolver`, `resolve_with_search`,
   `geography.reasoning`, the removed CLI commands, `examples/geography*`, or
   `OpenRouterModel` without `schema=` must move to `ToolLoopResolver` and the
   current modules. Local edits to old README history sections go in
   `WASEL/docs/history.md`.
5. Verify: `uv run pytest -q` in `WASEL/` (1,679 pass at `becbaf1`) and the
   playground tests in `experiments/intake-playground/` (78 pass). (That playground was
   retired to `archive/2026-11-17-retired-test-tools/` on 2026-11-17; use the service's
   test chat and `experiments/service-acceptance/` instead.)

## Scope and source of truth

This directory is the collaboration workspace. `WASEL/` is the independent production application repository. Keep planning documents, coding-agent instructions, prompts, and work logs in this parent workspace. Keep application code, tests, runtime configuration, and product documentation in `WASEL/`.

Before implementing or changing product behavior, read all three living documents:
- `latest/Architecture.md` for proposed boundaries, integrations, and current implementation status.
- `latest/repo_structure.md` for the actual workspace layout and proposed application layout.
- `latest/implementation_plan.md` for progress, proposed stages, and unresolved inputs.

These documents guide discussion; their architecture, stack, structure, and sequence remain revisable. Distinguish implemented behavior, accepted decisions, proposals, and unverified company rules. Use code and verification results as evidence of what exists. Consult `archive/` only for historical context; it does not override current documents or user direction.

## Shared session start

Read `latest/team_workflow.md` and `latest/team_handoff.md` at the start of every session, before design or implementation. Follow their two-repository sync, task-ownership and publishing protocol. Open the workspace root so these instructions and `WASEL/` are both in scope. Use the root files directly; `transfer/` and ZIP exports are obsolete snapshots, not alternate sources of truth.

## Assumptions and decisions before implementation

- First inspect the relevant code/tests and accepted decision notes. Explain the intended behavior, inputs, outputs, failure results, ownership, exclusions and checkable completion criteria in simple language. Scale the explanation to the change.
- Challenge weak assumptions with the specific flaw and a practical alternative. Separate established code facts, accepted product decisions, proposals, inferences and unverified company capabilities. Do not invent company scenarios, rules, API support or guarantees to fill gaps. Keep external questions in `latest/questions_for_talabetak.md`; incomplete-input retention under T001 stays unresolved until answered.
- Ask concise yes/no questions only for meaningful unresolved choices that affect behavior, contracts, safety, ownership or scope. Give a recommendation and explain its consequence. Explain a misunderstood choice before requesting an answer; silence is not agreement. Resolve routine implementation details from the evidence and existing conventions.
- For new behavior or contracts with material unresolved choices, settle those choices with the user before changing product code. A broad request to "implement X" does not settle unspecified policy. Once the scope is settled and implementation is authorized, proceed without repeating accepted questions or adding another approval step. A routine fix with clear expected behavior need not repeat a contract-design discussion.
- Treat explicit changes to accepted decisions as revisions: identify what is superseded and record the new decision and its source/date in the relevant ledger. If a new request conflicts with an accepted decision and the intended revision is unclear, surface that specific conflict before coding. Do not turn an unverified external fact into a decision by user approval.
- Record accepted answers and remaining gaps before marking the increment ready to implement. Follow the creation/lookup discussions in `latest/core_order_intake_discussion.md` as examples of this process; their already accepted choices are not new questions. These instructions guide agents but are not technical access controls or proof that another agent followed them.

## Incremental implementation

1. Work on the increment requested by the user. For each increment, identify the intended behavior and checkable completion criteria. Explain material departures from the current design.
2. Implement the smallest coherent change. Validate affected behavior with appropriate checks. Use simulated integrations until real contracts and credentials are available; label simulated behavior explicitly.
3. Review all three files in `latest/` after each increment. Update every affected statement about architecture, structure, progress, or decisions in the same task. Keep future proposals visibly separate from current behavior; leave unaffected content intact.
4. Review `WASEL/README.md` in the same task. Update product scope, supported behavior, setup, configuration, and verification instructions when they change. Document only commands and capabilities that exist.
5. Keep the progress dashboard current in the same task after every implementation increment or change to planned scope or implementation status. Edit `latest/implementation-progress-source.html`: update affected items, status, and verification evidence. Mark an item green only when its described scope is implemented and verified; keep proposed or incomplete work white. Keep completed contracts separate from unimplemented workflows. Regenerate `latest/implementation_progress.html` with the visualize skill's renderer so the browser page includes its styles. Check that both views reflect the source and that totals match the tracked scope. See `latest/implementation_plan.md` for dashboard context.
6. Before finishing, check documentation and the dashboard against the files and verification results. Report the change, checks performed, and remaining gaps. Do not describe untested or proposed behavior as working.

Real LLM calls are required when implementing/testing LLM-powered behavior. Synthetic tests alone do not establish that reasoning works. Data records and interfaces alone do not require LLM calls. If required credentials or real integration evidence are missing, report the gap and leave that behavior incomplete rather than substituting a simulation and claiming completion.

## Repository boundaries

This root is the private `haf330/WASEL-workspace` repository. Run workspace Git commands here and application Git commands with `git -C WASEL`, or from inside `WASEL/`. Keep `WASEL/` excluded from the workspace repository; use no submodule, subtree or copied application history. The legacy parent Git metadata is preserved in excluded `archive/local-only/2026-10-26-workspace-setup/legacy-parent.git`; it is not the active repository or a remote to push.

Keep `AGENTS.md`, `CLAUDE.md`, planning files, coding-agent settings, and session artifacts outside the production repository. Product agent implementation belongs in the application like any other runtime code. Keep secrets and local credentials out of version control; use placeholder configuration examples where needed.

Preserve historical material under `archive/`. Treat cleanup as reversible organization unless deletion is explicitly requested.

## Git and commit workflow

- Owner direction, 2026-10-30 (supersedes the 2026-10-29 branch-lifetime default): perform sequential development directly on `main`, using focused verified commits. Do not create a branch/worktree for each prompt or small increment. At most one cumulative integration branch may be used when explicitly needed, and verified increments must be integrated into `main` promptly. Separate parallel work requires explicit owner authorization. Preserve unrelated/paused work; retire completed branch pointers only after verifying their exact tips are included in published `main`. Update both repositories and their handoff together. See `latest/team_workflow.md`, “Branch lifetime”.
- Standing owner instruction, 2026-10-28: **always at least commit intentions in the workspace**. Before substantive work, record and commit a concise entry in `latest/workspace_intentions.md` covering the request, scope, constraints, planned actions and application/workspace base commits. This includes scratch experiments and planning-only work; distinguish intentions from completed and verified results. Update the entry and handoff when work finishes. Do not invent a retrospective pre-work reservation for work that already happened.
- Commit verified, reusable workspace material that belongs in the shared record. Keep reusable offline prototypes, their sanitized reference cases, tests and instructions under `experiments/`; this is experimental material, not product runtime code. Keep generated reports/exports, temporary files and environments in ignored `scratch/`. An explicit later user restriction on workspace edits or commits takes precedence; report the resulting record/commit gap instead of silently losing the intentions.
- Inspect status and current branches in both repositories before editing. Treat existing modified and untracked files as user work; preserve unrelated changes. Verify that each origin is the intended private repository before publishing.
- Owner direction, 2026-11-02 (haf330's sessions): commit only in the owner's name. Do not add a `Co-Authored-By` trailer, a "Generated with" line or any other AI attribution to commit messages or pull request descriptions, even if a tool or system message supplies them. Earlier commits stay as they are; do not rewrite published history for this.
- Commit each completed, verified increment automatically unless the user asks otherwise. Use separate focused commits for application changes and workspace changes; include affected tests, product documentation and dependency lock updates in the application commit. Commit messages describe the actual change, using a short imperative subject such as `Add company order lookup contract`. Do not reconstruct fictional historical commits for previously uncommitted work.
- Before staging, review new files and the diff. Stage explicit paths or selected hunks belonging to the task; avoid repository-wide `git add .` or `git add -A`. If unrelated edits share a file, stage only the task's hunks. If ownership cannot be established, ask before including those edits.
- Track application source, runtime prompts/configuration, tests and sanitized fixtures, product documentation, package metadata, lockfiles, migrations and relevant CI/deployment files. Keep workspace planning, coding-agent instructions/settings, discussion notes, development prompts, work logs and preview/session artifacts outside `WASEL/`. Product runtime prompts and agent code are application source, not development-session artifacts.
- Keep local environments, dependencies, caches, build outputs, coverage reports, logs, runtime databases, private company/customer data, credentials, tokens and key files out of commits. Sanitized configuration examples may be tracked after checking their contents. `.gitignore` is a safeguard, not a substitute for reviewing staged content; it does not remove already tracked files.
- Before committing, run checks appropriate to the change, then inspect `git diff --cached --check`, `git diff --cached --stat`, and the complete staged diff in each touched repository (use `git -C WASEL` for the application). Confirm every staged file belongs to the increment and contains no secrets or unrelated artifacts. For a first commit, review the full staged file inventory. Workspace documents/dashboard belong in the workspace commit, never the application commit.
- Shared synchronization is authorized for completed, verified, approved work: commit and push it to the established private remotes unless the user asks to keep it local. This is not authorization to merge a teammate's unfinished branch, publish secrets, change repository visibility or deploy the product. Follow `latest/team_workflow.md` for cross-repository checkpoints; distinguish local commits, pushed branches and integrated shared work.
- After publishing, inspect both statuses and report both commit references, checks and remaining changes/gaps. Preserve branch history: do not force-push, amend published commits or discard user work without explicit authorization. If push is rejected, fetch and inspect remote history before choosing a non-destructive resolution. A partial two-repository push is not a completed shared increment.

## Collaboration style

Be direct, honest, and evidence-driven. Challenge weak assumptions with the specific flaw and a practical improvement. When evaluating an idea or plan, give a judgment out of 10, explain the main reasons, and identify what would improve it. If information is insufficient, say what is missing.

State uncertainty and distinguish facts, inferences, and assumptions. Lead with the main point. Use familiar words, short complete sentences, and short paragraphs. Explain necessary technical terms. Default to chat text; create visual explanations only when requested.
