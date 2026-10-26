---
name: Talabetak pickup discussion slide
description: Linked Talabetak workflow slides with a distinct WASEL assistance lane.
colors:
  red: "#f62817"
  ink: "#1f1f1f"
  gray: "#4a4a4a"
  lane: "#f5f5f5"
  line: "#d4d4d4"
  paper: "#fff"
  teal: "#00695f"
  deep-teal: "#004b45"
  mint: "#e8f4f1"
  teal-line: "#40877e"
typography:
  headline:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "47px"
    fontWeight: 700
    lineHeight: 1.13
    letterSpacing: "-0.025em"
  workflow-title:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "23px"
    fontWeight: 700
    lineHeight: 1.16
  workflow-body:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "20px"
    lineHeight: 1.3
  capability-title:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "26px"
    fontWeight: 700
    lineHeight: 1.13
  capability-body:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "21px"
    lineHeight: 1.34
  actor-label:
    fontFamily: "Arial, Helvetica, sans-serif"
    fontSize: "15px"
    fontWeight: 700
    letterSpacing: "0.055em"
rounded:
  lane: "10px"
  step: "12px"
  mobile-lane: "8px"
components:
  workflow-lane:
    backgroundColor: "{colors.lane}"
    rounded: "{rounded.lane}"
    padding: "17px 20px"
  workflow-step:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.gray}"
    rounded: "{rounded.step}"
    padding: "16px 15px"
    height: "140px"
  agent-lane:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.deep-teal}"
    rounded: "{rounded.lane}"
    padding: "25px 25px 20px"
---

# Design System: Talabetak pickup discussion slide

## Overview

**Creative North Star: "Talabetak workflow, WASEL assistance"**

This document records the linked slides in `index.html` (pickup) and `warehouse.html` (warehouse processing and routing). They extend the supplied Talabetak slide template, not either company's identity. The user-supplied screenshots govern the visual world: Arial, the original embedded Talabetak logo, red, charcoal labels, white and gray lanes. The teal and mint family distinguishes WASEL within that world.

The slide has a clear reading order: existing company workflow above, the same operations agent's assistance below. It uses flat surfaces, readable presentation type and sparse connectors. The desktop composition is a complete 16:9 slide; small screens receive a readable vertical layout.

**Key Characteristics:**
- Original Talabetak branding and Arial typography.
- Neutral workflow lane with red numbered steps.
- Teal and mint reserved for WASEL and its connections.
- Flat, softly rounded containers with no shadows.
- Two individually self-contained HTML files with relative navigation, desktop presentation and mobile reflow.

## Colors

The template's warm red and neutral structure remain intact; WASEL has a separate cool green identity.

### Primary
- **Talabetak Red** (`red`): numbered workflow circles; preserves the template's brand cue.

### Secondary
- **WASEL Teal** (`teal`): WASEL wordmark, capability headings, connection text, agent loop and interactive focus.
- **Deep WASEL Teal** (`deep-teal`): WASEL lane label and capability text.
- **Mint Field** (`mint`): the shared assistance container.
- **Connection Teal** (`teal-line`): assistance links between the two lanes.

### Neutral
- **Charcoal Ink** (`ink`): main headings and the Talabetak lane label.
- **Reading Gray** (`gray`): workflow descriptions, supporting text and footer.
- **Lane Gray** (`lane`): workflow field and surrounding browser canvas.
- **Divider Gray** (`line`): step outlines, footer divider and presentation button border.
- **White Paper** (`paper`): slide canvas, steps and reversed text.

**The Identity Separation Rule.** Red marks Talabetak workflow steps. Teal and mint identify WASEL assistance and the connections to it.

## Typography

**Display Font:** Arial, with Helvetica and sans-serif fallbacks.
**Body Font:** The same family.

Arial is an explicit template requirement. Its use here is an incumbent brand decision. Bold titles and labels establish hierarchy without introducing another font.

