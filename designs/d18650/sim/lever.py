"""Lever power switch (SW3), cut-off latch and bow/stern flip-flop of the d18650 design
(plan: review/lever_switch_plan_2026-12-16.md, "Circuit").

Usage, from this folder:  python lever.py [--only GROUP ...] [--workers N]

Groups: "final" is the chosen circuit (the defaults below: 1k in series with C13, the VLOGIC fix, bleeder
R45 100k, SW3 COM on VBAT and NO on VSW, NC unused). The other groups keep the record of how it was chosen:
close, low, reclose, cutoff, reset, insert, gap, button, usb and standby run the plan's circuit as first
drawn (no 1k on C13, U5/U6 on VBAT); gapfix and c13r try the two changes on it; nc is the rejected NC option.

Circuit modelled:
  cell (OCV, 60 mohm, a polarisation R||C for the rebound) -> gap switch -> 0.135 ohm path -> VBAT
  VBAT: C2 10u, C22 22u, C24 22u through R32 0R5, C18/C19 100n; charger (CV 4.2 V, 1 A) into C24's end
  VBAT -> SW3 (lever, 20 mohm, 100 nH lead, bounce) -> VSW -> Q6 AO3401A (body diode) -> VLED
  C15 100n VSW-gate, R25 100k latch-gate, bleeder R45 100k VSW-GND
  Latch: U5.11 (in PWR_CLR) -> U5.10 = LATCH (high = off) -> U5.13 -> U5.12 -> R23 100k -> PWR_CLR;
         C13 100n in series with 1k (0 in the plan groups) PWR_CLR-VSW; U9 open drain on PWR_CLR, VIN = SUPV (R24 5.1k, C14 22u)
  POR:   C11 100n VCC-U5.9, R21 100k U5.9-GND, U5.8 -> U6 ~CLR
  Mode:  R20 100k, C10 100n, SW1 on PWR_BTN -> U5.1 -> U5.2 -> U6 CLK; U6 D = ~Q (toggle); Q high = stern
  Drivers U3+U4: C4+C7 20u on VLED; constant power (stern 1.43 W, nav 2.15 W, from results_drivers.json),
         UVLO 2.20/2.27 V, 1 ms soft start, an unknown current below UVLO (iquv, swept)
  VLOGIC ("fix", on in final and nc, off in the plan groups): Schottky SD103AWS VBAT -> VLOGIC with a hold-up capacitor; U5 VCC, U6 VCC/PRE, C11 and
         R20 on VLOGIC.
  Option "nc" (group nc): SW3 rewired with COM on VSW, NO on VBAT and NC to GND through 100R, so VSW
         and VLED (through Q6's body diode) are pulled down whenever the lever is released; bleeder R45
         left out, 1k in series with C13, plus the VLOGIC fix. Group c13r compares C13 with and without the 1k.

Figures and where they come from
  Datasheets (read 2026-12-17 in LCSC's online viewer, nothing saved):
    74HC14 (Nexperia Rev. 10, 2024; checked, as used) VT+ min/typ/max 0.7/1.18/1.5 V at 2 V, 1.7/2.38/3.15 at 4.5, 2.1/3.14/4.2 at 6;
           VT- 0.3/0.52/0.9, 0.9/1.4/2.0, 1.2/1.89/2.6; about 80 ohm output at 4.5 V; clamp diodes
           to VCC and GND, +-20 mA absolute maximum.
    AiP74LVC1G74 (I-core, C7425509; checked): switching point taken as VCC/2, inside the datasheet's
           VIL/VIH (0.35/0.65 VCC at 1.65-1.95 V, 0.7/1.7 V at 2.3-2.7 V, 0.8/2.0 V at 2.7-3.6 V);
           6.5 V tolerant inputs, no clamp to VCC; II +-1 uA; specified from 1.65 V (state below
           that counted as lost).
    SSP61C (Siproin V1.3, C277905; checked): VDET +-2 %, hysteresis 2 / 5 / 10 % (min/typ/max; 2-8 %
           was assumed before), IDD 0.9 uA typ and 3.0 uA max at 3 V, works 0.7-10 V, output sink
           0.5 mA min / 1 mA typ at VIN 2 V and 0.2 V (so up to about 400 ohm: final runs 200 and
           400), no response time given.
    AO3401A (AOS, Dec 2023, read from LCSC's copy): Vth -0.5/-0.9/-1.3 V at 250 uA, IDSS 1 uA max at
           25 C and 5 uA at 55 C (Vds -30 V), IGSS 100 nA, Ciss 645 pF. The level-1 model has no
           subthreshold current; option "sub" adds one (I = 250 uA * 10^((|Vgs|-|Vth|)/S)).
    SD103AWS: Schottky modelled with IS 45 nA, N 1.1 (dsdis 4.5 nA for a higher Vf); not checked.
    TPS61165: UVLO 2.20 V falling / 2.27 V rising (as drivers.py).
  Repository: path 0.135 ohm and cell 0.06 ohm (drivers.py); driver power (results_drivers.json);
    Q6/Q2 model and body diode (revpol.py); part values from the plan and netlist.md.
  Assumptions: clamp diode series 10 ohm; U9 sink 200 ohm and 0.1 ms response; driver current below
    UVLO (iquv) 30 uA to 1 mA; Q6 subthreshold |Vth| 0.5 V / S 90 mV
    at 25 C and 0.36-0.38 V / 100-115 mV at 60 C (estimates from the minimum Vth); driver soft start 1 ms; lever bounce patterns below; lever lead
    100 nH; C14 at 22 uF or derated to 11 uF; U9 output open below 0.7 V.

Results go to results_lever.json: every case's measurements and a summary per question.
"""
import argparse
import os
import sys

VERSION = "0.3.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}\n\nExamples:\n  python lever.py\n  python lever.py --only gap gapfix --workers 8",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--only", nargs="*", default=None, metavar="GROUP",
                    help="run only these case groups (close, low, reclose, cutoff, reset, insert, gap, gapfix, "
                         "button, usb, standby, c13r, nc, final); the results file then keeps the other groups' old results")
    ap.add_argument("--workers", type=int, default=12, help="parallel ngspice processes")
    ap.add_argument("--out", default=None, help="results file (default: results_lever.json next to this script)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
import re
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "common", "sim"))

# 74HC14 thresholds at VCC = 2.0, 4.5, 6.0 V (min, typ, max columns)
VTP = {"lo": (0.7, 1.7, 2.1), "typ": (1.18, 2.38, 3.14), "hi": (1.5, 3.15, 4.2)}
VTM = {"lo": (0.3, 0.9, 1.2), "typ": (0.52, 1.4, 1.89), "hi": (0.9, 2.0, 2.6)}

# Contact bounce, ms: closed, open, closed, open, ... and then closed for good.
BOUNCE = {
    "none": [],
    "B": [0.3, 0.4, 0.2, 0.8, 0.5, 0.3, 0.1, 1.5],          # about 4 ms, the V-15's rated worst
    "chatter": [0.05, 0.05] * 10,                         # 1 ms of fast chatter
    "long": [0.5, 1.0, 0.3, 2.0, 0.2, 1.5, 0.1, 3.0],       # about 9 ms
}

FIX = {"clog": 1e-6}
FIX10 = {"clog": 10e-6}
# The plan's circuit as first drawn: no resistor on C13, U5/U6 on VBAT. The plan groups run with these.
PLAN = dict(c13r=0.0, fix=None)

# DEFAULTS are the chosen circuit (group "final"): 1k in series with C13, VLOGIC (SD103AWS + 1 uF) for
# U5, U6, C11 and R20, bleeder R45 100k, SW3 with COM on VBAT and NO on VSW (NC unused).
DEFAULTS = dict(
    vocv=4.0, rint=0.06, rpath=0.135, rpol=0.05, tpol=1.0, pol0=0.0,
    vt="typ", vdet=3.0, hys=0.05, rsink=200.0, iquv=3e-4, c14=22e-6, rbl=100e3, c13=100e-9, c13r=1000.0,
    vto=-0.9, mode0="stern", start="off", latch0="off", lev_l=100e-9, pst=1.43, pnav=2.15,
    lever=(), btn=(), cell=(), gaps=(), gap_bounce="chatter", usb=(), fix=FIX, nc=None, temp=None, sub=None, dsdis=4.5e-8,
    tstop=0.3, maxstep=50e-6, checks=None, avg=None,
)


def thr(t, x):
    a, b, c = t
    return (f"({x} < 2 ? {a}*{x}/2 : ({x} < 4.5 ? {a}+({b - a})*({x}-2)/2.5 : "
            f"{b}+({c - b})*({x}-4.5)/1.5))")


