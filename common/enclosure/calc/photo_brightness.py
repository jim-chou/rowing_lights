"""RowKraft light from the 2026-12-12 photos against the model (tube_measurements_2026-12-12.md).

Prints, writing nothing:
  1. LED positions on RowKraft's board, measured in bare-board photo 02 (the 55 mm board width sets the scale);
  2. the wall luminance pattern of the model in rowkraft.py (fully diffusing wall, measured 56.3 mm tube),
     with the assumed and the measured LED positions, as ratios to compare with photo_uniformity.py;
  3. abeam intensity from photos 03 (red) and 04 (green), using the phone as a luminance meter:
     ISO 160, 1/59 s, f/1.78 (exposure locked; given by the user). Two calibrations bracket it:
       saturation-based (ISO 12232): linear 1.0 = 78 N^2 / (0.65 S t)
       reflected-light meter (K = 12.5): linear 0.18 = 12.5 N^2 / (S t)
     Luminance is linear sRGB Y; intensity is its sum over the 97.6 mm of tube lit below the cap, seen face-on;
  4. the ranges those intensities give, on the COLREG basis (2e-7 lx at the eye) and at the faintest
     star the eye sees (8.3e-9 lx), with 0.8 transmission per nautical mile.
Needs numpy and Pillow.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/photo_brightness.py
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
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rowkraft as rk  # noqa: E402

PHOTOS = Path(__file__).resolve().parents[1] / "photos_2026-12-12"
R, H, OD = 28.15, 115.0, 59.4          # tube, mm (H as in rowkraft_cases.py geometry d)
LIT = 113.5 - 15.9                      # tube length below the cap, mm
ISO, SHUTTER, FNUM = 160, 1 / 59, 1.78
T_WALL, RHO_B = 0.6, 0.65
BOARD_W, BOARD_L = 55.0, 109.0


def load(name):
    return np.asarray(ImageOps.exif_transpose(Image.open(PHOTOS / f"{name}.jpg")).convert("RGB")).astype(float)


def lin(v):
    v = v / 255.0
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def blur(ch, r):
    return np.asarray(Image.fromarray(ch.astype("uint8")).filter(ImageFilter.GaussianBlur(r))).astype(float)


def spots(b, n, mind):
    work, pts = b.copy(), []
    for _ in range(n):
        y, x = np.unravel_index(np.argmax(work), work.shape)
        pts.append((int(x), int(y)))
        work[max(0, y - mind):y + mind, max(0, x - mind):x + mind] = 0
    return pts


def led_positions():
    """LED centres on the board, mm: x from the centre line, z from the board's top edge in the photo.
    The board's edges are found on three rows clear of LEDs and wires; its width and centre are fitted
    linearly down the photo (the board leans slightly away from the camera)."""
    a = load("02_bare_red")
    r = blur(a[..., 0], 3)
    g = np.diff(r, axis=1)
    top = int(np.argmax(np.diff(r[200:500, 600])) + 200)
    rows = (450, 850, 1650)
    xl = [int(np.argmax(g[y, 50:600]) + 50) for y in rows]
    xr = [int(np.argmin(g[y, 700:1300]) + 700) for y in rows]
    wfit = np.polyfit(rows, [b - a_ for a_, b in zip(xl, xr)], 1)
    cfit = np.polyfit(rows, [(a_ + b) / 2 for a_, b in zip(xl, xr)], 1)
    pts = spots(blur(a[..., 0], 4), 6, 120)
    out = {"left": [], "right": []}
    for x, y in sorted(pts, key=lambda p: p[1]):
        s = np.polyval(wfit, y) / BOARD_W
        xc = (x - np.polyval(cfit, y)) / s
        z = (y - top) / (np.polyval(wfit, (top + y) / 2) / BOARD_W)   # mean scale between the top edge and the LED
        out["left" if xc < 0 else "right"].append((xc, z))
    return out


def model_pattern(leds):
    m = rk.m_of(110)
    rk.R, rk.H = R, H
    base = rk.model(T_WALL, rho_b=RHO_B, xc=21.0, p=25.0)
    er = base["Er_share"] * base["phi_led"] / (math.pi * R * H * 1e-6)

    def lum(psi, z):
        cx, cy = math.cos(psi), math.sin(psi)
        e = 0.0
        for lx, ly, lz in leds:
            vx, vy, vz = R * cx - lx, R * cy - ly, z - lz
            d2 = vx * vx + vy * vy + vz * vz
            d = math.sqrt(d2)
            ct, ci = vy / d, (vx * cx + vy * cy) / d
            if ct > 0 and ci > 0:
                e += ct ** m * ci / (d2 * 1e-6)
        return e + er
    return lum


def along(lum, xc, zs):
    psi = math.acos(xc / R)
    pk = [lum(psi, z) for z in zs]
    gaps = [min(lum(psi, zs[i] + t * (zs[i + 1] - zs[i]) / 60) for t in range(61)) for i in range(len(zs) - 1)]
    return np.mean(pk) / np.mean(gaps)


def across(lum, z):
    vals = [lum(math.acos(max(-1.0, min(1.0, (f - 0.5) * OD / R))), z) for f in (0.1, 0.5, 0.9)]
    return max(vals[0], vals[2]) / vals[1]


def shape():
    pos = led_positions()
    print("1. RowKraft LED positions from photo 02 (mm; x from the board centre line, z from the photo's top edge)")
    for side, pts in pos.items():
        print(f"   {side:5s} column: x {np.mean([p[0] for p in pts]):+.1f}, z " + ", ".join(f"{p[1]:.1f}" for p in pts)
              + "; pitch " + ", ".join(f"{b[1] - a[1]:.1f}" for a, b in zip(pts, pts[1:])))
    off = (H - BOARD_L) / 2
    print("\n2. Model wall luminance pattern (fully diffusing wall, T 0.6, 56.3 mm tube): bright spot / gap")
    even = [(sx * 21.0, 4.0, H / 2 + k * 25.0) for sx in (1, -1) for k in (-1, 0, 1)]
    lum = model_pattern(even)
    zs = [H / 2 + k * 25.0 for k in (-1, 0, 1)]
    print(f"   assumed, +-21 mm, 25 mm pitch: along a column {along(lum, 21.0, zs):.2f}; across at an LED row {across(lum, zs[1]):.2f}")
    meas = [(p[0], 4.0, off + p[1]) for pts in pos.values() for p in pts]
    lum = model_pattern(meas)
    for side, pts in pos.items():
        xc = np.mean([p[0] for p in pts])
        print(f"   measured positions, {side} column: along {along(lum, xc, [off + p[1] for p in pts]):.2f}")
    print("   photos (photo_uniformity.py): along 1.8-1.9 red (blue channel), 2.0-2.5 green; across 2.2-2.75 green")


def intensity():
    l_sat = 78 * FNUM ** 2 / (0.65 * ISO * SHUTTER)
    l_mid = 12.5 * FNUM ** 2 / (ISO * SHUTTER) / 0.18
    print(f"\n3. Phone as luminance meter: ISO {ISO}, 1/{1 / SHUTTER:.0f} s, f/{FNUM}: linear 1.0 = {l_mid:.0f} to {l_sat:.0f} cd/m2")
    out = {}
    for name, c in (("03_tube_red", 0), ("04_tube_green", 1)):
        a = load(name)
        L = lin(a)
        Y = 0.2126 * L[..., 0] + 0.7152 * L[..., 1] + 0.0722 * L[..., 2]
        ch = blur(a[..., c], 4)
        col = ch[:, 650]
        cap = next(y for y in range(300, 700) if col[y] > col[y - 30] + 25 and col[y] > 150)
        widths = []
        for y in range(cap + 30, cap + 400):
            ins = np.where(ch[y] > 0.5 * ch[y].max())[0]
            widths.append(ins[-1] - ins[0])
        pxmm = np.median(widths) / OD
        y1 = int(cap + LIT * pxmm)
        s = area = 0.0
        for y in range(cap, y1):
            ins = np.where(ch[y] > 0.35 * ch[y].max())[0]
            s += Y[y, ins[0]:ins[-1] + 1].sum() / pxmm ** 2
            area += (ins[-1] - ins[0] + 1) / pxmm ** 2
        lo, hi = l_mid * s * 1e-6, l_sat * s * 1e-6
        out[name] = (lo, hi)
        print(f"   {name}: {pxmm:.1f} px/mm, area {area:.0f} mm2 (tube {OD * LIT:.0f}), luminance {l_mid * s / area:.0f}-{l_sat * s / area:.0f} cd/m2, "
              f"abeam {lo:.2f}-{hi:.2f} cd")
    print("   model at full charge (rowkraft_cases.py geometry d, T 0.6): red 1.42 cd, green 1.76 cd abeam")
    return out


def rng(i, e):
    lo, hi = 0.01, 20.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 3.43e6 * e * m * m * 0.8 ** (-m) < i else (lo, m)
    return lo


def ranges(meas):
    print("\n4. Range, nm: COLREG basis (2e-7 lx) / faintest star seen (8.3e-9 lx)")
    rows = [("red, measured", *meas["03_tube_red"]), ("green, measured", *meas["04_tube_green"]),
            ("red, model", 1.42, 1.42), ("green, model", 1.76, 1.76)]
    for label, lo, hi in rows:
        print(f"   {label:16s} {lo:.2f}-{hi:.2f} cd: {rng(lo, 2e-7):.2f}-{rng(hi, 2e-7):.2f} / {rng(lo, 8.3e-9):.2f}-{rng(hi, 8.3e-9):.2f}")
    print(f"   cd needed at 1 nm: {3.43e6 * 2e-7 / 0.8:.2f} (COLREG basis), {3.43e6 * 8.3e-9 / 0.8:.3f} (faintest star)")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        for name in ("02_bare_red", "03_tube_red", "04_tube_green"):
            rec.add_file(PHOTOS / f"{name}.jpg")
        rec.phase("shape")
        shape()
        rec.phase("intensity")
        meas = intensity()
        rec.phase("ranges")
        ranges(meas)
