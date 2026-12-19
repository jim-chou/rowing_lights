"""Landed-cost model behind each design's cost tables.

Usage:  python report/cost_model.py [--design NAME]            print the tables and check the text
        python report/cost_model.py [--design NAME] --write    also rewrite the tables in
                                       designs/NAME/report/section.md and the series and rows in
                                       designs/NAME/report/chart_landed_cost.json (and, for the
                                       combined and split options against RowKraft, its title and
                                       crossover markers, from first())

Without --design, every design in report/report.json that has cost data is done. Each design's
section build (designs/NAME/report/build_section.py, or report/build.py --design NAME) runs this
with --write, so it rarely needs running by hand.

report/report.json says what the report covers:
  "designs"     folders under designs/ to include, in order
  "options"     "combined" (two combined boards per boat) and/or "split" (a nav and a stern board)
  "references"  bought lights to compare with, priced per pair

A design's prices come from designs/<design>/design.json (the JLCPCB quote it is based on, the parts
added after that quote, the battery) and from the board.json of each of its boards (parts price,
joints, Extended parts, boards per boat). A design without a quote, a battery price or a "cost"
block in every board.json has no cost data yet: cost_status() lists what is missing. Each selected
option of a design becomes one lettered option: A, B and so on, lettered within the design.

A design whose boards each have their own quote (RowKraft, updatedSimple) gives each board.json a
"quote" block of the same shape, which overrides design.json's, and names its options in design.json
"cost_options" as {option name: {board: boards per boat}}, or as {option name: [[board, boards per
boat, label], ...]} when a board appears twice as two separate assembly orders (a bow and a stern
build of one board, each with its own parts list and so its own setup fees). A board.json "cost" block may add
"hand_fitted": {"price": per board} for parts bought in the US and fitted by hand (sales tax, no
duty). A quote JLCPCB only honours up to some number of boards (Economic assembly: 30) has "up_to" and
"above", a second block of the same shape with its own "extended" line count, used for larger orders
(the parts price stays the first block's). A quote's optional "pcb" (the bare-board price it showed) scales the bare-board prices below.
Such a design has no report section yet: design.json "cost_report" names the Markdown file, relative
to the design folder, that holds its tables, and the chart is skipped when the design has none.

The tables between "<!-- model: NAME -->" and "<!-- end model -->" in section.md are generated.
The sentences that quote figures are not rewritten. They are written for one design with both
options and the RowKraft reference: for that selection the script lists each sentence it expects and
says which are missing, so they can be edited by hand. Then run report/build.py.
"""
import argparse
import os
import sys

VERSION = "0.4.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--design", action="append", default=[], metavar="NAME",
                    help="design to price (default: every design in report/report.json)")
    ap.add_argument("--write", action="store_true",
                    help="rewrite the tables in section.md and the series/rows (and title/markers) in chart_landed_cost.json")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DESIGNS = HERE.parent / "designs"
CONFIG = json.loads((HERE / "report.json").read_text(encoding="utf-8"))
DESIGN_NAMES = CONFIG.get("designs") or CONFIG["alternatives"]


def _design_json(name):
    return json.loads((DESIGNS / name / "design.json").read_text(encoding="utf-8"))


def report_file(name):
    """The file holding the design's generated tables: design.json "cost_report" (relative to the design
    folder) if it has one, else report/section.md."""
    return DESIGNS / name / _design_json(name).get("cost_report", "report/section.md")


def chart_file(name):
    return DESIGNS / name / "report" / "chart_landed_cost.json"

