"""Transient SPICE simulation of the d18650 TPS61165 LED drivers against cell voltage.

Usage, from this folder:  python drivers.py cases_drv.json results_drivers.json
The cases run side by side, each worker process with its own copy of ngspice (about 3 minutes for 20 cases).

Question: does LED current hold as the cell falls toward the 3.0 V cutoff, where U3/U4 see about
2.76 V (review/power_paths_2026-12-09.md, below their 3.0 V rated input)?

Power path: cell (Rint) -> holder contacts -> XB5352A (U2) -> copper -> Q2 AO3401A -> VBAT
            -> Q6 AO3401A -> VLED. U2, contacts and copper are lumped in RPATH.
Nav mode   : U3 red: two strings of 6 S2-2835SRTA-150mA, each with a 10 ohm ballast (R12, R13),
             into R14 || R15 || (R42 || R43, through Q9) = 1.79 ohm.  U4 green: 3 OSRAM LV CRBP.01 through Q4 into R16 || (R17 + Q10) = 3.04 ohm.
Stern mode : U4 white: two strings of 4 DURIS E 2835 3000 K, 10 ohm ballast each (R18, R19), through Q5,
             into 3.04 ohm || (R9 5.1 ohm + Q1) = 1.91 ohm. Red off.
8 hour jumper (J3 on 2-3, case parameter eight): Q9 and Q10 off, so red has R14 || R15 = 3.04 ohm, green R16 = 5.1 ohm
             and white 5.1 || 5.14 = 2.56 ohm.
TPS61165 behavioural model as common/sim/drivers.py (SLVS790E): 1.2 MHz peak-current mode, Gea 320 uS,
VREF 200 mV, Dmax, switch RON, current limit ILIM, UVLO 2.2 V falling / 2.27 V rising (2.5 V max).
Datasheet (SLVS790E 7.4): RDS(on) 0.3 typ / 0.6 max at VIN 3.6 V, 0.7 max at 3.0 V, nothing below;
ILIM 0.96 / 1.2 / 1.44 A; Dmax 90 % min, 93 % typ. L = 22 uH FNR5040S220MT (168 mohm),
DSK16 Schottky, Cout 2.2 uF 50 V 0805 (about 1.3 uF at 12-14 V), Cin 10 uF 25 V X5R 0805 (C4, C7;
C15850 since the 2026-12-09 part-line merge, was 4.7 uF; modelled at nominal, as the 4.7 uF was).
Switch-node snubber 10 ohm + 220 pF to GND on each driver (R34/C25 on U3, R35/C26 on U4, added
2026-12-09); case parameter csnub (0 = without).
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
    ap.add_argument("cases_json", metavar="CASES_JSON", help="JSON file of simulation cases")
    ap.add_argument("out_json", metavar="OUT_JSON", help="output JSON file for results")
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
import re
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common", "sim"))
import ngs  # noqa: E402

VT = 0.02585
N_RED, N_GRN, N_WHT = 6, 3, 4
R_BALLAST = 10.0
R_FET = 0.04                             # Q1, Q9, Q10 (AO3400A)


def sense(eight):
    """Sense resistance, ohm: red, green, stern white. eight = the 8 hour jumper is fitted (Q9, Q10 off)."""
    red = 1 / 5.1 + 1 / 7.5 + (0 if eight else 1 / (1 / (1 / 7.5 + 1 / 10) + R_FET))
    green = 1 / 5.1 + (0 if eight else 1 / (7.5 + R_FET))
    return 1 / red, 1 / green, 1 / (green + 1 / (5.1 + R_FET))


def led(name, vf, i, n, rs):
    """Diode fitted to one datasheet point (vf at i) with series resistance rs."""
    return f".model {name} D(IS={i / math.exp((vf - i * rs) / (n * VT)):.4e} N={n} RS={rs} CJO=50p)"


def boost(t, rsense):
    return f"""
