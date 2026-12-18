# Keyboard patterns

Default keyboard model for every spec. Deviate only when the design requires it, and say so in the spec.

## Global keys

| Key | Behavior |
|---|---|
| Tab / Shift+Tab | Move forward / backward between **focus stops** (containers and actionable elements only) |
| Enter / Space | Activate the focused control. Space toggles checkboxes and switches |
| Arrow keys | Move **inside** a composite widget (tabs, toolbar, menu, listbox, radio group, grid, timeline) |
| Home / End | First / last item in a menu, listbox, toolbar or tab list (recommended) |
| Esc | Close the current overlay (menu, popover, dropdown, dialog) and return focus to its trigger. Never closes a parent container when it only clears text |
| Type-ahead | Optional in menus and listboxes: typing a letter jumps to the matching item |

Arrow keys behave the same on Mac and Windows. Do not rely on screen-reader-only shortcuts for core tasks.

## Focus order rules

- Focus order follows the logical reading and interaction sequence: left to right, top to bottom, container by container. Where it differs from visual layout, note the divergence as a finding (WCAG 2.4.3).
- Only **actionable** elements are focus stops. Non-actionable values (labels, read-only metrics, static text) are not focusable; they are read by the screen reader's browse mode.
- A composite widget is **one** stop. Arrow keys move inside it; Tab leaves it. Only the active item is tabbable (roving tabindex).
- Dialogs: numbering starts at the first interactive element. "Dialog opens" is a behavior, not a stop.
- Surfaces, popups and numbering follow the model in "Surfaces, popups and entry points" below.
- Repeating rows define one per-row order (for example Color, Name, Value, Delete), then continue to the next row. A popup opened from a control inside a repeating row (N.1, N.2) repeats with the row: spec it once and say it repeats per row.
- **Close control position:** by default the Close (X) is the first stop of an overlay's tab order, even if it is drawn at the visual end; say so in a NOTE and record a finding if the DOM order must change. If the design places Close last in the content, keep it last and record that as the proposed order instead. Pick one per overlay and state it.
- **Numbering follows tab order, and initial focus can be any stop.** If a dialog's Close button is first in the tab order but focus starts on the first input, Close is stop 1, the input is stop 2, and stop 2 carries the initial-focus badge.
- Conditional controls (revealed by a checkbox, enabled by another field) are in the tab order only when visible and enabled. Mark them as conditional.

## Surfaces, popups and entry points

Use one model so counts and numbering are consistent.

| Thing | What it is | How to spec it | Numbering and counting |
|---|---|---|---|
| **Surface** | A page area the flow touches, or an overlay that **holds focus**: dialog, side panel, alert (confirmation) dialog | Its own section: behavior box, initial focus, trap, rows | Restarts at 1. Counted as a surface; its rows are counted as stops |
| **Entry point (trigger)** | The control that opens something | A normal stop on the surface it lives on. If that page area is otherwise unspecced, make a small "Page: {area}" surface containing only the stops the flow touches | Counted as a stop of that surface |
| **Popup** | A child list or picker opened from a control and returning to it: menu, listbox or combobox list, date or color picker, non-trapping popover | A sub-table under the opening control's row, or inside its KEYBOARD and RESULTS lines if short | Numbered N.1, N.2 under the opening control N. Reported separately as "popup stops" |
| **Status message (toast)** | Live feedback | A Results line on the triggering action. A toast with a focusable control (Dismiss, Undo) becomes a small surface with one row per control | Counted as a surface only if it has focusable controls |

Report counts as "S surfaces, N stops (of which K conditional) (plus P popup stops), F findings (of which O open questions)", computed from the finished spec. **Conditional stops count as stops.** The builder prints this line.

A control that opens a popup and a dialog that opens another dialog follow the same rule: the second dialog is a new surface that restarts at 1; the popup is a child of its control.

## Dialogs and focus traps

- A modal surface (dimmed or covered background, `aria-modal="true"`) makes the page behind **inert**: no Tab, no screen reader browse access, no clicks. Specify `inert` (or equivalent) on the background, not just a visual overlay.
- Initial focus: the first input for form dialogs; the least destructive button for confirmation dialogs.
- Tab from the last control wraps to the first; Shift+Tab from the first wraps to the last. Esc closes.
- On close, focus returns to the element that opened the dialog. If that element no longer exists (deleted item), move focus to the nearest sibling, or to the container heading if none.
- Confirmation dialogs are two-button traps (`role="alertdialog"`). Esc behaves like Cancel.
- Toolbars and maximize/minimize/close window controls inside composer dialogs are reachable with Shift+Tab from the first field.

