"""Build "Boat Light Production Cost Report.pdf" from report/cost_report.md.

Usage:  python report/build.py [--html-only]

report/report.json lists the designs, options and references the report covers. Text between
"<!-- if: NAME -->" and "<!-- endif -->" is left out when NAME is not one of them. The cost
tables are kept up to date by report/cost_model.py; run it first.

No packages to install: the Markdown subset the report uses is converted here,
charts are drawn as SVG from their .json files, and Microsoft Edge (or Chrome)
prints the HTML to PDF in headless mode. Set BROWSER to use another Chromium.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "cost_report.md"
HTML_OUT = HERE / "build" / "cost_report.html"
PDF_OUT = HERE.parent / "Boat Light Production Cost Report.pdf"
CONFIG = json.loads((HERE / "report.json").read_text(encoding="utf-8"))
SELECTED = {n.lower() for n in CONFIG["alternatives"] + CONFIG["options"] + list(CONFIG.get("references", {}))}

CSS = """
@page { size: Letter; margin: 0.8in 0.85in 0.75in 0.85in;
  @bottom-right { content: counter(page) " / " counter(pages); font: 8pt 'Segoe UI', sans-serif; color: #888; } }
body { font: 10.5pt/1.5 'Segoe UI', Arial, sans-serif; color: #1f1f1f; }
h1, h2, h3 { font-family: Georgia, 'Times New Roman', serif; font-weight: normal; color: #111;
  break-after: avoid; page-break-after: avoid; }
h1 { font-size: 26pt; margin: 0 0 4pt; }
h2 { font-size: 17pt; margin: 22pt 0 6pt; }
h3 { font-size: 13pt; margin: 16pt 0 4pt; }
p { margin: 0 0 8pt; }
ul { margin: 0 0 8pt; padding-left: 18pt; }
li { margin-bottom: 3pt; }
a { color: #1f5fbf; }
.byline { color: #555; margin-bottom: 14pt; }
table { border-collapse: collapse; margin: 6pt 0 12pt; break-inside: avoid; page-break-inside: avoid; font-size: 9.5pt; }
th, td { border: 1px solid #ddd9d0; padding: 4pt 7pt; text-align: left; vertical-align: top; }
th { background: #f3f2ef; color: #555; font-weight: normal; }
td strong, th strong { font-weight: 600; }
figure { margin: 8pt 0 10pt; break-inside: avoid; page-break-inside: avoid; }
figcaption { font-size: 9pt; color: #666; margin-top: 2pt; }
.images { text-align: center; break-inside: avoid; }
.images img { max-width: 48%; max-height: 6.2in; margin: 0 0.5%; vertical-align: top; }
.toc a { text-decoration: none; }
.keep { break-inside: avoid; page-break-inside: avoid; }
"""


def slug(text):
    s = re.sub(r"<[^>]+>", "", text).lower()
    s = re.sub(r"[^a-z0-9 -]", "", s).strip()
    return re.sub(r"[ ]+", "-", s)


def inline(text):
    """Escape, then apply images, links, bold and italic."""
    out = html.escape(text, quote=False)
    out = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: image(m.group(2), m.group(1)), out)
    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", out)
    return out


def image(src, alt):
    if src.endswith(".json"):
        return chart_svg(json.loads((HERE / src).read_text(encoding="utf-8")))
    return f'<img src="{(HERE / src).resolve().as_uri()}" alt="{alt}">'


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def select(md):
    """Drop the text between <!-- if: NAME --> and <!-- endif --> when NAME is not selected in report.json."""
    return re.sub(r"<!-- if: ([\w-]+) -->\n(.*?)<!-- endif -->\n?",
                  lambda m: m.group(2) if m.group(1).lower() in SELECTED else "", md, flags=re.S)


def markdown_to_html(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    lines = md.splitlines()
    headings = [l[3:].strip() for l in lines if l.startswith("## ")]
    out, para, i = [], [], 0
    first_para_after_h1 = False

    def keep_with_next(block):
        """Append block, pulling a preceding heading and short lead-in onto its page."""
        lead = []
        while out and len(lead) < 2 and (re.match(r"<h[23] ", out[-1]) or
                                         (out[-1].startswith("<p>") and len(out[-1]) < 260)):
            lead.insert(0, out.pop())
            if lead[0].startswith("<h"):
                break
        out.append(f'<div class="keep">{"".join(lead)}{block}</div>' if lead else block)

    def flush():
        nonlocal para, first_para_after_h1
        if not para:
            return
        text = " ".join(para)
        para = []
        if re.fullmatch(r"(!\[[^\]]*\]\([^)]+\)\s*)+", text):
            imgs = re.findall(r"!\[[^\]]*\]\([^)]+\)", text)
            if len(imgs) == 1 and imgs[0].split("(")[1].rstrip(")").endswith(".json"):
                out.append(f"<figure>{inline(text)}</figure>")
            else:
                keep_with_next(f'<div class="images">{"".join(inline(x) for x in imgs)}</div>')
            return
        cls = ' class="byline"' if first_para_after_h1 else ""
        first_para_after_h1 = False
        out.append(f"<p{cls}>{inline(text)}</p>")

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush()
        elif s == "[TOC]":
            flush()
            items = "".join(f'<li><a href="#{slug(h)}">{inline(h)}</a></li>' for h in headings)
            out.append(f'<ul class="toc">{items}</ul>')
        elif m := re.match(r"(#{1,3}) (.*)", s):
            flush()
            n, text = len(m.group(1)), m.group(2).strip()
            out.append(f'<h{n} id="{slug(text)}">{inline(text)}</h{n}>')
            first_para_after_h1 = n == 1
        elif s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            keep_with_next(t + "</tbody></table>")
            continue
        elif s.startswith("- "):
            flush()
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:])
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        else:
            para.append(s)
        i += 1
    flush()
    return "\n".join(out)


def chart_svg(c):
    """Line chart: one line per series, dashed reference markers, end labels."""
    W, H = 760, 420
    left, right, y0, bot = 70, 600, 90, 360
    xs = [r["boats"] for r in c["rows"]]
    x_lo, x_hi = min(xs), max(xs)
    x = lambda b: left + (b - x_lo) / (x_hi - x_lo) * (right - left)
    y = lambda v: bot - (v - c["y_min"]) / (c["y_max"] - c["y_min"]) * (bot - y0)
    e = lambda t: html.escape(str(t))
    p = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{e(c["title"])}" '
         f'font-family="Segoe UI, Arial, sans-serif" font-size="12">',
         f'<text x="20" y="30" font-size="16" fill="#111">{e(c["title"])}</text>',
         f'<text x="20" y="52" fill="#666">{e(c["subtitle"])}</text>']
    for v in c["y_ticks"]:
        p.append(f'<line x1="{left}" x2="{right}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e6e4df"/>'
                 f'<text x="{left - 8}" y="{y(v) + 4:.1f}" text-anchor="end" fill="#666">${v}</text>')
    p.append(f'<line x1="{left}" x2="{right}" y1="{bot}" y2="{bot}" stroke="#b9b6ae"/>')
    for b in c["x_ticks"]:
        p.append(f'<text x="{x(b):.1f}" y="{bot + 18}" text-anchor="middle" fill="#666">{b}</text>')
    p.append(f'<text x="{(left + right) / 2}" y="{bot + 40}" text-anchor="middle" fill="#666">{e(c["x_label"])}</text>')
    for m in c.get("markers", []):
        ly = y(m["label_y"])
        p.append(f'<line x1="{x(m["x"]):.1f}" x2="{x(m["x"]):.1f}" y1="{ly - 10:.1f}" y2="{bot}" '
                 f'stroke="#999" stroke-dasharray="4 4"/>'
                 f'<text x="{x(m["x"]) + 6:.1f}" y="{ly + 4:.1f}" fill="#555">{e(m["label"])}</text>')
    for s in c["series"]:
        pts = [(r["boats"], r[s["name"]]) for r in c["rows"]]
        d = " ".join(f'{"L" if k else "M"}{x(b):.1f},{y(v):.1f}' for k, (b, v) in enumerate(pts))
        dash = ' stroke-dasharray="7 4"' if s.get("dashed") else ""
        p.append(f'<path d="{d}" fill="none" stroke="{s["color"]}" stroke-width="2.5"{dash}/>')
        p += [f'<circle cx="{x(b):.1f}" cy="{y(v):.1f}" r="3.5" fill="{s["color"]}"/>' for b, v in pts]
        b, v = pts[-1]
        p.append(f'<text x="{x(b) + 10:.1f}" y="{y(v) + 4:.1f}" fill="{s["color"]}">{e(s["name"])} ${v:.2f}</text>')
        if s.get("label_start"):
            b, v = pts[0]
            p.append(f'<text x="{x(b) + 64:.1f}" y="{y(v) + 4:.1f}" fill="{s["color"]}">{e(s["name"])} ${v:.2f}</text>')
    p.append("</svg>")
    caption = f'<figcaption>{e(c["caption"])}</figcaption>' if c.get("caption") else ""
    return "".join(p) + caption


def find_browser():
    candidates = [os.environ.get("BROWSER", ""),
                  r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                  r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                  r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    candidates += [shutil.which(n) or "" for n in ("msedge", "google-chrome", "chromium", "chromium-browser")]
    return next((c for c in candidates if c and Path(c).exists()), None)


def main():
    md = select(SRC.read_text(encoding="utf-8"))
    title = re.search(r"^# (.+)$", md, re.M).group(1)
    body = markdown_to_html(md)
    HTML_OUT.parent.mkdir(exist_ok=True)
    HTML_OUT.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
                        f"<style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
    print("wrote", HTML_OUT)
    if "--html-only" in sys.argv:
        return
    browser = find_browser()
    if not browser:
        sys.exit("No Edge or Chrome found; set BROWSER to a Chromium-based browser.")
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={profile}", f"--print-to-pdf={PDF_OUT}",
                        HTML_OUT.as_uri()], check=True, capture_output=True, timeout=120)
    print("wrote", PDF_OUT)


if __name__ == "__main__":
    main()
