"""Run time and brightness of the updatedSimple light: a protected 18650 feeding resistor-ballasted LEDs.

    python designs/updatedSimple/sim/runtime_model.py              prints the tables and writes results_runtime.json
    python designs/updatedSimple/sim/runtime_model.py --search     also searches E24 resistor values (about 2 minutes)
    python designs/updatedSimple/sim/runtime_model.py --search --variant smt     searches one variant only

The circuit (designs/updatedSimple/bow/kicad/netlist.md): the cell, the PTC fuse F1 and the lever
switch feed VSW. Each colour has two banks, one per column of LEDs, each bank six LEDs in parallel on one
resistor. The green banks (R1, R8) hang on VSW. The red banks (R2, R7) hang on VRED, one diode drop (D27)
below VSW, so the red current falls with the cell voltage about as fast as the green does. On the surface-mount
board each colour's feed also has a mode resistor (R9 red, R10 green) that a jumper shorts for the 4-hour mode; the
model takes it as part of each bank's resistor (bank resistor + 2 x mode resistor, as the feed carries both banks).

It uses the LED and cell curves of designs/RowKraft/sim/runtime_model.py (imported, not copied): generic
fits, red AlInGaP about 2.07 V at 20 mA, green InGaN 0.3 V above the generic curve for the Cree C5SMF-GJE,
and a low-rate NCR18650GA open-circuit curve. Brightness is the sum of the LEDs' on-axis intensities on
one face, as in designs/RowKraft/combined/fab/led_match_fable.md: red in proportion to current from the
middle of the Cree C5SMF-RJE's bins (2.04 cd at 20 mA), green as current to the power 0.8 from the middle
of the C5SMF-GJE's bins (4.7 cd at 20 mA). Read everything as +/-15 %.

The variants are defined in VARIANTS below, plus `smt` and `smt_4h` from smt_variant.json (the surface-mount
board, bow_smt, in its 8-hour and 4-hour modes): `main` is the through-hole board (bow) as drawn, `main_jlcpcb` that
board as JLCPCB can fit it, and `rowkraft_bow` and `rowkraft_original` the RowKraft builds on their 1000 mAh cell,
for comparison.
`bowstern_bow` and `bowstern_stern` are the bow/stern board (bowstern_smt) with its jumper J4 on pins 2-3
and on pins 1-2. It has no mode resistors: every bank has its own resistor. Bow (since the evening of
2026-12-14, UX-17): 6 OSRAM red (C17189008), two banks of three on 6.8 ohm after D27 (an SS54), and 6 OSRAM green
(C17637249), two banks of three on 43 ohm; D20-D25 not fitted (D14-D19 carry the stern's white). Before: 6 TUOZHAN red on 2 x 6.8 ohm after an M7 and 12
TOGIALED green on 2 x 10 ohm. Stern (since 2026-12-15, UX-19): 12 ams OSRAM GW JTLMS1.EM 3000 K
(C17215415), 6 a face, four banks of three on 10 ohm, no diode; before, 24 GW JTLPS1.EM (C5220765). The "red"
columns are the USB face and the "green" ones the battery face (the same LEDs).
All light figures are for 25 C chips; red loses more than green as it warms (README, "Red brighter than green").
A variant that reaches 3.0 V before 8 hours gets one more point, at the hour it stops.
"""
import argparse
import os
import sys

VERSION = "0.13.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--search", action="store_true",
                    help="also search E24 resistor values (about 2 minutes)")
    ap.add_argument("--variant", action="append", default=None,
                    help="search only this variant (repeatable); default every variant but the RowKraft ones")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import importlib.util
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("rk_runtime", HERE.parents[1] / "RowKraft" / "sim" / "runtime_model.py")
_argv, sys.argv = sys.argv, [sys.argv[0]]
rk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rk)
sys.argv = _argv

CAP_MAH = 3350                 # protected NCR18650GA, rated minimum
R_CELL = 0.15                  # cell and its protection board, ohm (assumed, as in the RowKraft 18650 study)
R_FUSE = 0.20                  # PTC fuse F1: 1812L200 (C18198340) on all three boards since 2026-12-14; 0.20 ohm kept as a conservative allowance
R_SWITCH = 0.03                # switch, holder contacts and tracks (assumed)
V_END = 3.0                    # stop: cell under load at 3.0 V
TARGET_H = 8.0


