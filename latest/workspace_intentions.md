# Workspace intentions

## Standing instruction — 2026-10-28

The owner requested: "always at least commit intentions in workspace" and "commit workspace what you think should be committed". Record and commit intentions for substantive work, including scratch experiments and planning-only tasks. Preserve the difference between an intention, completed work, verified work and published work. `AGENTS.md` and `team_workflow.md` carry the standing rule.

## Preserve the Stage 2 span-grounding experiment — 2026-10-28

**Status:** intention recorded now; packaging, verification and publication are pending. The experiment itself was already developed and reviewed in ignored `scratch/` under the owner's earlier scratch-only/no-tracked-edits instruction. This entry is not a retrospective pre-work reservation for that development. The current explicit request authorizes a tracked workspace record and commits.

**Starting checkpoints:** workspace `812af146bb31ecfc2ac457408b7a4c54a337e808`; application `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf`. Both checkouts are on `codex/order-review-confirmation` and clean. Keep both branches; do not change or commit application files. Workspace origin is `https://github.com/haf330/WASEL-workspace.git`. Both origins were fetched before packaging; the current workspace task branch matches its upstream. No merge of main or separately owned work is planned.

**Intended actions:**

1. Commit the standing instruction and this intention checkpoint.
2. Preserve the seven reusable experiment source/test/guide files under `experiments/stage2-span-grounding/`. Make their source discovery and commands portable to the standard two-repository workspace. Keep the original local scratch copies and all generated reports, input/schema exports, test temporary files and environments outside version control.
3. Verify the tracked copy against the unchanged application source. The previous scratch evidence was 366 passing tests, 42 full conversations plus 117 proper prefixes, and 12 detected deliberately wrong predictions. Re-run the copied version; do not assume relocation preserves behavior.
4. Update the workspace README, handoff and living documents to identify the experiment and its limits. It does not complete natural-language intake, summary interpretation, company integration, or Stage 1 live acceptance, and does not change dashboard completion counts.
5. Review and stage only the intended workspace paths, commit the verified bundle, and publish the current workspace task branch to its established private remote. Report actual commits and remaining gaps. No branch switching, application changes, external LLM calls or Google API calls.

**Verification boundary:** reference replay and mutation controls establish the offline contract/evaluator harness. They do not measure NLP accuracy. Independent linguistic review, held-out extractor predictions and verification of Makeen's complete published methodology remain future work.
