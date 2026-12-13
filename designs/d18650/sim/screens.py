"""Tape on the outside of the tube and black fins: how well they cut the lights off at the edge of their sectors.

Uses the report's light model (common/optics/sidelight_cylinder_model.py) with the board's LEDs. The tube is
taped except for a clear window, the tape and fins are black, and the tube's ends are covered. Angles on the
tube are from the board's LED edge. Figures are cd: red and green at 30 C outside, dimmest grade; white at
90 lm per face, the dimmest group. "limit" is 12.5 % of the sector's average (ISO 19009, 5.2.1).

Run: ../../../.venv/Scripts/python.exe -I screens.py      (about 5 s; prints, writes results_screens.json)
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

import json
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")   # the workers run side by side; numpy's own threads would fight them
from concurrent.futures import ProcessPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "common", "optics"))
import sidelight_cylinder_model as M  # noqa: E402

M.load("d18650/combined")
# wall: light passed, reflected back, share scattered fully, width of the forward lobe (deg)
WALLS = {"75 %, forward (reference)": (.75, .21, 0, 42), "75 %, full diffuser": (.75, .21, 1, 0),
         "85 %, light frost": (.85, .12, 0, 12), "90 %, nearly clear": (.90, .08, 0, 8)}
FLUX = dict(red=M.FLUX_RED_REPORT * .654, green=M.FLUX_GREEN_DS * .987, white=90.0)
SEEDS = tuple(range(1, 13))     # 12 batches of rays per face: each figure varies about 1 to 2 % between sets of seeds


screens = M.Screens    # window: (from, to) left clear, deg. fins: (angle on the tube, direction it points, length mm)


SETS = dict(red=(M.RED, (-1,), 4000), green=(M.GREEN, (1,), 16000), white=(M.WHITE, (1, -1), 5000))


def batch(a):
    """One batch of rays for one face: a = (colour, side, angles, wall, vis, seed)."""
    colour, side, angles, wall, vis, k = a
    leds, _, n = SETS[colour]
    T, Rw, s, sigma = WALLS[wall]
    om = M.view_dirs(1, -1, angles, 0)
    return M.trace(leds, side, T, Rw, s, sigma, om, n_per=n, battery=True, seed=k, vis=vis)[0]


def light(colour, angles, wall, vis, ex=None):
    """cd at each angle from the LED edge, + = starboard. With ex (a process pool) it returns a function
    that gives the result, so that many lights can be traced side by side."""
    sides = SETS[colour][1]
    jobs = [(colour, side, angles, wall, vis, k) for side in sides for k in SEEDS]
    runs = ex.map(batch, jobs) if ex else map(batch, jobs)

    def done(runs=runs):
        runs = list(runs)
        return sum(FLUX[colour] * np.mean(runs[i * len(SEEDS):(i + 1) * len(SEEDS)], axis=0) for i in range(len(sides)))
    return done if ex else done()


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        workers = min(12, os.cpu_count() or 1)
        rec.work["workers"] = workers
        rec.phase("trace")
        ex = ProcessPoolExecutor(workers)
        out = dict(stern=[], bow=[])
        az = [0, 15, 30, 45, 60, 62.5, 67.5, 72.5, 80, 90, 100, 120, 150, 180]
        both = sorted(set(az + [-a for a in az]))
        # every light is queued first, so that all of them are traced side by side; the results are read in order
        stern = [(wall, w, fin, light("white", both, wall, screens((-w, w), [(w, 70, fin), (-w, -70, fin)] if fin else []), ex))
                 for wall in WALLS for w, fin in ((180, 0), (67.5, 0), (45, 0), (45, 20), (30, 0), (30, 20))]
        az_bow = [-60, -30, -20, -10, -5, -3, 0, 5, 10, 22.5, 45, 67.5, 90, 107.5, 112.5, 117.5, 125, 140]
        bow = []
        for wall in WALLS:
            for colour, sg in (("red", -1), ("green", 1)):
                for w, fin in ((180, 0), (90, 20), (90, 40), (90, 80)):
                    # fins: one on the centreline ahead, one at the window's aft edge (25 mm, pointing 112 deg)
                    f = [(0, 0, fin), (sg * w, sg * 112, 25)] if fin else []
                    bow.append((wall, colour, w, fin, light(colour, [sg * a for a in az_bow], wall,
                                                            screens(tuple(sorted((0, sg * w))) if fin else (-180, 180), f), ex)))
        rec.work["stern_cases"] = len(stern)
        rec.work["bow_cases"] = len(bow)
        print("Stern, from dead astern (the worse side at each angle)")
        for wall, w, fin, done in stern:
            d = dict(zip(both, done()))
            arc = [d[a] for a in both if abs(a) <= 62.5]
            r = dict(wall=wall, window=w, fin_mm=fin, least=min(arc), limit=float(np.mean(arc)) / 8,
                     cd={f"{a:g}": max(d[a], d[-a]) for a in az if a > 62.5})
            out["stern"].append(r)
            print(f"{wall:26s} clear +-{w:<5g} fins {fin:2d} mm: least {r['least']:5.2f}, limit {r['limit']:.2f} | " +
                  " ".join(f"{a}: {v:.2f}" for a, v in r["cd"].items()), flush=True)
        print("\nSidelights, from dead ahead (- = the wrong side)")
        for wall, colour, w, fin, done in bow:
            d = dict(zip(az_bow, done()))
            arc = [d[a] for a in az_bow if 0 <= a <= 107.5]
            r = dict(wall=wall, colour=colour, window=w, fin_mm=fin, least=min(arc), most=max(arc),
                     limit=float(np.mean(arc)) / 8, cd={f"{a:g}": v for a, v in d.items()})
            out["bow"].append(r)
            print(f"{wall:26s} {colour:5s} centre fin {fin:2d} mm: least {r['least']:5.2f}, limit {r['limit']:.2f} | " +
                  " ".join(f"{a:g}: {d[a]:.2f}" for a in (-30, -20, -10, -5, -3, 0, 112.5, 117.5, 125)), flush=True)
        ex.shutdown()
        rec.phase("write")
        rnd = lambda x: {k: rnd(v) for k, v in x.items()} if isinstance(x, dict) else round(float(x), 2) if isinstance(x, (float, np.floating)) else x
        json.dump({k: [rnd(r) for r in v] for k, v in out.items()}, open(os.path.join(HERE, "results_screens.json"), "w"), indent=1)
