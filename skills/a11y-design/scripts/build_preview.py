#!/usr/bin/env python3
"""Build the Markdown spec and the self-contained HTML preview from one JSON spec.

Usage:
    python3 build_preview.py spec.json --out-dir . --name a11y-spec-my-flow

Writes <name>.md and <name>.html. Python 3 standard library only.
The input format is described in references/spec-schema.md.
"""
import argparse
import html
import json
import os
import re
import sys

LABELS = {"SCREEN READER": "sr", "KEYBOARD": "kb", "RESULTS": "rs", "NOTE": "nt"}
BADGES = {"standard": "", "initial": "ring", "composite": "out", "conditional": "dash"}
BADGE_TEXT = {"standard": "", "initial": "initial focus", "composite": "composite", "conditional": "conditional"}
PRECEDENCE = ["conditional", "composite", "initial", "standard"]


def badge_parts(b):
    """Return the list of badge kinds in a badge string like 'initial+composite'."""
    return [x.strip() for x in str(b).split("+") if x.strip()]


def badge_class(b):
    parts = badge_parts(b)
    for k in PRECEDENCE:
        if k in parts:
            return BADGES[k]
    return ""


def badge_text(b):
    t = [BADGE_TEXT[k] for k in badge_parts(b) if BADGE_TEXT.get(k)]
    return " (%s)" % ", ".join(t) if t else ""
DEFAULT_DISCLAIMER = (
    "This spec is design guidance, not a compliance certificate or legal advice. Announcement strings are "
    "recommendations and have not been tested with NVDA, JAWS, VoiceOver or TalkBack; real output varies. "
    "Contrast and size values read from screenshots are estimates."
)


def fail(msg):
    sys.exit("build_preview.py: " + msg)


def validate(spec):
    for key in ("title", "surfaces", "findings"):
        if key not in spec:
            fail("missing required key: " + key)
    for s in spec["surfaces"]:
        for key in ("id", "name", "sections"):
            if key not in s:
                fail("surface missing key: " + key)
        for sec in s["sections"]:
            for r in sec.get("rows", []):
                for key in ("n", "element", "lines"):
                    if key not in r:
                        fail("row missing key %s in surface %s" % (key, s["id"]))
                for k in badge_parts(r.get("badge", "standard")):
                    if k not in BADGES:
                        fail("bad badge %r (surface %s, row %s)" % (r.get("badge"), s["id"], r["n"]))
                if not r["lines"]:
                    fail("row %s in surface %s has no lines" % (r["n"], s["id"]))
                for lab, _ in r["lines"]:
                    if lab not in LABELS:
                        fail("bad label %r (surface %s, row %s)" % (lab, s["id"], r["n"]))


def counts(spec):
    stops = popup = cond = 0
    for s in spec["surfaces"]:
        for sec in s["sections"]:
            for r in sec.get("rows", []):
                if "." in str(r["n"]):
                    popup += 1
                else:
                    stops += 1
                    if "conditional" in badge_parts(r.get("badge", "standard")):
                        cond += 1
    openq = sum(1 for f in spec["findings"] if f.get("open"))
    return len(spec["surfaces"]), stops, popup, len(spec["findings"]), cond, openq


def count_line(spec):
    s, n, p, f, c, o = counts(spec)
    stops = "%d stops" % n
    if c:
        stops += " (of which %d conditional)" % c
    if p:
        stops += " (plus %d popup stops)" % p
    fl = "%d findings" % f
    if o:
        fl += " (of which %d open questions)" % o
    return "%d surfaces, %s, %s" % (s, stops, fl)


