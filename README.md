# a11y-design

A Claude plugin that turns a Figma flow (or screenshots) into complete **WCAG 2.1 Level AA accessibility specs**: focus order, keyboard behavior, screen reader announcements, ARIA attributes, live regions, and a list of findings and open questions. It previews the spec first, then writes numbered badges and a spec card directly into your Figma file.

## What you get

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

## Layout

```
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   makes the repo installable as a marketplace
skills/a11y-design/SKILL.md       the skill
skills/a11y-design/scripts/       build_preview.py (md + html from one JSON spec), sample-spec.json
skills/a11y-design/references/    reading the flow, keyboard patterns, announcement strings,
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
