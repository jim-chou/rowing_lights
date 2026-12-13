"""Intensity of the RowKraft beacon bow light through its white tube (enclosure report, section R3).

model() is used by rowkraft_cases.py. Run directly, it prints the first estimate's geometry for
several wall transmissions; writes nothing.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/rowkraft.py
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
# geometry (mm) estimated from RowKraft photos
R=24.5; H=78.0          # inner radius, lit (body) height
XC=16.0                 # LED column offset fore/aft from tube centre (two columns)
Y0=4.0                  # emission point height above board face (straw hat dome)
P=19.0                  # LED pitch along axis, 3 per column
def leds(xc=XC,p=P):
    zc=H/2; return [(sx*xc,Y0,zc+k*p) for sx in (1,-1) for k in (-1,0,1)]
def m_of(f): return math.log(0.5)/math.log(math.cos(math.radians(f/2)))
NPSI=180; NZ=78
def model(T,rho_b=0.75,A=0.03,fwhm=110,I0=1.0,xc=XC,p=P,cap_rho=0.6):
    m=m_of(fwhm); L=leds(xc,p)
    dpsi=math.pi/NPSI; dz=H/NZ; dA=R*dpsi*dz
    E=[[0.0]*NZ for _ in range(NPSI)]
    phi_wall=0.0
    for i in range(NPSI):
        psi=(i+0.5)*dpsi; cx,cy=math.cos(psi),math.sin(psi)
        for j in range(NZ):
            z=(j+0.5)*dz; e=0
            for (lx,ly,lz) in L:
                vx,vy,vz=R*cx-lx,R*cy-ly,z-lz; d2=vx*vx+vy*vy+vz*vz; d=math.sqrt(d2)
                ct=vy/d
                if ct<=0: continue
                ci=(vx*cx+vy*cy)/d
                if ci<=0: continue
                e+=I0*ct**m*ci/(d2*1e-6)
            E[i][j]=e; phi_wall+=e*dA*1e-6
    phi_led=6*I0*2*math.pi/(m+1)
    phi_lost_ends=phi_led-phi_wall           # light reaching caps/ends (top cap, bottom)
    # recycling: wall reflects rho_w; reflected light + cap-returned light hits board/wall; uniform redistribution
    rho_w=max(0,1-T-A); Awall=math.pi*R*H*1e-6
    recyc_in=phi_wall*rho_w + phi_lost_ends*cap_rho   # flux bounced back into cavity
    # fraction of cavity flux that lands on wall per bounce ~ wall area/(wall+board+ends)
    Aboard=2*R*H*1e-6; Aends=math.pi*R*R*1e-6   # one half-disc per end x2
    fw=Awall/(Awall+Aboard+Aends)
    rc=fw*rho_w+(1-fw)*rho_b*1.0  # average cavity reflectance seen by recycled light
    # flux of recycled light eventually hitting wall (geometric series)
    to_wall=recyc_in*rho_b*fw/(1-rc) + recyc_in*fw/(1-rc)*0  # first hits board (rho_b) then distributes
    Er=to_wall/Awall
    def I_dir(az_deg,el_deg=0):
        a=math.radians(az_deg); e=math.radians(el_deg)
        ux,uy,uz=math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)
        s=0
        for i in range(NPSI):
            psi=(i+0.5)*dpsi; cv=math.cos(psi)*ux+math.sin(psi)*uy
            if cv<=0: continue
            for j in range(NZ):
                s+=T*(E[i][j]+Er)/math.pi*cv*dA*1e-6
        return s
    return dict(phi_led=phi_led,phi_wall=phi_wall,Er_share=Er*Awall/phi_led,I=I_dir,Emax=max(max(r) for r in E))
if __name__=="__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["grid"] = [NPSI, NZ]
        base=model(1.0,rho_b=0,A=0)   # pure geometry with T=1, no recycling
        print(f"LED flux (6 LEDs, I0=1cd)={base['phi_led']:.2f} lm; direct to wall={base['phi_wall']:.2f} lm ({base['phi_wall']/base['phi_led']*100:.0f}%), peak wall E={base['Emax']:.0f} lx/cd")
        for az in (0,22.5,45,67.5,90,112.5,135,157.5):
            print(f"  T=1, no recycle: I({az})={base['I'](az):.3f} cd per cd of LED I0")
        print()
        for T in (0.45,0.55,0.65,0.75,0.85):
            for rb in (0.0,0.75):
                mo=model(T,rho_b=rb)
                Ia=mo['I'](90); I0f=mo['I'](0); Ia2=mo['I'](45)
                print(f"T={T:.2f} rho_b={rb}: I_abeam/I0={Ia:.3f}  I_45/I0={Ia2:.3f}  I_dead-ahead/I0={I0f:.3f}  -> I0 per LED for 0.9cd abeam={0.9/Ia:.2f} cd, for 0.9 at 45deg={0.9/Ia2:.2f}")
