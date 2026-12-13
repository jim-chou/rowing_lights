"""Power budget, string currents and intensity at the COLREGs check points (enclosure report, sections 3 and 4).

Six red and six green straw-hat LEDs on boost drivers from one 1200 mAh cell for 8 h, with and
without a vertical lens. Prints the tables; writes nothing.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/budget.py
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
V_CELL,I_CELL,ETA=3.7,0.150,0.85
I_OVH=0.005
P_LED=V_CELL*(I_CELL-I_OVH)*ETA
VFR,VFG,VFB=2.1,3.1,0.2
I=P_LED/(6*VFR+VFB+6*VFG+VFB)
def m_of(fwhm): return math.log(0.5)/math.log(math.cos(math.radians(fwhm/2)))
def side(I0,fwhm,aims,az,el,Gv=1.0,fwhm_v=None):
    m=m_of(fwhm); tot=0
    for a in aims:
        # horizontal part from LED pattern, vertical either from LED pattern or lens
        if fwhm_v is None:
            c=math.cos(math.radians(el))*math.cos(math.radians(az-a))
            tot+= I0*(c**m if c>0 else 0)
        else:
            c=math.cos(math.radians(az-a))
            h=c**m if c>0 else 0
            v=Gv*math.exp(-4*math.log(2)*(el/fwhm_v)**2)
            tot+=I0*h*v
    return tot
def aims(n,lo,hi): return [lo+(hi-lo)*(i+0.5)/n for i in range(n)]
A=aims(6,0,112.5)
T_LENS=0.88; MF=0.92*0.90*0.95
cases={
 "Red OSR5MA56A1A ds min 3.0cd@20mA":(3.0,100,0.80),
 "Red plausible 0.8cd@20mA (LL-483VC1C typ)":(0.8,120,0.80),
 "Red plausible 0.5cd@20mA (LL-483VC1C min)":(0.5,120,0.80),
 "Green OSG3DA56A1A min 2.18cd@20mA":(2.18,100,0.95),
}
pts=[("centre 56deg, 0el",56.25,0),("dead ahead 0deg",0,0),("107.5deg",107.5,0),("112.5deg (50% ok)",112.5,0),("0deg,+5el",0,5),("0deg,+7.5el",0,7.5),("0deg,+25el",0,25),("107.5,+5el",107.5,5)]
# current needed for red plausible 0.8 to reach 1.35 cd worst point with G=1.4 sail optic
def worst(I0,fw,Gv,fv):
    req=[]
    for az in [x*0.5 for x in range(0,216)]:
        for el in (0,5):
            req.append(side(I0,fw,A,az,el,Gv,fv)/1.0)
    return min(req)


def main(rec=None):
    print(f"P_LED={P_LED*1000:.0f} mW  equal current I={I*1000:.1f} mA  red string {6*VFR:.1f}V (max {6*2.4:.1f}) green {6*VFG:.1f}V (max {6*3.6:.1f})")
    print(f"cell P={V_CELL*I_CELL*1000:.0f} mW  Rsense={0.2/I:.1f} ohm  Dmax at 3.0V green: {1-3.0*ETA/(6*VFG+VFB):.2f}")
    print("aims",[round(a,1) for a in A])
    for opt,Gv,fv in [("bare LEDs, no vertical optic",1,None),("vertical cyl. lens G=1.4 FWHMv=56 (sail)",1.4,56),("vertical cyl. lens G=3 FWHMv=20 (power)",3.0,20)]:
        print("\n==",opt)
        for name,(I20,fw,kt) in cases.items():
            I0=I20*(I/0.020)*kt*T_LENS*MF
            row=[f"{side(I0,fw,A,az,el,Gv,fv):.2f}" for _,az,el in pts]
            print(f"{name:45s} I0eff/LED={I0:.3f}  "+"  ".join(row))
    print("points:",[p[0] for p in pts])
    print(f"factors: I/20mA={I/0.02:.3f} T_lens={T_LENS} MF={MF:.3f}")
    for nm,(I20,fw,kt) in cases.items():
        for Gv,fv,lab in [(1,None,"bare"),(1.4,56,"sail"),(3,20,"power")]:
            unit=I20*(1/0.020)*kt*T_LENS*MF  # cd per A
            w=worst(unit,fw,Gv,fv)  # cd at worst point per 1 A per LED
            need=1.35/w
            print(f"{nm:45s} {lab:5s} worst-point cd/mA={w/1000:.4f}  mA per LED for 1.35cd: {need*1000:.1f}")
    if rec is not None:
        rec.work["cases"] = len(cases)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(rec)