def diode_drop(i, kind):
    """Forward voltage of the red feed's diode at current i (A). Typical datasheet points."""
    if kind is None or i <= 0:
        return 0.0
    if kind == "1N4001":       # 0.75 V at 0.1 A, 0.93 V at 1 A
        return 0.75 + 0.078 * math.log10(max(i, 1e-4) / 0.1)
    if kind == "M7":           # 1N4007 in SMA: the same junction
        return 0.75 + 0.078 * math.log10(max(i, 1e-4) / 0.1)
    if kind == "SS54":         # 5 A Schottky, SMA: about 0.28 V at 0.1 A, 0.33 V at 0.35 A (typical sheets, not measured)
        return 0.28 + 0.10 * math.log10(max(i, 1e-4) / 0.1)
    raise ValueError(kind)


# name: curve, cd at 20 mA (low, middle, high), exponent of light against current, maximum mA
LEDS = {
    "cree_red":   dict(curve=rk.RED, cd20=(1.52, 2.04, 2.56), power=1.0, max_mA=50, part="Cree C5SMF-RJE-CU14QBB2"),
    "cree_green": dict(curve=rk.GJE, cd20=(3.59, 4.7, 5.86), power=0.8, max_mA=35, part="Cree C5SMF-GJE-CW34Q7T2"),
    "togi_green": dict(curve=rk.GRN, cd20=(2.0, 2.5, 3.0), power=0.8, max_mA=20, part="TOGIALED TJ-L5FCMXHTCGSFLC2G-A5"),
    # surface-mount parts of the smt variant: both are wide-angle (120 deg) top-emitting parts already used on the
    # d18650 board. Red: 16-24 lm at 150 mA (datasheet, designs/d18650/design.json), taken as linear in current
    # and spread as a Lambert emitter (cd = lm / pi). Green: 1.0/1.5/2.0 cd at 20 mA (datasheet, same file).
    "smd_red":    dict(curve=rk.RED, cd20=(0.68, 0.85, 1.02), power=1.0, max_mA=150, part="TUOZHAN S2-2835SRTA-150mA (C2827313)"),
    "smd_green":  dict(curve=rk.GRN, cd20=(1.0, 1.5, 2.0), power=0.8, max_mA=30, part="TOGIALED TJ-S3528UG6W9TLC2G-A5 (C440443)"),
    # the smt variant's parts since 2026-12-13 (two modes). Red: OSRAM's forward-voltage graph fitted (1.82 V at 10 mA,
    # 2.0 V at 70 mA, 2.23 V at 200 mA), 21-34.5 lm at 150 mA taken as linear in current and spread as a Lambert emitter;
    # rated 10-200 mA. Green: 12-20 lm at 60 mA turned into intensity the same way, on the generic green curve.
    # the bow/stern board's red since 2026-12-14: TUOZHAN S2-2835SRTA-150mA (C2827313), the smd_red part with its own
    # forward-voltage curve, read off the datasheet's IF-VF graph (2021-01-19 spec): about 1.85 V at 10 mA, 2.0 V at
    # 100-150 mA, 2.05 V at 200 mA (table: 1.8-2.4 V at 150 mA). smd_red's generic curve is 0.4 V higher at 60 mA.
    "tuozhan_red": dict(curve=(1.729, 0.0515, 0.24), cd20=(0.68, 0.85, 1.02), power=1.0, max_mA=150,
                        part="TUOZHAN S2-2835SRTA-150mA (C2827313)"),
    "osram_red":  dict(curve=(1.6865, 0.0515, 1.3601), cd20=(0.89, 1.18, 1.46), power=1.0, max_mA=200,
                       part="OSRAM GR JTLPS1.23-G7H4-45-1-150-R33 (C17189008)"),
    # the 2835 green since 2026-12-14 (UR-7): its datasheet gives only 2.8-3.6 V at 60 mA (no typical, no graph), and the
    # generic green curve gave 3.89 V there. Anchored at 3.2 V at 60 mA (the middle) with the generic curve's slope per
    # ln(mA) and 6 ohm in series (2.86 V at 20 mA); the low batch is the datasheet minimum, 2.8 V (-0.40 V). Not measured.
    "togi_green_2835": dict(curve=(2.4715, 0.090, 6.0), cd20=(1.53, 2.04, 2.55), power=0.85, max_mA=60, low_dvf=-0.40,
                            part="TOGIALED TJ-S2835UG2W8TLC2G-A5 (C440448)"),
    # ams OSRAM GT JTLPS1.13 (datasheet 1.3, 2020-09-02): forward-voltage graph fitted (2.30 V at 10 mA, 2.60 V at 65 mA,
    # 2.92 V at 150 mA; table 2.7/3.0/3.1 V at 150 mA), relative-flux graph as points (drawn dashed under about 35 mA), 64-96 lm
    # at 150 mA spread as a Lambert emitter, the middle of the groups taken (the sheet's "typical" is 67.7 lm).
    # Rated 10-200 mA: "don't use below 10 mA".
    "osram_green_2835": dict(curve=(2.129, 0.06, 3.3), cd150=(20.4, 25.5, 30.6), max_mA=200, low_dvf=-0.22,
                             rel_flux=((0, 0), (10, 0.10), (35, 0.35), (60, 0.53), (80, 0.64), (115, 0.83), (150, 1.0), (200, 1.24)),
                             part="ams OSRAM GT JTLPS1.13-KKLN-25-1-150-R33 (C17637249)"),
    # ams OSRAM GW JTLPS1.EM (datasheet 1.8, 2021-08-27): relative-flux graph as points since 0.11.0 (AG-176; before, an
    # exponent of 0.85, which gave 16 % too much light at 20 mA); 64-88 lm at 150 mA as a Lambert emitter, the middle taken.
    # Rated 10-250 mA (AG-177; 150 mA is the test current). Forward voltage 2.70/3.05/3.30 V at 150 mA.
    "osram_white_3000": dict(curve=(2.449, 0.09, 1.0), cd150=(20.4, 24.2, 28.0), max_mA=250, low_dvf=-0.35,
                             rel_flux=((0, 0), (10, 0.08), (50, 0.375), (100, 0.70), (150, 1.0), (200, 1.28), (250, 1.54)),
                             part="ams OSRAM GW JTLPS1.EM-KKLL-XX57-1, 3000 K (C5220765)"),
    # Candidates for the white, studied 2026-12-14 (UX-18), not on the board. Lumileds LUXEON 2835 HE, 4000 K, 70 CRI:
    # 37.0 lm min, 39.8 lm typ at 65 mA, 2.54/2.71/2.78 V at 65 mA; voltage graph (fig. 4c) and relative-flux table (fig. 3)
    # of DS216, edition 2018-10-19, fitted; below 48 mA the voltage is extrapolated. Rated 240 mA. "cd150" here is at 65 mA.
    "lumileds_he_4000": dict(curve=(2.503, 0.0313, 1.169), cd150=(11.78, 12.67, 12.67), max_mA=240, low_dvf=-0.17,
                             rel_flux=((0, 0), (30, 0.47), (65, 1.0), (100, 1.52), (120, 1.81), (240, 3.46)),
                             part="Lumileds L128-4070HA35000H1 (not at JLCPCB)"),
    # the successor of the JTLPS1, the board's white until 2026-12-15: 68-80 lm and 2.96 V typ at 150 mA (maker's page, Mouser); its graphs were not
    # read, so it has the JTLPS1's curve moved down 0.09 V and the JTLPS1's relative flux (guessed)
    "osram_white_jtlps3": dict(curve=(2.359, 0.09, 1.0), cd150=(21.6, 23.55, 25.5), max_mA=250, low_dvf=-0.35,
                               rel_flux=((0, 0), (10, 0.08), (50, 0.375), (100, 0.70), (150, 1.0), (200, 1.28), (250, 1.54)),
                               part="ams OSRAM GW JTLPS3.EM-KLKN-XX37-1, 3000 K (not at JLCPCB)"),
    # the bow/stern board's white since 2026-12-15 (UX-19), in both parts lists, sold by JLCPCB and DigiKey. GW JTLMS1.EM datasheet 1.11,
    # 2023-03-21: 25.5-33 lm at 60 mA as a Lambert emitter, the middle taken; 2.80/2.95/3.30 V at 60 mA; voltage graph (2.64 V at
    # 10 mA, 2.79 V at 30 mA, 3.15 V at 100 mA) and relative-flux graph read by eye. Rated 10-150 mA. "cd150" here is at 60 mA.
    "osram_white_jtlms1": dict(curve=(2.4121, 0.0803, 3.5315), cd150=(8.12, 9.31, 10.50), max_mA=150, low_dvf=-0.15,
                               rel_flux=((0, 0), (10, 0.19), (30, 0.53), (60, 1.0), (100, 1.55), (150, 2.14)),
                               part="ams OSRAM GW JTLMS1.EM-GVH3-XX57-1-60-R33, 3000 K (C17215415)"),
}