def check_refs(spec):
    """Fail on dangling references such as F20 with no F20, or Q3 (open questions live in findings)."""
    ids = {f["id"] for f in spec["findings"]}
    text = []
    for s in spec["surfaces"]:
        text += list(s.get("behavior", [])) + list(s.get("stream", []))
        for sec in s["sections"]:
            for r in sec.get("rows", []):
                text += [t for _, t in r["lines"]]
        text += [c.get("text", "") for c in s.get("callouts", [])]
    text += [f["text"] for f in spec["findings"]]
    text += [t["text"] for t in spec.get("tab_order", [])]
    blob = "\n".join(str(t) for t in text)
    bad = sorted({m for m in re.findall(r"\bF\d+\b", blob) if m not in ids})
    qs = sorted(set(re.findall(r"\bQ\d+\b", blob)))
    if bad or qs:
        fail("dangling references: %s. Every F# must match a finding id; open questions are findings with \"open\": true, so do not write Q#. (Use --allow-dangling to override.)" % ", ".join(bad + qs))


def esc(t):
    return html.escape(str(t), quote=False)


def inline(t):
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(t))


def md_cell(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


# ---------------------------------------------------------------- Markdown
def build_md(spec):
    o = ["# " + spec["title"], ""]
    meta = []
    if spec.get("scope"):
        meta.append("Scope: " + spec["scope"])
    if spec.get("screens_read"):
        meta.append("Screens read: " + spec["screens_read"] + ".")
    meta.append("Standard: " + spec.get("standard", "WCAG 2.1 AA") + ".")
    if spec.get("figma"):
        meta.append("Figma output: " + spec["figma"] + ".")
    o += [" ".join(meta), "", "Counts: " + count_line(spec) + ".", "",
          "Badge variants in text: (initial focus), (composite), (conditional).", ""]
    for s in spec["surfaces"]:
        o += ["## Surface %s: %s" % (s["id"], s["name"]), ""]
        for b in s.get("behavior", []):
            o.append("- " + b)
        o.append("")
        if s.get("stream"):
            o.append("Continuous announcement stream on open:")
            for i, x in enumerate(s["stream"], 1):
                o.append("%d. %s" % (i, x))
            o += ["", "All parts are announced together.", ""]
        o += ["| # | Element | Announcement and keyboard |", "|---|---|---|"]
        for sec in s["sections"]:
            if sec.get("name"):
                o.append("| | **%s** | |" % md_cell(sec["name"]))
            for r in sec.get("rows", []):
                cell = " <br> ".join("**%s:** %s" % (lab, md_cell(txt)) for lab, txt in r["lines"])
                o.append("| %s | %s%s | %s |" % (r["n"], md_cell(r["element"]), badge_text(r.get("badge", "standard")), cell))
        o.append("")
        for c in s.get("callouts", []):
            o += ["%s: %s" % (c.get("title", "Pattern"), c.get("text", "")), ""]
    if spec.get("tab_order"):
        o += ["## Tab order", ""]
        for t in spec["tab_order"]:
            o.append("- %s: %s" % (t["surface"], t["text"]))
        if spec.get("tab_order_note"):
            o += ["", spec["tab_order_note"]]
        o.append("")
    if spec.get("aria"):
        o += ["## ARIA implementation", "", "| Element | Attributes |", "|---|---|"]
        for a, b in spec["aria"]:
            o.append("| %s | %s |" % (md_cell(a), md_cell(b)))
        o.append("")
    o += ["## Findings and open questions", ""]
    for f in spec["findings"]:
        o.append("- **%s%s:** %s" % (f["id"], " (open question)" if f.get("open") else "", f["text"]))
    o.append("")
    if spec.get("state_log"):
        o += ["## Screen state log", "", "| Screen | State shown | What it adds to the spec |", "|---|---|---|"]
        for a, b, c in spec["state_log"]:
            o.append("| %s | %s | %s |" % (md_cell(a), md_cell(b), md_cell(c)))
        o.append("")
    o += ["## About this spec", "", spec.get("disclaimer", DEFAULT_DISCLAIMER), ""]
    return "\n".join(o)


# -------------------------------------------------------------------- HTML
CSS = """
*{box-sizing:border-box}
body{margin:0;background:#f4f4f5;color:#212121;font:14px/1.5 Inter,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.wrap{max-width:1200px;margin:24px auto;padding:0 16px}
.card{background:#fff;border:1px solid #E0E0E0;border-radius:12px;margin:0 0 24px;overflow:hidden}
.head{padding:20px 24px 12px}
.head h1{font-size:20px;margin:0 0 4px}
.head h2{font-size:20px;margin:0;display:inline}
.sub{font-size:13px;color:#595959;margin:4px 0 0}
.bar{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}
button{font:inherit;font-size:13px;border:1px solid #BDBDBD;background:#fff;border-radius:8px;padding:6px 12px;cursor:pointer}
button:focus-visible{outline:3px solid #1D5FA8;outline-offset:2px}
#status{font-size:12px;color:#595959;margin-top:6px}
.cat{display:inline-block;font-size:11px;font-weight:600;color:#fff;background:#B45309;border-radius:4px;padding:2px 8px;margin-left:8px;vertical-align:3px}
.box{margin:0 24px 14px;padding:12px 16px;border-left:4px solid #EF9F27;background:#FAEDD9;color:#633806;border-radius:0;font-size:13px}
.box p{margin:0 0 4px}
.box.g{border-left-color:#0F766E;background:#E0F5ED;color:#084F38}
.box.b{border-left-color:#1D5FA8;background:#E0EDF9;color:#1A5999}
.box.p{border-left-color:#3D3389;background:#EDEDFC;color:#3D3389}
.legend{display:flex;flex-wrap:wrap;gap:18px;margin:0 24px 14px;padding:10px 14px;background:#F9F9F9;border:1px solid #E0E0E0;border-radius:8px;font-size:12px}
.legend div{display:flex;align-items:center;gap:8px}
table{width:100%;border-collapse:collapse;table-layout:fixed}
th{font-size:11px;font-weight:600;letter-spacing:1px;text-transform:uppercase;text-align:left;padding:9px 8px;border-top:1px solid #E0E0E0;border-bottom:2px solid #E0E0E0;color:#212121}
td{padding:12px 8px;vertical-align:top;border-top:1px solid #E0E0E0}
tr.sec td{background:#F2F2F2;font-size:11px;font-weight:600;letter-spacing:1px;text-transform:uppercase;color:#595959;padding:8px 12px}
.num{width:48px;text-align:center}
.el{width:190px;font-weight:600;font-size:13px}
.n{display:inline-flex;align-items:center;justify-content:center;min-width:24px;height:24px;border-radius:12px;background:#B45309;color:#fff;font-size:12px;font-weight:600;padding:0 4px}
.n.ring{box-shadow:0 0 0 2px #fff,0 0 0 4px #B45309}
.n.out{background:#fff;color:#B45309;border:2px solid #B45309}
.n.dash{background:#fff;color:#B45309;border:2px dashed #B45309}
.pill{display:inline-block;font-size:10px;font-weight:600;letter-spacing:.5px;text-transform:uppercase;color:#fff;border-radius:4px;padding:2px 6px;margin:0 0 4px}
.sr{background:#0F766E}.kb{background:#B45309}.rs{background:#1D5FA8}.nt{background:#595959}
.ln{margin:0 0 8px}
.txt{display:block;font-size:13px}
code{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px;background:rgba(0,0,0,.06);padding:1px 4px;border-radius:3px}
.sect{padding:16px 24px 6px}
.sect h3{font-size:14px;margin:0 0 8px}
.flow{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:6px 0}
.chip{display:inline-block;font-size:12px;border:1.5px solid #3D3389;border-radius:6px;padding:2px 8px;background:#fff;color:#3D3389}
.chip.dash{border-style:dashed}
.arrow{color:#3D3389}
.aria td{font-size:13px}.aria td:first-child{font-weight:600}
.aria th:first-child,.aria td:first-child{padding-left:24px}
.aria th:last-child,.aria td:last-child{padding-right:24px}
.tag{display:inline-block;font-size:10px;font-weight:600;letter-spacing:.5px;text-transform:uppercase;color:#fff;background:#3D3389;border-radius:4px;padding:1px 6px;margin-left:6px;vertical-align:1px}
ol.f{margin:0;padding-left:0;list-style:none}
ol.f li{margin:0 0 8px;font-size:13px}
ol.f b{color:#1D5FA8}
.disc{font-size:12px;color:#595959;padding:0 24px 20px}
@media print{body{background:#fff}.bar,.wrap button{display:none}}
"""

JS = """
(function(){
 var md=document.getElementById('md').textContent;var st=document.getElementById('status');
 function legacy(){var ta=document.createElement('textarea');ta.value=md;ta.style.position='absolute';ta.style.left='-9999px';document.body.appendChild(ta);ta.select();var ok=false;try{ok=document.execCommand('copy')}catch(e){}document.body.removeChild(ta);st.textContent=ok?'Markdown copied to clipboard.':'Copy was blocked here. Use Download .md or open the .md file.'}
 document.getElementById('cp').onclick=function(){if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(md).then(function(){st.textContent='Markdown copied to clipboard.'},legacy)}else{legacy()}};
 document.getElementById('dl').onclick=function(){var b=new Blob([md],{type:'text/markdown'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=NAME+'.md';document.body.appendChild(a);a.click();document.body.removeChild(a);st.textContent='Download started: '+NAME+'.md'};
})();
"""


def chips(text):
    out = []
    for i, part in enumerate([p.strip() for p in text.split(" > ")]):
        if i:
            out.append('<span class="arrow" aria-hidden="true">&rarr;</span>')
        dashed = part.endswith("*") or "conditional" in part.lower()
        out.append('<span class="chip%s">%s</span>' % (" dash" if dashed else "", inline(part)))
    return '<div class="flow">%s</div>' % "".join(out)


def build_html(spec, name):
    md = build_md(spec)
    o = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         "<title>%s</title>" % esc(spec["title"]), "<style>%s</style></head><body>" % CSS, '<main class="wrap">']
    meta = []
    if spec.get("scope"):
        meta.append(esc(spec["scope"]))
    sub = " ".join(meta)
    extra = []
    if spec.get("screens_read"):
        extra.append("Screens read: " + esc(spec["screens_read"]))
    extra.append("Standard: " + esc(spec.get("standard", "WCAG 2.1 AA")))
    if spec.get("figma"):
        extra.append("Figma output: " + esc(spec["figma"]))
    o.append('<section class="card"><div class="head"><h1>%s</h1><p class="sub">%s</p><p class="sub">%s</p>'
             % (esc(spec["title"]), sub, " &middot; ".join(extra)))
    o.append('<p class="sub"><b>%s</b></p>' % esc(count_line(spec)))
    o.append('<div class="bar"><button id="cp" type="button">Copy Markdown</button>'
             '<button id="dl" type="button">Download .md</button></div><div id="status" role="status" aria-live="polite"></div></div>')
    o.append('<div class="legend"><div><span class="n">1</span>Standard stop</div>'
             '<div><span class="n ring">1</span>Initial focus</div>'
             '<div><span class="n out">1</span>Composite widget (one Tab stop, arrow keys inside)</div>'
             '<div><span class="n dash">1</span>Conditional (in tab order only when a condition is met)</div></div></section>')
    for s in spec["surfaces"]:
        o.append('<section class="card"><div class="head"><h2>Surface %s: %s</h2>%s</div>' % (
            esc(s["id"]), esc(s["name"]), "".join('<span class="cat">%s</span>' % esc(p) for p in s.get("pills", []))))
        if s.get("behavior"):
            o.append('<div class="box">%s</div>' % "".join("<p>%s</p>" % inline(b) for b in s["behavior"]))
        if s.get("stream"):
            items = "".join("<p>%d. %s</p>" % (i, inline(x)) for i, x in enumerate(s["stream"], 1))
            o.append('<div class="box g"><p><b>Continuous announcement stream on open:</b></p>%s<p>All parts are announced together.</p></div>' % items)
        o.append('<table><colgroup><col class="num" style="width:48px"><col style="width:190px"><col></colgroup>'
                 '<thead><tr><th>#</th><th>Element</th><th>Announcement &amp; keyboard</th></tr></thead><tbody>')
        for sec in s["sections"]:
            if sec.get("name"):
                o.append('<tr class="sec"><td colspan="3">%s</td></tr>' % esc(sec["name"]))
            for r in sec.get("rows", []):
                b = r.get("badge", "standard")
                lines = "".join('<div class="ln"><span class="pill %s">%s</span><span class="txt">%s</span></div>'
                                % (LABELS[lab], lab, inline(txt)) for lab, txt in r["lines"])
                o.append('<tr><td class="num"><span class="n %s">%s</span></td><td class="el">%s</td><td>%s</td></tr>'
                         % (badge_class(b), esc(r["n"]), esc(r["element"]), lines))
        o.append("</tbody></table>")
        for c in s.get("callouts", []):
            cls = "g" if c.get("kind") == "info" else ""
            o.append('<div class="box %s" style="margin-top:14px"><p><b>%s</b> %s</p></div>' % (cls, inline(c.get("title", "Pattern")), inline(c.get("text", ""))))
        o.append("</section>")
    if spec.get("tab_order"):
        o.append('<section class="card"><div class="sect"><h3>Tab order</h3><div class="box p" style="margin:0 0 12px">')
        for t in spec["tab_order"]:
            o.append("<p><b>%s</b></p>%s" % (esc(t["surface"]), chips(t["text"])))
        if spec.get("tab_order_note"):
            o.append("<p>%s</p>" % inline(spec["tab_order_note"]))
        o.append("</div></div></section>")
    if spec.get("aria"):
        o.append('<section class="card"><div class="sect"><h3>ARIA implementation</h3></div><table class="aria"><colgroup><col style="width:260px"><col></colgroup>'
                 "<thead><tr><th>Element</th><th>Attributes</th></tr></thead><tbody>")
        for a, b in spec["aria"]:
            o.append("<tr><td>%s</td><td>%s</td></tr>" % (inline(a), inline(b)))
        o.append("</tbody></table></section>")
    o.append('<section class="card"><div class="sect"><h3>Findings and open questions</h3><ol class="f">')
    for f in spec["findings"]:
        o.append("<li><b>%s</b>%s %s</li>" % (esc(f["id"]), '<span class="tag">Open question</span>' if f.get("open") else "", inline(f["text"])))
    o.append("</ol></div></section>")
    if spec.get("state_log"):
        o.append('<section class="card"><div class="sect"><h3>Screen state log</h3></div><table class="aria"><colgroup><col style="width:90px"><col style="width:300px"><col></colgroup>'
                 "<thead><tr><th>Screen</th><th>State shown</th><th>What it adds</th></tr></thead><tbody>")
        for a, b, c in spec["state_log"]:
            o.append("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (esc(a), esc(b), esc(c)))
        o.append("</tbody></table></section>")
    o.append('<p class="disc">%s</p>' % esc(spec.get("disclaimer", DEFAULT_DISCLAIMER)))
    o.append('</main><script type="text/plain" id="md">%s</script>' % md.replace("</script>", "<\\/script>"))
    o.append("<script>var NAME=%s;%s</script></body></html>" % (json.dumps(name), JS))
    return "\n".join(o)


def main():
    ap = argparse.ArgumentParser(description="Build the Markdown and HTML a11y spec from one JSON file.")
    ap.add_argument("spec")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--name", default="a11y-spec")
    ap.add_argument("--allow-dangling", action="store_true", help="skip the dangling-reference check")
    a = ap.parse_args()
    try:
        with open(a.spec, encoding="utf-8") as fh:
            spec = json.load(fh)
    except (OSError, ValueError) as e:
        fail("cannot read %s: %s" % (a.spec, e))
    validate(spec)
    if not a.allow_dangling:
        check_refs(spec)
    os.makedirs(a.out_dir, exist_ok=True)
    md_path = os.path.join(a.out_dir, a.name + ".md")
    html_path = os.path.join(a.out_dir, a.name + ".html")
    for p in (md_path, html_path):
        if os.path.exists(p):
            fail("refusing to overwrite existing file: " + p + " (choose a new --name)")
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(build_md(spec))
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(build_html(spec, a.name))
    print("wrote", md_path)
    print("wrote", html_path)
    print("counts:", count_line(spec))


if __name__ == "__main__":
    main()
