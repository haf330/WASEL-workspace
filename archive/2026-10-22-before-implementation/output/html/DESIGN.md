---
name: Talabetak × Wasel explainer
description: Scoped visual system for the standalone animated concept explainer.
colors:
  paper: "#f4f1ea"
  surface: "#fcfaf6"
  ink: "#232b32"
  muted: "#626761"
  line: "#d5d1c8"
  orange: "#b94d25"
  orange-soft: "#fae8de"
  green: "#176e60"
  green-soft: "#e0eee6"
  blue: "#375b8b"
  red: "#aa3541"
typography:
  body:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "15px"
    lineHeight: 1.5
rounded:
  control: "7px"
  node: "12px"
spacing:
  compact: "8px"
  standard: "12px"
  section: "16px"
  wide: "24px"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.surface}"
    rounded: "{rounded.control}"
    padding: "9px 12px"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "9px 12px"
  operation-node:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.node}"
    padding: "12px 14px"
---

# Design System: Talabetak × Wasel explainer

## Overview

**Creative North Star: "An operation in motion"**

This document applies only to `talabetak-wasel.html` in this directory. It records the built explainer, not a design system for the Wasel product. The paper, charcoal and burnt orange extend the existing project poster; green distinguishes the proposed integration. Product boundaries follow `../../README.md`.

The standalone HTML uses inline CSS, JavaScript and SVG with local font fallbacks. Playback works offline. External reference links require a connection. The diagram presents synthetic exchanges and makes official records, proposed actions and physical confirmations distinguishable.

**Key Characteristics:**
- Warm paper with restrained semantic accents.
- Flat operational diagram with inspectable participants.
- User-controlled motion and an explicit static stepping path.

## Colors

Warm neutrals carry the page; accents identify exchanges and states.

### Primary
- **Burnt orange:** participant exchanges, current step and active participant surfaces.

### Secondary
- **Operational green:** system exchanges, Wasel, confirmed delivery status and the selected integration view.

### Tertiary
- **Freight blue:** physical-goods packets and visible interaction outlines.
- **Rejection red:** rejected changes.

### Neutral
- **Paper / surface:** page and diagram surfaces.
- **Ink / muted:** primary text and supporting descriptions.
- **Line:** dividers, inactive wires and quiet borders.

**The Exchange Meaning Rule.** Pair packet colors with their text labels and legend; preserve the distinction between physical goods, participant exchanges, system actions and rejected changes.

## Typography

One locally available sans-serif stack provides the working texture. The main heading scales with the viewport; the current exchange heading anchors the explanation. Body copy uses the frontmatter baseline. Supporting narrative is smaller and looser than titles.

The 8–11px utility and diagram labels in this artifact are not a recommended reusable type scale. Keep them under review for legibility; do not propagate them to future product surfaces. The wordmark and display heading are surface-specific treatments, not general display-font rules.

## Layout

The desktop shell is centered with a maximum width of 1480px. A flexible diagram sits beside a 280px explanation column; the column narrows to 240px at 1100px. At 850px the explanation moves below the diagram. At 570px the actors form a left column and the systems form a right column, controls wrap and notes stack. Playback moves above the workspace and stays at the top while scrolling, on an opaque paper background. At 1400px the stage gains vertical room.

**The Reflowed Diagram Rule.** Recalculate SVG paths from rendered node bounds after resizing. On small screens, recompose the diagram vertically rather than shrink the whole desktop canvas.

## Elevation & Depth

Borders, surface tones and a dashed service boundary establish grouping. Nodes remain flat. A small diffuse shadow separates moving exchange packets from wires; this packet treatment is not a card elevation scale.

## Shapes

Controls have gently rounded corners; nodes use wider rounding. Thin borders identify interactive containers. Physical-goods markers are square, while participant and system markers are round. Inline stroked SVG icons identify participants.

## Components

### Playback and mode controls

Primary playback uses ink on the button surface with light text. Secondary controls use the light surface and a quiet border. Mode buttons expose their pressed state; the active integration view uses green. Hover gently darkens buttons. Keyboard focus uses a visible blue outline with separation from the border. Disabled controls reduce opacity.

Play/pause, next exchange, restart, speed, looping and timeline jumps expose the sequence. Mobile playback controls remain reachable above the diagram as it scrolls. Reduced-motion preference starts playback paused and removes node transitions; explicit Play still animates. Next exchange supplies a static way to advance and commit an exchange.

**The Readable Motion Rule.** Keep pause and static stepping available, retain the current exchange text, and update official records only when the illustrative exchange finishes.

### Operation nodes and records

Nodes can be selected to reveal responsibilities. Active exchange endpoints use warm emphasis; Wasel uses green emphasis. The before view visibly mutes the disconnected connector and Wasel. The explanation column shows official status, next owner and the Wasel case separately, with completed exchanges in a scrollable history.

### Scenario selector

Use a native select with a light surface, quiet border and visible keyboard focus. Changing the case or mode restarts the displayed sequence.

## Do's and Don'ts

### Do:
- **Do** keep this system scoped to the standalone explainer.
- **Do** keep controls and state descriptions available when motion is paused.
- **Do** distinguish confirmed records, proposed actions and physical evidence in labels.

### Don't:
- **Don't** present animation timing as measured operational performance.
- **Don't** rely on packet color alone to explain an exchange.
- **Don't** promote the smallest diagram labels into a general typography scale.