# name: capacity, source resistance, (red LED, LEDs per bank, banks, ohm per bank), (green ...), red-feed diode
VARIANTS = {
    "main": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("cree_red", 6, 2, 8.2), green=("cree_green", 6, 2, 10.0),
                 diode="1N4001", label="updatedSimple, through-hole: 12 red on 2 x 8.2 ohm after D27, 12 green on 2 x 10 ohm"),
    "main_jlcpcb": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("cree_red", 6, 2, 12.0), green=("togi_green", 6, 2, 12.0),
                        diode="1N4001", label="through-hole board as JLCPCB can fit it: TOGIALED straw-hat green (C331033) in place of the Cree"),
    "bowstern_bow": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("osram_red", 3, 2, 6.8), green=("osram_green_2835", 3, 2, 43.0),
                         diode="SS54", label="bow/stern board, J4 on pins 2-3 (bow): 6 OSRAM red on 2 x 6.8 ohm after D27 (SS54), 6 OSRAM 2835 green on 2 x 43 ohm"),
    "bowstern_stern": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("osram_white_jtlms1", 3, 2, 10.0), green=("osram_white_jtlms1", 3, 2, 10.0),
                           diode=None, label="bow/stern board, J4 on pins 1-2 (stern): 12 OSRAM JTLMS1 3000 K white, 6 a face, on 4 x 10 ohm, no diode (UX-19)"),
    "stern_jtlps1_24": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("osram_white_3000", 6, 2, 10.0), green=("osram_white_3000", 6, 2, 10.0),
                            diode=None, label="bow/stern board until 2026-12-15, stern: 24 OSRAM JTLPS1 3000 K white, 12 a face, on 4 x 10 ohm"),
    "stern_jtlms1_24": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("osram_white_jtlms1", 6, 2, 10.0), green=("osram_white_jtlms1", 6, 2, 10.0),
                            diode=None, label="studied for stern (UX-19), not on the board: 24 OSRAM JTLMS1 3000 K white, 12 a face, on 4 x 10 ohm"),
    "stern_lumileds_8": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("lumileds_he_4000", 2, 2, 10.0), green=("lumileds_he_4000", 2, 2, 10.0),
                             diode=None, label="studied for stern (UX-18), not on the board: 8 Lumileds 4000 K white, 4 a face, on 4 x 10 ohm"),
    "stern_jtlps3_8": dict(cap=CAP_MAH, r=R_CELL + R_FUSE + R_SWITCH, red=("osram_white_jtlps3", 2, 2, 9.1), green=("osram_white_jtlps3", 2, 2, 9.1),
                           diode=None, label="studied for stern (UX-18), not on the board: 8 OSRAM JTLPS3 3000 K white, 4 a face, on 4 x 9.1 ohm"),
    "rowkraft_bow": dict(cap=1000, r=0.2, red=("cree_red", 6, 1, 33.0), green=("cree_green", 6, 1, 47.0), diode=None,
                         label="RowKraft bow build: 6 red on 33 ohm, 6 green on 47 ohm, 1000 mAh"),
    "rowkraft_original": dict(cap=1000, r=0.2, red=("cree_red", 6, 1, 15.0), green=("togi_green", 6, 1, 27.0), diode=None,
                              label="RowKraft as photographed (15 and 27 ohm; today's LED curves stand in for the originals)"),
}
SMT = HERE / "smt_variant.json"            # written when the smt variant is defined
if SMT.exists():
    VARIANTS.update(json.loads(SMT.read_text(encoding="utf-8")))


