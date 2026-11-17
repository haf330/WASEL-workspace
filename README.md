# WASEL shared workspace

## Current unified main — 2026-10-30

Both completed intake and reconciliation histories are integrated and published on
main in both repositories; application `01c419a` is published with the optional confirmed-intake submission
connection and bilingual merchant outcome replies. The local playground remains
review-only unless its composition supplies a submitter. Sequential work now targets
main directly; see AGENTS.md and team_workflow.md. Verification: 1,364 offline tests,
Ruff and eleven README examples pass; dashboard 30/62 is regenerated and checked.
[Current handoff](latest/team_handoff.md) and [integration record](latest/intake_submission_integration.md)
identify repository pairing, publication/retirement status and limits. Older dated
checkpoint and branch statements below remain historical evidence.


## Trying the service locally

The application's single service serves its own test chat on this machine. From `WASEL/`,
with the model key in the ignored `WASEL/.env` (paid model calls):

```sh
WASEL_CHANNEL_SECRET=<16+ characters> uv run python -m wasel_runtime --settings examples/simulator.toml serve --test-chat --credentials-file .env
```

Then open `http://127.0.0.1:<service.port>/test-chat` (and `/operations`). The repeatable
connected run is in [experiments/service-acceptance](experiments/service-acceptance/README.md).
The older intake playground and the CP1 checkpoint runner were retired on 2026-11-17 to
[archive/2026-11-17-retired-test-tools](archive/2026-11-17-retired-test-tools/README.md).

This private [WASEL-workspace](https://github.com/haf330/WASEL-workspace) repository is the shared source of truth for planning, accepted decisions and coding-agent instructions. The application has its own private [WASEL](https://github.com/haf330/WASEL) repository and history.

- `AGENTS.md` — shared instructions for design discussion, assumptions, implementation, verification and Git work.
- `latest/Architecture.md`, `latest/implementation_plan.md`, `latest/repo_structure.md` — living documents that distinguish current behavior from proposals.
- `latest/team_workflow.md` — session start, task ownership and two-repository publishing protocol.
- `latest/team_handoff.md` — current application checkpoint, active work, verification and remaining gaps.
- `latest/confirmed_order_submission_increment.md` — accepted one-attempt submission contract and scoped implementation, with durable no-resend ownership and deferred lookup/reconciliation execution. See the handoff for exact task SHAs and verification.
- `latest/saved_found_application_increment.md` — explicit local application of saved found/conflict evidence, verification and simplicity review; existing SQLite transactions and reconciliation contracts, with no new recovery infrastructure.
- `latest/workspace_intentions.md` — committed task intentions and completion records, including scratch experiments and planning-only work. The owner requires at least this workspace record for substantive work.
- [Stage 2 span-grounding experiment](experiments/stage2-span-grounding/README.md) — reusable offline prototype, synthetic reference cases, tests and candidate evaluator. Generated reports, exports, environments and temporary files remain ignored under `scratch/`; this experiment is not product runtime code or evidence of NLP accuracy.
- `latest/core_order_intake_discussion.md` — accepted core-flow and contract decisions; `latest/questions_for_talabetak.md` keeps unverified company questions open.
- `latest/implementation-progress-source.html` and `latest/implementation_progress.html` — editable progress source and rendered standalone view. The map covers the whole project; contracts and execution are separate items.
- `latest/system-map/wasel-system-map.html` — interactive source-backed connection map. `reference.md` provides the complete text inventory and Mermaid diagrams; `guide.md`, `template.html`, and `generate.py` maintain the map. `preview.html` is the rendered standalone view.
- `archive/` — historical reference material. It is not the current specification. Machine-local migration backups and archived temporary previews are excluded from Git.
- [Archived architecture insights](archive/future-considerations/2026-10-27-architecture-insights.md) — selected ideas for optional future consideration; no change to the current plan, accepted decisions or task workflow.
- `WASEL/` — local application checkout, ignored by this workspace repository. Application code, tests, runtime prompts/configuration and product documentation belong there. It is not a submodule or subtree.

## Teammate setup

Accept GitHub access to both private repositories, then clone them as follows. Choose your own local parent directory; no developer-specific absolute path is required.

```sh
git clone https://github.com/haf330/WASEL-workspace.git WASEL-workspace
git clone https://github.com/haf330/WASEL.git WASEL-workspace/WASEL
cd WASEL-workspace
```

Open this workspace root in your coding tool. Start the agent with:

```text
Read AGENTS.md, latest/team_workflow.md and latest/team_handoff.md first.
Synchronize both repositories safely and state the commit IDs being used.
Inspect the living documents and relevant code/tests. For unsettled behavior,
explain the contract and resolve meaningful assumptions before implementation.
Preserve accepted decisions and existing work; implement only the agreed increment.
```

Follow `latest/team_workflow.md` for subsequent updates. GitHub sharing is not automatic live synchronization: both agents must fetch/pull at safe boundaries and reread changed decisions. Agent instructions do not technically prevent someone from bypassing the process. No CI, protected branch or required peer review is configured by this setup.

## Local cleanup and history

The existing checkout was made authoritative on 2026-10-26. Identical `transfer/` copies and `transfer.zip`, local agent/cache artifacts, and legacy parent Git metadata were moved reversibly into `archive/local-only/2026-10-26-workspace-setup/`. That local-only directory is ignored and is not uploaded. It includes original hashes, the legacy staged/unstaged diffs, refs and the move manifest. No legacy history was published into this new repository.

The application repository was not moved or changed by workspace setup. Its initial verified commit remains `51a9afb`; current application status and future handoffs belong in `latest/team_handoff.md`. Do not resume editing exported transfer copies or share either repository's `.git` directory through folder synchronization.
