# Screen reader announcement conventions

Write announcements as exact quoted strings. Order: **name, role, state, value or description**. Keep phrasing predictable so it reads the same across screen readers.

## Anatomy

1. **Role**: dialog, alertdialog, combobox, listbox, option, button, menu item, link, text input ("edit text"), checkbox, switch, radio button, tab, heading level N, toolbar, table, grid, region.
2. **Name**: visible label, or an `aria-label` for icon-only controls. Icon-only controls always get a name.
3. **State**: required, invalid, checked / not checked / mixed, expanded / collapsed, selected, disabled or dimmed, pressed / not pressed, "N of M".
4. **Context**: group label, position, parent record. Repeated items use their own name once they have one ("Delete Technology, button") and their position while empty ("Delete Group 1, button").
5. **Value or description**: current value, helper text through `aria-describedby`.

## Templates

| Element | Announcement |
|---|---|
| Dialog | "Create task, dialog." then description, then the focused element |
| Required text input | "Name, edit text, required." |
| Read-only input | "Start date, edit text, read only, 2026-01-02." |
| Invalid input | "Link, edit text, required, invalid." then the error text through `aria-describedby` |
| Combobox, collapsed / expanded | "Owner, combo box, collapsed, Alex Morgan." / "Owner, combo box, expanded." |
| Searchable combobox | "Account, combo box, searchable, required, collapsed. Type to search." |
| Listbox option | "Default View, option, selected, 1 of 4." |
| Multi-select option | "[Option], checkbox, not checked" or "[Option], option, not selected, 2 of 9" (pick one and use it consistently with the ARIA roles) |
| Chip with remove | "[Value], remove, button." |
| Overflow chip | "+3, button" (opens a popover listing all) |
| Checkbox | "Select all items, checkbox, not checked." / "mixed" |
| Switch | "Show only unread, switch, off." Space toggles: "On." |
| Tab | "Customers, tab, selected, 1 of 3." |
| Toggle button | "Bold, toggle button, not pressed." |
| Menu button | "Smart actions, menu button, collapsed." Menu: "Menu, 6 items." |
| Menu item | "Edit, menu item." Submenu: "Translate, menu item, has submenu." |
| Disabled button | "Save, button, dimmed." plus the reason when one exists (see below) |
| Icon button | "Favorite, button, not selected." On toggle: "Favorite, selected." |
| Heading | "Inbox, heading level 1." |
| Link | "Acme Corp, link." State when it opens a new tab: "opens in a new tab." |
| Table | "Inbox table, 4 columns and 10 rows." then column headers once |
| Table row | "Row 3." then each cell in order |
| Sortable header | "Column 1, COUNT of Name. Sortable. No sort applied. Press Enter or Space to sort ascending." |
| Widget / card | "Sales Summary, widget. Press Enter to open, Tab to skip." |
| Actionable metric | "Accounts, 25.13k, button." |
| Non-actionable metric | "ARR, USD 500,000." (no role suffix) |
| Timeline entry | "Update activity from [Account]. Subject: [x]. By [author]. [date, time]. 1 comment, button, collapsed." |
| Comment button | With count: "Comments, 1 comment, button." Zero: "Comments, button." |
| Search | "Search, edit text, blank." Results: "Search results: 21 results found." |

## Disabled and conditional controls

- Prefer `aria-disabled="true"` over `disabled` so the control stays focusable and can explain itself.
- A disabled control announces why: "Type, combo box, required, disabled. Complete Account, Owner, and Due Date to enable."
- Three accepted patterns for disabled primary actions (pick one per project and state it in the spec):
  1. Disabled and removed from the tab order, with a visible explanation elsewhere in the form.
  2. Disabled but focusable, announcing a reason: "Save, button, disabled. Complete required fields to enable."
  3. Always enabled; activating it validates, shows an error summary and moves focus to the first invalid field. This is the most robust for screen reader users.
- Conditional reveal: when a control appears or becomes enabled, announce it politely: "Activity type enabled." or "checked. Select a group from dropdown."

## Live regions

Use `aria-live="polite"` for non-urgent updates and `role="alert"` only for errors that need interruption. Specify the exact string and politeness for every dynamic change. Typical strings:

- Results: "N results available" (debounced, not per keystroke); "No results."
- Add/remove: "Group 3 added." "Task deleted." "Share for [user] updated." "[n] shares remaining."
- Progress: "Uploading 1 file." "Upload complete." "Sending invite..."
- Status: "Comment posted." "Link added." "Template applied. Notes updated." "Report data refreshed." "Table updated." "Filtered results. 12 rows."
- Failure: "Failed to load events." followed by a focusable "Retry, button".

Do not announce on every keystroke and do not duplicate what focus already announces.

## Error and validation

- Inline error text is tied to the field with `aria-describedby` and the field gets `aria-invalid="true"`.
- On submit with errors: move focus to the first invalid field and announce "Error. [message]". With several invalid rows, use an error summary or announce the count, then focus the first.
- Error state announcement: "Filter D, Select a field, combo box, invalid."
- Messages say what is wrong and how to fix it ("The URL isn't valid. Please update it.").

## Toasts and banners

- **Default: a toast never moves focus.** It is announced through a polite live region. The toast itself does not take focus when it appears. A dismiss button is not the toast's action, but if it is focusable it is still listed as a stop (surface C, stop 1): reachable by Tab while the toast is visible.
- **Toast with a real action** (Undo, Retry, View): announce the message and the action, keep the action reachable by Tab in a predictable place, and offer the same action somewhere persistent when possible. Move focus to the action only when the toast is the sole route to a time-critical action, and restore focus to the previous element when it closes. State which choice the spec makes and mark it proposed.
- Esc dismisses a toast only while the toast (or its dismiss button) has focus; focus then returns to the element that had it before. A toast that never received focus is not affected by Esc. Auto-dismiss only after 10 to 15 seconds, and never while it holds focus.
- Page-level banners are static text placed after the header in DOM order, announced as a region or status.

## Tooltips

- Tooltip content is announced on focus ("Group Send Mode information, button. [tooltip text]"), through `aria-describedby` or `aria-description`.
- Icon-only buttons need an accessible name even when a tooltip exists.

## Copy interaction

Copy icon states: enabled (icon only), hover or focus (reveals "Copy"), clicked (success icon, "Copied"). Announce the result politely: "Copied to clipboard."