def cd(led, i, which=1):
    d = LEDS[led]
    if "rel_flux" in d:
        ma = i * 1e3
        for (a, x), (b, y) in zip(d["rel_flux"], d["rel_flux"][1:]):
            if ma <= b:
                return d["cd150"][which] * (x + (y - x) * (ma - a) / (b - a)) if ma > 0 else 0.0
        return d["cd150"][which] * d["rel_flux"][-1][1]
    return d["cd20"][which] * (i / 0.020) ** d["power"] if i > 0 else 0.0


def operating_point(v_open, var, dvf_red=0.0, dvf_green=0.0):
    """Cell terminal voltage and the current of one red and one green LED for open-circuit voltage v_open."""
    (lr, nr, br, rr), (lg, ng, bg, rg) = var["red"], var["green"]
    cr = LEDS[lr]["curve"]; cg = LEDS[lg]["curve"]
    cr = (cr[0] + dvf_red,) + tuple(cr[1:]); cg = (cg[0] + dvf_green,) + tuple(cg[1:])
    v, ir, ig = v_open, 0.0, 0.0
    for _ in range(60):
        vd = diode_drop(ir * nr * br, var["diode"])
        ir_new = rk.i_led(cr, v - vd, rr * nr)
        ig_new = rk.i_led(cg, v, rg * ng)
        ir = 0.5 * (ir + ir_new); ig = 0.5 * (ig + ig_new)
        v = v_open - (ir * nr * br + ig * ng * bg) * var["r"]
    return v, ir, ig


