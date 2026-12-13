"""Red and green brightness at full power, with the 8 hour jumper (J3), and at other currents that were studied.

For each setting it solves the heat model (thermal.py) at that setting's LED currents, applies the red LEDs'
loss of light with temperature, and compares green with red through the tube walls traced by brightness.py.
Equal candela do not look equal: red looks brighter than green of the same candela, so green should be about
1.1 to 1.35 times red (the CIE brightness correction, log10 L + F(x, y), for 625-632 nm red and 505 nm green).

Run: ../../../.venv/Scripts/python.exe -I range_levels.py     (about 40 s; prints, writes results_range_levels.json)
Needs thermal_board.npz (thermal_dump.py) and results_brightness.json (brightness.py).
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
sys.path.insert(0, HERE)
import thermal as t  # noqa: E402

# setting: red mA, green mA, cell A
LEVELS = {"full brightness": (111, 66, 0.69), "8 hour jumper": (66, 39, 0.38), "before R17 changed": (111, 78, 0.72),
          "first study, 2 nm": (118.4, 79.2, 0.74), "first study, 1.5 nm": (79.2, 40, 0.43), "first study, 1 nm": (40, 40, 0.26),
          "matched, 2 nm": (118.4, 70, 0.73), "matched, 1.5 nm": (79.2, 50, 0.45), "matched, 1 nm": (40, 30, 0.24)}
WALLS = ("T75 lobe 42", "T75 lobe 30", "T75 lobe 18", "T75 full diffuser")
T0_RED, K_GREEN = 115.0, 0.0003          # as in brightness.py
GREEN_MA = 66                            # green current behind board.json's green flux (R16 || R17 = 3.04 ohm)


def losses(red, green, cell_a):
    """Heat per part, W, scaled from 111 mA red and 78 mA green."""
    r, g, c = red / 111, green / 78, (cell_a / 0.72) ** 2
    p_red, p_grn = red / 2e3 * (1.93 + 0.0025 * red / 2), green / 1e3 * (2.45 + 0.0017 * green)       # W per LED
    q = {d: p_red * 0.70 for d in t.RED} | {d: p_grn * 0.50 for d in t.GREEN}
    q |= dict(U3=0.150 * r, L1=0.030 * r, D34=0.055 * r, R34=0.024, R12=(red / 2e3) ** 2 * 10, R13=(red / 2e3) ** 2 * 10)
    q |= dict(U4=0.065 * g, L2=0.012 * g, D35=0.025 * g, R35=0.010, Q2=0.023 * c, Q6=0.023 * c, U2=0.019 * c)
    q |= dict(R14=0.008, R15=0.005, R16=0.008)                                                        # 0.2 V sense
    if red > 70: q |= dict(R42=0.005, R43=0.004, R17=0.005)
    return q, 12 * p_red * 0.30 + 3 * p_grn * 0.50, 0.065 * cell_a ** 2


def cell_power(red, green):
    """W from the cell, on the basis of the report's 2.6 W at 111 / 78 mA (85 % drivers, 0.2 ohm path)."""
    vr = 12.8 - (111 - red) / 2 * 0.02 + red / 2e3 * 10 + 0.2
    vg = 8.0 - (78 - green) * 0.006
    p = (red * vr + green * vg) / 1e3 / 0.85
    return p + 0.2 * (p / 3.6) ** 2


def solve(a):
    """One heat solve in a worker process: (red mA, green mA, cell A, outside C)."""
    t.losses = lambda mode: losses(*a[:3])
    return t.report(t.Board(), "nav", float(a[3]))[0]


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(os.path.join(HERE, "results_brightness.json"))
        rec.add_file(os.path.join(HERE, "..", "combined", "board.json"))
        rec.add_file(os.path.join(HERE, "thermal_board.npz"))
        jobs = [(*lv, ta) for lv in LEVELS.values() for ta in (10, 25, 43)]
        workers = min(12, os.cpu_count() or 1)
        rec.work["jobs"] = len(jobs)
        rec.work["workers"] = workers
        rec.phase("thermal")
        with ProcessPoolExecutor(workers) as ex:
            heat = dict(zip(jobs, ex.map(solve, jobs)))
        rec.phase("compute")
        br = json.load(open(os.path.join(HERE, "results_brightness.json")))
        flux = json.load(open(os.path.join(HERE, "..", "combined", "board.json"), encoding="utf-8"))["optics"]["flux_lm"]
        az = br["azimuth"]
        arc = [az.index(a) for a in az if 0 <= a <= 112.5]
        out = dict(note="ahead: cd dead ahead, dimmest grades, [red, green]. green_over_red: one value per bearing in azimuth.",
                   azimuth=[az[i] for i in arc], levels={})
        for name, (red, green, cell_a) in LEVELS.items():
            p = cell_power(red, green)
            lv = out["levels"][name] = dict(red_mA=red, green_mA=green, cell_W=round(p, 2), runtime_h=round(11.6 / p, 1))
            print(f"\n{name}: {red:g} / {green:g} mA, {p:.2f} W, {11.6 / p:.1f} h")
            for ta in (10, 25, 43):
                x = heat[(red, green, cell_a, ta)]
                kr, kg = np.exp(-(x["red_Tj_mean"] - 25) / T0_RED), 1 - K_GREEN * (x["green_Tj_mean"] - 25)
                e = lv[str(ta)] = dict(red_Tj=x["red_Tj_mean"], cell=x["cell"], walls={})
                print(f" {ta} C outside: red chips {x['red_Tj_mean']} C, cell {x['cell']} C")
                for w in WALLS:
                    r = np.array(br["per_lumen"]["red"][w]["cd_per_lm"][0])[arc] * flux["red"] * red / 111 * kr
                    g = np.array(br["per_lumen"]["green"][w]["cd_per_lm"][0])[arc] * flux["green"] * green / GREEN_MA * kg
                    e["walls"][w] = dict(ahead=[round(float(r[0]), 2), round(float(g[0]), 2)], green_over_red=[round(float(v), 2) for v in g / r])
                    print(f"   {w:18s} ahead {r[0]:.2f} / {g[0]:.2f} cd, green/red " + " ".join(f"{v:.2f}" for v in g / r))
        rec.phase("write")
        json.dump(out, open(os.path.join(HERE, "results_range_levels.json"), "w"), indent=1)
