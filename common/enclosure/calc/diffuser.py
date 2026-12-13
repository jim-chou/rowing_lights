"""Diffuser wall materials, transmission against thickness and the light budget at hour 8
(enclosure report, sections A4 to A7).

Prints the tables; writes nothing. The flux at hour 8 comes from resistor.py.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/diffuser.py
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
G_UNI=2/math.pi**2; G_CONC=1/math.pi; G_FWD=1/math.pi**2
TF=0.92; A=0.02
# reference points (T at t mm) -> S per mm, nonabsorbing KM with Fresnel
mats={
 "PMMA Satinice 0D010 DF (weak diffuser)":(0.82,3),
 "PMMA Satinice WH10 DC (white, good hiding)":(0.70,3),
 "PMMA Satinice WH02 / opal 'white' (dense)":(0.44,3),
 "PC Makrolon DQ high-T (~DQ5122-like)":(0.85,2),
 "PC Makrolon DQ mid (~DQ5142-like)":(0.65,2),
 "PC Makrolon DQ dense (~DQ5162-like)":(0.57,2),
 "HDPE natural (estimate)":(0.50,1.5),
 "LDPE natural (estimate, weak diffuser)":(0.80,1.0),
}
def T_of(S,t): return TF/(1+S*t)
S={}
for k,(T0,t0) in mats.items():
    if T0>=TF: T0=TF-0.01
    S[k]=(TF/T0-1)/t0
def Teff(T,rb):
    rw=max(0,1-T-A); return T/(1-rw*rb)
# flux at 8 h from resistor sim, per side (lm), at 25C
cases={"red typ":11.70,"red min":7.31,"red min,Vf max":6.43,"grn typ":8.08,"grn min":7.27,"grn min,Vf max":4.98}
temp={"red":0.85,"grn":0.97}; MF=0.85; CAPS=0.92
# max thickness for target T_eff
def tmax(k,Treq,rb):
    t=0.0
    while t<10:
        if Teff(T_of(S[k],t+0.05),rb)<Treq: return t
        t+=0.05
    return 10


def main():
    print(f"G abeam uniform={G_UNI:.3f}  concentrated={G_CONC:.3f}  dead-ahead uniform={G_FWD:.3f}")
    print("\nMaterial: wall T (and T_eff with white backing rho_b=0.85) at 1/1.5/2/3/4 mm")
    for k in mats:
        cells=[f"{T_of(S[k],t):.2f}({Teff(T_of(S[k],t),0.85):.2f})" for t in (1,1.5,2,3,4)]
        print(f"{k:45s} "+"  ".join(cells))
    print("\nRequired T_eff (wall+recycling) for I_abeam>=0.9 cd (and 1.35 cd) at 8 h; uniform G=0.203 / concentrated 0.318")
    for k,phi in cases.items():
        ph=phi*temp[k[:3]]*MF*CAPS
        out=[]
        for Ireq in (0.9,1.35):
            for G in (G_UNI,G_CONC):
                out.append(Ireq/(G*ph))
        print(f"{k:16s} phi_in={ph:5.2f} lm  T_eff: 0.9cd uni {out[0]:.2f} conc {out[1]:.2f} | 1.35cd uni {out[2]:.2f} conc {out[3]:.2f}")
    print("\nmax wall thickness (mm) for T_eff >= target, rho_b=0.85 / 0.95")
    for Treq in (0.60,0.70,0.80,0.90):
        print("T_eff>=",Treq)
        for k in mats: print(f"   {k:45s} {tmax(k,Treq,0.85):4.1f} / {tmax(k,Treq,0.95):4.1f}")
    for nm,I0 in [("red typ @15.6mA",0.8*15.6/20),("red typ @22.5mA",0.8*22.5/20),("grn typ @2.8mA",3.0*(2.8/30)**0.85),("grn typ @5.3mA",3.0*(5.3/30)**0.85)]:
        d=0.021
        print(f"{nm:18s} I0={I0:.2f} cd/LED  6x={6*I0:.2f} cd  wall E at {d*1000:.0f} mm={I0/d**2:.0f} lx")
    for R,H in [(0.0285,0.06),(0.0285,0.10),(0.0285,0.115),(0.04,0.10)]:
        print(f"R={R*1000:.1f} H={H*1000:.0f} mm: L needed for 0.9 cd = {0.9/(2*R*H):.0f} cd/m2; for 1.35 = {1.35/(2*R*H):.0f}")
    print("\n=== wall T_eff vs backing rho_b (0 = dark/green board, 0.6 = white mask with parts, 0.85 = white reflector film)")
    for k in mats:
        print(f"{k:45s} "+"  ".join(f"{t}mm:"+"/".join(f"{Teff(T_of(S[k],t),rb):.2f}" for rb in (0,0.6,0.85)) for t in (1,2,3)))
    print("\n=== budget at 8 h: I_abeam = G * T_eff * phi_in   (phi_in includes temp, MF 0.85, caps 0.92)")
    designs=[("WH10-type 2mm, G=0.25 (medium diffuser)",T_of(S["PMMA Satinice WH10 DC (white, good hiding)"],2),0.25),
             ("0D010 DF / DQ high-T 2mm, G=0.30 (weak)",T_of(S["PMMA Satinice 0D010 DF (weak diffuser)"],2),0.30),
             ("WH02 / dense opal 3mm, G=0.203",T_of(S["PMMA Satinice WH02 / opal 'white' (dense)"],3),0.203),
             ("HDPE natural 2mm (est), G=0.203",T_of(S["HDPE natural (estimate)"],2),0.203)]
    for dn,T,G in designs:
        print(dn, f"T={T:.2f}")
        for rb in (0,0.6,0.85):
            te=Teff(T,rb)
            row=[]
            for k,phi in cases.items():
                ph=phi*temp[k[:3]]*MF*CAPS; row.append(f"{k}:{G*te*ph:.2f}")
            print(f"   rho_b={rb}: T_eff={te:.2f}  "+"  ".join(row))


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["materials"] = len(mats)
        main()
