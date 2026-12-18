# Component recipes

Ready-to-adapt spec rows for common product UI. Replace bracketed values with the real labels from the design. Each recipe gives SCREEN READER, KEYBOARD, RESULTS.

## Add or create dialog (form)

- **On open** (continuous stream): "[Dialog title], dialog." + description + "[First field], edit text, required."
- Stops: Close (X) > fields in visual order > secondary actions > Cancel > primary action. Tab from the primary action wraps to Close.
- Dependent field disabled until prerequisites are met: "[Field], combo box, required, disabled. Select a [prerequisite] to enable." When it becomes enabled: polite "[Field] enabled."
- Template or "apply" buttons: disabled with reason until both account and type exist; on activation announce "Template applied. Notes updated."
- Composer dialogs with window controls: Shift+Tab from the first field announces "Close, button", "Maximize, button", "Minimize, button".

## Date and time fields

- "Activity date, January 27, 2026, combo box, collapsed, required."
- Calendar: "Calendar, dialog. February 2026. Grid, 7 columns, 5 rows." Focus on the selected day: "10, selected."
- Duration or numeric: "Duration in minutes, spin button, required."
- After close, focus returns to the input, which announces the new value.

## Add task or inline add row

- "Add task, group." Fields: "Title, edit text, required." "Due date, combo box, collapsed." "Assignee, combo box, collapsed. Selected: [name]."
- Save row: "Save task, button." Focus moves to the new task summary or back to the Add Task button.
- Cancel row: "Cancel task, button." Removes the unsaved row; focus returns to Add Task.
- Delete: "Delete task, button." Announce "Task deleted." and move focus to the nearest sibling.
- Saved task summary: "Task: [title], due [date], assigned to [name]."

## Repeating rows (colors, names, values, delete)

- Each row is a labelled group ("Group 1"). Per-row order: Color, Name, Value, Delete.
- Color: "Group 1 Color, [current color], button." Opens a color picker dialog with a swatch grid; arrows move, Enter selects, Esc closes.
- Delete: "Delete Group 1, button." At the minimum row count use `aria-disabled="true"`: "Delete Group 1, button, dimmed." If the delete icon is hover-only, it must also show when any control in its row has focus (record it as a finding). After deleting a row, focus moves to the next row's first control, else the previous row's, else the Add button; if the last remaining row is deleted, keep one empty row or move focus to Add.
- Add: "Add Group, button." Focus moves to the new row's first control; polite "Group N added." On delete, polite "Group N removed."

## Checkbox that reveals a control

- "Include records with empty value in, checkbox, unchecked." Space toggles.
- When checked, the dependent dropdown becomes visible and focusable and the result announces "checked. Select a group from dropdown." Mark it as a conditional stop (dashed badge).
- When unchecked, the dependent control leaves the tab order and its value is retained or cleared per the design; state which.

## Confirmation dialogs

- `role="alertdialog"`. "[Title], dialog" + description. Initial focus on Cancel.
- Two-button trap: Tab/Shift+Tab alternate Cancel and the confirming button. Esc cancels. Enter activates the focused button.
- These are separate surfaces: numbering restarts at 1.
- Standard copy: "Unsaved Changes, dialog. You have unsaved changes. Are you sure you want to close?" with Cancel and Discard.
- Dirty-state rule: closing a form via Cancel, Close or Esc opens Unsaved Changes only if changes exist.

## Drop-down view selector with row actions

- "Default View, View selector, combo box, collapsed." Opens a listbox: "Default View, option, selected, 1 of 4."
- Arrows move, Enter applies the view, Tab moves into row actions (Edit, Delete) of the highlighted option, Esc closes and returns focus.
- After selection focus returns to the trigger: "[View], button, collapsed."
- Disabled actions: "Edit view, menu item, disabled."

## Filter builder dialog

