"""Print a parts sourcing note (Markdown) to the PDF next to it, for people to read.

    python common/fab/sourcing_pdf.py                       # RowKraft's parts_sourcing.md -> "Parts Sourcing.pdf"
    python common/fab/sourcing_pdf.py NOTE.md -o "OUT.pdf"  # another note
    python common/fab/sourcing_pdf.py --html page.html      # also keep the HTML it prints

The Markdown is the source: edit it, never the PDF, then run this and commit both. The page is landscape
Letter, because the parts tables have eleven columns. The Markdown is converted by report/mdconv.py and
printed by Edge or Chrome, as report/build.py does (set BROWSER to use another Chromium).
"""
import argparse
import os
import sys

VERSION = "0.1.0"
_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
_FAB = os.path.join(_ROOT, "designs", "RowKraft", "combined", "fab")


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("note", nargs="?", default=os.path.join(_FAB, "parts_sourcing.md"), help="the Markdown file")
    ap.add_argument("-o", "--out", default=None, help='the PDF; if not given, "Parts Sourcing.pdf" next to the note')
    ap.add_argument("--html", default=None, help="also write the HTML to this file")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(_ROOT, "common"))
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import html
import re
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.join(_ROOT, "report"))
import mdconv  # noqa: E402
from build import find_browser, print_pdf  # noqa: E402

CSS = """
@page { size: 11in 8.5in; margin: 0.45in 0.55in 0.55in;
        @bottom-right { content: counter(page) " / " counter(pages); font: 8pt 'Segoe UI', sans-serif; color: #888; } }
* { box-sizing: border-box; }
body { margin: 0; font: 10.5pt/1.55 'Segoe UI', Arial, sans-serif; color: #1f1f1f; }
h1, h2, h3 { font-family: Georgia, serif; font-weight: 400; color: #111; break-after: avoid; }
h1 { font-size: 28pt; line-height: 1.2; margin: 8pt 0; }
h2 { font-size: 17pt; line-height: 1.2; margin: 22pt 0 8pt; }
h3 { font-size: 13pt; line-height: 1.2; margin: 16pt 0 6pt; }
h2[id^="appendix"] { break-before: page; }
p { margin: 0 0 10pt; orphans: 2; widows: 2; }
p.byline { color: #555; margin-bottom: 14pt; }
ul { margin: 0 0 10pt; padding-left: 18pt; }
li { margin-bottom: 3pt; break-inside: avoid; }
a { color: #1f5fbf; }
code { font: 0.93em Consolas, monospace; }
.keep { break-inside: avoid; }
.lead { break-after: avoid; }
.keep > p:last-of-type, .lead > p:last-child { margin-bottom: 5pt; }
table { border-collapse: collapse; font-size: 7.5pt; line-height: 1.6; margin: 0 0 14pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td { border: 0.75pt solid #ddd9d0; padding: 4pt 7pt; text-align: left; vertical-align: top; }
th { background: #f3f2ef; color: #555; font-weight: 400; }
td strong { font-weight: 600; }
"""


def page(note: Path) -> tuple[str, int]:
    """The note as an HTML page, and its number of table rows."""
    md = note.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", md, flags=re.M)
    body = mdconv.Converter(note.parent, title_first=True).convert(md)
    body = re.sub(r"`([^`]+)`", r"<code>\1</code>", body)
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f"<title>{html.escape(title.group(1) if title else note.stem)}</title>"
            f"<style>{CSS}</style></head><body>{body}</body></html>"), body.count("<tr>")


def main(a: argparse.Namespace, rec) -> None:
    note = Path(a.note).resolve()
    if not note.is_file():
        sys.exit(f"no file {note}")
    out = Path(a.out).resolve() if a.out else note.parent / "Parts Sourcing.pdf"
    browser = find_browser()
    if not browser:
        sys.exit("No Edge or Chrome found; set BROWSER to a Chromium-based browser.")
    rec.phase("convert")
    text, rec.work["table_rows"] = page(note)
    rec.work["note_bytes"] = note.stat().st_size
    if a.html:
        Path(a.html).write_text(text, encoding="utf-8")
    rec.phase("print")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        src = Path(tmp) / "note.html"
        src.write_text(text, encoding="utf-8")
        print_pdf(browser, src, out)
    print("wrote", out)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as _rec:
        main(_ARGS, _rec)
