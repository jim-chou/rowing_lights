"""RowKraft beacon bow light: intensity factors and light budget (enclosure report section R3).

Runs the model in rowkraft.py for four geometries:
  2026-12-09a  first estimate from the product photo: ID 49 mm, lit height 78 mm, LED columns +-16 mm, pitch 19 mm
  2026-12-09b  corrected from the board photos (rowkraft_nav_board_2026-12-09.md section 9):
               ID 52 mm, lit height 85 mm, LED columns +-19 mm, pitch 23 mm
  2026-12-09c  the shared tube of common/optics/sidelight_cylinder_model.py and design.json (ID 57 mm, inner
               length 115 mm), which our drop-in 55 x 109 mm boards fit; the teardown's photo scale grows by
               55/50, so LED columns +-21 mm, pitch 25 mm. The enclosure report's geometry until 2026-12-12.
  2026-12-12d  as c with the measured inside diameter, 56.3 mm (tube_measurements_2026-12-12.md).
               The geometry the enclosure report uses from 2026-12-12.
and two LED-current sets: 1200 mAh (first estimate, about 150 mA average) and 1000 mAh (the cell seen
on the board, about 120 mA average; red currents scaled by 0.8).
Run: .venv/Scripts/python.exe -I common/enclosure/calc/rowkraft_cases.py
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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rowkraft
from rowkraft import model

GEOMS = {"a: ID 49, H 78, +-16 mm, pitch 19": (24.5, 78.0, 16.0, 19.0),
         "b: ID 52, H 85, +-19 mm, pitch 23": (26.0, 85.0, 19.0, 23.0),
         "c: ID 57, H 115, +-21 mm, pitch 25 (shared tube until 2026-12-12)": (28.5, 115.0, 21.0, 25.0),
         "d: ID 56.3, H 115, +-21 mm, pitch 25 (shared tube, measured)": (28.15, 115.0, 21.0, 25.0)}
TS = (0.40, 0.50, 0.60, 0.70, 0.80)
D = 1609.344 / 1852
def main(rec=None):
    if rec is not None:
        rec.work["geometries"] = len(GEOMS)
    print(f"1 statute mile = {D:.3f} nm -> {3.43e6*2e-7*D*D*0.8**(-D):.2f} cd")
    for gname, (R, H, XC, P) in GEOMS.items():
        rowkraft.R, rowkraft.H = R, H
        print(f"\n=== geometry {gname}; rho_b=0.65 (white PCB with parts), LED FWHM 110 deg")
        res = {}
        for T in TS:
            mo = model(T, rho_b=0.65, xc=XC, p=P)
            k = {az: mo['I'](az) for az in (0, 45, 90, 112.5)}
            res[T] = k
            print(f"T={T:.2f}: I/I0  0deg {k[0]:.2f}  45deg {k[45]:.2f}  90deg {k[90]:.2f}  112.5deg {k[112.5]:.2f}"
                  f"   I0 for 0.9cd abeam {0.9/k[90]:.2f}  dead-ahead {0.9/k[0]:.2f}  (0.63cd abeam: {0.63/k[90]:.2f})")
        mo = model(0.6, rho_b=0.0, xc=XC, p=P); print(f"T=0.60, rho_b=0: abeam {mo['I'](90):.2f}")
        mo = model(0.6, rho_b=0.65, xc=XC, p=P)
        print(f"wall share of LED flux {mo['phi_wall']/mo['phi_led']*100:.0f}%")
        # I0 per LED: LED cd at 20 mA scaled linearly (red) or ^0.85 (green), times temperature 0.85 red / 0.97 green
        for cap, f in (("1200 mAh", 1.0), ("1000 mAh", 0.8)):
            sc = {f"red typ, start {20.6*f:.1f} mA": 0.8*20.6*f/20*0.85,
                  f"red typ, 3.7 V {16.5*f:.1f} mA": 0.8*16.5*f/20*0.85,
                  f"red typ, end {12*f:.1f} mA": 0.8*12*f/20*0.85,
                  f"red min (0.5 cd), end {12*f:.1f} mA": 0.5*12*f/20*0.85,
                  f"green 525, {7.5*f:.1f} mA": 2.0*(7.5*f/20)**0.85*0.97,
                  f"green 525, end {3.3*f:.1f} mA": 2.0*(3.3*f/20)**0.85*0.97}
            print(f"  -- {cap}")
            for n, i0 in sc.items():
                print(f"  {n:34s} I0={i0:.2f} cd  abeam T=0.5/0.6/0.7: "
                      + " / ".join(f"{i0*res[T][90]:.2f}" for T in (0.5, 0.6, 0.7))
                      + f"   dead-ahead T=0.6: {i0*res[0.6][0]:.2f}")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(rec)
