# Worked example: Create Grouped Field (Picklist)

A complete spec for a modal that creates a grouped field from a source field. Use it as the quality bar for structure, density and wording. It shows conditional stops with their own rows, confirmation dialogs as separate surfaces that restart numbering, and a complete ARIA table.

**Title:** Create grouped field — Picklist
**Pills:** Modal dialog, Focus trap, Multi-select combobox
**Subtitle:** Opens from the column header of a text field. Groups values of one source field into named, colored groups.

## Behavior box

- **Behavior:** Modal opens from "Create Grouped Field" in the column header. Focus moves to the Grouped Field Display Name input.
- **Initial focus:** Grouped Field Display Name input.
- **Focus trap:** Tab from Save Field wraps to Close (X); Shift+Tab from Close wraps to Save Field.
- **ARIA pattern:** `role="dialog"` `aria-modal="true"` `aria-labelledby` (title) `aria-describedby` (description).

## Continuous announcement stream on open

1. Dialog context: "Create Grouped Field, dialog"
2. Description (aria-describedby): "Set up groups based on a single source field..."
3. Focused element: "Grouped Field Display Name, required, edit text, Region Group"

All three are announced together. The dialog context wraps the focused element.

## Main dialog

Initial focus is stop 2 (Display Name). Close is stop 1 in tab order.

### DIALOG HEADER

| # | Element | Spec |
|---|---|---|
| 1 | Close button (X) | SR: "Close, button". KB: Enter/Space closes (opens Unsaved Changes if the form is dirty). Tab moves to Display Name. Focus wraps here from Save Field. |

### FORM FIELDS

| # | Element | Spec |
|---|---|---|
| 2 (initial focus) | Grouped Field Display Name | SR: on open as part of the stream; on return "Grouped Field Display Name, required, edit text, [value]". KB: receives focus on open; Shift+Tab to Close; Tab to Source Field. |
| 3 | Source Field dropdown | SR: "Source Field, required, combobox, collapsed, [value]". Expanded: "... expanded" + live "N results available". KB: Enter/Space opens, arrows navigate, Enter selects, Esc closes. RESULTS: changing the source field when groups exist opens the Change Source Field confirmation (surface B). |
| 4 | Grouped Field Description | SR: "Grouped Field Description, edit text, multi-line". KB: Tab moves to the first group row Color; standard text editing. |

### GROUP ROW (per row: Color > Name > Value > Delete)

| # | Element | Spec |
|---|---|---|
| 5 | Color | SR: "Group 1 Color, [color], button". Opens "Color picker, dialog" with a swatch grid. KB: Enter/Space opens, arrows navigate the grid, Enter selects, Esc closes and returns focus. |
| 6 | Group Name input | SR: "Group 1 Name, edit text, [value]". KB: Tab to Value. |
| 7 (composite: combobox + chips) | Value multi-select | SR: collapsed "Value, combobox, collapsed, N items selected"; expanded "Value, combobox, expanded" + live "N results available"; option "[Option], checkbox, not checked / checked"; chips "[Value], remove, button"; overflow "+N, button" opens a popover listing all. KB: Enter/Space opens, type to filter (10+ values), Select All toggles all, arrows navigate, Space checks, Esc closes. Chips are reached with Left/Right Arrow from the input and removed with Delete/Backspace or Enter on the remove button. |
| 8 | Delete Group | SR: "Delete Group 1, button" or, at minimum rows, `aria-disabled="true"`: "Delete Group 1, button, dimmed". KB: Enter/Space activates. RESULTS: row removed, live "Group 1 removed", focus moves to the nearest group's Color (else Add Group). |

### GROUP ACTIONS

| # | Element | Spec |
|---|---|---|
| 9 | Add Group | SR: "Add Group, button". KB: Enter/Space. RESULTS: focus moves to the new row's Color; live "Group N added". |
| 10 | Include records with empty value in | SR: "Include records with empty value in, checkbox, unchecked". KB: Space toggles. RESULTS: when checked, stop 11 appears: "checked. Select a group from dropdown." |
| 11 (conditional) | Select Group dropdown | SR: "Select Group, required, combobox, collapsed". KB: same as stop 3. Only in the tab order when stop 10 is checked. |
| 12 | Group remaining values as | SR: "Group remaining values as, checkbox, unchecked". KB: Space toggles. RESULTS: when checked, stop 13 appears. |
| 13 (conditional) | "Other" name input | SR: "Remaining values group name, edit text, required". KB: Tab continues to Cancel. Only in the tab order when stop 12 is checked. |

