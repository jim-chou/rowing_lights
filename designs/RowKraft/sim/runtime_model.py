"""Runtime model for the RowKraft-pattern lights: a Li-ion cell feeding resistor-ballasted red and green LEDs.

    python designs/RowKraft/sim/runtime_model.py

Prints, for the original RowKraft board and for the protected-18650 cases (the assemblyRequired design, deleted
2026-12-12; its files are in git history), the starting current, the mean current per
colour, the hours until the cell reaches 3.0 V under load and the hours until green falls to a quarter of its
starting current. Writes nothing. The LED curves are generic fits (red AlInGaP about 2.07 V at 20 mA, green InGaN
about 3.25 V at 20 mA) and the cell curve is a low-rate NCR18650GA-style open-circuit curve, so read the results
as +/-15 %. The protected cell is modelled as 3350 mAh with 0.15 ohm including its protection board, plus
0.2 ohm for the PTC fuse F1 (Bourns MF-R110, about 0.1-0.31 ohm). Also prints the worst green LED current on a full
cell for a low-voltage batch (forward voltage 0.35 V under the typical curve), against the C5SMF-GJF's 35 mA maximum.
Takes no arguments.
"""
import sys

if __name__ == "__main__" and {"-h", "--help"} & set(sys.argv[1:]):
    print(__doc__)
    sys.exit()
if __name__ == "__main__" and sys.argv[1:]:
    sys.exit(f"unknown arguments: {' '.join(sys.argv[1:])} (see --help)")

import math

OCV = [(0,4.18),(5,4.08),(10,4.02),(20,3.93),(30,3.84),(40,3.76),(50,3.68),(60,3.60),(70,3.52),(80,3.42),(90,3.25),(95,3.08),(100,2.75)]  # % discharged -> V
def ocv(dod):
    for (a,va),(b,vb) in zip(OCV,OCV[1:]):
        if dod<=b: return va+(vb-va)*(dod-a)/(b-a)
    return OCV[-1][1]
RED = (1.80,0.050,6.0); GRN = (2.71,0.090,13.5)      # V0, slope per ln(mA), series ohms
def vf(m,i): return m[0]+m[1]*math.log(max(i,1e-6)*1000)+m[2]*i if i>1e-6 else m[0]-0.3
def i_led(m,v,r):
    lo,hi=0.0,0.2
    for _ in range(50):
        mid=(lo+hi)/2
        if vf(m,mid)+mid*r<v: lo=mid
        else: hi=mid
    return lo
def run(cap_mah,n_red,r_red,n_grn,r_grn,r_int=0.12,shared=False,v_end=3.0,dt=30):
    q=0;t=0;log=[]
    while True:
        dod=100*q/cap_mah; e=ocv(dod); v=e
        for _ in range(30):
            if shared: ir=i_led(RED,v,r_red*n_red)*n_red; ig=i_led(GRN,v,r_grn*n_grn)*n_grn
            else: ir=i_led(RED,v,r_red)*n_red; ig=i_led(GRN,v,r_grn)*n_grn
            v=e-(ir+ig)*r_int
        if v<v_end or dod>=100 or t>40*3600: break
        log.append((t/3600,v,ir,ig)); q+=(ir+ig)*1000*dt/3600; t+=dt
    return log
def report(name,log,n_red,n_grn):
    h=log[-1][0]; ar=sum(l[2] for l in log)/len(log); ag=sum(l[3] for l in log)/len(log)
    # "useful" runtime: green current still >= 25 % of its starting value
    g0=log[0][3]; hu=next((l[0] for l in log if l[3]<0.25*g0),h)
    print('%-34s start %3.0f mA (red %4.1f/LED, green %4.1f/LED) | mean red %5.1f mA, green %5.1f mA | to cut-off %4.1f h | green >=25%% for %4.1f h'%(name,(log[0][2]+log[0][3])*1000,log[0][2]/n_red*1000,log[0][3]/n_grn*1000,ar*1000,ag*1000,h,hu))
    return h,hu
if __name__ == '__main__':
    report('RowKraft 1000 mAh, 6R/15R + 6G/27R', run(1000, 6, 15, 6, 27, r_int=0.2, shared=True), 6, 6)
    R_CELL, R_FUSE = 0.15, 0.2
    LOW_GRN = (GRN[0] - 0.35,) + GRN[1:]
    for n in (6, 8, 10, 12):
        for rg in (27, 33):
            log = run(3350, n, 100, n, rg, r_int=R_CELL + R_FUSE)
            report('protected 18650, %d+%d, 100R/%dR' % (n, n, rg), log, n, n)
    for rg in (27, 33):
        worst = i_led(LOW_GRN, 4.18 - 0.5 * (R_CELL + R_FUSE), rg) * 1000
        print('worst green LED current, full cell, low-Vf batch, %dR: %4.1f mA (C5SMF-GJF maximum 35 mA)' % (rg, worst))
