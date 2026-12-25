"""The report's Markdown subset, converted to HTML with no packages.

Used by report/section.py (each design's section) and report/build.py (the front matter).

Supported: # to #### headings, paragraphs, "- " bullets, pipe tables, **bold**, *italic*,
[links](url), ![images](path). Images on one line sit side by side (up to four across).
An image whose path ends in .json is drawn as a chart from that file: lines, or bars with "type": "bars" (see chart_svg).
"<!-- if: NAME -->...<!-- endif -->" keeps the text only when NAME is selected.
"<!-- include: PATH -->" is replaced by the Markdown file at PATH (relative to the source file).
"{{a.b.c}}" is replaced by that value from the context dict passed in (design.json for a section).

Image paths are relative to the source file. In the HTML they are written relative to the
repository root with a "repo:" prefix; report/build.py turns that into file URIs.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


LONG_ROWS, LONG_CHARS = 12, 2000  # a table past either may break across pages, between rows


def slug(text):
    s = re.sub(r"<[^>]+>", "", text).lower()
    s = re.sub(r"[^a-z0-9 -]", "", s).strip()
    return re.sub(r"[ ]+", "-", s)


def select(md, selected):
    """Drop the text between <!-- if: NAME --> and <!-- endif --> when NAME is not selected."""
    return re.sub(r"<!-- if: ([\w-]+) -->\n(.*?)<!-- endif -->\n?",
                  lambda m: m.group(2) if m.group(1).lower() in selected else "", md, flags=re.S)


def include(md, base):
    """Replace <!-- include: PATH --> with that file's text; a missing file leaves a visible note."""
    def sub(m):
        p = (base / m.group(1)).resolve()
        if not p.exists():
            return f"*Not built yet: {m.group(1)}.*\n"
        return include(p.read_text(encoding="utf-8"), p.parent)
    return re.sub(r"<!-- include: (\S+) -->", sub, md)


def fill(md, context):
    """Replace {{a.b.c}} with the value at that path in context. Lists print as 'a-b'."""
    def get(m):
        v = context
        for k in m.group(1).split("."):
            if isinstance(v, dict) and k in v:
                v = v[k]
            else:
                raise SystemExit(f"{{{{{m.group(1)}}}}}: no such value")
        if isinstance(v, list):
            return "–".join(fmt(x) for x in v)
        return fmt(v)

    def fmt(x):
        return f"{x:,}" if isinstance(x, int) and abs(x) >= 10000 else str(x)
    return re.sub(r"\{\{([\w.]+)\}\}", get, md)


