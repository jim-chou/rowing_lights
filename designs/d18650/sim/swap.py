"""Mode swap on the shared green/white driver (U4) of the d18650 design.

Usage, from this folder:  python swap.py [cases.json]   (default: the built-in sweep below)

U4 (TPS61165, same behavioural model as common/sim/drivers.py) runs whenever the light is on.
VOUT_GW feeds the green string (3x OSRAM LV CRBP.01) and two white strings (4x GW JTLPS1.EM,
each with a 10 ohm ballast). Q4 (AO3422) switches the green cathode and Q5 the white cathodes onto
FB_GW, sensed by R16 || (R17 + Q10) = 3.04 ohm (R16 alone, 5.1 ohm, with the 8 hour jumper: rs_nav), and in stern also
R9 5.1 ohm through Q1 (AO3400A, gate STERN_EN), 105 mA white (78 mA with the jumper). Switch-node snubber R35/C26 (10 ohm + 220 pF, added 2026-12-09). Output capacitor C8: 2.2 uF 50 V 0805 since 2026-12-08 (X7R, X5R C377773 from 2026-12-09)
(about 1.2-1.5 uF at 12 V DC bias; was 1 uF, about 0.8 uF). U5 (74HC14; the flip-flop U8 until 2026-12-10) drives Q4 (NAV_EN) and Q5 (STERN_EN),
both from VBAT. The case's gate resistors (rg4, rg5) sit between the driver and each gate.
Q4/Q5 default to the AO3422 fit (vth 1.5 V, kp 2, Cgs 290 pF, Cgd 12.6 pF); cases_swap_ao3400a.json
sets the AO3400A (vth 0.65/1.05/1.45 V, about 28 mohm at 4.5 V: kp about 11-20, Ciss 630-1050 pF).

Each case settles in one mode for 8 ms (the 6.8 ms soft start plus margin), swaps the mode at
8 ms and runs to 8.8 ms. It reports the peak green and white current, the peak FB voltage (TPS61165
FB absolute maximum 3.0 V), the peak VOUT, and the LED current at the end.
The red driver U3 (also switched by NAV_EN) is not modelled; VLED comes from the cell through 0.15 ohm, with
C4 + C7 (2 x 10 uF) on it. D35 is the DSK16 model of drivers.py. (Until 2026-12-09 evening: 4.7 uF and a B5819W.)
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
    ap.add_argument("cases_json", metavar="CASES_JSON", nargs="?", default=None,
                    help="JSON file of swap cases (default: built-in sweep)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "common", "sim"))
import ngs
from drivers import led

TSW, TSTOP, TSAVE = 8e-3, 8.8e-3, 7.95e-3


RS_NAV = 1 / (1 / 5.1 + 1 / (7.5 + 0.04))      # R16 || (R17 + Q10), full brightness; 8 hour jumper: R16 alone, 5.1


def netlist(start, vbat, vf_g=2.85, vf_w=3.0, rg4=0, rg5=0, cout="0.8u", vth=1.5, r9=5.1, kp=2, cgs="290p", cgd="12.6p", rs_nav=RS_NAV):
    nav0 = start == "nav"
    vn0, vn1 = (vbat, 0) if nav0 else (0, vbat)          # NAV_EN before/after the swap
    vs0, vs1 = vn1, vn0                                   # STERN_EN is the complement
    def pwl(a, b): return f"PWL(0 {a} {TSW} {a} {TSW + 3e-9} {b})"
    return f"""swap {start} {vbat}
