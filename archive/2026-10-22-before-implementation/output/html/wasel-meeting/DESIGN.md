---
name: WASEL meeting presentation
description: Scoped visual system for an offline, audience-led operations walkthrough.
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
  blue-soft: "#e7edf6"
  red: "#aa3541"
  red-soft: "#f7e6e8"
typography:
  headline:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "clamp(25px, 2.9vw, 42px)"
    fontWeight: 650
    lineHeight: 1.15
    letterSpacing: "-0.03em"
  title:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "21px"
    fontWeight: 600
  body:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "15px"
    lineHeight: 1.45
  participant:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "14px"
    fontWeight: 650
    lineHeight: 1.25
  evidence:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "12px"
  observation:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "13px"
    lineHeight: 1.35
  branch-action:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "15px"
  note-body:
    fontFamily: '"Avenir Next", Avenir, "Segoe UI", sans-serif'
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  control: "7px"
  field: "8px"
  choice: "9px"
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
    padding: "9px 13px"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "9px 13px"
  operation-node:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.node}"
    padding: "12px 14px"
  branch-choice:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.choice}"
    padding: "13px 14px"
  meeting-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.field}"
    padding: "12px"
---

# Design System: WASEL meeting presentation

## Overview

**Creative North Star: "An operation in motion"**

This system applies only to the four-page meeting presentation in this directory. It inherits the poster and explainer palette from `../DESIGN.md`. Warm paper, visible roles and short exchanges make the same operation easy to discuss before and alongside WASEL. The full-platform page is an optional extension of that discussion.

The built surface uses local font fallbacks, inline SVG and deterministic animation. It works offline. Motion illustrates proposed behavior; fictional times and exchanges do not establish a working AI integration or a measured improvement.

**Key Characteristics:**
- Warm paper with restrained semantic accents.
- Visible goods, records, questions and retained obligations.
- Audience-controlled branches and local meeting notes.

## Colors

The inherited palette gives exchanges a consistent meaning across all pages.

### Primary
- **Burnt orange:** human questions and replies, active exchange endpoints, current scene, and uncertain readiness.

### Secondary
- **Operational green:** WASEL, record exchanges, supported choices, readiness and verified outcomes. Text and state labels distinguish these meanings.

### Tertiary
- **Freight blue:** physical goods, contextual facts and keyboard focus.
- **Blocked red:** blocked or held work and warning exchanges.

### Neutral
- **Paper / surface:** page background and operational containers.
- **Ink / muted:** main labels and supporting text.
- **Line:** inactive wires, boundaries and dividers.
- **Soft accent surfaces:** facts, observations, records and state emphasis; stronger accents carry the foreground.

**The Labeled Exchange Rule.** Pair exchange colors with packet text and the visible legend. Physical goods, questions, records and blocked work remain distinguishable when the animation is paused.

## Typography

One locally available sans-serif stack keeps the presentation portable. Page headlines lead; scene titles and the large tabular clock orient the audience; participant names anchor the diagram. Discussion titles and note headings use the title role. Body text remains a supporting baseline rather than a paragraph-slide strategy.

The current scene heading uses 19px at desktop sizes. Notes use 13px text with 1.5 line-height. The clock uses tabular numerals and scales from 38px to 26px across viewport sizes. These are presentation roles, not a product-wide type system.

Above 850px, evidence labels use the 12px role for records, order status, packets and captions. Participant descriptions and WASEL memory also use 12px, with an 11px density exception between 851px and 1150px. Observations use 13px; branch actions use 15px with 12px supporting conditions. These larger audience-facing roles support the meeting hierarchy; actual projector legibility still depends on viewing conditions. Compact layouts retain smaller utility text and participant names.

**The Meeting Hierarchy Rule.** Keep the current scene and participants visually stronger than descriptions and controls. The build's 8–11px utility labels are excluded from reusable typography tokens; their presence does not establish projector legibility or an acceptable future product scale.

## Layout