- Dialog: "Configure Filters, dialog."
- Row order: Field, Operator, Value, Add, Delete, then the next row's Field. Each combobox: "Field, Owner, collapsed, combo box."
- Add/Delete are visible to screen reader users even if visually shown on hover.
- Advanced logic input: "Advanced logic, edit text. (A AND B AND C)." Helper text read as description. Invalid: "Advanced logic, edit text, invalid entry."
- Validation on Save: "Error. Select valid filter configuration." Focus the first invalid control: "Filter D, Select a field, combo box, invalid."
- Footer: Save (first focus on open of footer), Cancel, Close. Live results: "Owner filter applied: All Users."
- Optional jump keys (Ctrl/Cmd+G next filter group, Shift+G previous) only if the design provides them; document them as additions.

## Column picker or settings dialog

- "Add Columns, dialog." Search first: "Search, edit text, no value, placeholder: Search column name."
- Section headers are real headings ("Standard, section header").
- Each item: name, data type, then control state: "Task Name, Text, checkbox, checked, disabled."
- Result counts after a 200 to 300 ms pause: "Search results: 21 results found. Standard, 14 items. Call To Action, 7 items." Empty: "0 results found. No matches for 'relat'."
- Down Arrow from the input enters the results; Up/Down move; Space toggles; Enter on a section header expands it.
- When focus reaches the footer, the primary action (Apply) is the focus target.

## Timeline or activity feed

- Widget header: "Timeline, widget." Menu, view selector, filters and search precede the list.
- Entry: "[Type] activity from [Account]. Subject: [x]. By [author]. [timestamp]. 1 comment, button, collapsed."
- Inside an entry, Tab visits actionable items only: account link, comment button, action buttons. Arrow Down moves to the next entry.
- Expanded detail panel Tab order: right-column interactive items (only clickable ones), comment input, comment editor actions, existing comments with links or actions. Non-interactive values stay text.
- Comment posted: polite "Comment posted." Focus returns to the comment input (preferred) or the new comment.
- Load failure: live "Failed to load events." and a focusable "Retry, button" appended to the list.

## Detail dialog with history or table

- Open: focus on Close. "[Title], dialog. 4 entries. Close, button."
- A read-only history table is not focusable by row; the screen reader reads "Table with 3 columns, 4 rows." then headers and cells.
- On close, announce optionally "[Title] closed." and return focus to the trigger ("Last modified by: [name], button, collapsed.").
- Space must not close a pane just because Close holds initial focus; verify the initial focus choice.

## Share dialog

- Dialog heading h2: "Share Project Plan". Close (X) first, search second.
- Search: "Search, combo box, collapsed. Type at least 2 characters to start searching." Results: "3 results available." Option: "[Name], [email], 1 of 3." Select: "Added [name]."
- Recipient chips are focusable only if interactive. Disabled "Preview and send" announces why.
- Send: "Sending invite..." then a result announcement.

## Email composer

- Dialog "Send email, dialog." Fields in order: To, From, Reply to, BCC checkbox, Subject, formatting toolbar, body, attachments, Cancel, Send.
- Smart/AI menu: "Smart actions, menu button, collapsed." Open: "Menu, 6 items." Items announce submenu. Apply: "Applying [action]." then polite "Response updated. Use arrow keys to review." Discard or insert returns focus to "Message body, rich text editor."
- Bounced address error: "To, edit, invalid. One or more email addresses are in the bounced list: [address]."
- After success, focus returns to the control that opened the composer (for example the More icon).

## Accordion section with metrics and inputs

- Header "[Name], button, collapsed/expanded." Currency or numeric inputs: "Baseline currency, edit, blank" or "..., edit, USD". Arrow keys move the caret and never move focus.
- Chart inside: "[Name] chart" with summary text; library accessibility handles internals.

## Dashboard cards

- "Sales Summary, widget. Press Enter to open, Tab to skip." Prefer the container model in keyboard-patterns.md; use these strings only if the project has adopted them.
- Chart segments: "Distribution by Status, 0-50, 1 account, button."
- Empty or no data: "Satisfaction score, no data available, button." and a description of why.

