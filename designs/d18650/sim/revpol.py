"""Reverse-polarity switch (Q2, Q3), protector U2 and USB charging: what each order of events does.

Usage, from this folder:  python revpol.py    (prints the cases; writes nothing)

Q3's source went to GND until 2026-12-09. With VBAT already live (USB in), BAT_RAW then held Q3 and
Q2 on whatever the cell's polarity, and a reversed cell put BAT_N about 8 V above GND, so U2's VM pin
saw about -8 V (rated -6 V). Now the source goes to WRONG_POL_A (BAT_N through R11), so Q3 turns on
only when the cell itself is the right way round. Each case runs both ways.

Model: the cell sits between BAT_RAW and BAT_N; U2 is a resistor from BAT_N to GND (0.05 ohm on, or
ROFF when tripped or unpowered: an assumption, its datasheet gives no off-state figure). The charger
is a 4.2 V, 1.5 A source. The cell and USB are switched in at the times given, so latched states show.
VM is U2's pin 4/5 against its pin 2, that is GND minus BAT_N. USB is connected 10 s before the cell in
the "USB, then" cases, so C14 (22 uF behind R24) is charged first.
U9's supply pin (VIN) is C14's node; its limit is -0.3 V. R24 fed it from BAT_RAW until 2026-12-11, which a
reversed cell pulls below GND; now it comes from VBAT, behind Q2. DU9 and DVB stand for the chips' own
diodes from GND to VIN and to VBAT: the last option leaves them out, the worst case for VBAT.
The board has R41 (5.1k) in series with D36 (DSK16 Schottky) from BAT_N to GND as well: it conducts
only with BAT_N above GND, so it does not bypass U2's discharge cutoff. The circuit without them, and a
plain 100k there instead (rejected), are run for comparison. D36's leakage (1 uA) is an assumption.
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

import re

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common", "sim"))
import ngs  # noqa: E402

T_END = 16.0


def case(label, vcell, source, t_cell, t_usb, u2_on, roff=300e3, load_ma=0.05, vth=1.05, extra="", r24="vbat", diodes=True):
    """vcell: cell voltage, negative when reversed. source: Q3's source net ("0" or "wpa").
    t_cell, t_usb: seconds at which the cell and USB are connected (None = never).
    r24: the net R24 takes U9's supply from. diodes: model the chips' own diodes to GND."""
    clamp = "DU9 0 supv DBODY\nDVB 0 vbat DBODY" if diodes else ""
    cell_on = "0" if t_cell is None else f"PWL(0 0 {t_cell} 0 {t_cell + 1e-5} 1)"
    usb_on = "0" if t_usb is None else f"PWL(0 0 {t_usb} 0 {t_usb + 1e-4} 1)"
    net = f"""reverse polarity
