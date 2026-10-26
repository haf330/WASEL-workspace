---
name: Talabetak × WASEL workflow explorer
description: A vertical company workflow with focused, inspectable scopes for one WASEL agent.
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
---

# Design System: Talabetak × WASEL workflow explorer

## Overview

**Creative North Star: "One workflow, focused points of action"**

This record applies only to this folder's built workflow explorer. The approved composition extends the original Talabetak visual world: the original logo, Arial, red, charcoal, white and light gray. Teal and mint distinguish one WASEL operations agent. It does not replace either brand's identity.

The overview is a vertical operation with intermediate clickable scope nodes and one agent alongside. Scope details occupy an in-page tab. Each detail view explains possible investigation, action, waiting, reassessment and handover, alongside access and limits. This is a static working proposal; the visual states describe discussion status and selected content.

**Key Characteristics:**
- Original Talabetak logo and Arial hierarchy.
- Gray company workflow with red sequence markers.
- Teal connections through focused scope buttons to one WASEL rail.
- Flat surfaces, thin rules and restrained rounded corners.
- In-page details with return position and focus preserved.

## Colors

The red and neutral company structure is paired with a distinct teal and mint assistance layer.

### Primary
- **Talabetak Red** (`red`): chapter numbers and the small markers beside workflow nodes.

### Secondary
- **WASEL Teal** (`teal`): wordmark, selected tabs, scope status, links and keyboard focus.
- **Deep WASEL Teal** (`deep`): text on mint agent surfaces and scope buttons.
- **Mint Field** (`mint`): agent marker, supported-action nodes, follow-up nodes and scope hover/selection.
- **Connection Teal** (`teal-line`): scope outlines, the agent spine and detail return loop.

### Neutral
- **Charcoal Ink** (`ink`): headings and primary text.
- **Reading Gray** (`muted`): descriptions, roles, secondary labels and explanatory notes.
- **Divider Gray** (`line`): rules, neutral outlines and workflow connectors.
- **Workflow Wash** (`wash`): workflow and detail node surfaces.
- **White Paper** (`white`): page, header, scope buttons and branch paths.

**The Identity Separation Rule.** Red belongs to the company sequence. Teal and mint identify WASEL scopes, connections and supported activity.

## Typography

**Display Font:** Arial, with Helvetica and sans-serif fallbacks.
**Body Font:** The same family.

The single-family hierarchy preserves the user-selected slide template identity. Bold titles carry meaning; small uppercase role labels identify the actual company actor. Detail diagrams use ordinary descriptive headings rather than repeated category eyebrows.

### Hierarchy
- **Display:** overview title; the WASEL line is teal. It reduces to 36px at the compact desktop breakpoint and 32px on phones.
- **Scope title:** 36px desktop, 32px at tablet widths and 29px on phones; charcoal, with a maximum width of 28ch.
- **Chapter:** numbered process sections, reducing to 22px and then 21px on narrower screens.
- **Workflow title:** compact bold node headings; descriptions use the shared node body role.
- **Scope label:** bold clickable capability name, with a smaller text status below.
- **Detail title:** 17px headings, reducing to 16px on phones. Investigation questions use a distinct bold 16px paragraph.
- **Actor label:** functional uppercase ownership labels within company nodes.

**The Template Type Rule.** Preserve Arial and clear weight hierarchy. The original template is the authority for this interface.

## Layout

Main content and header share a centered container with a maximum width of 1280px and 40px side padding. At 1450px and wider, the maximum becomes 1380px. The sticky header contains the original logo, proposal context, WASEL wordmark and view tabs. The introduction uses two columns, followed by chapter navigation.

The desktop map has a flexible workflow column, a 254px intermediate scope column and a 170px agent column. Workflow-to-scope gaps are 52px; the agent column sits 36px beyond the flow map. Thin horizontal teal connections pass through the scope buttons toward the single agent spine. The agent marker stays visible with a sticky top offset of 158px.

At 1100px and below, columns, gaps, padding and type tighten. At 850px and below, the agent marker disappears and a right-hand teal rail retains the relationship; the intro and detail/access layout stack. At 580px and below, scope buttons stack below their workflow node with short links to the rail, paired investigation/action paths stack, and access groups become a single column.

Details use a flexible operating diagram beside a 310px sticky access panel, narrowing to 270px before stacking. Diagram nodes and follow-up blocks generally cap at 540px. Scroll offsets account for the sticky header. Print removes tabs, chapter navigation and back controls, releases sticky panels and preserves colors.

## Elevation & Depth

There are no shadows or gradients. Depth comes from gray or mint tonal fields, white branch surfaces and thin borders. The sticky header is separated by a bottom rule. The agent marker uses a subtle green outline. Position conveys structure; elevation does not imply operational priority.

## Shapes

Company nodes and detail nodes use the shared node radius. Scope buttons use the slightly larger scope radius. Branch paths and status badges use the compact radius; the continuing agent marker uses the largest radius. Company sequence points are small red circles. Connector arrows and chevrons use CSS or SVG geometry, not icon fonts.

