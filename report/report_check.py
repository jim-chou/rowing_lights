"""Check that "Boat Light Design Report.pdf" was built from the design files in the git index.

Usage:  python report/report_check.py             check every design in the report
        python report/report_check.py --staged    for the pre-commit hook: check the designs this commit changes

Each build writes report/built_from.json: a hash of the PDF, and for each design the hashes of the design
files it was built from (report/section.py, sources(): schematics, boards, parts lists, board.json, design.json,
quotes, simulation results, the section's text and pictures, and the files its build_section.py names).
This script compares that record with the index, that is, with what would be committed, ignoring line ends.
Designs that are archived or not in the report (report/report.json) are not checked.

With --staged it refuses (exit 1) when a design whose files are in the commit does not match, or when the PDF
and the record do not belong together. Other designs that do not match get a warning. A change to a
design's README.md or review/REVIEWS.md without the report gets a reminder, because only a person can tell whether
it records a design decision.

To commit an intermediate step and update the report later in the same pull request, set REPORT_LATER=1 for
that commit: the refusal becomes a warning. Run this script without --staged before opening the pull request.

It cannot tell whether the section's text still describes the design: read it.
"""
import argparse
import os
import sys

VERSION = "0.1.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog="Examples:\n  python report/report_check.py\n  REPORT_LATER=1 git commit -F message.txt\n\n"
               f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--staged", action="store_true", help="check only what the staged changes touch")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
import subprocess
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import section  # noqa: E402

RECORD = "report/built_from.json"


def git(*args: str, data: bytes | None = None) -> bytes:
    return subprocess.run(["git", *args], cwd=section.ROOT, input=data, check=True, stdout=subprocess.PIPE).stdout


def names(out: bytes) -> list[str]:
    return [n for n in out.decode("utf-8").split("\0") if n]


def read_index(path: str) -> bytes:
    return git("cat-file", "blob", f":{path}")


def differences(recorded: dict[str, str], now: dict[str, str]) -> list[str]:
    """One line for each design file that is not as the report was built from it."""
    out = []
    for p in sorted(recorded.keys() | now.keys()):
        if p not in now:
            out.append(f"{p} (in the report's build, not in the commit)")
        elif p not in recorded:
            out.append(f"{p} (new since the report was built)")
        elif recorded[p] != now[p]:
            out.append(p)
    return out


def check(staged: bool) -> tuple[list[str], list[str]]:
    """Errors and warnings."""
    c = json.loads(read_index("report/report.json"))
    pdf = c["pdf"]
    designs = [d for d in c["designs"] if d not in c.get("archived", [])]
    index = names(git("ls-files", "-z"))
    changed = set(names(git("diff", "--cached", "--name-only", "--no-renames", "-z"))) if staged else set()
    if staged and not any(p in (pdf, RECORD) or p.startswith(tuple(f"designs/{d}/" for d in designs)) for p in changed):
        return [], []
    if RECORD not in index:
        return [f"{RECORD} is missing"], []
    built = json.loads(read_index(RECORD))
    errors, warnings = [], []
    concerned = not staged or bool({pdf, RECORD} & changed)
    for d in designs:
        recorded = built["designs"].get(d, {})
        now = section.sources(d, index, read_index)
        touched = not staged or bool(changed & (recorded.keys() | now.keys()))
        concerned = concerned or touched
        diff = differences(recorded, now)
        if diff:
            (errors if touched else warnings).append(
                f"the design report is out of date for {d}:\n" + "\n".join(f"  {x}" for x in diff)
                + f"\n  Run: python report/build.py --design {d}")
        elif not touched and pdf not in changed:
            notes = sorted(changed & {f"designs/{d}/README.md", f"designs/{d}/review/REVIEWS.md"})
            if notes:
                warnings.append(f"{', '.join(notes)} changed without the design report; "
                                "if it records a design decision, update the report too")
    if concerned and (pdf not in index or section.digest(read_index(pdf)) != built["pdf"]):
        errors.append(f'"{pdf}" and {RECORD} are not from the same build: stage both')
    return errors, warnings


def main(args, rec) -> None:
    errors, warnings = check(args.staged)
    rec.work.update(staged=args.staged, errors=len(errors), warnings=len(warnings))
    if args.staged and errors and os.environ.get("REPORT_LATER") == "1":
        warnings = errors + ["REPORT_LATER=1: committed anyway; update the report before the pull request is merged"] + warnings
        errors = []
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(e)
    if errors:
        if args.staged:
            print(f'Check section.md\'s text too, then stage section.md, "Boat Light Design Report.pdf" and {RECORD}.\n'
                  "To update the report in a later commit of the same pull request, commit with REPORT_LATER=1.")
        sys.exit(1)
    if not args.staged:
        print("The design report matches the design files in the index.")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS, rec)
