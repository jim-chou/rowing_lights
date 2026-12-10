"""Dump the routed copper of the d18650 board for the power-path analysis (paths.py).

Run with KiCad's python (needs pcbnew); read-only on the board:
    "C:/Program Files/KiCad/10.0/bin/python.exe" paths_dump.py [board.kicad_pcb] [out.json]

Writes, per net of interest:
  - every track segment and via (for the trace graph),
  - every pad (position, layers, size),
  - for /GND only: the fractured copper polygons per layer (tracks + pads + filled zones),
    so paths.py can rasterize the pours and solve the return-path resistance on a grid.
"""
import sys

if __name__ == "__main__" and {"-h", "--help"} & set(sys.argv[1:]):
    print(__doc__)
    sys.exit()

import math
import json, os
import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'combined', 'kicad', 'boatlight.kicad_pcb')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'paths_copper.json')

b = pcbnew.LoadBoard(BOARD)
mm = lambda v: v / 1e6
LAYERS = {'F.Cu': pcbnew.F_Cu, 'B.Cu': pcbnew.B_Cu}

tracks, vias = [], []
for t in b.GetTracks():
    if t.Type() == pcbnew.PCB_VIA_T:
        p = t.GetPosition()
        vias.append(dict(net=t.GetNetname(), x=mm(p.x), y=mm(p.y), dia=mm(t.GetWidth(pcbnew.F_Cu)), drill=mm(t.GetDrillValue())))
    elif t.Type() == pcbnew.PCB_TRACE_T:
        s, e = t.GetStart(), t.GetEnd()
        tracks.append(dict(net=t.GetNetname(), layer=t.GetLayerName(), x1=mm(s.x), y1=mm(s.y), x2=mm(e.x), y2=mm(e.y), w=mm(t.GetWidth())))
    elif t.Type() == pcbnew.PCB_ARC_T:
        # Filleted corners: model each arc as 4 straight chords through points on the arc.
        c, r = t.GetCenter(), t.GetRadius()
        a0 = math.atan2(t.GetStart().y - c.y, t.GetStart().x - c.x)
        am = math.atan2(t.GetMid().y - c.y, t.GetMid().x - c.x)
        a1 = math.atan2(t.GetEnd().y - c.y, t.GetEnd().x - c.x)
        sweep = (am - a0 + math.pi) % (2 * math.pi) - math.pi
        sweep += (a1 - am + math.pi) % (2 * math.pi) - math.pi
        pts = [(c.x + r * math.cos(a0 + sweep * k / 4), c.y + r * math.sin(a0 + sweep * k / 4)) for k in range(5)]
        pts[0] = (t.GetStart().x, t.GetStart().y)
        pts[-1] = (t.GetEnd().x, t.GetEnd().y)
        for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
            tracks.append(dict(net=t.GetNetname(), layer=t.GetLayerName(), x1=mm(xa), y1=mm(ya), x2=mm(xb), y2=mm(yb), w=mm(t.GetWidth())))

pads = []
for f in b.GetFootprints():
    for p in f.Pads():
        if not p.GetNetname():
            continue
        pos = p.GetPosition()
        pads.append(dict(ref=f.GetReference(), num=p.GetNumber(), net=p.GetNetname(), x=mm(pos.x), y=mm(pos.y),
                         layers=[n for n, l in LAYERS.items() if p.IsOnLayer(l)],
                         sx=mm(p.GetBoundingBox().GetWidth()), sy=mm(p.GetBoundingBox().GetHeight()),
                         tht=p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH))


def poly_points(ps):
    out = []
    ps.Fracture()
    for i in range(ps.OutlineCount()):
        o = ps.Outline(i)
        out.append([(mm(o.CPoint(k).x), mm(o.CPoint(k).y)) for k in range(o.PointCount())])
    return out


gnd = {}
net = '/GND'
for name, lid in LAYERS.items():
    ps = pcbnew.SHAPE_POLY_SET()
    for z in b.Zones():
        if z.GetNetname() == net and z.IsOnLayer(lid):
            ps.Append(z.GetFilledPolysList(lid))
    for t in b.GetTracks():
        if t.GetNetname() == net and t.IsOnLayer(lid):
            t.TransformShapeToPolygon(ps, lid, 0, 5000, pcbnew.ERROR_INSIDE)
    for f in b.GetFootprints():
        for p in f.Pads():
            if p.GetNetname() == net and p.IsOnLayer(lid):
                p.TransformShapeToPolygon(ps, lid, 0, 5000, pcbnew.ERROR_INSIDE)
    ps.Simplify()
    gnd[name] = poly_points(ps)

json.dump(dict(board=os.path.abspath(BOARD), thickness=mm(b.GetDesignSettings().GetBoardThickness()),
               tracks=tracks, vias=vias, pads=pads, gnd_polys=gnd), open(OUT, 'w'))
print(f'{len(tracks)} tracks, {len(vias)} vias, {len(pads)} pads; GND polygons ' +
      ', '.join(f'{k}: {len(v)}' for k, v in gnd.items()) + f' -> {OUT}')
