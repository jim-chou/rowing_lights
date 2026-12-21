"""Build the review-summary PDFs (for people) from the review summary files (for agents).

    python report/review_summary.py            # HTML and PDF for every summary
    python report/review_summary.py --changed  # only the ones whose Markdown differs from origin/main
    python report/review_summary.py --html     # HTML only (report/build/review_summary_<scope>.html)

The repo-root REVIEWS.md is an index: its "Review summaries" table links each summary, one per design
in designs/<design>/review/REVIEWS.md and one for shared items in common/SharedReviewSummary.md. Each summary is
the source of the PDF named by its front matter's human_version, written next to it: edit the
Markdown, never the PDF. For each summary this script
  - drops the YAML front matter and every <!-- agent-only --> ... <!-- /agent-only --> block,
  - adds the index's "Project context" section, so each PDF stands alone,
  - adds an "Open items" list gathered from every table row whose Status is Open or Optional,
  - renders the rest with report/mdconv.py and the design report's stylesheet, adding `code` spans
    and a colour for each status, and prints it to PDF with Edge or Chrome (as report/build.py does).
It also prints common/ai_human_review.md (how the person and the AI worked together) as it stands, with
none of those additions.
"""
import argparse
import os
import sys

VERSION = "0.2.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--html", action="store_true", help="write HTML only (report/build/review_summary_<scope>.html)")
    ap.add_argument("--changed", action="store_true",
                    help="build only the summaries whose Markdown changed since the branch left origin/main "
                         "(all of them if the index's \"Project context\" section changed)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import html
import re
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import mdconv  # noqa: E402
from build import CSS, find_browser, print_pdf  # noqa: E402

INDEX = ROOT / "REVIEWS.md"
PLAIN = [ROOT / "common" / "ai_human_review.md"]   # printed as they stand

EXTRA_CSS = """
code { font: 8.6pt Consolas, 'Courier New', monospace; color: #444; overflow-wrap: anywhere; }
table.rec { table-layout: fixed; font-size: 9pt; }
table.rec td:nth-child(1), table.rec td:nth-child(3) { white-space: nowrap; color: #555; }
table.rec th:nth-child(1) { width: 10%; } table.rec th:nth-child(2) { width: 9%; }
table.rec th:nth-child(3) { width: 10%; } table.rec th:nth-child(4) { width: 20%; }
table.rec th:nth-child(5) { width: 35%; } table.rec th:nth-child(6) { width: 16%; }
td.st { white-space: nowrap; font-weight: 600; }
td.st-open { color: #b3261e; } td.st-optional { color: #a06000; }
td.st-fixed, td.st-done { color: #2e7d32; } td.st-decided { color: #1f5fbf; } td.st-superseded { color: #888; }
table { width: 100%; break-inside: auto; page-break-inside: auto; }
tr { break-inside: avoid; page-break-inside: avoid; }
thead { display: table-header-group; }
.keep { break-inside: auto; page-break-inside: auto; }
"""

STATUSES = ("Open", "Optional", "Fixed", "Done", "Decided", "Superseded")


def strip_agent_parts(md):
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    return re.sub(r"<!-- agent-only -->.*?<!-- /agent-only -->\n?", "", md, flags=re.S)


def rows(md):
    """Yield (section heading, cells) for every record row: | ID | Status | Date | Item | Outcome | Source |."""
    heading = ""
    for line in md.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if len(cells) == 6 and cells[1] in STATUSES:
            yield heading, cells


def open_items(md):
    out, last = ["## Open items", "",
                 "Everything below still needs an action or a decision. "
                 "Each ID refers to the full row in the sections that follow.", ""], None
    for heading, (rid, status, _date, item, outcome, _src) in rows(md):
        if status not in ("Open", "Optional"):
            continue
        if heading != last:
            out += ["", f"**{heading}**", ""]
            last = heading
        tag = " (optional)" if status == "Optional" else ""
        out.append(f"- **{rid}** {item}{tag}: {outcome}")
    return "\n".join(out) + "\n"


def tally(md):
    counts = {}
    for _h, cells in rows(md):
        counts[cells[1]] = counts.get(cells[1], 0) + 1
    return ", ".join(f"{counts[s]} {s.lower()}" for s in STATUSES if s in counts)


def summaries():
    """The summary files linked from the index's "Review summaries" table."""
    md = INDEX.read_text(encoding="utf-8")
    table = md[md.index("## Review summaries"):]
    return [ROOT / p for p in re.findall(r"\]\(([^)]*\.md)\)", table)]


def context():
    md = strip_agent_parts(INDEX.read_text(encoding="utf-8"))
    m = re.search(r"^## Project context\n.*?(?=^## )", md, flags=re.M | re.S)
    return m.group(0) if m else ""


def build_one(src, browser):
    t0 = time.time()
    raw = src.read_text(encoding="utf-8")
    updated = re.search(r"^updated:\s*(\S+)", raw, flags=re.M)
    pdf_name = re.search(r'^human_version:\s*"([^"]+)"', raw, flags=re.M).group(1)
    md = strip_agent_parts(raw)
    title = re.search(r"^# (.+)$", md, flags=re.M).group(1).strip()
    rel = src.relative_to(ROOT).as_posix()
    intro = (f"Generated from {rel} on {time.strftime('%Y-%m-%d')} "
             f"(content as of {updated.group(1) if updated else 'unknown'}). "
             f"{sum(1 for _ in rows(md))} items: {tally(md)}. "
             "IDs are unique across the project's summaries (index: REVIEWS.md at the repository root). "
             "Paths are relative to the repository root; seven-character codes are git commits.\n")
    # Title, intro line, open items and project context, then the summary's own sections.
    head, _, body = md.partition("\n## ")
    md = head.rstrip() + "\n\n" + intro + "\n" + open_items(md) + "\n" + context() + "\n## " + body
    out = mdconv.Converter(ROOT, title_first=True).convert(md)
    out = re.sub(r"`([^`]+)`", lambda m: f"<code>{m.group(1)}</code>", out)
    out = re.sub(r"<td>(%s)</td>" % "|".join(STATUSES),
                 lambda m: f'<td class="st st-{m.group(1).lower()}">{m.group(1)}</td>', out)
    out = re.sub(r'<table(?: class="long")?>(?=<thead><tr><th>ID</th>)', '<table class="rec">', out)
    scope = src.parent.name if src.parent.name != "review" else src.parent.parent.name
    html_out = HERE / "build" / f"review_summary_{scope}.html"
    html_out.parent.mkdir(exist_ok=True)
    html_out.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
                        f"<style>{CSS}{EXTRA_CSS}</style></head><body>{out}</body></html>", encoding="utf-8")
    print("wrote", html_out.relative_to(ROOT))
    if not browser:
        return
    pdf = src.parent / pdf_name
    print_pdf(browser, html_out, pdf)
    print(f"wrote {pdf.relative_to(ROOT)} ({time.time() - t0:.1f} s)")


