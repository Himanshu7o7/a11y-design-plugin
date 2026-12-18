# Figma output format

How to build the annotation deliverable in Figma. Load the Figma `figma-use` skill (or the Figma MCP's equivalent guidance) before any `use_figma` call. This file defines **what** to build; that skill defines **how** to call the Plugin API.

## What gets created

On a page named **"A11y - Designs"** (create it once with `figma.createPage()`, reuse on later runs), per flow:

1. **Badge overlay**: numbered circles on the design frame.
2. **spec table card**: one consolidated spec card.
3. **Keyboard navigation summary**: gray card with inline key badges showing tab order (the tab-order strip may also live inside the spec card; do not duplicate it).
4. **Dev note**: amber card listing implementation requirements that are not obvious from the table (focus management, live regions, library constraints, open questions).

Do not create Figma sections. The designer arranges them manually.

## Palette

Text on colored pills and badges must meet 4.5:1 contrast. The annotation system itself has to be accessible, so use the dark variants below.

| Token | Hex | Figma 0-1 RGB | Use |
|---|---|---|---|
| orange (accent) | #B45309 | r 0.706 g 0.325 b 0.035 | KEYBOARD pill, badges, tab-flow chips (white text 5.0:1) |
| green | #0F766E | r 0.059 g 0.463 b 0.431 | SCREEN READER pill (white text 5.5:1) |
| blue | #1D5FA8 | r 0.114 g 0.373 b 0.659 | RESULTS pill (white text 6.5:1) |
| white | #FFFFFF | 1, 1, 1 | Card fill, pill text |
| dark text | #212121 | r 0.13 g 0.13 b 0.13 | Body text |
| muted text | #595959 | r 0.349 g 0.349 b 0.349 | Subtitles (7:1 on white). Never lighter than this |
| border | #E0E0E0 | r 0.88 g 0.88 b 0.88 | Card and divider lines |
| section header bg | #F2F2F2 | r 0.95 g 0.95 b 0.95 | Table section rows |
| warn bg / border / text | #FAEDD9 / #EF9F27 / #633806 | 0.98 0.93 0.85 / 0.94 0.62 0.15 / 0.39 0.22 0.02 | Behavior box, warning callouts |
| green bg / text | #E0F5ED / #084F38 | 0.88 0.96 0.93 / 0.03 0.31 0.22 | Stream callout, info callouts |
| blue bg / text | #E0EDF9 / #1A5999 | 0.88 0.93 0.98 / 0.10 0.35 0.60 | ARIA table |
| purple bg / text | #EDEDFC / #3D3389 | 0.93 0.93 0.99 / 0.24 0.20 0.54 | Tab order section |

Minimum text size on the card is 10px; the label pills use 10px Inter Semi Bold.

## spec table card

Card: 1200px wide, white fill, 1px #E0E0E0 border, corner radius 12, padding 32/24.

Order of blocks, top to bottom:

1. **Title** "{Flow name} — {Data type}" (20px Inter Bold) with **category pills** after it (Modal dialog, Focus trap, Multi-select combobox, Composite toolbar, Conditional reveal, and so on).
2. **Subtitle** (13px Inter Regular, muted text).
3. **Behavior box** (amber): Behavior (how the surface opens), Initial focus, Focus trap (wrap boundaries), ARIA pattern. Left border 4px.
4. **Continuous stream callout** (green): only for dialogs and alert dialogs that announce several parts as one stream. Omit everywhere else. List the parts in order, then "All announced together."
5. **Badge legend** (always): bg #F9F9F9, 1px #E0E0E0, radius 8, horizontal row of badge, label, description for the four variants.
6. **Column headers**: # | ELEMENT | ANNOUNCEMENT & KEYBOARD.
7. **Rows**, grouped by section headers (gray bg, uppercase 10px Inter Semi Bold, letter spacing 1).
8. **Pattern callouts**: amber for warning-style patterns (cross-group exclusion), green for info-style patterns (multi-select combobox details).
9. **Tab order** section (purple): flow of chips with arrows, focus trap note, dashed outline for conditional stops, footnote explaining dashed items.
10. **ARIA implementation** table (blue): ELEMENT, ATTRIBUTES, grouped by region, with a stop reference in blue (#1D5FA8), 10px, semi bold after each element name, for example "Value multi-select (stop 7)".

Surfaces (page areas the flow touches, dialogs, panels, confirmation dialogs) get their own section header and restart numbering at 1; popups are numbered N.1, N.2 under their opening control (see the surface model in `keyboard-patterns.md`). Give them their own behavior line (initial focus, trap) even when the card shares one table.

### Columns

| Column | Width | Content |
|---|---|---|
| # | 40px cell, 22px circle badge | Stop number, badge variant per below |
| ELEMENT | 180px | Element name, 12px Inter Semi Bold |
| ANNOUNCEMENT & KEYBOARD | fill | Label pill + content, one pair per line |

Label pills: corner radius 4, padding 2/6, white text, 10px Inter Semi Bold, UPPERCASE.
SCREEN READER = green, KEYBOARD = orange, RESULTS = blue, NOTE = gray (#595959, 7:1 with white text). Use only the labels that apply to a row.

## Badge variants (used in the legend, the overlay and the tab-order chips)

| Variant | Style | Meaning |
|---|---|---|
| Solid | Filled orange circle | Standard focus stop |
| Solid + ring | Filled circle with outer ring | Initial focus on open |
| Outlined | Orange stroke only | Composite widget: one stop, arrow keys inside |
| Dashed | Orange dashed stroke | Conditional: in tab order only when a condition is met |

## Badge overlay

- A frame matching the design frame's position and size, `fills = []`, `clipsContent = false`, **locked**.
- One circle per focus stop near its target: form fields left; header icons top-right; footer buttons above; checkboxes and toggles left; repeating row controls above. Shift to the nearest clear spot if the default clips text or another badge.
- Never leader lines. Never reparent or move the design frame: verify its `absoluteTransform` is unchanged.

## Creation rules (Plugin API)

- Use `figma.createAutoLayout()` for containers.
- Load fonts before text: `await figma.loadFontAsync({ family: 'Inter', style: 'Regular' })`. Inter styles are "Semi Bold" and "Extra Bold".
- Work incrementally (one call per block); position new cards below existing content by scanning `figma.currentPage.children`.
- Set `layoutSizing*` after `appendChild`. `resize()` resets sizing to FIXED, so set HUG/FILL after appending.
- For nested nodes use `absoluteTransform[0][2]` and `[1][2]`; `x`/`y` are parent-local.
- Return every created node ID from each call.
- Inline code only; no multi-line fenced blocks on canvas.

## Verification

- Screenshot the card, the overlay and the summary. Look for clipped badges, collapsed text, empty text nodes and overlapping elements. Remove stray empty text layers.
- Confirm the design frame did not move.
- Re-read the table against the stop inventory: every stop has a row, every conditional stop has a row, every ARIA table element maps to a row or an explanatory note.

## When Figma output is not possible

Writing to Figma is optional. It is skipped, or stopped, when any of these is true:

- The user gave screenshots only, or no Figma connector is available.
- The user's plan or seat has a very small tool-call cap (Starter plan, View or Collab seat) and they chose to skip.
- A rate-limit or plan-limit error occurs during writing.

In every case the user already has the spec as the HTML preview and as copyable, downloadable Markdown (see `delivery-format.md`). Say clearly what was and was not written to Figma, list the node IDs of anything that was created, and do not retry in a loop.

## Call budget for writing

Aim for the fewest reliable calls: one to create or find the "A11y - Designs" page and read the target frame position, one per major block (overlay, spec card header and table, tab order and ARIA, summary and dev note), and at most one to screenshot for verification. Tell the user the expected count before starting. If the budget is small, offer a reduced output (badge overlay plus a compact card) instead of the full set.
