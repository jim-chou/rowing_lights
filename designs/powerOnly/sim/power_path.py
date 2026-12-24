"""Simulate the powerOnly board's power path: button, USB PD hand-over, output switch, loads, charging, run time.

Three parts, all with the generated models in ../board/kicad/models/spice (ngspice through common/sim/ngs.py):

  output    the button is pressed, Q2 connects the trigger chip to the power-bank chip, VBUS_PD goes to 5 V and then to
            12 V, U7 and Q1 pass it to J4 above about 10.6 V, and a second press turns it off again; for several loads
  charging  what the limiter U6 and R2 leave for the chip from 5 V USB, with the limiter at its tolerance limits
  runtime   hours from two cells or one, for lights of constant power (a loss sum, not ngspice)

THE USB PD MESSAGES ARE NOT SIMULATED: the model hands over 12 V to any load it sees on CC1. Whether the IP5356M and the
CH224A agree on 12 V, how long that takes, and whether the output then stays on for hours needs a bench test.
Writes results_power_path.json and exits 1 if a check fails.

  .venv/Scripts/python.exe designs/powerOnly/sim/power_path.py
"""
import argparse
import importlib.util
import json
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if __name__ == "__main__":
    sys.path.insert(0, os.path.join(ROOT, "common"))
    import perflog  # noqa: E402
    ARGS = perflog.parse(_parse_args, __file__, VERSION)

import numpy as np  # noqa: E402

sys.path.insert(0, HERE)
from models import run  # noqa: E402

# SW1 pressed at 0.1 s and 1.5 s. The light-load timer is 0.5 s here, not 16 s, to keep the run short.
OUTPUT = """Vb b 0 {v}
Rs b vbat 0.07
Cb vbat 0 66u
X5 btn 0 0 off on vbat MAX16054_GEN
XS btn 0 KSC641J_GEN TP=0.1 LEN=0.15 TP2=1.5
X1 usb pd vbat ccs ntc key vsys vcc 0 IP5356M_GEN TLIGHT=0.5
Ru usb 0 1meg
Xt ntc 0 NTC10K_3380_GEN
X2 on cck ccs DMG1012T_GEN
X4 pd pd cck cfg 0 CH224A_GEN
Rcf cfg 0 24k
Cpd pd 0 3.3u
R13 pd sense {{75k*(1+{tol})}}
R14 sense 0 {{10k*(1-{tol})}}
R15 out sense 1meg
X7 sense k 0 TLV431_GEN VR={vr}
R16 pd gate 100k
R17 gate k 100k
R18 pd k 10k
C19 pd gate 100n
C17 gate out 10n
XQ gate pd out AO3401A_GEN
Co out 0 10.1u
{load}"""

# a light with its own converter: 22 uF at its input, constant power, off below 8 V (the light the user measured);
# a plain light: a string of LEDs (9 V) and a resistor
CONV = "Cl out 0 22u\nBl out 0 I = V(out) > 8 ? {w}/V(out) : V(out)/10k"
PLAIN = "Bl out 0 I = V(out) > 9 ? (V(out)-9)*{w}/36 : 0"
CASES = [("converter light 3 W, cells 4.2 V", 4.2, CONV.format(w=3), 0, 1.24), ("converter light 3 W, cells 3.7 V", 3.7, CONV.format(w=3), 0, 1.24),
         ("converter light 3 W, cells 3.1 V", 3.1, CONV.format(w=3), 0, 1.24), ("plain light 3 W, cells 3.7 V", 3.7, PLAIN.format(w=3), 0, 1.24),
         ("converter light 10 W, cells 3.7 V", 3.7, CONV.format(w=10), 0, 1.24),
         ("plain light 0.5 W, cells 3.7 V", 3.7, PLAIN.format(w=0.5), 0, 1.24),
         ("converter light 3 W, switch at its highest threshold", 3.7, CONV.format(w=3), 0.01, 1.259),
         ("converter light 3 W, switch at its lowest threshold", 3.7, CONV.format(w=3), -0.01, 1.221)]

CHARGE = """Vu src 0 {vs}
Rcab src usb {rc}
C1 usb 0 10u
X6 lim 0 iset usb usb SY6280_GEN K={k}
R4 iset 0 5.1k
C4 lim 0 1u
R2 lim vin 0.33
C2 vin 0 2.2u
X1 vin pd bat cc ntc key vsys vcc 0 IP5356M_GEN
Xt ntc 0 NTC10K_3380_GEN
Vm bat b4 0
Rb b4 b5 0.07
Vb b5 0 {v}"""