.param RDCR=0.168 RI=0.4 SLOPE=0.12 DMAX=0.90 TSTART_LIM=5m
Vb bi 0 PWL(0 0 10u {vbat})
Rbat bi vled 0.15
Cvl vled 0 20u
Buv uv 0 V = V(vled) > 2.27 ? 1 : (V(vled) < 2.20 ? 0 : (V(uvd) > 0.5 ? 1 : 0))
Ruv uv uvd 1
Cuv uvd 0 2p
Bsaw saw 0 V = time*1.2e6 - floor(time*1.2e6)
Bclk clk 0 V = V(saw) < 0.024 ? 1 : 0
Vclamp clamp 0 1.4
* ---- U4 boost ----
Vil vled la 0
L1 la lb 22u
RL lb sw {{RDCR}}
S1 sw 0 gate 0 SWM
Rsn sw sn 10
Csn sn 0 220p
D1 sw out DSK16
Co out 0 {cout}
Bref ref 0 V = 0.2*min(1, floor(time/213u + 1)/32)
Gea 0 comp cur = max(-100u, min(100u, 320u*(V(ref)-V(fb))))
Rea comp 0 6Meg
Ccomp comp 0 220n
Dcl comp clamp DCLAMP
Bisn isn 0 V = i(Vil) * V(gate)
Bilim ilim 0 V = time < {{TSTART_LIM}} ? 0.7 : 1.2
Btrip trip 0 V = (V(isn)*{{RI}} + V(saw)*{{SLOPE}} > V(comp)) || (V(isn) > V(ilim)) || (V(saw) > {{DMAX}}) ? 1 : 0
Bq q 0 V = V(clk) > 0.5 ? 1 : (V(trip) > 0.5 ? 0 : (V(qd) > 0.5 ? 1 : 0))
Rqd q qd 1
Cqd qd 0 2p
Bgate gate 0 V = V(q) * (V(saw) < {{DMAX}} ? 1 : 0) * V(uv)
* ---- green string, Q4 ----
Vig out ga 0
Dg1 ga g1 LEDG
Dg2 g1 g2 LEDG
Dg3 g2 gk LEDG
M4 gk g4 fb fb NM
Cgs4 g4 fb {cgs}
Cgd4 g4 gk {cgd}
* ---- white strings, Q5 ----
Viw out wa 0
Dwa1 wa a1 LEDW
Dwa2 a1 a2 LEDW
Dwa3 a2 a3 LEDW
Dwa4 a3 a4 LEDW
Rba a4 wk 10
Dwb1 wa b1 LEDW
Dwb2 b1 b2 LEDW
Dwb3 b2 b3 LEDW
Dwb4 b3 b4 LEDW
Rbb b4 wk 10
M5 wk g5 fb fb NM
Cgs5 g5 fb {cgs}
Cgd5 g5 wk {cgd}
Rs fb 0 {rs_nav}
* ---- stern sense boost: R9 + Q1 (AO3400A) from FB to GND, gate = STERN_EN ----
R9 fb q1d {r9 if r9 else 1e9}
M1 q1d q1g 0 0 NMA
Ron1 stern q1g 30
* ---- gate drive (about 30 ohm, the old U8; U5 is weaker, see README) and gate resistors ----
Vnav nav 0 {pwl(vn0, vn1)}
Ron4 nav n4 30
Rg4 n4 g4 {max(rg4, 1e-3)}
Vstern stern 0 {pwl(vs0, vs1)}
Ron5 stern n5 30
Rg5 n5 g5 {max(rg5, 1e-3)}
.model NM NMOS(LEVEL=1 VTO={vth} KP={kp})
.model NMA NMOS(LEVEL=1 VTO=1.0 KP=20)
.model SWM SW(RON=0.3 ROFF=1e7 VT=0.5 VH=0.1)
.model DSK16 D(IS=5e-6 N=1.1 RS=0.08 CJO=60p BV=60 IBV=1e-4)
.model DCLAMP D(IS=1e-12 N=0.1)
{led('LEDG', vf_g, 0.350, 2.6, 0.6)}
{led('LEDW', vf_w, 0.150, 2.6, 1.0)}
.options method=gear reltol=1e-3 abstol=1e-9 vntol=1e-5 itl4=100
.tran 5n {TSTOP} {TSAVE} 10n uic
"""


def run(label, plot=False, **kw):
    ngs.LOG.clear()
    ngs.circ(netlist(**kw))
    ngs.cmd("run")
    a, b = TSW, TSTOP
    meas = [f"ig_pk max i(vig) from={a} to={b}", f"iw_pk max i(viw) from={a} to={b}",
            f"fb_pk max v(fb) from={a} to={b}", f"out_pk max v(out) from={TSAVE} to={b}",
            f"out0 avg v(out) from={a - 50e-6} to={a}", f"fb0 avg v(fb) from={a - 50e-6} to={a}",
            f"ig_end avg i(vig) from={b - 50e-6} to={b}", f"iw_end avg i(viw) from={b - 50e-6} to={b}",
            f"fb_end avg v(fb) from={b - 50e-6} to={b}", f"out_end avg v(out) from={b - 50e-6} to={b}",
            f"pq4 max @v(gk)-v(fb) from={a} to={b}"]
    ngs.LOG.clear()
    for m in meas[:-1]:
        ngs.cmd("meas tran " + m)
    # time FB spends above 1 V after the swap
    ngs.cmd(f"meas tran t_fb1 when v(fb)=1 fall=last from={a} to={b}")
    vals = {}
    for l in ngs.LOG:
        mm = re.match(r"\s*(?:stdout )?(\w+)\s*=\s*([-+0-9.eE]+)", l)
        if mm: vals[mm.group(1)] = float(mm.group(2))
    if plot:
        f = os.path.join(HERE, f"sw_{label}.txt")
        ngs.cmd(f"wrdata {f} v(out) v(fb) i(vig) i(viw) v(g4) v(g5)")
    errs = [l for l in ngs.LOG if "rror" in l or "abort" in l.lower() or "too small" in l]
    ngs.cmd("destroy all"); ngs.cmd("remcirc")
    r = dict(case=kw,
             before=dict(VOUT_V=round(vals["out0"], 2), I_LED_mA=round(vals["fb0"] / rsense(kw['start'], kw.get('r9', 5.1), kw.get('rs_nav', RS_NAV)) * 1e3, 1)),
             peak=dict(I_green_A=round(vals["ig_pk"], 3), I_white_A=round(vals["iw_pk"], 3),
                       FB_V=round(vals["fb_pk"], 2), VOUT_V=round(vals["out_pk"], 2)),
             FB_above_1V_until_us=round((vals["t_fb1"] - TSW) * 1e6, 1) if "t_fb1" in vals else None,
             end=dict(I_green_mA=round(vals["ig_end"] * 1e3, 1), I_white_mA=round(vals["iw_end"] * 1e3, 1),
                      I_LED_mA=round(vals["fb_end"] / rsense('stern' if kw['start'] == 'nav' else 'nav', kw.get('r9', 5.1), kw.get('rs_nav', RS_NAV)) * 1e3, 1), VOUT_V=round(vals["out_end"], 2)),
             errors=errs[:3])
    return r


def rsense(mode, r9, rs_nav):
    return rs_nav if (mode == 'nav' or not r9) else 1 / (1 / rs_nav + 1 / (r9 + 0.04))


DEFAULT = []
for vf in (2.30, 2.85):
    for rg4, rg5 in ((0, 0), (10e3, 0), (47e3, 0), (100e3, 0), (47e3, 47e3)):
        DEFAULT.append(dict(label=f"s2n_vf{vf}_rg{int(rg4/1e3)}k_{int(rg5/1e3)}k", start="stern",
                            vbat=4.2, vf_g=vf, rg4=rg4, rg5=rg5))

if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        if _ARGS.cases_json:
            rec.add_file(_ARGS.cases_json)
        rec.phase("load")
        cases = json.load(open(_ARGS.cases_json)) if _ARGS.cases_json else DEFAULT
        rec.work["cases"] = len(cases)
        rec.phase("simulate")
        out = {}
        for c in cases:
            c = dict(c); label = c.pop("label")
            out[label] = run(label, **c)
            print(label, json.dumps(out[label]), flush=True)
        rec.phase("write")
        name = os.path.splitext(os.path.basename(_ARGS.cases_json))[0] if _ARGS.cases_json else "swap_default"
        json.dump(out, open(os.path.join(HERE, f"results_{name}.json"), "w"), indent=1)