def thr_at(t, v):
    a, b, c = t
    return a * v / 2 if v < 2 else (a + (b - a) * (v - 2) / 2.5 if v < 4.5 else b + (c - b) * (v - 4.5) / 1.5)


def gate(n, inp, out, vt):
    x = "V(vcc5)"
    return "\n".join([
        f"V{n}i {inp} i{n} 0",
        f"D{n}h i{n} vcc5 DCL", f"D{n}l 0 i{n} DCL", f"C{n}i i{n} 0 3.5p",
        f"B{n}s s{n} 0 V = V(i{n}) > {thr(VTP[vt], x)} ? 0 : (V(i{n}) < {thr(VTM[vt], x)} ? 1 : "
        f"min(max(V(d{n}),0),1))",
        f"R{n}s s{n} d{n} 1k", f"C{n}s d{n} 0 10p",
        f"B{n}u vcc5 o{n} I = V(d{n})*(V(vcc5)-V(o{n}))*max(V(vcc5),1)/360",
        f"B{n}w o{n} 0 I = (1-V(d{n}))*V(o{n})*max(V(vcc5),1)/360",
        f"V{n}o o{n} {out} 0",
    ])


def expand(events, init):
    """events: (t, state, bounce) -> list of (t, state) with the bounce pattern laid out."""
    out = [(0.0, init)]
    for t, st, bp in events:
        tt = t
        out.append((tt, st))
        for k, d in enumerate(BOUNCE[bp]):
            tt += d * 1e-3
            out.append((tt, st if k % 2 else 1 - st))
    return out


def pwl(seq):
    pts, last = [], None
    for t, s in seq:
        if last is None:
            pts.append(f"0 {s}")
        else:
            pts.append(f"{t:.7g} {last}")
            pts.append(f"{t + 0.5e-6:.7g} {s}")
        last = s
    return "PWL(" + " ".join(pts) + ")"


def netlist(p):
    fix = p["fix"]
    sup = "vlogic" if fix else "vbat"
    vt = p["vt"]
    q0 = 1 if p["mode0"] == "stern" else 0
    cell_on0 = 0 if p["start"] == "nocell" else 1
    cell_ev = list(p["cell"])
    for t0, d in p["gaps"]:
        cell_ev += [(t0, 0, "none"), (t0 + d, 1, p["gap_bounce"])]
    cell_ev.sort(key=lambda e: e[0])
    lev0 = 1 if p["start"] == "latched" else 0
    rpol = p["rpol"]
    L = [
        "* lever switch, cut-off latch, mode flip-flop",
        ".options method=gear reltol=1e-3 itl4=200 abstol=1e-10",
        ".model SWC SW(RON=0.02 ROFF=1e9 VT=0.5 VH=0.1)",
        ".model DCL D(IS=1e-14 N=1.2 RS=10)",
        ".model DBODY D(IS=1e-9 N=1.2 RS=0.05)",
        f".model DSD D(IS={p['dsdis']} N=1.1 RS=0.8 CJO=30p)",
        f".model PQ6 PMOS(LEVEL=1 VTO={p['vto']} KP=7)",
        f"Vocv ocv 0 {p['vocv']}",
        f"Rint ocv c1 {p['rint']}",
        f"Rpol c1 c2 {rpol}", f"Cpol c1 c2 {p['tpol'] / rpol}",
        "Vcs c2 c3 0",
        "Sgap c3 c4 gctl 0 SWC",
        f"Vgctl gctl 0 {pwl(expand(cell_ev, cell_on0))}",
        f"Rpath c4 vbat {p['rpath']}",
        "C2 vbat 0 10u", "C22 vbat 0 22u", "C18 vbat 0 200n", "R32 vbat chgbat 0.5", "C24 chgbat 0 22u",
        "R10 vbat 0 1meg", "Iother vbat 0 3u",
        f"Vusb usb 0 {pwl([(0, 0)] + [(t, s) for t, s in p['usb']])}",
        "Bchg 0 chgbat I = V(usb)*min(1.0, max(0,(4.2-V(chgbat))*50))",
        # lever
        "Slev vbat lv1 lctl 0 SWC",
        f"Vlctl lctl 0 {pwl(expand(p['lever'], lev0))}",
        f"Llev lv1 lv2 {p['lev_l']}", "Rlev lv1 lv2 10",
        "Vlev lv2 vsw 0",
        f"Rbl vsw 0 {p['rbl']}",
    ]
    if p["nc"]:
        # SW3's NC contact to GND through a resistor: COM on VSW, NO on VBAT, NC on GND. The NC contact
        # opens 1 ms before NO first makes and makes again 1 ms after NO's last bounce, with bounce B.
        nce = []
        for t, st, bp in p["lever"]:
            if st:
                nce.append((max(t - 1e-3, 0.0), 0, "none"))
            else:
                nce.append((t + sum(BOUNCE[bp]) * 1e-3 + 1e-3, 1, "B"))
        L += ["Snc vsw ncn ncctl 0 SWC", f"Rnc ncn ncm {p['nc']}", "Vncs ncm 0 0",
              f"Vncctl ncctl 0 {pwl(expand(nce, 1 - lev0))}"]
    L += [
        # Q6
        "M6 q6d g6 vsw vsw PQ6", "Vq6 q6d vled 0", "D6 vled vsw DBODY",
        "C6gs g6 vsw 600p", "C6gd g6 vled 80p", "C6ds vled vsw 100p",
        "C15 vsw g6 100n", "R25 latch g6 100k",
        "Bvgs vgs6 0 V = V(g6)-V(vsw)",
        "Bp6 p6 0 V = (V(vsw)-V(vled))*I(Vq6)",
        # drivers
        "C4 vled 0 10u", "C7 vled 0 10u",
        "Buv uv 0 V = V(vled) > 2.27 ? 1 : (V(vled) < 2.20 ? 0 : min(max(V(uvd),0),1))",
        "Ruv uv uvd 1", "Cuv uvd 0 2p",
        "Bss 0 ss I = V(uvd) > 0.5 ? (1-V(ss))*1e-3 : -V(ss)*1e-1", "Css ss 0 1u",
        f"Bdrv vled 0 I = V(ss)*({p['pst']}*V(qd)+{p['pnav']}*(1-V(qd)))/max(V(vled),2.0)"
        f" + {p['iquv']}*min(1,max(V(vled),0)/2.2)",
        # U9 supervisor
        "R24 vbat supv 5.1k", f"C14 supv 0 {p['c14']}",
        "B9q supv 0 I = 0.9u*min(1,max(V(supv),0))",
        f"B9 det 0 V = V(supv) < 0.7 ? 0 : (V(supv) < {p['vdet']} ? 1 : "
        f"(V(supv) > {p['vdet'] * (1 + p['hys'])} ? 0 : min(max(V(detd),0),1)))",
        "R9d det detd 100k", "C9d detd 0 1n",
        "V9s pwr_clr u9d 0",
        f"B9o u9d 0 I = V(detd)*V(u9d)/{p['rsink']}",
        "D9b 0 u9d DCL",
        # U5 supply and gates
        f"V5s {sup} vcc5 0", "I5q vcc5 0 1u",
        gate("le", "pwr_clr", "latch", vt),            # U5.11 -> U5.10
        gate("lf", "latch", "p12", vt),                # U5.13 -> U5.12
        gate("po", "por", "clr", vt),                  # U5.9 -> U5.8
        gate("ck", "btn", "pclk", vt),                 # U5.1 -> U5.2
        "R23 p12 pwr_clr 100k",
    ]
    if p["c13r"]:
        L += [f"R13 pwr_clr c13n {p['c13r']}", "V13s c13n c13m 0"]
    else:
        L += ["V13s pwr_clr c13m 0"]
    L += [
        f"C13 c13m vsw {p['c13']}",
        f"C11 {sup} por 100n", "R21 por 0 100k",
        f"R20 {sup} btn 100k", "C10 btn 0 100n",
        "Sbtn btn 0 bctl 0 SWC",
        f"Vbctl bctl 0 {pwl(expand(p['btn'], 0))}",
        # U6 74LVC1G74 as a toggle; qd = Q (1 = stern), ~Q = MODE_SEL
        f"V6s {sup} vcc6 0", "I6q vcc6 0 0.1u",
        "V6c pclk c6 0", "D6c 0 c6 DCL", "C6c c6 0 3p",
        "V6r clr r6 0", "D6r 0 r6 DCL", "C6r r6 0 3p",
        "B6m m6 0 V = V(r6) < 0.5*V(vcc6) ? 0 : (V(c6) < 0.5*V(vcc6) ? (V(qd) > 0.5 ? 0 : 1) : "
        "min(max(V(md),0),1))",
        "R6m m6 md 1k", "C6m md 0 10p",
        "B6q q6 0 V = V(r6) < 0.5*V(vcc6) ? 0 : (V(c6) > 0.5*V(vcc6) ? (V(md) > 0.5 ? 1 : 0) : "
        "min(max(V(qd),0),1))",
        "R6q q6 qd 1k", "C6q qd 0 10p",
        "Bclrs clrs 0 V = V(r6) < 0.5*V(vcc6) ? 1 : 0",
        "Bclks clks 0 V = V(c6) > 0.5*V(vcc6) ? 1 : 0",
    ]
    if fix:
        L += ["Dlg vbat vlogic DSD", f"Clg vlogic 0 {fix['clog']}"]
    if p["sub"]:
        # Q6 subthreshold current, which the level-1 model lacks: I = 250 uA at |Vgs| = |Vth| (the datasheet's
        # Vth test current), falling by a decade for every S volts below it; zero at Vds = 0.
        sb = p["sub"]
        L += [f"Bsub vsw subn I = 250u*pow(10, min(V(vsw)-V(g6)-{sb['vth']},0)/{sb['s']})"
              f"*(1-exp(-max(V(vsw)-V(vled),0)/0.0257))", "Vsubs subn vled 0"]
    if p["temp"] is not None:
        L.append(f".temp {p['temp']}")
    # initial conditions
    vb = p["vocv"] - p["pol0"] if cell_on0 else 0.0
    vl = max(vb - 0.15, 0) if fix else vb
    off = p["latch0"] == "off"
    ic = dict(c1=p["vocv"], c2=p["vocv"] - p["pol0"], vbat=vb, chgbat=vb, supv=vb, btn=vl, por=0,
              pwr_clr=0 if off else vl, g6=vl if off else 0, vsw=vb if lev0 else 0, vled=0,
              dle=1 if off else 0, dlf=0 if off else 1, dpo=1, dck=0 if cell_on0 else 1,
              md=1 - q0, qd=q0, uvd=0, ss=0, detd=1 if 0.7 < vb < p["vdet"] else 0)
    if fix:
        ic["vlogic"] = vl
    L.append(".ic " + " ".join(f"v({k})={v:.6g}" for k, v in ic.items()))
    L.append(f".tran 1u {p['tstop']} 0 {p['maxstep']}")
    return "\n".join(L)


