"""Build the d18650 design's section of the report, then recompile the whole report.

Usage:  python designs/d18650/report/build_section.py [--renders] [--no-compile] [--html-only]
        (the same as: python report/build.py --design d18650)

See report/section.py for the steps. This file writes the parts of section.md that come straight
from design.json (build/open_decisions.md, build/cost_status.md) and the design's row of the
overview, from design.json key_figures, the board.json files and the KiCad layout.
"""
import argparse
import os
import sys

VERSION = "0.1.5"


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

DESIGN = "d18650"


def prepare(ctx, out):
    d = ctx["design"]
    (out / "open_decisions.md").write_text(
        "\n".join(f"- {x}" for x in d.get("open_decisions", [])) + "\n", encoding="utf-8")
    missing = ctx["cost"]["missing"]
    if missing:
        text = ("**Not yet estimated.** The cost model (report/cost_model.py) needs " + "; ".join(missing)
                + ". None of these exist yet for this design, so this report gives no landed cost for it.\n")
    else:
        text = ("Priced by report/cost_model.py: Option A from the combined board's JLCPCB quote, Option B's nav "
                "and stern boards as the combined board with parts removed.\n")
    (out / "cost_status.md").write_text(text, encoding="utf-8")


def summary(ctx):
    kf, b = ctx["kf"], ctx["boards"]
    p = ctx["pcb"].get("combined", {})
    rng = lambda k: f"{k['runtime_h']} h ({k['runtime_range_h'][0]}–{k['runtime_range_h'][1]})"
    r, g, w = kf["red"], kf["green"], kf["white"]
    started = [k for k in ("nav", "stern") if not b[k]["status"].lower().startswith(("not started", "cost estimate only"))]
    maturity = (f"Combined board: laid out and routed, {p.get('footprints', '?')} footprints and "
                f"{p.get('tracks', '?')} tracks; JLCPCB fab files 2026-12-23, quote 2026-12-24. Nav and stern boards: "
                + ("not drawn; priced as the combined board with parts removed." if not started else "started."))
    return {"overview": {
        "what": ("One 18650 Li-ion cell in an SMT holder instead of the LiPo pouch, on the same board and in the "
                 "same tube, with its sidelights sized for 2 nm (eights) and a brighter stern light. Combined board laid out, "
                 "routed and quoted; nav and stern boards priced from it."),
        "rows": {
            "Battery": (f"One 18650 Li-ion cell ({kf['cell']['reference'].split(',')[0]}, unprotected, "
                        f"{kf['cell']['rated_mAh']} mAh rated) in a MYOUNG BH-18650-B1BA002 holder, fitted after delivery"),
            "Charger": (f"IP2312U switching charger at {kf['charge']['current_A']} A, USB-C or USB-B: "
                        f"{kf['charge']['hours_to_full'][0]}–{kf['charge']['hours_to_full'][1]} h to full"),
            "LED drivers": "2 TPS61165 boost drivers: one for red, one shared by green (nav) and white (stern)",
            "Nav light": (f"{r['leds']} red in {r['strings']} strings at {r['string_mA']} mA each ({r['total_mA']} mA), "
                          f"{g['leds']} green at {g['total_mA']} mA"),
            "Stern light": (f"{w['leds']} white, {w['per_face']} per face, in {w['strings']} strings at about "
                            f"{w['string_mA']} mA each ({w['total_mA']} mA)"),
            "Dead ahead (red, green) and astern (white)": (
                f"75% forward-scattering wall: red {r['dead_ahead_cd']} cd (red taken warm), green about "
                f"{g['dead_ahead_cd']} cd (at {g['dead_ahead_mA']} mA), white about {w['dead_astern_cd']} cd "
                f"(modelled with sim/screens.py: least over the 135° stern arc, opaque cap, lowest brightness group). "
                f"Dimmest grade red"),
            "Runtime": (f"Nav {rng(kf['nav'])}, stern {rng(kf['stern'])}, on a {kf['cell']['reference'].split(',')[0]}; "
                        f"nav misses its {kf['nav']['target_h']} h target"),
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
