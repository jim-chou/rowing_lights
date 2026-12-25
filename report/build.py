"""Compile "Boat Light Design Report.pdf": front matter, overview, then one major section per design.

Usage:
  python report/build.py                    recompile from each design's last built section
  python report/build.py --design d18650    rebuild that design's section first (repeatable), then recompile
  python report/build.py --all              rebuild every design's section, then recompile
  python report/build.py ... --renders      with --design or --all: redo the renders even if unchanged
  python report/build.py ... --html-only    stop at report/build/report.html

report/report.json lists the designs in report order ("designs"; those also in "archived" are
appendices: they go last and are left out of the overview's list and table), the options and references the
cost sections cover, the title and the PDF's name. Each design's section is built by its own
designs/<design>/report/build_section.py (see report/section.py) into
designs/<design>/report/build/: section.html, summary.json and the renders. Running a design's
build_section.py directly does the same as --design and then recompiles.

The front matter is report/front.md. Its "<!-- designs -->" is replaced by the list of designs and its
"<!-- overview table -->" by the comparison table, both written from every design's build/summary.json, so rebuilding one design's section updates the overview.
Its "<!-- jlcpcb cost table -->" is replaced by what each board costs from JLCPCB, priced by
report/cost_model.py, and its "<!-- after delivery table -->" by what each still needs after delivery,
from report/jlcpcb_costs.json; its two "one-sided" marks get the same tables for the boards quoted with one
face assembled.
A section whose inputs changed since it was built is reported as out of date (and is still used), unless
its design is archived;
a design with no built section yet is built.

With the PDF it writes report/built_from.json, the hashes of the design files each section was built from.
Commit both: report/report_check.py, which the pre-commit hook runs, compares them with the staged files.

No packages to install: the Markdown subset is converted by report/mdconv.py, charts are drawn as
SVG, and Microsoft Edge (or Chrome) prints the HTML to PDF in headless mode. Set BROWSER to use
another Chromium. The renders need numpy and Pillow: report/section.py runs them with KiCad's Python.
"""
import argparse
import os
import sys

VERSION = "0.5.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--design", action="append", default=[], metavar="NAME",
                    help="rebuild that design's section first (repeatable)")
    ap.add_argument("--all", action="store_true", help="rebuild every design's section")
    ap.add_argument("--renders", action="store_true", help="with --design or --all: redo renders even if unchanged")
    ap.add_argument("--html-only", action="store_true", help="stop at report/build/report.html")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import cost_model  # noqa: E402
import mdconv  # noqa: E402
import section  # noqa: E402

FRONT = HERE / "front.md"
JLCPCB_COSTS = HERE / "jlcpcb_costs.json"
HTML_OUT = HERE / "build" / "report.html"
BUILT_FROM = HERE / "built_from.json"

