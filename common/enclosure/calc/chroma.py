"""Dominant wavelength against the Annex I red and green chromaticity boxes (enclosure report, section 2).

Prints the CIE x, y of LEDs of several dominant wavelengths and whether each is inside its box;
writes nothing.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/chroma.py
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
def g(x,mu,s1,s2):
    s=s1 if x<mu else s2; return math.exp(-0.5*((x-mu)/s)**2)
def cmf(l):
    return (1.056*g(l,599.8,37.9,31.0)+0.362*g(l,442.0,16.0,26.7)-0.065*g(l,501.1,20.4,26.2),
            0.821*g(l,568.8,46.9,40.5)+0.286*g(l,530.9,16.3,31.1),
            1.217*g(l,437.0,11.8,36.0)+0.681*g(l,459.0,26.0,13.8))
L=[380+0.5*i for i in range(801)]; C=[cmf(l) for l in L]
locus=[(a/(a+b+c),b/(a+b+c)) for a,b,c in C]
def xy(pk,fw):
    s=fw/2.3548; A=B=Cc=0
    for l,(a,b,c) in zip(L,C):
        w=math.exp(-0.5*((l-pk)/s)**2); A+=w*a;B+=w*b;Cc+=w*c
    t=A+B+Cc; return (A/t,B/t)
W=(1/3,1/3)
LA=[math.atan2(p[1]-W[1],p[0]-W[0]) for p in locus]
def domwl(p):
    a=math.atan2(p[1]-W[1],p[0]-W[0])
    i=min(range(len(L)),key=lambda k:abs(math.remainder(LA[k]-a,2*math.pi))); return L[i]
def inside(p,poly):
    s=[]
    for i in range(len(poly)):
        a,b=poly[i],poly[(i+1)%len(poly)]
        s.append((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))
    return all(v>=0 for v in s) or all(v<=0 for v in s)
green=[(0.028,0.385),(0.009,0.723),(0.300,0.511),(0.203,0.356)]
red=[(0.680,0.320),(0.660,0.320),(0.735,0.265),(0.721,0.259)]
def find(dom,fw):
    best=None; pk=dom-20
    while pk<dom+20:
        p=xy(pk,fw); d=domwl(p)
        if best is None or abs(d-dom)<best[0]: best=(abs(d-dom),pk,p)
        pk+=0.5
    return best
def main():
    for name,box,fw,doms in [("red",red,18,[612,614,616,618,619,620,624,629]),("green",green,30,[495,500,505,508,510,512,515,520,525,530])]:
        for dm in doms:
            _,pk,p=find(dm,fw)
            print(f"{name} dom {dm} (peak {pk:.1f}, FWHM {fw}): x={p[0]:.4f} y={p[1]:.4f} inside={inside(p,box)}")
    print("--- red reordered, edge x+y<=1.001 tolerance")
    for dm in [612,613,614,615,616,619,624,629]:
        _,pk,p=find(dm,18)
        print(dm, f"x={p[0]:.4f} y={p[1]:.4f}", "y<=0.320:",p[1]<=0.320, "x+y:",round(p[0]+p[1],4), "below purple edge:", (p[1]-0.259) >= (0.320-0.259)/(0.660-0.721)*(p[0]-0.721))
    print("green edge limit y at x:", [ (dm, round(find(dm,30)[2][1],4), round(0.723-0.212/0.291*(find(dm,30)[2][0]-0.009),4)) for dm in (507,508,509,510)])
    for fw in (20,25,35):
        for dm in (505,508,510):
            p=find(dm,fw)[2]; print("green fwhm",fw,dm,round(p[0],4),round(p[1],4),inside(p,green))


if __name__ == "__main__":
    with perflog.run(__file__, VERSION):
        main()
