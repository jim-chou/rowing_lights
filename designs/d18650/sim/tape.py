"""Opaque tape on a clear tube: which part of the tube to cover so that no light goes outside each light's sector.

The tape may cover only the parts of the tube whose light goes outside the sector; light inside it must stay
untouched. So each tape edge goes where the ray that leaves exactly at the sector's limit crosses the tube
(edge_angle()), and every case is compared with the same tube without tape ("kept").

The tube wall is taken as perfectly clear (no scattering, no glow past the tape's edge), which is the best case for
tape alone; screens.py has the real, translucent walls. There are no fins. Angles on the tube are measured from the
board's LED edge (the edge that faces the bow, or aft for the stern light). The bow light has one window, +-e across
the nose, shared by red (port) and green (starboard); the stern light has one of +-w. The ray model has the tape on a
thin wall at the inside radius. The sizes in mm are for the outside of the real wall, where the tape goes, with the
wall's refraction. Tape length is along the tube, width is around it.

Figures are cd: red and green at 30 C outside, dimmest grade; white at 90 lm per face, the dimmest group. "limit" is
12.5 % of the sector's average (ISO 19009, 5.2.1). The stern sector is 67.5 deg each side of dead astern, the
sidelights 112.5 deg from dead ahead. An aft edge "passes" when the light has the 2 nm minimum (5.4 cd) 5 deg inside
the sector's limit, half of it (2.7 cd) at the limit, and is under "limit" 5 deg past it (COLREG Annex I, 9).

Run: ../../../.venv/Scripts/python.exe -I tape.py      (about 3 s; prints, writes results_tape.json)
"""
import argparse
import os
import sys

VERSION = "1.0.0"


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

R, R_OUT = 28.15, 29.7                       # tube radius inside and outside, mm (56.3 and 59.4 mm measured)
N_WALL = 1.5                                 # refractive index of the wall, assumed (HDPE about 1.54, acrylic 1.49)
TUBE_LEN, CAP = 113.5, 15.9                  # tube length without the cap, and what the opaque cap covers, mm (measured)
S.WALLS["clear"] = (1.0, 0.0, 0, 2)          # all the light passes, none scattered
WALL = "clear"
OFFSETS = (-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5)   # tape edge moved from its calculated place, deg on the tube
LIMIT = dict(stern=67.5, bow=112.5)          # aft limit of the sector, deg from the direction the LED edge faces
AZ_STERN = [0, 15, 30, 45, 60, 62.5, 65, 67.5, 70, 72.5, 75, 80, 90, 120, 180]
AZ_BOW = [-60, -30, -20, -10, -5, -3, 0, 3, 5, 10, 22.5, 45, 67.5, 90, 107.5, 112.5, 117.5, 125, 140]


def led_offset(colour):
    """Distance from the tube's axis to the LED column nearest the LED edge, mm."""
    return max(abs(x - S.M.XC) for x, _ in S.SETS[colour][0])


def edge_angle(x0, theta, wall=True):
    """Where a level ray from an LED x0 off the axis, leaving the tube in direction theta, crosses the tube (deg).

    wall=True: on the outside of the real wall, refracted in it. wall=False: on the model's thin wall."""
    def ray(t0):
        b = x0 * math.sin(t0)                # distance of the ray from the axis; n * r * sin(angle) is constant
        psi = t0 - math.asin(b / R)
        if not wall:
            return psi, t0
        psi += math.asin(b / (N_WALL * R)) - math.asin(b / (N_WALL * R_OUT))
        return psi, psi + math.asin(b / R_OUT)
    lo, hi = 0.0, math.pi
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ray(mid)[1] < math.radians(theta) else (lo, mid)
    return math.degrees(ray(lo)[0])


def tape_size(half):
    """Window and tape, mm on the outside of the tube, for a window of +-half degrees there."""
    round_mm = 2 * math.pi * R_OUT
    win = round_mm * 2 * half / 360
    return dict(half_window_outside=half, window_mm=win, tape_width_mm=round_mm - win, tape_length_mm=TUBE_LEN - CAP)


