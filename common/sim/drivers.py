"""Transient SPICE simulation of the boatlight's TPS61165 LED drivers.

Usage, from a design's sim folder:  python ../../../common/sim/drivers.py cases_drv.json results_drivers.json
The LED count and sense resistors of each string come from the "drivers" block of the design.json
in the folder above the case file. The figures below are the preliminary design's.

Power path: battery (Rint) -> Q1 AO3401A (reverse-polarity PFET, gate pulled low by Q2) -> VBAT
            -> Q3 AO3401A (power switch) -> VLED.
Nav mode   : U2 (green, 3x LV CRBP, R1 4.7 || R7 10)  +  U3 (red, 8x S2-2835, R2 10 || R4 10), both on VLED.
Stern mode : U4 (white, 6x LM301H, R3 5.1).
TPS61165 behavioural model (SLVS790): 1.2 MHz peak-current-mode, Gea 320 uS into 220 nF COMP,
VREF 200 mV with 32-step soft start, Dmax 90 %, switch 0.3 ohm, current limit 1.2 A (0.7 A at start),
UVLO 2.2 V falling / 2.27 V rising. L = 22 uH (DCR 0.38), Cin 4.7 uF, Cout 1 uF 50 V (derated), B5819W diode.
Results come from .meas so no huge waveform files are written.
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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # so that "python -I" finds ngs.py
import ngs

VT = 0.02585


def led(name, vf, i, n, rs):
    i_s = i / math.exp((vf - i * rs) / (n * VT))
    return f".model {name} D(IS={i_s:.4e} N={n} RS={rs} CJO=50p)"


def chain(t, nled, model):
    lines, prev = [], f"out_{t}"
    for k in range(1, nled + 1):
        nxt = f"fb_{t}" if k == nled else f"k{t}{k}"
        lines.append(f"D{t}{k} {prev} {nxt} {model}")
        prev = nxt
    return "\n".join(lines)


def channel(t, nled, model, rsense, cout):
    return f"""
* ---- channel {t} ----
Cin_{t} vled 0 4.7u
Vil_{t} vled l{t}a 0
L_{t} l{t}a l{t}b 22u
RL_{t} l{t}b sw_{t} {{RDCR}}
S_{t} sw_{t} 0 gate_{t} 0 SWM
D_{t} sw_{t} out_{t} B5819W
Co_{t} out_{t} 0 {cout}
{chain(t, nled, model)}
Rs_{t} fb_{t} 0 {rsense}
Bref_{t} ref_{t} 0 V = 0.2*min(1, floor(time/213u + 1)/32)
Gea_{t} 0 comp_{t} cur = max(-100u, min(100u, 320u*(V(ref_{t})-V(fb_{t}))))
Rea_{t} comp_{t} 0 6Meg
Ccomp_{t} comp_{t} 0 220n
Dcl_{t} comp_{t} clamp 0 DCLAMP
Bisn_{t} isn_{t} 0 V = i(Vil_{t}) * V(gate_{t})
Bilim_{t} ilim_{t} 0 V = time < {{TSTART_LIM}} ? 0.7 : 1.2
Btrip_{t} trip_{t} 0 V = (V(isn_{t})*{{RI}} + V(saw)*{{SLOPE}} > V(comp_{t})) || (V(isn_{t}) > V(ilim_{t})) || (V(saw) > {{DMAX}}) ? 1 : 0
Bq_{t} q_{t} 0 V = V(clk) > 0.5 ? 1 : (V(trip_{t}) > 0.5 ? 0 : (V(qd_{t}) > 0.5 ? 1 : 0))
Rqd_{t} q_{t} qd_{t} 1
Cqd_{t} qd_{t} 0 2p
Bgate_{t} gate_{t} 0 V = V(q_{t}) * (V(saw) < {{DMAX}} ? 1 : 0) * V(uv)
"""


RS, NLED = {}, {}   # sense resistance (ohm) and LEDs in series for the g, r and w strings


def load_design(path):
    """Fill RS and NLED from a design.json "drivers" block."""
    with open(path, encoding="utf-8") as f:
        d = json.load(f)["drivers"]
    for k in "grw":
        r = d[k]["sense_ohm"]
        RS[k] = r[0] if len(r) == 1 else 1 / sum(1 / x for x in r)
        NLED[k] = d[k]["leds"]


def netlist(mode, vbat, vf_r=2.0, vf_g=2.85, vf_w=2.75, cout="0.6u", tstop=9e-3, rbat=0.12):
    chans = ["g", "r"] if mode == "nav" else ["w"]
    body = ""
    if "g" in chans: body += channel("g", NLED["g"], "LEDG", f"{RS['g']:.4f}", cout)
    if "r" in chans: body += channel("r", NLED["r"], "LEDR", f"{RS['r']:.4f}", cout)
    if "w" in chans: body += channel("w", NLED["w"], "LEDW", f"{RS['w']:.4f}", cout)
    return f"""boatlight {mode}
