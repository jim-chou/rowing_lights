"""Check the generated part models of the powerOnly board, and the whole battery side with two cells in parallel.

Runs each model in kicad/models/spice/powerOnly_parts_generated.lib in ngspice (KiCad's ngspice.dll, through
common/sim/ngs.py), prints its values beside the datasheet figures and exits 1 if one is out of tolerance. Then it
works out what flows when the two cells are fitted at different charge levels. Writes results_models.json.

  .venv/Scripts/python.exe designs/powerOnly/sim/models.py
"""
import argparse
import json
import os
import sys

VERSION = "0.2.0"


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

LIB = os.path.join(HERE, "..", "board", "kicad", "models", "spice", "powerOnly_parts_generated.lib").replace(os.sep, "/")


def run(text, tran, names):
    """Run a circuit and return {name: array} plus time."""
    import ctypes
    sys.path.insert(0, os.path.join(ROOT, "common", "sim"))
    import ngs

    class Vec(ctypes.Structure):
        _fields_ = [("name", ctypes.c_char_p), ("type", ctypes.c_int), ("flags", ctypes.c_short),
                    ("real", ctypes.POINTER(ctypes.c_double)), ("comp", ctypes.c_void_p), ("length", ctypes.c_int)]
    f = ngs.dll.ngGet_Vec_Info
    f.restype, f.argtypes = ctypes.POINTER(Vec), [ctypes.c_char_p]
    ngs.cmd("destroy all")
    ngs.LOG.clear()
    ngs.circ(f"check\n.include {LIB}\n{text}\n.tran {tran}")
    ngs.cmd("run")
    out = {}
    for n in ["time", *names]:
        p = f(n.encode())
        if not p:
            sys.exit(f"no {n}: " + " | ".join(ngs.LOG[-10:]))
        out[n] = np.ctypeslib.as_array(p.contents.real, (p.contents.length,)).copy()
    return out


CHG = """Vu vin 0 5
Xu vin d1 d2 sw bat test ich ntc 0 IP2312U_GEN
Ri ich 0 91k
Rn ntc 0 100k
Xt ntc 0 NTC100K_3950_GEN TEMPC={t}
Rl sw b2 13m
Rs b2 bat 0.5
Vm b2 b3 0
Rb b3 b4 30m
Vb b4 0 {v}
Rd d1 a 470
Dl a 0 LED_YELLOW_0805_GEN"""