CSS = """
@page { size: Letter; margin: 0.8in 0.85in 0.75in 0.85in;
  @bottom-right { content: counter(page) " / " counter(pages); font: 8pt 'Segoe UI', sans-serif; color: #888; } }
body { font: 10.5pt/1.5 'Segoe UI', Arial, sans-serif; color: #1f1f1f; }
h1, h2, h3, h4 { font-family: Georgia, 'Times New Roman', serif; font-weight: normal; color: #111;
  break-after: avoid; page-break-after: avoid; }
h1.title { font-size: 28pt; margin: 0 0 4pt; }
h1.major { font-size: 24pt; margin: 0 0 10pt; padding-bottom: 6pt; border-bottom: 1px solid #ccc8bd;
  break-before: page; page-break-before: always; }
h2 { font-size: 17pt; margin: 22pt 0 6pt; }
h3 { font-size: 13pt; margin: 16pt 0 4pt; }
h4 { font-size: 11pt; margin: 12pt 0 3pt; }
p { margin: 0 0 8pt; }
ul { margin: 0 0 8pt; padding-left: 18pt; }
li { margin-bottom: 3pt; }
a { color: #1f5fbf; }
.byline { color: #555; margin-bottom: 14pt; }
table { border-collapse: collapse; margin: 6pt 0 12pt; break-inside: avoid; page-break-inside: avoid; font-size: 9.5pt; }
table.long { break-inside: auto; page-break-inside: auto; }
tr { break-inside: avoid; page-break-inside: avoid; }
th, td { border: 1px solid #ddd9d0; padding: 4pt 7pt; text-align: left; vertical-align: top; }
th { background: #f3f2ef; color: #555; font-weight: normal; }
td strong, th strong { font-weight: 600; }
figure { margin: 8pt 0 10pt; break-inside: avoid; page-break-inside: avoid; }
figcaption { font-size: 9pt; color: #666; margin-top: 2pt; }
.images { text-align: center; break-inside: avoid; page-break-inside: avoid; margin-bottom: 4pt; }
.images img { max-width: 48%; max-height: 6.2in; margin: 0 0.5%; vertical-align: top; }
.images.n2 img { max-height: 4.8in; }
.images.n3 img { max-width: 32.3%; }
.images.n4 img { max-width: 24%; }
.missing { color: #b00; font-weight: 600; }
.toc, .toc ul { list-style: none; padding-left: 0; font-size: 9pt; line-height: 1.3; }
.toc ul { padding-left: 16pt; margin: 1pt 0 4pt; }
.toc > li { margin: 4pt 0 0; font-weight: 600; }
.toc ul li { font-weight: normal; margin: 0; }
.toc a { text-decoration: none; }
.keep { break-inside: avoid; page-break-inside: avoid; }
.lead { break-after: avoid; page-break-after: avoid; }
"""


def fmt_cost(s, boats=(10, 20, 50)):
    c = s["cost"]
    if c.get("missing"):
        return (f"Not yet estimated: {len(c['missing'])} cost inputs missing (quote, battery price, board cost data); "
                "see the design's Cost status")
    parts = []
    for o in c["options"]:
        name = {"combined": "two combined boards", "split": "split nav and stern boards"}.get(o["option"], o["option"].lower())
        parts.append(f"{o['letter']} ({name}): " + ", ".join(f"${o['per_boat'][str(n)]:,.2f}" for n in boats))
    refs = "; ".join(f"{r} " + ", ".join(f"${v[str(n)]:,.2f}" for n in boats) for r, v in c["references"].items())
    return (f"Delivered per boat at {', '.join(map(str, boats))} boats: " + "; ".join(parts)
            + (f". For comparison, {refs}" if refs else ""))


def designs_md(summaries):
    """The overview's list of designs, from each design's build/summary.json."""
    return "\n".join(f"- **[{s['title']}](#{s['anchor']}).** " + s.get("overview", {}).get("what", "")
                     for s in summaries) + "\n"


def overview_md(summaries):
    """The overview's comparison table, from each design's build/summary.json."""
    labels = []
    for s in summaries:
        for k in s.get("overview", {}).get("rows", {}):
            if k not in labels:
                labels.append(k)
    head = "| | " + " | ".join(f"**{s['title']}**" for s in summaries) + " |"
    rows = [head, "| --- " * (len(summaries) + 1) + "|"]
    clean = lambda t: str(t).replace("|", "/").replace("\n", " ")
    for k in labels:
        rows.append(f"| {k} | " + " | ".join(clean(s.get("overview", {}).get("rows", {}).get(k, "—")) for s in summaries) + " |")
    rows.append("| Delivered cost | " + " | ".join(clean(fmt_cost(s)) for s in summaries) + " |")
    rows.append("| Section built | " + " | ".join(clean(s["built"]) for s in summaries) + " |")
    return "\n".join(rows) + "\n"


