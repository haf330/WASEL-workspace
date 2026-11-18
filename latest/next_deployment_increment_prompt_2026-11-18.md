# Next WASEL increment — deployment recovery (S2c)

Continue from the WASEL workspace root. Read `AGENTS.md`, the workflow and
handoff, the three living docs, and the S2b decisions in
`latest/service_architecture_plan.md`. Check both Git trees and fast-forward
both mains. The prompt was drafted from app `7f9be32` and workspace `af6f58e`.
Recheck scope and ownership against the latest handoff before editing.

Record and commit a short intention before substantive work. Reserve the app
scope in the handoff and push the reservation before implementation. Record my
accepted choices in the deployment ledger before changing app code. M126
already records a coordination decision. Use the next free number if a
numbered ledger entry is needed.

## Confirm scope with me

These are three recommendations. Treat any explicit approvals already in the
session or ledger as settled, and ask only about choices still open.

1. **Verify and restore backups.** Have `db-backup` write a versioned manifest
   after the complete backup succeeds. Record database roles, relative file
   paths, sizes, checksums, and enough schema information to select a matching
   app image. Make `db-backup-verify` check the whole set offline, including
   SQLite integrity. Have `db-restore` require an explicit backup and stopped
   writers. Validate every file before touching current data. Resolve restore
   targets from trusted settings by role. Reject unsafe paths and incompatible
   sets. Stage replacements, preserve current data for recovery, and handle
   SQLite journal/WAL files so stale state cannot be replayed. If a restore
   fails partway, roll back or report exactly what must be recovered. Defer
   automatic pruning.
2. **Prepare optional company settings.** Forward `WASEL_COMPANY_TOKEN` in
   Compose and add a commented `[service.company_connection]` example using
   the current SV53 settings. Keep simulation the default. Coordinate with
   the owner of the Frinzo and company adapters before touching overlapping
   files or contracts.
3. **Write and drill the VPS runbook.** Cover `.env`, pinned images, persistent
   storage, Caddy TLS, SSH-only `/operations`, health checks, and off-VPS
   backup export. For an upgrade, stop all writers, take and verify a recovery
   backup, run explicit `db-upgrade` with the new image, then start and check
   health. For rollback, restore the matching backup and old image as a pair.
   Explain that online copies are consistent per database and can reflect
   different moments across the set. Leave VPS provisioning and real company
   and Frinzo connections for later.

## Checks and handoff

- Use synthetic SQLite data to drill backup, verification, upgrade, and restore
  with the old app version. Verify restored records and the schema. Cover
  corrupt or missing files, unsafe paths, incompatible destinations, and
  interrupted replacement. Check that refused restores leave current data
  intact. Verify that Compose works with the company token unset.
- Check the S2b container CI result. Run the affected tests, lint, README
  examples and relevant container smoke checks. Report any unavailable checks.
  Update the product docs and affected living docs and dashboard using the
  evidence from this increment.
- This increment should need zero model calls. Ask before any live model call
  and give the call count and rough cost. Run one at a time. Run the big bench
  only if I ask. In any play, quote every agent message word for word. Keep
  fixes general.
- Keep living-doc entries short and avoid duplicates. Commit in my name only,
  with no co-author or generated-with lines. Run checks first, commit app and
  workspace separately, then push app followed by workspace. Verify both refs.
  After each step, tell me what happened, why, and what comes next in plain words.
