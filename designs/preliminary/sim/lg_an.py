"""Table of node voltages, button edges and the current peaks of one logic.py case.

Usage, from this folder:  python lg_an.py LABEL [TIMES] [RAIL]
  LABEL  a case label from logic.py; reads lg_LABEL.npz
  TIMES  comma-separated times in seconds to tabulate, for example 0.05,0.3,0.6
  RAIL   the mode button logic's supply: vled (default) or vbat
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
    ap.add_argument("label", metavar="LABEL", help="case label from logic.py (reads lg_LABEL.npz)")
    ap.add_argument("times", metavar="TIMES", nargs="?", default=None,
                    help="comma-separated times in seconds to tabulate, for example 0.05,0.3,0.6")
    ap.add_argument("rail", metavar="RAIL", nargs="?", default="vled",
                    help="mode button logic's supply: vled or vbat")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import numpy as np


def main(lab, times=None, rail="vled", rec=None):
    path = f"lg_{lab}.npz"
    if rec is not None:
        rec.add_file(path)
    z = np.load(path); t = z["t"]
    def at(n, tt): return float(np.interp(tt, t, z[n]))
    def edges(n, vccn, th=0.5):
        x = z[n] > th * np.maximum(z[vccn], 0.8)
        i = np.where(np.diff(x.astype(int)) == 1)[0]
        return [round(float(t[k]), 5) for k in i]
    print("PWR_CLK rising edges:", edges("pwr_clk", "vbat"))
    print("BTN_CLK rising edges:", edges("btn_clk", rail))
    checks = [float(x) for x in times.split(",")] if times is not None else []
    print(" t      VBAT  VLED  PWR_N  NCLR  EN_NAV EN_ST  navP  stP   Ibat(mA)")
    for c in checks:
        print(f"{c:5.3f}  {at('vbat',c):5.2f} {at('vled',c):5.2f} {at('pwr_n',c):5.2f}  {at('nclr',c):5.2f} {at('en_nav',c):5.2f}  {at('en_stern',c):5.2f}  {at('navrp',c):4.2f}  {at('strp',c):4.2f}  {-at('ib',c)*1e3:7.1f}")
    ib = -z["ib"]
    k = np.argmax(ib); print(f"peak battery current {ib[k]:.2f} A at {t[k]:.6f} s")
    for a, b in [(0.099, 0.13), (1.499, 1.53), (2.799, 2.83)]:  # the three turn-ons in the case files
        m = (t > a) & (t < b)
        if m.any():
            kk = np.argmax(ib[m]); w = t[m][ib[m] > 1.0]
            print(f"  turn-on window {a}: peak {ib[m][kk]:.2f} A, >1 A for {(w[-1]-w[0])*1e6 if len(w) else 0:.1f} us, VBAT min {z['vbat'][m].min():.2f} V")
    m = t > 0.001
    print(f"VBAT min after insertion {z['vbat'][m].min():.3f} V at {t[m][np.argmin(z['vbat'][m])]:.5f}")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.label, _ARGS.times, _ARGS.rail, rec)
