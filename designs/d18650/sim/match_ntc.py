"""Keeps green matched to red over temperature with one thermistor at the green driver (a study; not on the board).

Red LEDs dim as they warm and green ones hardly do. Here U4's FB pin gets a divider: 10k from FB to GND, and
from the sense resistor to FB 50k (two 100k in parallel) in parallel with 20k (two 10k in series) + a 100k B3950
NTC, the same part as the charger's TH1. A cold NTC raises the sense voltage
(more green current), a warm one lowers it. Solves thermal.py from 30 to 110 F outside and prints the result.

Run: ../../../.venv/Scripts/python.exe -I match_ntc.py     (about 40 s; prints, writes results_match_ntc.json)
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
import range_levels as rl  # noqa: E402

TARGET = 1.25                            # green / red candela that looks equal (estimate, see range_levels.py)
R_LOW, R_PAR, R_SER, R_NTC = 10e3, 50e3, 20e3, 100e3
I_FB = 2e-6                              # U4 FB pin bias, A (datasheet; taken as its largest value)
WALL, NTC_AT = "T75 lobe 42", (20.0, 100.0)     # NTC on the back, beside U4
F_OUT = (30, 50, 70, 90, 110)
# setting: red mA, nominal green mA, cell A, green sense ohm (None: the ideal value is worked out)
CASES = {"board as it is": (111, 66, 0.72, 10 + 2.2), "2 nm": (118.4, 70, 0.73, None),
         "1.5 nm": (79.2, 53, 0.45, None), "1 nm": (40, 30, 0.24, None)}
R_STERN = 1 / (1 / 12.2 + 1 / 15.1)      # the green sense resistor with R9 at 15.1 ohm (10 + 5.1) switched in


def gain(temp, r0=R_NTC, bias=I_FB):
    """Sense voltage over 0.2 V with the NTC at temp (C)."""
    return total(R_SER + r0 * np.exp(3950 * (1 / (temp + 273.15) - 1 / 298.15)), bias)


def total(s, bias=I_FB):
    """The same for s ohm in the NTC branch."""
    return 1 + (1 / R_LOW + bias / 0.2) / (1 / R_PAR + 1 / s)


LOSSES = t.losses


def solve(a):
    """One heat solve in a worker process: (mode, outside F, None or (red mA, green mA, cell A)).

    Gives thermal.report's figures and the temperature at the NTC."""
    mode, f, lv = a
    t.losses = (lambda m: rl.losses(*lv)) if lv else LOSSES
    b = t.Board()
    x, T = t.report(b, mode, (f - 32) / 1.8)
    j, i = int(NTC_AT[1] / b.h), int((NTC_AT[0] - b.x0) / b.h)
    return x, float(T[1, j - 2:j + 2, i - 2:i + 2].mean())


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(os.path.join(HERE, "results_brightness.json"))
        rec.add_file(os.path.join(HERE, "..", "combined", "board.json"))
        rec.add_file(os.path.join(HERE, "thermal_board.npz"))
        jobs = [("stern", f, None) for f in F_OUT] + [("nav", f, c[:3]) for c in CASES.values() for f in F_OUT]
        workers = min(12, os.cpu_count() or 1)
        rec.work["jobs"] = len(jobs)
        rec.work["workers"] = workers
        rec.phase("thermal")
        with ProcessPoolExecutor(workers) as ex:
            heat = dict(zip(jobs, ex.map(solve, jobs)))
        rec.phase("analyse")
        br = json.load(open(os.path.join(HERE, "results_brightness.json")))
        flux = json.load(open(os.path.join(HERE, "..", "combined", "board.json"), encoding="utf-8"))["optics"]["flux_lm"]
        k0 = br["azimuth"].index(0)
        cr, cg = (br["per_lumen"][c][WALL]["cd_per_lm"][0][k0] * flux[c] / i for c, i in (("red", 111), ("green", rl.GREEN_MA)))

        stern = [heat["stern", f, None][1] for f in F_OUT]
        out = dict(outside_F=F_OUT, target=TARGET, cases={}, stern_mA=[round(200 * gain(x) / R_STERN) for x in stern])
        for name, (red, green, cell_a, rs) in CASES.items():
            tn, r, g = [], [], []
            for f in F_OUT:
                x, ntc = heat["nav", f, (red, green, cell_a)]
                tn.append(ntc)
                r.append(cr * red * np.exp(-(x["red_Tj_mean"] - 25) / rl.T0_RED))
                g.append(cg * (1 - rl.K_GREEN * (x["green_Tj_mean"] - 25)))
            tn, r, g = map(np.array, (tn, r, g))
            rs = rs or 200 * float(np.exp(np.log(gain(tn) * g / r).mean())) / TARGET
            ma = 200 * gain(tn) / rs
            fixed = ma[2] * g / r
            c = out["cases"][name] = dict(sense_ohm=round(rs, 2), ntc_C=tn.round(1).tolist(), green_mA=ma.round(1).tolist(),
                                          red_cd=r.round(2).tolist(), green_cd=(ma * g).round(2).tolist(),
                                          ratio=(ma * g / r).round(2).tolist(), ratio_without=fixed.round(2).tolist(),
                                          ntc_open_mA=round(200 * total(1e12) / rs),
                                          ntc_short_mA=round(200 * total(R_SER) / rs))
            print(name, json.dumps(c), flush=True)
            if name == "board as it is":     # how sure: part tolerance and the red LEDs' own loss with heat
                out["tolerance"] = {f"NTC {a:+d}%": (200 * gain(tn, R_NTC * (1 + a / 100)) / rs * g / r).round(2).tolist() for a in (-1, 1)}
                out["tolerance"]["no FB bias"] = (200 * gain(tn, bias=0) / rs * g / r).round(2).tolist()
                for t0 in (95, 150):
                    tj = 25 - rl.T0_RED * np.log(r / (cr * red))
                    r2 = cr * red * np.exp(-(tj - 25) / t0)
                    out["tolerance"][f"red loss constant {t0} K"] = (ma * g / r2 * (r2 / r)[2]).round(2).tolist()
                print("tolerance", json.dumps(out["tolerance"]))
        print("stern mA", out["stern_mA"], " NTC open", round(200 * total(1e12) / R_STERN))
        rec.phase("write")
        json.dump(out, open(os.path.join(HERE, "results_match_ntc.json"), "w"), indent=1)
