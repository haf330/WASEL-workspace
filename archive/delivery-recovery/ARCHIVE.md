# Delivery-recovery design archive

**Archived on 1 October 2026** when the active project changed to [Shipment Operations Desk](../../README.md).

This folder preserves the 13 original working-tree files byte-for-byte: the prior README and glossary, seven design documents, two architectural decisions, the poster generator and its A0 PDF. [manifest.json](manifest.json) records original relative paths, sizes and SHA256 digests. The snapshot includes the existing uncommitted design; it was not reconstructed from Git or reset to an earlier commit.

## Read the previous design

- [Original overview](README.md)
- [Functional model](docs/functional_model.md)
- [System discussion](docs/system_diagram_discussion.md)
- [Recovery agent design](docs/agent_design.md)
- [Technology proposal](docs/tech_stack_proposal.md)
- [Workflow maps](docs/workflow_maps.md)
- [Design defense brief](docs/design_brief.md)
- [Evaluation plan](docs/evaluation_plan.md)
- [Domain language](CONTEXT.md)
- [State decision](docs/adr/0001-durable-incident-state.md)
- [Recovery-plan decision](docs/adr/0002-agent-builds-validated-recovery-plans.md)
- [A0 poster](output/pdf/agentic_delivery_recovery_a0_draft.pdf)
- [Poster generator](scripts/build_delivery_recovery_poster.py)

Original files have not been edited to fix cross-links: some references in the original README assume its former repository-root location. The course PDF and earlier concept archives remain shared inputs at the project root.

## What was carried forward

Durable operational history, event/deadline wakeups, narrow typed tools, actor checks, idempotent effects, targeted clarification, exact-version approvals, uncertainty around travel estimates, evidence-based physical outcomes and bounded human takeover.

## What changed

The active design now maintains ordinary shipment work as well as exceptions, using proposed progress, coordination and evidence specialists with Jev routing. The old single breakdown incident, 40-driver assumption, parcel-level transfer batches, custody scanning and delivered-item return pickup are retained here as history rather than required MVP scope.

To revisit this concept, copy its files into a separate working area. Do not overwrite the current specification or treat the original poster as the current project.