# ---- assumptions that do not depend on the design (see "Assumptions and caveats" in the report) ----
PCB_PRICE = {5: 8, 10: 10, 20: 16, 50: 30, 100: 50, 200: 80}   # bare boards, per batch
# Duty, reviewed 2026-12-12 (RowKraft fab/quote.md, CM-6). Boards and stencils: what JLCPCB collects
# when it ships duties paid (35 % on PCB and SMT, 90 % on stencils, its rates since 2026-03-17, not
# refunded or topped up), which is what an individual buyer pays. The legal rate for the assembled
# boards is 37.5 % (HTS 8531.90.30: free + 25 % Section 301 List 3 + 12.5 % forced-labour duty).
# Battery: Li-ion cells from China, HTS 8507.60, 3.4 % + 25 % Section 301 (since 2026-01-01) + 12.5 %.
TARIFF_BOARDS, TARIFF_BATTERY, TARIFF_STENCIL = 0.35, 0.409, 0.90
JLC_SHIP_BASE, JLC_SHIP_PER_BOARD, BROKERAGE = 30.0, 1.0, 40.0
SALES_TAX = 0.0825
BOATS = (5, 10, 15, 20, 25, 30, 50, 100)
PER_BOARD_SIZES = (5, 10, 20, 50, 100)
OPTION_BOARDS = {"combined": ("combined",), "split": ("nav", "stern")}
PALETTE = ("#e8663d", "#2f6fd6", "#8a5cc7", "#c79a1e", "#3aa6b9", "#b8477a")


def cost_status(name):
    """What the model still needs for this design: an empty list when it can price it."""
    folder = DESIGNS / name
    d = json.loads((folder / "design.json").read_text(encoding="utf-8"))
    missing = []
    boards = {b: json.loads((folder / b / "board.json").read_text(encoding="utf-8")) for b in priced_boards(d)}
    if not d.get("quote") and not (boards and all(j.get("quote") for j in boards.values())):
        missing.append("an assembly quote (design.json \"quote\", or a \"quote\" in every priced board.json)")
    if not (d.get("battery") or {}).get("price"):
        missing.append("a battery price and shipping (design.json \"battery\")")
    for b, j in boards.items():
        if not j.get("cost"):
            missing.append(f"parts, joints and Extended parts for the {j['title'].lower()} ({b}/board.json \"cost\")")
    return missing


def option_spec(d):
    """{option: [(board, boards per boat or None for board.json's per_boat, label), ...]}, one entry per
    assembly order. design.json "cost_options" is either a list of report.json options (for a design
    whose other boards are not started) or {option name: {board: boards per boat}} or {option name:
    [[board, boards per boat, label], ...]} for a design with options of its own."""
    co = d.get("cost_options")
    if isinstance(co, dict):
        return {o: [(b, n, b) for b, n in spec.items()] if isinstance(spec, dict)
                else [(e[0], e[1], e[2] if len(e) > 2 else e[0]) for e in spec] for o, spec in co.items()}
    return {o: [(b, None, b) for b in OPTION_BOARDS[o]] for o in CONFIG["options"] if o in (co or CONFIG["options"])}


def design_options(d):
    """The options a design is priced for, in order."""
    return list(option_spec(d))


def priced_boards(d):
    """The boards the design's priced options use, in design.json order."""
    used = {k for spec in option_spec(d).values() for k, _, _ in spec}
    return [b for b in d["boards"] if b in used]


def derived_cost(folder, q, c):
    """The cost block of a board that is the quoted board with parts taken off (board.json "cost":
    {"derived_from": "combined", "remove": [refs], "added_after_quote": [...]}). Uses the quote's
    per-line file (design.json quote.lines, relative to the design folder):
      "lines":  {LCSC: {"refs": [refs], "cost": line cost for the quoted boards, spares included}}
      "joints": {ref: solder joints}
    Each line's cost is shared equally among its refs; a line with no ref left drops out, and with
    it one feeder-loading fee (quote.extended_fee per line, the Standard PCBA rule). Ignores the spares
    and minimum quantities JLCPCB would buy for the smaller lines."""
    data = json.loads((folder / q["lines"]).read_text(encoding="utf-8"))
    gone = set(c["remove"])
    unknown = gone - {r for line in data["lines"].values() for r in line["refs"]}
    if unknown:
        raise SystemExit(f"{folder.name}: parts to remove that the quote does not have: {sorted(unknown)}")
    kept_lines = [(line, [r for r in line["refs"] if r not in gone]) for line in data["lines"].values()]
    kept_lines = [(line, refs) for line, refs in kept_lines if refs]
    refs = [r for _, rs in kept_lines for r in rs]
    return dict(c, parts_at_quote=sum(line["cost"] * len(rs) / len(line["refs"]) for line, rs in kept_lines) / q["boards"],
                parts_count_at_quote=len(refs), smd_joints_at_quote=sum(data["joints"][r] for r in refs),
                extended_part_sides=len(kept_lines))


