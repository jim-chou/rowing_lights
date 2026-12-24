"""Build the updatedSimple design's section of the report, then recompile the whole report.

Usage:  python designs/updatedSimple/report/build_section.py [--renders] [--no-compile] [--html-only]
        (the same as: python report/build.py --design updatedSimple)

See report/section.py for the steps. This file supplies what section.md takes from the design's data:
  {{sim.*}}     sim/results_runtime.json, the run-time model's variants
  {{hand_fitted}}  price of the parts fitted by hand, per board (board.json)
  {{quote.*}}   each board's JLCPCB quote total, added up from its board.json "quote"
  {{us.*}}      delivered cost per boat for each option, from report/cost_model.py
  {{cross.*}}   the number of boats from which an option beats RowKraft
  {{tube.*}}    the render model's dead-ahead and dead-astern figures, at a full cell and after 8 hours
  build/cost_*.md, build/chart.json, build/open_items.md   cost tables, chart, open rows of review/REVIEWS.md
and the design's row of the report's overview.
"""
import argparse
import os
import sys

VERSION = "0.2.1"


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

import json
import re
from pathlib import Path

DESIGN = "updatedSimple"
FOLDER = Path(__file__).resolve().parents[1]
INPUTS = ("sim/results_runtime.json", "review/REVIEWS.md")   # hashed by report/section.py, besides its own list
TWO_NM_CD = 4.3


def quote_total(q: dict, c: dict) -> float:
    """The total of a board's JLCPCB quote, from the parts board.json keeps."""
    return (q["pcb"] + q["parts"] + q["smt"] + sum(q["per_board_fees"].values()) + q["setup"] + q["stencil"]
            + q["fixture"] + q["extended_fee"] * c["extended_part_sides"])


def hours_above(points: dict, key: str, floor: float) -> float | None:
    """Hours until points[h][key] falls below floor, linear between the model's points; None if it never does."""
    pts = sorted((float(h), p[key]) for h, p in points.items())
    if pts[0][1] < floor:
        return 0.0
    for (h0, v0), (h1, v1) in zip(pts, pts[1:]):
        if v1 < floor:
            return h0 + (v0 - floor) / (v0 - v1) * (h1 - h0)
    return None


def tube_figures(sim: dict, render: dict) -> dict:
    """The render model's intensity off the LED edge (full cell), and the same scaled by the LEDs' own dimming."""
    out = {}
    for colour, variant, key in (("red", "bowstern_bow", "red_cd"), ("green", "bowstern_bow", "green_cd"),
                                 ("white", "bowstern_stern", "red_cd")):   # the model files white under both colours
        start = render["figures"]["intensity_cd"][colour][0]
        points = sim[variant]["points"]
        ratio = start / points["0"][key]
        h = hours_above(points, key, TWO_NM_CD / ratio)
        at = "8" if "8" in points else "6"   # the bow light's cell runs out before 8 hours
        life = "all 8 hours" if at == "8" else f"all {sim[variant]['hours_to_3V0']} hours"
        out[colour] = {"start": f"{start:.1f}", "later": f"{ratio * points[at][key]:.1f} cd after {at} h",
                       "two_nm": life if h is None else "never" if h == 0 else f"about {h:.1f} h"}
    return out


def chart(cm, names: list, rows: list, cross: dict) -> dict:
    """Cost chart: options A and C and RowKraft. Option B runs within a few dollars of A, too close to draw."""
    short = {names[0]: "A: Through-hole", names[2]: "C: Bow/stern", "RowKraft": "RowKraft"}
    look = {"A: Through-hole": ("#e8663d", False), "C: Bow/stern": ("#2f6fd6", False), "RowKraft": ("#1aa36f", True)}
    return {
        "title": f"Two bow/stern boards (C) beat RowKraft from about {cross['C']} boats, option A from about {cross['A']}",
        "subtitle": "Delivered cost per boat (USD): lights, cells, shipping, tariffs and sales tax",
        "x_label": "Boats ordered (each boat gets one bow light and one stern light)",
        "caption": "Landed-cost model in this report · 5–100 boats · option B is left out because it follows A closely",
        "y_min": 40, "y_max": 145, "y_ticks": [40, 60, 80, 100, 120, 140], "x_ticks": [5, 25, 50, 75, 100],
        "series": [{"name": n, "color": c, "dashed": d, "label_start": not d} for n, (c, d) in look.items()],
        "rows": [{"boats": r["boats"], **{s: r[n] for n, s in short.items()}} for r in rows],
        "markers": [{"x": cross["C"], "label_y": 93, "label": f"C beats RowKraft from ≈ {cross['C']} boats"},
                    {"x": cross["A"], "label_y": 86, "label": f"A beats RowKraft from ≈ {cross['A']} boats"}]}


