# Delivering the spec

Every run delivers **both** an HTML preview and a Markdown file. They are built together by `scripts/build_preview.py` from one JSON spec (`spec-schema.md`), so the layout is fixed and the content is identical. Figma output is optional and comes later.

The sections below describe what the builder produces, so a host that cannot run Python can reproduce it by hand.

## What the user receives

1. **A header** with the flow name and counts: surfaces, focus stops, findings. Buttons: **Copy Markdown** and **Download .md**.
2. **A budget note** when a Figma link was given: the plan and seat found, and whether writing to Figma will probably fit. Buttons: write to Figma (or "try anyway") and skip.
3. **The spec by surface**, then tab order, ARIA table and findings.

The same content exists as HTML (the preview) and Markdown (copy and download). They must not drift apart; generate both from one data structure.

## Preview layout (HTML)

Per surface, top to bottom:

1. Surface heading and category pills (Modal side panel, Focus trap, Multi-select combobox, Conditional enable...).
2. **Behavior box** (amber): behavior, initial focus, focus trap, ARIA pattern.
3. **Continuous stream callout** (green): only for dialogs that announce several parts as one stream on open.
4. A **badge legend** once at the top (standard, initial focus, composite, conditional).
5. **Table**: # | Element | Announcement and keyboard, grouped by section headers in tab order. Each row has label pills SCREEN READER, KEYBOARD, RESULTS, and NOTE (gray) for states and constraints. Use only the labels that apply; a row needs at least one. A row that describes a state ("icon hidden until hover", "disabled until a field is filled") can use NOTE and KEYBOARD only.
6. After all surfaces: **Tab order** (one line per surface, dashed or starred conditional stops), **ARIA implementation** table with stop references, **Findings and open questions** (numbered F1, F2, ...).

Use the annotation palette from `figma-output.md` so the preview and the Figma output match. Pill text must pass 4.5:1.

If the host cannot render HTML, deliver the Markdown directly in chat.

## Markdown template

```
# Accessibility spec: {Flow name}

Scope: {what the flow does}. Screens read: {n of m}. Standard: WCAG 2.1 AA.

## Surface A: {name}
- Behavior: ...
- Initial focus: ...
- Focus trap: ...
- ARIA: ...

Continuous announcement stream on open:   (only when it applies)
1. ...

| # | Element | Announcement and keyboard |
|---|---|---|
| | **SECTION NAME** | |
| 1 | {Element} | **SCREEN READER:** "..." <br> **KEYBOARD:** ... <br> **RESULTS:** ... |

## Tab order
- A: ...
- B: ... (conditional stops marked)

## ARIA implementation
| Element | Attributes |
|---|---|

## Findings and open questions
- **F1:** ...

## Screen state log   (multi-state flows only)
| Screen | State shown | What it adds |
|---|---|---|
```

Rules:

- Badge variants appear as text in Markdown: "(initial focus)", "(composite)", "(conditional)".
- Each row number restarts at 1 for each surface.
- Keep SR strings in straight double quotes so they copy cleanly.
- Findings are numbered, one sentence each, with the proposed default when the design leaves a choice open.

## Copy and download

Both files are always produced. How the user gets them depends on the host:

- **Claude Code or any host with file access:** the builder writes `a11y-spec-{flow-name}.md` and `a11y-spec-{flow-name}.html` to the project folder. Link both in the final message. The HTML opens in any browser and has **Copy Markdown** and **Download .md** buttons built in.
- **Chat app with widgets or artifacts:** render the same layout as a widget or artifact with Copy and Download buttons, and provide the Markdown.
- **Neither (no files, no widgets):** one fenced Markdown block plus the HTML as a fenced block, and say that the files could not be saved.

Details:

- **Copy:** copies the Markdown to the clipboard and confirms with a short status line. If the clipboard is blocked, it says so and points to Download or the `.md` file.
- **Download:** a `.md` file named `a11y-spec-{flow-name}.md`.
- Where the host supports a document or artifact output, offer the spec there as a shareable page too.
- The builder never overwrites an existing file; use a new `--name` for a new version.
- Never make delivery depend on Figma.

## Final message

Short and plain:

- What was delivered: preview, Markdown, and Figma output if any.
- Counts: surfaces, stops, findings.
- The open questions that need a decision, as a short list.
- What was not read or not done (screens not loaded, Figma skipped), and what the user can do next.