def load_alternative(name):
    """designs/<name>/design.json and the board.json of each of its boards, as the model uses them."""
    folder = DESIGNS / name
    d = json.loads((folder / "design.json").read_text(encoding="utf-8"))
    dq, extra = d.get("quote"), d.get("added_after_quote", {}).get("parts", {})
    alt = dict(name=name, title=d["title"], label=d.get("label", d["title"]), quote=dq, battery=d["battery"],
               boards={}, options=design_options(d), check_text=d.get("cost_text_checked", True))
    for b in priced_boards(d):
        j = json.loads((folder / b / "board.json").read_text(encoding="utf-8"))
        c, q = j["cost"], j.get("quote") or dq
        if "derived_from" in c:
            c = derived_cost(folder, q, c)
        added = [(ref, extra[ref]) for ref in c["added_after_quote"]]
        parts = q["parts"] / q["boards"] if c["parts_at_quote"] == "quote" else c["parts_at_quote"]
        if "lines" in q:
            parts_change, extended = lines_after_quote(folder, q, c, added, d.get("changed_after_quote", {}).get("parts", {}))
        else:
            # no per-line quote data: a part added after the quote on a JLCPCB part number the quote did
            # not have ("new_line": true) brings one more feeder-loading fee per order
            parts_change = 0.0
            extended = c["extended_part_sides"] + len({p["jlcpcb"] for _, p in added if p.get("new_line")})
        alt["boards"][b] = dict(
            alt=alt, key=b, name=j["title"], per_boat=j["per_boat"], quote=q,
            per_board_fees=sum(q["per_board_fees"].values()),
            hand_fitted=c.get("hand_fitted", {}).get("price", 0.0),
            parts=parts + parts_change,
            joints=c["smd_joints_at_quote"], count=c["parts_count_at_quote"],
            extended=extended,
            added=[ref for ref, _ in added], added_price=sum(p["price"] for _, p in added),
            added_joints=sum(p["joints"] for _, p in added))
    alt["option_boards"] = {o: [(k, n or alt["boards"][k]["per_boat"], label) for k, n, label in spec]
                            for o, spec in option_spec(d).items()}
    return alt


def lines_after_quote(folder, q, c, added, changed):
    """Part-number lines of a board after the quote, from the quote's per-line file (quote.lines).
    changed: {ref: {"jlcpcb": new part number, "price": new price per part}} for quoted parts moved to
    another part number after the quote; each loses its share of its quoted line's cost (line cost /
    refs / quoted boards) and gains the new price. Parts added after the quote join their part
    number's line. Returns (parts cost change per board, feeder-loading lines): a line left with no
    part drops one fee, a part number the board did not have adds one."""
    data = json.loads((folder / q["lines"]).read_text(encoding="utf-8"))
    gone = set(c.get("remove", []))
    lines = {n: {r for r in line["refs"] if r not in gone} for n, line in data["lines"].items()}
    change = 0.0
    for ref, p in changed.items():
        old = next((n for n, line in data["lines"].items() if ref in line["refs"]), None)
        if old is None:
            raise SystemExit(f"{folder.name}: changed_after_quote part {ref} is not in the quote")
        if ref in gone:
            continue
        line = data["lines"][old]
        change += p["price"] - line["cost"] / len(line["refs"]) / q["boards"]
        lines[old].discard(ref)
        lines.setdefault(p["jlcpcb"], set()).add(ref)
    for ref, p in added:
        lines.setdefault(p["jlcpcb"], set()).add(ref)
    return change, sum(1 for refs in lines.values() if refs)


ALTS = []   # the design being priced, set by use()
REFS = CONFIG.get("references", {})


def use(name):
    """Price this design from here on."""
    ALTS[:] = [load_alternative(name)]


def options():
    """One lettered option per selected alternative and option: (letter, alternative, 'combined' or 'split')."""
    out = []
    for alt in ALTS:
        for opt in alt["options"]:
            out.append((chr(ord("A") + len(out)), alt, opt))
    return out


def option_name(alt, opt):
    """'Combined' and 'Split' (or a design's own option name) while one alternative is selected; with
    more, the alternative's label comes first."""
    name = opt.capitalize() if opt in OPTION_BOARDS else opt
    return name if len(ALTS) == 1 else f"{alt['label']}, {name}"


