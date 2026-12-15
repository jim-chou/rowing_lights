"""Simulate the powerOnly board's 12 V converter (U4, TPS55340): loop stability, start-up, load step, run time.

Three parts, each written to results_boost.json beside this script:

  loop      Small-signal loop gain from the datasheet's own equations (SLVSBD4E, equations 4-6 and 27-31), for
            several cell voltages, loads, output capacitances and compensation values. Gives the crossover
            frequency and the phase margin.
  switching ngspice (KiCad's ngspice.dll, through common/sim/ngs.py) with the generated model
            kicad/models/spice/TPS55340_generated.lib: start-up into the load, then a load step up and down.
  runtime   Hours from two cells, from the NCR18650GA open-circuit curve in designs/RowKraft/sim/runtime_model.py
            and a loss sum for the converter (switch, inductor, diode, switching edges, control current).

The 12 V light is taken as a constant power: most USCG-certified 12 V LED lights hold their current or power.
Read the run times as +/-15 %. The converter's losses are calculated, not measured.

  .venv/Scripts/python.exe designs/powerOnly/sim/boost.py
  .venv/Scripts/python.exe designs/powerOnly/sim/boost.py --skip-switching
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
    ap.add_argument("--skip-switching", action="store_true", help="leave out the ngspice runs (keeps their old results)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if __name__ == "__main__":
    sys.path.insert(0, os.path.join(ROOT, "common"))
    import perflog  # noqa: E402
    ARGS = perflog.parse(_parse_args, __file__, VERSION)

import importlib.util  # noqa: E402

import numpy as np  # noqa: E402

VOUT, VREF, GEA, REA, RS, RF, L = 1.229 * (1 + 88.7 / 10), 1.229, 440e-6, 10e6, 0.015, 78.7e3, 10e-6
FSW = 1000 * (57500 / (RF / 1000)) ** (1 / 1.03)
RDS, DCR, VD = 0.060, 0.068, 0.38            # switch at 3 V, L2 (FXL0630-100-M, maximum), D1 at about 1 A
R_PATH = 0.050 + 0.020 + 0.005               # half of (PTC + protector), the switch and the copper; two cells share


def duty(vin, iout):
    """Duty ratio and mean inductor current in continuous conduction, with the resistive drops."""
    d = 1 - vin / (VOUT + VD)
    for _ in range(60):
        il = iout / (1 - d)
        d = 1 - (vin - il * (DCR + d * RDS)) / (VOUT + VD)
    return d, iout / (1 - d)


def loop(vin, iout, cout, rc, cc):
    """(crossover Hz, phase margin in degrees) of the voltage loop."""
    d, _ = duty(vin, iout)
    ro, m = VOUT / iout, 1 - d
    s = 2j * np.pi * np.logspace(1.5, 5.3, 4000)
    sn = vin / L * RS
    se = (0.32 / RF) / (16 * m * 6e-12) + 0.5e-6 / 6e-12
    he = 1 / (1 + s * ((1 + se / sn) * m - 0.5) / FSW + s ** 2 / (np.pi * FSW) ** 2)
    power = ro * m / (2 * RS) * (1 - s * L / (ro * m ** 2)) / (1 + s * ro * cout / 2) * he
    ea = GEA * REA * (1 + s * rc * cc) / (1 + s * (REA + rc) * cc)
    t = power * ea * VREF / VOUT
    mag, ph = np.abs(t), np.unwrap(np.angle(t))
    i = int(np.argmax(mag < 1))
    return round(float(s[i].imag / 2 / np.pi)), round(180 + float(np.degrees(ph[i])), 1)


def switching(vcell, load, step, rc, cc, cout):
    """Start-up into `load` amps, then a step to `step` amps and back, in ngspice.

    The 15 ns longest time step matters: at 60 ns the on-time is cut off coarsely and the ripple comes out 7 times too big."""
    sys.path.insert(0, os.path.join(ROOT, "common", "sim"))
    import ngs
    lib = os.path.join(HERE, "..", "board", "kicad", "models", "spice", "TPS55340_generated.lib").replace(os.sep, "/")
    ss54 = os.path.join(ROOT, "common", "models", "spice", "SS54_generated.lib").replace(os.sep, "/")
    t1, t2, t3 = 14e-3, 17e-3, 20e-3
    ngs.cmd("destroy all")
    ngs.LOG.clear()
    ngs.circ(f"""powerOnly boost