### FOOTER

| # | Element | Spec |
|---|---|---|
| 14 | Cancel | SR: "Cancel, button". KB: Enter/Space closes; opens Unsaved Changes (surface C) if changes exist. |
| 15 | Save Field | SR: "Save Field, button" or `aria-disabled="true"`: "Save Field, button, dimmed. Complete required fields to enable." KB: Enter/Space saves; Tab wraps to Close (X). |

## Surface B: Change Source Field confirmation

Initial focus: Cancel. Trap: two buttons.

| # | Element | Spec |
|---|---|---|
| 1 | Cancel | SR: `role="alertdialog"`: "Change Source Field, dialog. Changing the source field will reset all group configurations." then "Cancel, button". KB: Enter/Space dismisses and returns focus to the Source Field. Esc = Cancel. |
| 2 | Change Field | SR: "Change Field, button". KB: Enter/Space confirms; groups reset; focus returns to the Source Field; live "Group configuration reset." |

## Surface C: Unsaved Changes confirmation

Initial focus: Cancel. Trap: two buttons.

| # | Element | Spec |
|---|---|---|
| 1 | Cancel | SR: "Unsaved Changes, dialog. You have unsaved changes. Are you sure you want to close?" then "Cancel, button". KB: Enter/Space returns to the main dialog at the element that was focused. Esc = Cancel. |
| 2 | Discard | SR: "Discard, button". KB: Enter/Space closes both dialogs; focus returns to the column header control that opened the form. |

## Pattern callouts

**Cross-group exclusion (amber).** When "Exclude Selected From Other Groups" is enabled, values chosen in one group stay in other groups' lists but are `aria-disabled="true"` and announce "[Value], option, dimmed, already selected in [Group Name]". They cannot be toggled.

**Multi-select combobox (green).** Trigger `role="combobox"`, popup `role="listbox"` with `aria-multiselectable="true"`, options `role="option"` with `aria-selected`. A filter input appears at 10+ values. Selections render as chips with individual remove buttons; overflow shows "+N" with a popover.

## Tab order

Main dialog: Close (X) > Display Name > Source Field > Description > [per group: Color > Name > Value > Delete] > Add Group > Include Null > *Select Group* > Remaining values > *Other name* > Cancel > Save Field > wraps to Close.
*Dashed = conditional (Select Group needs stop 10 checked; Other name needs stop 12 checked).*
Surface B: Cancel > Change Field > wraps. Surface C: Cancel > Discard > wraps.

## ARIA implementation

| Element | Attributes |
|---|---|
| Dialog container (main) | `role="dialog"` `aria-modal="true"` `aria-labelledby="dialog-title"` `aria-describedby="dialog-desc"` |
| Source Field (stop 3) | `role="combobox"` `aria-expanded` `aria-haspopup="listbox"` `aria-required="true"` |
| Value multi-select (stop 7) | `role="combobox"` + popup `role="listbox"` `aria-multiselectable="true"`; options `role="option"` `aria-selected`; disabled options `aria-disabled="true"` |
| Group rows (stops 5 to 8) | `role="group"` with `aria-label="Group N"` |
| Disabled buttons (stops 8, 15) | `aria-disabled="true"` (not `disabled`) so they remain focusable |
| Confirmation dialogs (surfaces B, C) | `role="alertdialog"` `aria-modal="true"` `aria-labelledby` `aria-describedby` |
| Group additions and removals | `aria-live="polite"` region: "Group N added" / "Group N removed" |
| Decorative icons | `aria-hidden="true"` |

## Findings and open questions

- Heading level of the dialog title is not specified in the mock; use h2 regardless of visual size.
- Error state for an empty or duplicate group name and for an empty Value selection is not drawn; the spec assumes inline errors with `aria-describedby` and focus on the first invalid field on Save. Confirm with design.
- The mock has no minimum-row indication for Delete; confirm the minimum group count.
- Disabled Save pattern: confirm which of the three accepted patterns the project uses.
