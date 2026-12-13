"""RowKraft beacon: resistor drive over a discharge (design report, preliminary,
"Brightness compared with the RowKraft beacon").

Model, matching that section's simple comparison basis:
  * one LiPo cell, OCV against state of charge (typical curve, 4.18 V full, 3.0 V empty); no internal resistance
  * per colour, 6 straw-hat LEDs in parallel on ONE resistor R_bank (seen on the board, see
    common/enclosure/rowkraft_nav_board_2026-12-09.md). With matched LEDs this is the same as 6 LEDs each
    with its own resistor of 6 * R_bank, which is how the first version of that section stated it.
  * LED Vf = V0 + I * Rd (fitted to that section's first table)
  * light = efficacy (lm/W of LED electrical power) * Vf * I; axis cd = lm / 2.2 (OSW44L56A1A straw hat);
    the arc edge, 56 deg off axis, gets half the axis value; the enclosure loses 30%
  * 1 nm = 0.9 cd, 2 nm = 4.3 cd at the arc edge

--check     reproduce the section's first version (1200 mAh, per-LED resistors 108 / 132 / 78 ohm)
(default)   1000 mAh (the 603450 cell seen on the board): choose bank resistors that last 8 h to 3.0 V and keep
            red and green above 1 nm for the longest, then print the section's tables
Run: .venv/Scripts/python.exe -I common/enclosure/calc/rowkraft_drive.py [--check]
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
    ap.add_argument("--check", action="store_true",
                    help="reproduce the section's first version (1200 mAh, per-LED resistors 108 / 132 / 78 ohm)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

OCV = [(1.00, 4.18), (0.90, 4.05), (0.80, 3.96), (0.70, 3.89), (0.60, 3.82), (0.50, 3.77), (0.40, 3.73),
       (0.30, 3.69), (0.20, 3.65), (0.10, 3.57), (0.05, 3.45), (0.02, 3.25), (0.00, 3.00)]
LED = {"red": (1.767, 9.1), "green": (2.61, 13.3), "white": (2.62, 13.3)}       # V0, Rd (ohm)
EFF = {"red": {"low": 30, "typ": 45, "high": 60}, "green": {"low": 45, "typ": 65, "high": 90},
       "green505": {"low": 25, "typ": 35, "high": 45}, "white": {"low": 80, "typ": 105, "high": 130}}
CD_PER_LM = 1 / 2.2 * 0.5 * 0.7            # arc edge, after the enclosure
N = 6                                      # LEDs per bank (per side / per stern face)
NM1, NM2 = 0.9, 4.3


def ocv(s):
    for (s1, v1), (s0, v0) in zip(OCV, OCV[1:]):
        if s >= s0:
            return v0 + (v1 - v0) * (s - s0) / (s1 - s0)
    return OCV[-1][1]


def i_led(v, r_bank, colour):
    v0, rd = LED["green" if colour == "green505" else colour]
    # bank: N LEDs in parallel through r_bank -> each LED sees r_bank * N
    return max(0.0, (v - v0) / (r_bank * N + rd))


def cd(i, colour, grade):
    v0, rd = LED["green" if colour == "green505" else colour]
    return N * EFF[colour][grade] * (v0 + i * rd) * i * CD_PER_LM


def run(cap_ah, banks, grade="typ", dt=1 / 120, tmax=30.0):
    """banks: {name: (colour, r_bank)}. Returns rows (t, v, {name: (mA per LED, cd)}) until 3.0 V."""
    s, t, rows = 1.0, 0.0, []
    while True:
        v = ocv(s)
        st = {n: (i_led(v, r, c), c) for n, (c, r) in banks.items()}
        rows.append((t, v, {n: (i * 1e3, cd(i, c, grade)) for n, (i, c) in st.items()}))
        if v <= 3.0 + 1e-9 or t > tmax:
            return rows
        s -= sum(N * i for i, _ in st.values()) * dt / cap_ah
        t += dt


def runtime(rows):
    return rows[-1][0]


def time_above(rows, name, lim=NM1):
    last = 0.0
    for t, _, d in rows:
        if d[name][1] >= lim:
            last = t
        else:
            break
    return last


def at(rows, t):
    return min(rows, key=lambda r: abs(r[0] - t))


def choose(cap_ah, hours=8.0, gcol="green"):
    """Bank resistors (ohm) for red and green: nav lasts `hours` to 3.0 V, and the colour that drops below 1 nm
    first does so as late as possible (typical LEDs, 525 nm green). White: lasts `hours` alone."""
    best = None
    for rr10 in range(80, 400):
        rr = rr10 / 10
        for rg10 in range(80, 500, 2):
            rg = rg10 / 10
            rows = run(cap_ah, {"red": ("red", rr), "green": (gcol, rg)}, dt=1 / 30)
            if runtime(rows) < hours:
                continue
            score = min(time_above(rows, "red"), time_above(rows, "green"))
            if best is None or score > best[0] + 1e-9:
                best = (score, rr, rg)
    rw = None
    for rw10 in range(50, 400):
        r = rw10 / 10
        if runtime(run(cap_ah, {"w1": ("white", r), "w2": ("white", r)}, dt=1 / 30)) >= hours:
            rw = r
            break
    return best[1], best[2], rw


def report(cap_ah, rr, rg, rw):
    nav = {"red": ("red", rr), "green": ("green", rg)}
    rows = run(cap_ah, nav)
    T = runtime(rows)
    print(f"\n=== {cap_ah*1000:.0f} mAh; bank resistors red {rr:.1f} ohm, green {rg:.1f} ohm, white {rw:.1f} ohm "
          f"(per-LED equivalent {rr*N:.0f} / {rg*N:.0f} / {rw*N:.0f} ohm); nav runtime to 3.0 V {T:.2f} h")
    for nm, v in (("red", 3.7), ("green", 3.7)):
        print(f"  {nm} per LED at 3.7 V: {i_led(3.7, nav[nm][1], nm)*1e3:.1f} mA")
    print(f"  white per LED at 3.7 V: {i_led(3.7, rw, 'white')*1e3:.1f} mA")
    print("  hour by hour (typical, 525 nm):  t   Vbat  red mA  red cd  grn mA  grn cd")
    for t in (0, T * 3.7 / 8, T * 7 / 8, T):
        r = at(rows, t)
        print(f"     {r[0]:5.2f} h  {r[1]:.2f}  {r[2]['red'][0]:5.1f}  {r[2]['red'][1]:5.2f}   {r[2]['green'][0]:5.1f}  {r[2]['green'][1]:5.2f}")
    for t in range(0, int(T) + 1):
        r = at(rows, t)
        print(f"       {t} h: {r[1]:.2f} V  red {r[2]['red'][1]:.2f}  green {r[2]['green'][1]:.2f} cd")
    print("  hours at >= 1 nm:  green used / grade -> red, green")
    for gcol, glab in (("green", "525 nm"), ("green505", "505 nm (COLREG)")):
        for grade in ("typ", "low"):
            rw_ = run(cap_ah, {"red": ("red", rr), "green": (gcol, rg)}, grade=grade)
            g = time_above(rw_, "green")
            print(f"     {glab:16s} {grade}: red {time_above(rw_, 'red'):.1f} h, green {g:.1f} h"
                  f"  (green start {rw_[0][2]['green'][1]:.2f} cd)")
    rr5, rg5, _ = choose(cap_ah, gcol="green505")
    print(f"  505 nm green with resistors re-chosen for it (red {rr5:.1f}, green {rg5:.1f} ohm per bank):")
    for grade in ("typ", "low"):
        r5 = run(cap_ah, {"red": ("red", rr5), "green": ("green505", rg5)}, grade=grade)
        print(f"     {grade}: red {time_above(r5, 'red'):.1f} h, green {time_above(r5, 'green'):.1f} h")
    st = run(cap_ah, {"w1": ("white", rw), "w2": ("white", rw)})
    tw = runtime(st)
    print(f"  stern per face: start {st[0][2]['w1'][1]:.2f} cd, {at(st, tw*7/8)[2]['w1'][1]:.2f} at 7/8, "
          f"end {st[-1][2]['w1'][1]:.2f}; 2 nm for {time_above(st, 'w1', NM2):.1f} h, 1 nm for {time_above(st, 'w1'):.1f} h; runtime {tw:.2f} h")
    for cap2 in (1.0, 1.2, 1.8):
        print(f"  nav runtime on {cap2*1000:.0f} mAh with these resistors: {runtime(run(cap2, nav, dt=1/60)):.1f} h")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["mode"] = "check" if _ARGS.check else "default"
        if _ARGS.check:
            rec.phase("report")
            report(1.2, 108 / N, 132 / N, 78 / N)
        else:
            rec.phase("choose")
            rr, rg, rw = choose(1.0)
            rec.phase("report")
            report(1.0, rr, rg, rw)
