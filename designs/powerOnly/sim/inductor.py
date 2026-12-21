"""Peak and RMS current in L1, the power-bank chip's 2.2 uH inductor, against its ratings (needs KiCad's ngspice.dll).

The IP5356M's switches are simulated one by one in steady state: as a boost converter from the cells to 12 V, and as a
buck converter while charging. The duty cycle is adjusted until the wanted load or charge current flows. Every case
runs with typical figures and with the worst ones (L1 20 % low, lowest switching frequency, highest resistances,
highest output voltage). L1 loses inductance with current, down 30 % at its rated saturation current.

Not covered: the chip's soft start, the overshoot of its control loop, and any cycle-by-cycle current limit, which its
datasheet does not give. Results go to results_inductor.json. Exits 1 if a check fails.

  .venv/Scripts/python.exe designs/powerOnly/sim/inductor.py
"""
import argparse
import json
import os
import sys

VERSION = "0.1.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

if __name__ == "__main__":
    sys.path.insert(0, os.path.join(ROOT, "common"))
    import perflog  # noqa: E402
    ARGS = perflog.parse(_parse_args, __file__, VERSION)

import numpy as np  # noqa: E402

sys.path.insert(0, HERE)
from models import run  # noqa: E402

# Ratings of the fitted part, Changjiang FXL0630-2R2-M (JLCPCB's listing of C167218). The DigiKey equivalent, Sumida
# 0630CDMCCDS-2R2MC, is guaranteed 10.5 A at 30 % less inductance and rated 9.3 A for heating.
ISAT, IHEAT = 10.0, 9.3        # the lower of the two parts for each
R_L1 = 0.015                   # both parts, maximum
P_FIXED, R_LOSS = 0.3, 0.045   # losses as in power_path.py: 92 % at 12 V, 1.5 A from 3.7 V (datasheet)
TRIP = 3.2                     # A, each cell's protector, typical

# IP5356M datasheet V1.00: switching frequency, on-resistance of each switch, output voltage
TYP = {"L": 2.2, "f_boost": 330e3, "f_buck": 680e3, "ron": 0.009, "vout": 12.0}
WORST = {"L": 2.2 * 0.8, "f_boost": 280e3, "f_buck": 630e3, "ron": 0.011, "vout": 12.4}

# name, A at the output (the surges from results_power_path.json)
BOOST = [("3 W light", 0.25), ("design limit", 0.4), ("switch-on surge, 3 W light", 0.59),
         ("switch-on surge, 10 W light", 1.42)]
OVERLOAD = {"typ": 1.9, "worst": 2.2}   # the chip's own overcurrent shut-off at 12 V, typical and highest

CIRCUIT = """Vbat vb 0 {vbat}
Rs vb a {rs}
Vm a b 0
* L1: its flux in uVs is V(phi); the current rises faster than the flux as it saturates
Bint 0 phi I = V(b,lx)*1u
Cphi phi 0 1p IC={phi0}
Rphi phi 0 1e15
Bl b lx I = V(phi)/{L}*(1 + {k}*V(phi)*V(phi))
Vg g 0 PULSE(0 1 0 5n 5n {ton} {T})
S1 lx 0 g 0 LOWSW
S2 lx o 0 g HIGHSW
Vo o 0 {vo}
.model LOWSW SW(VT=0.5 VH=0 RON={ron} ROFF=1meg)
.model HIGHSW SW(VT=-0.5 VH=0 RON={ron} ROFF=1meg)
"""


def flux(i, L, k):
    """Flux (uVs) of L1 at current i, from i = phi/L (1 + k phi^2)."""
    r = np.roots([k / L, 0, 1 / L, -i])
    return float(r[np.isreal(r)].real[0])


def simulate(p, vbat, vo, f, amps, charging=False):
    """Steady state with `amps` on average into Vo, or, when charging, into the cells through L1. -> dict"""
    L, T = p["L"], 1 / f
    k = 0.4286 / 3 / (0.875 * ISAT * L) ** 2   # 1/(1+0.4286) = 0.7 of the inductance left at ISAT
    rs = R_LOSS - p["ron"]
    # Hand calculation: the first guess for the duty cycle and the check on the result
    i = amps * vo / vbat
    if charging:
        i = -amps
        d = 1 - (vbat - i * R_LOSS) / vo
    for _ in range(0 if charging else 50):
        d = 1 - (vbat - i * R_LOSS) / vo
        i = amps / (1 - d)
    v_on = vbat - i * R_LOSS
    hand_pp = v_on * d / (L * f * 1e-6)
    hand = {"mean": i, "peak": abs(i) + hand_pp / 2}

    def once(duty):
        n = 120
        w = run(CIRCUIT.format(vbat=vbat, rs=rs, phi0=flux(i - hand_pp / 2, L, k), L=L, k=k, ton=duty * T - 5e-9, T=T,
                               vo=vo, ron=p["ron"]),
                f"{T / 400} {n * T} {(n - 20) * T} {T / 400} uic", ["vm#branch", "vo#branch"])
        t = w["time"]
        span = t[-1] - t[0]
        il, io = w["vm#branch"], w["vo#branch"]
        mean = np.trapezoid(il, t) / span
        half = t > t[0] + span / 2
        drift = np.trapezoid(il[half], t[half]) / (t[half][-1] - t[half][0]) - mean
        return {"got": -mean if charging else np.trapezoid(io, t) / span, "mean": mean, "rms": float(np.sqrt(np.trapezoid(il**2, t) / span)),
                "max": il.max(), "min": il.min(), "drift": drift}

    d0, d1 = d, d + 0.002
    r0, r1 = once(d0), once(d1)
    for _ in range(6):
        if abs(r1["got"] - amps) < 0.003:
            break
        d0, d1, r0 = d1, d1 + (amps - r1["got"]) * (d1 - d0) / (r1["got"] - r0["got"]), r1
        r1 = once(d1)
    r1.update(duty=d1, hand=hand, peak=max(abs(r1["max"]), abs(r1["min"])))
    return r1


