# History viewer interface

Scope: the independent CH2 viewer, not a redesign of the merchant playground. Operate/read
mode. The accepted composition is an order list beside chronological evidence, with native
expandable source/technical details. This is a narrow developer inspection tool. Existing
playground system typography and native controls are the visual reference; no new brand.

Use system sans for interface text and monospace only for exact stored values/JSON. Light
surfaces support long reading sessions. Ink `#172d3b`, secondary `#4f6472`, links/focus
`#145d75`, selected order `#e1eef3`, paper `#ffffff`, ground `#f2f5f7`. Missing evidence uses
an explicit text warning with `#754610` on `#fff2d9`. No remote fonts or assets.

The desktop list is 340 px wide; the detail column uses the remaining space up to 1320 px.
Below 760 px, the list precedes the evidence; value comparisons stack vertically. The active
order uses a label-preserving selected surface. Timeline divisions encode recorded sequence;
unknown-time events go last. UTC time labels explain whether they mean receipt, application,
summary preparation or approval. Initial submission and later reconciliation remain distinct.

Use native links, GET search and details/summary. Keyboard focus and skip navigation are
visible. No script is needed. Source texts are escaped and use automatic text direction.
Browser verification: desktop and 390 px mobile; source expansion and empty search checked.
The mobile document has no horizontal overflow in the synthetic correction case. Mechanical
Impeccable detector reports no findings. This is not a full screen-reader audit.