SENSES = {"u5_11": "Vlei", "u5_13": "Vlfi", "u5_9": "Vpoi", "u5_1": "Vcki", "u5_10": "Vleo", "u5_12": "Vlfo",
          "u5_8": "Vpoo", "u5_2": "Vcko", "u5_vcc": "V5s", "u6_clk": "V6c", "u6_clr": "V6r", "u6_vcc": "V6s",
          "u9_drain": "V9s", "c13": "V13s"}


def run(label, **kw):
    import ngs
    p = dict(DEFAULTS)
    p.update(kw)
    T = p["tstop"]
    ngs.LOG.clear()
    ngs.circ(netlist(p))
    ngs.cmd("run")
    meas = [f"m_ilpk max i(vlev)", f"m_ilmin min i(vlev)", f"m_icpk max i(vcs) from=0.5m to={T}",
            f"m_vbmin min v(vbat) from=0.5m to={T}", f"m_q6pk max i(vq6)", f"m_p6pk max v(p6)",
            f"m_e6 integ v(p6) from=0 to={T}", f"m_vgsmax max v(vgs6)", f"m_vgsmin min v(vgs6)",
            f"m_vcc6min min v(vcc6) from=2m to={T}", f"m_supvmin min v(supv) from=0.5m to={T}",
            f"m_supvmax max v(supv) from=0.5m to={T}", f"m_pormax max v(ipo) from=2m to={T}",
            f"m_vswmin min v(vsw)", f"m_pclrmax max v(ile)", f"m_pclrmin min v(ile)",
            f"m_uvend find v(uvd) at={T * 0.999}", f"m_qend find v(qd) at={T * 0.999}",
            f"m_latchend find v(dle) at={T * 0.999}", f"m_vledend find v(vled) at={T * 0.999}",
            f"m_vbend find v(vbat) at={T * 0.999}", f"m_vswend find v(vsw) at={T * 0.999}",
            f"m_ton when v(uvd)=0.5 rise=1"]
    for name, src in SENSES.items():
        meas += [f"m_{name}_max max i({src}) from=0.2m to={T}", f"m_{name}_min min i({src}) from=0.2m to={T}"]
    for n in range(1, 11):
        meas += [f"m_on{n} when v(uvd)=0.5 rise={n}", f"m_off{n} when v(uvd)=0.5 fall={n}",
                 f"m_qx{n} when v(qd)=0.5 cross={n}", f"m_lx{n} when v(dle)=0.5 cross={n}",
                 f"m_clr{n} when v(clrs)=0.5 rise={n}", f"m_clk{n} when v(clks)=0.5 rise={n}"]
    if p["fix"]:
        meas += [f"m_vlogmin min v(vlogic) from=2m to={T}"]
    if p["nc"]:
        meas += ["m_ncpk max i(vncs)"]
    for k, t in (p["checks"] or {}).items():
        meas += [f"m_c_{k}_uv find v(uvd) at={t}", f"m_c_{k}_q find v(qd) at={t}",
                 f"m_c_{k}_l find v(dle) at={t}", f"m_c_{k}_vb find v(vbat) at={t}"]
    for k, (a, b) in (p.get("windows") or {}).items():
        meas += [f"m_w_{k}_vbmin min v(vbat) from={a} to={b}", f"m_w_{k}_ilpk max i(vlev) from={a} to={b}",
                 f"m_w_{k}_q6pk max i(vq6) from={a} to={b}", f"m_w_{k}_e6 integ v(p6) from={a} to={b}",
                 f"m_w_{k}_p6pk max v(p6) from={a} to={b}", f"m_w_{k}_vswmin min v(vsw) from={a} to={b}",
                 f"m_w_{k}_vledmin min v(vled) from={a} to={b}", f"m_w_{k}_vcc6min min v(vcc6) from={a} to={b}",
                 f"m_w_{k}_pormax max v(ipo) from={a} to={b}", f"m_w_{k}_supvmin min v(supv) from={a} to={b}",
                 f"m_w_{k}_e11max max i(vlei) from={a} to={b}", f"m_w_{k}_e11min min i(vlei) from={a} to={b}",
                 f"m_w_{k}_u9max max i(v9s) from={a} to={b}"]
    if p["avg"]:
        a, b = p["avg"]
        meas += [f"m_icavg avg i(vcs) from={a} to={b}", f"m_vswavg avg v(vsw) from={a} to={b}",
                 f"m_vbavg avg v(vbat) from={a} to={b}", f"m_i5avg avg i(v5s) from={a} to={b}",
                 f"m_vgsavg avg v(vgs6) from={a} to={b}", f"m_iq6avg avg i(vq6) from={a} to={b}",
                 f"m_vledavg avg v(vled) from={a} to={b}", f"m_vlogavg avg v({'vlogic' if p['fix'] else 'vbat'}) from={a} to={b}"]
        if p["sub"]:
            meas += [f"m_isubavg avg i(vsubs) from={a} to={b}"]
    ngs.LOG.clear()
    for m in meas:
        ngs.cmd("meas tran " + m)
    vals = {}
    for line in ngs.LOG:
        mm = re.match(r"\s*(?:stdout )?(m_\w+)\s*=\s*([-+]?[0-9][-+0-9.eE]*)", line)
        if mm:
            vals[mm.group(1)] = float(mm.group(2))
    ngs.LOG.clear()
    ngs.cmd("destroy all")
    ngs.cmd("remcirc")
    return digest(label, p, vals)


def r(x, n=3):
    return None if x is None else round(x, n)


