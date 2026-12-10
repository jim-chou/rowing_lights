"""Cutoff results from logic.py's waveforms: when the light and U8's /CLR changed, and at what cell voltage.

Usage, from this folder:  python sup_an.py LABEL [LABEL ...]
  LABEL  a case label from logic.py; reads lg_LABEL.npz
"""
import sys

if __name__ == "__main__" and {"-h", "--help"} & set(sys.argv[1:]):
    print(__doc__)
    sys.exit()

import numpy as np
for lab in sys.argv[1:]:
    z = np.load(f"lg_{lab}.npz"); t = z["t"]
    on = z["pwr_n"] < 0.5 * z["vbat"]
    i = np.where(np.diff(on.astype(int)) != 0)[0]
    ev = [(round(float(t[k + 1]), 4), "ON " if on[k + 1] else "OFF", round(float(z["bi"][k + 1]), 3), round(float(z["vbat"][k + 1]), 3)) for k in i]
    clr_low = z["pwr_clr"] < 0.3 * z["vbat"]
    j = np.where(np.diff(clr_low.astype(int)) != 0)[0]
    cl = [(round(float(t[k + 1]), 5), "CLR low" if clr_low[k + 1] else "CLR high", round(float(z["bi"][k + 1]), 3)) for k in j]
    m = (t > 0.01)
    print(f"== {lab}\n  light transitions (t, state, cell OCV, VBAT): {ev}\n  /CLR transitions (t, state, OCV): {cl}")
    print(f"  final: EN_NAV {z['en_nav'][-1]:.2f}  EN_ST {z['en_stern'][-1]:.2f}  VBAT min after start {z['vbat'][m].min():.2f}")
