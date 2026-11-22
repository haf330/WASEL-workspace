---
name: wasel-soft-ui
description: Apply WASEL's neumorphic admin design when changing the Operations overview, case pages, System, Insights, Ratings or test results.
---

# WASEL soft UI

The owner revised the admin design on 2026-11-22. Read the current decision in
[`latest/design_refresh_plan_2026-11-22.md`](../../../latest/design_refresh_plan_2026-11-22.md).
The depth treatment follows [TypeUI's neumorphism guidance](https://www.typeui.sh/design-skills/neumorphism).

## Theme

Use the tokens in `WASEL/src/wasel_runtime/page_style.py`. Apply the owner's 60/30/10 direction
through Cream Ivory on the workspace, Pine Velvet on navigation and selected panels, and Coral
Rocket on active marks and highlights. Treat the proportions as visual guidance across widths.

Raise panels with a soft shadow below and a light edge above. Use inset shadows for pressed
controls, fields and chart tracks. Keep text and controls readable independently of their shadows.
Use the dark coral text token for urgent labels. Pair every status with words.

Reuse the shipped Nunito Sans font and Lucide icons. The admin pages work offline.

## Layout and data

Use the shared groups in `case_pages.nav()`. Put daily work under Operations, reporting and
ratings under Performance, and service controls under Administration. Give new System sections
a stable anchor inside the closest existing group.

Build charts from saved records. Label their period and unit and expose the values as text.
The handling gauge shows the share of today's closed cases that required no staff action. It
has a separate empty state. The closure bars show the last seven calendar days in Beirut.

Use state or saved events to drive motion. Keep flagged cases still. Respect Calm and the
system's reduced-motion preference.

## Verify

Check foreground contrast, keyboard focus, and the phone menu. At 375 px, open the overview
and navigate to a System section. Verify that charts and cases fit the viewport. Exercise a
flagged case and a period with no closures.