def digest(label, p, v):
    g = v.get
    res = {"label": label}
    res["params"] = {k: p[k] for k in ("vocv", "vt", "vdet", "hys", "iquv", "c14", "rbl", "c13r", "vto",
                                       "mode0", "start", "latch0") if p[k] != DEFAULTS[k] or k in ("vocv", "vt")}
    if p["fix"]:
        res["params"]["fix"] = p["fix"]
    if "m_uvend" not in v:
        res["error"] = "simulation did not finish"
        return res
    res["light_on_end"] = g("m_uvend", 0) > 0.5
    res["mode_end"] = "stern" if g("m_qend", 0) > 0.5 else "bow"
    res["latch_end"] = "off" if g("m_latchend", 0) > 0.5 else "on"
    res["driver_starts"] = sum(1 for n in range(1, 11) if f"m_on{n}" in v)
    res["driver_starts_t_ms"] = [r(v[f"m_on{n}"] * 1e3, 2) for n in range(1, 11) if f"m_on{n}" in v]
    res["driver_stops_t_ms"] = [r(v[f"m_off{n}"] * 1e3, 2) for n in range(1, 11) if f"m_off{n}" in v]
    res["mode_flips_t_ms"] = [r(v[f"m_qx{n}"] * 1e3, 2) for n in range(1, 11) if f"m_qx{n}" in v]
    res["latch_flips_t_ms"] = [r(v[f"m_lx{n}"] * 1e3, 2) for n in range(1, 11) if f"m_lx{n}" in v]
    res["u6_clears_t_ms"] = [r(v[f"m_clr{n}"] * 1e3, 2) for n in range(1, 11) if f"m_clr{n}" in v]
    res["u6_clocks_t_ms"] = [r(v[f"m_clk{n}"] * 1e3, 2) for n in range(1, 11) if f"m_clk{n}" in v]
    res["lever_peak_A"] = r(g("m_ilpk"))
    res["cell_peak_A"] = r(g("m_icpk"))
    res["vbat_min_V"] = r(g("m_vbmin"))
    res["q6_peak_A"] = r(g("m_q6pk"))
    res["q6_peak_W"] = r(g("m_p6pk"))
    res["q6_energy_mJ"] = r(g("m_e6", 0) * 1e3, 2)
    res["q6_vgs_V"] = [r(g("m_vgsmin")), r(g("m_vgsmax"))]
    res["u6_vcc_min_V"] = r(g("m_vcc6min"))
    res["supv_V"] = [r(g("m_supvmin")), r(g("m_supvmax"))]
    res["u5_9_max_V"] = r(g("m_pormax"))
    res["pwr_clr_V"] = [r(g("m_pclrmin")), r(g("m_pclrmax"))]
    res["vled_end_V"] = r(g("m_vledend"))
    res["vbat_end_V"] = r(g("m_vbend"))
    res["vsw_end_V"] = r(g("m_vswend"))
    if p["fix"]:
        res["vlogic_min_V"] = r(g("m_vlogmin"))
    if p["nc"]:
        res["nc_peak_mA"] = r(g("m_ncpk", 0) * 1e3, 1)
    if p.get("expect"):
        res["expect"] = p["expect"]
    res["pin_mA"] = {k: [r(g(f"m_{k}_min", 0) * 1e3, 2), r(g(f"m_{k}_max", 0) * 1e3, 2)] for k in SENSES}
    if p["checks"]:
        res["checks"] = {k: {"on": g(f"m_c_{k}_uv", 0) > 0.5, "mode": "stern" if g(f"m_c_{k}_q", 0) > 0.5 else "bow",
                             "latch": "off" if g(f"m_c_{k}_l", 0) > 0.5 else "on", "vbat": r(g(f"m_c_{k}_vb"))}
                         for k in p["checks"]}
    if p.get("windows"):
        res["windows"] = {}
        for k in p["windows"]:
            w = {"vbat_min_V": r(g(f"m_w_{k}_vbmin")), "lever_peak_A": r(g(f"m_w_{k}_ilpk")),
                 "q6_peak_A": r(g(f"m_w_{k}_q6pk")), "q6_energy_mJ": r(g(f"m_w_{k}_e6", 0) * 1e3, 2),
                 "q6_peak_W": r(g(f"m_w_{k}_p6pk")), "vsw_min_V": r(g(f"m_w_{k}_vswmin")),
                 "vled_min_V": r(g(f"m_w_{k}_vledmin")), "u6_vcc_min_V": r(g(f"m_w_{k}_vcc6min")),
                 "u5_9_max_V": r(g(f"m_w_{k}_pormax")), "supv_min_V": r(g(f"m_w_{k}_supvmin")),
                 "u5_11_mA": [r(g(f"m_w_{k}_e11min", 0) * 1e3, 2), r(g(f"m_w_{k}_e11max", 0) * 1e3, 2)],
                 "u9_max_mA": r(g(f"m_w_{k}_u9max", 0) * 1e3, 2)}
            res["windows"][k] = w
    if p["avg"]:
        res["standby"] = {"cell_uA": r(g("m_icavg", 0) * 1e6, 2), "vsw_V": r(g("m_vswavg")),
                          "vbat_V": r(g("m_vbavg")), "bleeder_uA": r(g("m_vswavg", 0) / p["rbl"] * 1e6, 2),
                          "u5_uA": r(g("m_i5avg", 0) * 1e6, 3), "q6_vgs_V": r(g("m_vgsavg")),
                          "q6_uA": r(g("m_iq6avg", 0) * 1e6, 3), "vled_V": r(g("m_vledavg")),
                          "vlogic_V": r(g("m_vlogavg"))}
        if p["sub"]:
            res["standby"]["q6_subthreshold_uA"] = r(g("m_isubavg", 0) * 1e6, 3)
    return res


# ---------------------------------------------------------------- cases


