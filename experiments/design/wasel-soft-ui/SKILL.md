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

## Tokens (CSS custom properties on `:root`, in `wasel_runtime/page_style.py`)

Palette "Route" (owner, 2026-11-22, design refresh D1): blue for actions, orange for what is
moving, red only for "needs you".

| Token | Value | Use |
| --- | --- | --- |
| `--paper` / `--card` | `#e9eef5` | page and every raised surface |
| `--ink` | `#1e293b` | text (12.6:1 on paper) |
| `--muted` | `#4a5568` | secondary text (6.5:1) |
| `--label` | `#556274` | small capital labels (5.3:1) |
| `--primary` | `#1d4ed8` | links, buttons, the chosen tab (5.8:1; white on it 6.7:1) |
| `--accent` / `--accent-ink` | `#ea580c` / `#b4410a` | moving, current, today; fill / words (4.9:1) |
| `--red` / `--red-fill` | `#b91c1c` | "needs you" only (5.6:1; white on it 6.5:1) |
| `--green` | `#166534` | done, met, handled alone (6.1:1) |
| `--amber` | `#92580a` | at risk (5.0:1) |
| `--hi` / `--lo` | `#ffffff` / `#c3cbd8` | light and dark shadow colours |
| `--raised`, `--raised-sm`, `--raised-lg`, `--inset` | paired shadows | panels, buttons, hover lift, pressed |
| `--edge` | `#7b879b` | 1px outline of fields and buttons (3.1:1) |
| `--radius` | `18px` | panels; `12px` small parts; `999px` pills |

Font: Nunito Sans (variable, OFL), shipped in `static/fonts/` and served at
`/operations/assets/fonts/…`. Icons: Lucide line icons (ISC) in `static/icons/`, drawn inline with
`icons.icon(name)`, always beside a word.

## Rules

1. **One surface.** Panels use `--paper` and a shadow, never a different fill. Only state
   colours (red, green, accent soft) change a fill.
2. **Orange is for fills and marks, not words.** Never put white or small text on orange (3.6:1
   fails). Orange words use `--accent-ink`. Buttons and links are blue, never orange.
3. **Red wins.** "Needs you" uses the red fill label with the words "Needs you", a red edge, and
   no motion (the calm rule, lively plan L7). No other part may use red or a stronger shadow.
4. **Controls stay findable.** Shadows alone are too faint (1.4:1). Buttons, fields and selects
   also carry a 1px `--edge` outline and a visible focus ring (`2px solid --accent-ink`, offset
   2px). Pressed or chosen buttons switch to `--inset` and `--accent-ink` text.
5. **Labels.** Section headings (`h2`) are 12–13px capitals with 0.08em spacing in `--label`;
   the main page title stays normal. Key numbers are large, tabular, `--ink`.
6. **Words and colour together.** No state is shown by colour alone (stage words, flag chips,
   "Needs you", "✓ Closed").
7. **Readable fonts.** Nunito Sans from the app, then the system sans-serif. No monospace body
   text and nothing loaded from outside (the pages are local-only and must work offline);
   monospace only for codes and fingerprints.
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

## Buttons and words

- Buttons lift on hover, sink on press (about 180 ms, only when motion is allowed) and show
  "Sending…" after a click (`static/buttons.js`). One blue `button.primary` per area at most.
- Explanations sit behind a small "?" (`<details class='explain'>`). Empty values stay blank,
  never "—". Times are short ("21 Nov 14:00") with the full time on hover.

## Check before finishing

- Contrast of any new text colour on `--paper` is at least 4.5:1 (3:1 for large numbers and for
  control outlines). A short Python check of the WCAG formula is enough.
- Look at `/operations` (rows and cards), a case page, Insights and Ratings in the browser at
  desktop and 375px width, with Calm on and off.
- "Needs you" is still the most visible thing on the page.
