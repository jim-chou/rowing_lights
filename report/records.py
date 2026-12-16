"""Read and change single rows of the review summaries without reading the whole files.

    python report/records.py list                              open and optional rows of every summary, one short line each
    python report/records.py list --design d18650 --status Done --grep "fiducial"
    python report/records.py show DL-27 UX-16                  the full rows
    python report/records.py set DO-15 --status Decided --outcome-file o.txt
    python report/records.py add UX --status Done --item "..." --outcome-file o.txt --source "`designs/...`"

The summaries are the ones in REVIEWS.md's index table. "set" changes only the fields given; --append-file adds
to the end of the outcome instead of replacing it. "add" takes the next free number of the prefix and puts the row
after the last one with that prefix. Both set the row's date and the file's "updated" date, keep the other lines as
they are, and print the new row. Then run review_summary.py --changed for the PDFs.
Text with quotes, backticks or $ is safest in a file: the shell does not touch it.
"""
import argparse
import os
import re
import sys
import time

VERSION = "0.1.0"
STATUSES = ("Open", "Optional", "Fixed", "Done", "Decided", "Superseded")


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list", help="one short line per row", formatter_class=_HelpFormatter)
    p.add_argument("--design", help="folder name under designs/, or 'shared'; all if left out")
    p.add_argument("--status", nargs="+", choices=STATUSES + ("all",), default=["Open", "Optional"], help="statuses to list")
    p.add_argument("--grep", metavar="REGEX", help="only rows matching this, ignoring case")
    p = sub.add_parser("show", help="full rows by ID", formatter_class=_HelpFormatter)
    p.add_argument("ids", nargs="+", metavar="ID")
    for name, text in (("set", "change fields of a row"), ("add", "add a row")):
        p = sub.add_parser(name, help=text, formatter_class=_HelpFormatter)
        p.add_argument("id", metavar="ID" if name == "set" else "PREFIX")
        new = name == "add"
        p.add_argument("--status", choices=STATUSES, required=new, help="new status")
        p.add_argument("--date", default=time.strftime("%Y-%m-%d"), help="date of the row")
        p.add_argument("--item", required=new, help="text of the Item column")
        p.add_argument("--source", required=new, help="text of the Source column")
        g = p.add_mutually_exclusive_group(required=new)
        g.add_argument("--outcome", help="text of the Outcome column")
        g.add_argument("--outcome-file", metavar="FILE", help="file with the text of the Outcome column")
        if not new:
            g.add_argument("--append-file", metavar="FILE", help="file with text to add to the end of the outcome")
    return ap.parse_args(argv)


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
    import perflog  # noqa: E402
    ARGS = perflog.parse(_parse_args, __file__, VERSION)

from pathlib import Path  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def summaries():
    md = (ROOT / "REVIEWS.md").read_text(encoding="utf-8")
    return [ROOT / p for p in re.findall(r"\]\(([^)]*\.md)\)", md[md.index("## Review summaries"):])]


def scope(path):
    return path.parent.parent.name if path.parent.name == "review" else "shared"


def cells_of(line):
    c = [x.strip() for x in line.strip().strip("|").split("|")] if line.startswith("|") else []
    return c if len(c) == 6 and c[1] in STATUSES else None


def load(path):
    """Lines with their own line ends, so that saving changes nothing else."""
    return path.read_bytes().decode("utf-8").splitlines(keepends=True)


def all_rows():
    for path in summaries():
        for n, line in enumerate(load(path)):
            c = cells_of(line)
            if c:
                yield path, n, c


def clean(text, what):
    text = " ".join(text.split())
    if "|" in text:
        sys.exit(f"stopped: the {what} contains a | character, which would break the table")
    return text


def read(name):
    return Path(name).read_text(encoding="utf-8")


def save(path, lines, date):
    for n, line in enumerate(lines[:12]):
        m = re.match(r"updated:\s*(\d{4}-\d\d-\d\d)", line)
        if m and m.group(1) < date:
            lines[n] = line.replace(m.group(1), date)
    path.write_bytes("".join(lines).encode("utf-8"))


def row(c):
    return "| " + " | ".join(c) + " |"


def change(a):
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", a.date):
        sys.exit("stopped: --date must be YYYY-MM-DD")
    rows = list(all_rows())
    text = a.outcome if a.outcome is not None else read(a.outcome_file) if a.outcome_file else None
    if a.cmd == "set":
        hits = [r for r in rows if r[2][0] == a.id]
        if len(hits) != 1:
            sys.exit(f"stopped: {len(hits)} rows have the ID {a.id}")
        path, n, c = hits[0]
        if a.append_file:
            text = c[4] + " " + read(a.append_file)
        if not (a.status or a.item or a.source or text):
            sys.exit("stopped: nothing to change")
        c = [c[0], a.status or c[1], a.date, a.item or c[3], text or c[4], a.source or c[5]]
    else:
        pre = a.id.rstrip("-") + "-"
        hits = [(p, n, int(c[0][len(pre):])) for p, n, c in rows if re.fullmatch(re.escape(pre) + r"\d+", c[0])]
        if not hits:
            sys.exit(f"stopped: no rows start with {pre}; add the first row of a new prefix by hand")
        path, n, _ = hits[-1]
        if len({p for p, _n, _i in hits}) > 1:
            sys.exit(f"stopped: {pre} is used in more than one summary; add the row by hand")
        c = [f"{pre}{max(i for _p, _n, i in hits) + 1}", a.status, a.date, a.item, text, a.source]
    c = [clean(x, h) for x, h in zip(c, ("ID", "status", "date", "item", "outcome", "source"))]
    lines = load(path)
    end = "\r\n" if lines[n].endswith("\r\n") else "\n"
    if a.cmd == "set":
        lines[n] = row(c) + end
    else:
        lines[n] = lines[n].rstrip("\r\n") + end
        lines.insert(n + 1, row(c) + end)
    save(path, lines, a.date)
    print(f"{path.relative_to(ROOT).as_posix()}:\n{row(c)}")


def listing(a):
    found = 0
    for path, _n, c in all_rows():
        if a.design and scope(path).lower() != a.design.lower():
            continue
        if "all" not in a.status and c[1] not in a.status:
            continue
        if a.grep and not re.search(a.grep, " ".join(c), re.I):
            continue
        found += 1
        print(f"{c[0]} {c[1]} {c[2]} [{scope(path)}] {c[3][:110]}")
    print(f"{found} rows")


def show(ids):
    rows = {c[0]: (path, c) for path, _n, c in all_rows()}
    for i in ids:
        if i in rows:
            print(f"{rows[i][0].relative_to(ROOT).as_posix()}: {row(rows[i][1])}")
    missing = [i for i in ids if i not in rows]
    if missing:
        sys.exit("stopped: no row with ID " + ", ".join(missing))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with perflog.run(__file__, VERSION) as rec:
        rec.work["command"] = ARGS.cmd
        if ARGS.cmd == "list":
            listing(ARGS)
        elif ARGS.cmd == "show":
            show(ARGS.ids)
        else:
            change(ARGS)