def cases():
    C = []

    def add(group, label, **kw):
        if group not in ("final", "nc"):
            kw = {**PLAN, **kw}
        C.append((group, f"{group}/{label}", kw))

    # 0. the chosen circuit ("final", the DEFAULTS): 1k on C13, VLOGIC, bleeder 100k, no NC contact
    F = "final"
    for vocv in (4.2, 3.7, 3.2):
        for vt in ("lo", "typ", "hi"):
            for bp in ("none", "B", "long"):
                add(F, f"close_{vocv}V_{vt}_{bp}", vocv=vocv, vt=vt, lever=[(5e-3, 1, bp)], tstop=0.15,
                    expect=(True, "stern"), windows={"close": (5e-3, 60e-3)})
    for vocv in (2.9, 2.95, 3.0):
        for vdet in (2.94, 3.0, 3.06):
            for rs in (200.0, 400.0):
                add(F, f"low_{vocv}V_vdet{vdet}_rsink{rs:g}", vocv=vocv, vdet=vdet, rsink=rs,
                    lever=[(5e-3, 1, "B")], tstop=0.6, expect=(False if vocv < vdet else None, "stern"))
    for vt in ("lo", "hi"):
        add(F, f"low_2.95V_{vt}", vocv=2.95, vt=vt, lever=[(5e-3, 1, "B")], tstop=0.6, expect=(False, "stern"))
    for T in (1e-3, 3e-3, 10e-3, 30e-3, 100e-3, 300e-3):
        for vt in ("lo", "typ", "hi"):
            for iq in (30e-6, 1e-3):
                t1 = 0.15 + T
                add(F, f"reclose_{T * 1e3:g}ms_{vt}_iq{iq * 1e6:g}u", vocv=4.0, vt=vt, iquv=iq,
                    lever=[(5e-3, 1, "none"), (0.15, 0, "B"), (t1, 1, "B")], tstop=t1 + 0.15, maxstep=100e-6,
                    expect=(True, "stern"), windows={"reclose": (t1, t1 + 60e-3)})
    for T in (1e-3, 3e-3, 10e-3, 30e-3, 100e-3, 300e-3):
        for vt in ("lo", "typ", "hi"):
            t1 = 0.02 + T
            add(F, f"reset_{T * 1e3:g}ms_{vt}", vocv=3.6, vt=vt, start="latched",
                lever=[(0.02, 0, "B"), (t1, 1, "B")], tstop=t1 + 0.12, maxstep=100e-6,
                expect=(None, "stern"), windows={"reclose": (t1, t1 + 60e-3)})
    for vocv in (3.1, 3.3, 3.6):
        rpol = (vocv - 0.094 - 2.85) / 0.48
        pol0 = vocv - 0.094 - 3.12
        for hys in (0.02, 0.05, 0.10):
            add(F, f"cutoff_rest{vocv}V_hys{hys:g}", vocv=vocv, rpol=rpol, pol0=pol0, tpol=0.4, hys=hys,
                lever=[(5e-3, 1, "none")], tstop=2.5, maxstep=200e-6, expect=(False, "stern"))
        add(F, f"cutoff_rest{vocv}V_cycle", vocv=vocv, rpol=rpol, pol0=pol0, tpol=0.4,
            lever=[(5e-3, 1, "none"), (2.5, 0, "B"), (2.8, 1, "B")], tstop=3.5, maxstep=200e-6,
            expect=(None, "stern"), checks={"before_cycle": 2.49})
    for lev in ("open", "pressed"):
        for vt in ("lo", "typ", "hi"):
            for latch0 in ("off", "on"):
                for vocv in (4.2, 3.3):
                    add(F, f"insert_{lev}_latch{latch0}_{vt}_{vocv}V", vocv=vocv, vt=vt, start="nocell",
                        latch0=latch0, cell=[(1e-3, 1, "B")],
                        lever=[(0.0, 1, "none")] if lev == "pressed" else [], tstop=0.5, maxstep=100e-6,
                        expect=(False, "bow"))
    for tc in (0.05, 0.15, 0.4):
        for rs in (200.0, 400.0):
            add(F, f"insert_open_then_close_{tc * 1e3:g}ms_rsink{rs:g}", vocv=4.2, rsink=rs, start="nocell",
                cell=[(1e-3, 1, "B")], lever=[(tc, 1, "B")], tstop=tc + 0.3, maxstep=100e-6,
                expect=(True if tc > 0.3 else None, "bow"))
    for vocv in (4.2, 3.7, 3.3):
        for iq in (30e-6, 1e-3):
            for d in (1e-3, 2e-3, 5e-3, 10e-3, 20e-3, 50e-3, 100e-3):
                for vt in ("lo", "hi"):
                    add(F, f"gap_{vocv}V_iq{iq * 1e6:g}u_{d * 1e3:g}ms_{vt}", vocv=vocv, iquv=iq, vt=vt,
                        lever=[(5e-3, 1, "none")], gaps=[(0.15, d)], tstop=0.15 + d + 0.35, maxstep=100e-6,
                        expect=(None, "stern"), windows={"gap": (0.15, 0.15 + d + 0.05)})
    for lev, l in (("on", [(5e-3, 1, "none")]), ("off", [])):
        for vt in ("lo", "typ", "hi"):
            for bp in ("B", "long", "chatter"):
                add(F, f"button_light{lev}_{vt}_{bp}", vocv=3.7, vt=vt, lever=l,
                    btn=[(0.1, 1, bp), (0.3, 0, bp)], tstop=0.5, maxstep=100e-6, expect=(lev == "on", "bow"))
    add(F, "button_two_presses_200ms", vocv=3.7, lever=[(5e-3, 1, "none")],
        btn=[(0.1, 1, "B"), (0.15, 0, "B"), (0.3, 1, "B"), (0.35, 0, "B")], tstop=0.55, maxstep=100e-6,
        expect=(True, "stern"))
    add(F, "usb_lever_open", vocv=3.7, usb=[(0.02, 1)], tstop=0.4, maxstep=100e-6, expect=(False, "stern"))
    add(F, "usb_lever_closed_on", vocv=3.7, lever=[(5e-3, 1, "none")], usb=[(0.15, 1)], tstop=0.5,
        maxstep=100e-6, expect=(True, "stern"))
    for vocv in (2.98, 3.3):
        add(F, f"usb_lever_closed_latched_{vocv}V", vocv=vocv, start="latched", usb=[(0.02, 1)], tstop=0.6,
            maxstep=100e-6, expect=(False, "stern"))
    add(F, "usb_no_cell_lever_open_then_close", start="nocell", usb=[(0.01, 1)], lever=[(0.4, 1, "B")],
        tstop=0.7, maxstep=100e-6, expect=(True, "bow"))
    add(F, "usb_no_cell_lever_pressed", start="nocell", usb=[(0.01, 1)], lever=[(0.0, 1, "none")],
        tstop=0.5, maxstep=100e-6, expect=(False, "bow"))
    add(F, "usb_unplug_lever_closed_on", vocv=3.7, lever=[(5e-3, 1, "none")], usb=[(0.0, 1), (0.2, 0)],
        tstop=0.5, maxstep=100e-6, expect=(True, "stern"))
    add(F, "standby_lever_open_3.7V", vocv=3.7, tstop=0.3, avg=(0.2, 0.3), expect=(False, "stern"))
    for vocv in (3.3, 2.98):
        add(F, f"standby_latched_lever_closed_{vocv}V", vocv=vocv, start="latched", tstop=0.3, avg=(0.2, 0.3),
            expect=(False, "stern"))
    # Q6 subthreshold leakage in a latched cut-off (Vgs = -Vf of the VLOGIC Schottky): estimates, see README
    SUB = {"25C": (None, {"vth": 0.5, "s": 0.09}), "60C": (60, {"vth": 0.38, "s": 0.10}),
           "60C_pess": (60, {"vth": 0.36, "s": 0.115})}
    for name, (temp, sb) in SUB.items():
        for dsdis in (4.5e-8, 4.5e-9):
            for iq in (30e-6, 1e-3):
                add(F, f"q6leak_{name}_dsdis{dsdis:g}_iq{iq * 1e6:g}u", vocv=3.0, start="latched", temp=temp,
                    sub=sb, dsdis=dsdis, iquv=iq, tstop=3.0, maxstep=1e-3, avg=(2.5, 3.0),
                    expect=(False, "stern"))

    # 1. lever closing from off (lever open long, VSW at 0), stern
    for vocv in (4.2, 3.7, 3.2):
        for vt in ("lo", "typ", "hi"):
            for bp in ("none", "B", "long"):
                add("close", f"{vocv}V_{vt}_{bp}", vocv=vocv, vt=vt, lever=[(5e-3, 1, bp)], tstop=0.15,
                    windows={"close": (5e-3, 60e-3)})
    # 2. closing with a low cell, U9 threshold corners
    for vocv in (2.90, 2.95, 3.00, 3.05, 3.10):
        for vdet in (2.94, 3.0, 3.06):
            add("low", f"{vocv}V_vdet{vdet}", vocv=vocv, vdet=vdet, lever=[(5e-3, 1, "B")], tstop=0.6,
                windows={"close": (5e-3, 60e-3)})
    for vt in ("lo", "hi"):
        add("low", f"2.95V_{vt}", vocv=2.95, vt=vt, lever=[(5e-3, 1, "B")], tstop=0.6)
    # 3. light on (stern), lever opened for T, closed again
    for T in (1e-3, 3e-3, 10e-3, 30e-3, 100e-3, 300e-3, 1.0, 3.0):
        for vt in ("typ", "hi"):
            for iq in (30e-6, 1e-3):
                for vocv in (4.0,):
                    t1 = 0.15 + T
                    add("reclose", f"{T * 1e3:g}ms_{vt}_iq{iq * 1e6:g}u", vocv=vocv, vt=vt, iquv=iq,
                        lever=[(5e-3, 1, "none"), (0.15, 0, "none"), (t1, 1, "B")],
                        tstop=t1 + 0.15, maxstep=100e-6 if T < 0.5 else 200e-6,
                        windows={"reclose": (t1, t1 + 60e-3)}, checks={"before": 0.149})
    # 4. cut-off at 3.0 V under load, the cell rebounds to 3.1-3.6 V (stern, lever stays closed),
    #    then for 3.6 V the lever is cycled at 2.5 s
    for vocv in (3.1, 3.3, 3.6):
        rpol = (vocv - 0.094 - 2.85) / 0.48
        pol0 = vocv - 0.094 - 3.12
        for vt in ("lo", "typ", "hi"):
            add("cutoff", f"rest{vocv}V_{vt}", vocv=vocv, rpol=rpol, pol0=pol0, tpol=0.4, vt=vt,
                lever=[(5e-3, 1, "none")], tstop=2.5, maxstep=200e-6)
        add("cutoff", f"rest{vocv}V_cycle", vocv=vocv, rpol=rpol, pol0=pol0, tpol=0.4,
            lever=[(5e-3, 1, "none"), (2.5, 0, "none"), (2.8, 1, "B")], tstop=3.5, maxstep=200e-6,
            checks={"before_cycle": 2.49}, windows={"turnoff": (0.0, 2.5)})
    # 5. reset: latched off with the lever closed and VLED at 0; lever opened for T and closed
    for T in (1e-3, 3e-3, 10e-3, 30e-3, 100e-3, 300e-3, 1.0):
        for vt in ("typ", "hi"):
            for rbl in (100e3, 1e6):
                if rbl == 1e6 and vt == "typ":
                    continue
                t1 = 0.02 + T
                add("reset", f"{T * 1e3:g}ms_{vt}_rbl{rbl / 1e3:g}k", vocv=3.6, vt=vt, rbl=rbl, start="latched",
                    lever=[(0.02, 0, "none"), (t1, 1, "B")], tstop=t1 + 0.12,
                    maxstep=100e-6 if T < 0.5 else 200e-6, windows={"reclose": (t1, t1 + 60e-3)})
    # 6. cell fitted (with bounce) with the lever open or pressed; latch and mode start either way
    for lev in ("open", "pressed"):
        for latch0 in ("off", "on"):
            for vt in (("lo", "typ", "hi") if lev == "pressed" else ("typ",)):
                for vocv in (4.2, 3.3):
                    add("insert", f"{lev}_latch{latch0}_{vt}_{vocv}V", vocv=vocv, vt=vt, start="nocell",
                        latch0=latch0, cell=[(1e-3, 1, "B")],
                        lever=[(0.0, 1, "none")] if lev == "pressed" else [], tstop=0.5, maxstep=100e-6)
    for tc in (0.05, 0.15, 0.4):
        add("insert", f"open_then_close_at_{tc * 1e3:g}ms", vocv=4.2, start="nocell", cell=[(1e-3, 1, "B")],
            lever=[(tc, 1, "B")], tstop=tc + 0.3, maxstep=100e-6)
    # 7. cell-contact gaps in stern with the light on, plan circuit
    gaps = (1e-3, 2e-3, 5e-3, 10e-3, 20e-3, 50e-3, 100e-3)
    for vocv in (4.2, 3.7, 3.3):
        for iq in (30e-6, 1e-3):
            for d in gaps:
                for vt in ("lo", "hi"):
                    add("gap", f"{vocv}V_iq{iq * 1e6:g}u_{d * 1e3:g}ms_{vt}", vocv=vocv, iquv=iq, vt=vt,
                        lever=[(5e-3, 1, "none")], gaps=[(0.15, d)], tstop=0.15 + d + 0.35,
                        maxstep=100e-6, windows={"gap": (0.15, 0.15 + d + 0.05)})
    for d in gaps:
        add("gap", f"3.7V_iq1000u_{d * 1e3:g}ms_lo_c14_11u", vocv=3.7, iquv=1e-3, vt="lo", c14=11e-6,
            lever=[(5e-3, 1, "none")], gaps=[(0.15, d)], tstop=0.15 + d + 0.35, maxstep=100e-6,
            windows={"gap": (0.15, 0.15 + d + 0.05)})
    # 8. the same with the fix (Schottky + hold-up capacitor on U5/U6/C11/R20)
    for fx, fname in ((FIX, "1u"), (FIX10, "10u")):
        for vocv in (4.2, 3.7, 3.3):
            for iq in (30e-6, 1e-3):
                for d in gaps:
                    for vt in ("lo", "hi"):
                        if fname == "10u" and (vocv != 3.7 or iq != 1e-3):
                            continue
                        add("gapfix", f"{fname}_{vocv}V_iq{iq * 1e6:g}u_{d * 1e3:g}ms_{vt}", vocv=vocv, iquv=iq,
                            vt=vt, fix=fx, lever=[(5e-3, 1, "none")], gaps=[(0.15, d)], tstop=0.15 + d + 0.35,
                            maxstep=100e-6, windows={"gap": (0.15, 0.15 + d + 0.05)})
    # fix: the other cases that it could change
    for vt in ("lo", "typ", "hi"):
        add("gapfix", f"close_4.2V_{vt}", vocv=4.2, vt=vt, fix=FIX, lever=[(5e-3, 1, "B")], tstop=0.15,
            windows={"close": (5e-3, 60e-3)})
        add("gapfix", f"insert_pressed_{vt}", vocv=4.2, vt=vt, fix=FIX, start="nocell", latch0="on",
            cell=[(1e-3, 1, "B")], lever=[(0.0, 1, "none")], tstop=0.5, maxstep=100e-6)
        add("gapfix", f"button_{vt}", vocv=3.7, vt=vt, fix=FIX, lever=[(5e-3, 1, "none")],
            btn=[(0.1, 1, "B"), (0.3, 0, "B")], tstop=0.5, maxstep=100e-6)
    for T in (10e-3, 100e-3, 1.0):
        t1 = 0.15 + T
        add("gapfix", f"reclose_{T * 1e3:g}ms_hi", vocv=4.0, vt="hi", fix=FIX,
            lever=[(5e-3, 1, "none"), (0.15, 0, "none"), (t1, 1, "B")], tstop=t1 + 0.15, maxstep=100e-6)
    add("gapfix", "cutoff_rest3.3V", vocv=3.3, rpol=(3.3 - 0.094 - 2.85) / 0.48, pol0=3.3 - 0.094 - 3.12,
        tpol=0.4, fix=FIX, lever=[(5e-3, 1, "none")], tstop=2.5, maxstep=200e-6)
    add("gapfix", "remove_reinsert_2s_pressed", vocv=4.0, fix=FIX, lever=[(5e-3, 1, "none")],
        gaps=[(0.15, 2.0)], tstop=2.6, maxstep=200e-6, gap_bounce="B")
    for vto in (-0.5,):
        add("gapfix", f"standby_latched_vto{vto}", vocv=3.3, fix=FIX, start="latched", vto=vto, tstop=0.3,
            avg=(0.2, 0.3))
    # 9. SW1 press with bounce: light on (lever closed) and light off (lever open)
    for lev in ("on", "off"):
        for vt in ("lo", "typ", "hi"):
            for bp in ("B", "long"):
                add("button", f"light{lev}_{vt}_{bp}", vocv=3.7, vt=vt,
                    lever=[(5e-3, 1, "none")] if lev == "on" else [],
                    btn=[(0.1, 1, bp), (0.3, 0, bp)], tstop=0.5, maxstep=100e-6)
    add("button", "short_press_30ms", vocv=3.7, lever=[(5e-3, 1, "none")], btn=[(0.1, 1, "B"), (0.13, 0, "B")],
        tstop=0.4, maxstep=100e-6)
    add("button", "two_presses_200ms", vocv=3.7, lever=[(5e-3, 1, "none")],
        btn=[(0.1, 1, "B"), (0.2, 0, "B"), (0.3, 1, "B"), (0.4, 0, "B")], tstop=0.6, maxstep=100e-6)
    # 13. the proposed changes together ("nc"): SW3's NC contact to GND through 100R (COM on VSW, NO on
    #     VBAT), bleeder R45 left out, 1k in series with C13, and the VLOGIC fix (Schottky + 1 uF)
    NC = dict(nc=100.0, rbl=1e12, c13r=1000.0, fix=FIX)
    for vocv in (4.2, 3.2):
        for vt in ("lo", "typ", "hi"):
            add("nc", f"close_{vocv}V_{vt}_B", vocv=vocv, vt=vt, lever=[(5e-3, 1, "B")], tstop=0.15,
                expect=(True, "stern"), windows={"close": (5e-3, 60e-3)}, **NC)
    for vocv in (2.95, 3.0):
        for vt in ("lo", "hi"):
            add("nc", f"low_{vocv}V_{vt}", vocv=vocv, vt=vt, lever=[(5e-3, 1, "B")], tstop=0.6,
                expect=(False, "stern"), **NC)
    for T in (1e-3, 3e-3, 10e-3, 30e-3, 100e-3, 300e-3, 1.0):
        for vt in ("lo", "typ", "hi"):
            for iq in (30e-6, 1e-3):
                t1 = 0.15 + T
                add("nc", f"reclose_{T * 1e3:g}ms_{vt}_iq{iq * 1e6:g}u", vocv=4.0, vt=vt, iquv=iq,
                    lever=[(5e-3, 1, "none"), (0.15, 0, "B"), (t1, 1, "B")], tstop=t1 + 0.15,
                    maxstep=100e-6 if T < 0.5 else 200e-6, expect=(True, "stern"),
                    windows={"reclose": (t1, t1 + 60e-3)}, **NC)
    for T in (3e-3, 10e-3, 30e-3, 100e-3):
        for vt in ("lo", "typ", "hi"):
            t1 = 0.02 + T
            add("nc", f"reset_{T * 1e3:g}ms_{vt}", vocv=3.6, vt=vt, start="latched",
                lever=[(0.02, 0, "B"), (t1, 1, "B")], tstop=t1 + 0.12, maxstep=100e-6, expect=(True, "stern"),
                windows={"reclose": (t1, t1 + 60e-3)}, **NC)
    for vocv in (3.3, 3.6):
        add("nc", f"cutoff_rest{vocv}V", vocv=vocv, rpol=(vocv - 0.094 - 2.85) / 0.48, pol0=vocv - 0.094 - 3.12,
            tpol=0.4, lever=[(5e-3, 1, "none")], tstop=2.5, maxstep=200e-6, expect=(False, "stern"), **NC)
    add("nc", "cutoff_rest3.6V_cycle", vocv=3.6, rpol=(3.6 - 0.094 - 2.85) / 0.48, pol0=3.6 - 0.094 - 3.12,
        tpol=0.4, lever=[(5e-3, 1, "none"), (2.5, 0, "B"), (2.6, 1, "B")], tstop=3.3, maxstep=200e-6,
        expect=(True, "stern"), checks={"before_cycle": 2.49}, **NC)
    for lev in ("open", "pressed"):
        for vt in ("lo", "typ", "hi"):
            for latch0 in ("off", "on"):
                add("nc", f"insert_{lev}_latch{latch0}_{vt}", vocv=4.2, vt=vt, start="nocell", latch0=latch0,
                    cell=[(1e-3, 1, "B")], lever=[(0.0, 1, "none")] if lev == "pressed" else [], tstop=0.5,
                    maxstep=100e-6, expect=(False, "bow"), **NC)
    add("nc", "insert_open_then_close_400ms", vocv=4.2, start="nocell", cell=[(1e-3, 1, "B")],
        lever=[(0.4, 1, "B")], tstop=0.7, maxstep=100e-6, expect=(True, "bow"), **NC)
    for vocv in (4.2, 3.7, 3.3):
        for iq in (30e-6, 1e-3):
            for d in (1e-3, 5e-3, 20e-3, 50e-3, 100e-3):
                for vt in ("lo", "hi"):
                    add("nc", f"gap_{vocv}V_iq{iq * 1e6:g}u_{d * 1e3:g}ms_{vt}", vocv=vocv, iquv=iq, vt=vt,
                        lever=[(5e-3, 1, "none")], gaps=[(0.15, d)], tstop=0.15 + d + 0.35, maxstep=100e-6,
                        expect=(None, "stern"), windows={"gap": (0.15, 0.15 + d + 0.05)}, **NC)
    for vt in ("lo", "typ", "hi"):
        add("nc", f"button_{vt}", vocv=3.7, vt=vt, lever=[(5e-3, 1, "none")], btn=[(0.1, 1, "long"), (0.3, 0, "long")],
            tstop=0.5, maxstep=100e-6, expect=(True, "bow"), **NC)
    add("nc", "standby_latched_lever_closed_3.3V", vocv=3.3, start="latched", tstop=0.3, avg=(0.2, 0.3),
        expect=(False, "stern"), **NC)
    add("nc", "standby_lever_open_3.7V", vocv=3.7, tstop=0.3, avg=(0.2, 0.3), expect=(False, "stern"), **NC)
    add("nc", "usb_lever_closed_latched_3.3V", vocv=3.3, start="latched", usb=[(0.02, 1)], tstop=0.6,
        maxstep=100e-6, expect=(False, "stern"), **NC)
    add("nc", "usb_no_cell_lever_open_then_close", start="nocell", usb=[(0.01, 1)], lever=[(0.4, 1, "B")],
        tstop=0.7, maxstep=100e-6, expect=(True, "bow"), **NC)
    add("nc", "usb_lever_open", vocv=3.7, usb=[(0.02, 1)], tstop=0.4, maxstep=100e-6, expect=(False, "stern"),
        **NC)
    # 10. USB plugged in
    add("usb", "lever_open_off", vocv=3.7, usb=[(0.02, 1)], tstop=0.4, maxstep=100e-6)
    add("usb", "lever_closed_on", vocv=3.7, lever=[(5e-3, 1, "none")], usb=[(0.15, 1)], tstop=0.5, maxstep=100e-6)
    add("usb", "lever_closed_latched_3.0V", vocv=2.98, start="latched", usb=[(0.02, 1)], tstop=0.6, maxstep=100e-6)
    add("usb", "lever_closed_latched_3.3V", vocv=3.3, start="latched", usb=[(0.02, 1)], tstop=0.6, maxstep=100e-6)
    add("usb", "no_cell_lever_open_then_close", start="nocell", usb=[(0.01, 1)], lever=[(0.4, 1, "B")],
        tstop=0.7, maxstep=100e-6)
    add("usb", "no_cell_lever_pressed", start="nocell", usb=[(0.01, 1)], lever=[(0.0, 1, "none")],
        tstop=0.5, maxstep=100e-6)
    add("usb", "unplug_lever_closed_on", vocv=3.7, lever=[(5e-3, 1, "none")], usb=[(0.0, 1), (0.2, 0)],
        tstop=0.5, maxstep=100e-6)
    # 11. standby currents
    add("standby", "lever_open_3.7V", vocv=3.7, tstop=0.3, avg=(0.2, 0.3))
    add("standby", "latched_lever_closed_3.3V", vocv=3.3, start="latched", tstop=0.3, avg=(0.2, 0.3))
    add("standby", "latched_lever_closed_2.98V", vocv=2.98, start="latched", tstop=0.3, avg=(0.2, 0.3))
    add("standby", "latched_lever_closed_3.3V_rbl1M", vocv=3.3, start="latched", rbl=1e6, tstop=0.3,
        avg=(0.2, 0.3))
    add("standby", "latched_lever_closed_3.3V_vto-0.5", vocv=3.3, start="latched", vto=-0.5, tstop=0.3,
        avg=(0.2, 0.3))
    # 12. C13 with a 1k in series: the cases where its current is largest
    for c13r in (0.0, 1000.0):
        for T in (1e-3, 3e-3):
            t1 = 0.15 + T
            add("c13r", f"reclose_{T * 1e3:g}ms_R{c13r:g}", vocv=4.2, c13r=c13r, vt="hi",
                lever=[(5e-3, 1, "none"), (0.15, 0, "none"), (t1, 1, "chatter")], tstop=t1 + 0.1,
                maxstep=100e-6, windows={"reclose": (t1, t1 + 60e-3)})
        add("c13r", f"reclose_300ms_typ_iq1000u_R{c13r:g}", vocv=4.0, c13r=c13r, iquv=1e-3,
            lever=[(5e-3, 1, "none"), (0.15, 0, "none"), (0.45, 1, "B")], tstop=0.6, maxstep=100e-6,
            windows={"reclose": (0.45, 0.51)})
        add("c13r", f"close_low_2.9V_R{c13r:g}", vocv=2.9, c13r=c13r, lever=[(5e-3, 1, "chatter")], tstop=0.2,
            windows={"close": (5e-3, 60e-3)})
        add("c13r", f"close_4.2V_R{c13r:g}", vocv=4.2, c13r=c13r, lever=[(5e-3, 1, "chatter")], tstop=0.15,
            windows={"close": (5e-3, 60e-3)})
        add("c13r", f"gap_20ms_R{c13r:g}", vocv=4.2, c13r=c13r, lever=[(5e-3, 1, "none")], gaps=[(0.15, 20e-3)],
            tstop=0.5, windows={"gap": (0.15, 0.22)})
    return C


