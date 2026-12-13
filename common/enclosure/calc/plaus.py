"""LED flux and the wall-plug efficiency each datasheet intensity implies (enclosure report, section 2).

Prints one line per LED and the recommended drive's power and runtime; writes nothing.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/plaus.py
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
def m_of(f): return math.log(0.5)/math.log(math.cos(math.radians(f/2)))
def main():
    for name,I0,fw,I,Vf,V in [("OSR5MA56A1A min",3.0,100,.02,2.1,0.30),("OSR5MA56A1A typ",4.2,100,.02,2.1,0.30),("LL-483VC1C typ",0.8,120,.02,2.0,0.30),("OSG3DA56A1A min",2.18,100,.02,3.1,0.42),("OSG3DA56A1A typ",3.0,100,.02,3.1,0.42),("OSG5GP56A1A typ",3.0,100,.03,2.9,0.78)]:
        m=m_of(fw); phi=2*math.pi*I0/(m+1); P=I*Vf; Popt=phi/(683*V)
        print(f"{name:18s} m={m:.2f} flux={phi:.1f} lm  Pel={P*1000:.0f} mW  WPE needed={Popt/P*100:.0f}%")
    # rebalanced recommended config
    P=0.025*(6*2.15+0.2)+0.006*(6*3.0+0.2); Icell=P/0.85/3.7+0.005
    print(f"recommended: P_LED={P*1000:.0f} mW, cell {Icell*1000:.0f} mA, runtime {1.2/Icell:.1f} h")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION):
        main()
