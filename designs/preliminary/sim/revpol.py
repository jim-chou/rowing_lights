"""DC checks of the Q1/Q2 reverse-polarity circuit, D24 indicator and TP4056 charge path.

R25 (rj) is the jump-start resistor from VBAT to BAT_RAW, across Q1. It lets the charger
raise BAT_RAW on a pack whose protection circuit has tripped, so that Q2 and Q1 turn on.

Usage, from this folder:  python revpol.py    (prints the cases; writes nothing)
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
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common", "sim"))  # ngs.py
import ngs

def op(label, vbat_cell, load_ma, charger, rj=None, rpack=0.12, vload=None, q2_vto=1.05, quiet=False, start_off=False):
    """rj: jump-start resistor in ohms (None = not fitted). rpack: pack source resistance.
    vload: voltage used to size the load resistor (default |vbat_cell|).
    q2_vto: Q2 threshold (AO3400A: 0.65 min, 1.05 typ, 1.45 max).
    start_off: start the solver from "Q1 off, BAT_RAW at 0 V". The circuit latches (Q1 on keeps
    BAT_RAW high), so a tripped pack has to be tested from the off state."""
    chg = ""
    if charger:
        # TP4056 as a 4.2 V CV source with 600 mA CC limit (R_PROG = 2k): behavioural
        # The nodeset only gives the solver a starting point; without it the current source
        # into a high-impedance node (tripped or missing pack) does not converge.
        chg = "Bchg 0 vbat I = min(0.6, max(0, (4.2 - V(vbat)) * 50))" + chr(10) + ".nodeset v(vbat)=4.2"
        if start_off:
            chg += " v(braw)=0 v(q1g)=4.2"
    vl = abs(vbat_cell) if vload is None else vload
    rjl = f"R25 vbat braw {rj}" if rj else ""
    net = f"""rp {label}
Vb bi 0 {vbat_cell}
Rbat bi braw {rpack}
R6 braw kd 1k
D24 0 kd LEDRED
M1 braw q1g vbat vbat PAO3401
D1b braw vbat DBODY
R5 vbat q1g 1Meg
M2 q1g braw 0 0 NAO3400
D2b 0 q1g DBODY
Rload vbat 0 {vl/(load_ma/1000)}
Rmin vbat 0 1Meg
Dic 0 vbat DSUB
{rjl}
{chg}
.model PAO3401 PMOS(LEVEL=1 VTO=-0.9 KP=7 IS=1e-12)
.model NAO3400 NMOS(LEVEL=1 VTO={q2_vto} KP=15)
.model DBODY D(IS=1e-9 N=1.2 RS=0.05)
.model DSUB D(IS=1e-13 N=1.05 RS=20)
.model LEDRED D(IS=1e-18 N=1.9 RS=10 BV=5 IBV=10u)
.op
"""
    ngs.LOG.clear(); ngs.circ(net); ngs.cmd("run"); ngs.LOG.clear()
    ngs.cmd("print v(braw) v(vbat) v(q1g) i(vb) @m1[id]")
    ngs.cmd("print (v(braw)-v(kd))/1000")
    vals = {}
    for l in ngs.LOG:
        m = re.match(r"stdout\s*(\S+)\s*=\s*([-+0-9.eE]+)", l)
        if m: vals[m.group(1)] = float(m.group(2))
    ngs.cmd("destroy all"); ngs.cmd("remcirc")
    ib = -vals.get("i(vb)", 0)
    braw, vbat, q1g = vals.get('v(braw)', 0), vals.get('v(vbat)', 0), vals.get('v(q1g)', 0)
    irj = (vbat - braw) / rj if rj else 0.0
    res = dict(braw=braw, vbat=vbat, vgs=q1g - vbat, icell=ib, irj=irj,
               id24=-vals.get('(v(braw)-v(kd))/1000', 0))
    if not quiet:
        print(f"{label:44s} BAT_RAW {braw:6.3f}  VBAT {vbat:6.3f}  Q1 Vgs {q1g-vbat:6.2f}"
              f"  I_cell {ib*1e3:8.3f} mA  Q1 drop {(braw-vbat)*1e3:8.1f} mV  I_D24 {res['id24']*1e3:6.2f} mA"
              + (f"  I_R25 {irj*1e6:7.1f} uA" if rj else ""))
    return res

def main(rec=None):
    if rec is not None:
        rec.work["resistor_values"] = 4
    print("--- without R25 (board before 2026-12-08) ---")
    op("forward 3.7 V, nav load 330 mA", 3.7, 330, False)
    op("forward 3.0 V, nav load 422 mA", 3.0, 422, False)
    op("forward 3.7 V, charging, light off", 3.7, 0.01, True)
    op("forward 3.7 V, charging, nav on 330 mA", 3.7, 330, True)
    op("reversed 4.2 V, no USB", -4.2, 0.01, False)
    op("reversed 4.2 V, USB charger plugged", -4.2, 0.01, True)
    op("reversed 4.2 V, USB, light on 330 mA", -4.2, 330, True)
    # Tripped pack: 0 V behind about 300 k (the protection IC's pull-up), 20 uA standby load.
    op("tripped pack 0 V/300k, USB, no R25", 0.0, 0.02, True, rpack=300e3, vload=3.7, start_off=True)

    for rj in (22e3, 47e3, 100e3, 220e3):
        k = f"R25 {rj/1e3:.0f}k"
        print(f"--- {k} from VBAT to BAT_RAW" + (" (as built)" if rj == 47e3 else "") + " ---")
        op(f"{k}: forward 3.7 V, nav load 330 mA", 3.7, 330, False, rj=rj)
        op(f"{k}: forward 3.7 V, charging, light off", 3.7, 0.01, True, rj=rj)
        op(f"{k}: tripped 0 V/300k, USB, Q2 held off", 0.0, 0.02, True, rj=rj, rpack=300e3, vload=3.7, q2_vto=20, start_off=True)
        op(f"{k}: tripped 0 V/300k, USB", 0.0, 0.02, True, rj=rj, rpack=300e3, vload=3.7, start_off=True)
        op(f"{k}: tripped 0 V/100k, USB, Q2 Vth 1.45", 0.0, 0.02, True, rj=rj, rpack=100e3, vload=3.7, q2_vto=1.45, start_off=True)
        op(f"{k}: no pack fitted, USB", 0.0, 0.02, True, rj=rj, rpack=1e9, vload=3.7, start_off=True)
        op(f"{k}: reversed 4.2 V, no USB", -4.2, 0.02, False, rj=rj, vload=3.7)
        op(f"{k}: reversed 4.2 V, no USB, Q2 Vth 0.65", -4.2, 0.02, False, rj=rj, vload=3.7, q2_vto=0.65)
        op(f"{k}: reversed 4.2 V, USB plugged", -4.2, 0.02, True, rj=rj, vload=3.7)
        op(f"{k}: reversed 4.2 V, USB, light on 330 mA", -4.2, 330, True, rj=rj, vload=3.7)
        # Lowest pack resistance (0 V behind R) that still starts Q1, by bisection, at Q2 Vth max.
        lo, hi = 1e3, 1e6
        for _ in range(40):
            mid = (lo * hi) ** 0.5
            r = op("x", 0.0, 0.02, True, rj=rj, rpack=mid, vload=3.7, q2_vto=1.45, quiet=True, start_off=True)
            if r["vgs"] < -2.0: hi = mid
            else: lo = mid
        print(f"{k}: lowest tripped-pack resistance that still turns Q1 on (Q2 Vth 1.45 V): {hi/1e3:.0f} k")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(rec)
