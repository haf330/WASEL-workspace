---
name: WASEL intake playground
description: Local operational conversation experiment for the WASEL owner.
colors:
  primary: "#166b64"
  ink: "#162d36"
  muted: "#526971"
  page: "#eef3f5"
  line: "#d2dfe3"
  tint: "#e5f2ef"
  warning: "#815716"
  danger: "#9b3039"
typography:
  body:
    fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif'
    fontSize: "15px"
rounded:
  control: "8px"
  bubble: "12px"
---

## Overview
This is a throwaway local Operate tool for the WASEL owner. A familiar chat supports owner-authored test messages; an inspector exposes the resulting order state. It does not establish a new WASEL brand.
The facts below come from `index.html` and `PRODUCT.md`. Visual QA supplied for this pass covers a narrow screenshot only. Desktop rendering, complete interaction states and assistive-technology behavior remain unverified.

## Colors
Teal marks the main action and merchant conversation. Slate foregrounds sit on white and cool light backgrounds. Green, amber and red tints distinguish readiness, missing details and errors; visible status text also names the state.

## Typography
Use the existing system UI stack. Headings stay compact: the conversation title is 18px, inspector headings are 17px, and supporting text is mostly 13px. Structured logs use a system monospace stack. No external fonts or image assets are loaded; the empty state uses an inline SVG.

## Layout
Above 850px, source defines adjacent chat and live inspector columns, weighted 1.15 to 0.85, within a 1560px maximum width. Both have their own scrolling regions.
At 850px and below, the inspector follows the chat vertically. Header actions wrap. The chat uses a 72dvh height with a 540px minimum, and the inspector returns to content height. This breakpoint behavior is a source fact, not desktop visual proof.

## Elevation & Depth
The interface is flat. Background changes and thin borders separate the header, composer, chat and inspector sections. There are no shadows or decorative layers.

## Shapes
Controls have thin borders and modest rounded corners. Message bubbles use broader rounding. Standard buttons have a 42px minimum height. Resizable text areas support longer input and review notes.

## Components
The composer has a labelled message area, an invented-details checkbox, budget text and a teal send button. The header holds export and new-conversation actions.
The inspector presents accepted fields with source references, issues, supplied downstream checks, expandable tool activity, review notes and budget details. Simulation and local retention limits are stated in visible copy.
Source includes polite ARIA live regions for messages and status, an alert for errors, visible keyboard focus outlines, native disclosure controls and reduced-motion handling. These are implementation provisions; no screen-reader test establishes their effectiveness.
Arabic/RTL support uses automatic direction on input and message bubbles, with plaintext bidirectional handling on bubbles and field values. Mixed-language rendering has not received complete visual QA.

## Do's and Don'ts
- Preserve the familiar chat and inspectable state hierarchy.
- Keep simulated checks and operational status explicit in text.
- Use existing system fonts, borders and restrained color roles.
- Do not treat this experiment as a production identity or claim desktop/accessibility validation from the narrow screenshot.

## Connected flow follow-up — 2026-10-28

The existing visual layout is retained. The supplied-check section now explains automatic checking and reserves its control for scenario testing; an order-review section shows the exact summary and local approval state. Application code owns intake/check/review. Natural chat approval is permitted; no required button/keyword. The browser accessibility tree confirms the new controls and labels load. No additional visual-layout/assistive-technology quality review is claimed.