* ---- boost {t} ----
Cin_{t} vled 0 10u
Vil_{t} vled l{t}a 0
L_{t} l{t}a l{t}b 22u
RL_{t} l{t}b sw_{t} 0.168
S_{t} sw_{t} 0 gate_{t} 0 SWM
Rsn_{t} sw_{t} sn_{t} 10
Csn_{t} sn_{t} 0 {{CSNUB}}
D_{t} sw_{t} out_{t} DSK16
Co_{t} out_{t} 0 1.3u
Rs_{t} fb_{t} 0 {rsense:.4f}
Bref_{t} ref_{t} 0 V = 0.2*min(1, floor(time/213u + 1)/32)
Gea_{t} 0 comp_{t} cur = max(-100u, min(100u, 320u*(V(ref_{t})-V(fb_{t}))))
Rea_{t} comp_{t} 0 6Meg
Ccomp_{t} comp_{t} 0 220n
Dcl_{t} comp_{t} clamp 0 DCLAMP
Bisn_{t} isn_{t} 0 V = i(Vil_{t}) * V(gate_{t})
Bilim_{t} ilim_{t} 0 V = time < {{TSTART_LIM}} ? 0.7 : {{ILIM}}
Btrip_{t} trip_{t} 0 V = (V(isn_{t})*{{RI}} + V(saw)*{{SLOPE}} > V(comp_{t})) || (V(isn_{t}) > V(ilim_{t})) || (V(saw) > {{DMAX}}) ? 1 : 0
Bq_{t} q_{t} 0 V = V(clk) > 0.5 ? 1 : (V(trip_{t}) > 0.5 ? 0 : (V(qd_{t}) > 0.5 ? 1 : 0))
Rqd_{t} q_{t} qd_{t} 1
Cqd_{t} qd_{t} 0 2p
Bgate_{t} gate_{t} 0 V = V(q_{t}) * (V(saw) < {{DMAX}} ? 1 : 0) * V(uv)
"""


def string(name, out, end, n, model, ballast):
    """n LEDs from out, then an optional ballast resistor (sensed by Vs_<name>) to end."""
    lines, prev = [], out
    for k in range(1, n + 1):
        nxt = f"{name}k{k}"
        lines.append(f"D{name}{k} {prev} {nxt} {model}")
        prev = nxt
    if ballast:
        lines.append(f"Rb_{name} {prev} {name}b {ballast}")
        prev = f"{name}b"
    lines.append(f"Vs_{name} {prev} {end} 0")
    return "\n".join(lines)


def netlist(mode, vcell, vf_r=2.0, vf_g=2.85, vf_w=3.05, rint=0.06, rpath=0.135, kp_fet=7,
            ron=0.3, ilim=1.2, dmax=0.90, tstop=20e-3, csnub=220e-12, eight=False):
    rs_red, rs_green, rs_stern = sense(eight)
    if mode == "nav":
        body = boost("r", rs_red) + boost("g", rs_green)
        body += string("r1", "out_r", "fb_r", N_RED, "LEDR", R_BALLAST) + "\n"
        body += string("r2", "out_r", "fb_r", N_RED, "LEDR", R_BALLAST) + "\n"
        body += string("gr", "out_g", "q4d", N_GRN, "LEDG", 0) + "\nRq4 q4d fb_g 0.25\n"
    else:
        body = boost("g", rs_stern)
        body += string("w1", "out_g", "q5d", N_WHT, "LEDW", R_BALLAST) + "\n"
        body += string("w2", "out_g", "q5d", N_WHT, "LEDW", R_BALLAST) + "\nRq5 q5d fb_g 0.2\n"
    # keep only what run() measures: every node of a 20 ms run is over 1 GB, too much for cases side by side
    keep = ["i(vb)", "v(vbat)", "v(vled)"]
    keep += [f"i(vs_{s})" for s in (("r1", "r2", "gr") if mode == "nav" else ("w1", "w2"))]
    for c in ("r", "g") if mode == "nav" else ("g",):
        keep += [f"v(fb_{c})", f"v(out_{c})", f"i(vil_{c})", f"v(gate_{c})", f"v(comp_{c})"]
    return f"""d18650 {mode}
