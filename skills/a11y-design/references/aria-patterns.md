# ARIA patterns and implementation notes

Use these when writing the ARIA implementation table. Group by region or component, not per stop, and cross-reference stop numbers.

## Dialogs

| Element | Attributes |
|---|---|
| Modal dialog | `role="dialog"` `aria-modal="true"` `aria-labelledby="dialog-title"` `aria-describedby="dialog-desc"` |
| Confirmation dialog | `role="alertdialog"` `aria-modal="true"` `aria-labelledby` `aria-describedby`; initial focus on the safe button |
| Dialog title | Real heading (h2). Not focusable. Visual size must not decide the level |
| Close (X) | `<button>` with `aria-label="Close"`; the icon is `aria-hidden="true"` |

The page behind a modal dialog must be inert (`inert` attribute or equivalent), because `aria-modal` alone is not honored consistently by assistive technology.

Screen readers announce dialog name, then description, then the focused element as one continuous stream. When a surface behaves this way, document the three parts in order.

## Combobox, single select

`role="combobox"` on the trigger with `aria-expanded`, `aria-haspopup="listbox"`, `aria-controls`, `aria-required`, and `aria-activedescendant` while open. The popup is `role="listbox"`; each item `role="option"` with `aria-selected`. Disabled options use `aria-disabled="true"`. A "N results available" polite region follows filtering.

## Combobox, multi select

- Trigger: `role="combobox"`, popup `role="listbox"` with `aria-multiselectable="true"`, options `role="option"` with `aria-selected`.
- Search or filter input appears when the list is long (project threshold, commonly 10+ values).
- "Select All" is the first option and reflects mixed state.
- Selected values render as chips, each with its own remove button ("[Value], remove, button"). An overflow "+N" button opens a popover listing all selections.
- Values excluded because another group already owns them stay in the list with `aria-disabled="true"` and announce why: "[Value], option, dimmed, already selected in [Group]".
- Announce the selection summary when collapsed: "Value, combobox, collapsed, 3 items selected".

## Menus and toolbars

- Menu: trigger `aria-haspopup="menu"` `aria-expanded`; container `role="menu"`; items `role="menuitem"` (or `menuitemcheckbox`). Submenu items announce "has submenu".
- Toolbar: `role="toolbar"` with `aria-label`; roving tabindex; toggle buttons use `aria-pressed`.

## Tabs

`role="tablist"` > `role="tab"` (`aria-selected`, `aria-controls`) and `role="tabpanel"` (`aria-labelledby`). Only the selected tab is tabbable.

## Switch and checkbox

Toggles use `role="switch"` with `aria-checked` (not a checkbox). Tri-state "select all" uses `aria-checked="mixed"`.

## Accordion

Header is a `<button>` with `aria-expanded` and `aria-controls`, inside a heading. The chevron is decorative (`aria-hidden="true"`). DOM order: header, panel, panel content in reading order; bulleted content is a real list.

## Tables, grids, lists

- Data table: `<table>` with `<th scope>`; caption or `aria-label` names it; row actions are buttons with row context ("Actions for Lokesh").
- Interactive grid only when cell-level keyboard navigation is required: `role="grid"`, `role="row"`, `role="gridcell"` / `columnheader`.
- Repeating rows that are not tabular (group rows, filter rows): wrap in `role="group"` or list items with an `aria-label` that numbers them ("Group 1"). `role="row"` is valid only inside a grid, table or treegrid.
- Repeated items (timeline entries, cards, attendees) are a semantic list.

## Draggable and reorderable items

Draggable cards need a keyboard alternative (move up/down buttons or an instruction announced on focus: "Sales Summary, 1 of 3, draggable card. Press Space to pick up, arrows to move, Space to drop"). Announce position changes in a polite live region.

## Landmarks and headings

- Landmarks worth direct navigation: `banner`, `navigation`, `main`, `search`, `complementary` (third pane), named `region` for widgets.
- Page title h1; dialog and panel titles h2; sub-sections h3. Section headers inside a dialog ("Standard", "Call To Action") are real headings so screen reader users can jump between them.
- Heading shortcuts, when the design offers its own (for example Ctrl/Cmd+H next section), must be documented and must not collide with screen reader keys.

## Images and icons

- Decorative icons: `aria-hidden="true"`.
- Icon-only buttons: `aria-label`.
- Charts: provide an accessible name, a summary, and a data table alternative; rely on the charting library's accessibility module where one exists.
- Status color is never the only cue; add text or an icon with a name.

## Forms

- Every input has a programmatic label. Placeholder text is not a label.
- `aria-required="true"` or `required` for required fields; `aria-invalid` plus `aria-describedby` for errors and helper text.
- Include input attributes, not just "required": `type`, `autocomplete`, `inputmode`, `maxlength`, `min`/`max` for numbers (spin buttons announce "spin button").
- Read-only fields announce "read only" and stay focusable; disabled-by-dependency fields explain what enables them.

## Live regions

`aria-live="polite"` container present in the DOM before content is injected. Use `role="status"` for non-urgent updates and `role="alert"` for errors. Debounce high-frequency updates.

## Focus management

- Opening an overlay moves focus into it; closing returns focus to the opener.
- Deleting an item moves focus to the nearest sibling (next, else previous, else the container).
- Adding an item moves focus to the new item's first control and announces it.
- Never move focus on hover or on a timer.
- **When the trigger no longer exists** (a table reset, a row deleted, the view changed), choose the first that applies and mark it proposed: (1) the newly created or changed item; (2) the heading of the region that changed (make it programmatically focusable); (3) the primary action or first control of the new view; (4) the page heading. Do not leave focus on the body or on a removed element.

## Open decisions to record, not guess

Some behaviors have no single correct answer. When the design leaves them open, list them as open questions in the spec:

- Should non-clickable cards be focus stops?
- Which disabled-button pattern does the project use (see screen-reader-strings.md)?
- Focus destination after deleting the last item in a list.
- Reading order of comments (newest first vs oldest first) and whether the editor comes before or after the list.
- Whether a tooltip that appears on hover is also available on keyboard focus.
