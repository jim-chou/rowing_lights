import sys, numpy as np
for lab in sys.argv[1:]:
    z = np.load(f"lg_{lab}.npz"); t = z["t"]
    out = [lab]
    for a in (1.5, 2.8):
        m = (t > a - 1e-4) & (t < a + 0.02)
        vb = z["vbat"][m]; st = z["en_stern"][m]; nv = z["en_nav"][m]; nc = z["nclr"][m]
        out.append(f"on@{a}: VBAT min {vb.min():.2f} V, NCLR min {nc.min():.2f}, EN_ST range {st.min():.2f}-{st.max():.2f}, EN_NAV range {nv.min():.2f}-{nv.max():.2f}")
    m = (t > 1.3) & (t < 1.45)
    out.append(f"standby Ibat avg {np.mean(-z['ib'][m])*1e6:.2f} uA (model: R5 + leak + CTRL pd)")
    print("\n  ".join(out))