.save {" ".join(keep)}
.param RI=0.4 SLOPE=0.12 DMAX={dmax} TSTART_LIM=5m ILIM={ilim} CSNUB={max(csnub, 1e-15)}
Vb bi 0 PWL(0 0 10u {vcell})
Rint bi bc {rint}
Rpath bc braw {rpath}
M2 vbat g2 braw braw PAO3401
Vg2 g2 0 0
M6 vled g6 vbat vbat PAO3401
Vg6 g6 0 0
Cvb vbat 0 10u
Buv uv 0 V = V(vled) > 2.27 ? 1 : (V(vled) < 2.20 ? 0 : (V(uvd) > 0.5 ? 1 : 0))
Ruv uv uvd 1
Cuv uvd 0 2p
Bsaw saw 0 V = time*1.2e6 - floor(time*1.2e6)
Bclk clk 0 V = V(saw) < 0.024 ? 1 : 0
Vclamp clamp 0 1.4
{body}
.model PAO3401 PMOS(LEVEL=1 VTO=-0.9 KP={kp_fet})
.model SWM SW(RON={ron} ROFF=1e7 VT=0.5 VH=0.1)
.model DSK16 D(IS=5e-6 N=1.1 RS=0.08 CJO=60p BV=60 IBV=1e-4)
.model DCLAMP D(IS=1e-12 N=0.1)
{led('LEDR', vf_r, 0.0555, 2.0, 2.0)}
{led('LEDG', vf_g, 0.350, 2.6, 0.6)}
{led('LEDW', vf_w, 0.150, 2.6, 1.0)}
.options method=gear reltol=1e-3 abstol=1e-9 vntol=1e-5 itl4=100
.tran 5n {tstop} 0 10n uic
"""


def run(mode, **kw):
    tstop = kw.get("tstop", 20e-3)
    a, b = tstop - 0.6e-3, tstop
    chans = ["r", "g"] if mode == "nav" else ["g"]
    strings = ["r1", "r2", "gr"] if mode == "nav" else ["w1", "w2"]
    ngs.LOG.clear()
    ngs.circ(netlist(mode, **kw))
    ngs.cmd("run")
    meas = [f"ib avg i(vb) from={a} to={b}", f"vbat avg v(vbat) from={a} to={b}",
            f"vl avg v(vled) from={a} to={b}"]
    for s in strings:
        meas.append(f"is_{s} avg i(vs_{s}) from={a} to={b}")
    for c in chans:
        meas += [f"fb_{c} avg v(fb_{c}) from={a} to={b}",
                 f"vo_{c} avg v(out_{c}) from={a} to={b}",
                 f"ii_{c} avg i(vil_{c}) from={a} to={b}",
                 f"ilpk_{c} max i(vil_{c}) from={a} to={b}",
                 f"du_{c} avg v(gate_{c}) from={a} to={b}",
                 f"cmp_{c} avg v(comp_{c}) from={a} to={b}"]
    ngs.LOG.clear()
    for m in meas:
        ngs.cmd("meas tran " + m)
    vals = {}
    for line in ngs.LOG:
        mm = re.match(r"\s*(?:stdout )?(\w+)\s*=\s*([-+0-9.eE]+)", line)
        if mm:
            vals[mm.group(1)] = float(mm.group(2))
    errs = [line for line in ngs.LOG if "rror" in line or "fail" in line.lower()]
    ngs.cmd("destroy all")
    ngs.cmd("remcirc")
    res = {"mode": mode, **{k: v for k, v in kw.items() if k != "tstop"}}
    for s in strings:
        res[f"I_{s}_mA"] = round(vals[f"is_{s}"] * 1e3, 1)
    for c in chans:
        res[c] = dict(Vout_V=round(vals[f"vo_{c}"], 2), FB_mV=round(vals[f"fb_{c}"] * 1e3, 1),
                      I_in_mA=round(vals[f"ii_{c}"] * 1e3), IL_peak_A=round(vals[f"ilpk_{c}"], 3),
                      duty_pct=round(vals[f"du_{c}"] * 100, 1), COMP_V=round(vals[f"cmp_{c}"], 3))
    res["VBAT_V"] = round(vals["vbat"], 3)
    res["VIN_driver_V"] = round(vals["vl"], 3)
    res["I_cell_mA"] = round(-vals["ib"] * 1e3)
    res["errors"] = errs[:3]
    return res


def case(c):
    return run(**{k: v for k, v in c.items() if k != "label"})


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(_ARGS.cases_json)
        rec.phase("load")
        cases = json.loads(open(_ARGS.cases_json).read())
        workers = min(12, len(cases), os.cpu_count() or 1)
        rec.work["cases"] = len(cases)
        rec.work["workers"] = workers
        rec.phase("simulate")
        out = {}
        with ProcessPoolExecutor(workers) as ex:
            for c, res in zip(cases, ex.map(case, cases)):
                out[c["label"]] = res
                print(c["label"], json.dumps(res), flush=True)
                json.dump(out, open(_ARGS.out_json, "w"), indent=1)