def board_name(b):
    return b["name"] if len(ALTS) == 1 else f"{b['alt']['label']}, {b['name'].lower()}"


def pcb(n):
    """Bare boards for n assembled boards: rounded up to a batch of 5, linear between the known prices."""
    n = 5 * math.ceil(n / 5)
    if n in PCB_PRICE:
        return PCB_PRICE[n]
    lo = max(k for k in PCB_PRICE if k < n)
    hi = min(k for k in PCB_PRICE if k > n)
    return PCB_PRICE[lo] + (n - lo) / (hi - lo) * (PCB_PRICE[hi] - PCB_PRICE[lo])


def board_pcb(b, n):
    """Bare boards for n of this board: pcb(n), scaled to the quote's own bare-board price if it has one."""
    q = b["quote"]
    return pcb(n) * (q["pcb"] / pcb(q["boards"]) if "pcb" in q else 1.0)


def at(b, n):
    """The board as priced in an order of n: above the quote's "up_to" boards its "above" block replaces
    the fees, joint price and bare-board price. Below it, or without one, the board unchanged."""
    q = b["quote"]
    if "up_to" not in q or n <= q["up_to"]:
        return b
    a = q["above"]
    return dict(b, quote=a, per_board_fees=sum(a["per_board_fees"].values()), extended=a["extended"])


def parts(b):
    return b["parts"] + b["added_price"]


def assembly(b):
    q = b["quote"]
    return (b["joints"] + b["added_joints"]) * q["smt"] / q["boards"] / q["smt_joints"] + b["per_board_fees"] / q["boards"]


def per_board(b):
    """Parts and per-board assembly, without the bare board and the fixed fees."""
    return parts(b) + assembly(b)


def fixed(b):
    q = b["quote"]
    return q["setup"] + q["stencil"] + q["fixture"] + q["extended_fee"] * b["extended"]


def battery_price(alt, n):
    """Price of one battery when n are bought together: design.json battery "price", or the price of the
    largest quantity reached in "price_breaks" ({minimum quantity: price each}) if the seller has them."""
    bat = alt["battery"]
    reached = [int(q) for q in bat.get("price_breaks", {}) if int(q) <= n]
    return bat["price_breaks"][str(max(reached))] if reached else bat["price"]


def design(b, n, batteries=None):
    """One board design, n boards. Returns its JLCPCB price and the costs that follow that price.
    batteries: how many the whole order buys (one per board), which sets their price; default n."""
    b = at(b, n)
    stencil = b["quote"]["stencil"]
    jlc = board_pcb(b, n) + n * per_board(b) + fixed(b)
    batt = n * battery_price(b["alt"], batteries or n)
    hand = n * b["hand_fitted"]   # bought in the US: sales tax, no duty
    t_batt = b["alt"]["battery"].get("tariff", TARIFF_BATTERY)   # 0 for a battery bought in the US
    tariff = (jlc - stencil) * TARIFF_BOARDS + stencil * TARIFF_STENCIL + batt * t_batt
    tax = SALES_TAX * (jlc + batt * (1 + t_batt) + hand)
    return dict(n=n, jlc=jlc, factory=jlc + batt + hand, tariff=tariff, tax=tax)


def order(designs):
    """designs: [(board, n), ...] of one alternative, shipped together.
    Shared costs are shipping, brokerage and the tax on shipping."""
    bat = designs[0][0]["alt"]["battery"]
    boards = sum(n for _, n in designs)
    ds = [design(b, n, boards) for b, n in designs]
    shipping = JLC_SHIP_BASE + JLC_SHIP_PER_BOARD * boards + bat["shipping_base"] + bat["shipping_each"] * boards
    factory = sum(d["factory"] for d in ds)
    tariffs = sum(d["tariff"] for d in ds)
    tax = sum(d["tax"] for d in ds) + SALES_TAX * shipping
    shared = shipping * (1 + SALES_TAX) + BROKERAGE
    # each design's delivered cost: its own costs plus a share of the shared costs in proportion to its factory price
    each = [d["factory"] + d["tariff"] + d["tax"] + shared * d["factory"] / factory for d in ds]
    return dict(boards=boards, factory=factory, shipping=shipping, tariffs=tariffs, tax=tax,
                total=factory + shipping + BROKERAGE + tariffs + tax, per_board=[e / d["n"] for e, d in zip(each, ds)])


