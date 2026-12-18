# Reading a flow economically

Goal: understand every screen and state with as few tool calls as possible, and never lose work to a limit.

## Know the budget first

Figma's connector limits depend on plan and seat. Treat these as planning assumptions and read the connector's own error message if it differs:

| Situation | Typical limit | Plan for |
|---|---|---|
| Starter plan, or a View / Collab seat on any plan | Very small monthly tool-call cap | Screenshots from the user; at most a handful of Figma calls |
| Paid plan with a Full or Dev seat | No small monthly cap; per-minute rate limits | Fewer, batched calls; avoid bursts of 10+ |
| No Figma connector | None | Screenshots only |

With a Figma link, call the connector's `whoami` once at the start. It returns each plan's tier and the user's seat. If the file's team is unknown, use the most restrictive case. Tell the user the result in one sentence: what is likely to work and what will fall back.

## Cheapest reliable read, in order

1. **One structure read** of the flow's top-level node (the section or frame list). It tells you how many screens there are and their names. Do not read each screen's tree separately unless needed.
2. **Ignore screenshot decoration.** Figma frame numbers, labels, dark or grey backgrounds and pasted-in canvases around a screen are not part of the design; read only the screen itself.
3. **Screenshots of distinct states only.** A flow of 12 near-identical screens usually has 4 to 6 distinct states. Read the first, the last, and each screen where a control appears, changes or opens an overlay. Skip repeats.
4. **Ask for the rest.** If the budget runs out or some screens remain unread, ask the user to paste screenshots of those screens. Say which ones.

Screenshots at 1024 to 1440 px on the long edge are enough to read labels and states. Do not request larger sizes unless text is unreadable.

## Large outputs

Structure reads of big flows can exceed the display limit and are saved to a file instead. Do not try to read the whole file. Parse it with a script (jq or Python) to list top-level frames and the text layers per frame. Component instances show only their names, so rely on screenshots for the text inside them.

## Limit errors

On a rate-limit or plan-limit error:

1. Stop calling that tool. Do not retry in a loop.
2. Tell the user in one or two sentences what was read and what was not.
3. Continue with what you have and ask for screenshots of the missing screens.
4. If the limit is hit while writing to Figma, report what was created (with node IDs) and deliver the Markdown spec.

## Multi-state flows

Many flows are one surface shown in many states (empty form, filled form, dropdown open, chips added, error). Spec the **surface once**, then keep a short state log:

| Screen | State shown | What it adds to the spec |
|---|---|---|
| 2 | Form opened | Initial fields, initial focus |
| 5 | Dropdown open | Popup contents, search, options |
| 9 | Overflow chip | Chip overflow behavior |
| 13 | Result | Toast, focus after save |

Use the log to prove coverage and to spot states that change the focus order.

## Reading the screens

- Note hover-only controls: an icon that appears only on hover needs a keyboard route.
- Note controls that appear, disappear or change between screens (delete icon present in one state and absent in another).
- Note whether the surface is modal: a dimmed background means focus must be trapped.
- Note what exists **after** the flow ends. If the trigger is gone (the table reset, the row was removed), focus cannot return to it; propose another destination.
- Record any **dev notes or annotations in the mock** verbatim as requirements. Each one becomes a Results line or a finding.
- Record color-coded elements (swatches, status chips, chart colors) and ask what non-color cue exists.
- Record placeholder text used as the only visible hint.

## What to ask the user

Only ask for what changes the spec, and ask once:

- Which screens belong to the flow, if unclear.
- Whether the product already has a decided pattern for disabled primary buttons.
- Whether the missing screens can be pasted when the budget runs out.

## When screens disagree

Mocks often differ between screens (a control present in one state and missing in the next, a list that shows different contents, chip counts that do not match). Do not pick one silently.

1. Record a finding that names the screens and what differs.
2. Spec the behavior that keeps keyboard and screen reader access (for example the control is present and reachable).
3. Say which assumption the spec makes and mark it proposed.

## When the mock gives no basis

Some coverage categories (reading order, landmarks, heading levels, input attributes) are rarely drawn. Do not pad the findings list with one entry each. Put the proposals in **one** finding titled "Assumed defaults" (for example: DOM order follows focus order; the page title is h1 and the surface title is h2; landmarks are banner, navigation, main and the dialog; text inputs use `autocomplete="off"` unless the field is personal data). Add a separate finding only when the mock shows something that contradicts the default.
