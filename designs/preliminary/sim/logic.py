"""System-level transient of the boatlight power path and button logic.

Modelled from the current schematic:
  J2 battery (Rint, lead L) -> Q1 AO3401A reverse-polarity PFET, gate = R5 1M to VBAT, pulled down by Q2 AO3400A (gate = BAT_RAW)
  D24 + R6 reverse-battery indicator from BAT_RAW to GND
  VBAT: C2 10u, C20/C21 100n.  U7 74LVC1G14 + U8 74LVC1G74 on VBAT:
     SW1 -> node18 (R20 47k pull-up, C18 100n) -> U7 -> PWR_CLK -> U8 toggle (D = /Q), /CLR = R21 1M / C19 100n POR
     U8 /Q = PWR_N -> R26 47k -> Q3 AO3401A gate (VBAT -> VLED), C23 100n from gate to VBAT (soft turn-on)
  VLED: C3/C5/C9 4.7u.  U6 74LVC1G14 + U5 74LVC1G74 with C14/C15 100n, on VBAT when a case sets
  "memory": true (the board as built; every case file does) and on VLED otherwise (the earlier board):
     SW2 -> BTN (R8 47k, C16 100n) -> U6 -> BTN_CLK -> U5 toggle, /CLR = R9 100k / C17 100n POR
     U5 /Q = EN_NAV (C12 100n) -> U2/U3 CTRL,  U5 Q = EN_STERN (C13 100n) -> U4 CTRL
  LED drivers replaced by behavioural loads: input power taken from drivers.py results, TPS61165 CTRL
  threshold 1.2 V, 2.5 ms shutdown delay, 6.8 ms soft-start ramp, UVLO 2.20/2.27 V.
Logic gates are behavioural: Schmitt thresholds are fractions of the local VCC; the D flip-flop is
a master-slave pair clocked at VCC/2; outputs drive through 25 ohm.

Usage, from this folder:  python logic.py CASES.json
Writes lg_LABEL.npz for each case, read by dip.py, lg_an.py, sup_an.py and plot_logic.py.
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
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common", "sim"))  # ngs.py
import ngs


def schmitt(name, vin, vout, vcc, vtp, vtm):
    return f"""
B{name}s {name}st 0 V = V({vin}) > {vtp}*V({vcc}) ? 0 : (V({vin}) < {vtm}*V({vcc}) ? 1 : (V({name}sd) > 0.5 ? 1 : 0))
R{name}sd {name}st {name}sd 1
C{name}sd {name}sd 0 1p
B{name}o {name}oi 0 V = V({vcc}) * V({name}sd)
R{name}o {name}oi {vout} 25
"""


def dff(name, clk, nclr, vcc, q, qn):
    """74LVC1G74 wired as a toggle (D = /Q), /PRE tied to VCC."""
    return f"""
* inputs normalised to the local VCC, digitised at VCC/2 (XSPICE event-driven D flip-flop, 3 ns delays)
B{name}nc {name}nc 0 V = V({clk}) / max(V({vcc}), 0.3)
B{name}nr {name}nr 0 V = V({nclr}) / max(V({vcc}), 0.3)
A{name}ad [{name}nc {name}nr] [{name}dc {name}dr] ADCB
A{name}inv {name}dr {name}rst DINV
A{name}ff {name}dqn {name}dc {name}zero {name}rst {name}dq {name}dqn DFF
A{name}z0 [{name}z] [{name}zero] ADCB
V{name}z {name}z 0 0
A{name}da [{name}dq] [{name}qd] DACB
B{name}oq {name}oq 0 V = V({vcc}) * V({name}qd)
R{name}oq {name}oq {q} 25
B{name}on {name}on 0 V = V({vcc}) * (1 - V({name}qd))
R{name}on {name}on {qn} 25
"""


def driver_load(name, ctrl, pin):
    """TPS61165 group as a load on VLED: CTRL high -> soft-start ramp of input power to pin W."""
    return f"""