.param RDCR=0.38 RI=0.4 SLOPE=0.12 DMAX=0.90 TSTART_LIM=5m
Vb bi 0 PWL(0 0 10u {vbat})
Rbat bi braw {rbat}
* Q1 reverse-polarity PFET (gate held low by Q2), then Q3 power switch, both on
M1 vbat g1 braw braw PAO3401
Vg1 g1 0 0
M3 vled g3 vbat vbat PAO3401
Vg3 g3 0 0
C2 vbat 0 10u
Cvl vled 0 0.2u
* UVLO with hysteresis (2.20 V falling / 2.27 V rising)
Buv uv 0 V = V(vled) > 2.27 ? 1 : (V(vled) < 2.20 ? 0 : (V(uvd) > 0.5 ? 1 : 0))
Ruv uv uvd 1
Cuv uvd 0 2p
Bsaw saw 0 V = time*1.2e6 - floor(time*1.2e6)
Bclk clk 0 V = V(saw) < 0.024 ? 1 : 0
Vclamp clamp 0 1.4
{body}
.model PAO3401 PMOS(LEVEL=1 VTO=-0.9 KP=7)
.model SWM SW(RON=0.3 ROFF=1e7 VT=0.5 VH=0.1)
.model B5819W D(IS=3e-6 N=1.05 RS=0.1 CJO=50p BV=40 IBV=1e-4)
.model DCLAMP D(IS=1e-12 N=0.1)
{led('LEDR', vf_r, 0.060, 2.0, 2.0)}
{led('LEDG', vf_g, 0.350, 2.6, 0.6)}
{led('LEDW', vf_w, 0.065, 2.6, 1.8)}
.options method=gear reltol=1e-3 abstol=1e-9 vntol=1e-5 itl4=100
.tran 5n {tstop} 0 10n uic
"""


def run(label, mode, **kw):
    tstop = kw.get("tstop", 9e-3)
    a, b = tstop - 0.6e-3, tstop
    chans = ["g", "r"] if mode == "nav" else ["w"]
    ngs.LOG.clear()
    ngs.circ(netlist(mode, **kw))
    ngs.cmd("run")
    meas = [f"ib avg i(vb) from={a} to={b}", f"vb avg v(vbat) from={a} to={b}",
            f"vl avg v(vled) from={a} to={b}"]
    for c in chans:
        meas += [f"fb_{c} avg v(fb_{c}) from={a} to={b}",
                 f"fbpp_{c} pp v(fb_{c}) from={a} to={b}",
                 f"vo_{c} avg v(out_{c}) from={a} to={b}",
                 f"vopp_{c} pp v(out_{c}) from={a} to={b}",
                 f"ii_{c} avg i(vil_{c}) from={a} to={b}",
                 f"ilpk_{c} max i(vil_{c}) from={a} to={b}",
                 f"ilst_{c} max i(vil_{c}) from=0 to={b}",
                 f"du_{c} avg v(gate_{c}) from={a} to={b}",
                 f"swpk_{c} max v(sw_{c}) from=0 to={b}",
                 f"cmp_{c} avg v(comp_{c}) from={a} to={b}"]
    ngs.LOG.clear()
    for m in meas:
        ngs.cmd("meas tran " + m)
    vals = {}
    for l in ngs.LOG:
        mm = re.match(r"\s*(?:stdout )?(\w+)\s*=\s*([-+0-9.eE]+)", l)
        if mm: vals[mm.group(1)] = float(mm.group(2))
    errs = [l for l in ngs.LOG if "rror" in l or "fail" in l.lower()]
    ngs.cmd("destroy all"); ngs.cmd("remcirc")
    res = {"mode": mode, **{k: v for k, v in kw.items() if k != "tstop"}}
    ib = -vals["ib"]
    pled = 0
    for c in chans:
        iled = vals[f"fb_{c}"] / RS[c]
        vf = (vals[f"vo_{c}"] - vals[f"fb_{c}"]) / NLED[c]
        pled += iled * (vals[f"vo_{c}"] - vals[f"fb_{c}"])
        res[c] = dict(I_LED_mA=round(iled * 1e3, 1), LED_ripple_mApp=round(vals[f"fbpp_{c}"] / RS[c] * 1e3, 2),
                      Vout_V=round(vals[f"vo_{c}"], 2), Vf_each_V=round(vf, 3),
                      Vout_ripple_mVpp=round(vals[f"vopp_{c}"] * 1e3), I_in_mA=round(vals[f"ii_{c}"] * 1e3),
                      IL_peak_A=round(vals[f"ilpk_{c}"], 3), IL_peak_startup_A=round(vals[f"ilst_{c}"], 3),
                      duty_pct=round(vals[f"du_{c}"] * 100, 1), SW_peak_V=round(vals[f"swpk_{c}"], 2),
                      COMP_V=round(vals[f"cmp_{c}"], 3),
                      eff_pct=round(100 * iled * vals[f"vo_{c}"] / (vals[f"ii_{c}"] * vals["vl"]), 1))
    res["VBAT_V"] = round(vals["vb"], 3)
    res["VLED_V"] = round(vals["vl"], 3)
    res["I_battery_mA"] = round(ib * 1e3)
    res["P_LED_mW"] = round(pled * 1e3)
    res["system_eff_pct"] = round(100 * pled / (ib * kw["vbat"]), 1)
    res["errors"] = errs[:3]
    return res


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(_ARGS.cases_json)
        rec.phase("load")
        load_design(os.path.join(os.path.dirname(os.path.abspath(_ARGS.cases_json)), "..", "design.json"))
        cases = json.loads(open(_ARGS.cases_json).read())
        rec.work["cases"] = len(cases)
        rec.phase("simulate")
        out = {}
        for c in cases:
            label = c.pop("label")
            r = run(label, **c)
            out[label] = r
            print(label, json.dumps(r), flush=True)
        rec.phase("write")
        json.dump(out, open(_ARGS.out_json, "w"), indent=1)
