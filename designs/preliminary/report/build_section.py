"""Build the preliminary design's section of the report, then recompile the whole report.

Usage:  python designs/preliminary/report/build_section.py [--renders] [--no-compile] [--html-only]
        (the same as: python report/build.py --design preliminary)

See report/section.py for the steps. This file supplies the design's row of the overview,
written from design.json, the board.json files, the cost model and the KiCad layout.
"""
import argparse
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--renders", action="store_true", help="redo renders even if inputs are unchanged")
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

DESIGN = "preliminary"


def current_mA(sense_ohm):
    """TPS61165: LED current = 0.2 V across the parallel sense resistors."""
    return 0.2 * sum(1 / r for r in sense_ohm) * 1000


def summary(ctx):
    d, kf, b = ctx["design"], ctx["kf"], ctx["boards"]
    drv = d["drivers"]
    r, g, w = drv["r"], drv["g"], drv["w"]
    i = kf["intensity_cd"]
    p = ctx["pcb"].get("combined", {})
    rng = lambda k: f"{k['runtime_h']} h ({k['runtime_range_h'][0]}–{k['runtime_range_h'][1]})"
    maturity = (f"Combined board: {b['combined']['status']} The layout has {p.get('on_board', '?')} footprints "
                f"and {p.get('tracks', '?')} tracks. Nav and stern boards: "
                f"{b['nav']['status'].split('.')[0].lower()}.")
    return {"overview": {
        "what": ("The first design, priced in detail. " + d["description"].split(".")[0] + "."
                 " Its combined board is laid out with fab files; the split nav and stern boards are cost estimates."),
        "rows": {
            "Battery": d["battery"]["part"],
            "Charger": "TP4056 linear charger, USB-C",
            "LED drivers": f"{len(drv) - 1} TPS61165 boost drivers, one per colour",
            "Nav light": (f"{r['leds']} red at {current_mA(r['sense_ohm']):.0f} mA, "
                          f"{g['leds']} green at {current_mA(g['sense_ohm']):.1f} mA"),
            "Stern light": f"{w['leds']} white, {w['leds'] // 2} per face, at {current_mA(w['sense_ohm']):.1f} mA",
            "Dead ahead (red, green) and astern (white)": (
                f"75% forward-scattering wall: red {i['red']['wall_75_forward']} cd, green {i['green']['wall_75_forward']} cd, "
                f"white {i['white']['wall_75_forward']} cd. 50% diffusing wall: {i['red']['wall_50_diffusing']}, "
                f"{i['green']['wall_50_diffusing']} and {i['white']['wall_50_diffusing']} cd. Dimmest grade red, typical white"),
            "Runtime": f"Nav {rng(kf['nav'])}, stern {rng(kf['stern'])}, on the 1800 mAh cell",
            "Maturity": maturity,
        }}}


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["design"] = DESIGN
        rec.work["renders"] = _ARGS.renders
        rec.work["compile"] = not _ARGS.no_compile
        sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "report"))
        import section
        section.main_for(DESIGN)
