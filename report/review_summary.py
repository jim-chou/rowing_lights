"""Build the review-summary PDFs (for people) from the REVIEWS.md files (for agents).

    python report/review_summary.py            # HTML and PDF for every summary
    python report/review_summary.py --html     # HTML only (report/build/review_summary_<scope>.html)

The repo-root REVIEWS.md is an index: its "Review summaries" table links each summary, one per design
in designs/<design>/review/REVIEWS.md and one for shared items in common/REVIEWS.md. Each summary is
the source of the PDF named by its front matter's human_version, written next to it: edit the
Markdown, never the PDF. For each summary this script
  - drops the YAML front matter and every <!-- agent-only --> ... <!-- /agent-only --> block,
  - adds the index's "Project context" section, so each PDF stands alone,
  - adds an "Open items" list gathered from every table row whose Status is Open or Optional,
  - renders the rest with report/mdconv.py and the design report's stylesheet, adding `code` spans
    and a colour for each status, and prints it to PDF with Edge or Chrome (as report/build.py does).
"""
import html
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import mdconv  # noqa: E402
from build import CSS, find_browser  # noqa: E402

INDEX = ROOT / "REVIEWS.md"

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
    """The REVIEWS.md files linked from the index's "Review summaries" table."""
    md = INDEX.read_text(encoding="utf-8")
    table = md[md.index("## Review summaries"):]
    return [ROOT / p for p in re.findall(r"\]\(([^)]*REVIEWS\.md)\)", table)]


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
    out = out.replace("<table><thead><tr><th>ID</th>", '<table class="rec"><thead><tr><th>ID</th>')
    scope = src.parent.name if src.parent.name != "review" else src.parent.parent.name
    html_out = HERE / "build" / f"review_summary_{scope}.html"
    html_out.parent.mkdir(exist_ok=True)
    html_out.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
                        f"<style>{CSS}{EXTRA_CSS}</style></head><body>{out}</body></html>", encoding="utf-8")
    print("wrote", html_out.relative_to(ROOT))
    if not browser:
        return
    pdf = src.parent / pdf_name
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={profile}", f"--print-to-pdf={pdf}", html_out.as_uri()],
                       check=True, capture_output=True, timeout=300)
    print(f"wrote {pdf.relative_to(ROOT)} ({time.time() - t0:.1f} s)")


def build(html_only=False):
    browser = None
    if not html_only:
        browser = find_browser()
        if not browser:
            sys.exit("No Edge or Chrome found; set BROWSER to a Chromium-based browser.")
    for src in summaries():
        build_one(src, browser)


if __name__ == "__main__":
    build(html_only="--html" in sys.argv)