def _case(item):
    group, label, kw = item
    try:
        return group, label, run(label, **kw)
    except Exception as exc:  # keep the other cases going
        return group, label, {"label": label, "error": f"{type(exc).__name__}: {exc}"}


# ---------------------------------------------------------------- summary
def summarise(res):
    S = {}

    def grp(g):
        return {k.split("/", 1)[1]: v for k, v in res.items() if k.startswith(g + "/") and "error" not in v}

    c = grp("close")
    if c:
        S["close"] = {
            "all_on": all(v["light_on_end"] for v in c.values()),
            "mode_kept": all(v["mode_end"] == "stern" for v in c.values()),
            "lever_peak_A_max": max(v["lever_peak_A"] for v in c.values()),
            "vbat_dip_min_V": {k: v["windows"]["close"]["vbat_min_V"] for k, v in c.items() if k.endswith("_B")},
            "q6_energy_mJ_max": max(v["windows"]["close"]["q6_energy_mJ"] for v in c.values()),
            "q6_peak_W_max": max(v["windows"]["close"]["q6_peak_W"] for v in c.values()),
            "turn_on_ms": {k: v["driver_starts_t_ms"][:1] for k, v in c.items() if k.endswith("_none")},
            "failures": [k for k, v in c.items() if not v["light_on_end"] or v["mode_end"] != "stern"],
        }
    c = grp("low")
    if c:
        S["low"] = {k: {"on_end": v["light_on_end"], "starts": v["driver_starts"],
                        "q6_mJ": v["q6_energy_mJ"]} for k, v in c.items()}
    c = grp("reclose")
    if c:
        S["reclose"] = {k: {"on_end": v["light_on_end"], "mode": v["mode_end"],
                            "lever_peak_A": v["windows"]["reclose"]["lever_peak_A"],
                            "vbat_min_V": v["windows"]["reclose"]["vbat_min_V"],
                            "q6_peak_A": v["windows"]["reclose"]["q6_peak_A"],
                            "vsw_at_close_min_V": v["windows"]["reclose"]["vsw_min_V"],
                            "u5_11_mA": v["windows"]["reclose"]["u5_11_mA"]} for k, v in c.items()}
    c = grp("cutoff")
    if c:
        S["cutoff"] = {k: {"on_end": v["light_on_end"], "latch": v["latch_end"], "starts": v["driver_starts"],
                           "stops_ms": v["driver_stops_t_ms"], "supv_max": v["supv_V"][1],
                           "q6_mJ": v["q6_energy_mJ"], "q6_W": v["q6_peak_W"]} for k, v in c.items()}
    c = grp("reset")
    if c:
        S["reset"] = {k: {"on_end": v["light_on_end"], "vsw_min_V": v["windows"]["reclose"]["vsw_min_V"]}
                      for k, v in c.items()}
    c = grp("insert")
    if c:
        S["insert"] = {k: {"on_end": v["light_on_end"], "mode": v["mode_end"], "starts": v["driver_starts"],
                           "starts_ms": v["driver_starts_t_ms"], "q6_mJ": v["q6_energy_mJ"],
                           "lever_peak_A": v["lever_peak_A"]} for k, v in c.items()}
    for gname in ("gap", "gapfix"):
        c = grp(gname)
        if c:
            S[gname] = {k: {"on_end": v["light_on_end"], "mode": v["mode_end"], "u6_vcc_min": v["u6_vcc_min_V"],
                            "u5_9_max": v["u5_9_max_V"], "clears": len(v["u6_clears_t_ms"]),
                            "clocks": len(v["u6_clocks_t_ms"]), "supv_min": v["supv_V"][0],
                            "vlogic_min": v.get("vlogic_min_V")} for k, v in c.items()}
            S[gname + "_failures"] = [k for k, v in c.items()
                                      if not k.startswith(("standby", "close", "insert", "button", "reclose",
                                                           "cutoff", "remove"))
                                      and (v["mode_end"] != "stern" or not v["light_on_end"])]
    c = grp("button")
    if c:
        S["button"] = {k: {"mode_end": v["mode_end"], "flips": len(v["mode_flips_t_ms"]),
                           "clocks": len(v["u6_clocks_t_ms"]), "on_end": v["light_on_end"]} for k, v in c.items()}
    c = grp("usb")
    if c:
        S["usb"] = {k: {"on_end": v["light_on_end"], "mode": v["mode_end"], "starts": v["driver_starts"],
                        "latch": v["latch_end"]} for k, v in c.items()}
    c = grp("standby")
    if c:
        S["standby"] = {k: v["standby"] for k, v in c.items()}
    c = grp("c13r")
    if c:
        S["c13r"] = {k: {"u5_11_mA": v["pin_mA"]["u5_11"], "u9_mA": v["pin_mA"]["u9_drain"],
                         "c13_mA": v["pin_mA"]["c13"], "on_end": v["light_on_end"]} for k, v in c.items()}
    c = grp("final")
    if c:
        S["final"] = {k: {"on_end": v["light_on_end"], "mode": v["mode_end"], "latch": v["latch_end"],
                          "starts": v["driver_starts"], "mode_flips": len(v["mode_flips_t_ms"]),
                          "lever_peak_A": v["lever_peak_A"],
                          "window_lever_peak_A": {w: x.get("lever_peak_A") for w, x in v.get("windows", {}).items()},
                          "vbat_min_V": v["vbat_min_V"], "q6_mJ": v["q6_energy_mJ"],
                          "vlogic_min_V": v.get("vlogic_min_V"), "u5_11_mA": v["pin_mA"]["u5_11"],
                          "u9_mA": v["pin_mA"]["u9_drain"], "standby": v.get("standby")} for k, v in c.items()}
        S["final_failures"] = [k for k, v in c.items() if "expect" in v and (
            (v["expect"][0] is not None and v["light_on_end"] != v["expect"][0])
            or v["mode_end"] != v["expect"][1])]
    c = grp("nc")
    if c:
        S["nc"] = {k: {"on_end": v["light_on_end"], "mode": v["mode_end"], "latch": v["latch_end"],
                       "starts": v["driver_starts"], "lever_peak_A": v["lever_peak_A"], "vbat_min_V": v["vbat_min_V"],
                       "q6_mJ": v["q6_energy_mJ"], "nc_peak_mA": v.get("nc_peak_mA"),
                       "u5_11_mA": v["pin_mA"]["u5_11"], "standby": v.get("standby")} for k, v in c.items()}
        S["nc_failures"] = [k for k, v in c.items() if "expect" in v and (
            (v["expect"][0] is not None and v["light_on_end"] != v["expect"][0])
            or v["mode_end"] != v["expect"][1])]
    for variant, sel in (("plan", lambda k: not k.startswith(("nc/", "final/"))),
                         ("nc", lambda k: k.startswith("nc/")), ("final", lambda k: k.startswith("final/"))):
        pins = {}
        for k, v in res.items():
            if "pin_mA" not in v or not sel(k):
                continue
            for pin, (lo, hi) in v["pin_mA"].items():
                if pin.endswith("vcc") or pin == "c13":
                    continue
                cur = pins.get(pin)
                if cur is None or max(abs(lo), abs(hi)) > cur[0]:
                    pins[pin] = (round(max(abs(lo), abs(hi)), 2), k)
        S[f"pin_peak_mA_{variant}"] = pins
    out = {"legend": {
        "final": "the chosen circuit (DEFAULTS): 1k in series with C13, VLOGIC (SD103AWS + 1 uF) for U5, U6, "
                 "C11 and R20, bleeder R45 100k, SW3 COM on VBAT / NO on VSW, NC unused",
        "plan": "the plan's circuit as first drawn (no 1k on C13, U5/U6 on VBAT); groups close, low, reclose, "
                "cutoff, reset, insert, gap, button, usb, standby, and the trials gapfix and c13r on it",
        "nc_option": "rejected option: SW3 NC contact to GND through 100R, no bleeder, 1k on C13, VLOGIC"},
        "final": {k: S[k] for k in ("final", "final_failures", "pin_peak_mA_final") if k in S},
        "nc_option": {k: S[k] for k in ("nc", "nc_failures", "pin_peak_mA_nc") if k in S},
        "plan": {k: v for k, v in S.items() if not k.startswith(("final", "nc", "pin_peak_mA_final"))}}
    return out


