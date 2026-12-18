# Spec data format (input to the builder)

Every run writes **one** JSON file describing the spec, then runs `scripts/build_preview.py` to produce **both** deliverables from it:

- `a11y-spec-{flow}.md`: the Markdown spec
- `a11y-spec-{flow}.html`: the self-contained HTML preview, in the fixed layout (numbered circle badges, label pill on its own line above each text, grey uppercase section rows, amber behavior box, green stream callout, purple tab order, blue ARIA table)

Do not hand-write the HTML or the Markdown. The script computes the counts, so they can never disagree with the tables.

```
python3 scripts/build_preview.py spec.json --out-dir . --name a11y-spec-{flow}
```

(`scripts/` is next to `SKILL.md`. Use the path of the installed skill.) Python 3 standard library only. If Python cannot run in the host, see "No script" below.

## JSON shape

```json
{
  "title": "Accessibility spec: Orders list",
  "scope": "One or two sentences on what the flow does.",
  "standard": "WCAG 2.1 AA",
  "screens_read": "5 of 5",
  "figma": "skipped (screenshots only)",
  "surfaces": [
    {
      "id": "A",
      "name": "Page: Orders list",
      "pills": ["Table", "Conditional toolbar"],
      "behavior": ["Behavior: ...", "Initial focus: ...", "Focus trap: ...", "ARIA: ..."],
      "stream": ["Dialog context: ...", "Description: ...", "Focused element: ..."],
      "sections": [
        {
          "name": "FILTER BAR",
          "rows": [
            {
              "n": "1",
              "badge": "standard",
              "element": "Search orders",
              "lines": [
                ["SCREEN READER", "\"Search orders, search, edit text, blank\""],
                ["KEYBOARD", "Type to filter after a 300 ms pause; Esc clears."],
                ["RESULTS", "Polite \"24 orders found.\""],
                ["NOTE", "Hidden until row hover; must also show on focus."]
              ]
            }
          ]
        }
      ],
      "callouts": [
        {"kind": "warn", "title": "Pattern: ...", "text": "..."},
        {"kind": "info", "title": "Pattern: ...", "text": "..."}
      ]
    }
  ],
  "tab_order": [
    {"surface": "A", "text": "Search > Status > Export > [Bulk toolbar*] > ... "}
  ],
  "tab_order_note": "* Dashed: in the tab order only while enabled.",
  "aria": [["Element", "Attributes"]],
  "findings": [{"id": "F1", "text": "One sentence, with the proposed default."}],
  "state_log": [["1", "Default list", "Surface A stops"]],
  "disclaimer": "optional; a default is added if omitted"
}
```

## Field rules

- `n`: the stop number as text. Top-level stops are `"1"`, `"2"`. Popup stops are `"2.1"`, `"2.2"` (numbered under the opening control). The builder counts top-level stops and popup stops separately.
- `badge`: `standard`, `initial` (initial focus), `composite`, or `conditional`. Combine with `+` when a stop has more than one property, for example `"initial+composite"` or `"conditional+composite"`. The builder draws the strongest style (conditional dashed, then composite outlined, then initial ring) and lists all properties in the Markdown.
- **`conditional` has two meanings; say which in a NOTE:** "hidden until <condition>" (not in the DOM or tab order until then) or "disabled until <condition>" (visible, dimmed, `aria-disabled`). Controls that replace each other (a button and the field it reveals) are two conditional stops, each with a NOTE "Replaces stop N" or "Replaced by stop N".
- `tab_order[].text`: top-level stops are listed by name joined with `>`. A popup's stops are written in parentheses after the opening control, for example `Status filter (popup 2.1 > 2.2) > Export`.
- `lines`: pairs of `[label, text]`. Labels: `SCREEN READER`, `KEYBOARD`, `RESULTS`, `NOTE`. Use only the labels that apply; a row needs at least one.
- Inline code: wrap attribute names and values in backticks, for example `` `aria-expanded` ``.
- `surfaces[].stream` and `callouts` are optional. Use `stream` only when the surface announces several parts as one stream on open. A section may have an empty `name` for a table with no section header.
- Keep each surface's rows in tab order. Rows restart at 1 for each surface.
- `findings[].text`: one sentence. Put the proposed default in the sentence when the mock leaves a choice open. Group "assumed defaults" into one finding.
- `findings[].open`: set `"open": true` on a finding that needs a product or design decision. These are the **open questions**; there is no separate list. Never write "Q1" style references.
- **Reference check:** the builder stops with an error if any text mentions an `F#` that is not a finding id, or a `Q#`. Fix the text, or pass `--allow-dangling` only if the reference is intentional.
- **Counts:** the builder prints "S surfaces, N stops (of which K conditional) (plus P popup stops), F findings (of which O open questions)". Conditional stops count as stops. Quote this line exactly.
- `state_log` is optional and recommended for multi-state flows.

## No script

If the host cannot run Python (some chat apps), build the same layout directly:

1. Render the HTML with the structure described in `delivery-format.md` (widget or artifact).
2. Provide the Markdown from the template in `delivery-format.md`.
3. Say which of the two could not be produced as a file and why. Never silently deliver only one format.