## Container (card / widget) model

Applies to widgets, cards, tables, timelines and charts on dashboard-like pages.

1. Tab lands on the **container**. The screen reader announces the container name and, when applicable, how many actionable items it holds ("Sales summary widget with three metrics inside").
2. **Enter** intentionally enters the container; focus moves to its first actionable element.
3. **Tab** again, without Enter, skips the container and moves to the next one.
4. Inside, Tab moves between actionable elements only. Escape or Shift+Tab from the first inner element returns to the container.
5. Non-actionable metrics announce label and value only (no "button", no "clickable"). Actionable metrics announce label, value, then the role ("Accounts 25.13k, button").
6. Row-like content (timeline entries, table rows): Tab visits only actionable elements inside the **current** entry. Moving between entries uses Arrow Up/Down (when the design defines it) or the screen reader's row/table navigation.
7. Charts built on a library that ships accessibility (for example a charting library with an accessibility module) rely on the library's announcements. Document only custom behavior layered on top.

Open question to record when relevant: whether non-clickable cards should be focus stops at all. The conservative default is **no**: focus only actionable items, and give every non-actionable card content a readable text alternative in browse mode.

## Menus (button that opens a menu)

- Enter / Space / Down Arrow opens; focus moves to the first item.
- Up/Down move, Home/End jump, type-ahead optional, Enter/Space activate, Esc closes and returns focus to the menu button, outside click closes.
- Disabled items stay reachable and announce "dimmed" or "disabled".
- Menus open on click or key only, never on hover.

## Tabs

- Tab list is one stop. Left/Right Arrow move between tabs. Enter/Space selects when tabs are manually activated; otherwise arrow selection activates.
- Tab from the tab list moves into the active panel's first actionable element.

## Search with scope selector

- Compound control wrapped in `role="search"`. Tab order: scope selector, search input, search button.
- Scope dropdown options are arrow-navigated, not tabbable. After a selection, focus moves to the search input (scope is a preparatory step, the next action is typing).
- Esc in the dropdown closes it without changing scope and returns focus to the trigger. Esc in the input clears text and does not close a parent container.
- Placeholder reflects the chosen scope. Enter submits. Results count goes to a polite live region after the user stops typing (200 to 300 ms debounce), not on every keystroke.

## Rich text editor

- Toolbar is one composite stop (roving tabindex, Left/Right Arrow). Focus stays in the toolbar while toggling; Tab leaves to the editing area ("Message body, rich text editor").
- A link in focus exposes its popover actions (Open, Edit, Delete) to Tab.
- Arrow keys inside a toolbar must not scroll the page.
- Inserted AI or template content: announce the result in a polite live region and return focus to the editor body.

## Date picker

- Input opens the calendar on Enter or the picker button. The calendar is a dialog with a grid.
- Focus lands on the selected date, otherwise today. Arrow keys move by day and week; Home/End jump to week start/end; Page Up/Down change month; the month/year heading is a button that opens a year then decade view.
- Esc closes and returns focus to the input. Date ranges announce start and end.

## Data grids and tables

- Default: Tab moves between actionable cells (links, buttons, checkboxes) only. Cell-by-cell reading of non-actionable values uses the screen reader's table commands.
- A true interactive grid (`role="grid"`): arrow keys move between cells, Tab exits at grid boundaries, no keyboard trap, Enter on an actions cell opens its menu.
- Sortable column header: Enter / Space cycles none, ascending, descending, and the new state is announced in a polite live region. Sorting must not move focus away from the header. A header filter input sits after the sort control and is reached with Tab.

## File upload

- Browse button is the focus stop; drag and drop is a mouse enhancement and not required for keyboard users. The drop zone text is read in browse mode, not Tab mode.
- Selected files are listed ("name, size, file 1 of 3") with a Remove button each.
- Upload/Submit stays disabled (and, per the project's decision, either removed from the tab order or aria-disabled with a reason) until requirements are met.
- Progress and results use a polite live region: "Uploading 1 file", "Upload complete". Limit errors are announced and attached to the control.
