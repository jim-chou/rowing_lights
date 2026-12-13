"""Cutoff results from logic.py's waveforms: when the light and U8's /CLR changed, and at what cell voltage.

Usage, from this folder:  python sup_an.py LABEL [LABEL ...]
  LABEL  a case label from logic.py; reads lg_LABEL.npz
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
    ap.add_argument("labels", metavar="LABEL", nargs="+", help="case label(s) from logic.py (reads lg_LABEL.npz)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import numpy as np


def main(labels, rec=None):
    if rec is not None:
        rec.work["labels"] = len(labels)
    for lab in labels:
        path = f"lg_{lab}.npz"
        if rec is not None:
            rec.add_file(path)
        z = np.load(path); t = z["t"]
        on = z["pwr_n"] < 0.5 * z["vbat"]
        i = np.where(np.diff(on.astype(int)) != 0)[0]
        ev = [(round(float(t[k + 1]), 4), "ON " if on[k + 1] else "OFF", round(float(z["bi"][k + 1]), 3), round(float(z["vbat"][k + 1]), 3)) for k in i]
        clr_low = z["pwr_clr"] < 0.3 * z["vbat"]
        j = np.where(np.diff(clr_low.astype(int)) != 0)[0]
        cl = [(round(float(t[k + 1]), 5), "CLR low" if clr_low[k + 1] else "CLR high", round(float(z["bi"][k + 1]), 3)) for k in j]
        m = (t > 0.01)
        print(f"== {lab}\n  light transitions (t, state, cell OCV, VBAT): {ev}\n  /CLR transitions (t, state, OCV): {cl}")
        print(f"  final: EN_NAV {z['en_nav'][-1]:.2f}  EN_ST {z['en_stern'][-1]:.2f}  VBAT min after start {z['vbat'][m].min():.2f}")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.labels, rec)