A centered shell has a maximum width of 1680px and desktop gutters of 30px. Navigation, heading and clock sit above a broad diagram. Playback precedes the stage; order status, observations, branch choices and timeline follow it. Choice cards form four desktop columns, then two. Discussion uses a three-part exchange composition and three note fields.

At 1150px the diagram becomes denser. At 850px actors recompose into multiple rows and notes stack. At 570px the stage becomes a two-column vertical sequence, navigation and playback controls wrap, and playback stays at the top while scrolling on an opaque paper surface. Physical actors precede software roles. In the alongside view, a dashed existing-operation boundary contains the dispatcher, system and connector below the customer; a separate lower green boundary contains WASEL. The optional platform boundary instead groups the proposed software roles together. Discussion exchanges stack vertically. The wide-screen stage gains height at 1500px. Exact node coordinates and stage heights are implementation details, not reusable spacing tokens.

**The Reflowed Diagram Rule.** Recalculate SVG paths from rendered node bounds after resizing. Preserve reachable controls and separate physical actors from software roles; do not shrink the whole desktop canvas to fit a phone.

## Elevation & Depth

Flat nodes, thin borders, soft state surfaces and dashed service boundaries establish grouping. Only moving packets carry a small diffuse shadow (`0 3px 9px #232b321c`). This separates an exchange from its wire; it is not a general card-elevation scale.

## Shapes

Controls have gentle rounding; nodes use broader rounding. Choice cards and text fields sit between those scales. Goods markers and packets are squarer than question and record markers. Simple inline stroked SVG icons identify participants without external icon assets.

## Components

### Playback and navigation

Primary buttons use ink with light text; secondary buttons use surface with a quiet border; quiet actions use a transparent surface. Hover slightly darkens buttons. Focus uses a visible blue outline with separation. Disabled actions reduce opacity. Current navigation is dark, with green for the alongside page; topic selection is green.

Play/pause, back, next, restart, speed and timeline jumps support live discussion. Changing the reply variant or page resets the walkthrough. Participant buttons reveal role descriptions. Keyboard Space toggles playback and arrows step when focus is outside interactive fields.

### Branch choices

Choice cards display a short action, a supporting condition and a simple path mark. Supported choices use green tint and an explicit label. Playback pauses at a decision; Play and Next are disabled until a path is chosen. A revised wait exposes a new choice rather than quietly proceeding.

**The Deliberate Choice Rule.** Retain the displayed facts and open orders at a choice. Let the audience select the next branch before the sequence continues.

### Operation nodes and records

Light nodes hold participant names and order markers; WASEL uses green tint. Active endpoints use warm emphasis, while selected roles get a blue outline. The order ledger and observation marks remain readable outside the moving stage. The existing system remains the official record owner in the alongside view; the optional platform view names proposed WASEL records and validated tools explicitly.

### Suggestions and meeting fields

Suggestions use source → WASEL → potential benefit containers. Animated green dots and short rotating exchanges show a possible investigation. Topic controls change the diagram; an action adds the topic to discussion notes. Note fields use a light surface, a quiet border and visible focus. Browser storage saves the draft; export creates a local text file. A storage failure leaves export available.

### Motion and offline use

The walkthrough always starts paused. Explicit Play moves packets and retains pauses between scenes; Next provides static advancement and state completion. Reduced-motion preference removes node transitions, stops suggestion dots and stops automatic suggestion text cycling. It does not prevent explicitly requested walkthrough playback. No external fonts, assets, model calls or integrations are needed to present the artifact.

## Do's and Don'ts

### Do:
- **Do** keep these rules scoped to the meeting presentation.
- **Do** preserve pause, static stepping, visible facts and branch choices.
- **Do** pair state color with names, evidence and open-work status.
- **Do** keep notes local and provide a usable export path.

### Don't:
- **Don't** present synthetic animation timing as measured operational performance.
- **Don't** treat a planned action or readiness estimate as physical completion.
- **Don't** inherit the smallest utility labels as a future product type scale.