.include {lib}
.include {ss54}
Vc cell 0 PULSE(0 {vcell} 0.1m 20u 1u 1 2)
Rp cell vsw {R_PATH}
Cin vsw ci 28u
Rci ci 0 5m
L2 vsw lx {L}
Rl lx sw {DCR}
D1 sw out SS54_GEN
Cout out co {cout}
Rco co 0 3m
Xu sw vsw vsw ss 0 0 comp fb freq 0 0 TPS55340_GEN RF={RF}
Rf freq 0 {RF}
Css ss 0 47n
Rc comp cz {rc}
Cc cz 0 {cc}
R13 out fb 88.7k
R14 fb 0 10k
Bl out 0 I = V(out) > 8 ? V(st) : V(st)*V(out)/8
Vst st 0 PWL(0 {load} {t1} {load} {t1 + 2e-5} {step} {t2} {step} {t2 + 2e-5} {load})
.options reltol=0.003 method=gear
.tran 100n {t3} 0 15n""")
    ngs.cmd("run")
    v = {k: np.array(ngs.vec(k)) for k in ("time", "v(out)", "l2#branch", "v(comp)")} if hasattr(ngs, "vec") else vectors(ngs)
    t, vo, il = v["time"], v["v(out)"], v["l2#branch"]
    if t[-1] < 0.99 * t3:
        sys.exit("ngspice stopped early: " + " | ".join(ngs.LOG[-6:]))
    w = lambda a, b: (t > a) & (t < b)  # noqa: E731
    reach = t[np.argmax(vo > 0.97 * VOUT)]
    r = {"cell_V": vcell, "load_A": load, "step_A": step,
         "start_ms": round(float(reach) * 1e3 - 0.1, 1), "start_peak_V": round(float(vo[w(0, t1)].max()), 2),
         "start_peak_inductor_A": round(float(il[w(0, t1)].max()), 2),
         "vout_V": round(float(np.trapezoid(vo[w(t1 - 1e-3, t1)], t[w(t1 - 1e-3, t1)]) / 1e-3), 3),
         "ripple_mV": round(float(np.ptp(vo[w(t1 - 2e-4, t1)])) * 1e3), "step_low_V": round(float(vo[w(t1, t2)].min()), 2),
         "step_high_V": round(float(vo[w(t2, t3)].max()), 2),
         "end_ripple_mV": round(float(np.ptp(vo[w(t3 - 2e-4, t3)])) * 1e3),
         "peak_inductor_A": round(float(il[w(t1, t2)].max()), 2)}
    return r


def vectors(ngs):
    """Read the last run's vectors through ngspice's shared-library call."""
    import ctypes

    class Vec(ctypes.Structure):
        _fields_ = [("name", ctypes.c_char_p), ("type", ctypes.c_int), ("flags", ctypes.c_short),
                    ("real", ctypes.POINTER(ctypes.c_double)), ("comp", ctypes.c_void_p), ("length", ctypes.c_int)]
    f = ngs.dll.ngGet_Vec_Info
    f.restype, f.argtypes = ctypes.POINTER(Vec), [ctypes.c_char_p]
    out = {}
    for k in ("time", "v(out)", "l2#branch", "v(comp)"):
        p = f(k.replace("v(", "").replace(")", "").encode())
        if not p:
            sys.exit(f"ngspice has no {k}: " + " | ".join(ngs.LOG[-12:]))
        out[k] = np.ctypeslib.as_array(p.contents.real, (p.contents.length,)).copy()
    return out


def losses(vin, pout):
    """Converter input power for pout watts at its 12 V output."""
    iout = pout / VOUT
    d, il = duty(vin, iout)
    edge = 0.5 * (VOUT + VD) * il * 15e-9 * FSW + 0.5 * 350e-12 * VOUT ** 2 * FSW    # 15 ns of edges assumed
    return pout + il ** 2 * (DCR + d * RDS) + iout * VD + edge + 0.05 + vin * 1.5e-3   # 50 mW of core loss assumed


def runtime(pout, cells, cap_ah=3.35, vmin=2.8):
    """(hours, mean efficiency cell to 12 V, highest cell current) down to vmin at the converter."""
    spec = importlib.util.spec_from_file_location("rk", os.path.join(ROOT, "designs", "RowKraft", "sim", "runtime_model.py"))
    rk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rk)
    r = (0.045 + 0.050 + 0.045) / cells + 0.025          # cell, PTC, protector in parallel; switch and copper
    used, h, ein, imax, dt = 0.0, 0.0, 0.0, 0.0, 1 / 120
    while used < cap_ah * cells:
        vo, i = rk.ocv(100 * used / (cap_ah * cells)), 0.5
        for _ in range(40):
            v = max(vo - i * r, 1.5)
            i = 0.5 * i + 0.5 * losses(v, pout) / v
        if v < vmin:
            break
        used, h, ein, imax = used + i * dt, h + dt, ein + vo * i * dt, max(imax, i / cells)
    return {"load_W": pout, "cells": cells, "hours": round(h, 1), "efficiency": round(pout * h / ein, 3) if ein else None,
            "max_cell_A": round(imax, 2)}


def main(rec):
    path = os.path.join(HERE, "results_boost.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    out = {"vout_V": round(VOUT, 2), "fsw_kHz": round(FSW / 1e3), "loop": [], "switching": old.get("switching", [])}
    for rc, cc in ((2000, 100e-9), (1000, 100e-9), (1000, 220e-9), (680, 220e-9), (1500, 220e-9)):
        worst = None
        for vin in (2.8, 3.0, 3.6, 4.2):
            for io in (0.05, 0.1, 0.2, 0.4, 0.5):
                for co in (20e-6, 30e-6, 50e-6):
                    f, pm = loop(vin, io, co, rc, cc)
                    row = {"Rc": rc, "Cc_nF": round(cc * 1e9), "cell_V": vin, "load_A": io, "cout_uF": round(co * 1e6), "crossover_Hz": f, "margin_deg": pm}
                    worst = row if worst is None or pm < worst["margin_deg"] else worst
        a = loop(3.6, 0.2, 30e-6, rc, cc)
        out["loop"].append({"worst": worst, "typical_3.6V_0.2A_30uF": {"crossover_Hz": a[0], "margin_deg": a[1]}})
        print("loop", rc, round(cc * 1e9), "worst", worst, "typical", a)
    if not ARGS.skip_switching:
        out["switching"] = []
        for vc, lo, st in ((3.0, 0.2, 0.4), (3.6, 0.2, 0.4), (4.2, 0.05, 0.4)):
            r = switching(vc, lo, st, RC, CC, 30e-6)
            out["switching"].append(r)
            print("switching", r)
    out["runtime"] = [runtime(p, n) for p in (1.5, 2.5, 3.5, 5.0) for n in (2, 1)]
    for r in out["runtime"]:
        print("runtime", r)
    rec.work.update(loop_cases=len(out["loop"]) * 60, switching_runs=len(out["switching"]))
    with open(path, "w", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


RC, CC = 1000, 220e-9       # R12 and C13 as fitted

if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as REC:
        main(REC)