* enable latch: set while CTRL > 1.2 V, released 2.5 ms after CTRL < 0.4 V (linear timer)
G{name}t 0 {name}tm cur = V({ctrl}) > 1.2 ? (1 - V({name}tm))*1e-3 : -0.4e-3
C{name}tm {name}tm 0 1u
D{name}t1 {name}tm {name}hi DCL
V{name}hi {name}hi 0 1
D{name}t2 0 {name}tm DCL
* soft-start ramp 0..1 over 6.8 ms while enabled and VLED above UVLO, reset otherwise
B{name}en {name}en 0 V = (V({name}tm) > 0.002) && (V(uv) > 0.5) ? 1 : 0
G{name}r 0 {name}rp cur = V({name}en) > 0.5 ? 1u/6.8m : -1
C{name}r {name}rp 0 1u
D{name}r1 {name}rp {name}hi DCL
D{name}r2 0 {name}rp DCL
B{name}ld vled 0 I = min(max(V({name}rp), 0), 1) * {pin} / max(V(vled), 1.5) + (V({name}en) > 0.5 ? 0 : 1e-6)
"""


def sw_pwl(events, bounce):
    """events: list of (t_press, t_release). Builds a 0/1 PWL; 1 = contacts closed."""
    pts = [(0, 0)]
    def add(t, v):
        if t <= pts[-1][0]: t = pts[-1][0] + 1e-7
        pts.append((t, pts[-1][1])); pts.append((t + 1e-7, v))
    for tp, tr in events:
        # press: chatter for `bounce` seconds then solid
        seg = [0, .05, .15, .30, .40, .55, .62, .80]
        for k, f in enumerate(seg):
            add(tp + f * bounce, 1 if k % 2 == 0 else 0)
        add(tp + bounce, 1)
        seg = [0, .10, .18, .45, .52, .85, .90]
        for k, f in enumerate(seg):
            add(tr + f * bounce, 0 if k % 2 == 0 else 1)
        add(tr + bounce, 0)
    return " ".join(f"{t:.7g} {v}" for t, v in pts)


def sup_block(sup, rc):
    """U9 TPV803S on U8 /CLR: open-drain, 2.93 V falling, VDD through R24 1k / C22 1 uF.
    The model releases at 2.965 V (+1.2 %); the real part has about 6 mV of hysteresis.
    Glitch immunity is a ~10 us filter on the comparator; the 200 ms release delay is left out
    (R21/C19 still delay the /CLR release by ~100 ms)."""
    if not sup:
        return ""
    vdd = "supv" if rc else "vbat"
    filt = "R24 vbat supv 1k\nC22 supv 0 1u\n" if rc else ""
    return f"""* ---- U9 battery cutoff supervisor ----
{filt}Bsc sc 0 V = V({vdd}) < 2.93 ? 1 : (V({vdd}) > 2.965 ? 0 : (V(scd) > 0.5 ? 1 : 0))
Rsc sc scd 1
Csc scd 0 1p
Rgi scd sgi 10k
Cgi sgi 0 1n
Ssup pwr_clr 0 sgi 0 SWC
"""


def netlist(vbat=3.7, sw1=(), sw2=(), bounce=1e-3, tstop=1.6, vtp=0.6, vtm=0.35, p_nav=1.20, p_st=0.68,
            rbat=0.12, lbat=200e-9, vleak_ua=0, rbleed=0, memory=False, ctrl_pd=0, btn_rail=None,
            sup=False, sup_rc=True, vb_ramp="", q3_rg=47e3, q3_cgs=100e-9, r21=1e6):
    mr = "vbat" if memory else "vled"   # rail for U5, U6, R8, R9
    br = btn_rail or mr                 # rail for U6 and R8 only
    pd = f"Rpdn en_nav 0 {ctrl_pd}\nRpds en_stern 0 {ctrl_pd}" if ctrl_pd else ""
    return f"""boatlight logic