def open_items(text: str) -> str:
    """The rows of review/REVIEWS.md whose status is Open, as a table of ID and item."""
    rows = re.findall(r"^\| (U[RX]-\d+) \| Open \| [\d-]+ \| (.*?) \|", text, re.M)
    if not rows:
        return "None.\n"
    return "\n".join(["| ID | Open item |", "| --- | --- |"]
                     + [f"| {i} | {item.replace('`', '')} |" for i, item in rows]) + "\n"


def prepare(ctx, out):
    import cost_model as cm   # on the path: report/section.py imported it
    results = json.loads((FOLDER / "sim" / "results_runtime.json").read_text(encoding="utf-8"))
    ctx["sim"] = sim = results["variants"]
    ctx["capacity_mAh"] = results["assumptions"]["capacity_mAh"]
    ctx["quote"] = {b: f"${quote_total(j['quote'], j['cost']):.2f}" for b, j in ctx["boards"].items()}
    ctx["hand_fitted"] = f"${ctx['boards']['bow']['cost']['hand_fitted']['price']:.2f}"
    if not ctx["render"]:
        raise SystemExit(f"{DESIGN}: no renders; section.md needs their figures (see KICAD_PYTHON in report/section.py)")
    ctx["tube"] = tube_figures(sim, ctx["render"])

    cm.use(DESIGN)
    blocks, names, rows = cm.blocks()
    opts = cm.options()
    ctx["us"] = {o["letter"]: {n: f"${v:.2f}" for n, v in o["per_boat"].items()} for o in ctx["cost"]["options"]}
    ctx["us"]["RowKraft"] = {n: f"${v:.2f}" for n, v in ctx["cost"]["references"]["RowKraft"].items()}
    per_boat = lambda o, n: cm.option_order(o[1], o[2], n)["total"] / n
    ctx["cross"] = {o[0]: cm.first(lambda n: per_boat(o, n) < cm.reference("RowKraft", n)) for o in opts}
    for name, text in blocks.items():
        (out / f"cost_{name}.md").write_text(text + "\n", encoding="utf-8")
    (out / "chart.json").write_text(json.dumps(chart(cm, names, rows, ctx["cross"]), indent=1, ensure_ascii=False),
                                    encoding="utf-8")
    (out / "open_items.md").write_text(open_items((FOLDER / "review" / "REVIEWS.md").read_text(encoding="utf-8")),
                                       encoding="utf-8")


def summary(ctx):
    sim, kf, t = ctx["sim"], ctx["kf"], ctx["tube"]
    bow, stern = sim["bowstern_bow"], sim["bowstern_stern"]
    run = lambda v: f"{v['hours_to_3V0']} h ({v['cold_or_aged_cell_hours']} h on a cell at 85% of its capacity)"
    return {"overview": {
        "what": ("The RowKraft circuit on a protected 18650 cell in a holder, with twice the LEDs on plain resistors and "
                 "no LED drivers: the simplest of the designs. It dims as the cell runs down. Three boards laid out and "
                 "quoted: a through-hole bow light, a surface-mount bow light, and one that is a bow or a stern light by a jumper."),
        "rows": {
            "Battery": (f"One protected 18650 Li-ion cell (NCR18650GA inside, {ctx['capacity_mAh']} mAh minimum) in an "
                        f"{kf['holder']['mpn']} holder, fitted after delivery"),
            "Charger": f"TP4056 linear charger at {kf['charger']['current_A']:g} A, USB-C: about 5 h to full",
            "LED drivers": "None: one resistor per bank of LEDs, so brightness follows the cell voltage",
            "Nav light": (f"Bow/stern board: 6 red at {bow['start']['red_mA_per_led']} mA and 6 green at "
                          f"{bow['start']['green_mA_per_led']} mA each on a full cell. The two bow boards: 12 red, 12 green"),
            "Stern light": f"Bow/stern board: 12 white, 6 per face, at {stern['start']['red_mA_per_led']} mA each on a full cell",
            "Dead ahead (red, green) and astern (white)": (
                f"Not modelled the same way, so not comparable with the other column. Render model only, bow/stern board, "
                f"50% fully diffusing wall, full cell, then later: red {t['red']['start']} then {t['red']['later']}, green "
                f"{t['green']['start']} then {t['green']['later']}, white {t['white']['start']} then {t['white']['later']}"),
            "Runtime": f"Bow/stern board, to 3.0 V, dimming throughout: bow {run(bow)}, stern {run(stern)}",
            "Maturity": ("Three boards laid out and routed ("
                         + ", ".join(f"{ctx['pcb'][b]['footprints']} footprints" for b in ctx["design"]["boards"])
                         + "); JLCPCB fab files 2026-12-21 and 2026-12-23, quotes 2026-12-24"),
        }}}


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["design"] = DESIGN
        rec.work["renders"] = _ARGS.renders
        rec.work["compile"] = not _ARGS.no_compile
        sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "report"))
        import section
        section.main_for(DESIGN)
