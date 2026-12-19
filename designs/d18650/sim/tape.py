"""Opaque tape on a clear tube: how wide a window each light needs to stop at the edge of its sector.

The tube wall is taken as perfectly clear (no scattering, no glow past the tape's edge), which is the best case for
tape alone; screens.py has the real, translucent walls. Black opaque tape covers the tube except for a window, the
tube's ends are covered, and there are no fins. Windows are measured on the tube from the board's LED edge (the edge
that faces the bow, or aft for the stern light); stern windows are centred on it (+-w), the bow windows run from it
to the light's own side (red to port, green to starboard). Figures are cd: red and green at 30 C outside, dimmest
grade; white at 90 lm per face, the dimmest group. "limit" is 12.5 % of the sector's average (ISO 19009, 5.2.1).
The stern sector is 67.5 deg each side of dead astern, the sidelights 112.5 deg from dead ahead.

Run: ../../../.venv/Scripts/python.exe -I tape.py      (about 1 min; prints, writes results_tape.json)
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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
import math
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import screens as S  # noqa: E402  (loads the d18650 board and the light model)

R = 28.15                                    # tube inside radius, mm (56.3 mm measured)
S.WALLS["clear"] = (1.0, 0.0, 0, 2)          # all the light passes, none scattered
WALL = "clear"
STERN_W = (30, 32.5, 35, 37.5, 40, 45)       # window +-w
BOW_E = (60, 65, 70, 75, 80)                 # window 0..e, own side
AZ_STERN = [0, 15, 30, 45, 60, 62.5, 65, 67.5, 70, 72.5, 75, 80, 90, 120, 180]
AZ_BOW = [-60, -30, -20, -10, -5, -3, 0, 3, 5, 10, 22.5, 45, 67.5, 90, 107.5, 112.5, 117.5, 125, 140]


def sizes(deg):
    """Arc along the tube and chord across it for a window of deg degrees, mm."""
    return math.radians(deg) * R, 2 * R * math.sin(math.radians(deg) / 2)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        workers = min(12, os.cpu_count() or 1)
        rec.work["workers"] = workers
        rec.phase("trace")
        ex = ProcessPoolExecutor(workers)
        both = sorted(set(AZ_STERN + [-a for a in AZ_STERN]))
        stern = [(w, S.light("white", both, WALL, S.screens((-w, w), []), ex)) for w in STERN_W]
        bow = [(e, col, sg, S.light(col, [sg * a for a in AZ_BOW], WALL, S.screens(tuple(sorted((0, sg * e))), []), ex))
               for e in BOW_E for col, sg in (("red", -1), ("green", 1))]
        out = dict(stern=[], bow=[])
        print("Stern, clear tube, opaque tape, window +-w (cd, worse side, from dead astern)")
        for w, done in stern:
            d = dict(zip(both, done()))
            arc = [d[a] for a in both if abs(a) <= 62.5]
            arc_mm, chord_mm = sizes(2 * w)
            r = dict(half_window=w, window_arc_mm=round(arc_mm, 1), window_chord_mm=round(chord_mm, 1),
                     least=min(arc), limit=float(np.mean(arc)) / 8,
                     cd={f"{a:g}": max(d[a], d[-a]) for a in AZ_STERN if a >= 45})
            out["stern"].append(r)
            print(f"+-{w:<5g} ({arc_mm:4.1f} mm along the tube, {chord_mm:4.1f} mm across): least {r['least']:5.2f}, "
                  f"limit {r['limit']:.2f} | " + " ".join(f"{a}: {v:.2f}" for a, v in r["cd"].items() if float(a) >= 60), flush=True)
        print("\nSidelights, clear tube, opaque tape, window 0..e on the light's own side (cd, from dead ahead, - = wrong side)")
        for e, col, sg, done in bow:
            d = dict(zip(AZ_BOW, done()))
            arc = [d[a] for a in AZ_BOW if 0 <= a <= 107.5]
            arc_mm, chord_mm = sizes(e)
            r = dict(colour=col, window_to=e, window_arc_mm=round(arc_mm, 1), least=min(arc), limit=float(np.mean(arc)) / 8,
                     cd={f"{a:g}": v for a, v in d.items()})
            out["bow"].append(r)
            print(f"{col:5s} 0..{e:<4g} ({arc_mm:4.1f} mm): least {r['least']:5.2f}, limit {r['limit']:.2f} | " +
                  " ".join(f"{a:g}: {d[a]:.2f}" for a in (-10, -3, 0, 3, 107.5, 112.5, 117.5, 125)), flush=True)
        ex.shutdown()
        rec.phase("write")
        rnd = lambda x: {k: rnd(v) for k, v in x.items()} if isinstance(x, dict) else round(float(x), 2) if isinstance(x, (float, np.floating)) else x
        json.dump({k: [rnd(r) for r in v] for k, v in out.items()}, open(os.path.join(HERE, "results_tape.json"), "w"), indent=1)