Vb bi 0 PWL(0 0 20u {vbat} {vb_ramp})
Rbat bi bl {rbat}
Lbat bl braw {lbat}
* reverse-battery indicator
R6 braw kd 1k
D24 0 kd LEDRED
* Q1 reverse-polarity PFET (D = BAT_RAW, S = VBAT), Q2 pulls its gate low
M1 braw q1g vbat vbat PAO3401
D1b braw vbat DBODY
Cq1 q1g vbat 600p
R5 vbat q1g 1Meg
M2 q1g braw 0 0 NAO3400
C2 vbat 0 10u
C20 vbat 0 200n
* ---- power toggle on VBAT ----
R20 vbat n18 47k
C18 n18 0 100n
S1 n18 0 sw1 0 SWC
Vsw1 sw1 0 PWL({sw_pwl(sw1, bounce)})
{schmitt('u7', 'n18', 'pwr_clk', 'vbat', vtp, vtm)}
R21 vbat pwr_clr {r21}
C19 pwr_clr 0 100n
{sup_block(sup, sup_rc)}
{dff('u8', 'pwr_clk', 'pwr_clr', 'vbat', 'u8q', 'pwr_n')}
* Q3 power switch. R26 (q3_rg) and C23 (q3_cgs) slow the gate; q3_rg=1, q3_cgs=0, r21=100e3 gives the board before 2026-12-08
M3 vled q3g vbat vbat PAO3401
D3b vled vbat DBODY
Rq3g pwr_n q3g {q3_rg}
Cq3x q3g vbat {q3_cgs if q3_cgs else 1e-15}
Cq3gs q3g vbat 600p
Cq3gd q3g vled 80p
* ---- VLED rail ----
C3 vled c3e 4.7u
Rc3 c3e 0 5m
C5 vled c5e 4.7u
Rc5 c5e 0 5m
C9 vled c9e 4.7u
Rc9 c9e 0 5m
C14 {mr} 0 100n
C15 {br} 0 100n
Rleak vled 0 {1e9 if not vleak_ua else 2.0/(vleak_ua*1e-6)}
Rbleed vled 0 {rbleed if rbleed else 1e12}
* mode toggle on VLED
R8 {br} btn 47k
C16 btn 0 100n
S2 btn 0 sw2 0 SWC
Vsw2 sw2 0 PWL({sw_pwl(sw2, bounce)})
{schmitt('u6', 'btn', 'btn_clk', br, vtp, vtm)}
R9 {mr} nclr 100k
C17 nclr 0 100n
{dff('u5', 'btn_clk', 'nclr', mr, 'en_stern', 'en_nav')}
{pd}
C12 en_nav 0 100n
C13 en_stern 0 100n
* TPS61165 UVLO (shared rail)
Buv uv 0 V = V(vled) > 2.27 ? 1 : (V(vled) < 2.20 ? 0 : (V(uvd) > 0.5 ? 1 : 0))
Ruv uv uvd 1
Cuv uvd 0 1p
{driver_load('nav', 'en_nav', p_nav)}
{driver_load('st', 'en_stern', p_st)}
.model ADCB adc_bridge(in_low=0.49 in_high=0.51)
.model DACB dac_bridge(out_low=0 out_high=1 t_rise=3n t_fall=3n)
.model DINV d_inverter(rise_delay=1n fall_delay=1n)
.model DFF d_dff(clk_delay=3n set_delay=3n reset_delay=3n ic=0 rise_delay=1n fall_delay=1n)
.model PAO3401 PMOS(LEVEL=1 VTO=-0.9 KP=7)
.model NAO3400 NMOS(LEVEL=1 VTO=1.05 KP=15)
.model DBODY D(IS=1e-9 N=1.2 RS=0.05 CJO=100p)
.model DCL D(IS=1e-14 N=0.05)
.model LEDRED D(IS=1e-18 N=1.9 RS=10 BV=5 IBV=10u)
.model SWC SW(RON=0.05 ROFF=1e9 VT=0.5 VH=0.1)
.options method=gear reltol=1e-3 abstol=1e-10 vntol=1e-6 itl4=200
.tran 1u {tstop} 0 20u uic
"""


VECS = ["v(braw)", "v(vbat)", "v(vled)", "i(vb)", "v(n18)", "v(pwr_clk)", "v(pwr_clr)", "v(pwr_n)",
        "v(btn)", "v(btn_clk)", "v(nclr)", "v(en_nav)", "v(en_stern)", "v(navrp)", "v(strp)", "v(u8qd)", "v(u7sd)", "v(bi)", "v(q3g)"]


ngs.cmd("codemodel C:/PROGRA~1/KiCad/10.0/lib/ngspice/digital.cm")


def run(label, **kw):
    ngs.LOG.clear()
    ngs.circ(netlist(**kw))
    ngs.cmd("run")
    out = f"lg_{label}.txt"
    ngs.cmd("wrdata " + out + " " + " ".join(VECS))
    errs = [l for l in ngs.LOG if "rror" in l or "abort" in l.lower() or "too small" in l]
    ngs.cmd("destroy all"); ngs.cmd("remcirc")
    raw = np.loadtxt(out)
    os.remove(out)  # the text dump is far larger than the .npz and holds the same data
    t = raw[:, 0]
    d = {v: raw[:, 2 * i + 1] for i, v in enumerate(VECS)}
    np.savez_compressed(f"lg_{label}.npz", t=t, **{k[2:-1] if k.startswith('v(') else 'ib': v for k, v in d.items()})
    return t, d, errs


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(_ARGS.cases_json)
        rec.phase("load")
        cases = json.loads(open(_ARGS.cases_json).read())
        rec.work["cases"] = len(cases)
        rec.phase("simulate")
        for c in cases:
            label = c.pop("label")
            for k in ("sw1", "sw2"):
                if k in c: c[k] = [tuple(x) for x in c[k]]
            t, d, errs = run(label, **c)
            print(label, "points", len(t), "errors", errs[:3], flush=True)