def jlcpcb_costs_md(summaries):
    """Four tables for the boards in report/jlcpcb_costs.json: the cost from JLCPCB and what is needed after
    delivery, first for the fully assembled boards, then for those quoted with one face assembled."""
    cm = cost_model
    d0, d2 = cm.d0, cm.d2
    shown = {s["design"] for s in summaries}
    data = json.loads(JLCPCB_COSTS.read_text(encoding="utf-8"))

    def tables(entries, parts_head, one_sided):
        costs, finish = [], []
        for e in entries:
            if e["design"] not in shown:
                continue
            cm.use(e["design"])
            alt = cm.ALTS[0]
            b = alt["boards"][e["board"]]
            hand = b["hand_fitted"]
            if one_sided:   # an Economic quote of its own, complete in the entry
                q = dict(e["quote"], smt_joints=1)
                b = dict(b, quote=q, parts=q["parts"] / q["boards"], joints=1, extended=q["extended"],
                         per_board_fees=sum(q["per_board_fees"].values()), added_price=0.0, added_joints=0)
            else:
                b = dict(b, quote={**b["quote"], **e.get("quote", {})})
            # the same board without its battery and hand-fitted parts, so order() prices JLCPCB's share only
            bare = dict(b, hand_fitted=0.0, alt=dict(alt, battery=dict(price=0.0, shipping_base=0.0, shipping_each=0.0)))
            landed = {n: cm.order([(bare, n)])["total"] for n in (5, 10, 20)}
            name = e["name"] + (f" (quoted {e['quoted']})" if "quoted" in e else "")
            costs.append(f"| {name} | " + " | ".join(f"**{d0(v)}** ({d2(v / n)} each)" for n, v in landed.items())
                         + f" | {d2(cm.order([(bare, 10)])['factory'])} | "
                         + f"{d2(cm.board_pcb(b, 10) / 10 + cm.per_board(b))} | {d0(cm.fixed(b))} | "
                         + " | ".join(f"{d0(10 * v)} ({d2(v)} each)" for v in (cm.assembly(b), cm.parts(b))) + " |")
            price = dict(cell=d2(cm.battery_price(alt, 10)), hand=d2(hand))
            finish.append(f"| {e['name']} | {e['parts'].format(**price)} | {e['work'].format(**price)} |")
        return (cm.table(["Board", "Landed, 5 boards", "Landed, 10 boards", "Landed, 20 boards", "JLCPCB's price, 10 boards",
                          "Per board without fees", "Setup, once per order", "Assembly, all 10 boards", "Parts, all 10 boards"], costs) + "\n",
                cm.table(["Board", parts_head, "Work to do"], finish) + "\n")

    return (*tables(data["boards"], "Parts to buy, per board", False),
            *tables(data["one_sided"], "Further parts, per board", True))


def toc(body):
    """Contents: each major (#) heading with its ## headings under it."""
    out, cur = [], None
    for level, hid, text in re.findall(r'<h([12]) id="([^"]+)"[^>]*>(.*?)</h\1>', body):
        a = f'<a href="#{hid}">{text}</a>'
        if level == "1":
            if cur is not None:
                out.append(cur + "</ul></li>")
            cur = f"<li>{a}<ul>"
        elif cur is not None:
            cur += f"<li>{a}</li>"
    if cur is not None:
        out.append(cur + "</ul></li>")
    return '<ul class="toc">' + "".join(out).replace("<ul></ul>", "") + "</ul>"


