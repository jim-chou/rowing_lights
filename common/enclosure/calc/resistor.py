"""Resistor drive over an 8 h discharge of one 1200 mAh cell (enclosure report, section A2).

Searches for the red and green resistors that give equal flux at hour 8, then prints the discharge
for typical and worst-case LEDs. Writes nothing.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/resistor.py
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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import math
# OCV vs SoC (generic LCO/NMC at ~C/8)
OCV=[(1.0,4.20),(0.9,4.06),(0.8,3.96),(0.7,3.88),(0.6,3.81),(0.5,3.76),(0.4,3.72),(0.3,3.68),(0.2,3.62),(0.1,3.48),(0.05,3.36),(0.0,3.00)]
def ocv(s):
    for (s1,v1),(s0,v0) in zip(OCV,OCV[1:]):
        if s>=s0: return v0+(v1-v0)*(s-s0)/(s1-s0)
    return 3.0
RINT=0.15; VDROP=0.03; CAP=1.2  # Ah
RD=10.0
LEDS={ # V0 (Vf intercept), flux model
 "red_typ":dict(V0=1.80, flux=lambda I:2.5*(I/0.020)),          # LL-483 typ 0.8cd@20mA, 120deg -> 2.5 lm
 "red_min":dict(V0=1.80, flux=lambda I:2.5*0.625*(I/0.020)),    # min 0.5cd
 "red_minVfmax":dict(V0=2.20, flux=lambda I:2.5*0.625*(I/0.020)),
 "grn_typ":dict(V0=2.60, flux=lambda I:10.0*(I/0.030)**0.85),   # OSG5GP56A1A 10 lm typ @30mA
 "grn_min":dict(V0=2.60, flux=lambda I:9.0*(I/0.030)**0.85),
 "grn_minVfmax":dict(V0=3.10, flux=lambda I:9.0*(I/0.030)**0.85),
}
def ileds(V,R,V0):
    return max(0.0,(V-V0)/(R+RD))
def sim(Rr,Rg,hours=8.0,dt=1/60,rk="red_typ",gk="grn_typ",report=False):
    s=1.0;t=0;rows=[]
    while t<hours-1e-9:
        # solve V with load current (fixed point)
        V=ocv(s)
        for _ in range(20):
            Ir=ileds(V,Rr,LEDS[rk]["V0"]); Ig=ileds(V,Rg,LEDS[gk]["V0"])
            I=6*(Ir+Ig); V=ocv(s)-I*RINT-VDROP
        if report and abs(t-round(t))<dt/2: rows.append((round(t),V,Ir*1e3,Ig*1e3,I*1e3,6*LEDS[rk]["flux"](Ir),6*LEDS[gk]["flux"](Ig)))
        s-=I*dt/CAP; t+=dt
        if s<=0: return None
    rows.append((8,V,Ir*1e3,Ig*1e3,I*1e3,6*LEDS[rk]["flux"](Ir),6*LEDS[gk]["flux"](Ig)))
    return s,rows
def main(rec=None):
    # search resistors: maximize min(end flux red_min, grn_min) subject to 8h completing with >=5% SoC left (aging/cold reserve)
    best=None
    rrs=range(40,300,2); rgs=range(15,400,5)
    if rec is not None:
        rec.work["grid"] = len(rrs) * len(rgs)
    for Rr in rrs:
        for Rg in rgs:
            r=sim(Rr,Rg,dt=1/12,rk="red_min",gk="grn_min")
            if r is None or r[0]<0.05: continue
            # end flux
            _,rows=sim(Rr,Rg,dt=1/12,rk="red_min",gk="grn_min",report=True)
            fr,fg=rows[-1][5],rows[-1][6]
            score=min(fr/1.0,fg/1.0)   # equalise red/green end flux
            if best is None or score>best[0]: best=(score,Rr,Rg)
    print("best (equal end flux, min bins):",best)
    Rr,Rg=best[1],best[2]
    for rk,gk in [("red_typ","grn_typ"),("red_min","grn_min"),("red_minVfmax","grn_minVfmax")]:
        s,rows=sim(Rr,Rg,rk=rk,gk=gk,report=True)
        print(f"\n{rk}/{gk}: SoC left {s*100:.0f}%")
        print(" h   Vcell  Ir(mA) Ig(mA) Icell  red lm/side  grn lm/side")
        for r in rows: print(f"{r[0]:2d}  {r[1]:.2f}  {r[2]:5.1f}  {r[3]:5.1f}  {r[4]:5.0f}   {r[5]:5.2f}      {r[6]:5.2f}")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(rec)