## Empty states

- Title and description are announced right after a view is selected, without any action.
- Tab highlights the primary empty-state button ("Create task"). Disable or hide search and group controls when there is nothing to search.

## Mass edit and read-only metrics

- Arrow keys read (screen reader virtual cursor) all content including non-clickable values. Tab visits only interactive elements ("ACME LOONEY, link", "Select row 2, checkbox").

## Column header menu (icon in a table header)

- Trigger is an icon-only button in the header cell: "More options for [Column], button, collapsed." Name it with the column.
- If the icon appears only on hover, it must also appear on keyboard focus of the header cell or the button, and the button must be in the tab order of the header. Record "hover-only" as a finding.
- Opening: Enter, Space or Down Arrow; focus moves to the first item. Items are `role="menuitem"`; Esc closes and returns focus to the trigger.
- Some columns (aggregated or unsupported types) have no trigger. State which columns expose it; do not leave a stop that does nothing.
- Choosing an item that opens a panel or dialog: focus moves into it; on close, return to the trigger if it still exists.

## Multi-select with chips and overflow

- Trigger shows selected values as chips, each with a remove button: "[Value], remove, button."
- Overflow chip ("+2"): name it "+2 more selected, button" and have it open the list (selected options first). Do not let a single x remove several values unless the label says so ("Remove 2 more values").
- Open popup: search input first (if long lists), then checkbox options. Selected options announce "checked", with position "1 of 3".
- Keys: Enter / Space opens; Down Arrow moves from search to options; Space toggles; Esc closes and returns to the trigger. Left Arrow from the trigger moves to chips; Delete or Enter removes the focused chip.
- States to spec or flag: no results, loading, select all, maximum selections, a value already used elsewhere (`aria-disabled` plus the reason).
- Live announcements, polite and debounced: "3 results available", "[Value] added to [Group]", "[Value] removed".

## Dependent checkbox + control

- A checkbox that enables a control beside it ("Include records with empty value in [Select]") keeps the control visible but disabled until checked.
- Disabled control: "Select Group, combo box, required, disabled. Check [checkbox label] to enable." It is a conditional stop (dashed badge): out of the tab order while disabled, in it when enabled. If the project prefers `aria-disabled` focusable controls, state that instead.
- When the checkbox is toggled, announce the change politely: "Select Group enabled."
- Record what happens to the control's value when the checkbox is cleared, and what the default behavior is when it stays unchecked (dev notes often state this).

## Color swatch picker

- Swatch button: "[Item] Color, [color name or none selected], button." Never rely on color alone: show or announce a name, and give an indicator for the selected swatch (check mark plus name).
- Picker dialog: swatches as a grid or radio group; arrows move, Enter selects, Esc closes and returns focus.
- Check non-text contrast of pale swatches against their background (3:1); if they cannot pass, add a border or label.
- If the color identifies something in a chart or report, the same name must appear there.

## Always-enabled Save (validate on activation)

- When a primary action looks enabled in every state, it validates on activation: "Save, button."
- On error: focus moves to the first invalid field and a polite or alert announcement reads "Error. [message]". With several errors, announce the count first ("3 errors").
- Inline error text is tied to its field with `aria-describedby`, and the field gets `aria-invalid="true"`.
- On success: close the surface, announce the result with a status toast, and move focus to a sensible target (see next recipe).

## Result toast and focus after completion

- Toast: follow the toast rule in `screen-reader-strings.md` (polite, no focus move by default; a dismiss button is reachable by Tab and Esc dismisses it; real actions are handled as described there). Auto-dismiss only after 10 to 15 seconds and never while focused.
- Use the toast copy shown in the mock; if none is shown, propose short plain wording and mark it as proposed.
- **Focus after completion:** if the trigger still exists, return focus to it. If the flow reset or removed it (a table cleared, a row deleted), move focus using the default order in `aria-patterns.md` (new item, changed region heading, first control of the new view, page heading). Always record this as an open question when the mock does not say.
