"""Radio noise (EMI) of the two TPS61165 boost drivers with and without the RC snubbers.

Simulates whole switching cycles of each driver in ngspice with the loop sizes of the 2026-12-11
layout, takes the spectrum, and turns it into a field and a radiated power. Two sources are added:
  - the current loops (switch, diode, output capacitor; and the snubber's own loop), as small
    magnetic dipoles with the area between the pad centres, no credit for the ground pour;
  - the switch node and inductor, as a short electric dipole: 0.05 to 0.3 pF to the surroundings,
    working against 5 cm of board. This capacitance is a guess and sets most of the spread.
Every case is run for a 3.0 and 3.9 V cell, 1.0 and 1.5 nH/mm, and 4 and 10 ns edges. Fields include a
full reflection from the ground or water (+6 dB). The result is an estimate of order, good to
perhaps +/-10 dB or so; the difference between fitted and not fitted is better than the absolute level.

Usage: python emi.py   (writes results_emi.json; about 20 s)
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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json, math, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'common', 'sim'))
import ngs

FS=1.2e6;T=1/FS;N=4;WARM=4
def area(p): return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2
G={'red U3 (nav)':dict(main=[(29.89,65.45),(28.5,67.35),(28.5,70.15),(26.25,70.95),(26.25,69.05),(27.61,65.45)],sn=[(29.89,65.45),(32.65,67.75),(32.41,71.5),(30.59,71.5),(30.55,73.7),(32.45,73.7),(27.61,65.45)],mm=8.6,smm=20.3,vout=12.6,iavg=.111),
 'white U4 (stern)':dict(main=[(38.89,92.7),(41.35,92.75),(44.15,92.75),(44.4,90.5),(46.3,90.5),(36.61,92.7)],sn=[(38.89,92.7),(40.84,88.2),(42.66,88.2),(42.7,85.9),(40.8,85.9),(36.61,92.7)],mm=14.7,smm=15.2,vout=12.0,iavg=.105)}
def sim(vin,vout,iload,ll,lsn,snub,tr,coss=30e-12):
    vd=.35; iL=iload*(vout+vd)/vin/.97; D=1-(vin-0.3*iL*.8)/(vout+vd); ton=D*T; rip=vin*ton/22e-6; i0=iL-rip/2
    s=f"RSN sw a 10\nLSN a b {lsn}\nCSN b c 220p\nVSN c 0 0\n" if snub else "VSN c 0 0\nRc c 0 1\n"
    ts=(WARM+N)*T
    net=f"""* boost
VIN in 0 {vin}
L1 in sw 22u ic={i0}
CL1 in sw 8p
VC g 0 PULSE(0 1 0 {tr} {tr} {ton-tr} {T})
BSW sw 0 I=v(g)*2.4*tanh(v(sw)/(0.3*2.4))
COSS sw 0 {coss}
D1 sw k DSK16
.model DSK16 D(IS=1e-6 N=1.1 RS=0.07 CJO=110p M=0.5 VJ=0.4 BV=60 TT=1n)
LLOOP k m {ll}
VM m out 0
COUT out e 1.4u ic={vout}
LESL e f 0.5n
RESR f 0 5m
ILOAD out 0 {iload}
{s}.options method=gear reltol=1e-4 abstol=1e-9
.tran 0.1n {ts} 0 0.1n uic"""
    ngs.LOG.clear(); ngs.circ(net); ngs.cmd('run'); fn=os.path.join(tempfile.gettempdir(),'emi_out.txt').replace('\\','/')
    ngs.cmd('set wr_singlescale'); ngs.cmd(f'wrdata {fn} v(sw) i(VM) i(VSN) i(VIN)'); ngs.cmd('destroy all'); ngs.cmd('remcirc')
    d=np.loadtxt(fn); t=np.arange(0,N*T,0.1e-9)+WARM*T; n=len(t)
    w=[np.interp(t,d[:,0],d[:,k]) for k in(1,2,3,4)]
    F=[np.fft.rfft(x)/n*math.sqrt(2) for x in w]  # rms per line
    return np.fft.rfftfreq(n,0.1e-9),F,w
def db(x): return 20*math.log10(max(x,1e-30))

ETA = 377.0; C0 = 3e8; LEN = 0.05; REFL = 2
# FCC Part 15 class B limits at 3 m, dBuV/m, for scale
BANDS = [('marine VHF 155-163 MHz', 155e6, 163e6, None), ('30-88 MHz', 30e6, 88e6, 40.0),
         ('88-216 MHz', 88e6, 216e6, 43.5), ('216-960 MHz', 216e6, 960e6, 46.0)]


def field(f, F, Am, As, sn, C, r):
    """uV/m (rms, per harmonic) at r metres, and total radiated power per harmonic in W."""
    k = 2 * np.pi * f / C0
    m = np.abs(F[1]) * Am + (np.abs(F[2]) * As if sn else 0)
    p = 2 * np.pi * f * np.abs(F[0]) * C * LEN
    E = (ETA * k**2 * m + ETA * k * p) / (4 * np.pi * r) * REFL * 1e6
    return E, ETA * k**2 * (k**2 * m**2 + p**2) / (6 * np.pi)


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        rec.work['drivers'] = len(G)
        rec.work['sim_runs'] = len(G) * 2 * 2 * 2 * 2
        rec.phase('simulate')
        res = {}
        for name, g in G.items():
            Am, As = area(g['main']) * 1e-6, area(g['sn']) * 1e-6
            res[name] = dict(main_loop_mm2=round(Am * 1e6, 1), snubber_loop_mm2=round(As * 1e6, 1))
            for sn in (0, 1):
                rows = []
                for vin in (3.0, 3.9):
                    for nh in (1.0, 1.5):
                        for tr in (4e-9, 10e-9):
                            f, F, w = sim(vin, g['vout'], g['iavg'], g['mm'] * nh * 1e-9, g['smm'] * nh * 1e-9, sn, tr)
                            hi = (f >= 30e6) & (f <= 1e9)
                            for C in (0.05e-12, 0.1e-12, 0.3e-12):
                                E3, P = field(f, F, Am, As, sn, C, 3.0)
                                row = {'radiated power, nW': P[hi].sum() * 1e9,
                                       'total field at 2 m, mV/m': math.sqrt((E3[hi]**2).sum()) * 1.5e-3}
                                for n, a, b, lim in BANDS:
                                    row[f'{n}, dBuV/m at 3 m'] = db(E3[(f >= a) & (f <= b)].max())
                                row['marine VHF, dBuV/m at 2 m'] = row[f'{BANDS[0][0]}, dBuV/m at 3 m'] + 20 * math.log10(1.5)
                                rows.append(row)
                out = {k: [round(float(h([r[k] for r in rows])), 1) for h in (min, np.median, max)] for k in rows[0]}
                res[name]['with snubber' if sn else 'no snubber'] = out
                print(name, 'with snubber' if sn else 'no snubber', '(low, middle, high)')
                for k, v in out.items():
                    print(f'  {k}: {v}')
        rec.phase('write')
        json.dump(res, open(os.path.join(HERE, 'results_emi.json'), 'w'), indent=1)
