# Team handoff

## Current shared application checkpoint — 2026-10-26

- Application repository: `haf330/WASEL`, shared branch `main`.
- Reviewed application commit: `51a9afb9ed18c7e7c10e5cf6173972de1f86f6e7` — initial verified core contracts and tests.
- Workspace repository: `haf330/WASEL-workspace`, shared branch `main`. Read its actual checkout SHA with `git rev-parse HEAD`; this file does not contain its own commit's future SHA.
- Implemented: complete order, geographic result, case/confirmation/submission, account-context, company-validation, creation and specific-creation lookup records/interfaces. See the three living documents and code for exact scope.
- Latest application verification: 465 tests, Ruff lint/formatting and all eight README Python examples pass. The setup task reran these checks on 2026-10-26. These are contract tests with synthetic facts; no real company/LLM behavior is exercised.
- Dashboard: 8 of 44 whole-project items complete. Contracts are separate from unimplemented execution.
- No company adapter, authentication enforcement, persistence, intake, geographic reasoning, actual lookup, retries, agent tools or recovery workflow exists.
- T001 and external company questions remain open. Geographic compatibility, current company authorization, correlation, definitive noncreation evidence, idempotency and safe retries are not established by records or tests.

## Active product increments

Map readability revision — 2026-10-26: replaced the learning map's initial layout with **Order & case**, **Company boundary**, and **Every definition**. Default views are readable diagrams; exact fields/functions/source expand on selection. Full inventory and application checkpoint `51a9afb` are unchanged. Verified desktop/narrow layouts, node navigation, every definition and browser error logs. No product behavior, decisions or dashboard scope changed.

Documentation-only learning map — 2026-10-26: `latest/system-map/wasel-system-map.html` and rendered `preview.html` explain the existing application checkpoint; `reference.md` holds full diagrams/text, and `generate.py` rebuilds the source inventory. Coverage: 15 Python files, 38 classes (18 records, four ports, 12 enums, four private bases), 111 fields, 46 enum members, 58 functions/methods/factories, 17 module values. Static extraction and runtime-schema comparisons pass; 465 existing tests pass; browser interaction and responsive checks pass. Source and future behavior are separated. This documentation task reserves no product increment, needs no application commit, and marks no product feature complete. Existing external gaps and the 8/44 dashboard remain unchanged. Reviewed all three living documents and the product README. Workspace publishing uses the commit containing this handoff; read its actual SHA from Git.

Authorization — 2026-10-26: after settling the geographic essentials and directing that the existing staged plan continue, the workspace owner said "ok implement what needs to be implemented if any". The reservation below covers Stage 0 geographic request/company-snapshot records, deterministic result checks and one resolution interface. It does not claim or authorize a particular model/provider, live geographic reasoning, external integration or intake workflow.

Discussion update — 2026-10-26: the workspace owner accepted returning only the existing `GeoResolution`, supplying applicable company definitions/assignments as a snapshot, and allowing evidence gathering through a replaceable dependency. See `core_order_intake_discussion.md`, "Geographic-resolution operation discussion". Remaining assumptions are being discussed; snapshot/provider contracts and product implementation are not authorized or complete. Application checkpoint and dashboard count are unchanged.

Geographic essentials follow-up — 2026-10-26: the same ledger records accepted answers to the 16-question questionnaire, including follow-up explanations for 6, 7, 8 and 11. Missing/unusable map links do not prevent resolution when other information is clear; the LLM judges available evidence case by case and intake asks for intended-destination clarification when needed. Routing without authoritative assignments remains unresolved/nonblocking. Country omission uses the already accepted merchant/company deployment defaults (initially delivery country `LB`), without a hardcoded core fallback. Exact schemas, execution dependencies/limits/evaluation and company evidence remain open. No product implementation is authorized, reserved or marked complete.

| Owner | Scope | Application branch/base SHA | Workspace branch/base SHA | State / next action |
| --- | --- | --- | --- | --- |
| Codex (geographic discussion chat) | Stage 0 geographic operation contract: supplied company-area snapshot, request, result consistency/assignment checks, async interface, tests/docs/dashboard | `main` / `51a9afb9ed18c7e7c10e5cf6173972de1f86f6e7` | `main` / `2d4494551aeac17c64765f03884e5907a50be767` | Reserved; publish this reservation before application edits. Reasoning/provider execution remains Stage 1 work. |

Replace the empty row when reserving work. Keep unrelated active rows intact. Accepted answers belong in the relevant decision ledger; link them here rather than duplicating the full decisions.

## Workspace setup and cleanup

The workspace owner approved the separate private workspace repository, consistent assumption-checking process, teammate sharing and reversible cleanup on 2026-10-26. Root `AGENTS.md` and `latest/` are authoritative. The old `transfer/` contents were compared against the originals: all nine latest files and all 281 archive files matched (ignoring OS metadata). Duplicate transfer material and the ZIP are preserved in excluded local backup `archive/local-only/2026-10-26-workspace-setup/`.

The legacy parent repository's metadata, refs and local diffs are preserved there separately; it had five commits on its historical default branch. The new workspace repository starts with fresh history. The application repository, tracked files and commit were preserved. One historical course PDF was renamed to a portable filename without changing bytes; the backup move manifest records its old path. Local backups, credentials, machine/session files, caches and archived temporary previews are excluded from the shared repository.

Sharing checkpoint — 2026-10-26: GitHub confirms the workspace repository is private. A write-access invitation was issued to `MoustafaJarjour`, whose account was matched to the supplied email and the existing WASEL collaborator list. The invitation is pending acceptance at the latest check. Application access is unchanged. This is not confirmation that the teammate has accepted, cloned or synchronized anything; check GitHub and both checkout refs when taking over. No application permission or branch policy is changed by workspace setup.
