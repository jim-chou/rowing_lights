"""Sidelight brightness of the d18650 board in its tube: every direction the rules cover, several
tube walls, the LED temperature from the heat model, and part-to-part variation.

Light paths come from common/optics/sidelight_cylinder_model.py (Monte Carlo, this board's LED
positions); LED temperatures from results_thermal.json (run thermal.py first).

Run: ../../../.venv/Scripts/python.exe -I brightness.py           (about 10 s; writes results_brightness.json)
     ... brightness.py --reuse                                    (keep the traced light paths, redo the rest)
     ... brightness.py --plot out.png                             (also draws intensity against angle)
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
    ap.add_argument("--reuse", action="store_true", help="keep the traced light paths, redo the rest")
    ap.add_argument("--plot", default=None, metavar="PNG", help="also draw intensity against angle to PNG")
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
OUT = os.path.join(HERE, "results_brightness.json")
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "common", "optics"))
import sidelight_cylinder_model as M

M.load("d18650/combined")
I2NM, I1NM = 4.3, 0.9
AZ = [-90, -60, -30, -10, -3, 0, 5, 10, 22.5, 45, 67.5, 90, 107.5, 112.5, 117.5]   # + = the light's own side
EL = [0, 5, -5, 7.5, -7.5, 25, -25]
MATS = [("T85", .85, .12), ("T75", .75, .21), ("T65", .65, .31), ("T50", .50, .45), ("T35", .35, .57), ("T20", .20, .70)]
DIFF = [("full diffuser", 1.0, 0), ("lobe 42", 0.0, 42), ("lobe 30", 0.0, 30), ("lobe 18", 0.0, 18)]
REF = "T75 lobe 42"            # the wall the design was sized for: 75 %, scattering mostly forward
WALLS = (REF, "T75 lobe 30", "T75 lobe 18", "T75 full diffuser", "T65 full diffuser", "T50 full diffuser", "T35 full diffuser")

# Relative red light against junction temperature: exp(-(T - 25) / T0). The TUOZHAN curve (1.0 at 30 C,
# 0.75 at 60 C) and Lumileds' AlInGaP note (half the light after 75 C) both give T0 of 100 to 120.
T0_RED, T0_LO, T0_HI = 115.0, 95.0, 150.0
K_GREEN = 0.0003               # per K, OSRAM LV CRBP.01 (0.97 at 140 C)


SEEDS = range(1, 7)      # six small batches per wall: less memory, and their spread gives the noise


def batch(a):
    """One batch of rays: a = ((colour, wall name, T, Rw, s, sigma), seed)."""
    (col, name, T, Rw, s, sg), k = a
    leds, side = (M.RED, -1) if col == "red" else (M.GREEN, 1)
    om = np.vstack([M.view_dirs(side, -1, AZ, e) for e in EL])
    n = 4000 if col == "red" else 16000
    return M.trace(leds, side, T, Rw, s, sg, om, n_per=n, battery=col == "green", seed=k)


def one(a, runs=None):
    """The six batches of one wall and colour put together (traced here if runs is not given)."""
    col, name = a[:2]
    runs = runs or [batch((a, k)) for k in SEEDS]
    I = np.array([r[0] for r in runs])
    noise = float((I.std(axis=0, ddof=1) / 6 ** 0.5 / I.mean(axis=0))[:len(AZ)].max())
    return col, name, I.mean(axis=0).reshape(len(EL), len(AZ)).round(5).tolist(), round(float(np.mean([r[1] for r in runs])), 3), noise


def red_temp(Tj, T0=T0_RED):
    return np.exp(-(Tj - 25.0) / T0)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(os.path.join(HERE, "results_thermal.json"))
        rec.work["reuse"] = _ARGS.reuse
        rec.phase("load")
        th = json.load(open(os.path.join(HERE, "results_thermal.json")))
        if _ARGS.reuse:
            rec.add_file(OUT)
            tr = json.load(open(OUT))["per_lumen"]
        else:
            rec.phase("trace")
            jobs = [(c, f"{m} {d}", T, R, s, sg) for c in ("red", "green") for m, T, R in MATS for d, s, sg in DIFF]
            workers = min(12, os.cpu_count() or 1)
            rec.work["jobs"] = len(jobs) * len(SEEDS)
            rec.work["workers"] = workers
            tr = {"red": {}, "green": {}}
            with ProcessPoolExecutor(workers) as ex:
                runs = list(ex.map(batch, [(j, k) for j in jobs for k in SEEDS]))
            for i, j in enumerate(jobs):
                c, n, I, esc, noise = one(j, runs[i * len(SEEDS):(i + 1) * len(SEEDS)])
                tr[c][n] = dict(cd_per_lm=I, escaped=esc, noise=round(noise, 4))
            print(f"largest random error at 0 elevation: {max(v['noise'] for c in tr.values() for v in c.values()):.1%}")
        res = dict(note="cd_per_lm: rows are elevations, columns azimuths. red/green tables are cd at 0 elevation.",
                   azimuth=AZ, elevation=EL, per_lumen=tr)
        i0 = AZ.index(0)
        F = dict(red=M.FLUX_RED_REPORT, green=M.FLUX_GREEN_DS)

        print(f"Cold (25 C junction) flux: red {F['red']:.1f} lm, green {F['green']:.1f} lm, dimmest grades")
        print(f"{'wall':20s} | red 0 el: " + " ".join(f"{a:6g}" for a in AZ) + " | escaped")
        for n in tr["red"]:
            for c in ("red", "green"):
                I = np.array(tr[c][n]["cd_per_lm"]) * F[c]
                print(f"{n:20s} {c:5s} " + " ".join(f"{v:6.2f}" for v in I[0]) + f" | {tr[c][n]['escaped']:.2f}")
        res["reference_wall"] = REF
        arc = [AZ.index(a) for a in AZ if 0 <= a <= 107.5]
        print("\nUp and down: least light anywhere from 0 to 107.5 deg, as a share of the level value dead ahead:")
        res["vertical"] = {}
        for n in WALLS:
            I = np.array(tr["red"][n]["cd_per_lm"])
            v = {f"{e:g}": round(float(min(I[EL.index(e)][arc].min(), I[EL.index(-e)][arc].min()) / I[0][i0]), 2) for e in (5, 7.5, 25)}
            res["vertical"][n] = v
            print(f"{n:20s} +-5: {v['5']:.0%}  +-7.5: {v['7.5']:.0%}  +-25: {v['25']:.0%}")

        # Dimmest grade, dead ahead, against outside temperature
        print("\nRed dead ahead, dimmest grade, cd:")
        tab = {}
        for sc in th["nav"]:
            for ta, r in th["nav"][sc].items():
                k = red_temp(r["red_Tj_mean"])
                tab.setdefault(sc, {})[ta] = dict(Tj=r["red_Tj_mean"], light_left=round(float(k), 3),
                                                  cd={n: round(F["red"] * k * tr["red"][n]["cd_per_lm"][0][i0], 2) for n in tr["red"]})
                print(f"{sc:22s} {ta:>3s} C: Tj {r['red_Tj_mean']:.0f} C, light {k:.0%}, " +
                      ", ".join(f"{n} {tab[sc][ta]['cd'][n]}" for n in WALLS))
        res["red_dead_ahead"] = tab

        # Part-to-part variation
        rec.phase("variation")
        rng = np.random.default_rng(3)
        N = 200000
        rec.work["mc_samples"] = N
        grade = rng.uniform(16, 24, N)                           # one reel grade per board, lm at 150 mA
        droop = rng.uniform(1.00, 1.15, N)                       # light at 55 mA against a straight line from 150 mA
        meas = rng.normal(1, 0.035, N)                           # maker's flux measurement
        cur = rng.normal(1, 0.02, N) * rng.normal(1, 0.004, N)   # driver reference and sense resistors
        T0 = rng.triangular(T0_LO, T0_RED, T0_HI, N)
        optic = rng.normal(1, 0.05, N)                           # board reflectance, tube diameter, model
        rise = rng.triangular(0.8, 1.0, 1.2, N)                  # spread of the heat model's temperature rise
        flux = 12 * grade * 55.5 / 150 * droop * meas * cur * optic
        res["variation"] = {}
        print("\nShare of boards at or above 4.3 cd red dead ahead (5th / 50th / 95th percentile cd):")
        for sc in ("still air", "3 m/s wind"):
            for ta in ("10", "25", "35", "43"):
                Tj = float(ta) + (th["nav"][sc][ta]["red_Tj_mean"] - float(ta)) * rise
                lm = flux * np.exp(-(Tj - 25) / T0)
                for n in WALLS:
                    cd = lm * tr["red"][n]["cd_per_lm"][0][i0]
                    q = np.percentile(cd, (5, 50, 95))
                    need = I2NM / q[0]
                    res["variation"].setdefault(sc, {}).setdefault(ta, {})[n] = dict(
                        share_2nm=round(float((cd >= I2NM).mean()), 3), share_1nm=round(float((cd >= I1NM).mean()), 4),
                        p5=round(q[0], 2), p50=round(q[1], 2), p95=round(q[2], 2), light_needed_for_p5=round(need, 2))
                    print(f"{sc:11s} {ta:>2s} C {n:18s} {(cd >= I2NM).mean():5.0%}  ({q[0]:.2f} / {q[1]:.2f} / {q[2]:.2f}), needs x{need:.2f} for 95 % of boards")
        rec.phase("write")
        json.dump(res, open(OUT, "w"), indent=1)

        if _ARGS.plot:
            rec.phase("plot")
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            k = red_temp(th["nav"]["still air"]["25"]["red_Tj_mean"])
            fig, ax = plt.subplots(figsize=(7.5, 4.2), layout="constrained")
            for n, ls in ((REF, "-"), ("T65 full diffuser", "--"), ("T35 full diffuser", ":")):
                ax.plot(AZ, np.array(tr["red"][n]["cd_per_lm"][0]) * F["red"] * k, "r" + ls, label=f"red, {n}")
                ax.plot(AZ, np.array(tr["green"][n]["cd_per_lm"][0]) * F["green"], "g" + ls, label=f"green, {n}")
            ax.axhline(I2NM, color="k", lw=0.8); ax.text(-88, I2NM + 0.2, "2 nm minimum", fontsize=8)
            ax.axhline(I1NM, color="k", lw=0.8); ax.text(60, I1NM + 0.2, "1 nm minimum", fontsize=8)
            ax.axvspan(0, 112.5, color="0.93"); ax.set_xlabel("degrees from dead ahead, toward the light's own side")
            ax.set_ylabel("cd, dimmest grade, warm"); ax.legend(fontsize=7); ax.set_ylim(0)
            fig.savefig(_ARGS.plot, dpi=130)