def option_order(alt, opt, boats):
    return order([(alt["boards"][k], n * boats) for k, n, _ in alt["option_boards"][opt]])


def reference(name, boats):
    r = REFS[name]
    return (r["price_per_pair"] * boats + r["shipping_per_order"]) * (1 + SALES_TAX) / boats


def under_35_factory(b):
    """Smallest order that brings the factory price with battery under $35 per board."""
    for n in range(1, 200):
        b = at(b, n)
        total = board_pcb(b, n) + n * (per_board(b) + battery_price(b["alt"], n) + b["hand_fitted"]) + fixed(b)
        if total / n < 35:
            return n, total / n, total, 5 * math.ceil(n / 5)


def first(test, start=1, stop=400):
    return next(n for n in range(start, stop) if test(n))


d0 = lambda v: f"${v:,.0f}"
d2 = lambda v: f"${v:,.2f}"


def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "| " + " | ".join("---" for _ in head) + " |"] + rows)


def blocks():
    """The generated blocks of section.md by name, and the chart's series names and rows."""
    opts = options()
    out = {}

    # cost per board without setup fees: one column per board of each selected option
    cols = [(f"{letter}: {board_name(alt['boards'][k])}" + (f" ({label})" if label != k else ""), alt["boards"][k])
            for letter, alt, opt in opts for k, _, label in alt["option_boards"][opt]]
    out["per_board"] = table(["Boards per order"] + [c for c, _ in cols],
                             [f"| {n} | " + " | ".join(d2(board_pcb(at(b, n), n) / n + per_board(at(b, n))) for _, b in cols) + " |"
                              for n in PER_BOARD_SIZES])

    # cost breakdown per order for each option, then all options side by side
    orders = {(letter, boats): option_order(alt, opt, boats) for letter, alt, opt in opts for boats in BOATS}
    parts_ = []
    for letter, alt, opt in opts:
        what = (f"{opt} board" + ("s" if opt == "split" else "")) if opt in OPTION_BOARDS else opt
        what = what if len(ALTS) == 1 else f"{alt['label']}, {what}"
        rows = []
        for boats in BOATS:
            o = orders[letter, boats]
            rows.append(f"| {boats} | {o['boards']} | {d0(o['factory'])} | {d0(o['shipping'])} | {d0(BROKERAGE)} | "
                        f"{d0(o['tariffs'])} | {d0(o['tax'])} | **{d0(o['total'])}** |")
        parts_.append(f"**Option {letter} ({what}): cost breakdown per order**\n\n" + table(
            ["Boats", "Boards", "Factory price", "Shipping", "Brokerage", "Tariffs", "Sales tax", "**Total**"], rows))
    head = ["Boats"]
    for letter, alt, opt in opts:
        if len(alt["option_boards"][opt]) == 1:
            head += [f"{letter}: per board", f"{letter}: order total"]
        else:
            head += [f"{letter}: {label} board" for _, _, label in alt["option_boards"][opt]] + [f"{letter}: order total"]
    if len(opts) > 1:
        head.append("Lower-cost option" if len(opts) == 2 else "Lowest-cost option")
    rows = []
    for boats in BOATS:
        cells = [str(boats)]
        for letter, alt, opt in opts:
            o = orders[letter, boats]
            cells += [d2(v) for v in o["per_board"]] + [d0(o["total"])]
        if len(opts) > 1:
            ranked = sorted(opts, key=lambda x: round(orders[x[0], boats]["total"]))
            gap = round(orders[ranked[1][0], boats]["total"]) - round(orders[ranked[0][0], boats]["total"])
            cells.append(f"{ranked[0][0]}, by ${gap:,}")
        rows.append("| " + " | ".join(cells) + " |")
    caption = {1: f"Option {opts[0][0]}, delivered", 2: "Both options, delivered"}.get(len(opts), "All options, delivered")
    parts_.append(f"**{caption}**\n\n" + table(head, rows))
    out["breakdown"] = "\n\n".join(parts_)

    # delivered cost per boat, with the references; the lowest in each row is bold
    names = [f"{letter}: {option_name(alt, opt)}" for letter, alt, opt in opts] + list(REFS)
    chart, rows = [], []
    for boats in BOATS:
        vals = [round(orders[letter, boats]["total"] / boats, 2) for letter, _, _ in opts]
        vals += [round(reference(r, boats), 2) for r in REFS]
        chart.append({"boats": boats, **dict(zip(names, vals))})
        rows.append(f"| {boats} | " + " | ".join(f"**{d2(v)}**" if v == min(vals) else d2(v) for v in vals) + " |")
    out["per_boat"] = table(["Boats"] + names, rows)
    return out, names, chart


