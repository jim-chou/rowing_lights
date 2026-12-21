"""Build the powerOnly design's section of the report, then recompile the whole report.

Usage:  python designs/powerOnly/report/build_section.py [--no-compile] [--html-only]
        (the same as: python report/build.py --design powerOnly)

See report/section.py for the steps. This file supplies what section.md takes from the design's data,
sim/results_power_path.json: {{run.*}} (run times and efficiency), {{sw.*}} (switch-on) and {{chg.*}}
(charging), sim/results_inductor.json: {{ind.*}} (peak current in L1), and the design's row of the
report's overview. The design has no LEDs, so there are no renders of the light, and the cost tables
are in the design's README.md.
"""
import argparse
import os
import sys

VERSION = "0.3.0"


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
INPUTS = ("sim/results_power_path.json", "sim/results_inductor.json")


def prepare(ctx, out):
    r = json.loads((FOLDER / "sim" / "results_power_path.json").read_text(encoding="utf-8"))
    run = {}
    for x in r["runtime"]:
        e = run.setdefault("w" + f"{x['load_W']:.1f}".replace(".", ""), {})
        e["two" if x["cells"] == 2 else "one"] = f"{x['hours']:.1f}"
        if x["cells"] == 2:
            e["eff"] = f"{100 * x['efficiency']:.0f}"
    ctx["run"] = run
    w3 = [x for x in r["output"] if " 3 W" in x["case"]]
    out_v = sorted({f"{x['J4_V_at_1.45_s']:.1f}" for x in w3})
    ctx["sw"] = {"out": " to ".join(out_v), "peak": f"{max(x['peak_A_from_VBUS'] for x in w3):.1f}"}
    amps = [x["cells_A"] for x in r["charging"] if x["charger_V"] >= 5.1]
    ctx["chg"] = {"low": f"{min(amps):.1f}", "high": f"{max(amps):.2f}"}
    r = json.loads((FOLDER / "sim" / "results_inductor.json").read_text(encoding="utf-8"))

    def peak(case):
        return max(x["peak_A"] for x in r["cases"] if x["case"].startswith(case))
    ctx["ind"] = {"w3": f"{peak('3 W light'):.1f}", "limit": f"{peak('design limit'):.1f}",
                  "over": f"{peak('overload'):.0f}", "sat": f"{r['ratings']['saturation_A']:.0f}"}


def summary(ctx):
    w = ctx["run"]["w30"]
    return {"overview": {
        "what": ("A board with no LEDs: two 18650 cells and a power-bank chip that gives 12 V, to power a ready-made "
                 "12 V bow light mounted on the tube's screw cap. One board laid out and quoted; not built."),
        "rows": {
            "Battery": "Two 18650 Li-ion cells in parallel (3350 mAh each) in a Keystone 1049 holder, fitted after delivery",
            "Charger": "IP5356M power-bank chip, USB-C: about 5 to 9 h to full",
            "LED drivers": "None. The IP5356M gives 12 V at up to 0.4 A, asked for by a CH224A trigger chip",
            "Nav light": "None on the board: a bought 12 V light on the cap",
            "Stern light": "None",
            "Runtime": f"{w['two']} h for a 3 W light, {w['one']} h on one cell",
            "Maturity": f"One board laid out and routed ({ctx['pcb']['board']['footprints']} footprints); JLCPCB quote 2026-12-19; not built",
        }}}


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["design"] = DESIGN
        rec.work["compile"] = not _ARGS.no_compile
        sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "report"))
        import section
        section.main_for(DESIGN)
