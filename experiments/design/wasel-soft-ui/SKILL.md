---
name: wasel-soft-ui
description: WASEL's soft UI ("neumorphism") look for the operations pages. Use when styling or adding anything to /operations, the case page, Insights, Ratings or Test results, so new parts match the soft surfaces, shadows, labels and accent, and keep the calm and contrast rules.
---

# WASEL soft UI

Adapted on 2026-11-22 from the idea of the public "Neumorphism Design System" skill (soft,
extruded surfaces with paired shadows, standard tokens, explicit focus states, an accessibility
check) and from a smart-home dashboard screenshot the owner liked. The original skill's text was
not copied; these rules are WASEL's own. The styles live in
`WASEL/src/wasel_runtime/operations_page.py` (`STYLE`, the base every operations page loads).

## The look in one paragraph

One soft grey-blue surface. Panels are the same colour as the page and look pressed out of it
with a light shadow on the top left and a dark one on the bottom right. Corners are large. Section
names are small spaced capitals. Key numbers are big. One warm orange accent marks what is live
or current. Tracks, fields and pressed buttons look pressed in. Nothing else shouts, so red
("needs you") is always the loudest thing on the page.

## Tokens (CSS custom properties on `:root`)

| Token | Value | Use |
| --- | --- | --- |
| `--paper` | `#e8ecf2` | page and every raised surface |
| `--ink` | `#232a3b` | text (12.1:1 on paper) |
| `--muted` | `#555d70` | secondary text (5.6:1) |
| `--label` | `#5f6779` | small capital labels (4.8:1) |
| `--hi` / `--lo` | `#ffffff` / `#c5ccd8` | light and dark shadow colours |
| `--raised` | `6px 6px 14px var(--lo), -6px -6px 14px var(--hi)` | panels, cards, counts |
| `--raised-sm` | `3px 3px 7px var(--lo), -3px -3px 7px var(--hi)` | buttons, chips, dots |
| `--inset` | `inset 3px 3px 7px var(--lo), inset -3px -3px 7px var(--hi)` | fields, tracks, pressed buttons |
| `--accent` | `#f26a2e` (fill) / `--accent-ink` `#b04716` (text, 4.7:1) | live, current, today |
| `--red` | `#ac2a1f` text (5.7:1), `#c0321f` fill with white text (5.7:1) | needs you, problems |
| `--green` | `#1d6a3c` (5.6:1) | done, met, handled alone |
| `--edge` | `#7d8699` | 1px outline of fields and buttons (3:1 boundary) |
| `--radius` | `18px` panels, `12px` small parts, `999px` pills |

## Rules

1. **One surface.** Panels use `--paper` and a shadow, never a different fill. Only state
   colours (red, green, accent soft) change a fill.
2. **Orange is for fills and marks, not words.** Never put white or small text on orange (4.1:1
   fails). Orange words use `--accent-ink`.
3. **Red wins.** "Needs you" uses the red fill label with the words "Needs you", a red edge, and
   no motion (the calm rule, lively plan L7). No other part may use red or a stronger shadow.
4. **Controls stay findable.** Shadows alone are too faint (1.4:1). Buttons, fields and selects
   also carry a 1px `--edge` outline and a visible focus ring (`2px solid --accent-ink`, offset
   2px). Pressed or chosen buttons switch to `--inset` and `--accent-ink` text.
5. **Labels.** Section headings (`h2`) are 12–13px capitals with 0.08em spacing in `--label`;
   the main page title stays normal. Key numbers are large, tabular, `--ink`.
6. **Words and colour together.** No state is shown by colour alone (stage words, flag chips,
   "Needs you", "✓ Closed").
7. **Readable fonts.** System sans-serif (`system-ui`). No monospace body text and no fonts from
   outside (the pages are local-only and must work offline); monospace only for codes and
   fingerprints.
8. **Motion** follows the lively plan: real events only, never on "needs you", off under
   reduce-motion and the Calm switch.
9. **Phone.** At 700px and below, shadows shrink to `--raised-sm`, panels go single column, and
   nothing scrolls sideways at 375px.

## Parts

- **Panel**: `background:var(--paper); border-radius:var(--radius); box-shadow:var(--raised)`.
- **Count**: a panel with a big number and a small capital label under it.
- **Pill switch** (Rows/Cards, filters): a pressed-in track holding raised pills; the chosen pill
  is pressed in with `--accent-ink` text.
- **Track** (stage dots, pipeline lanes): pressed-in; the current dot is an orange fill.
- **Chip**: small raised pill; inside "needs you" it turns red-soft with red text.
- **Table**: sits in a panel; no grid lines, only soft row separators.

## Check before finishing

- Contrast of any new text colour on `--paper` is at least 4.5:1 (3:1 for large numbers and for
  control outlines). A short Python check of the WCAG formula is enough.
- Look at `/operations` (rows and cards), a case page, Insights and Ratings in the browser at
  desktop and 375px width, with Calm on and off.
- "Needs you" is still the most visible thing on the page.
