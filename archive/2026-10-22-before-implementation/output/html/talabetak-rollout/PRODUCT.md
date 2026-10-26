# Talabetak × WASEL phased rollout dashboard

## Platform and purpose

Self-contained HTML/CSS/JavaScript proposal for Hassan and Talabetak’s meeting participants. The existing editable vertical workflow remains authoritative. A dashboard between the introduction and chapter navigation shows how one WASEL core connects channels to operations in two cumulative rollout phases.

## Confirmed user constraints

- Preserve the exact base64 logo, original color variables and Arial/Helvetica/sans-serif typography.
- Preserve model, data, editor and editorStyle script/style bodies exactly. Extend the existing style and app assets additively so the unchanged exporter bundles them offline.
- Phase 1 covers intake, order data, routing, delays and cancellation approvals. Phase 2 adds pickup requests when available, pickup issues, warehouse evidence, transfers, dispatch, recipient preparation and returns.
- Phase 1 is selected initially. Phase 2 retains Phase 1 as its foundation. All Workflow Steps clears preview dimming. All 21 Talabetak operational steps remain visible in every mode.
- Scope nodes open existing details; recipient preparation falls back to driver-holder when its optional scope is absent. The active source is the newer talabetak-wasel-workflow (2).html, recovered after the named unnumbered file proved to be an older version. It has twelve scopes, including pickup_req and recipient_prep, and thirteen sets of meeting notes. Preserve these notes and the notes-capable editor during future upgrades.
- The architecture and ROI language are the user’s proposed plan. No operational access or production integration exists in this file.

## Existing visual authority

The original Downloads HTML, with the established Talabetak red/neutral company workflow and WASEL teal/mint. Extending an established page with a user-specified arrangement requires no new design direction or comp approval.

## Validation

Use the unchanged embedded schema validator. Browser checks cover cumulative phase state, navigation, keyboard controls, editor rerenders, offline export and re-export, 1440/850/390px layouts and print. Preservation checks compare protected embedded assets and logo bytes against the backed-up source.

## Notes recovery

The rollout was initially built on an older export without notes controls or note data. Rebuilds now accept an explicit source path. The recovery regression compares all thirteen note sets and protected data/editor assets with the newer export, opens each note in the browser, and verifies offline export. Backups retain both source versions.

## Live job animations

A third main tab and per-scope play buttons open a dedicated animation view. Twelve existing jobs use eleven distinct topology families (pickup intake and pickup follow-up share the requested radar family). Nodes contain short titles and values; a separate caption has at most twelve words. Four-step demos support manual navigation, 2.2-second autoplay, click-to-step, keyboard shortcuts, waiting gates and routing/cancellation choices. They use illustrative data and do not call Talabetak or send messages.

Custom scopes receive a four-node graph using their diagram heading overrides. SVG packets and pulses stop when paused or leaving the view; reduced-motion users receive static packet positions. On narrow screens the fixed graph can pan horizontally to preserve legible node text. Animation deep links use #animation/<scope-id>. Exports normalize stale animation visibility before startup and embed the complete module and styles into the existing app/style assets. The thirteen note sets, model, data, editor, editorStyle and base64 logo are unchanged from the notes-restored source.
