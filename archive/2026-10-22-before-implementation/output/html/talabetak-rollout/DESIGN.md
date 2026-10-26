---
name: Talabetak × WASEL phased rollout
description: One WASEL core connects digital coordination to cumulative operational reach.
colors:
  red: "#f62817"
  ink: "#1f1f1f"
  muted: "#575757"
  line: "#d7d7d7"
  wash: "#f5f5f5"
  white: "#fff"
  teal: "#00695f"
  deep: "#004b45"
  mint: "#e8f4f1"
  teal-line: "#609b93"
typography:
  display:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "42px"
    fontWeight: 700
    lineHeight: 1.13
    letterSpacing: "-0.03em"
  chapter:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "24px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  workflow-title:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "18px"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.01em"
  node-body:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "14px"
    lineHeight: 1.5
  scope-label:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1.3
  actor-label:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "11px"
    fontWeight: 700
    letterSpacing: "0.055em"
rounded:
  compact: "6px"
  node: "8px"
  scope: "9px"
  agent: "12px"
  badge: "5px"
components:
  workflow-node:
    backgroundColor: "{colors.wash}"
    textColor: "{colors.ink}"
    rounded: "{rounded.node}"
    padding: "17px 19px"
  scope-node:
    backgroundColor: "{colors.white}"
    textColor: "{colors.deep}"
    rounded: "{rounded.scope}"
    padding: "15px 17px"
  scope-node-hover:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.deep}"
  detail-node:
    backgroundColor: "{colors.wash}"
    rounded: "{rounded.node}"
    padding: "17px 19px"
  agent-marker:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.deep}"
    rounded: "{rounded.agent}"
    padding: "26px 15px"
  phase-tab-selected:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.deep}"
    padding: "14px 18px"
  operation-target:
    backgroundColor: "{colors.white}"
    textColor: "{colors.deep}"
    padding: "11px 13px"
  phase-badge:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.deep}"
    rounded: "{rounded.badge}"
    padding: "4px 7px"
  editor-primary:
    backgroundColor: "{colors.teal}"
    textColor: "{colors.white}"
    rounded: "{rounded.compact}"
    padding: "8px 12px"
---

# Design System: Talabetak × WASEL phased rollout

## Overview

**Creative North Star: "One core, widening operational reach"**

This exported-file proposal extends the original Talabetak identity with a WASEL coordination layer. Talabetak red and neutral workflow surfaces retain the company sequence. Teal and mint identify the one continuing WASEL core, its scopes and its connections. Arial stays the shared type family.

The dashboard adds a cumulative rollout lens to the editable vertical workflow. Phase 1 establishes digital coordination; Phase 2 extends the same core into operational handoffs. Its user-supplied topology describes a proposed architecture. Phase labels do not imply production integration or company approval.

**Key Characteristics:**
- Original Talabetak logo, red/gray identity and Arial.
- One mint WASEL core linked to input channels and operational targets.
- Cumulative phase selection with visible text and solid/dashed distinctions.
- Flat, thin-bordered surfaces and compact rounded corners.
- Inspectable scopes, complete workflow visibility and offline editing/export.

## Colors

The original red and gray company identity remains distinct from the teal/mint WASEL layer. Frontmatter values are normative and match the embedded stylesheet variables.

### Primary
- **Talabetak Red** (`red`): chapter numbers, sequence dots and operation stage numbers.

### Secondary
- **WASEL Teal** (`teal`): wordmark, active underlines, scope outlines and focus.
- **Deep WASEL Teal** (`deep`): readable text on mint panels and operation controls.
- **Mint Field** (`mint`): the core, selected phase, active scopes and supported actions.
- **Connection Teal** (`teal-line`): thin connectors, scope borders and module dividers.

### Neutral
- **Charcoal Ink** (`ink`): headings and primary reading text.
- **Reading Gray** (`muted`): secondary descriptions and inactive labels.
- **Divider Gray** (`line`): neutral borders and rules.
- **Workflow Wash** (`wash`): company nodes and subdued preview headings.
- **White Paper** (`white`): page, channel cards, operation controls and editor surfaces.

**The Identity Separation Rule.** Red identifies the company sequence. Teal and mint identify WASEL activity, connections and selected controls.

## Typography

**Display Font:** Arial, Helvetica, sans-serif.
**Body Font:** The same family.

Bold titles and compact labels preserve the inherited document character. Text remains primary; connectors support the labels.

### Hierarchy
- **Display:** inherited overview heading; desktop role is recorded in frontmatter, reducing to 36px and then 32px.
- **Chapter:** section headings; the dashboard heading uses the same 24px weight with a 1.25 line height.
- **Core title:** 29px, bold, 1.15 line height; adapts at responsive breakpoints.
- **Workflow title / scope label:** the inherited bold node and clickable-scope roles.
- **Body:** inherited 16px page text; node descriptions use the recorded 14px role. Dashboard support text is 12–14px with 1.4–1.6 line height.
- **Label:** dashboard tabs use bold 13px text; phase badges use bold 10px text. Labels scale with their responsive containers.

**The Template Type Rule.** Preserve Arial and its weight hierarchy across the inherited workflow and rollout extension.

## Layout

The shared centered container is 1280px wide with 40px side padding, expanding to 1380px at 1450px. The inherited introduction precedes the rollout dashboard; chapter navigation and the complete vertical workflow follow it.

The dashboard contains three phase tabs, an explanatory banner and a three-column architecture: input channels, one core and operation targets. Desktop column proportions are .86 / 1.2 / 1.1 with 48px gaps. Dashboard header and content use 28px side insets. This topology is specific to the supplied architecture.

