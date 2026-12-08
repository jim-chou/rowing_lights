"""Landed-cost model behind report/cost_report.md.

Usage:  python report/cost_model.py            print the tables and check the report's text
        python report/cost_model.py --write    also rewrite the tables in cost_report.md and
                                               the rows in chart_landed_cost.json

The base is JLCPCB's online quote of 2026-12-08 for 10 combined boards (fab/jlcpcb/quote.md).
Parts added to the board after that quote are listed in ADDED and priced from JLCPCB's catalogue.
The sentences in the report that quote figures are not rewritten: the script lists each one it
expects and says which are missing, so they can be edited by hand. Then run report/build.py.
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE / "cost_report.md"
CHART = HERE / "chart_landed_cost.json"

# ---- JLCPCB quote, 10 combined boards (85 parts, 236 SMD joints) ----
QUOTE_BOARDS = 10
QUOTE_PARTS = 114.79                       # components, with JLCPCB's spares
QUOTE_SMT, QUOTE_JOINTS = 5.04, 236        # machine placement
QUOTE_PER_BOARD_FEES = 3.61 + 0.33 + 0.52 + 0.60   # hand-soldering J2, manual assembly, packaging, USB-C fee
SETUP, STENCIL, FIXTURE, EXTENDED_FEE = 51.50, 16.54, 16.54, 3.10

# ---- parts added after the quote: (reference, JLCPCB part, catalogue price, SMD joints, boards it is on) ----
# D32 and D33 are the 7th and 8th red LEDs (design review S2). The same change made R2 and R4 10 ohm (C17415):
# R2 drops $0.001 and R4 gains $0.001, both Basic, so the quote's parts price stands for them.
ADDED = [("R25", "C17713", 0.004, 2, "ANS"), ("R26", "C17713", 0.004, 2, "ANS"), ("C23", "C49678", 0.014, 2, "ANS"),
         ("D32", "C2827311", 0.020, 2, "AN"), ("D33", "C2827311", 0.020, 2, "AN")]


def added(key):
    """(parts added after the quote, their price, their SMD joints) on board `key`."""
    a = [x for x in ADDED if key in x[4]]
    return len(a), sum(x[2] for x in a), sum(x[3] for x in a)

# ---- boards: parts price per board from the quote lines, SMD joints and Extended part-sides at the quote ----
BOARDS = {
    "A": dict(key="A", name="Combined", parts=QUOTE_PARTS / QUOTE_BOARDS, joints=236, extended=16, count=85),
    "N": dict(key="N", name="Nav", parts=7.86, joints=165, extended=11, count=63),
    "S": dict(key="S", name="Stern", parts=5.36, joints=146, extended=11, count=51),
}

# ---- other assumptions (see "Assumptions and caveats" in the report) ----
PCB_PRICE = {5: 8, 10: 10, 20: 16, 50: 30, 100: 50, 200: 80}   # bare boards, per batch
BATTERY, BATTERY_SHIP, BATTERY_SHIP_BASE = 5.50, 0.40, 15.00
TARIFF_BOARDS, TARIFF_BATTERY, TARIFF_STENCIL = 0.375, 0.35, 0.90
JLC_SHIP_BASE, JLC_SHIP_PER_BOARD, BROKERAGE = 30.0, 1.0, 40.0
SALES_TAX = 0.0825
ROWKRAFT_PAIR, ROWKRAFT_SHIP = 70.0, 10.0
BOATS = (5, 10, 15, 20, 25, 30, 50, 100)
PER_BOARD_SIZES = (5, 10, 20, 50, 100)


def pcb(n):
    """Bare boards for n assembled boards: rounded up to a batch of 5, linear between the known prices."""
    n = 5 * math.ceil(n / 5)
    if n in PCB_PRICE:
        return PCB_PRICE[n]
    lo = max(k for k in PCB_PRICE if k < n)
    hi = min(k for k in PCB_PRICE if k > n)
    return PCB_PRICE[lo] + (n - lo) / (hi - lo) * (PCB_PRICE[hi] - PCB_PRICE[lo])


def parts(b):
    return b["parts"] + added(b["key"])[1]


def assembly(b):
    return (b["joints"] + added(b["key"])[2]) * QUOTE_SMT / QUOTE_BOARDS / QUOTE_JOINTS + QUOTE_PER_BOARD_FEES / QUOTE_BOARDS


def per_board(b):
    """Parts and per-board assembly, without the bare board and the fixed fees."""
    return parts(b) + assembly(b)


def fixed(b):
    return SETUP + STENCIL + FIXTURE + EXTENDED_FEE * b["extended"]


def design(b, n):
    """One board design, n boards. Returns its JLCPCB price and the costs that follow that price."""
    jlc = pcb(n) + n * per_board(b) + fixed(b)
    batt = n * BATTERY
    tariff = (jlc - STENCIL) * TARIFF_BOARDS + STENCIL * TARIFF_STENCIL + batt * TARIFF_BATTERY
    tax = SALES_TAX * (jlc + batt * (1 + TARIFF_BATTERY))
    return dict(n=n, jlc=jlc, factory=jlc + batt, tariff=tariff, tax=tax)


def order(designs):
    """designs: [(board, n), ...] shipped together. Shared costs are shipping, brokerage and the tax on shipping."""
    ds = [design(b, n) for b, n in designs]
    boards = sum(d["n"] for d in ds)
    shipping = JLC_SHIP_BASE + JLC_SHIP_PER_BOARD * boards + BATTERY_SHIP_BASE + BATTERY_SHIP * boards
    factory = sum(d["factory"] for d in ds)
    tariffs = sum(d["tariff"] for d in ds)
    tax = sum(d["tax"] for d in ds) + SALES_TAX * shipping
    shared = shipping * (1 + SALES_TAX) + BROKERAGE
    # each design's delivered cost: its own costs plus a share of the shared costs in proportion to its factory price
    each = [d["factory"] + d["tariff"] + d["tax"] + shared * d["factory"] / factory for d in ds]
    return dict(boards=boards, factory=factory, shipping=shipping, tariffs=tariffs, tax=tax,
                total=factory + shipping + BROKERAGE + tariffs + tax, per_board=[e / d["n"] for e, d in zip(each, ds)])


def option_a(boats):
    return order([(BOARDS["A"], 2 * boats)])


def option_b(boats):
    return order([(BOARDS["N"], boats), (BOARDS["S"], boats)])


def rowkraft(boats):
    return (ROWKRAFT_PAIR * boats + ROWKRAFT_SHIP) * (1 + SALES_TAX) / boats


def per_boat(boats):
    return option_a(boats)["total"] / boats, option_b(boats)["total"] / boats, rowkraft(boats)


def under_35_factory(b):
    """Smallest order that brings the factory price with battery under $35 per board."""
    for n in range(1, 200):
        total = pcb(n) + n * (per_board(b) + BATTERY) + fixed(b)
        if total / n < 35:
            return n, total / n, total, 5 * math.ceil(n / 5)


def first(test, start=1, stop=400):
    return next(n for n in range(start, stop) if test(n))


d0 = lambda v: f"${v:,.0f}"
d2 = lambda v: f"${v:,.2f}"


def tables():
    t = {"per_board": [], "a": [], "b": [], "both": [], "boat": []}
    chart = []
    for n in PER_BOARD_SIZES:
        t["per_board"].append(f"| {n} | " + " | ".join(d2(pcb(n) / n + per_board(BOARDS[k])) for k in "ANS") + " |")
    for boats in BOATS:
        a, b = option_a(boats), option_b(boats)
        for key, o in (("a", a), ("b", b)):
            t[key].append(f"| {boats} | {o['boards']} | {d0(o['factory'])} | {d0(o['shipping'])} | {d0(BROKERAGE)} | "
                          f"{d0(o['tariffs'])} | {d0(o['tax'])} | **{d0(o['total'])}** |")
        diff = round(a["total"]) - round(b["total"])
        lower = f"A, by ${-diff:,}" if diff < 0 else f"B, by ${diff:,}"
        t["both"].append(f"| {boats} | {d2(a['per_board'][0])} | {d0(a['total'])} | {d2(b['per_board'][0])} | "
                         f"{d2(b['per_board'][1])} | {d0(b['total'])} | {lower} |")
        row = {"boats": boats, "A: Combined": round(a["total"] / boats, 2), "B: Split": round(b["total"] / boats, 2),
               "RowKraft": round(rowkraft(boats), 2)}
        chart.append(row)
        low = min(row[k] for k in ("A: Combined", "B: Split", "RowKraft"))
        t["boat"].append(f"| {boats} | " + " | ".join(f"**{d2(row[k])}**" if row[k] == low else d2(row[k])
                                                     for k in ("A: Combined", "B: Split", "RowKraft")) + " |")
    return t, chart


# first line of each table's block in cost_report.md
ANCHORS = {
    "per_board": "| Boards per order | A: Combined board | B: Nav board | B: Stern board |",
    "a": "**Option A (combined board): cost breakdown per order**",
    "b": "**Option B (split boards): cost breakdown per order**",
    "both": "**Both options, delivered**",
    "boat": "| Boats | A: Combined | B: Split | RowKraft |",
}


def text_figures():
    """Sentences and cells of the report that quote model figures, as they should read."""
    A, N, S = BOARDS["A"], BOARDS["N"], BOARDS["S"]
    pb = {n: per_boat(n) for n in (10, 15, 16, 18, 20, 50, 100)}
    fa, fn, fs = under_35_factory(A), under_35_factory(N), under_35_factory(S)
    a35 = first(lambda n: n % 2 == 0 and order([(A, n)])["per_board"][0] < 35)   # two boards per boat
    n35 = first(lambda n: option_b(n)["per_board"][0] < 35)
    s35 = first(lambda n: option_b(n)["per_board"][1] < 35)
    b_beats_a = first(lambda n: per_boat(n)[1] < per_boat(n)[0])
    b_beats_rk = first(lambda n: per_boat(n)[1] < per_boat(n)[2])
    a_beats_rk = first(lambda n: per_boat(n)[0] < per_boat(n)[2])
    a10, b10, a50, b50 = option_a(10), option_b(10), option_a(50), option_b(50)
    return [
        f"The combined board has {A['count'] + added('A')[0]} parts, the nav board {N['count'] + added('N')[0]} and the stern board {S['count'] + added('S')[0]}.",
        f"{d2(pb[10][0])} vs {d2(pb[10][1])} per boat at 10 boats",
        f"From about {b_beats_a} boats up, Option B costs less: {d2(pb[20][1])} vs {d2(pb[20][0])} per boat at 20 boats, and {d2(pb[50][1])} vs {d2(pb[50][0])} at 50.",
        f"{d2(pb[20][2] - pb[20][1])} per boat less than RowKraft at 20 boats and {d2(pb[100][2] - pb[100][1])} less at 100",
        f"It is clearly cheaper from about 20 boats, by {d2(pb[20][2] - pb[20][0])} per boat.",
        f"{fa[0]} boards at {d2(fa[1])} each, {d2(fa[2])} total (batch of {fa[3]})",
        f"{fn[0]} boards at {d2(fn[1])} each, {d2(fn[2])} total (batch of {fn[3]})",
        f"{fs[0]} boards at {d2(fs[1])} each, {d2(fs[2])} total (batch of {fs[3]})",
        f"| about {a35} boards ({a35 // 2} boats) | {n35} boards | {s35} boards |",
        f"the stern board gets under $35 at {s35} boards and the nav board at {n35}",
        f"For 10 boats, Option A costs {d0(a10['total'])} delivered and Option B {d0(b10['total'])}. At 50 boats it is {d0(a50['total'])} against {d0(b50['total'])}.",
        f"**Below about {b_beats_a} boats,** Option A is cheaper than Option B",
        f"**From about {b_beats_rk} boats,** Option B is the cheapest of the three, and the gap widens to {d2(pb[100][2] - pb[100][1])} per boat under RowKraft and {d2(pb[100][0] - pb[100][1])} under Option A at 100 boats.",
        f"**From about {a_beats_rk} boats,** Option A also beats RowKraft, but only by {d2(pb[16][2] - pb[16][0])} per boat at 16 and {d2(pb[18][2] - pb[18][0])} at 18.",
        f"by {d2(pb[20][2] - pb[20][0])} per boat at 20, {d2(pb[50][2] - pb[50][0])} at 50 and {d2(pb[100][2] - pb[100][0])} at 100.",
        f"at 10 boats it is {d2(pb[10][0] - pb[10][2])} per boat less than Option A and {d2(pb[10][1] - pb[10][2])} less than Option B.",
        f"saving {d2(pb[15][2] - pb[15][1])} per boat at 15, {d2(pb[20][2] - pb[20][1])} at 20, {d2(pb[50][2] - pb[50][1])} at 50 and {d2(pb[100][2] - pb[100][1])} at 100.",
        f"by {d2(pb[20][2] - pb[20][0])} per boat at 20 and {d2(pb[100][2] - pb[100][0])} at 100.",
        f"| Assembly per board | ~{d2(assembly(A))} | ~{d2((assembly(N) + assembly(S)) / 2)} |",
        f"| **Total for 10 boats** | **~{d0(a10['total'])}** | **~{d0(b10['total'])}** |",
        f"{d2(parts(A))}, {d2(parts(N))} and {d2(parts(S))}",
        f"| A: Combined | 2 | {A['count'] + added('A')[0]} | {A['extended']} | {A['joints'] + added('A')[2]} + 10 |",
        f"| B: Nav (red, green) | 1 | {N['count'] + added('N')[0]} | {N['extended']} | {N['joints'] + added('N')[2]} + 10 |",
        f"| B: Stern (white) | 1 | {S['count'] + added('S')[0]} | {S['extended']} | {S['joints'] + added('S')[2]} + 10 |",
    ]


def replace_rows(text, anchor, rows):
    """Swap the data rows of the first table at or after `anchor`; the first column must stay the same."""
    if text.count(anchor) != 1:
        raise SystemExit(f"cost_report.md: expected one '{anchor}', found {text.count(anchor)}")
    sep = text.index("\n| ---", text.index(anchor))
    start = text.index("\n", sep + 1) + 1
    end = start
    for _ in rows:
        end = text.index("\n", end) + 1
    old = text[start:end].rstrip("\n").split("\n")
    key = lambda line: line.split("|")[1].strip()
    if [key(l) for l in old] != [key(l) for l in rows]:
        raise SystemExit(f"cost_report.md: the table after '{anchor}' no longer has the expected rows")
    return text[:start] + "\n".join(rows) + "\n" + text[end:]


def main():
    write = "--write" in sys.argv[1:]
    t, chart = tables()
    raw = REPORT.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    new = text
    for key, anchor in ANCHORS.items():
        new = replace_rows(new, anchor, t[key])
        print(anchor)
        print("\n".join(t[key]) + "\n")
    for k in "ANS":
        n, price, joints = added(k)
        print(f"Added after the quote, {BOARDS[k]['name']}: {', '.join(a[0] for a in ADDED if k in a[4])}: "
              f"${price:.3f} parts and {joints} joints, ${price + joints * QUOTE_SMT / QUOTE_BOARDS / QUOTE_JOINTS:.4f} per board")
    chart_raw = CHART.read_bytes().decode("utf-8")
    c = json.loads(chart_raw)
    stale = new != text or c["rows"] != chart
    if write and stale:
        REPORT.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
        c["rows"] = chart
        out = json.dumps(c, indent=2, ensure_ascii=False) + ("\n" if chart_raw.endswith("\n") else "")
        CHART.write_bytes((out.replace("\n", "\r\n") if "\r\n" in chart_raw else out).encode("utf-8"))
        print("Tables and chart rows rewritten.")
    else:
        print("Tables and chart rows " + ("differ from the model; run with --write." if stale else "match the model."))
    missing = [f for f in text_figures() if f not in new]
    if missing:
        print("\nText in cost_report.md that does not match the model. It should contain:")
        for f in missing:
            print("  " + f)
        sys.exit(1)
    print("Text figures match the model.")


if __name__ == "__main__":
    main()