def toc(body):
    """Contents for a [TOC] line: each ## heading with its ### headings under it."""
    items = []
    for level, hid, text in re.findall(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', body):
        link = f'<a href="#{hid}">{text}</a>'
        if level == "2" or not items:
            items.append([link, []])
        else:
            items[-1][1].append(f"<li>{link}</li>")
    return '<ul class="toc">' + "".join(
        f"<li>{a}" + (f"<ul>{''.join(sub)}</ul>" if sub else "") + "</li>" for a, sub in items) + "</ul>"


def build_plain(src, browser):
    """A document with no record rows: only the front matter is dropped."""
    t0 = time.time()
    raw = src.read_text(encoding="utf-8")
    pdf = src.parent / re.search(r'^human_version:\s*"([^"]+)"', raw, flags=re.M).group(1)
    md = strip_agent_parts(raw)
    title = re.search(r"^# (.+)$", md, flags=re.M).group(1).strip()
    out = mdconv.Converter(ROOT, title_first=True).convert(md)
    out = out.replace("<!--TOC-->", toc(out))
    html_out = HERE / "build" / f"{src.stem}.html"
    html_out.parent.mkdir(exist_ok=True)
    html_out.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
                        f"<style>{CSS}{EXTRA_CSS}</style></head><body>{out}</body></html>", encoding="utf-8")
    print("wrote", html_out.relative_to(ROOT))
    if browser:
        print_pdf(browser, html_out, pdf)
        print(f"wrote {pdf.relative_to(ROOT)} ({time.time() - t0:.1f} s)")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True).stdout


def changed_only(srcs):
    """Those of srcs that differ from the commit where the branch left origin/main, or are new."""
    base = git("merge-base", "origin/main", "HEAD").strip()
    section = r"^## Project context\n.*?(?=^## )"
    old, new = (re.search(section, t, flags=re.M | re.S) for t in
                (git("show", f"{base}:REVIEWS.md"), INDEX.read_text(encoding="utf-8")))
    if (old and old.group(0)) != (new and new.group(0)):
        return srcs
    names = set(git("-c", "core.quotePath=false", "diff", "--name-only", base).splitlines())
    names |= set(git("-c", "core.quotePath=false", "ls-files", "--others", "--exclude-standard").splitlines())
    return [s for s in srcs if s.relative_to(ROOT).as_posix() in names]


def build(html_only=False, rec=None, changed=False):
    browser = None
    if not html_only:
        browser = find_browser()
        if not browser:
            sys.exit("No Edge or Chrome found; set BROWSER to a Chromium-based browser.")
    if rec is not None:
        rec.phase("summaries")
    srcs, plain = summaries(), PLAIN
    if changed:
        srcs, plain = changed_only(srcs), changed_only(plain)
        if not srcs and not plain:
            print("no summary changed; nothing built")
    if rec is not None:
        rec.work["summaries"] = len(srcs)
        rec.work["plain"] = len(plain)
    for src in srcs:
        build_one(src, browser)
    if rec is not None:
        rec.phase("plain")
    for src in plain:
        build_plain(src, browser)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["html_only"] = _ARGS.html
        rec.work["changed_only"] = _ARGS.changed
        build(html_only=_ARGS.html, rec=rec, changed=_ARGS.changed)
