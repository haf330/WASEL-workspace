# EECE 503P submission checklist

Inventory checked on 2026-12-03 against app `39fec57` docs (evaluated agent frozen as at
`3ddaefb`; the hosted app runs the later tuned agent on `production` `984e12c` /
`release-2026-12-03-3`) and
`project rubric.pdf` (application path). Per-criterion evidence is in
[the rubric map](course_rubric_2026-11-30.md). Pin the actual submission commit when the team
freezes it. Paths in the app column are relative to the WASEL app repository.

## Repository and evidence

| Required material | In the app repo now | Still to hand over | Owner or decision |
| --- | --- | --- | --- |
| Full repository and setup | `README.md`, `uv.lock`, `.env.example`; CI green (`checks.yml`, `security.yml`). Hosted grader playground URL (`https://wasel-demo.denmarkeast.cloudapp.azure.com/operations/playground`, `production` `984e12c`) is in `README.md`, `docs/report.md` §13, and [the demo run of show](course-demo-run-of-show.md); hosting docs in `docs/hosting.md`, `deploy/azure/`, `scripts/deploy-azure.sh`. | Pin the submission SHA; confirm the instructor can open the private repo at it; smoke-verify hosted grader access and Chapter 1. | Team submission owner, to name. |
| Evaluation suite and tests | `src/wasel_runtime/evaluation/`, `evaluation/sealed_stories/` (moved into the app at `c13fc9e`), `evaluation/hand_grades/`, `tests/`, `tests/integration/test_tools_state_interface.py` (7 `$0` real-interface fault/stale tests), `.github/workflows/checks.yml`, `.github/workflows/release.yml`; the `final` command for evaluation 2 (report §13). | Decide delivery mechanism for sibling workspace sources (private-repo read access vs. extracted bundle) for deeper tuning/metric audit. | Evaluation / submission owner (unassigned). |
| Results and metrics | Report §5: evaluation 2 (case agent 8/10 stories, 24/30 tries; baseline A 0/10, B 5/10; no safety failure), evaluation 1 (9, 2, 5 of 18), C9 tuning metrics (`fa80d29f`, `fc5f94e1`), and the release gate scores on the sealed stories (live `release-2026-12-03-3`: code 26/30, judge 76%, 0 safety fails; first release 24/30, 65%); `docs/cost.md`; `docs/evaluation-evidence.md`. Workspace: `experiments/course-metrics/`, `latest/case_agent_tuning_run_2.md`. | Private bundle prepared in ignored `scratch/reviewer-evidence/WASEL-private-reviewer-evidence.zip`. Give the reviewer the bundle and record their independent replay (`docs/reviewer-replay.md`). | Team submission owner for delivery. |
| Traces and final state | `docs/tracing.md`; `docs/evaluation-evidence.md` (safety walkthrough, tuning failure walkthrough for `phone-label-wrong-nobody-answers`, and `$0` offline regression checks). Workspace [course traces](../experiments/course-traces/README.md): **case-agent** success (attack story, claimed refund stays unapplied) and failure (customer's availability never asked; case handed to staff), each with traces, spans, step log, final company state and cost, from tuning run `fc5f94e1`; the older investigator pair; [recovery evidence](course-grader-recovery.md). Checked for secrets 2026-12-02. | Team decides whether to attach the full workspace trace folders; report §7 and §10 cite them. | Team to confirm before they go outside the team. |
| Failure and security analysis | `docs/failure-matrix.md`, `docs/threat-model.md`, `docs/tools-state-interface.md` (15-tool contracts, boundary errors, and 5-tier state scopes); report §6 and §9–§11 with evaluation 2 safety counts, 6 frozen-agent model-attack plays (`3dced4ba`), `system-down-when-watch-due` recovery checks, self-contained consequence/severity grouping, record-backed fault attribution, additional-cases regression table, and remaining held-out failure frequencies. | Decide whether to attach the full tuning trace export. | Team to confirm any additional attachment. |
| Application-path report | `docs/report.md` (updated at `78c8f7e` for Criterion 3, 4, 5, 7, 9, 10, 12, and 13 evidence; at `39fec57` for the three releases, §12 count `3,734` at `984e12c`, and the hosted agent; all `[TEAM]` markers resolved at `6f08aea`). | Re-check §12 test count only if code/tests change before the pinned submission SHA. Confirm oral-defense choices if members prefer different topics from their recovered primary decisions. | Hassan Fawaz / Moustafa Jarjour (poster owner, demo presenter, and final submission SHA still unassigned). |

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

### Keep the hosted Playground available for grading

- Confirm the grading window and name an operator who can restore service. The recommended setup
  is a dedicated team OpenRouter key on Azure, with a spending cap, sufficient account credits,
  and an expiry after the window plus a buffer. The grader uses the WASEL sign-in link and account.
  The paste-only **OpenRouter key** panel on `main` also supports grader billing. Check that the
  hosted release includes it before telling graders to use it. The key stays in server memory
  for the session and is cleared at sign-out, expiry, or restart.
- Confirm Azure subscription funding, VM uptime, HTTPS, and instructor access to the pinned private
  repository. Check the exact sign-in URL in a clean browser. Then run one live model-backed turn in
  New order and one in A late parcel. On `main`, `/health` also probes the demo key and returns
  HTTP 503 when the probe fails. Verify that behavior after releasing the change. Both product
  flows must work with the actual hosted credential.
- The VM's `~/wasel/.env` supplies `OPENROUTER_API_KEY` to the WASEL container. A team operator
  rotates it before grading and recreates the WASEL container so it reads the new environment.
  Preserve the released image, database volume, `WASEL_CHANNEL_SECRET`, and `WASEL_SESSION_SECRET`.
  Follow the team's host-change agreement. Check account credits as well as the key limit. The
  GitHub Release workflow uses a separate key setting, which matters if a paid release gate has
  to run before grading.
- **Inspect a recorded run** is available when the site works and live model calls fail. Include the
  repository evidence in the handoff for an Azure or sign-in outage. The hosted simulator needs no
  Talabetak, WhatsApp, or Google Maps credential. Langfuse and Grafana are optional monitoring.

- **Poster.** Name the owner. Cover the branch workflow, the agent's authority boundary, one
  measured result, and one limitation.
- **Live demo or presentation.** Name the presenter and identify the exact demo revision and
  agent. The [demo script and recorded fallback](course-demo-run-of-show.md) use the frozen
  case agent. Verify hosted access once the URL is ready. The instructor may try a fresh
  case, so rehearse the reset and the local fallback.
- **Individual defense.** Each member records one contribution, one decision they can explain,
  and the evidence and limitation behind it. A CI regression is optional bonus evidence if the
  team can show a specific failure CI caught.
