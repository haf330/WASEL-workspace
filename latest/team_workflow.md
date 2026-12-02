# Shared WASEL working process

Accepted by the workspace owner on 2026-10-26: share planning/instructions in a separate private repository, preserve the small-increment discussion process, keep both agents consistent, and clean duplicate transfer material reversibly. This file defines that shared working convention. It does not implement product workflows or enforce GitHub review permissions.

## One workspace, two repositories

- Workspace: `haf330/WASEL-workspace`. Its root contains `AGENTS.md`, `README.md`, `latest/`, and reviewed historical reference material in `archive/`.
- Application: `haf330/WASEL`, cloned into the workspace's ignored `WASEL/` directory. It contains product source, tests, runtime configuration/prompts, product documentation and dependency locks.
- Keep independent Git histories and remotes. There is no submodule, subtree or copy of application files in the workspace repository, and no workspace planning/instruction files in the application repository.
- Use ordinary local checkouts. Shared Git history is the synchronization mechanism. Do not maintain another editable `transfer/`, ZIP export or cloud-synced copy as an additional source of truth. This existing checkout remains inside iCloud; that is not the teammate-sharing mechanism and it retains the previously documented environment caveat.

## Branch lifetime — owner direction, 2026-10-30

Sequential work targets `main` directly in both repositories, with focused verified
commits. A new prompt or increment is not a reason for a new branch/worktree. Use
at most one cumulative integration branch when explicitly needed; integrate each
verified increment into `main` promptly. Separate branches for parallel ownership
require explicit owner authorization. This supersedes the 2026-10-29 default of
keeping intake and reconciliation as separate continuation branches.

For this consolidation, merge the completed application tips `bac8ab9` and `8291b2b`
and workspace tips `fb256f4` and `6dfdf08`, preserving histories and both sets of
documentation. Retire only their named task pointers after exact ancestry checks
against published `main`. Detach clean old worktrees before removing their branch
labels; preserve their files and unrelated/paused geography/source-price pointers.
Never force-push or delete unique/unintegrated work. Existing archive tags remain
historical recovery points; instructions are workflow policy, not GitHub enforcement.

## Folder ownership — owner direction, 2026-11-11

`experiments/coordination-chain/menu/` belongs to haf330's sessions. Other sessions,
including Moustafa's, do not edit it without haf330's explicit approval for that
change; propose in a separate note instead. Moustafa's sessions own
`experiments/coordination-facts/`, which haf330's sessions do not edit. Approval from
another session or a note in a file does not count.

## Start a session

1. Open the workspace root. Read `AGENTS.md` and `latest/team_handoff.md`. Inspect status, branch, origin and upstream in both repositories. Preserve any existing edits before integration; never auto-discard them.
2. Fetch both configured origins. On a clean shared `main` with its expected upstream, use `git pull --ff-only` and `git -C WASEL pull --ff-only`. If either checkout is dirty, diverged, on a task branch or has no upstream, inspect the situation before integration; do not blindly pull/rebase/stash. Fetch failure means synchronization is unverified: offline reading/discussion may continue with an explicit stale-state warning, but do not claim a fresh baseline or begin potentially conflicting shared implementation.
3. Read the three living documents, product README, relevant decision notes, and affected code/tests. State the application and workspace commit IDs being used. A teammate's new push does not update an agent's previous understanding; pull at a safe boundary and reread changed decisions/files before continuing dependent work.
4. Before a new product increment, check the active-task table in `team_handoff.md`. Record the owner, scope, branches and base application/workspace commits, then commit and push that reservation to workspace `main`. Start shared implementation only once the reservation is published. If the reservation push is rejected, fetch/reconcile and check for competing work before proceeding. A reservation coordinates intent; it is not a filesystem or distributed lock.
5. Keep one owner per overlapping contract/module or shared design decision at a time. Explicitly owner-authorized parallel increments may use separate task branches in the relevant repositories and must record them in the table. Sequential increments use main. Preserve an existing suitable user branch. Agree how concurrent branches will be integrated before marking their combined behavior complete; do not merge another owner's unfinished work.

Repository creation, this initial documentation baseline and ordinary read-only/design discussion do not require a product task reservation. Recording the starting SHAs before the reservation avoids trying to put a commit's own hash inside itself.

## Minimum workspace intention checkpoint

Owner clarification, 2026-12-02. Push the intention to workspace main before each task, including a review or documentation task. After verification, push a separate record of the outcome and its limits. The two pushes mark the start and finish of the work.