def run(var, dt=60.0, cap_scale=1.0):
    (lr, nr, br, rr), (lg, ng, bg, rg) = var["red"], var["green"]
    cap = var["cap"] * cap_scale
    q = t = 0.0
    log = []
    while True:
        dod = 100 * q / cap
        v, ir, ig = operating_point(rk.ocv(dod), var)
        if v < V_END or dod >= 100 or t > 60 * 3600:
            break
        log.append(dict(h=t / 3600, v=v, red_mA=ir * 1e3, green_mA=ig * 1e3, cell_mA=(ir * nr * br + ig * ng * bg) * 1e3,
                        red_cd=nr * br * cd(lr, ir), green_cd=ng * bg * cd(lg, ig)))
        q += log[-1]["cell_mA"] * dt / 3600
        t += dt
    return log


def at(log, h):
    return min(log, key=lambda p: abs(p["h"] - h))


def summarise(name, var):
    (lr, nr, br, rr), (lg, ng, bg, rg) = var["red"], var["green"]
    log = run(var)
    hours = log[-1]["h"]
    pts = {str(h): at(log, h) for h in (0, 0.5, 2, 4, 6, 8) if h <= hours + 0.01}
    if hours < TARGET_H - 0.01:
        pts[f"{hours:.1f}"] = log[-1]
    start = log[0]
    v0, ir0, ig0 = start["v"], start["red_mA"] / 1e3, start["green_mA"] / 1e3
    vd0 = diode_drop(ir0 * nr * br, var["diode"])
    p_red_r = (ir0 * nr) ** 2 * rr
    p_grn_r = (ig0 * ng) ** 2 * rg
    # worst single LED on a full cell: a batch 0.25 V (red) or 0.35 V (green) below the typical curve
    _, ir_w, _ = operating_point(rk.ocv(0), var, dvf_red=LEDS[lr].get("low_dvf", -0.25))
    _, _, ig_w = operating_point(rk.ocv(0), var, dvf_green=LEDS[lg].get("low_dvf", -0.35))
    mean = lambda k: sum(p[k] for p in log) / len(log)
    first8 = [p for p in log if p["h"] <= TARGET_H]
    out = dict(
        label=var["label"], hours_to_3V0=round(hours, 1), meets_8h=hours >= TARGET_H,
        start=dict(cell_mA=round(start["cell_mA"]), red_mA_per_led=round(start["red_mA"], 1), green_mA_per_led=round(start["green_mA"], 1),
                   red_cd=round(start["red_cd"], 1), green_cd=round(start["green_cd"], 1)),
        points={h: dict(cell_V=round(p["v"], 2), red_mA_per_led=round(p["red_mA"], 1), green_mA_per_led=round(p["green_mA"], 1),
                        red_cd=round(p["red_cd"], 1), green_cd=round(p["green_cd"], 1),
                        red_over_green=round(p["red_cd"] / p["green_cd"], 2) if p["green_cd"] else None) for h, p in pts.items()},
        mean_first_8h=dict(red_cd=round(sum(p["red_cd"] for p in first8) / len(first8), 1),
                           green_cd=round(sum(p["green_cd"] for p in first8) / len(first8), 1),
                           cell_mA=round(sum(p["cell_mA"] for p in first8) / len(first8))),
        mean_cell_mA=round(mean("cell_mA")),
        full_cell=dict(diode_drop_V=round(vd0, 2), red_resistor_W=round(p_red_r, 2), green_resistor_W=round(p_grn_r, 2),
                       diode_W=round(vd0 * ir0 * nr * br, 2),
                       worst_red_mA=round(ir_w * 1e3, 1), red_max_mA=LEDS[lr]["max_mA"],
                       worst_green_mA=round(ig_w * 1e3, 1), green_max_mA=LEDS[lg]["max_mA"],
                       switch_mA=round(start["cell_mA"])),
        cold_or_aged_cell_hours=round(run(var, cap_scale=0.85)[-1]["h"], 1),
    )
    return out