def find_browser():
    candidates = [os.environ.get("BROWSER", ""),
                  r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                  r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                  r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    candidates += [shutil.which(n) or "" for n in ("msedge", "google-chrome", "chromium", "chromium-browser")]
    return next((c for c in candidates if c and Path(c).exists()), None)


def print_pdf(browser, page, pdf, timeout=300):
    """Print an HTML file to PDF. Edge can return before it has written the file, so wait for a
    complete PDF in a temporary folder, then move it into place; a stale PDF is never left as if new."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        out = Path(tmp) / "out.pdf"
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--allow-file-access-from-files", f"--user-data-dir={Path(tmp) / 'profile'}",
                        f"--print-to-pdf={out}", page.as_uri()], check=True, capture_output=True, timeout=timeout)
        end = time.time() + timeout
        while not (out.exists() and out.read_bytes().rstrip().endswith(b"%%EOF")):
            if time.time() > end:
                sys.exit(f"The browser wrote no PDF for {page.name} in {timeout} s")
            time.sleep(0.2)
        shutil.copyfile(out, pdf)


def compile_report(html_only=False):
    t0 = time.time()
    c = section.config()
    summaries, bodies = [], []
    archived = set(c.get("archived", []))
    order = [d for d in c["designs"] if d not in archived] + [d for d in c["designs"] if d in archived]
    for d in order:
        out = section.build_dir(d)
        if not (out / "section.html").exists() or not (out / "summary.json").exists():
            print(f"{d}: no built section yet; building it")
            section.build_design(d)
        s = json.loads((out / "summary.json").read_text(encoding="utf-8"))
        if d not in archived and s.get("inputs") != section.inputs_hash(d):
            print(f"{d}: section is out of date (its inputs changed since {s['built']}); "
                  f"run python report/build.py --design {d}")
        summaries.append(s)
        bodies.append((out / "section.html").read_text(encoding="utf-8"))
    md = FRONT.read_text(encoding="utf-8")
    md = md.replace("{{date}}", time.strftime("%b %d, %Y").replace(" 0", " "))
    current = [s for s in summaries if s["design"] not in archived]
    costs, finish, costs_one, finish_one = jlcpcb_costs_md(current)
    for mark, text in (("<!-- designs -->", designs_md(current)), ("<!-- overview table -->", overview_md(current)),
                       ("<!-- jlcpcb cost table -->", costs), ("<!-- after delivery table -->", finish),
                       ("<!-- one-sided cost table -->", costs_one), ("<!-- one-sided after delivery table -->", finish_one)):
        if mark not in md:
            sys.exit(f"{FRONT.name} has no {mark}")
        md = md.replace(mark, text)
    md = mdconv.select(md, section.selected(c))
    front = mdconv.Converter(HERE, id_prefix="front-", title_first=True).convert(md)
    body = front + "\n" + "\n".join(bodies)
    body = body.replace("<!--TOC-->", toc(body))
    body = body.replace('src="repo:', f'src="{ROOT.as_uri()}/')
    title = c.get("title", "Boat Light Design Report")
    HTML_OUT.parent.mkdir(exist_ok=True)
    HTML_OUT.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
                        f"<style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
    print("wrote", HTML_OUT.relative_to(ROOT))
    if html_only:
        return
    browser = find_browser()
    if not browser:
        sys.exit("No Edge or Chrome found; set BROWSER to a Chromium-based browser.")
    pdf = ROOT / c.get("pdf", f"{title}.pdf")
    print_pdf(browser, HTML_OUT, pdf)
    record = {"pdf": section.digest(pdf.read_bytes()),
              "designs": {s["design"]: s.get("sources", {}) for s in current}}
    BUILT_FROM.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {pdf.relative_to(ROOT)} and {BUILT_FROM.relative_to(ROOT)} (compiled in {time.time() - t0:.1f} s)")


def main(args=None, rec=None):
    if args is None:
        args = _parse_args()
    c = section.config()
    designs = list(args.design)
    unknown = [d for d in designs if d not in c["designs"]]
    if unknown:
        sys.exit(f"not in report/report.json designs: {', '.join(unknown)}")
    if args.all:
        designs = c["designs"]
    if rec is not None:
        rec.work["designs_rebuilt"] = list(designs)
        rec.work["html_only"] = args.html_only
        if designs:
            rec.phase("sections")
    for d in designs:
        section.build_design(d, force_renders=args.renders)
    if rec is not None:
        rec.phase("compile")
    compile_report(html_only=args.html_only)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS, rec)
