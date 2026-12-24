"""Plugging in a live USB cable: how high the charger's input (U1 VIN, net VBUS) rings, and for how long.

Usage, from this folder:  ../../../.venv/Scripts/python.exe -I hotplug.py    (prints the cases; writes nothing)

Model: an ideal source behind the cable's inductance L and total resistance R (cable, connectors, source),
through D28 or D29 (SS54) into C1 + C21 (10 + 22 uF), the damper R28 + C23 (2.2 ohm + 22 uF) and the surge
diode D30 (SMF5.0A, taken at its highest breakdown, 7.0 V, with 0.1 ohm). "C x" is the share of the capacitors'
rated value left at 5 V. The charger draws nothing, which is the worst case. The range of L and R is an estimate.
"settles at" is VIN at the end of the 400 us window: D28 and D29 block the way back, so from there only leakage,
which is not modelled, drains the input.

IP2312U datasheet V1.0: VIN at most 6.5 V, or 9 V for pulses under 10 us; charging stops above about 5.6 V.
"""
import argparse
import os
import sys

VERSION = "0.2.0"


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

import itertools

VBR, RD = 7.0, 0.1          # D30
DT, T_END = 2e-9, 400e-6


def run(vs, ind, res, share):
    """Peak VIN (V), time above 6.5 V (us) and the level VIN is left at (V), in the first 400 us."""
    c, c_damp, r_damp = 32e-6 * share, 22e-6 * share, 2.2
    i = v = v_damp = peak = over = 0.0
    for _ in range(int(T_END / DT)):
        vd = 0.25 + 0.03 * i                         # SS54: about 0.3-0.45 V
        i = max(0.0, i + DT * (vs - res * i - vd - v) / ind) if i > 0 or vs - vd > v else 0.0
        i_tvs = max(0.0, (v - VBR) / RD)
        i_damp = (v - v_damp) / r_damp
        v += DT * (i - i_tvs - i_damp) / c
        v_damp += DT * i_damp / c_damp
        peak = max(peak, v)
        over += DT * (v > 6.5)
    return peak, over * 1e6, v


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["cases"] = 3 * 2 * 3 * 2
        print("source  cable L  total R  C x    peak VIN  above 6.5 V  settles at")
        for vs, ind, res, share in itertools.product((5.0, 5.25, 5.5), (0.5e-6, 1.5e-6), (0.05, 0.15, 0.3), (0.4, 1.0)):
            peak, over, settled = run(vs, ind, res, share)
            flag = "  over the 10 us limit" if over > 10 else ""
            print(f"{vs:4.2f} V  {ind*1e6:3.1f} uH   {res:4.2f} ohm  {share:3.1f}  {peak:6.2f} V  {over:6.0f} us  {settled:6.2f} V{flag}")