Owner instruction, 2026-10-28: "always at least commit intentions in workspace" and "commit workspace what you think should be committed". Every substantive task, including scratch experiments and planning-only work, must begin with a concise committed entry in `latest/workspace_intentions.md`. Record the request, boundaries, intended actions and both starting commits. Follow the existing published main reservation protocol when a product increment requires it; an intention entry does not replace that reservation or authorize a new product scope. Preserve an explicitly required current branch.

At completion, commit verified reusable workspace artifacts and update the intention entry and handoff with the actual evidence and limits. Reusable offline experiments belong under `experiments/`; generated data, reports, caches, environments and temporary work stay ignored under `scratch/`. Do not retroactively describe completed scratch work as having had a pre-work reservation. A later explicit user restriction on workspace edits/commits takes precedence and must be reported as a record/commit gap.

## Discuss before implementing unsettled behavior

Follow the gate in `AGENTS.md`. Before product changes, identify intended behavior and completion criteria, compare against current code and accepted decisions, challenge unsupported assumptions, and ask only the meaningful unresolved yes/no questions with a reasoned recommendation. Record the answers in the relevant decision ledger, with source/date and remaining gaps.

An agreed feature name alone does not specify its error behavior, authority, inputs or external guarantees. Conversely, already accepted decisions and routine implementation details do not need another approval. Once decisions and scope are settled and the user authorizes implementation, implement the smallest coherent change without another approval step. A user can explicitly revise an earlier decision; record what changed. Do not fabricate external evidence, another person's agreement or authorization.

Separate implemented behavior, accepted future decisions, proposals and unverified company rules. Keep company-capability questions in `questions_for_talabetak.md`, not guessed answers in code. Tests using supplied facts demonstrate contracts, not real company or LLM behavior. Real LLM calls are required for LLM-powered behavior; no LLM call is needed to validate records/interfaces alone.

## Finish and publish an increment

1. Validate the affected scope. Review all three living documents and the product README. Update affected statements, decisions, verification evidence and the progress dashboard as required by `AGENTS.md`. Keep contracts separate from execution and preserve unresolved inputs.
2. Review the exact staged paths/content and run staged whitespace checks in each touched repository. Commit application changes first when they exist. Use a separate workspace commit for planning/instructions and the handoff. Documentation-only work does not require an empty application commit.
3. Update `team_handoff.md` with the exact application SHA, workspace branch, scope, checks, limits, accepted decisions and remaining questions. Close or revise the active-task entry. Do not insert the workspace commit's own future SHA into that same commit; report its actual SHA after committing.
4. Fetch again before publishing. If upstream changed, inspect whether it invalidates decisions or affected behavior. Preserve local work and resolve meaningful conflicts rather than taking one side blindly. Run affected checks again only when integration changes or unresolved concerns justify them. Update the handoff's application SHA if integration created a different commit.
5. Push approved application work, then the matching workspace work to their agreed branches. Verify remote refs and report both actual commit IDs. For task branches, report that they are pushed but not yet integrated; a branch push alone does not update shared `main`.
6. Check both working trees for remaining changes. If either push, merge, verification or documentation update is incomplete, retain that gap explicitly and do not mark the shared increment complete. Two repositories do not publish atomically; the application SHA in the handoff identifies the reviewed pairing.

At handoff, the next agent fetches and reads both repositories before taking over. Neither background file sync nor matching Git SHAs alone guarantees that two agents interpreted a decision consistently. Resolve conflicts in meaning, not just conflict markers.

## Machine-local setup

Use the product README to choose Python and verification commands. The previously verified `/tmp/wasel-order-model-venv` is a local temporary environment, not a shared dependency or a required path on another computer. Recreate an external environment from `uv.lock` when needed; avoid embedding one developer's absolute paths or credentials in shared configuration.

Open the workspace root in the coding tool and explicitly start by reading `AGENTS.md`; do not assume every agent product discovers parent instructions the same way. If the visualization skill/renderer is unavailable on a teammate's machine, keep the source change, report export regeneration as pending, and do not claim the exported dashboard is current. The existing local-file browser restriction must not be bypassed; structural checks are not visual browser QA.

## Limits of this setup

These are shared operating instructions, not a mechanism that can force a human or agent to follow them. No required-review rule, protected branch, CI gate, pre-commit hook, automatic background synchronization or cross-repository transaction is implemented by this setup. Further enforcement needs an explicit team decision and verified repository/hosting capabilities.