def show(name, s):
    print(f"\n{name}: {s['label']}")
    st = s["start"]
    print(f"  full cell: {st['cell_mA']} mA from the cell, red {st['red_mA_per_led']} mA and green {st['green_mA_per_led']} mA per LED;"
          f" to 3.0 V in {s['hours_to_3V0']} h ({s['cold_or_aged_cell_hours']} h on 85 % of the capacity)")
    print("  hours   cell V   red mA   green mA   red cd   green cd   red/green")
    for h, p in s["points"].items():
        print(f"  {h:>5}   {p['cell_V']:5.2f}   {p['red_mA_per_led']:6.1f}   {p['green_mA_per_led']:8.1f}   {p['red_cd']:6.1f}   {p['green_cd']:8.1f}   {p['red_over_green']}")
    f = s["full_cell"]
    print(f"  mean over the first 8 h: red {s['mean_first_8h']['red_cd']} cd, green {s['mean_first_8h']['green_cd']} cd, {s['mean_first_8h']['cell_mA']} mA")
    print(f"  full cell: each red resistor {f['red_resistor_W']} W, each green resistor {f['green_resistor_W']} W, diode {f['diode_W']} W ({f['diode_drop_V']} V);"
          f" worst red LED {f['worst_red_mA']} mA (max {f['red_max_mA']}), worst green LED {f['worst_green_mA']} mA (max {f['green_max_mA']})")


def search(name="main"):
    """E24 values for one variant: at least 8 h, LED limits kept (90 % of each LED's maximum for a low-voltage
    batch), red and green within 1.25x of each other from 0.5 h to 8 h; of those, the brightest dimmer colour
    at 8 h."""
    e24 = [1.0, 1.5, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2, 10, 12, 15, 18, 22]
    found = []
    same = VARIANTS[name]["red"][0] == VARIANTS[name]["green"][0]
    for rr in e24:
        for rg in ([rr] if same else e24):
            var = dict(VARIANTS[name]); var["red"] = tuple(var["red"][:3]) + (rr,); var["green"] = tuple(var["green"][:3]) + (rg,)
            log = run(var, dt=180.0)
            if log[-1]["h"] < TARGET_H:
                continue
            _, ir_w, _ = operating_point(rk.ocv(0), var, dvf_red=LEDS[var["red"][0]].get("low_dvf", -0.25))
            _, _, ig_w = operating_point(rk.ocv(0), var, dvf_green=LEDS[var["green"][0]].get("low_dvf", -0.35))
            if ir_w * 1e3 > 0.9 * LEDS[var["red"][0]]["max_mA"] or ig_w * 1e3 > 0.9 * LEDS[var["green"][0]]["max_mA"]:
                continue
            pts = [at(log, h) for h in (0.5, 2, 4, 6, 8)]
            worst = max(max(p["red_cd"] / p["green_cd"], p["green_cd"] / p["red_cd"]) for p in pts)
            if worst > 1.25:
                continue
            found.append((min(pts[-1]["red_cd"], pts[-1]["green_cd"]), rr, rg, log[-1]["h"], worst, log[0]["cell_mA"]))
    print(f"\nE24 search, {name} (dimmer colour at 8 h, red ohm, green ohm, hours, worst ratio, start mA):")
    for row in sorted(found, reverse=True)[:8]:
        print("  %5.1f cd   %4.1f   %4.1f   %4.1f h   x%.2f   %3.0f mA" % row)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["variants"] = len(VARIANTS)
        rec.work["search"] = _ARGS.search
        rec.phase("summarise")
        results = {}
        for name, var in VARIANTS.items():
            results[name] = summarise(name, var)
            show(name, results[name])
        if _ARGS.search:
            rec.phase("search")
            for name in (_ARGS.variant or [n for n in VARIANTS if not n.startswith("rowkraft")]):
                search(name)
        rec.phase("write")
        out = HERE / "results_runtime.json"
        out.write_text(json.dumps(dict(note="Written by runtime_model.py; +/-15 %. cd figures are the sum of on-axis intensities of one face's LEDs, bare, with no tube.",
                                       assumptions=dict(capacity_mAh=CAP_MAH, r_cell=R_CELL, r_fuse=R_FUSE, r_switch=R_SWITCH, v_end=V_END),
                                       variants=results), indent=1) + "\n", encoding="utf-8")
        print(f"\nwrote {out}")
