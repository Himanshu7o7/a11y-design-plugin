# Worked example 2: Orders list with bulk delete and undo

A page-level flow, not a dialog: a filterable, sortable table, a bulk action bar that appears on selection, a confirmation dialog and a toast with an action. It shows popup numbering (N.1), a conditional composite toolbar, sort and selection announcements, focus after deleting rows, and the toast-with-action rule. The flow is illustrative, described from a typical mock.

Read together with `example-output.md` (a modal form). Copy the structure, not the content.

**Scope:** the user filters and sorts orders, selects several rows, deletes them from a bulk bar, confirms, and sees a toast with Undo.
**Counts:** 3 surfaces, 16 stops (12 + 2 + 2), 8 popup stops, 9 findings.

## Surface A: Page: Orders list

- Behavior: normal page. Only the stops the flow touches are specced.
- Initial focus: none (page load). Focus enters the page content in DOM order.
- ARIA: landmarks `banner`, `navigation`, `main`; page title is the h1 "Orders"; the table is a real `<table>` with a caption.

| # | Element | Announcement and keyboard |
|---|---|---|
| | **FILTER BAR** | |
| 1 | Search orders | **SCREEN READER:** "Search orders, search, edit text, blank" <br> **KEYBOARD:** type to filter after a 300 ms pause; Esc clears the text. <br> **RESULTS:** polite "24 orders found." (not per keystroke) |
| 2 (composite) | Status filter | **SCREEN READER:** "Status, combo box, collapsed, All" <br> **KEYBOARD:** Enter, Space or Down Arrow opens; Esc closes and returns here. <br> **RESULTS:** polite "Status filter: Paid. 12 orders found." |
| 2.1 | Option: All | "All, option, selected, 1 of 4" · Up/Down moves, Enter selects. |
| 2.2 | Option: Paid | "Paid, option, 2 of 4" |
| 2.3 | Option: Pending | "Pending, option, 3 of 4" |
| 2.4 | Option: Refunded | "Refunded, option, 4 of 4" |
| 3 | Export (menu button) | **SCREEN READER:** "Export, menu button, collapsed" <br> **KEYBOARD:** Enter, Space or Down Arrow opens; focus goes to the first item; Esc closes and returns here. |
| 3.1 | Export as CSV | "Export as CSV, menu item" · Enter downloads; polite "Export started." |
| 3.2 | Export as PDF | "Export as PDF, menu item" |
| | **BULK BAR (appears when 1 or more rows are selected)** | |
| 4 (composite, conditional) | Bulk actions toolbar | **SCREEN READER:** "Bulk actions, toolbar. 3 orders selected." <br> **KEYBOARD:** Tab enters the toolbar; Left and Right Arrow move between Archive, Delete and Clear selection; Tab exits. <br> **NOTE:** in the DOM before the table so it is reached after the filters. It is not announced on every selection; the selection count is a polite live region: "3 orders selected." |
| | **TABLE** | |
| 5 | Select all (checkbox) | **SCREEN READER:** "Select all orders on this page, checkbox, mixed" (not checked / checked) <br> **KEYBOARD:** Space toggles. <br> **RESULTS:** polite "10 orders selected." |
| 6 | Sort by Date (column header button) | **SCREEN READER:** "Date, column header, sorted descending, button" <br> **KEYBOARD:** Enter or Space cycles ascending, descending, none; focus stays on the header. <br> **RESULTS:** polite "Sorted by Date, ascending." |
| 7 | Sort by Total | Same pattern: "Total, column header, not sorted, button". |
| 8 | Row checkbox (repeats per row) | **SCREEN READER:** "Select order 10482, checkbox, not checked" <br> **KEYBOARD:** Space toggles. <br> **RESULTS:** polite "1 order selected." |
| 9 | Order number link (repeats per row) | **SCREEN READER:** "Order 10482, link. Paid, 2 items, $84.20" <br> **KEYBOARD:** Enter opens the order. |
| 10 (composite) | Row actions menu button (repeats per row) | **SCREEN READER:** "Actions for order 10482, menu button, collapsed" <br> **KEYBOARD:** Enter, Space or Down Arrow opens. <br> **NOTE:** the icon is hidden until row hover in the mock; it must also show when any control in the row has focus. |
| 10.1 | Edit | "Edit order 10482, menu item" |
| 10.2 | Delete | "Delete order 10482, menu item" · opens surface B for one order. |
| | **PAGINATION** | |
| 11 | Previous page | **SCREEN READER:** "Previous page, button, dimmed" on page 1 (`aria-disabled`) <br> **KEYBOARD:** Enter or Space. |
| 12 | Next page | **SCREEN READER:** "Next page, button" <br> **RESULTS:** table updates; polite "Page 2 of 5"; focus moves to the table caption (the old control still exists, but the content changed). **NOTE:** the page status is static text, not a stop; the current page control, if a page list is added, carries `aria-current="page"`. |

