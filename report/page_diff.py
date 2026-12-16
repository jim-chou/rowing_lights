"""Show what changed in a generated PDF: the changed text, and pictures of only the changed pages.

    python report/page_diff.py --out FOLDER
    python report/page_diff.py "common/Shared Review Summary.pdf" --base HEAD --out FOLDER

Compares the PDF in the working tree with the one in a git commit, page by page as they look (the page-number line
at the bottom is ignored, and pages that only moved count as unchanged). Prints the changed page numbers and the
changed lines of text, and writes the changed pages two to a picture, changed_1.png and so on, into FOLDER
(use one outside the repository). Read the text first: open the pictures for layout, figures and tables.
"""
import argparse
import os
import sys

VERSION = "0.1.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("pdf", nargs="?", default="Boat Light Design Report.pdf", help="PDF, relative to the repository root")
    ap.add_argument("--base", default="origin/main", help="commit to compare with")
    ap.add_argument("--out", required=True, metavar="FOLDER", help="folder for the pictures")
    ap.add_argument("--max-pages", type=int, default=8, help="most changed pages to draw")
    ap.add_argument("--max-lines", type=int, default=120, help="most changed lines of text to print")
    ap.add_argument("--width", type=int, default=800, help="width of one page in pixels")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
    import perflog  # noqa: E402
    ARGS = perflog.parse(_parse_args, __file__, VERSION)

import difflib  # noqa: E402
import hashlib  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
from pathlib import Path  # noqa: E402

import pymupdf  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FOOTER = 0.05   # part of the page height at the bottom that holds the page number


def body(page):
    r = page.rect
    return pymupdf.Rect(r.x0, r.y0, r.x1, r.y1 - r.height * FOOTER)


def look(page):
    return hashlib.md5(page.get_pixmap(dpi=50, colorspace=pymupdf.csGRAY, clip=body(page)).samples).hexdigest()


def text(doc):
    return [s for p in doc for s in (re.sub(r"\s+", " ", x).strip() for x in p.get_text(clip=body(p)).splitlines()) if s]


def main(a, rec):
    pdf = (ROOT / a.pdf).resolve()
    rel = pdf.relative_to(ROOT).as_posix()
    old = subprocess.run(["git", "show", f"{a.base}:{rel}"], cwd=ROOT, capture_output=True)
    if old.returncode:
        sys.exit(f"stopped: {rel} is not in {a.base}")
    rec.add_file(pdf)
    rec.phase("compare")
    was, now = pymupdf.open(stream=old.stdout, filetype="pdf"), pymupdf.open(pdf)
    ops = difflib.SequenceMatcher(None, [look(p) for p in was], [look(p) for p in now], autojunk=False).get_opcodes()
    pages = [n for tag, _i, _j, k, m in ops if tag != "equal" for n in range(k, m)]
    gone = sum(j - i for tag, i, j, _k, _m in ops if tag == "delete")
    rec.work.update(pages=len(now), changed=len(pages))
    print(f"{rel}: {len(was)} -> {len(now)} pages; {len(pages)} changed: {', '.join(str(n + 1) for n in pages) or 'none'}"
          + (f"; {gone} removed" if gone else ""))
    diff = [d for d in difflib.unified_diff(text(was), text(now), lineterm="", n=0) if not d.startswith(("---", "+++", "@@"))]
    print("\n".join(diff[:a.max_lines]))
    if len(diff) > a.max_lines:
        print(f"... {len(diff) - a.max_lines} more changed lines (--max-lines)")
    rec.phase("draw")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("changed_*.png"):
        f.unlink()
    draw = pages[:a.max_pages]
    for s in range(0, len(draw), 2):
        ims = []
        for n in draw[s:s + 2]:
            z = a.width / now[n].rect.width
            px = now[n].get_pixmap(matrix=pymupdf.Matrix(z, z))
            ims.append(Image.frombytes("RGB", (px.width, px.height), px.samples))
        sheet = Image.new("RGB", (sum(i.width for i in ims), max(i.height for i in ims)), "white")
        x = 0
        for i in ims:
            sheet.paste(i, (x, 0))
            x += i.width
        f = out / f"changed_{s // 2 + 1}.png"
        sheet.save(f)
        print(f"{f.as_posix()}: pages {', '.join(str(n + 1) for n in draw[s:s + 2])}")
    if len(pages) > len(draw):
        print(f"not drawn: pages {', '.join(str(n + 1) for n in pages[len(draw):])} (--max-pages)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with perflog.run(__file__, VERSION) as REC:
        main(ARGS, REC)