class Converter:
    def __init__(self, base, id_prefix="", title_first=False):
        self.base = Path(base)          # folder the Markdown's relative paths start from
        self.prefix = id_prefix         # added to every heading id, so ids stay unique across sections
        self.title_first = title_first  # the first # heading is the document title, not a section

    def image(self, src, alt):
        p = (self.base / src).resolve()
        if src.endswith(".json"):
            return chart_svg(json.loads(p.read_text(encoding="utf-8")))
        if not p.exists():
            return f'<span class="missing">[missing image: {html.escape(src)}]</span>'
        rel = p.relative_to(ROOT).as_posix()
        return f'<img src="repo:{rel}" alt="{alt}">'

    def inline(self, text):
        """Escape, then apply images, links, bold and italic."""
        out = html.escape(text, quote=False)
        out = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: self.image(m.group(2), m.group(1)), out)
        out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', out)
        out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
        out = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", out)
        return out

    def convert(self, md):
        md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
        lines = md.splitlines()
        out, para, i = [], [], 0
        state = {"byline": False, "title_done": not self.title_first}

        def keep_with_next(block, long=False):
            """Append block, pulling a preceding heading and short lead-in onto its page.
            A long block may break across pages; its lead stays with its start."""
            lead = []
            while out and len(lead) < 2 and (re.match(r"<h[234] ", out[-1]) or
                                             (out[-1].startswith("<p>") and len(out[-1]) < 260)):
                lead.insert(0, out.pop())
                if lead[0].startswith("<h"):
                    break
            if long and lead:
                out.append(f'<div class="keep lead">{"".join(lead)}</div>{block}')
            else:
                out.append(f'<div class="keep">{"".join(lead)}{block}</div>' if lead else block)

        def flush():
            nonlocal para
            if not para:
                return
            text = " ".join(para)
            para = []
            if re.fullmatch(r"(!\[[^\]]*\]\([^)]+\)\s*)+", text):
                imgs = re.findall(r"!\[[^\]]*\]\([^)]+\)", text)
                if len(imgs) == 1 and imgs[0].split("(")[1].rstrip(")").endswith(".json"):
                    keep_with_next(f"<figure>{self.inline(text)}</figure>")
                else:
                    n = min(len(imgs), 4)
                    keep_with_next(f'<div class="images n{n}">{"".join(self.inline(x) for x in imgs)}</div>')
                return
            cls = ' class="byline"' if state["byline"] else ""
            state["byline"] = False
            out.append(f"<p{cls}>{self.inline(text)}</p>")

        while i < len(lines):
            s = lines[i].strip()
            if not s:
                flush()
            elif s == "[TOC]":
                flush()
                out.append("<!--TOC-->")
            elif m := re.match(r"(#{1,4}) (.*)", s):
                flush()
                n, text = len(m.group(1)), m.group(2).strip()
                if n == 1 and not state["title_done"]:
                    out.append(f'<h1 class="title">{self.inline(text)}</h1>')
                    state["title_done"], state["byline"] = True, True
                else:
                    cls = ' class="major"' if n == 1 else ""
                    out.append(f'<h{n} id="{self.prefix}{slug(text)}"{cls}>{self.inline(text)}</h{n}>')
            elif s.startswith("|"):
                flush()
                rows = []
                while i < len(lines) and lines[i].strip().startswith("|"):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                    i += 1
                head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
                long = len(body) > LONG_ROWS or sum(len(c) for r in body for c in r) > LONG_CHARS
                t = ('<table class="long">' if long else "<table>") + "<thead><tr>" + "".join(f"<th>{self.inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                t += "".join("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in r) + "</tr>" for r in body)
                keep_with_next(t + "</tbody></table>", long)
                continue
            elif s.startswith("- "):
                flush()
                items = []
                while i < len(lines) and lines[i].strip().startswith("- "):
                    items.append(lines[i].strip()[2:])
                    i += 1
                out.append("<ul>" + "".join(f"<li>{self.inline(x)}</li>" for x in items) + "</ul>")
                continue
            else:
                para.append(s)
            i += 1
        flush()
        return "\n".join(out)


