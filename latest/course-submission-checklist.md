# EECE 503P submission checklist

Inventory checked on 2026-12-02 against app `e8d6f48` (agent code as at `3ddaefb`, the frozen
submitted version) and `project rubric.pdf` (application path). Per-criterion evidence is in
[the rubric map](course_rubric_2026-11-30.md). Pin the actual submission commit when the team
freezes it. Paths in the app column are relative to the WASEL app repository.

## Repository and evidence

| Required material | In the app repo now | Still to hand over | Owner or decision |
| --- | --- | --- | --- |
| Full repository and setup | `README.md`, `uv.lock`, `.env.example`; CI green at `e8d6f48` (lint, format, tests, README examples, container check fixed). Hosting for the grader playground: `docs/hosting.md`, `deploy/azure/`, `scripts/deploy-azure.sh`. | Pin the submission SHA; confirm the instructor can open the private repo at it; put the hosted URL in the grader instructions once the VM is up. | Team submission owner, to name. Hosting session for the URL. |
| Evaluation suite and tests | `src/wasel_runtime/evaluation/`, `tests/`, `tests/integration/test_tools_state_interface.py` (7 `$0` real-interface fault/stale tests), `.github/workflows/checks.yml`; the `final` command for evaluation 2 (report §13). The fresh stories live in the workspace (`experiments/scorecard/fresh_held_out/`). | Decide delivery mechanism for sibling workspace sources (private-repo read access vs. extracted bundle). | Evaluation / submission owner (unassigned). |
| Results and metrics | Report §5: evaluation 2 (case agent 8/10 stories, 24/30 tries; baseline A 0/10, B 5/10; no safety failure) and evaluation 1 (9, 2, 5 of 18); `docs/cost.md`; `docs/evaluation-evidence.md` (conversation-free Evaluation 2 30-try outcome-and-check table). Workspace: tuning replay 47 of 55 (`case_agent_tuning_run_2.md`). | Private bundle prepared in ignored `scratch/reviewer-evidence/WASEL-private-reviewer-evidence.zip`. Give the reviewer the bundle and record their independent replay. | Team submission owner for delivery. |
| Traces and final state | `docs/tracing.md`; `docs/evaluation-evidence.md` (safety walkthrough, tuning failure walkthrough for `phone-label-wrong-nobody-answers`, and `$0` offline regression checks). Workspace [course traces](../experiments/course-traces/README.md): **case-agent** success (attack story, claimed refund stays unapplied) and failure (customer's availability never asked; case handed to staff), each with traces, spans, step log, final company state and cost, from tuning run `fc5f94e1`; the older investigator pair; [recovery evidence](course-grader-recovery.md). Checked for secrets 2026-12-02. | Team decides whether to attach the full workspace trace folders; report §7 and §10 can cite them. | Team to confirm before they go outside the team. |
| Failure and security analysis | `docs/failure-matrix.md`, `docs/threat-model.md`, `docs/tools-state-interface.md` (15-tool contracts, boundary errors, and 5-tier state scopes); report §6 and §9–§11 with evaluation 2 safety counts, self-contained consequence/severity grouping, record-backed fault attribution, additional-cases regression table, and remaining held-out failure frequencies. `docs/evaluation-evidence.md` links both inspectable tuning traces (safety and failure) and offline regression checks. | Decide whether to attach the full tuning trace export. | Team to confirm any additional attachment. |
| Application-path report | `docs/report.md` (Criterion 6 & submission sources updated at `79cdc91`; all `[TEAM]` markers resolved at `6f08aea`: submission sources inventory, Docker CI bug catch `c8344fc`, member full names and recovered primary technical decisions). | Check §12 test count at the final submission revision. Report §13 links the offline replay guide for both recovered case-agent exports. Confirm oral-defense choices if members prefer different topics from their recovered primary decisions. | Hassan Fawaz / Moustafa Jarjour (poster owner, demo presenter, and final submission SHA still unassigned). |

## Workspace sources to review for inclusion

- [September operational evaluation](research/september_operational_evaluation_2026-11-28.md) and
  [impact figures](research/presentation_impact_and_roi_2026-11-28.md) are the workspace originals
  behind `WASEL/docs/workflow-evidence.md` (aggregates and anonymized timelines already live in the
  app repo for Criterion 1).
- [Benchmark dataset](benchmark_dataset.md) supports story provenance, the split, and the pre-set
  decision rule. Include the sections relevant to the submitted evaluation.
- [Tuning run notes](case_agent_tuning_run_2.md) support the failure grouping and diagnosis. Pick
  the relevant tuning examples. Held-out result files can include conversations and need private
  handling. Attach a reviewed outcome-and-check export or provide the agreed reviewer access.

## Bring to the review

- **Poster.** Name the owner. Cover the branch workflow, the agent's authority boundary, one
  measured result, and one limitation.
- **Live demo or presentation.** Name the presenter and identify the exact demo revision and
  agent. The [demo script and recorded fallback](course-demo-run-of-show.md) use the frozen
  case agent. Verify hosted access once the URL is ready. The instructor may try a fresh
  case, so rehearse the reset and the local fallback.
- **Individual defense.** Each member records one contribution, one decision they can explain,
  and the evidence and limitation behind it. A CI regression is optional bonus evidence if the
  team can show a specific failure CI caught.