### Hierarchy
- **Headline:** the largest slide text, followed by a gray subtitle (24px, line-height 1.4).
- **Workflow title and body:** compact titles with larger plain-language descriptions beneath.
- **Capability title and body:** slightly larger than their workflow counterparts, colored within the WASEL family.
- **Actor label:** uppercase role names above each step; these are functional diagram labels.
- **Supporting text:** notes, route context and footer step down in size without competing with the diagram.

**The Template Type Rule.** Keep Arial and the established hierarchy when editing this slide. Do not substitute an unrelated display face.

## Layout

The desktop canvas is fixed at 1600 × 900 with internal padding of 40px 52px 28px. A script scales the complete slide to fit the available viewport, up to its original size. The browser toolbar sits outside the slide.

Two horizontal lanes share a 158px label column, a 16px gap and the remaining content width. The workflow has four equal columns with 26px gaps. The assistance field has three columns in a 1.05:1.16:1 ratio with 30px gaps. The connector rail occupies the space between lanes. The agent loop and route note align with the content field rather than the lane labels. A bottom divider separates the footer.

At viewport widths of 800px or less, the slide stops scaling and becomes a vertical document. Workflow steps and capabilities stack. Lane labels become horizontal headers. Workflow arrows point down, while the cross-lane SVG rail is hidden and the connection sentence stays visible. The headline becomes 32px; primary body text becomes 18px. Footer content enters normal flow.

Print uses the original 1600 × 900 page, preserves colors and removes the toolbar. The artifact has no external resource dependencies.

## Elevation & Depth

There are no shadows, gradients or simulated materials. White step surfaces sit on a light gray field through thin outlines. WASEL uses tonal contrast between a dark label, a mint field and teal text. Depth does not carry meaning in this diagram.

## Shapes

Lane fields use the shared lane radius. Workflow steps use the slightly larger step radius. Red circular badges provide the numbered sequence. On mobile, each lane header and its content form a single rounded group with only the outer corners rounded. Connectors are thin lines with geometric arrowheads; cross-lane assistance uses dashed vertical links and a solid horizontal rail.

## Components

### Lane labels

Compact, high-contrast ownership markers. The Talabetak label reverses white text from charcoal; the WASEL label uses deep teal. Their desktop vertical form changes to a horizontal header on mobile.

### Workflow steps

Four white outlined boxes, each preceded by an actor label. Each step pairs a circular red number with a bold title and a short gray description. Horizontal sequence arrows become downward arrows on mobile. The boxes are static content, not controls.

### WASEL assistance field

One shared mint container holds three capability columns. Teal headings and deep teal paragraphs make the field feel like one agent with several abilities. The single smaller note remains subordinate. On mobile, the columns become a vertical sequence.

### Connection rail

A static SVG links the workflow to the shared assistance field. The connection sentence remains readable over a white patch. These marks express relationships; they do not indicate live state.

### Presentation button

The external toolbar uses a white button with a thin gray border, a small curve (6px) and padding (9px 14px). Hover changes the border and text to teal. Keyboard focus uses a teal outline (3px, 3px offset). The button toggles fullscreen and updates its label. A live status message reports unavailable fullscreen support. On mobile, its minimum height increases from 36px to 44px.

### Slide navigation

The toolbar places previous/next links and the current page count before the fullscreen control. Links work through relative file paths for offline use. Right Arrow advances from pickup to warehouse; Left Arrow returns from warehouse to pickup. Navigation stays outside the printed slide.

## Do's and Don'ts

### Do:
- **Do** preserve the supplied template's original logo, Arial type, red steps and neutral workflow structure.
- **Do** use the teal and mint family consistently for WASEL assistance.
- **Do** preserve the four-step workflow and three-part assistance reading order when editing this slide.
- **Do** retain readable mobile reflow, visible keyboard focus and offline operation.

### Don't:
- **Don't** redraw the supplied logo or replace the template's typography with a new identity.
- **Don't** imply that static assistance connectors represent live system status.
- **Don't** treat this single slide's composition as a design system for unrelated product screens.
