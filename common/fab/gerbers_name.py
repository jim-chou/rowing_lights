"""The file name of a board's gerbers: <design>_<board>_gerbers.zip, from its folder designs/<design>/<board>/.

    python common/fab/gerbers_name.py                                   every board and its file name
    python common/fab/gerbers_name.py designs/updatedSimple/bow         only this one: updatedSimple_bow_gerbers.zip

JLCPCB names an order after the uploaded file, so each board's file has its own name. This is the one place that
makes the name: fab_outputs.py, serve_fab.py, fab_check.py and export_pcbway.py import gerbers_name(). Until
2026-12-24 every board's file was called gerbers.zip; those of boards archived before then still are.

Any path inside the board's folder will do (its kicad/ or fab/jlcpcb/ folder, or the board file). Exit code 2 for a
path that is not inside designs/<design>/<board>/.
"""
import argparse
import os
import sys

VERSION = "0.1.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("paths", metavar="PATH", nargs="*", help="board folder(s), or anything inside one; every board if left out")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

from pathlib import Path  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def gerbers_name(path: "str | Path") -> str:
    """The gerbers' file name for the board whose folder is, or contains, path. ValueError if there is none."""
    p = Path(path).resolve()
    for d in (p, *p.parents):
        if d.parent.parent.name == "designs":
            return f"{d.parent.name}_{d.name}_gerbers.zip"
    raise ValueError(f"{path} is not inside a board folder, designs/<design>/<board>/")


def main(paths: "list[str]", rec) -> int:
    boards = paths or sorted(p.parents[1] for p in (ROOT / "designs").glob("*/*/kicad/*.kicad_pcb"))
    rec.work["boards"] = len(boards)
    for b in boards:
        try:
            name = gerbers_name(b)
        except ValueError as e:
            print(f"gerbers_name: {e}", file=sys.stderr)
            return 2
        missing = "" if paths or (b / "fab" / "jlcpcb" / name).is_file() else "  (not there: archived, or not made yet)"
        print(name if paths else f"{b.relative_to(ROOT).as_posix()}: {name}{missing}")
    return 0


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        code = main(_ARGS.paths, rec)
    sys.exit(code)