**The Status Redundancy Rule.** Solid scope outlines mean discussed; dashed outlines mean candidate scopes to review. Visible text repeats each status. Neither treatment means Talabetak approval.

## Components

### Workflow nodes and branches

Gray nodes pair actor, title and description. Manual setup uses a white outlined treatment. Vertical neutral lines connect the sequence. Branch paths use smaller white outlined containers with explicit labels and continuation links. Delivered, delayed and cancelled paths are separate outcomes, not sequential milestones. Return links scroll to the correct continuation and briefly tint its target.

### Focused scope buttons

White, teal-outlined buttons sit between the operation and agent rail. A bold scope name, discussion-status text and small geometric chevron explain the action. Candidate buttons use dashed outlines. Hover and the retained current scope use mint; focus uses a teal 3px outline with a 5px offset. Background and border transitions take 0.15s. Essential details do not depend on hover.

### Continuing agent marker

A mint sticky panel presents one WASEL agent. A teal dot, wordmark and short explanatory text connect all scopes to that one agent. On smaller screens the right rail preserves this relation without repeating an agent card.

### In-page tabs and return controls

Text tabs use a teal underline and bold teal text when selected. The overview stays mounted while a detail panel is open. Scope selection updates the detail tab label and location hash. Back controls, Escape and browser history restore overview position. The selected scope receives focus on return. Tabs support Left, Right, Home and End keys; a live announcement reports view changes. Back controls are simple underlined teal text.

### Operating diagrams

Neutral trigger, evidence and waiting nodes alternate with mint investigation and supported-action nodes. Branch labels state what supports each path. A dashed teal return loop connects the follow-up node back to investigation. The handover block uses a dashed neutral outline. Labels remain in text; connectors add structure. These are possible capabilities, not a required tool-call transcript.

### Access and limits

The side panel separates Read, Contact, Write or apply, and Outside this scope with thin rules and teal headings. A mint note lists what remains to confirm. It becomes a two-column group on tablets and one column on phones. The illustrative case and working-proposal footer stay subordinate to the operating diagram.

### Per-step meeting notes

Each workflow step has a compact Notes button beside its actor label, available with edit mode off. Its white surface, gray outline and gray label stay subordinate to the workflow. Hover and saved content use the existing mint surface and teal outline; a small dot and the accessible name also identify saved content. This state marks a local meeting annotation, not a WASEL capability or discussion status.

Notes opens the existing native modal with the step title, a labeled multiline field, Cancel and Save notes. The text appears only inside that modal. Cancel, Close and Escape discard the current unsaved text; closing restores focus to the step's Notes button. Save closes the modal, and reopening shows the saved text. Clearing the field and saving removes the note. Feedback states whether the note reached the project file or remains a browser draft.

The control keeps the inherited Arial, compact corners, teal focus outline and responsive sizing. Notes controls and feedback are hidden in print. Exported HTML embeds notes in its editable data while keeping their text out of the overview; hidden presentation does not make the exported text private.

## Do's and Don'ts

### Do:
- **Do** preserve the original Talabetak logo, Arial and red/neutral identity.
- **Do** connect each WASEL scope to its specific workflow point and the single continuing agent.
- **Do** repeat solid/dashed discussion status in visible text.
- **Do** retain keyboard access, mobile reflow, local resources and return scroll/focus.
- **Do** keep authority limits and unresolved evidence visible in each detail scope.

### Don't:
- **Don't** imply that discussed scopes are company-approved or connected to live systems.
- **Don't** turn distinct delivery outcomes into a single sequential path.
- **Don't** add repeated category eyebrows above already clear detail headings.
- **Don't** infer a requirement to contact people or apply an action in every case.
- **Don't** generalize this explorer's topology into a layout rule for unrelated screens.


## No-code editing extension

Edit mode is explicit and off by default. The header exposes one toggle; the editing toolbar and contextual stage, step and scope controls appear only while editing. Finish editing restores the clean presentation. Native modal forms protect unfinished edits and trap focus; Escape closes the form without leaving the scope view.

Forms use visible labels, matching accessible names, 16px mobile inputs, ordinary text areas for prose and one-item-per-line access lists. Stage/step controls reorder items. Decision-path editors choose destinations by their human titles, not identifiers. Scope diagrams support heading overrides, element visibility and added capability nodes. Standard node content remains editable as scope fields.

Use the established white/gray/teal surfaces. Filled teal identifies the main submit/save action; compact outlined controls provide editing and movement. Removal controls use a darker readable red and a reversible confirmation. No special canvas or raw code editor is introduced.

Persistence labels distinguish a browser draft from a project-file save. Save keeps previous-file backups and rejects stale project versions. An edit during an in-progress save remains a newer draft. Download HTML produces an editable, self-contained copy; backup import/export uses validated JSON.