def bars_svg(c):
    """Horizontal grouped bars: a group per entry of "groups", a bar per series, one dashed reference line."""
    W, left, right, top, bar, gap, group_gap = 760, 150, 700, 118, 14, 2, 18
    step = len(c["series"]) * (bar + gap) - gap + group_gap
    bot = top + len(c["groups"]) * step - group_gap + 14
    x = lambda v: left + v / c["x_max"] * (right - left)
    e = lambda t: html.escape(str(t))
    p = [f'<svg viewBox="0 0 {W} {bot + 48}" width="100%" role="img" aria-label="{e(c["title"])}" '
         f'font-family="Segoe UI, Arial, sans-serif" font-size="12">',
         f'<text x="20" y="30" font-size="16" fill="#191919">{e(c["title"])}</text>',
         f'<text x="20" y="52" fill="#666">{e(c["subtitle"])}</text>']
    lx = 20
    for s in c["series"]:
        p.append(f'<rect x="{lx}" y="67" width="12" height="12" rx="2" fill="{s["color"]}"/>'
                 f'<text x="{lx + 18}" y="78" fill="#191919">{e(s["name"])}</text>')
        lx += 18 + 7 * len(s["name"]) + 22
    for v in c["x_ticks"]:
        p.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{top - 10}" y2="{bot}" stroke="{"#e6e4df" if v else "#b9b6ae"}"/>'
                 f'<text x="{x(v):.1f}" y="{bot + 18}" text-anchor="middle" fill="#666">{v}</text>')
    p.append(f'<text x="{(left + right) / 2}" y="{bot + 38}" text-anchor="middle" fill="#666">{e(c["x_label"])}</text>')
    labels = []   # drawn after the reference line, on a white halo, so the line never crosses a number
    for g, group in enumerate(c["groups"]):
        y = top + g * step
        p.append(f'<text x="{left - 10}" y="{y + (step - group_gap) / 2 + 4:.1f}" text-anchor="end" fill="#191919">{e(group["name"])}</text>')
        for v, s in zip(group["values"], c["series"]):
            w = x(v) - left
            r = min(4, w)
            p.append(f'<path d="M{left},{y} h{w - r:.1f} a{r:.1f},{r:.1f} 0 0 1 {r:.1f},{r:.1f} v{bar - 2 * r:.1f} '
                     f'a{r:.1f},{r:.1f} 0 0 1 -{r:.1f},{r:.1f} h-{w - r:.1f} z" fill="{s["color"]}"/>')
            labels.append(f'<text x="{x(v) + 6:.1f}" y="{y + bar / 2 + 4}" fill="#191919" stroke="#fff" stroke-width="4" '
                          f'paint-order="stroke">{v:.1f}</text>')
            y += bar + gap
    m = c["marker"]
    p.append(f'<line x1="{x(m["x"]):.1f}" x2="{x(m["x"]):.1f}" y1="{top - 10}" y2="{bot}" stroke="#666" '
             f'stroke-width="1.5" stroke-dasharray="6 4"/>'
             f'<text x="{x(m["x"]):.1f}" y="{top - 16}" text-anchor="middle" fill="#666">{e(m["label"])}</text>')
    caption = f'<figcaption>{e(c["caption"])}</figcaption>' if c.get("caption") else ""
    return "".join(p + labels) + "</svg>" + caption


def chart_svg(c):
    """Line chart: one line per series, dashed reference markers, end labels. "type": "bars" makes bars_svg's chart."""
    if c.get("type") == "bars":
        return bars_svg(c)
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
    # End labels sit level with their line's last point, pushed down where two would overlap.
    end_y, floor = {}, float("-inf")
    for s in sorted(c["series"], key=lambda s: -c["rows"][-1][s["name"]]):
        end_y[s["name"]] = floor = max(y(c["rows"][-1][s["name"]]) + 4, floor + 15)
    for s in c["series"]:
        pts = [(r["boats"], r[s["name"]]) for r in c["rows"]]
        d = " ".join(f'{"L" if k else "M"}{x(b):.1f},{y(v):.1f}' for k, (b, v) in enumerate(pts))
        dash = ' stroke-dasharray="7 4"' if s.get("dashed") else ""
        p.append(f'<path d="{d}" fill="none" stroke="{s["color"]}" stroke-width="2.5"{dash}/>')
        p += [f'<circle cx="{x(b):.1f}" cy="{y(v):.1f}" r="3.5" fill="{s["color"]}"/>' for b, v in pts]
        b, v = pts[-1]
        p.append(f'<text x="{x(b) + 10:.1f}" y="{end_y[s["name"]]:.1f}" fill="{s["color"]}">{e(s["name"])} ${v:.2f}</text>')
        if s.get("label_start"):
            b, v = pts[0]
            p.append(f'<text x="{x(b) + 64:.1f}" y="{y(v) + 4:.1f}" fill="{s["color"]}">{e(s["name"])} ${v:.2f}</text>')
    p.append("</svg>")
    caption = f'<figcaption>{e(c["caption"])}</figcaption>' if c.get("caption") else ""
    return "".join(p) + caption