## Surface B: Delete confirmation

- Behavior: opens from Delete in the bulk bar or a row menu. `role="alertdialog"`, background inert.
- Initial focus: Cancel (the safe action).
- Focus trap: two buttons; Tab and Shift+Tab alternate; Esc cancels.
- ARIA: `role="alertdialog"` `aria-modal="true"` `aria-labelledby` `aria-describedby`.

Continuous announcement stream on open: "Delete 3 orders, dialog." "This cannot be undone after the undo window closes." "Cancel, button."

| # | Element | Announcement and keyboard |
|---|---|---|
| 1 (initial focus) | Cancel | **SCREEN READER:** "Cancel, button" <br> **KEYBOARD:** Enter or Space closes; focus returns to the control that opened it. |
| 2 | Delete 3 orders | **SCREEN READER:** "Delete 3 orders, button" <br> **KEYBOARD:** Enter or Space confirms. <br> **RESULTS:** dialog closes; rows removed; polite "3 orders deleted."; focus moves to the next row's checkbox, else the previous row's, else the table caption (default order in `aria-patterns.md`); toast appears. |

## Surface C: Toast with action

- Behavior: appears after deletion for 10 seconds; polite status; no focus move (toast rule, `screen-reader-strings.md`).
- ARIA: `role="status"`.

| # | Element | Announcement and keyboard |
|---|---|---|
| 1 | Undo | **SCREEN READER:** live "3 orders deleted." then, when reached, "Undo, button" <br> **KEYBOARD:** Tab reaches it while the toast is visible; Enter or Space restores the rows; polite "3 orders restored." Focus moves to the first restored row's checkbox. <br> **NOTE:** the same restore is also available persistently from "Recently deleted" (proposed), so keyboard users who miss the window are not stranded. |
| 2 | Dismiss | **SCREEN READER:** "Dismiss, button" <br> **KEYBOARD:** Enter, Space or Esc. The timer pauses while the toast has focus or hover. |

## Tab order

- A: Search > Status > Export > [Bulk toolbar, when rows are selected] > Select all > Sort Date > Sort Total > [per row: Row checkbox > Order link > Row actions] > Previous > Next
- B: Cancel > Delete > wraps
- C: Undo > Dismiss (while visible)

## ARIA implementation

| Element | Attributes |
|---|---|
| Filter bar | search input `role="searchbox"` in a `role="search"` region |
| Status filter (A2) | `role="combobox"` `aria-expanded` `aria-haspopup="listbox"`; options `role="option"` `aria-selected` |
| Menus (A3, A10) | button `aria-haspopup="menu"` `aria-expanded`; `role="menu"` / `role="menuitem"` |
| Bulk toolbar (A4) | `role="toolbar"` `aria-label="Bulk actions"`; roving tabindex; selection count in `aria-live="polite"` |
| Table | `<table>` with `<caption>`; `<th scope="col">`; sorted header `aria-sort` |
| Select all (A5) | checkbox with `aria-checked="mixed"` when partly selected |
| Confirmation (B) | `role="alertdialog"` `aria-modal="true"` `aria-labelledby` `aria-describedby`; page behind inert |
| Toast (C) | `role="status"`; buttons labelled |
| Decorative icons | `aria-hidden="true"` |

## Findings and open questions

- **F1:** status badges (Paid, Pending, Refunded) are color-coded in the mock; the text must carry the status and the color must not be the only cue.
- **F2:** the row actions icon is hover-only. It must show on keyboard focus of any control in its row.
- **F3:** selecting rows reveals the bulk bar; where focus goes (it stays on the checkbox) and how the bar is announced is not drawn. Proposed: focus stays, count announced politely.
- **F4:** the sort state is shown by an arrow icon only. `aria-sort` and a text announcement are required.
- **F5:** focus after deleting rows is undefined. Proposed: next row checkbox, else previous, else the table caption.
- **F6:** Undo exists only in the toast. Proposed: also provide "Recently deleted" so the action is not time-limited for keyboard users.
- **F7:** the empty state ("No orders match") is not drawn. Proposed: a status message, a heading and a "Clear filters" button; focus stays on the filter that changed.
- **F8:** long customer names truncate in the table with no way to read them in full. Proposed: the full text in the link's accessible name and a tooltip on focus.
- **F9 (assumed defaults):** DOM order follows focus order; the page title is h1 and surface titles are h2; landmarks are banner, navigation, main; the dimmed page behind the confirmation is inert.

## Screen state log

| Screen | State shown | What it adds |
|---|---|---|
| 1 | Default list | Surface A stops |
| 2 | Status filter open | Popup 2.x |
| 3 | Three rows selected, bulk bar | Conditional toolbar, selection count |
| 4 | Confirmation open | Surface B |
| 5 | After delete, toast | Surface C, focus after deletion |