At 1100px, insets and gaps tighten and core modules become one column. At 850px, the architecture stacks; channels and target groups form two columns, while core modules span four columns. At 580px, the third tab wraps to a full-width row, target groups stack and core modules form two columns. Connectors are recalculated from actual element bounds. The inherited workflow and detail/access panels retain their own responsive reflow.

Print removes phase controls and editor controls, uses a compact three-column architecture and retains color. Sticky regions become static in the inherited workflow. Reduced-motion mode stops connector animation, transitions and smooth scrolling.

## Elevation & Depth

Surfaces are flat with no shadows or gradients. White, gray and mint fields and thin borders establish hierarchy. Dashed borders and reduced opacity distinguish later-phase previews. Text repeats their phase, and hover/focus restores target legibility. The editor modal alone uses a translucent dark backdrop to separate its blocking state.

## Shapes

The inherited shape vocabulary uses compact, node, scope and agent radii from frontmatter. The dashboard and core use the agent radius; channel cards and target groups use the node radius. Phase badges use the smaller badge radius. Small red circles mark the company sequence. CSS chevrons and SVG paths supply connective geometry without icon fonts.

## Components

### Phase tabs

Three textual buttons form an accessible tablist. Selected tabs have a mint field, deep text and a teal bottom indicator. Hover shares the mint treatment. Focus is a teal 3px outline inset by 4px. Arrow keys, Home and End move and activate selection; one tab participates in the normal tab order.

### Architecture channels and continuing core

Channel cards use white surfaces and neutral outlines. Phase 1 channels use teal outlines; later channels use dashed outlines and reduced opacity in the initial view. The continuing core stays mint, with thin module dividers and a continuity statement. One core remains visible across phase modes.

### Operation targets and phase badges

Full-width text buttons sit in outlined phase groups. Stage numbers are red, labels deep teal and the chevron geometric. Hover uses mint. Phase 2 targets remain clickable in Phase 1, restoring opacity on hover/focus. Badges repeat phase information in both the vertical scope buttons and scope-detail headers. Their language changes from later preview to extension or foundation with selection.

**The Cumulative Phase Rule.** Phase 2 retains Phase 1 as its foundation. Phase selection changes emphasis; all company workflow steps remain visible.

### Workflow scopes and detail diagrams

Inherited white teal-outlined scope buttons connect company nodes to one WASEL rail. Mint marks hover/current scope; dashed discussion status retains text. Scope targets open existing details. Recipient preparation uses the driver-holder workflow step when its optional scope is absent; unavailable optional pickup-request scope is omitted. The underlying company steps stay intact. Details retain investigation, waiting, reassessment, handover and access limits, with return position and focus.

### Editor controls and fields

Editing remains explicit and off by default. Compact outlined buttons use teal hover; filled teal denotes primary save actions. Labeled white fields use neutral strokes, compact corners and a teal focus outline. Mobile fields use 16px text. Native modal forms retain focus behavior and unsaved-edit handling. Rollout target groups and badges refresh after editor rerenders. Downloaded HTML bundles the additive dashboard with the existing model, editor and local assets for offline round trips.

### Live job animations

The third view tab opens job demonstrations. Scope buttons and scope details provide direct entry points.
The view keeps Arial, neutral surfaces, red problem routes and teal/mint WASEL states.
Amber and a dashed outline identify waiting for a human reply; visible text repeats that state.
The heading stands alone without an eyebrow label.

Phase 1 and Phase 2 job groups use horizontally scrollable text selectors.
Selected jobs use mint, deep teal text and a teal border; focus uses a visible teal outline.
Each scope has its own minimal job graph. Twelve supplied jobs cover eleven topology families.
Custom scopes receive a four-node graph derived from their diagram heading overrides.

The bordered stage is 520px high, with a grid-backed SVG graph and a compact status strip.
The graph retains a 900px minimum width. Native horizontal panning preserves phone legibility.
Nodes use short titles of two to four words and badges of one to five words.
One caption below the graph explains each step in at most twelve words.
Phones receive condensed complete instructions without ellipsis.

White nodes indicate idle state; mint and teal indicate active work; check marks identify completion.
Moving packets and dashed connectors show transfer. Active nodes use a restrained ring pulse.
Waiting gates combine amber text, a pale amber field, dashed borders and a clock mark.
Manual controls, progress dots and clickable nodes navigate the four demonstration steps.
Autoplay advances every 2.2 seconds and pauses at human reply gates; choices resolve routing and cancellation.
Arrow keys change steps, Space toggles playback and Escape returns; Enter or Space activates focused nodes.
Reduced motion disables CSS animation and keeps packet positions static. Leaving the view stops playback.

Deep links use `#animation/<scope-id>` and preserve return navigation to workflow or scope details.
The additive animation module retains offline export and the inherited editor behavior.
The model, data, editor, editorStyle, logo and thirteen note sets remain unchanged.

## Do's and Don'ts

### Do:
- **Do** preserve the original logo, palette variables and Arial family.
- **Do** repeat phase and discussion status in visible text beside visual treatments.
- **Do** keep operation targets usable with keyboard focus and retain scope return behavior.
- **Do** recompute connector geometry after resize, content changes and printing.
- **Do** retain editor rerender and offline export behavior when extending this artifact.

### Don't:
- **Don't** imply that the proposed architecture is a live production integration.
- **Don't** hide company workflow steps to explain a rollout phase.
- **Don't** invent missing optional scopes or replace the authoritative model.
- **Don't** turn this user-supplied dashboard topology into a global rule for unrelated pages.
