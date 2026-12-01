# EECE 503P submission checklist

Inventory checked against app `8e4b603` and the November 30 course rubric. Pin the actual submission
commit when the team freezes it. Paths in the app column are relative to the WASEL app repository.

## Repository and evidence

| Required material | In the app repo | Still to hand over | Owner or decision |
| --- | --- | --- | --- |
| Full repository and setup | `README.md`, `uv.lock`, `.env.example`; the locked install and three walkthrough checks passed in an isolated app snapshot. | Pin the submission SHA and verify the instructor can access the private repo at that revision. | Team submission owner, to name. |
| Evaluation suite and tests | `src/wasel_runtime/evaluation/`, `src/wasel_runtime/evaluation/held_out.json`, `tests/`, `.github/workflows/checks.yml`. | Record the selected app revision, story set, scoring revision, and exact command alongside each reported evaluation. | Evaluation owner. |
| Results and metrics | `docs/report.md` §5 and §13 record Evaluation 1's aggregate comparison and run IDs. `docs/cost.md` records operating measures. | Include the [counts-only baseline table](../experiments/scorecard/runs/2026-11-30-evaluation-1/baselines-comparison.md). Provide the case-agent result record for `f54da6d7` through the agreed private handoff and assemble the files the report's `compare` command needs. Include any later evaluation only after the evaluation owner has recorded it. | `haf330` for the case-agent result handoff, per [team handoff](team_handoff.md). Evaluation owner for the comparison. |
| Traces and final state | `docs/tracing.md` explains the trace format. `docs/evaluation-evidence.md` documents the delivery-trigger regression and runnable checks. | Packaged 2026-11-30 in [course traces](../experiments/course-traces/README.md): a success (app `3daa7d4`) and a failure (app `4bd6595`, the dropped second number), each with traces, spans, final state and cost, plus the [recovery evidence](course-grader-recovery.md) as the offline technical failure. Checked for secrets; the team still decides whether to attach them. | Moustafa packaged them. Team to confirm before they go outside the team. |
| Failure and security analysis | `docs/failure-matrix.md` and `docs/threat-model.md`. | Link case-agent attack-story checks and final-state evidence once the evaluation owner has verified them. | Evaluation owner for findings. Report owner for the presentation of those findings. |
| Application-path report | `docs/report.md` is the draft; `docs/workflow-evidence.md` carries the self-contained September 2026 aggregates and anonymized cases for §1. | Resolve the remaining `[FINAL]` and `[TEAM]` items. Include the dataset/tuning workspace sources below as needed. | Moustafa drafted the report and workflow evidence. Team to confirm the final editor and included material. |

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
  agent. Use the [demo script and recorded fallback](course-demo-run-of-show.md). The instructor
  may try a fresh case, so rehearse the setup and how to reset it.
- **Individual defense.** Each member records one contribution, one decision they can explain,
  and the evidence and limitation behind it. A CI regression is optional bonus evidence if the
  team can show a specific failure CI caught.