def text_figures(alt):
    """Sentences and cells of the report that quote model figures, as they should read."""
    A, N, S = (alt["boards"][k] for k in ("combined", "nav", "stern"))
    count = lambda b: b["count"] + len(b["added"])
    joints = lambda b: b["joints"] + b["added_joints"]
    option_a = lambda boats: option_order(alt, "combined", boats)
    option_b = lambda boats: option_order(alt, "split", boats)
    per_boat = lambda boats: (option_a(boats)["total"] / boats, option_b(boats)["total"] / boats, reference("RowKraft", boats))
    pb = {n: per_boat(n) for n in (10, 14, 15, 16, 20, 50, 100)}
    fa, fn, fs = under_35_factory(A), under_35_factory(N), under_35_factory(S)
    a35 = first(lambda n: n % 2 == 0 and order([(A, n)])["per_board"][0] < 35)   # two boards per boat
    n35 = first(lambda n: option_b(n)["per_board"][0] < 35)
    s35 = first(lambda n: option_b(n)["per_board"][1] < 35)
    b_beats_a = first(lambda n: per_boat(n)[1] < per_boat(n)[0])
    b_beats_rk = first(lambda n: per_boat(n)[1] < per_boat(n)[2])
    a_beats_rk = first(lambda n: per_boat(n)[0] < per_boat(n)[2])
    a10, b10, a50, b50 = option_a(10), option_b(10), option_a(50), option_b(50)
    return [
        f"The combined board has {count(A)} parts, the nav board {count(N)} and the stern board {count(S)}.",
        f"{d2(pb[10][0])} vs {d2(pb[10][1])} per boat at 10 boats",
        f"From about {b_beats_a} boats up, Option B costs less: {d2(pb[20][1])} vs {d2(pb[20][0])} per boat at 20 boats, and {d2(pb[50][1])} vs {d2(pb[50][0])} at 50.",
        f"{d2(pb[20][2] - pb[20][1])} per boat less than RowKraft at 20 boats and {d2(pb[100][2] - pb[100][1])} less at 100",
        f"It is clearly cheaper from about 16 boats, by {d2(pb[16][2] - pb[16][0])} per boat.",
        f"{fa[0]} boards at {d2(fa[1])} each, {d2(fa[2])} total (batch of {fa[3]})",
        f"{fn[0]} boards at {d2(fn[1])} each, {d2(fn[2])} total (batch of {fn[3]})",
        f"{fs[0]} boards at {d2(fs[1])} each, {d2(fs[2])} total (batch of {fs[3]})",
        f"| about {a35} boards ({a35 // 2} boats) | {n35} boards | {s35} boards |",
        f"the stern board gets under $35 at {s35} boards and the nav board at {n35}",
        f"For 10 boats, Option A costs {d0(a10['total'])} delivered and Option B {d0(b10['total'])}. At 50 boats it is {d0(a50['total'])} against {d0(b50['total'])}.",
        f"**Below about {b_beats_a} boats,** Option A is cheaper than Option B",
        f"**From about {max(b_beats_a, b_beats_rk)} boats,** Option B is the cheapest of the three, and the gap widens to {d2(pb[100][2] - pb[100][1])} per boat under RowKraft and {d2(pb[100][0] - pb[100][1])} under Option A at 100 boats.",
        f"**From about {a_beats_rk} boats,** Option A also beats RowKraft, but only by {d2(pb[14][2] - pb[14][0])} per boat at 14.",
        f"by {d2(pb[20][2] - pb[20][0])} per boat at 20, {d2(pb[50][2] - pb[50][0])} at 50 and {d2(pb[100][2] - pb[100][0])} at 100.",
        f"at 10 boats it is {d2(pb[10][0] - pb[10][2])} per boat less than Option A and {d2(pb[10][1] - pb[10][2])} less than Option B.",
        f"saving {d2(pb[15][2] - pb[15][1])} per boat at 15, {d2(pb[20][2] - pb[20][1])} at 20, {d2(pb[50][2] - pb[50][1])} at 50 and {d2(pb[100][2] - pb[100][1])} at 100.",
        f"by {d2(pb[20][2] - pb[20][0])} per boat at 20 and {d2(pb[100][2] - pb[100][0])} at 100.",
        f"| Assembly per board | ~{d2(assembly(A))} | ~{d2((assembly(N) + assembly(S)) / 2)} |",
        f"| **Total for 10 boats** | **~{d0(a10['total'])}** | **~{d0(b10['total'])}** |",
        f"{d2(parts(A))}, {d2(parts(N))} and {d2(parts(S))}",
        f"| A: Combined | 2 | {count(A)} | {A['extended']} | {joints(A)} + 10 |",
        f"| B: Nav (red, green) | 1 | {count(N)} | {N['extended']} | {joints(N)} + 10 |",
        f"| B: Stern (white) | 1 | {count(S)} | {S['extended']} | {joints(S)} + 10 |",
    ]


