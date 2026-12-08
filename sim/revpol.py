"""DC checks of the Q1/Q2 reverse-polarity circuit, D24 indicator and TP4056 charge path."""
import re, ngs

def op(label, vbat_cell, load_ma, charger):
    chg = ""
    if charger:
        # TP4056 as a 4.2 V CV source with 600 mA CC limit (R_PROG = 2k): behavioural
        chg = "Bchg 0 vbat I = min(0.6, max(0, (4.2 - V(vbat)) * 50))"
    net = f"""rp {label}
Vb bi 0 {vbat_cell}
Rbat bi braw 0.12
R6 braw kd 1k
D24 0 kd LEDRED
M1 braw q1g vbat vbat PAO3401
D1b braw vbat DBODY
R5 vbat q1g 1Meg
M2 q1g braw 0 0 NAO3400
Rload vbat 0 {abs(vbat_cell)/(load_ma/1000)}
Rmin vbat 0 1Meg
{chg}
.model PAO3401 PMOS(LEVEL=1 VTO=-0.9 KP=7 IS=1e-12)
.model NAO3400 NMOS(LEVEL=1 VTO=1.05 KP=15)
.model DBODY D(IS=1e-9 N=1.2 RS=0.05)
.model LEDRED D(IS=1e-18 N=1.9 RS=10 BV=5 IBV=10u)
.op
"""
    ngs.LOG.clear(); ngs.circ(net); ngs.cmd("run"); ngs.LOG.clear()
    ngs.cmd("print v(braw) v(vbat) v(q1g) i(vb) @m1[id]")
    ngs.cmd("print (v(braw)-v(kd))/1000")
    vals = {}
    for l in ngs.LOG:
        m = re.match(r"stdout\s*(\S+)\s*=\s*([-+0-9.eE]+)", l)
        if m: vals[m.group(1)] = float(m.group(2))
    ngs.cmd("destroy all"); ngs.cmd("remcirc")
    ib = -vals.get("i(vb)", 0)
    print(f"{label:38s} BAT_RAW {vals.get('v(braw)',0):6.3f}  VBAT {vals.get('v(vbat)',0):6.3f}  Q1 Vgs {vals.get('v(q1g)',0)-vals.get('v(vbat)',0):6.2f}"
          f"  I_cell {ib*1e3:8.2f} mA  Q1 drop {(vals.get('v(braw)',0)-vals.get('v(vbat)',0))*1e3:7.1f} mV  I_D24 {-vals.get('(v(braw)-v(kd))/1000', 0)*1e3:6.2f} mA")

op("forward 3.7 V, nav load 340 mA", 3.7, 340, False)
op("forward 3.0 V, nav load 430 mA", 3.0, 430, False)
op("forward 3.7 V, charging, light off", 3.7, 0.01, True)
op("forward 3.7 V, charging, nav on 340 mA", 3.7, 340, True)
op("reversed 4.2 V, no USB", -4.2, 0.01, False)
op("reversed 4.2 V, USB charger plugged", -4.2, 0.01, True)
op("reversed 4.2 V, USB, light on 340 mA", -4.2, 340, True)

