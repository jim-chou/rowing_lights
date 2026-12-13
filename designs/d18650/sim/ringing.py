"""Switch-node ringing of the two TPS61165 boost drivers with the routed loop inductance.

At switch turn-off the inductor current moves from U3/U4's internal switch to the
Schottky (D34/D35) and the output capacitor (C5/C8); the inductance of that loop
(SW -> diode -> Cout -> GND -> U3/U4 GND) rings with the switch output capacitance
and the diode junction capacitance. Loop inductances come from the routed paths
measured on the board (2026-12-09, Freerouting result with GND pours on both
layers): about 1 nH per mm of path plus about 0.5 nH per via.

The snubber cases add a series RC from SW to GND (R34/C25 on U3, R35/C26 on U4, 10 ohm +
220 pF, added 2026-12-09) and report the ringing left 20 ns after turn-off and the snubber's
loss, C * (VOUT + 0.4 V)^2 * 1.2 MHz. The ideal cases put the RC right at the switch; the
routed cases add the inductance of the snubber's own loop as placed and routed (U3 pin 3 ->
L1 pad 2 -> R34 -> C25 -> GND pour -> U3 pin 4, about 23 mm, all on B.Cu; U4 pin 3 -> via ->
R35 -> C26 on F.Cu -> F.Cu GND pour -> via -> U4 pin 4, about 17 mm and 2 vias), at 1 and
1.5 nH/mm.

Usage: python ringing.py  (writes results_ringing.json)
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

import json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'common', 'sim'))
import ngs

T_OFF = 200e-9
TSTOP = 600e-9


FSW = 1.2e6   # TPS61165 switching frequency


def netlist(vin, vout, ipk, lloop, coss=30e-12, rs=None, cs=None, lsn=None):
    snub = f"RSN sw sn {rs}\nLSN sn sn2 {lsn or 1e-12}\nCSN sn2 0 {cs}\n" if rs else ""
    return f"""* boost switch-off commutation
{snub}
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
    ngs.cmd(f"meas tran late_pk max v(sw) from={T_OFF + 20e-9} to={TSTOP}")
    vals = {}
    for l in ngs.LOG:
        m = re.match(r"\s*(?:stdout )?(\w+)\s*=\s*([-+0-9.eE]+)", l)
        if m:
            vals[m.group(1)] = float(m.group(2))
    ngs.cmd("destroy all"); ngs.cmd("remcirc")
    f = 1 / (vals['t2'] - vals['t1']) / 1e6 if 't1' in vals and 't2' in vals else None
    r = dict(case=label, **{k: v for k, v in kw.items() if k not in ('lloop', 'rs', 'cs', 'lsn')},
             lloop_nH=round(kw['lloop'] * 1e9, 1), sw_peak_V=round(vals['sw_pk'], 2),
             overshoot_V=round(vals['sw_pk'] - kw['vout'], 2), ring_MHz=round(f) if f else None,
             overshoot_after_20ns_V=round(vals['late_pk'] - kw['vout'], 2))
    if kw.get('rs'):
        r.update(snubber=f"{kw['rs']:g} ohm + {kw['cs'] * 1e12:g} pF",
                 snubber_loop_nH=round((kw.get('lsn') or 0) * 1e9, 1),
                 snubber_loss_mW=round(kw['cs'] * (kw['vout'] + 0.4) ** 2 * FSW * 1e3, 1))
    return r


CASES = [
    # red driver U3: 12 LEDs in 2 strings, VOUT about 12.8 V; 3.0 V cell, about 0.6 A inductor peak
    ('red U3, first routing (C5 11 mm away: 21.4 mm loop, 2 vias)', dict(vin=3.0, vout=12.8, ipk=0.6, lloop=22.4e-9)),
    ('red U3, routed with C5 beside D34 (8.9 mm loop, 0 vias)', dict(vin=3.0, vout=12.8, ipk=0.6, lloop=8.9e-9)),
    ('red U3, routed, pessimistic 1.5 nH/mm', dict(vin=3.0, vout=12.8, ipk=0.6, lloop=13.4e-9)),
    # green/white driver U4: stern 117 mA at VOUT about 12.2 V; 3.0 V cell, 0.67 A peak (drivers.py).
    # Kept at the 12.3 V and 0.7 A of the earlier 129 mA, slightly pessimistic.
    ('green/white U4, first routing (19.6 mm loop)', dict(vin=3.0, vout=12.3, ipk=0.7, lloop=19.6e-9)),
    ('green/white U4, routed with C8 beside D35 (10.0 mm loop, 0 vias)', dict(vin=3.0, vout=12.3, ipk=0.7, lloop=10.0e-9)),
    ('green/white U4, routed, pessimistic 1.5 nH/mm', dict(vin=3.0, vout=12.3, ipk=0.7, lloop=15.0e-9)),
]
# the RC snubber on the routed loops at the pessimistic 1.5 nH/mm (compare the cases above); 100 and 470 pF for comparison.
# The overshoot left 20 ns after turn-off is about 0.5 V once the ringing is damped: the diode's forward drop.
SNUB = []
for name, base in (('red U3', dict(vin=3.0, vout=12.8, ipk=0.6, lloop=13.4e-9)),
                   ('green/white U4', dict(vin=3.0, vout=12.3, ipk=0.7, lloop=15.0e-9))):
    SNUB += [(f'{name}, pessimistic, snubber {r:g} ohm + {c * 1e12:g} pF', dict(base, rs=r, cs=c))
             for r, c in ((10, 100e-12), (10, 220e-12), (10, 470e-12))]
# as placed and routed: snubber loop about 23 mm (U3) and 17 mm + 2 vias (U4), on the routed and pessimistic main loops
for name, base, mm, vias in (('red U3', dict(vin=3.0, vout=12.8, ipk=0.6), 23, 0),
                             ('green/white U4', dict(vin=3.0, vout=12.3, ipk=0.7), 17, 2)):
    loops = (8.9e-9, 13.4e-9) if name == 'red U3' else (10.0e-9, 15.0e-9)
    for lloop, nhmm, tag in ((loops[0], 1.0, 'routed'), (loops[1], 1.5, 'pessimistic')):
        lsn = (mm * nhmm + 0.5 * vias) * 1e-9
        SNUB.append((f'{name}, {tag}, snubber 10 ohm + 220 pF as routed ({lsn * 1e9:.1f} nH loop)',
                     dict(base, lloop=lloop, rs=10, cs=220e-12, lsn=lsn)))
CASES += SNUB

if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        rec.work['cases'] = len(CASES)
        rec.phase('simulate')
        res = [run(label, **kw) for label, kw in CASES]
        for r in res:
            print(json.dumps(r))
        rec.phase('write')
        json.dump(res, open(os.path.join(HERE, 'results_ringing.json'), 'w'), indent=1)
