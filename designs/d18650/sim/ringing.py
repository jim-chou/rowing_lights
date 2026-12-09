"""Switch-node ringing of the two TPS61165 boost drivers with the routed loop inductance.

At switch turn-off the inductor current moves from U3/U4's internal switch to the
Schottky (D34/D35) and the output capacitor (C5/C8); the inductance of that loop
(SW -> diode -> Cout -> GND -> U3/U4 GND) rings with the switch output capacitance
and the diode junction capacitance. Loop inductances come from the routed paths
measured on the board (2026-12-09, Freerouting result with GND pours on both
layers): about 1 nH per mm of path plus about 0.5 nH per via.

Usage: python ringing.py  (writes results_ringing.json)
"""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'common', 'sim'))
import ngs

T_OFF = 200e-9
TSTOP = 600e-9


def netlist(vin, vout, ipk, lloop, coss=30e-12):
    return f"""* boost switch-off commutation
VIN in 0 {vin}
L1 in sw 22u ic={ipk}
S1 sw 0 ctl 0 SW1
.model SW1 SW(VT=0.5 VH=0 RON=0.3 ROFF=1e7)
VCTL ctl 0 PWL(0 1 {T_OFF} 1 {T_OFF + 3e-9} 0)
COSS sw 0 {coss}
D1 sw k DSK16
.model DSK16 D(IS=1e-6 N=1.1 RS=0.07 CJO=110p M=0.5 VJ=0.4 BV=60 TT=1n)
LLOOP k out {lloop}
COUT out esl {1.4e-6} ic={vout}
LESL esl esr 0.5n
RESR esr 0 5m
RLOAD out 0 {vout / 0.13}
.options method=gear reltol=1e-4 abstol=1e-10
.tran 0.05n {TSTOP} 0 0.05n uic
"""


def run(label, **kw):
    ngs.LOG.clear()
    ngs.circ(netlist(**kw))
    ngs.cmd("run")
    ngs.LOG.clear()
    ngs.cmd(f"meas tran sw_pk max v(sw) from={T_OFF} to={TSTOP}")
    ngs.cmd(f"meas tran out_avg avg v(out) from={T_OFF} to={TSTOP}")
    ngs.cmd(f"meas tran t1 when v(sw)={kw['vout']} rise=1 from={T_OFF}")
    ngs.cmd(f"meas tran t2 when v(sw)={kw['vout']} rise=2 from={T_OFF}")
    vals = {}
    for l in ngs.LOG:
        m = re.match(r"\s*(?:stdout )?(\w+)\s*=\s*([-+0-9.eE]+)", l)
        if m:
            vals[m.group(1)] = float(m.group(2))
    ngs.cmd("destroy all"); ngs.cmd("remcirc")
    f = 1 / (vals['t2'] - vals['t1']) / 1e6 if 't1' in vals and 't2' in vals else None
    return dict(case=label, **{k: (round(v * 1e9, 1) if k == 'lloop' else v) for k, v in kw.items() if k != 'lloop'},
                lloop_nH=round(kw['lloop'] * 1e9, 1), sw_peak_V=round(vals['sw_pk'], 2),
                overshoot_V=round(vals['sw_pk'] - kw['vout'], 2), ring_MHz=round(f) if f else None)


CASES = [
    # red driver U3: 12 LEDs in 2 strings, VOUT about 12.8 V; 3.0 V cell, about 0.6 A inductor peak
    ('red U3, first routing (C5 11 mm away: 21.4 mm loop, 2 vias)', dict(vin=3.0, vout=12.8, ipk=0.6, lloop=22.4e-9)),
    ('red U3, routed with C5 beside D34 (8.9 mm loop, 0 vias)', dict(vin=3.0, vout=12.8, ipk=0.6, lloop=8.9e-9)),
    ('red U3, routed, pessimistic 1.5 nH/mm', dict(vin=3.0, vout=12.8, ipk=0.6, lloop=13.4e-9)),
    # green/white driver U4: stern 129 mA at VOUT about 12.3 V; 3.0 V cell, about 0.7 A peak
    ('green/white U4, first routing (19.6 mm loop)', dict(vin=3.0, vout=12.3, ipk=0.7, lloop=19.6e-9)),
    ('green/white U4, routed with C8 beside D35 (10.0 mm loop, 0 vias)', dict(vin=3.0, vout=12.3, ipk=0.7, lloop=10.0e-9)),
    ('green/white U4, routed, pessimistic 1.5 nH/mm', dict(vin=3.0, vout=12.3, ipk=0.7, lloop=15.0e-9)),
]

if __name__ == '__main__':
    res = [run(label, **kw) for label, kw in CASES]
    for r in res:
        print(json.dumps(r))
    json.dump(res, open(os.path.join(HERE, 'results_ringing.json'), 'w'), indent=1)
