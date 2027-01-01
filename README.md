# a11y-design

A Claude plugin for **WCAG 2.1 Level AA** accessibility work, from design or from code:

| You give it | You get |
|---|---|
| A Figma link or screenshots | An accessibility spec: focus order, keyboard behavior, screen reader announcements, ARIA, live regions, findings and open questions. Numbered badges can optionally be written into your Figma file |
| Code or a running local app | A review: findings with file and line, WCAG criterion, severity and a suggested change |

It gives design and development guidance. It does not certify that a product conforms to WCAG.

## Commands

| Command | What it does |
|---|---|
| `/a11y-design:spec <Figma link or screenshots>` | Accessibility spec from a design |
| `/a11y-design:review <file, folder or local URL>` | Accessibility review of code or a running app |

Asking in plain words works too.

## Code review

Ask:

> review src/components for accessibility

Each finding says whether it was seen in the code, seen in the running app, or still needs checking. Your source files are changed only if you then ask for fixes. Web code (HTML, CSS, JavaScript, React) is the main target; other platforms are approximate.

## What you get from a design

- A focus-stop inventory in logical order, with composite widgets treated as one stop
- Per-stop **SCREEN READER**, **KEYBOARD** and **RESULTS** lines with exact announcement strings
- Behavior box, continuous announcement stream (for dialogs), tab order, ARIA table
- A numbered list of findings and open questions for things the mock leaves out (errors, headings, hover-only controls, focus after save, disabled-button pattern)
- **Always, every run:** a self-contained **HTML preview** and a **Markdown file**, built together from one source so they always match. The HTML has Copy and Download buttons for the Markdown
- **Optional:** badges and a spec card written into your Figma file, offered only when your Figma plan and seat can cover the tool calls

The spec never depends on Figma. If you share screenshots, have no Figma connector, are on a plan with a small tool-call cap, or hit a limit mid-way, you still receive the full spec.

The skill is self-contained. Its patterns live in `skills/a11y-design/references/`; no external reference file is needed.

## Install

In Claude Code:

```
/plugin marketplace add Himanshu7o7/a11y-design-plugin
/plugin install a11y-design@a11y-design-marketplace
```

To use the Figma output you also need the Figma MCP connector enabled. Without it, the skill still produces the preview and a Markdown spec.

## Use

Share screenshots of the flow, or a Figma link, then ask:

> a11y-design: write the accessibility spec for this flow https://www.figma.com/design/...

Other phrasings that trigger it: "add accessibility annotations", "keyboard navigation spec", "screen reader spec", "ARIA spec", "focus order spec", "a11y audit this design".

Workflow: the skill reads the flow within your Figma budget, writes the spec, shows the preview with Copy and Download, and only then offers to write annotations into Figma.

### Figma limits

Figma limits MCP tool calls by plan and seat. Starter plans and View or Collab seats get a very small monthly cap; paid plans with Full or Dev seats get per-minute limits. The skill checks your plan and seat first, reads only the distinct screens it needs, and stops cleanly if a limit is hit. Pasting screenshots avoids Figma calls entirely.

## Data and privacy

The plugin is instructions plus one local Python script, which builds the Markdown and HTML files from a JSON spec. It has no server, hooks or telemetry of its own and collects nothing. Your designs and code are processed by Claude under your Claude plan's terms. If you give a Figma link, the Figma connector you set up reads that file, and writes to it only if you opt in. Reports are saved in your project folder.

## Layout

```
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   makes the repo installable as a marketplace
commands/                         /a11y-design:spec and /a11y-design:review
skills/a11y-design/SKILL.md       the skill
skills/a11y-design/scripts/       build_preview.py (md + html from one JSON spec), sample-spec.json
skills/a11y-design/references/    code review, reading the flow, keyboard patterns, announcement strings,
                                  ARIA patterns, component recipes, design conventions,
                                  delivery format, Figma output, two worked examples
```

## Customize

- `references/design-conventions.md`: replace the interaction decisions and token values with your design system's.
- `references/component-recipes.md`: add recipes for your product's recurring components.
- `references/figma-output.md`: change the palette or card layout.

## Important notes

- The spec is **design guidance, not a compliance certificate**. It does not replace testing with real assistive technology (NVDA, JAWS, VoiceOver, TalkBack) or an accessibility audit, and it is not legal advice.
- Announcement strings are recommendations; real screen reader output varies.
- Contrast and size values read from screenshots are estimates.
- Your designs are used only for the task. Figma writing is opt-in, limited to one added page named "A11y - Designs", and never edits your existing layers.
- Default target: web, WCAG 2.1 AA.

## Standards

Targets WCAG 2.1 AA and the WAI-ARIA Authoring Practices. Specs are guidance for design and engineering; they do not replace testing with real assistive technology.