def case(d, bare, lim):
    """Sector figures from {angle: cd} with the tape and without it."""
    arc = [a for a in d if 0 <= a <= lim - 5]
    avg = float(np.mean([d[a] for a in arc]))
    return dict(least=min(d[a] for a in arc), least_no_tape=min(bare[a] for a in arc), limit=avg / 8,
                kept=min(d[a] / bare[a] for a in arc),
                passes=bool(d[lim - 5] >= 5.4 and d[lim] >= 2.7 and d[lim + 5] <= avg / 8),
                cd={f"{a:g}": v for a, v in d.items()})


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        workers = min(12, os.cpu_count() or 1)
        rec.work["workers"] = workers
        rec.phase("trace")
        ex = ProcessPoolExecutor(workers)
        both = sorted(set(AZ_STERN + [-a for a in AZ_STERN]))
        lights = dict(stern=[("white", both, 1)], bow=[("red", [-a for a in AZ_BOW], -1), ("green", AZ_BOW, 1)])
        x0 = dict(stern=led_offset("white"), bow=led_offset("red"))
        assert led_offset("red") == led_offset("green")
        runs = []
        for name, ls in lights.items():
            edge = edge_angle(x0[name], LIMIT[name], wall=False)
            for colour, az, sg in ls:
                for off in (None,) + OFFSETS:
                    w = 180 if off is None else edge + off
                    runs.append((name, colour, az, sg, off, w, S.light(colour, az, WALL, S.screens((-w, w), []), ex)))
        rec.work["cases"] = len(runs)
        out = {}
        for name in lights:
            size = tape_size(edge_angle(x0[name], LIMIT[name]))
            out[name] = dict(led_offset_mm=x0[name], half_window_model=edge_angle(x0[name], LIMIT[name], wall=False),
                             tape=size, mm_per_deg=2 * math.pi * R_OUT / 360, cases=[])
            print(f"{name}: window +-{size['half_window_outside']:.1f} deg on the outside = {size['window_mm']:.1f} mm; tape "
                  f"{size['tape_width_mm']:.1f} mm around x {size['tape_length_mm']:.1f} mm along (thin-wall model "
                  f"+-{out[name]['half_window_model']:.1f} deg)")
        for name, colour, az, sg, off, w, done in runs:
            d = dict(zip(az, done()))
            # angles from the LED edge, + = the light's own side; the stern light takes the worse side at each angle
            if name == "stern":
                worst = {a: (min if a <= 62.5 else max)(d[a], d[-a]) for a in AZ_STERN}
            else:
                worst = {a: d[sg * a] for a in AZ_BOW}
            if off is None:
                bare = worst
            r = dict(colour=colour, tape=off is not None, edge_moved=off, half_window=w, **case(worst, bare, LIMIT[name]))
            out[name]["cases"].append(r)
            lim = LIMIT[name]
            show = ([-3] if name == "bow" else []) + [0, lim - 5, lim, lim + 5]
            print(f"{colour:5s} {'no tape' if off is None else f'+-{w:.1f} ({off:+d})':12s} kept {r['kept']:.2f} least {r['least']:5.2f} "
                  f"limit {r['limit']:.2f} {'passes' if r['passes'] else '-':6s} | " + " ".join(f"{a:g}: {worst[a]:.2f}" for a in show), flush=True)
        ex.shutdown()
        rec.phase("write")
        rnd = lambda x: ({k: rnd(v) for k, v in x.items()} if isinstance(x, dict) else [rnd(v) for v in x] if isinstance(x, list)
                         else round(float(x), 2) if isinstance(x, (float, np.floating)) else x)
        with open(os.path.join(HERE, "results_tape.json"), "w") as f:
            json.dump(rnd(out), f, indent=1)
