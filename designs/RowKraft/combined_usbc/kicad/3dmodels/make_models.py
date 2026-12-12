"""Write simple box-built VRML models for the RowKraft board's USB-B socket (J1) and lever switch (SW1).

KiCad's installed 3D library has no USB-B or V-size switch model, so these are drawn from the parts'
published dimensions and the board's own footprints, in each footprint's coordinates (x right, y down,
z up from the board's top face; KiCad reads VRML in units of 0.1 inch):

  USB_B_MillMax_897-43-004.wrl   Full-size USB-B through-hole socket, 16.5 x 12.1 x 10.9 mm shell with
                                 its mouth at x = 15.0 (the footprint's F.Fab outline), mouth 8.45 x 7.78,
                                 tongue, four signal pins and two shell legs through the board.
  SW_V_SimRoller_Bottom.wrl      V-size snap switch (Omron V-154-1C25 / BAOLIAN copy), 27.8 x 15.9 x 10.3 mm
                                 body lying flat on the BOTTOM face (z below -1.6), turned -6.0 degrees like
                                 the footprint, simulated-roller lever as drawn on its B.Fab layer, COM and
                                 NO tabs bent to their pads, two M3 screws with nuts on the top face.

Usage:  python make_models.py          (writes both .wrl files next to this script)
"""
import sys

if any(a in ('-h', '--help') for a in sys.argv[1:]):
    print(__doc__)
    sys.exit(0)

import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = 1.6


class Model:
    def __init__(self):
        self.shapes = []

    def box(self, centre, size, colour, angle=0.0, shine=0.3):
        """Box centred at (x, y, z) mm, size (dx, dy, dz) mm, turned by angle degrees about z (footprint frame)."""
        cx, cy, cz = centre
        dx, dy, dz = (s / 2 for s in size)
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        pts = []
        for z in (cz - dz, cz + dz):
            for ux, uy in ((-dx, -dy), (dx, -dy), (dx, dy), (-dx, dy)):
                pts.append((cx + ux * c - uy * s, cy + ux * s + uy * c, z))
        self.shapes.append((pts, colour, shine))

    def bar(self, p0, p1, width, z0, z1, colour, shine=0.3):
        """Flat bar from p0 to p1 (x, y in mm), width across, from z0 to z1."""
        (x0, y0), (x1, y1) = p0, p1
        length = math.hypot(x1 - x0, y1 - y0)
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        self.box(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), (length, width, z1 - z0), colour, ang, shine)

    def write(self, name, title):
        faces = '0,1,2,3,-1,7,6,5,4,-1,0,4,5,1,-1,1,5,6,2,-1,2,6,7,3,-1,3,7,4,0,-1'
        out = ['#VRML V2.0 utf8', f'# {title}', '# Written by make_models.py (simple boxes, not a maker model).']
        for pts, (r, g, b), shine in self.shapes:
            coords = ', '.join(f'{x / 2.54:.4f} {-y / 2.54:.4f} {z / 2.54:.4f}' for x, y, z in pts)
            out.append('Shape { appearance Appearance { material Material { '
                       f'diffuseColor {r} {g} {b} specularColor {shine} {shine} {shine} shininess {shine} }} }}\n'
                       f'  geometry IndexedFaceSet {{ solid TRUE coord Coordinate {{ point [ {coords} ] }} '
                       f'coordIndex [ {faces} ] }} }}')
        path = os.path.join(HERE, name)
        with open(path, 'w', newline='\n') as f:
            f.write('\n'.join(out) + '\n')
        print('wrote', path, len(self.shapes), 'boxes')


STEEL, BLACK, GOLD, TIN, NUT = (0.75, 0.76, 0.78), (0.08, 0.08, 0.09), (0.83, 0.68, 0.22), (0.82, 0.82, 0.80), (0.6, 0.6, 0.62)