BLOCK = re.compile(r"(<!-- model: (\w+) -->\n)(.*?)(\n<!-- end model -->)", re.S)


def fill(text, new, where="section.md"):
    """Replace what is between each pair of model markers in the report."""
    seen = []

    def sub(m):
        seen.append(m.group(2))
        if m.group(2) not in new:
            raise SystemExit(f"{where}: no generated block is called '{m.group(2)}'")
        return m.group(1) + new[m.group(2)] + m.group(4)

    out = BLOCK.sub(sub, text)
    if sorted(seen) != sorted(new):
        raise SystemExit(f"{where}: expected one '<!-- model: NAME -->' block for each of {sorted(new)}, found {sorted(seen)}")
    return out


def chart_series(old, names):
    """Keep the look of the series that stay; new options get the next free colour, references a dashed line."""
    by_name = {s["name"]: s for s in old}
    used = {s["color"] for s in old if s["name"] in names}
    free = (c for c in PALETTE if c not in used)
    return [by_name.get(n) or {"name": n, "color": "#1aa36f" if n in REFS else next(free), "dashed": n in REFS,
                               "label_start": n not in REFS} for n in names]


def summary():
    """Delivered cost per boat for each option of the design in use, and for the references."""
    out = {"options": [], "references": {}}
    for letter, alt, opt in options():
        out["options"].append({"letter": letter, "option": opt, "per_boat": {
            str(n): round(option_order(alt, opt, n)["total"] / n, 2) for n in BOATS}})
    for r in REFS:
        out["references"][r] = {str(n): round(reference(r, n), 2) for n in BOATS}
    return out


def chart_crossovers(alt, old_markers):
    """The chart's title and crossover markers from the model (first()), for the combined and split
    options against RowKraft. Each marker keeps the label height of the old marker in its place."""
    per_boat = lambda n: (option_order(alt, "combined", n)["total"] / n, option_order(alt, "split", n)["total"] / n,
                          reference("RowKraft", n))
    a_rk = first(lambda n: per_boat(n)[0] < per_boat(n)[2])
    b_rk = first(lambda n: per_boat(n)[1] < per_boat(n)[2])
    b_a = first(lambda n: per_boat(n)[1] < per_boat(n)[0])
    b_cheapest = max(b_rk, b_a)
    if a_rk < b_rk:
        title = f"Option A beats RowKraft from about {a_rk} boats; Option B is cheapest from about {b_cheapest}"
    else:
        title = f"RowKraft is cheapest below about {min(a_rk, b_rk)} boats, Option B from about {b_cheapest}"
    groups = {}
    for n, what in ((a_rk, "A"), (b_rk, "B"), (b_a, "B>A")):
        groups.setdefault(n, set()).add(what)
    labels = []
    for n in sorted(groups):
        g, said = groups[n], []
        if {"A", "B"} <= g:
            said.append("A and B both beat RowKraft")
        elif g & {"A", "B"}:
            said.append(f"{'A' if 'A' in g else 'B'} beats RowKraft")
        if "B>A" in g:
            said.append("B beats A")
        labels.append((n, ", and ".join(said) + f" from ≈ {n} boats"))
    old_y = [m.get("label_y") for m in old_markers or []]
    markers = [{"x": n, "label_y": old_y[i] if i < len(old_y) else 98 - 7 * i, "label": label}
               for i, (n, label) in enumerate(labels)]
    return title, markers


