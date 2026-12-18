# Design review checks that affect accessibility

Apply these when reading a mock. Report violations as findings. They are product-neutral; if the user states their own design-system rules (tokens, component behavior), follow those and note any conflict.

## Interaction defaults

Use these unless the user's design system says otherwise, and state the choice in the spec:

- **Open on click or key, never on hover.** Dropdowns, menus and popovers must not depend on pointer hover.
- **Every overlay has a visible, named close control** (Close, X) that is the first or last focus stop, plus Esc. Confirmation dialogs may omit the X if Cancel and Esc exist.
- **One primary action per container.** Footer actions are consistent in position; the secondary or back action is on the opposite side.
- **Links vs buttons:** navigation is a link, an action is a button. A link that opens a new tab or window says so ("opens in a new tab"), and the visual indicator has a text equivalent.
- **Search:** state whether it applies automatically (after N characters) or on Enter and keep it consistent per surface. A collapsed search icon is a keyboard-operable button that reveals the field.
- **"All" default in filters:** when nothing is selected the control reads "All"; with several values selected a clear control is keyboard reachable, not hover-only.
- **Toasts and banners:** toasts do not steal focus unless they hold actions, never auto-dismiss while focused, and stay above overlay masks. Banners appear in a predictable place in reading order and push content down instead of covering it.
- **Tooltips:** available on keyboard focus as well as hover; never the only place critical information lives; icon-only buttons need an accessible name even when a tooltip exists.
- **Hover and focus are separate states.** Every interactive element needs a visible focus indicator that does not rely on hover.

## Visual checks to run on every mock

| Check | Rule |
|---|---|
| Text contrast | 4.5:1 for text under 18px (or 14px bold); 3:1 for large text |
| Non-text contrast | 3:1 for borders of inputs, icons, focus rings, chart marks |
| Focus indicator | Visible, at least 2px, 3:1 against adjacent colors, not clipped by containers |
| Disabled text | Exempt from contrast, but disabled controls that carry information need another cue |
| Color only | Status (healthy, at risk), chart series, required markers need text or shape too |
| Target size | Pointer targets at least 24 x 24 CSS px, with spacing (WCAG 2.2 target size minimum is a good floor) |
| Truncation | Truncated text must be available in full (tooltip on focus, or expanded view) |
| Text spacing / zoom | Layout survives 200% zoom and 320px width reflow without loss |
| Forced colors | Outlines, borders and icons survive a high-contrast theme. Browser forced-colors emulation checks outlines but is not the same as a real high-contrast theme |
| Reduced motion | Animations (loaders, toasts, expand) respect `prefers-reduced-motion` |
| Contrast of colored labels | Text on a colored fill (status chips, pills) is checked against that fill, not the page background |

## Consistency findings worth raising

These show up often and affect keyboard and screen reader users:

- Two different components for the same job (two "more" icons, two tooltip styles, two full-screen icons): specify once, announce the same way.
- A control missing a hover, focus, open or error state (chevron not changing, no clicked state).
- Hover-only reveals (delete icons, row actions) with no keyboard equivalent.
- Disabled controls hidden instead of disabled with a reason.
- An icon with a number or count that needs a larger hit area and a combined accessible name.
- A modal or side panel whose Close button comes after the content in DOM order (acceptable only if stated as the proposed order; the default is Close first, see `keyboard-patterns.md`).
- Truncated labels in dropdowns with no way to read the full value.
- Placeholder text used as the only label.
- Required fields marked only by color or an asterisk with no text alternative.