def usb_b():
    m = Model()
    x0, x1, y0, y1, h, t = -1.49, 15.01, -4.8, 7.3, 10.9, 0.3
    yc = (y0 + y1) / 2
    w = y1 - y0
    mw, mh, mz = 8.45, 7.78, 5.6                      # mouth width, height, centre height
    # shell: back, roof, floor, sides, and the front face around the mouth
    m.box((x0 + t / 2, yc, h / 2), (t, w, h), STEEL)
    m.box(((x0 + x1) / 2, yc, h - t / 2), (x1 - x0, w, t), STEEL)
    m.box(((x0 + x1) / 2, yc, t / 2 + 0.05), (x1 - x0, w, t), STEEL)
    m.box(((x0 + x1) / 2, y0 + t / 2, h / 2), (x1 - x0, t, h), STEEL)
    m.box(((x0 + x1) / 2, y1 - t / 2, h / 2), (x1 - x0, t, h), STEEL)
    zt, zb = mz + mh / 2, mz - mh / 2
    m.box((x1 - t / 2, yc, (h + zt) / 2), (t, w, h - zt), STEEL)
    m.box((x1 - t / 2, yc, zb / 2), (t, w, zb), STEEL)
    m.box((x1 - t / 2, y0 + (w - mw) / 4, mz), (t, (w - mw) / 2, mh), STEEL)
    m.box((x1 - t / 2, y1 - (w - mw) / 4, mz), (t, (w - mw) / 2, mh), STEEL)
    # insulator behind the mouth, and the tongue with its four contacts
    m.box(((x0 + 4.5) / 2 + 0.2, yc, h / 2), (4.5 - x0, w - 2 * t, h - 2 * t), BLACK, shine=0.1)
    m.box(((4.5 + x1) / 2 - 0.2, yc, mz + 0.4), (x1 - 4.5 - 0.6, 5.0, 2.4), BLACK, shine=0.1)
    for dy in (-1.75, -0.6, 0.6, 1.75):
        m.box(((4.5 + x1) / 2, yc + dy, mz + 1.65), (x1 - 4.5 - 1.5, 0.6, 0.1), GOLD, shine=0.6)
    # pins and shell legs through the board
    for x, y in ((0, 0), (0, 2.5), (2.0, 2.5), (2.0, 0)):
        m.box((x, y, -0.5), (0.64, 0.64, 3.6), GOLD, shine=0.6)
    for x, y in ((4.71, -4.77), (4.71, 7.27)):
        m.box((x, y, -0.6), (0.4, 2.0, 3.6), STEEL)
    m.write('USB_B_MillMax_897-43-004.wrl', 'Full-size USB-B through-hole socket (Mill-Max 897-43-004-90-000000 class), RowKraft J1')


def v_switch():
    m = Model()
    ang = math.degrees(math.atan2(-2.907, 27.647))     # -6.0 degrees, from the footprint's B.Fab outline
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    P = lambda u, v: (u * c - v * s, u * s + v * c)  # switch frame (u along the body, v across) to footprint
    zb = -BOARD
    # body: 27.8 x 15.9 on the board's bottom face, 10.3 thick
    m.box((0, 0, zb - 10.3 / 2), (27.8, 15.9, 10.3), BLACK, ang, shine=0.15)
    # plunger on the lever side, under the lever
    px, py = P(-3.0, -7.95 - 0.6)
    m.box((px, py, zb - 10.3 / 2), (2.5, 1.2, 3.0), (0.85, 0.15, 0.1), ang)
    # lever: 0.5 mm stainless strip on edge, 3.0 to 7.3 mm below the board, as drawn on B.Fab
    l0, l1 = (12.830, -10.902), (-23.187, -10.131)
    m.bar(l0, l1, 0.5, zb - 7.3, zb - 3.0, STEEL, shine=0.6)
    m.bar(P(13.9, -7.95), l0, 0.5, zb - 7.3, zb - 3.0, STEEL, shine=0.6)          # bend round the far end
    hx, hy = l1
    m.bar(l1, (hx + 0.5, hy - 3.0), 0.5, zb - 7.3, zb - 3.0, STEEL, shine=0.6)   # R3.5 hook, drawn straight
    # .187 in tabs, bent flat to their pads (COM pad 2, NO pad 1)
    for pad, root in (((-8.175, 12.500), P(-9.44, 7.95)), ((-21.175, 5.260), P(-13.9, 3.0))):
        m.bar(root, pad, 4.75, zb - 0.6, zb - 0.1, TIN, shine=0.5)
    # M3 screws: heads on the switch's outer face, nuts on the top face
    for hole in ((-11.578, -3.961), (11.578, 3.961)):
        m.box((hole[0], hole[1], zb - 10.3 - 1.0), (5.5, 5.5, 2.0), NUT, shine=0.5)
        m.box((hole[0], hole[1], 1.2), (5.5, 5.5, 2.4), NUT, 30.0, shine=0.5)
        m.box((hole[0], hole[1], 2.9), (2.9, 2.9, 1.0), NUT, shine=0.5)
    m.write('SW_V_SimRoller_Bottom.wrl', 'V-size snap switch with simulated-roller lever on the bottom face (Omron V-154-1C25 class), RowKraft SW1')


if __name__ == '__main__':
    usb_b()
    v_switch()
