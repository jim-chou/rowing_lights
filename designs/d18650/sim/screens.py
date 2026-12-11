"""Tape on the outside of the tube and black fins: how well they cut the lights off at the edge of their sectors.

Uses the report's light model (common/optics/sidelight_cylinder_model.py) with the board's LEDs. The tube is
taped except for a clear window, the tape and fins are black, and the tube's ends are covered. Angles on the
tube are from the board's LED edge. Figures are cd: red and green at 30 C outside, dimmest grade; white at
90 lm per face, the dimmest group. "limit" is 12.5 % of the sector's average (ISO 19009, 5.2.1).

Run: ../../../.venv/Scripts/python.exe -I screens.py      (about 3 minutes; prints, writes results_screens.json)
"""
import sys

if __name__ == "__main__" and {"-h", "--help"} & set(sys.argv[1:]):
    print(__doc__)
    sys.exit()
if __name__ == "__main__" and sys.argv[1:]:
    sys.exit("unknown option (see --help)")

import json
import math
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "common", "optics"))
import sidelight_cylinder_model as M  # noqa: E402

M.load("d18650/combined")
# wall: light passed, reflected back, share scattered fully, width of the forward lobe (deg)
WALLS = {"75 %, forward (reference)": (.75, .21, 0, 42), "75 %, full diffuser": (.75, .21, 1, 0),
         "85 %, light frost": (.85, .12, 0, 12), "90 %, nearly clear": (.90, .08, 0, 8)}
FLUX = dict(red=M.FLUX_RED_REPORT * .654, green=M.FLUX_GREEN_DS * .987, white=90.0)


def unit(a):
    return np.array([-math.cos(math.radians(a)), math.sin(math.radians(a))])


def screens(window, fins):
    """window: (from, to) left clear, deg. fins: (angle on the tube, direction it points, length mm)."""
    def vis(hit, side, omega, R):
        ph = np.degrees(np.arctan2(hit[:, 1], -hit[:, 0]))
        v = np.repeat((side & (ph >= window[0]) & (ph <= window[1]))[:, None].astype(float), len(omega), 1)
        u = omega[:, :2] / np.linalg.norm(omega[:, :2], axis=1)[:, None]
        for az, direction, length in fins:
            f, q = unit(direction), R * unit(az) - hit[:, :2]
            den = u[:, 0] * f[1] - u[:, 1] * f[0]
            with np.errstate(divide="ignore", invalid="ignore"):
                t = (q[:, 0] * f[1] - q[:, 1] * f[0])[:, None] / den
                s = (q[:, 0][:, None] * u[:, 1] - q[:, 1][:, None] * u[:, 0]) / den
            v[(t > 1e-6) & (s >= -.02) & (s <= length)] = 0
        return v
    return vis


def light(colour, angles, wall, vis):
    """cd at each angle from the LED edge, + = starboard."""
    leds, sides, n = dict(red=(M.RED, (-1,), 4000), green=(M.GREEN, (1,), 16000), white=(M.WHITE, (1, -1), 5000))[colour]
    T, Rw, s, sigma = WALLS[wall]
    om = M.view_dirs(1, -1, angles, 0)
    return sum(FLUX[colour] * np.mean([M.trace(leds, side, T, Rw, s, sigma, om, n_per=n, battery=True, seed=k, vis=vis)[0]
                                       for k in (1, 2, 3)], axis=0) for side in sides)


if __name__ == "__main__":
    out = dict(stern=[], bow=[])
    az = [0, 15, 30, 45, 60, 62.5, 67.5, 72.5, 80, 90, 100, 120, 150, 180]
    both = sorted(set(az + [-a for a in az]))
    print("Stern, from dead astern (the worse side at each angle)")
    for wall in WALLS:
        for w, fin in ((180, 0), (67.5, 0), (45, 0), (45, 20), (30, 0), (30, 20)):
            d = dict(zip(both, light("white", both, wall, screens((-w, w), [(w, 70, fin), (-w, -70, fin)] if fin else []))))
            arc = [d[a] for a in both if abs(a) <= 62.5]
            r = dict(wall=wall, window=w, fin_mm=fin, least=min(arc), limit=float(np.mean(arc)) / 8,
                     cd={f"{a:g}": max(d[a], d[-a]) for a in az if a > 62.5})
            out["stern"].append(r)
            print(f"{wall:26s} clear +-{w:<5g} fins {fin:2d} mm: least {r['least']:5.2f}, limit {r['limit']:.2f} | " +
                  " ".join(f"{a}: {v:.2f}" for a, v in r["cd"].items()), flush=True)
    az = [-60, -30, -20, -10, -5, -3, 0, 5, 10, 22.5, 45, 67.5, 90, 107.5, 112.5, 117.5, 125, 140]
    print("\nSidelights, from dead ahead (- = the wrong side)")
    for wall in WALLS:
        for colour, sg in (("red", -1), ("green", 1)):
            for w, fin in ((180, 0), (90, 20), (90, 40), (90, 80)):
                # fins: one on the centreline ahead, one at the window's aft edge (25 mm, pointing 112 deg)
                f = [(0, 0, fin), (sg * w, sg * 112, 25)] if fin else []
                d = dict(zip(az, light(colour, [sg * a for a in az], wall, screens(tuple(sorted((0, sg * w))) if fin else (-180, 180), f))))
                arc = [d[a] for a in az if 0 <= a <= 107.5]
                r = dict(wall=wall, colour=colour, window=w, fin_mm=fin, least=min(arc), most=max(arc),
                         limit=float(np.mean(arc)) / 8, cd={f"{a:g}": v for a, v in d.items()})
                out["bow"].append(r)
                print(f"{wall:26s} {colour:5s} centre fin {fin:2d} mm: least {r['least']:5.2f}, limit {r['limit']:.2f} | " +
                      " ".join(f"{a:g}: {d[a]:.2f}" for a in (-30, -20, -10, -5, -3, 0, 112.5, 117.5, 125)), flush=True)
    rnd = lambda x: {k: rnd(v) for k, v in x.items()} if isinstance(x, dict) else round(float(x), 2) if isinstance(x, (float, np.floating)) else x
    json.dump({k: [rnd(r) for r in v] for k, v in out.items()}, open(os.path.join(HERE, "results_screens.json"), "w"), indent=1)
