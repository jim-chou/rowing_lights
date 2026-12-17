"""Write a simple VRML model (boxes and prisms) of a generic 3 W white LED emitter (D17, the optional stern light).

GENERATED, not the maker's: no drawing of the Chanzon 10DGL-DZ-3W-WH was found. The sizes are those of the
common 1 W / 3 W emitter package that KiCad's LED_1W_3W_R8 footprint is drawn for: an 8 mm round body on a
5.5 mm metal slug, a domed lens and two flat leads, 14.5 mm from tip to tip. The leads are drawn centred;
some makers' are offset, which the footprint's tall lead pads allow for. Cathode (pad 1) at -x.

Usage:  python make_led3w_model.py      (writes LED_3W_Emitter_generated.wrl next to this script; uses make_models.py)
"""
import argparse
import os
import sys

VERSION = "0.1.0"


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
from make_models import Model, STEEL, TIN   # noqa: E402

WHITE, PHOSPHOR, LENS = (0.92, 0.92, 0.90), (0.95, 0.85, 0.25), (0.90, 0.92, 0.95)


def led_3w():
    m = Model()
    m.prism((0, 0), 2.75, 32, 0.0, 0.4, STEEL)                  # slug, on pad 3
    m.prism((0, 0), 4.0, 40, 0.4, 3.0, WHITE, shine=0.1)        # body
    m.prism((0, 0), 1.6, 24, 3.0, 3.05, PHOSPHOR, shine=0.1)    # chip and phosphor, seen through the lens
    for r, z0, z1 in ((2.9, 3.0, 3.8), (2.6, 3.8, 4.5), (2.0, 4.5, 5.1), (1.1, 5.1, 5.5)):
        m.prism((0, 0), r, 32, z0, z1, LENS, shine=0.8)         # lens, stepped
    for s in (-1, 1):                                           # leads, bent down to the pads
        m.box((s * 4.2, 0, 1.4), (1.0, 1.6, 0.4), TIN)
        m.box((s * 4.7, 0, 0.8), (0.4, 1.6, 1.6), TIN)
        m.box((s * 5.9, 0, 0.2), (2.7, 1.6, 0.4), TIN)
    m.box((-3.3, 0, 3.02), (0.9, 0.5, 0.06), (0.1, 0.1, 0.1))   # cathode mark
    m.write('LED_3W_Emitter_generated.wrl', 'GENERATED: generic 3 W LED emitter, RowKraft D17 (Chanzon 10DGL-DZ-3W-WH), not a maker model')


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        rec.work['models'] = 1
        led_3w()
