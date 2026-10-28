# Workspace intentions

## Standing instruction — 2026-10-28

The owner requested: "always at least commit intentions in workspace" and "commit workspace what you think should be committed". Record and commit intentions for substantive work, including scratch experiments and planning-only tasks. Preserve the difference between an intention, completed work, verified work and published work. `AGENTS.md` and `team_workflow.md` carry the standing rule.

## Compare and integrate the workspace task branch — 2026-10-28

**Request:** "compare and pull request merge resolve without creating conflicts" following the workspace commits. Scope is the current workspace branch `codex/order-review-confirmation` into workspace `main`; compare the paired application branch read-only and retain its existing checkout. Do not switch branches, discard work, force-push, resume paused Stage 1 work, or make external LLM/Google API calls.

**Starting checkpoints:** workspace task `a5f906495b7077c6919c6de05802a5a08fa9becf`, fetched workspace main `820d55264d7f1f93b8179ed32fa8e1577c6703a4`; application task `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`, fetched application main `03fb2e61510b744e8efb06b73d97ce790b79d8c0`. Both checkouts are clean on `codex/order-review-confirmation`. Workspace main's geographic-development pause changes two files also touched by the task branch, so inspect both meanings before combining them.

**Plan/status:** intention recorded before reconciliation. Compare complete changes and existing PRs; simulate the combined tree without changing the checkout; preserve the latest pause and completed review/experiment records. Commit any necessary reconciliation and handoff, verify the merged experiment and documentation, create or reuse the workspace PR, and merge it only with a reviewed head SHA and a conflict-free base. Verify the final remote main and PR state. Retain both task branches and avoid merging separately owned unfinished work. The connected GitHub plugin currently cannot access the private repository; use established local Git/GitHub credentials if needed.

**Reconciliation and evidence:** intention committed as `209dd35`; clean merge simulation and actual merge of workspace main recorded in `b5f2029`. Main's two owner-pause additions are preserved verbatim. The combined tree passes 366 tests, Ruff lint/format, conflict-marker scanning and dashboard source/export/inventory/graph/selection checks at 360/736/1024 widths (26/58). [Workspace PR #1](https://github.com/haf330/WASEL-workspace/pull/1) records the reviewed integration; read its merged flag and merge SHA for final publication state. The application checkout stays at `ecb8765` and its main stays at `03fb2e6`; no paired application merge is included. New handoff text distinguishes this workspace PR from older pre-integration records. No claim of NLP accuracy or new visual browser QA is added.

## Preserve the Stage 2 span-grounding experiment — 2026-10-28

**Status:** preservation completed and verified; this completion record accompanies the reusable bundle. The standing policy and real packaging intention were committed first as `61eb158bd451dcd0dc7cdeba8891b69f91ee2307`. Read this bundle's enclosing commit and publication ref from Git. The experiment itself was already developed and reviewed in ignored `scratch/` under the owner's earlier scratch-only/no-tracked-edits instruction. This entry is not a retrospective pre-work reservation for that development. The current explicit request authorizes a tracked workspace record and commits.

**Starting checkpoints:** workspace `812af146bb31ecfc2ac457408b7a4c54a337e808`; application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`. Both checkouts are on `codex/order-review-confirmation` and clean. Keep both branches; do not change or commit application files. Workspace origin is `https://github.com/haf330/WASEL-workspace.git`. Both origins were fetched before packaging; the current workspace task branch matches its upstream. No merge of main or separately owned work is planned.

**Intended actions:**

1. Commit the standing instruction and this intention checkpoint.
2. Preserve the seven reusable experiment source/test/guide files under `experiments/stage2-span-grounding/`. Make their source discovery and commands portable to the standard two-repository workspace. Keep the original local scratch copies and all generated reports, input/schema exports, test temporary files and environments outside version control.
3. Verify the tracked copy against the unchanged application source. The previous scratch evidence was 366 passing tests, 42 full conversations plus 117 proper prefixes, and 12 detected deliberately wrong predictions. Re-run the copied version; do not assume relocation preserves behavior.
4. Update the workspace README, handoff and living documents to identify the experiment and its limits. It does not complete natural-language intake, summary interpretation, company integration, or Stage 1 live acceptance, and does not change dashboard completion counts.
5. Review and stage only the intended workspace paths, commit the verified bundle, and publish the current workspace task branch to its established private remote. Report actual commits and remaining gaps. No branch switching, application changes, external LLM calls or Google API calls.

**Verification boundary:** reference replay and mutation controls establish the offline contract/evaluator harness. They do not measure NLP accuracy. Independent linguistic review, held-out extractor predictions and verification of Makeen's complete published methodology remain future work.

**Completion evidence:** the tracked, relocated copy passes 366 tests, Ruff lint/format checks, all 159 reference snapshots and all 12 deliberately wrong-output controls on Python 3.12.10 / Pydantic 2.14.1 / pytest 9.1.1 against the unchanged application SHA above. The seven reusable files are in `experiments/stage2-span-grounding/`; portable entry points direct generated files to ignored `scratch/stage2-span-grounding/`. The workspace README, three living documents and handoff now describe the experiment without advancing product/dashboard completion. Both current branches and the application checkout remain unchanged. Publication is limited to the current workspace task branch; no main integration or teammate work is included.
