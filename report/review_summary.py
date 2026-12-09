"""Build "Boatlight Design Review Summary.pdf" (for people) from REVIEWS.md (for agents).

    python report/review_summary.py            # HTML and PDF
    python report/review_summary.py --html     # HTML only (report/build/review_summary.html)

REVIEWS.md is the source: edit it, never the PDF. This script
  - drops the YAML front matter and every <!-- agent-only --> ... <!-- /agent-only --> block,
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

SRC = ROOT / "REVIEWS.md"
HTML_OUT = HERE / "build" / "review_summary.html"
TITLE = "Boatlight Design Review Summary"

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


def build(html_only=False):
    t0 = time.time()
    raw = SRC.read_text(encoding="utf-8")
    updated = re.search(r"^updated:\s*(\S+)", raw, flags=re.M)
    md = strip_agent_parts(raw)
    intro = (f"Generated from REVIEWS.md on {time.strftime('%Y-%m-%d')} "
             f"(content as of {updated.group(1) if updated else 'unknown'}). "
             f"{sum(1 for _ in rows(md))} items: {tally(md)}. "
             "Paths are relative to the repository root; seven-character codes are git commits.\n")
    # Title, intro line, then the open-items list ahead of the first section.
    head, _, body = md.partition("\n## ")
    md = head.rstrip() + "\n\n" + intro + "\n" + open_items(md) + "\n## " + body
    out = mdconv.Converter(ROOT, title_first=True).convert(md)
    out = re.sub(r"`([^`]+)`", lambda m: f"<code>{m.group(1)}</code>", out)
    out = re.sub(r"<td>(%s)</td>" % "|".join(STATUSES),
                 lambda m: f'<td class="st st-{m.group(1).lower()}">{m.group(1)}</td>', out)
    out = out.replace("<table><thead><tr><th>ID</th>", '<table class="rec"><thead><tr><th>ID</th>')
    HTML_OUT.parent.mkdir(exist_ok=True)
    HTML_OUT.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{html.escape(TITLE)}</title>'
                        f"<style>{CSS}{EXTRA_CSS}</style></head><body>{out}</body></html>", encoding="utf-8")
    print("wrote", HTML_OUT.relative_to(ROOT))
    if html_only:
        return
    browser = find_browser()
    if not browser:
        sys.exit("No Edge or Chrome found; set BROWSER to a Chromium-based browser.")
    pdf = ROOT / f"{TITLE}.pdf"
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={profile}", f"--print-to-pdf={pdf}", HTML_OUT.as_uri()],
                       check=True, capture_output=True, timeout=300)
    print(f"wrote {pdf.relative_to(ROOT)} ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    build(html_only="--html" in sys.argv)
