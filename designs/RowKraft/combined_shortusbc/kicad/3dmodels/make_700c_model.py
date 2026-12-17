"""Write a simple VRML model (boxes and prisms) of the E-Switch 700C latching push button, M2 straight pins (SW2).

Drawn from E-Switch's 700C series datasheet (page 70, M2) in the footprint's own coordinates, with the
footprint's origin at pin 2 and the three pins in line along y at 4.70 mm: the 6.86 x 12.7 mm case standing
11.88 mm off the board with its frame on top, the 1/4-40 bushing (7.62 mm), the plunger (7.11 mm past it,
drawn out; 26.6 mm from the board to its tip) and the three pins 6.6 mm below the case.

Usage:  python make_700c_model.py      (writes SW_Push_700C_M2.wrl next to this script; uses make_models.py)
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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_models import Model, STEEL, GOLD   # noqa: E402

RED, WHITE = (0.62, 0.07, 0.07), (0.92, 0.92, 0.90)


def sw_700c_m2():
    m = Model()
    h = 11.88                                                           # case and frame above the board
    m.box((0, 0, (h - 0.5) / 2), (6.86, 12.7, h - 0.5), RED, shine=0.2)  # case
    m.box((0, 0, h - 0.25), (7.3, 13.1, 0.5), STEEL)                    # frame
    m.prism((0, 0), 3.175, 24, h, h + 7.62, STEEL)                      # threaded bushing
    m.prism((0, 0), 1.475, 16, h + 7.62, h + 7.62 + 7.11, WHITE, shine=0.1)   # plunger, out
    for y in (-4.7, 0.0, 4.7):                                          # pins 1, 2, 3
        m.box((0, y, -3.3), (1.27, 0.76, 6.6), GOLD)
    m.write('SW_Push_700C_M2.wrl', 'E-Switch 700C latching push button, M2 straight pins (700CSP7B60M2RE), RowKraft SW2 option')


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        rec.work['models'] = 1
        sw_700c_m2()
