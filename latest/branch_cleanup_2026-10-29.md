# Branch consolidation — 2026-10-29

Owner requested a quick resolution to accumulated task branches. Pre-work intention `8621844` was committed before cleanup; initial workspace head was `737231562448261d86b7170f8bf77390658a5d9d`, application head `a6457100d38283cba47571f1814a358ac36608b0`. Both origins were refreshed. No product code, application main, worktree files or teammate work changed.

Remote branch counts: **9 -> 4 in each repository**. Remaining heads: `main`, `codex/confirmed-order-reconciliation`, `codex/single-order-intake` (workspace equivalent `codex/single-order-intake-discussion`), and `codex/stage1-live-verification`. Locally each repository now has main, the cumulative reconciliation branch, and the preserved teammate/source-price alias checked out in its independent worktree. Workspace local main was fast-forwarded to its already-published origin/main; no integration merge occurred.

Five obsolete remote labels were removed from each repository after publishing and verifying archive tags. Six local labels retired in workspace (including an obsolete architecture-review label), five in application. Clean historical review/submission checkouts were detached at their unchanged commits; all directories/files/ignored artifacts remain. No worktree was removed. All retired tips remain recoverable in published annotated tags. Every retired application tip is already included in main or the cumulative branch. The workspace review tip contains unique planning notes and was archived intact without being merged or discarded.

## Exact archive references

### Workspace

- `archive/2026-10-29/codex/fix-geography-utf8` -> `95be3ff19597faac24299bcfc047bd3e302dfa97` (included in retained history)
- `archive/2026-10-29/codex/fix-simulator-utf8` -> `9f3b1ef5bae8128f267063aa65c8df244096f63b` (included in retained history)
- `archive/2026-10-29/codex/shared-order-checking` -> `a271c295070301fe79bf15ce740462d690294817` (included in retained history)
- `archive/2026-10-29/codex/order-review-confirmation` -> `8d59e0ebc07e4419fd210b5d0babd1d0a5249a29` (unique planning history preserved)
- `archive/2026-10-29/codex/confirmed-order-submission` -> `774b5fa4c6bda18f1eb3c5ee7b666ce37ce392eb` (included in retained history)
- `archive/2026-10-29/codex/architecture-reconciliation-review` -> `d05d84739ef35cb11d516f8592adb9419b3ae210` (included in retained history)

### Application

- `archive/2026-10-29/codex/fix-geography-utf8` -> `fff658228075a19a6a8eed8f260cf6f6c3f21e1f` (included in retained history)
- `archive/2026-10-29/codex/fix-simulator-utf8` -> `7e3f0ca73adcbe3ec94da9516aa6b2392c1e841b` (included in retained history)
- `archive/2026-10-29/codex/shared-order-checking` -> `03fb2e61510b744e8efb06b73d97ce790b79d8c0` (included in retained history)
- `archive/2026-10-29/codex/order-review-confirmation` -> `ecb8765cc93ee2f8f47bdd1c3128f9fdc7af55cf` (included in retained history)
- `archive/2026-10-29/codex/confirmed-order-submission` -> `2b5b182cc5e1a1a87e67841e33115112f022546c` (included in retained history)

## Recovery and future work

To recover a historical branch when needed, use `git branch <desired-name> archive/2026-10-29/<old-branch>` in its repository. This creates a label at the preserved commit; no file restoration or force push is required.

Reuse the cumulative branch for this owner's sequential work. New product scope still needs the existing decision/reservation process. Integration of the cumulative order work with intake/main remains separate; cleanup does not claim combined behavior was tested. The previously verified application remains at `a6457100d38283cba47571f1814a358ac36608b0`; no new application test run was needed for ref-only cleanup. Verify refs, archive SHA equality, working-tree cleanliness and staged documentation whitespace instead.