def main(rec):
    fails, rows = [], []

    def must(name, ok):
        if not ok:
            fails.append(name)

    def add(name, corner, p, vbat, vo, f, amps, charging=False):
        r = simulate(p, vbat, vo, f, amps, charging)
        row = {"case": name, "corner": corner, "VBAT": vbat, "amps": round(amps, 3), "duty": round(r["duty"], 3),
               "mean_A": round(abs(r["mean"]), 2), "rms_A": round(r["rms"], 2),
               "ripple_pp_A": round(r["max"] - r["min"], 2), "peak_A": round(r["peak"], 2),
               "hand_peak_A": round(r["hand"]["peak"], 2)}
        rows.append(row)
        print(f"{name:30s} {corner:5s} {vbat} V  mean {row['mean_A']:5.2f}  rms {row['rms_A']:5.2f}  "
              f"pp {row['ripple_pp_A']:5.2f}  peak {row['peak_A']:5.2f} A (by hand {row['hand_peak_A']:.2f})", flush=True)
        what = f"{name}, {corner}, {vbat} V"
        must(f"{what}: settled", abs(r["drift"]) < 0.03)
        must(f"{what}: wanted current", abs(r["got"] - amps) < 0.01)
        # The hand figure ignores saturation, so it is only compared where little of the inductance is lost
        if row["peak_A"] < 6:
            must(f"{what}: within 8 % of the hand calculation", abs(row["peak_A"] / row["hand_peak_A"] - 1) < 0.08)
        return row

    for corner, p in (("typ", TYP), ("worst", WORST)):
        for name, amps in BOOST:
            for vbat in (3.0, 3.7, 4.2):
                # The fixed loss is drawn from the output, so that it loads L1 too
                row = add(name, corner, p, vbat, p["vout"], p["f_boost"], amps + P_FIXED / p["vout"])
                must(f"{name}, {corner}, {vbat} V: peak below {ISAT} A", row["peak_A"] < ISAT)
                must(f"{name}, {corner}, {vbat} V: RMS below {IHEAT} A", row["rms_A"] < IHEAT)
        for vbat in (3.0, 3.7, 4.2):
            row = add("overload, at the chip's shut-off", corner, p, vbat, p["vout"], p["f_boost"],
                      OVERLOAD[corner] + P_FIXED / p["vout"])
            row["cells_over_protector_limit"] = bool(row["mean_A"] > 2 * TRIP)
        # Buck from the highest charger voltage tried in power_path.py (more ripple than from less), at the most power_path.py found and the chip's own most
        for name, amps in (("charging, most simulated", 1.45), ("charging, the chip's own limit", 5.0)):
            row = add(name, corner, p, 3.7, 5.25, p["f_buck"], amps, charging=True)
            must(f"{name}, {corner}: peak below {ISAT} A", row["peak_A"] < ISAT)

    # The loss model against the datasheet's 92 % at 12 V, 1.5 A from 3.7 V
    r = simulate(TYP, 3.7, 12.0, TYP["f_boost"], 1.5 + P_FIXED / 12)
    eff = 12 * 1.5 / (3.7 * r["mean"])
    print(f"efficiency at 12 V, 1.5 A from 3.7 V: {100 * eff:.1f} % (datasheet 92 %)")
    must("efficiency within 1.5 points of the datasheet", abs(eff - 0.92) < 0.015)

    out = {"ratings": {"saturation_A": ISAT, "heating_A": IHEAT}, "efficiency_at_1.5A": round(eff, 3), "cases": rows}
    with open(os.path.join(HERE, "results_inductor.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    rec.work.update(cases=len(rows))
    if fails:
        sys.exit("FAILED: " + "; ".join(fails))
    print("all checks pass")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as REC:
        main(REC)
