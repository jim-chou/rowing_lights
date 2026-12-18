"""Build the RowKraft design's section of the report, then recompile the whole report.

Usage:  python designs/RowKraft/report/build_section.py [--no-compile] [--html-only]
        (the same as: python report/build.py --design RowKraft)

See report/section.py for the steps. This file supplies the design's row of the report's overview.
The section's pictures are the boards' own renders (fab/render_*.png) and the schematics'
pictures (kicad/schematic.png, the net-label version, and kicad/wired.png, generated from it).
The text is static; the quotes and costs are in the board's fab/quote.md files.
"""
import argparse
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("--no-compile", action="store_true", help="build only this section; do not recompile the report")
    ap.add_argument("--html-only", action="store_true", help="stop at report/build/report.html")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

from pathlib import Path

DESIGN = "RowKraft"
FOLDER = Path(__file__).resolve().parents[1]
INPUTS = ("README.md",)


def summary(ctx):
    return {"overview": {
        "what": ("A re-drawing of the c.2012 RowKraft Beacon bow light's board, traced from photographs. "
                 "Two boards: the original's USB-B, and a USB-C variant with a sealed switch option. Not built."),
        "rows": {
            "Battery": "One 603450 pouch cell (YDL Battery, 1200 mAh; the original's is 1000 mAh), soldered on the board",
            "Charger": "MCP73831 single-cell charger, 500 mA",
            "LED drivers": "None: one shared ballast resistor per colour (15 or 33 ohm red, 27 or 47 ohm green)",
            "Nav light": "Red and green LEDs on the board, 6 of each",
            "Stern light": "A stern build of the same board, with white LEDs",
            "Runtime": "About 18.7 h on a full 1200 mAh cell (modelled, +/-15 %)",
            "Maturity": "Two boards laid out with JLCPCB fab files; quoted; not built",
        }}}


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["design"] = DESIGN
        rec.work["compile"] = not _ARGS.no_compile
        sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "report"))
        import section
        section.main_for(DESIGN)
