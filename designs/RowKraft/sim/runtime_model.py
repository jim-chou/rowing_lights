"""Runtime model for the RowKraft-pattern lights: a Li-ion cell feeding resistor-ballasted red and green LEDs.

    python designs/RowKraft/sim/runtime_model.py                    every build, then the 18650 study
    python designs/RowKraft/sim/runtime_model.py --build stern      one build (repeatable): original, bow, jlcpcb, stern
    python designs/RowKraft/sim/runtime_model.py --study 18650      only the protected-18650 study

The builds are the RowKraft board's parts lists (designs/RowKraft/combined/board.json, "builds"; the USB-C board,
combined_usbc, takes the same LED builds): each bank is six LEDs in parallel on one resistor, on the 1200 mAh cell (the YDL603450, RX-20)
with 0.2 ohm in the cell and switch.
  original  as photographed: red bank on 15 ohm, green on 27 ohm, the original's LEDs
  bow       fab/bom.csv: Cree C5SMF-RJE red on R2 33 ohm, Cree C5SMF-GJE green on R1 47 ohm (green curve 0.3 V up)
  jlcpcb    fab/jlcpcb/bom.csv: Cree red on 33 ohm, TOGIALED straw-hat green C331033 on 47 ohm (RX-7)
  stern     fab/stern/bom.csv: Cree C535A-WJN white in all twelve places, R1 and R2 8.25 ohm (white 3.2 V at 20 mA)
For each build it prints the starting current, the mean current per bank, the hours until the cell reaches 3.0 V
under load and the hours until the second bank falls to a quarter of its starting current, then the current the
power switch carries on a full cell against each switch option's rating (combined_usbc/board.json,
"switch_options").

The 18650 study is the protected-18650 cases of the assemblyRequired design (deleted 2026-12-12; its files are in git
history): 3350 mAh with 0.15 ohm including its protection board, plus 0.2 ohm for the PTC fuse F1 (Bourns MF-R110,
about 0.1-0.31 ohm), and the worst green LED current on a full cell for a low-voltage batch (forward voltage 0.35 V
under the typical curve), against the C5SMF-GJF's 35 mA maximum.

Writes nothing. The LED curves are generic fits (red AlInGaP about 2.07 V at 20 mA, green InGaN about 3.25 V at
20 mA, shifted per build as above) and the cell curve is a low-rate NCR18650GA-style open-circuit curve, so read the
results as +/-15 %.
"""
import argparse
import os
import sys

