"""Build the powerOnly design's section of the report, then recompile the whole report.

Usage:  python designs/powerOnly/report/build_section.py [--no-compile] [--html-only]
        (the same as: python report/build.py --design powerOnly)

See report/section.py for the steps. This file supplies what section.md takes from the design's data,
sim/results_boost.json: {{run.*}} (run times and efficiency), {{loop.*}} (phase margins) and {{sw.*}}
(start-up and load step), and the design's row of the report's overview. The design has no LEDs, so
there are no renders of the light, and no quote, so there are no cost tables.
"""
import argparse
import os
import sys

VERSION = "0.1.0"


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

import json
from pathlib import Path

DESIGN = "powerOnly"
FOLDER = Path(__file__).resolve().parents[1]
INPUTS = ("sim/results_boost.json",)
FITTED = (1000, 220)      # R12 in ohm, C13 in nF


def prepare(ctx, out):
    r = json.loads((FOLDER / "sim" / "results_boost.json").read_text(encoding="utf-8"))
    run = {}
    for x in r["runtime"]:
        e = run.setdefault("w" + f"{x['load_W']:.1f}".replace(".", ""), {})
        e["two" if x["cells"] == 2 else "one"] = f"{x['hours']:.1f}"
        if x["cells"] == 2:
            e["eff"] = f"{100 * x['efficiency']:.0f}"
    ctx["run"] = run
    row = next(x for x in r["loop"] if (x["worst"]["Rc"], x["worst"]["Cc_nF"]) == FITTED)
    ctx["loop"] = {"worst": f"{row['worst']['margin_deg']:.0f}",
                   "typical": f"{row['typical_3.6V_0.2A_30uF']['margin_deg']:.0f}"}
    sw = r["switching"]
    steps = [x for x in sw if x["load_A"] == 0.2]
    ctx["sw"] = {"il": f"{max(x['start_peak_inductor_A'] for x in sw):.1f}",
                 "low": f"{min(x['step_low_V'] for x in steps):.1f}", "high": f"{max(x['step_high_V'] for x in steps):.1f}"}


def summary(ctx):
    w = ctx["run"]["w25"]
    return {"overview": {
        "what": ("A board with no LEDs: two 18650 cells, a USB charger and a 12 V converter, to power a ready-made certified "
                 "12 V bow light mounted on the tube's screw cap. One board laid out; not quoted."),
        "rows": {
            "Battery": "Two 18650 Li-ion cells in parallel (3350 mAh each) in a Keystone 1049 holder, fitted after delivery",
            "Charger": "IP2312U switching charger at 1.48 A, USB-C: about 5 h to full",
            "LED drivers": "None. A TPS55340 boost converter gives 12.1 V at up to 0.4 A",
            "Nav light": "None on the board: a bought 12 V light on the cap",
            "Stern light": "None",
            "Runtime": f"{w['two']} h for a 2.5 W light, {w['one']} h on one cell",
            "Maturity": f"One board laid out and routed ({ctx['pcb']['board']['footprints']} footprints); JLCPCB fab files 2026-12-15, no quote",
        }}}


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["design"] = DESIGN
        rec.work["compile"] = not _ARGS.no_compile
        sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "report"))
        import section
        section.main_for(DESIGN)