def update(name, write=True, quiet=False):
    """Check (and with write, rewrite) the generated tables and chart of one design.
    Returns the list of sentences that no longer match the model (empty when all match)."""
    say = (lambda *a: None) if quiet else print
    use(name)
    report, chart_path = report_file(name), chart_file(name)
    say(f"{name}: " + "; ".join(f"{letter} = {alt['title']}, {opt}" for letter, alt, opt in options())
        + ("; compared with " + ", ".join(REFS) if REFS else ""))
    new_blocks, names, chart = blocks()
    raw = report.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    new = fill(text, new_blocks, str(report.relative_to(HERE.parent)))
    if not quiet:
        for block in new_blocks.values():
            print(block + "\n")
    for alt in ALTS:
        for b in alt["boards"].values():
            q = b["quote"]
            if not b["added"]:
                continue
            say(f"Added after the quote, {board_name(b)}: {', '.join(b['added'])}: ${b['added_price']:.3f} parts and "
                f"{b['added_joints']} joints, ${b['added_price'] + b['added_joints'] * q['smt'] / q['boards'] / q['smt_joints']:.4f} per board")
    has_chart = chart_path.exists()
    chart_raw = chart_path.read_bytes().decode("utf-8") if has_chart else '{"series": [], "rows": []}'
    c = json.loads(chart_raw)
    series = chart_series(c["series"], names) if has_chart else c["series"]
    chart = chart if has_chart else c["rows"]
    title, markers = c.get("title"), c.get("markers")
    if has_chart and len(ALTS) == 1 and ALTS[0]["options"] == ["combined", "split"] and "RowKraft" in REFS:
        title, markers = chart_crossovers(ALTS[0], c.get("markers"))
    stale = (new != text or c["rows"] != chart or c["series"] != series
             or c.get("title") != title or c.get("markers") != markers)
    what = "tables and chart" if has_chart else "tables (no chart)"
    if write and stale:
        report.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
        if not has_chart:
            print(f"{name}: {what} rewritten in {report.relative_to(HERE.parent)}.")
            return []
        c["series"], c["rows"] = series, chart
        if title is not None:
            c["title"] = title
        if markers is not None:
            c["markers"] = markers
        out = json.dumps(c, indent=2, ensure_ascii=False) + ("\n" if chart_raw.endswith("\n") else "")
        chart_path.write_bytes((out.replace("\n", "\r\n") if "\r\n" in chart_raw else out).encode("utf-8"))
        print(f"{name}: tables and chart rewritten.")
    else:
        say(f"{name}: {what} " + ("differ from the model; run with --write." if stale else "match the model."))
    if ALTS[0]["options"] != ["combined", "split"] or "RowKraft" not in REFS or not ALTS[0]["check_text"]:
        say("Text figures not checked: the sentences are written for the combined and split options and\n"
            "RowKraft, as in the preliminary design (design.json \"cost_text_checked\": false turns the check\n"
            "off for a design whose prose differs). Edit the sentences by hand.")
        return []
    missing = [f for f in text_figures(ALTS[0]) if f not in new]
    if missing:
        print(f"\nText in {report.relative_to(HERE.parent)} that does not match the model. It should contain:")
        for f in missing:
            print("  " + f)
    else:
        say(f"{name}: text figures match the model.")
    return missing


def main(args=None, rec=None):
    if args is None:
        args = _parse_args()
    write = args.write
    names = args.design or DESIGN_NAMES
    if rec is not None:
        rec.work["designs"] = list(names)
        rec.work["write"] = write
    bad = False
    for name in names:
        missing = cost_status(name)
        if missing:
            print(f"{name}: no cost data yet; missing " + "; ".join(missing) + "\n")
            continue
        bad |= bool(update(name, write))
        print()
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS, rec)