def dump(doc: dict) -> str:
    """JSON with one line per case, so that the file stays short and a diff shows which cases changed."""
    head = json.dumps({k: v for k, v in doc.items() if k != "cases"}, indent=1)
    lines = ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in doc["cases"].items())
    return head[:-2] + ',\n "cases": {\n' + lines + "\n }\n}\n"


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.phase("load")
        out_path = _ARGS.out or os.path.join(HERE, "results_lever.json")
        allc = cases()
        if _ARGS.only:
            allc = [c for c in allc if c[0] in _ARGS.only]
        old = {}
        if _ARGS.only and os.path.exists(out_path):
            old = json.load(open(out_path)).get("cases", {})
        workers = max(1, min(_ARGS.workers, len(allc), os.cpu_count() or 1))
        rec.work["cases"] = len(allc)
        rec.work["workers"] = workers
        rec.phase("simulate")
        res = dict(old)
        with ProcessPoolExecutor(workers) as ex:
            for group, label, out in ex.map(_case, allc):
                res[label] = out
                flag = out.get("error") or ("on" if out.get("light_on_end") else "off") + "/" + str(out.get("mode_end"))
                print(label, flag, flush=True)
        rec.phase("write")
        doc = {"version": VERSION,
               "model": {"defaults": {k: v for k, v in DEFAULTS.items() if not isinstance(v, (tuple, list))},
                         "vt_plus": VTP, "vt_minus": VTM, "bounce_ms": BOUNCE},
               "summary": summarise(res), "cases": dict(sorted(res.items()))}
        with open(out_path, "w") as f:
            f.write(dump(doc))
        errs = [k for k, v in res.items() if "error" in v]
        if errs:
            rec.error = f"{len(errs)} cases failed"
            print("failed:", errs)
