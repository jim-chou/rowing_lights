"""Plot the power and mode logic over time from logic.py's new_3V7 case.

Usage, from this folder:  python plot_logic.py
Reads lg_new_3V7.npz and writes boatlight_logic_remember_mode.png. Needs matplotlib.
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

import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main(rec=None):
    if rec is not None:
        rec.add_file("lg_new_3V7.npz")
    z = np.load("lg_new_3V7.npz"); t = z["t"]
    fig, ax = plt.subplots(4, 1, figsize=(11, 8.5), sharex=True, gridspec_kw=dict(hspace=0.12))
    ink, mute = "#222", "#888"
    ax[0].plot(t, z["n18"], color="#3b6fb6", lw=1, label="SW1 node (power button)")
    ax[0].plot(t, z["btn"], color="#c2702b", lw=1, label="SW2 node (mode button)")
    ax[0].set_ylabel("V"); ax[0].legend(loc="upper right", fontsize=8, frameon=False)
    ax[1].plot(t, z["vbat"], color=ink, lw=1, label="VBAT")
    ax[1].plot(t, z["vled"], color="#3b6fb6", lw=1.2, label="VLED (after Q3)")
    ax[1].set_ylabel("V"); ax[1].legend(loc="lower right", fontsize=8, frameon=False)
    ax[2].plot(t, z["en_nav"], color="#2e8b57", lw=1.2, label="EN_NAV (red + green)")
    ax[2].plot(t, z["en_stern"], color="#b8860b", lw=1.2, ls="--", label="EN_STERN (white)")
    ax[2].set_ylabel("V"); ax[2].legend(loc="upper right", fontsize=8, frameon=False)
    ax[3].plot(t, -z["ib"] * 1e3, color=ink, lw=1)
    ax[3].set_ylim(-20, 450); ax[3].set_ylabel("battery mA"); ax[3].set_xlabel("time (s)")
    ev = [(0.1, "on"), (0.4, "mode"), (0.8, "off"), (1.5, "on"), (2.0, "mode"), (2.4, "off"), (2.8, "on")]
    for a in ax:
        for x, _ in ev: a.axvline(x, color=mute, lw=0.5, ls=":")
        a.spines[["top", "right"]].set_visible(False)
    for x, s in ev: ax[0].text(x + 0.008, 3.9, s, fontsize=8, color=mute)
    ax[0].set_ylim(-0.2, 4.3)
    ax[2].text(0.83, 1.6, "off: U5 on VBAT keeps the mode", fontsize=8, color=mute)
    fig.suptitle("Boatlight with mode logic on VBAT: mode survives power-off (3.7 V, 1 ms bounce, ngspice)", fontsize=11, x=0.08, ha="left")
    fig.savefig("boatlight_logic_remember_mode.png", dpi=130, bbox_inches="tight")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(rec)

