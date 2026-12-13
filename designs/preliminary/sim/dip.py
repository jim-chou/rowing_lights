"""Supply dip at switch-on and the standby current, from logic.py's waveforms.

Usage, from this folder:  python dip.py LABEL [LABEL ...]
  LABEL  a case label from logic.py; reads lg_LABEL.npz

Prints the lowest VBAT at the 1.5 s and 2.8 s turn-ons and the average standby current.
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
        out = [lab]
        for a in (1.5, 2.8):
            m = (t > a - 1e-4) & (t < a + 0.02)
            vb = z["vbat"][m]; st = z["en_stern"][m]; nv = z["en_nav"][m]; nc = z["nclr"][m]
            out.append(f"on@{a}: VBAT min {vb.min():.2f} V, NCLR min {nc.min():.2f}, EN_ST range {st.min():.2f}-{st.max():.2f}, EN_NAV range {nv.min():.2f}-{nv.max():.2f}")
        m = (t > 1.3) & (t < 1.45)
        out.append(f"standby Ibat avg {np.mean(-z['ib'][m])*1e6:.2f} uA (model: R5 + leak + CTRL pd)")
        print("\n  ".join(out))


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.labels, rec)