Vcell cp batn {vcell}
Vsw csw 0 {cell_on}
Scell cp braw csw 0 SWC
Ru2 batn 0 {0.05 if u2_on else roff}
Vusb usb 0 {usb_on}
Bchg 0 vbat I = V(usb) * min(1.5, max(0, (4.2 - V(vbat)) * 50))
M2 braw q2g vbat vbat PAO3401
Dq2 braw vbat DBODY
R10 vbat q2g 1Meg
Cg q2g vbat 1n
M3 q2g braw {source} {source} NAO3400
Dq3 {source} q2g DBODY
R26 vbat braw 100k
R11 batn wpa 1k
D33 wpa braw LEDRED
Rload vbat 0 {abs(vcell) / (load_ma / 1000)}
Cvbat vbat 0 54u
Cbr braw 0 1n
Rleak batn 0 100Meg
R24 {r24} supv 5.1k
C14 supv 0 22u
{clamp}
Blow low 0 V = v(batn) > 6 ? 1 : 0
{extra}
.model DSCH D(IS=1e-6 N=1.05 RS=0.1)
.model SWC SW(RON=0.1 ROFF=1e10 VT=0.5 VH=0.1)
.model PAO3401 PMOS(LEVEL=1 VTO=-0.9 KP=7)
.model NAO3400 NMOS(LEVEL=1 VTO={vth} KP=15)
.model DBODY D(IS=1e-9 N=1.2 RS=0.05)
.model LEDRED D(IS=1e-18 N=1.9 RS=10)
.options method=gear reltol=1e-3 itl4=200
.tran 100u {T_END} 0 500u uic
"""
    ngs.LOG.clear()
    ngs.circ(net)
    ngs.cmd("run")
    ngs.LOG.clear()
    a = T_END - 0.02
    # the results must not be named after nodes: "meas" saves each as a vector that would hide the node
    for m in (f"m_braw avg v(braw) from={a} to={T_END}", f"m_vbat avg v(vbat) from={a} to={T_END}",
              f"m_batn avg v(batn) from={a} to={T_END}", f"m_bmax max v(batn) from=0 to={T_END}",
              f"m_low integ v(low) from=0 to={T_END}",
              f"m_supv avg v(supv) from={a} to={T_END}", f"m_smin min v(supv) from=0 to={T_END}",
              f"m_icell avg i(vcell) from={a} to={T_END}", f"m_q2g avg v(q2g) from={a} to={T_END}"):
        ngs.cmd("meas tran " + m)
    v = {}
    for line in ngs.LOG:
        mm = re.match(r"\s*(?:stdout )?(\w+)\s*=\s*([-+0-9.eE]+)", line)
        if mm:
            v[mm.group(1)] = float(mm.group(2))
    ngs.cmd("destroy all")
    ngs.cmd("remcirc")
    if len(v) < 9:
        raise SystemExit(f"{label}: no result ({v})")
    q2 = "on " if v["m_q2g"] - v["m_vbat"] < -1.5 else "off"
    print(f"  {label:46s} Q2 {q2}  VBAT {v['m_vbat']:5.2f}  BAT_RAW {v['m_braw']:5.2f}  VM {-v['m_batn']:5.2f} V"
          f" (lowest {-v['m_bmax']:5.2f}, below -6 V for {v['m_low'] * 1e3:7.1f} ms)  U9 VIN {v['m_supv']:5.2f} (lowest {v['m_smin']:5.2f})  into cell {v['m_icell'] * 1e3:8.3f} mA", flush=True)


AS_BUILT = "R41 batn rd 5.1k\nD36 rd 0 DSCH"
OPTIONS = (
    ("Q3 source to GND (until 2026-12-09)", "0", "", dict(r24="braw")),
    ("Q3 source to WRONG_POL_A, without R41 and D36", "wpa", "", dict(r24="braw")),
    ("Q3 source to WRONG_POL_A, 100k from BAT_N to GND (rejected)", "wpa", "R41 batn 0 100k", dict(r24="braw")),
    ("R41 5.1k and D36 from BAT_N to GND, R24 from BAT_RAW (until 2026-12-11)", "wpa", AS_BUILT, dict(r24="braw")),
    ("R41 5.1k and D36 from BAT_N to GND, R24 from VBAT (as built)", "wpa", AS_BUILT, {}),
    ("As built, without the chips' own diodes", "wpa", AS_BUILT, dict(diodes=False)),
)

if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["options"] = len(OPTIONS)
        rec.work["cases"] = len(OPTIONS) * 13
        for name, source, extra, more in OPTIONS:
            print(name)
            x = dict(extra=extra, **more)
            case("cell 3.7 V, no USB, 0.65 A load", 3.7, source, 0.01, None, True, load_ma=650, **x)
            case("cell 3.0 V, no USB, 0.89 A load, Q3 Vth 1.45", 3.0, source, 0.01, None, True, load_ma=890, vth=1.45, **x)
            case("cell 3.7 V, then USB", 3.7, source, 0.01, 1.0, True, **x)
            case("USB, then cell 3.7 V", 3.7, source, 10.0, 0.01, True, **x)
            case("tripped cell 2.3 V, USB, Q3 Vth 1.45", 2.3, source, 0.01, 1.0, False, vth=1.45, **x)
            case("tripped cell 1.0 V, USB, Q3 Vth 1.45", 1.0, source, 0.01, 1.0, False, vth=1.45, **x)
            case("cut off at 2.4 V, no USB, 80k load, U2 off 10M", 2.4, source, 0.01, None, False, roff=10e6, load_ma=0.03, **x)
            case("reversed 4.2 V, no USB", -4.2, source, 0.01, None, False, **x)
            case("USB, then reversed 4.2 V", -4.2, source, 10.0, 0.01, False, **x)
            case("USB, then reversed 4.2 V, U2 off 10M", -4.2, source, 10.0, 0.01, False, roff=10e6, **x)
            case("reversed 4.2 V, then USB", -4.2, source, 0.01, 1.0, False, **x)
            case("reversed 4.2 V, then USB, U2 off 10M", -4.2, source, 0.01, 1.0, False, roff=10e6, **x)
            case("no cell, USB", 3.7, source, None, 0.01, False, **x)
