"""Light uniformity of the RowKraft beacon in its tube, from the phone photos of 2026-12-12.

Reads common/enclosure/photos_2026-12-12/ and prints the tables in
common/enclosure/tube_measurements_2026-12-12.md; writes nothing. Needs numpy and Pillow
(requirements.txt).

Photos 01-09 and 11 were taken with exposure and focus locked; 10 and 12 (Wurkkos CL-01) were not,
so they are not measured here. Pixel values are converted from sRGB to linear light; the phone's
own tone curve is still in them, so ratios are approximate. The bare LEDs (01, 02) are clipped.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/photo_uniformity.py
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

from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps

PHOTOS = Path(__file__).resolve().parents[1] / "photos_2026-12-12"
TUBE_OD = 59.4  # mm


def load(name):
    im = ImageOps.exif_transpose(Image.open(PHOTOS / f"{name}.jpg")).convert("RGB")
    return np.asarray(im)


def lin(v):
    v = np.asarray(v, float) / 255.0
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def blurred(a, c, r):
    return np.asarray(Image.fromarray(np.ascontiguousarray(a[..., c])).filter(ImageFilter.GaussianBlur(r))).astype(float)


def spots(b, n, mind):
    """The n strongest maxima of a blurred channel, at least mind px apart, top to bottom."""
    work, pts = b.copy(), []
    for _ in range(n):
        y, x = np.unravel_index(np.argmax(work), work.shape)
        pts.append((int(x), int(y)))
        work[max(0, y - mind):y + mind, max(0, x - mind):x + mind] = 0
    return sorted(pts, key=lambda p: p[1])


def columns(pts, w):
    left = [p for p in pts if p[0] < w / 2]
    right = [p for p in pts if p[0] >= w / 2]
    return [c for c in (left, right) if len(c) >= 2]


def bare():
    print("Bare board (01, 02): share of clipped pixels (255) at each LED centre")
    for name, c in (("01_bare_green", 1), ("02_bare_red", 0)):
        a = load(name)
        pts = spots(blurred(a, c, 4), 6, 120)
        clip = [np.mean(a[y - 6:y + 6, x - 6:x + 6, c] >= 254) for x, y in pts]
        print(f"  {name}: " + " ".join(f"{v:.2f}" for v in clip))


def along_columns():
    print("\nEnclosed at 20 in (03-05): peak / gap along each LED column, linear")
    print("  photo           colour channel  left col  right col  raw peak")
    for name, colours in (("03_tube_red", [("red", 0)]), ("04_tube_green", [("green", 1)]),
                          ("05_tube_both", [("red", 0), ("green", 1)])):
        a = load(name)
        n = 6 if len(colours) == 1 else 3
        for colour, c in colours:
            pts = spots(blurred(a, c, 25), n, 150)
            cols = columns(pts, a.shape[1])
            for ch in sorted({c, 2}):
                b = blurred(a, ch, 12)
                L = lin(b)
                ratios = []
                for col in cols:
                    pk = np.mean([L[y, x] for x, y in col])
                    gaps = []
                    for (x0, y0), (x1, y1) in zip(col, col[1:]):
                        ys = np.arange(y0, y1)
                        xs = np.round(x0 + (x1 - x0) * (ys - y0) / (y1 - y0)).astype(int)
                        gaps.append(L[ys, xs].min())
                    ratios.append(pk / np.mean(gaps))
                raw = max(b[y, x] for x, y in pts)
                cells = "  ".join(f"{r:8.2f}" for r in ratios)
                print(f"  {name:15s} {colour:6s} {'RGB'[ch]:7s} {cells:20s} {raw:5.0f}")


def across_tube():
    print("\nEnclosed at 20 in (03, 04): across the tube, at an LED row and halfway to the next")
    print("  photo          ch  row        px/mm   at 10 / 25 / 50 / 75 / 90 % of width (linear)   side/centre")
    for name, c, chans in (("03_tube_red", 0, (0,)), ("04_tube_green", 1, (1, 2))):
        a = load(name)
        pts = spots(blurred(a, c, 25), 6, 150)
        left = [p for p in pts if p[0] < a.shape[1] / 2]
        rows = (("LED row", left[1][1]), ("halfway", (left[1][1] + left[2][1]) // 2))
        for ch in chans:
            L = lin(blurred(a, ch, 12))
            for label, y in rows:
                row = L[y]
                inside = np.where(row > row.max() * 0.15)[0]
                x0, w = inside[0], inside[-1] - inside[0]
                q = [row[int(x0 + w * f)] for f in (0.1, 0.25, 0.5, 0.75, 0.9)]
                print(f"  {name:14s} {'RGB'[ch]}   {label:9s} {w / TUBE_OD:6.1f}   "
                      + "  ".join(f"{v:.3f}" for v in q) + f"   {max(q[0], q[4]) / q[2]:10.2f}")


def closeups():
    print("\nClose-ups against the tube (06-08): frame corners / peak, linear")
    for name, c in (("06_closeup_green", 1), ("07_closeup_red_a", 0), ("08_closeup_red_b", 0)):
        a = load(name)
        b = blurred(a, c, 20)
        L = lin(b)
        h, w = L.shape
        pk = L.max()
        corners = [L[50:250, 50:250], L[50:250, w - 250:w - 50], L[h - 250:h - 50, 50:250], L[h - 250:h - 50, w - 250:w - 50]]
        print(f"  {name:17s} {'RGB'[c]}  raw peak {b.max():4.0f}  corners " + " ".join(f"{m.mean() / pk:.2f}" for m in corners))


def boundary():
    a = load("09_closeup_boundary")
    h, w = a.shape[:2]
    R = lin(blurred(a, 0, 20))[h // 2 - 300:h // 2 + 300].mean(0)
    G = lin(blurred(a, 1, 20))[h // 2 - 300:h // 2 + 300].mean(0)
    print("\nRed/green boundary (09): across the frame, linear")
    print("  % width     R      G    R+G   G share")
    for f in range(0, 101, 10):
        x = min(int(w * f / 100), w - 1)
        print(f"  {f:6d}  {R[x]:.3f}  {G[x]:.3f}  {R[x] + G[x]:.3f}  {G[x] / (R[x] + G[x]):.2f}")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["photos"] = 9
        rec.phase("bare")
        bare()
        rec.phase("along")
        along_columns()
        rec.phase("across")
        across_tube()
        rec.phase("closeups")
        closeups()
        boundary()