VERSION = "0.1.2"
BUILDS = ('original', 'bow', 'jlcpcb', 'stern')
STUDIES = ('18650',)


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--build", action="append", choices=BUILDS, default=[],
                    help="one build to run (repeatable)")
    ap.add_argument("--study", action="append", choices=STUDIES, default=[],
                    help="study to run (repeatable)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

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
def run(cap_mah,n_red,r_red,n_grn,r_grn,r_int=0.12,shared=False,v_end=3.0,dt=30,red=None,grn=None):
    red=red or RED; grn=grn or GRN
    q=0;t=0;log=[]
    while True:
        dod=100*q/cap_mah; e=ocv(dod); v=e
        for _ in range(30):
            if shared: ir=i_led(red,v,r_red*n_red)*n_red; ig=i_led(grn,v,r_grn*n_grn)*n_grn
            else: ir=i_led(red,v,r_red)*n_red; ig=i_led(grn,v,r_grn)*n_grn
            v=e-(ir+ig)*r_int
        if v<v_end or dod>=100 or t>40*3600: break
        log.append((t/3600,v,ir,ig)); q+=(ir+ig)*1000*dt/3600; t+=dt
    return log
def report(name,log,n_red,n_grn,banks=('red','green')):
    h=log[-1][0]; ar=sum(l[2] for l in log)/len(log); ag=sum(l[3] for l in log)/len(log)
    # "useful" runtime: the second (green) bank's current still >= 25 % of its starting value
    g0=log[0][3]; hu=next((l[0] for l in log if l[3]<0.25*g0),h)
    a,b=banks
    print('%-34s start %3.0f mA (%s %4.1f/LED, %s %4.1f/LED) | mean %s %5.1f mA, %s %5.1f mA | to cut-off %4.1f h | %s >=25%% for %4.1f h'%(name,(log[0][2]+log[0][3])*1000,a,log[0][2]/n_red*1000,b,log[0][3]/n_grn*1000,a,ar*1000,b,ag*1000,h,b,hu))
    return h,hu

# RowKraft builds: (label, red-position bank: curve, LEDs, ohms; green-position bank: curve, LEDs, ohms; bank names)
GJE = (GRN[0] + 0.3,) + GRN[1:]              # Cree C5SMF-GJE green, 0.3 V above the generic InGaN curve (RX-6)
WHITE = (GRN[0] - 0.05,) + GRN[1:]           # Cree C535A-WJN white, 3.2 V at 20 mA (stern_white.md)
BUILD = {
    'original': ('original, 6R/15R + 6G/27R', RED, 6, 15, GRN, 6, 27, ('red', 'green')),
    'bow':      ('bow, Cree 6R/33R + Cree 6G/47R', RED, 6, 33, GJE, 6, 47, ('red', 'green')),
    'jlcpcb':   ('jlcpcb, Cree 6R/33R + TOGI 6G/47R', RED, 6, 33, GRN, 6, 47, ('red', 'green')),
    'stern':    ('stern, 6W/8.25R + 6W/8.25R', WHITE, 6, 8.25, WHITE, 6, 8.25, ('R2 white', 'R1 white')),
}
V_FULL = 4.18                                # open-circuit voltage across the switch on a full cell
SWITCHES = (                                 # combined_usbc/board.json "switch_options"
    ('V-154-1C25 lever (silver)', 'min', 0.160, 'recommended minimum 160 mA at 5 V DC'),
    ('D2VW-5L3-1HS sealed lever (silver)', 'min', 0.160, 'recommended minimum 160 mA at 5 V DC'),
    ('700CSP7B60M2RE push button (gold)', 'max', 0.4 / V_FULL, 'rated 0.4 VA, so %.0f mA at %.2f V' % (400 / V_FULL, V_FULL)),
    ('700CSP7B60M2QE push button (silver)', 'max', 3.0, 'rated 3 A at 28 V DC'),
)

def run_build(key):
    label, red, nr, rr, grn, ng, rg, banks = BUILD[key]
    log = run(1200, nr, rr, ng, rg, r_int=0.2, shared=True, red=red, grn=grn)
    report('RowKraft 1200 mAh, ' + label, log, nr, ng, banks)
    i_sw = log[0][2] + log[0][3]
    for name, kind, limit, why in SWITCHES:
        ok = i_sw <= limit if kind == 'max' else i_sw >= limit
        verdict = 'within' if ok else ('OVER' if kind == 'max' else 'below')
        print('    switch %-36s %3.0f mA on a full cell: %s (%s)' % (name, i_sw * 1000, verdict, why))
    return log

if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        builds = _ARGS.build or ([] if _ARGS.study else list(BUILDS))
        studies = _ARGS.study if (_ARGS.build or _ARGS.study) else list(STUDIES)
        rec.work['builds'] = builds
        rec.work['studies'] = studies
        if builds:
            rec.phase('builds')
        for key in builds:
            run_build(key)
        if _ARGS.build and not _ARGS.study:
            sys.exit()
        rec.phase('study_18650')
        R_CELL, R_FUSE = 0.15, 0.2
        LOW_GRN = (GRN[0] - 0.35,) + GRN[1:]
        for n in (6, 8, 10, 12):
            for rg in (27, 33):
                log = run(3350, n, 100, n, rg, r_int=R_CELL + R_FUSE)
                report('protected 18650, %d+%d, 100R/%dR' % (n, n, rg), log, n, n)
        for rg in (27, 33):
            worst = i_led(LOW_GRN, 4.18 - 0.5 * (R_CELL + R_FUSE), rg) * 1000
            print('worst green LED current, full cell, low-Vf batch, %dR: %4.1f mA (C5SMF-GJF maximum 35 mA)' % (rg, worst))