def main(rec):
    rows, bad = [], 0

    def check(what, got, want, tol):
        nonlocal bad
        ok = abs(got - want) <= tol
        bad += not ok
        rows.append({"what": what, "model": round(float(got), 3), "expected": want, "tolerance": tol, "ok": bool(ok)})
        print("ok  " if ok else "BAD ", what, round(float(got), 3), "expected", want, "+/-", tol)

    for t, v, want, tol, what in ((25, 3.7, 1.48, 0.05, "charge current at 3.7 V, 25 C (A)"), (25, 2.8, 0.1, 0.01, "trickle at 2.8 V (A)"),
                                  (5, 3.7, 0, 0.001, "charge current at 5 C (A)"), (13, 3.7, 1.48, 0.05, "charge current at 13 C (A)"),
                                  (45, 3.7, 1.48, 0.05, "charge current at 45 C (A; the part halves it here)"),
                                  (50, 3.7, 0, 0.001, "charge current at 50 C (A)"), (25, 4.2, 0, 0.02, "charge current at 4.2 V (A)")):
        r = run(CHG.format(t=t, v=v), "1u 1m 0 2u", ["vm#branch"])
        check(what, r["vm#branch"][-1], want, tol)
    r = run("I1 0 a 2m\nD1 a 0 LED_YELLOW_0805_GEN\nI2 0 b 20m\nD2 b 0 LED_YELLOW_0805_GEN", "1u 10u", ["a", "b"])
    check("yellow LED at 20 mA (V)", r["b"][-1], 2.0, 0.1)

    prot = "Xu 0 0 vdd vm vm XB5352A_GEN\nV1 cell 0 PWL({p})\nR1 cell vdd 470\nC1 vdd 0 100n IC=3.7\nVs cell x 0\nRl x vm {rl}"
    r = run(prot.format(p="0 3.7 1 3.7", rl=3.7), "10u 20m 0 10u UIC", ["vm", "vs#branch"])
    check("protector resistance (ohm)", r["vm"][-1] / r["vs#branch"][-1], 0.045, 0.005)
    r = run(prot.format(p="0 3.7 0.2 1.7", rl=37), "20u 0.2 0 20u UIC", ["cell", "vs#branch"])
    check("over-discharge cut-off (V)", r["cell"][np.argmax(r["vs#branch"] < 0.01)], 2.40, 0.05)
    r = run("Xu 0 0 vdd vm vm XB5352A_GEN\nV1 vdd 0 3.7\nI1 0 vm PWL(0 0 0.1 5)\nRz vm 0 1k", "20u 0.1 0 20u", ["vm"])
    i = np.argmax(r["vm"] > 0.3)
    check("overcurrent trip (A)", 5 * r["time"][i] / 0.1, 3.2, 0.2)
    r = run("I1 0 a PWL(0 0 1u 8)\nBc a 0 I = V(a) > 8 ? (V(a)-8)*10 : 0\nX1 a 0 PTC_2A_GEN", "1m 4 0 2m", ["a"])
    check("fuse trip time at 8 A (s)", r["time"][np.argmax(r["a"] > 4)], 2.0, 0.5)
    r = run("I1 0 a PWL(0 0 1u 2)\nX1 a 0 PTC_2A_GEN", "10m 60 0 20m", ["a"])
    check("fuse at its 2 A hold current, 60 s (V)", r["a"][-1], 0.10, 0.03)

    for on, want in ((1, 0.04), (0, 0.0)):
        r = run(f"V1 c 0 4\nX1 a c b TOGGLE_200A_GEN ON={on}\nI1 a 0 {2 * on}\nRl a 0 1meg\nRb b 0 1meg", "1u 10u", ["a", "c"])
        check(f"switch {'on, drop at 2 A' if on else 'off, output'} (V)", (r["c"] - r["a"])[-1] if on else r["a"][-1], want, 0.005)

    # two cells fitted at different charge levels: the fuller one charges the emptier one.
    # Worst case: both protectors already on. The real part may stay off until the charger is connected.
    eq = []
    for va, vb in ((3.8, 3.7), (4.0, 3.7), (4.2, 3.7), (4.2, 3.3)):
        r = run(f"""Xb ap an bp bn CELLS_2X18650_GEN VA={va} VB={vb}
X1 ap vbat PTC_2A_GEN
X2 bp vbat PTC_2A_GEN
Rp1 ap p1 470
Cp1 p1 an 100n IC={va}
Rp2 bp p2 470
Cp2 p2 bn 100n IC={vb}
Vma 0 vma 0
X3 an an p1 vma vma XB5352A_GEN
X4 bn bn p2 0 0 XB5352A_GEN
Rl vbat 0 100k""", "10u 50m 0 10u UIC", ["vma#branch"])
        a, b = (float(abs(x)) for x in (r["vma#branch"][np.argmax(r["time"] > 20e-6)], r["vma#branch"][-1]))
        eq.append({"cell_A_V": va, "cell_B_V": vb, "first_A": round(a, 2), "after_50_ms_A": round(b, 2)})
        print("cells at", va, "and", vb, "V: first", round(a, 2), "A, after 50 ms", round(b, 2), "A")
    with open(os.path.join(HERE, "results_models.json"), "w", newline="\n") as f:
        json.dump({"checks": rows, "unequal_cells": eq}, f, indent=1)
        f.write("\n")
    rec.work.update(checks=len(rows), failed=bad)
    if bad:
        sys.exit(f"{bad} check(s) out of tolerance")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as REC:
        main(REC)