def runtime(pout, cells, cap_ah=3.35, vmin=3.0):
    """Hours down to vmin at the chip. Loss: 0.3 W at any load (assumed) and 45 mohm, which gives the 92 % at 12 V 1.5 A."""
    spec = importlib.util.spec_from_file_location("rk", os.path.join(ROOT, "designs", "RowKraft", "sim", "runtime_model.py"))
    rk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rk)
    r = (0.045 + 0.050 + 0.045) / cells + 0.005          # cell, fuse and protector in parallel; copper
    used, h, ein, imax, dt = 0.0, 0.0, 0.0, 0.0, 1 / 120
    while used < cap_ah * cells:
        vo, i = rk.ocv(100 * used / (cap_ah * cells)), 0.5
        for _ in range(40):
            v = max(vo - i * r, 1.5)
            i = 0.5 * i + 0.5 * (pout + 0.3 + 0.045 * i ** 2) / v
        if v < vmin:
            break
        used, h, ein, imax = used + i * dt, h + dt, ein + vo * i * dt, max(imax, i / cells)
    return {"load_W": pout, "cells": cells, "hours": round(h, 1), "efficiency": round(pout * h / ein, 3) if ein else None,
            "max_cell_A": round(imax, 2)}


def main(rec):
    out, bad = {"output": [], "charging": [], "runtime": []}, []

    def must(name, ok):
        if not ok:
            bad.append(name)
            print("BAD ", name)

    for name, v, load, tol, vr in CASES:
        r = run(OUTPUT.format(v=v, load=load, tol=tol, vr=vr), "20u 2.1 0 20u", ["pd", "out", "v.x1.vs#branch", "cck", "on"])
        t, pd, vo, i = r["time"], r["pd"], r["out"], r["v.x1.vs#branch"]
        at = lambda s, x=vo: float(x[np.searchsorted(t, s)])  # noqa: E731,B023
        on = t[np.argmax(vo > 6)] if vo.max() > 6 else None
        five = (pd > 4.8) & (pd < 5.3) & (t < (on or 1.5))     # the 5 V step on the way up, not the fall at switch-off
        rising, hi = 0, False                                  # how often J4 comes on: more than once would be chatter
        for x in vo:
            if not hi and x > 8:
                rising, hi = rising + 1, True
            elif hi and x < 4:
                hi = False
        row = {"case": name, "J4_highest_while_VBUS_is_5V": round(float(vo[five].max()), 2), "times_on": rising,
               "switch_closes_at_V": None if on is None else round(float(pd[np.argmax(vo > 0.5)]), 2),
               "J4_V_at_0.9_s": round(at(0.9), 2), "J4_V_at_1.45_s": round(at(1.45), 2), "peak_A_from_VBUS": round(float(i.max()), 2),
               "lowest_VBUS_after_closing": None if on is None else round(float(pd[(t > on) & (t < 1.5)].min()), 2),
               "trigger_CC_V": round(at(0.9, r["cck"]), 2), "J4_V_at_end": round(float(vo[-1]), 2)}
        out["output"].append(row)
        print(row)
        small = "0.5 W" in name
        must(name + ": light sees the 5 V step", row["J4_highest_while_VBUS_is_5V"] < 0.5)
        must(name + ": comes on once", rising == 1)
        must(name + ": 12 V at 0.9 s", 11.5 < row["J4_V_at_0.9_s"] < 12.5)
        must(name + ": still on at 1.45 s" if not small else name + ": shut off at light load", (row["J4_V_at_1.45_s"] > 11.5) != small)
        must(name + ": off after the second press", row["J4_V_at_end"] < 1)

    for k in (0.75, 1.0, 1.25):
        for vs, rc in ((4.75, 0.1), (5.1, 0.1), (5.1, 0.3), (5.25, 0.05)):
            r = run(CHARGE.format(k=k, rc=rc, vs=vs, v=3.7), "2u 5m 0 2u", ["usb", "lim", "vin", "vm#branch", "vu#branch"])
            usb, lim, vin, ib, iu = (float(r[n][-200:].mean()) for n in ("usb", "lim", "vin", "vm#branch", "vu#branch"))
            row = {"limit_factor": k, "charger_V": vs, "cable_ohm": rc, "USB_A": round(-iu, 2), "USB_V": round(usb, 2), "VIN_V": round(vin, 2),
                   "cells_A": round(ib, 2), "U6_W": round(-iu * (usb - lim), 2), "R2_W": round(iu ** 2 * 0.33, 2)}
            out["charging"].append(row)
            print(row)
            must(f"charging {k} {vs} {rc}: cells charge", ib > 0.1)
            must(f"charging {k} {vs} {rc}: U6 under 0.5 W (100 C rise at 200 C/W)", row["U6_W"] < 0.5)

    out["runtime"] = [runtime(p, n) for p in (1.5, 3.0, 3.5, 5.0) for n in (2, 1)]
    for r in out["runtime"]:
        print("runtime", r)
    with open(os.path.join(HERE, "results_power_path.json"), "w", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    rec.work.update(output_cases=len(CASES), charging_cases=12, failed=len(bad))
    if bad:
        sys.exit(f"{len(bad)} check(s) failed")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as REC:
        main(REC)
