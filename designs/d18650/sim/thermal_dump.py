"""Dump the copper and part positions of the d18650 board for the heat model (thermal.py).

Run with KiCad's python (needs pcbnew); read-only on the board:
    "C:/Program Files/KiCad/10.0/bin/python.exe" thermal_dump.py [board.kicad_pcb] [out.npz] [step_mm]

Writes thermal_board.npz: the copper of every net on each layer as a 0.25 mm on/off raster
(tracks, pads, filled zones), the vias, and the pads of every part. Coordinates are from the
drill/place origin (x 0.8 to 55.8, y 0 to 109), as in cpl.csv.
"""
import sys

if __name__ == "__main__" and {"-h", "--help"} & set(sys.argv[1:]):
    print(__doc__)
    sys.exit()

import os
import numpy as np
import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'combined', 'kicad', 'boatlight.kicad_pcb')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'thermal_board.npz')
STEP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
X0, W, H = 0.8, 55.0, 109.0

b = pcbnew.LoadBoard(BOARD)
org = b.GetDesignSettings().GetAuxOrigin()
px = lambda v: (v - org.x) / 1e6
py = lambda v: (v - org.y) / 1e6
nx, ny = int(W / STEP), int(H / STEP)
xc = X0 + (np.arange(nx) + 0.5) * STEP
yc = (np.arange(ny) + 0.5) * STEP


def raster(ps):
    """Even-odd scanline fill at the cell centres."""
    ps.Fracture()
    cross = [[] for _ in range(ny)]
    for i in range(ps.OutlineCount()):
        o = ps.Outline(i)
        n = o.PointCount()
        p = [(px(o.CPoint(k).x), py(o.CPoint(k).y)) for k in range(n)]
        for (xa, ya), (xb, yb) in zip(p, p[1:] + p[:1]):
            if ya == yb:
                continue
            lo, hi = min(ya, yb), max(ya, yb)
            for j in range(max(0, int(np.ceil(lo / STEP - 0.5))), min(ny, int(np.ceil(hi / STEP - 0.5)))):
                cross[j].append(xa + (yc[j] - ya) * (xb - xa) / (yb - ya))
    m = np.zeros((ny, nx), bool)
    for j, c in enumerate(cross):
        c.sort()
        for a, e in zip(c[::2], c[1::2]):
            m[j] |= (xc >= a) & (xc < e)
    return m


cu = {}
for name, lid in (('F', pcbnew.F_Cu), ('B', pcbnew.B_Cu)):
    ps = pcbnew.SHAPE_POLY_SET()
    for z in b.Zones():
        if z.IsOnLayer(lid) and not z.GetIsRuleArea():
            ps.Append(z.GetFilledPolysList(lid))
    for t in b.GetTracks():
        if t.IsOnLayer(lid):
            t.TransformShapeToPolygon(ps, lid, 0, 5000, pcbnew.ERROR_INSIDE)
    for f in b.GetFootprints():
        for p in f.Pads():
            if p.IsOnLayer(lid):
                p.TransformShapeToPolygon(ps, lid, 0, 5000, pcbnew.ERROR_INSIDE)
    ps.Simplify()
    cu[name] = raster(ps)

vias = np.array([(px(t.GetPosition().x), py(t.GetPosition().y), t.GetDrillValue() / 1e6)
                 for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T])
pads = [(f.GetReference(), p.GetNumber(), 'F' if p.IsOnLayer(pcbnew.F_Cu) else 'B', px(p.GetPosition().x),
         py(p.GetPosition().y), p.GetBoundingBox().GetWidth() / 1e6, p.GetBoundingBox().GetHeight() / 1e6)
        for f in b.GetFootprints() for p in f.Pads() if p.GetNumber()]
np.savez_compressed(OUT, step=STEP, x0=X0, F=np.packbits(cu['F'], axis=1), B=np.packbits(cu['B'], axis=1), shape=(ny, nx),
                    vias=vias, pad_ref=[p[0] for p in pads], pad_num=[p[1] for p in pads], pad_side=[p[2] for p in pads],
                    pad_geo=np.array([p[3:] for p in pads]))
print(f"copper F {cu['F'].mean():.0%}, B {cu['B'].mean():.0%} of the board; {len(vias)} vias, {len(pads)} pads -> {OUT}")
