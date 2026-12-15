"""Write simple VRML models (boxes and prisms) for the parts of the powerOnly board that KiCad 10's 3D library
has no model for: the USB-B socket (J1), the lever switch (SW1), the PTC fuses (F1, F2) and the two-cell holder (BT1).
Copied from designs/updatedSimple/bowstern_smt, with the LEDs and the pin headers taken out and the holder added.

KiCad's installed 3D library has no USB-B or V-size switch model, so these are drawn from the parts'
published dimensions and the board's own footprints, in each footprint's coordinates (x right, y down,
z up from the board's top face; KiCad reads VRML in units of 0.1 inch):

  USB_B_MillMax_897-43-004.wrl   Full-size USB-B through-hole socket, 16.5 x 12.1 x 10.9 mm shell with
                                 its mouth at x = 15.0 (the footprint's F.Fab outline), mouth 8.45 x 7.78,
                                 tongue, four signal pins and two shell legs through the board.
  SW_V_SimRoller_Bottom.wrl      V-size snap switch (Omron V-154-1C25 / BAOLIAN copy), 27.8 x 15.9 x 10.3 mm
                                 body lying flat on the BOTTOM face (z below -1.6), turned -6.0 degrees like
                                 the footprint, drawn from the photographs in designs/RowKraft/reference
                                 (water_buffalo_battery_face.jpg, water_buffalo_usb_face.jpg, switch_side.jpg,
                                 bottom_mirrored_upper.jpg): dark base on the board with a teal cover outside;
                                 the lever fixed at the NO-tab end and rising to a simulated-roller tip about
                                 8 mm past the other end (the yellow-LED side), as the lever line on the
                                 footprint's B.Fab layer shows it; the NO tab straight out
                                 of the end face and the COM tab out of the cell-side face and bent toward
                                 the NO end, both standing on edge clear of the board, each joined to its pad
                                 by a short wire through the hole; two pan-head screws through the cover with
                                 hex nuts and thread ends on the top face. No NC tab is drawn: the
                                 photographs show none.
  Fuse_1812_4532Metric.wrl       1812 PTC fuse, 4.5 x 3.2 x 1.0 mm, green body and tinned ends (Littelfuse
                                 1812L200/16GR, C18198340, F1 and F2); the height is a typical value, not checked against
                                 the datasheet's maximum. Generated, not a maker model.
  BatteryHolder_Keystone_1049_2x18650.wrl
                                 Keystone 1049 holder, 77.1 x 39.8 mm, with two 18650 cells in it (18.0 mm to the
                                 top of the cells, 19.1 mm apart, + ends at +x), drawn from page 27 of Keystone's
                                 battery catalog. Wall heights are read by eye. Generated, not a maker model.

Usage:  python make_models.py          (writes the .wrl files next to this script)
"""
import argparse
import os
import sys

VERSION = "0.5.0"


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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import math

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
        self.shapes.append((pts, BOX_FACES, colour, shine))

    def prism(self, centre, radius, sides, z0, z1, colour, angle=0.0, shine=0.3):
        """Upright regular prism (a hex nut, or a round part with many sides) centred at (x, y), from z0 to z1;
        radius is to the corners, and angle turns the first corner from the x axis."""
        cx, cy = centre
        pts = []
        for z in (z0, z1):
            for k in range(sides):
                a = math.radians(angle) + 2 * math.pi * k / sides
                pts.append((cx + radius * math.cos(a), cy + radius * math.sin(a), z))
        faces = [list(range(sides)), list(range(2 * sides - 1, sides - 1, -1))]
        faces += [[k, k + sides, (k + 1) % sides + sides, (k + 1) % sides] for k in range(sides)]
        self.shapes.append((pts, ''.join(','.join(map(str, f)) + ',-1,' for f in faces).rstrip(','), colour, shine))

    def bar(self, p0, p1, width, z0, z1, colour, shine=0.3):
        """Flat bar from p0 to p1 (x, y in mm), width across, from z0 to z1."""
        (x0, y0), (x1, y1) = p0, p1
        length = math.hypot(x1 - x0, y1 - y0)
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        self.box(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), (length, width, z1 - z0), colour, ang, shine)

    def write(self, name, title):
        out = ['#VRML V2.0 utf8', f'# {title}', '# Written by make_models.py (simple boxes, not a maker model).']
        for pts, faces, (r, g, b), shine in self.shapes:
            coords = ', '.join(f'{x / 2.54:.4f} {-y / 2.54:.4f} {z / 2.54:.4f}' for x, y, z in pts)
            out.append('Shape { appearance Appearance { material Material { '
                       f'diffuseColor {r} {g} {b} specularColor {shine} {shine} {shine} shininess {shine} }} }}\n'
                       f'  geometry IndexedFaceSet {{ solid TRUE coord Coordinate {{ point [ {coords} ] }} '
                       f'coordIndex [ {faces} ] }} }}')
        path = os.path.join(HERE, name)
        with open(path, 'w', newline='\n') as f:
            f.write('\n'.join(out) + '\n')
        print('wrote', path, len(self.shapes), 'shapes')


BOX_FACES = '0,1,2,3,-1,7,6,5,4,-1,0,4,5,1,-1,1,5,6,2,-1,2,6,7,3,-1,3,7,4,0,-1'
TEAL, BASE = (0.10, 0.36, 0.33), (0.10, 0.09, 0.08)
STEEL, BLACK, GOLD, TIN, NUT = (0.75, 0.76, 0.78), (0.08, 0.08, 0.09), (0.83, 0.68, 0.22), (0.82, 0.82, 0.80), (0.6, 0.6, 0.62)

CELL, WHITE = (0.16, 0.45, 0.62), (0.93, 0.93, 0.90)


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
    Z = lambda h: -BOARD - h                         # h mm out from the bottom face

    def strip(p0, p1, h0, h1, colour, t=0.5, shine=0.5):
        """Metal strip standing on edge from p0 to p1 (switch frame), t thick, from h0 to h1 off the board."""
        m.bar(P(*p0), P(*p1), t, Z(h1), Z(h0), colour, shine)

    # body, 27.8 x 15.9 x 10.3: dark base on the board, teal cover outside (the screw heads sit on the cover)
    m.box((0, 0, Z(6.6 / 2)), (27.8, 15.9, 6.6), BASE, ang, shine=0.1)
    m.box((0, 0, Z((6.6 + 10.3) / 2)), (27.8, 15.9, 10.3 - 6.6), TEAL, ang, shine=0.15)
    # plunger under the lever, near the free end
    px, py = P(9.0, -7.95 - 0.4)
    m.box((px, py, Z(5.15)), (2.0, 0.8, 3.0), BASE, ang)
    # lever: 0.5 mm stainless strip on edge. Fixed at the NO-tab end, it rises about 6 degrees from the
    # body's top-edge face and ends in the simulated roller (an arc, R 2.5) about 8 mm past the other end.
    la, lb, r = (-12.0, -8.4), (19.0, -11.5), 2.5
    strip((la[0], -7.95), la, 3.0, 7.3, STEEL)
    strip(la, lb, 3.0, 7.3, STEEL, shine=0.6)
    d = math.atan2(lb[1] - la[1], lb[0] - la[0])
    du, dv = math.cos(d), math.sin(d)
    nu, nv = -dv, du                                  # across the lever, toward the body
    arc = [(lb[0] + r * nu + r * (-nu * math.cos(t) + du * math.sin(t)),
            lb[1] + r * nv + r * (-nv * math.cos(t) + dv * math.sin(t)))
           for t in (math.radians(a) for a in range(0, 121, 20))]
    for p0, p1 in zip(arc, arc[1:]):
        strip(p0, p1, 3.0, 7.3, STEEL, shine=0.6)
    # .187 in tabs, 0.8 thick, standing on edge at mid-height of the body and clear of the board.
    # NO (pad 1): straight out of the end face. COM (pad 2): out of the cell-side face, then bent toward NO.
    strip((-13.9, 3.7), (-16.0, 3.7), 1.5, 6.9, TIN, 0.8)
    strip((-16.0, 3.7), (-23.6, 3.7), 1.8, 6.55, TIN, 0.8)
    strip((-2.5, 7.95), (-2.5, 12.7), 1.5, 6.9, TIN, 0.8)
    strip((-2.1, 12.3), (-11.6, 12.3), 1.8, 6.55, TIN, 0.8)
    # a short wire soldered across each tab and passed through its pad's hole (reference/switch_side.jpg)
    for pad in ((-21.175, 5.260), (-8.175, 12.500)):
        m.box((pad[0], pad[1], (0.7 + Z(6.55)) / 2), (0.7, 0.7, 0.7 - Z(6.55)), TIN, ang, shine=0.5)
    # screws: M3 pan heads on the cover, M3 hex nuts (5.5 mm across flats) and the thread ends on the top face
    for hole in ((-11.578, -3.961), (11.578, 3.961)):
        m.prism(hole, 2.8, 16, Z(10.3 + 2.1), Z(10.3), NUT, shine=0.6)
        m.prism(hole, 3.175, 6, 0.0, 2.4, NUT, 20.0, shine=0.5)
        m.prism(hole, 1.5, 12, 2.4, 4.0, NUT, shine=0.5)
    m.write('SW_V_SimRoller_Bottom.wrl', 'V-size snap switch with simulated-roller lever on the bottom face (Omron V-154-1C25 class), RowKraft SW1')


def fuse_1812():
    m = Model()
    L, W, H, e = 4.5, 3.2, 1.0, 0.5
    m.box((0, 0, H / 2), (L - 2 * e, W, H), (0.20, 0.42, 0.25), shine=0.2)
    for sx in (-1, 1):
        m.box((sx * (L - e) / 2, 0, H / 2), (e, W, H), TIN, shine=0.6)
    m.write('Fuse_1812_4532Metric.wrl', '1812 PTC fuse, 4.5 x 3.2 x 1.0 mm (generated, typical height)')


def holder_1049():
    """Keystone 1049 in its footprint's frame: long axis x, cells at y = -9.55 and 9.55, + ends (pads 1 and 3) at +x."""
    m = Model()
    L, W, r, zc = 77.1, 39.8, 9.2, 18.0 - 9.2
    m.box((0, 0, 0.75), (L, W, 1.5), BLACK, shine=0.1)
    for sx in (-1, 1):
        m.box((sx * (L / 2 - 1.5), 0, 7.0), (3.0, W, 14.0), BLACK, shine=0.1)                  # end walls
        for sy in (-1, 1):
            m.box((sx * 26.0, sy * (W / 2 - 0.6), 5.5), (20.0, 1.2, 11.0), BLACK, shine=0.1)   # side walls
            m.box((sx * 34.9, sy * 9.55, 8.0), (0.6, 6.0, 8.0), TIN, shine=0.6)                # contact
            m.box((sx * 35.8, sy * 9.55, -1.0), (0.3, 1.0, 5.2), TIN, shine=0.6)               # contact pin
    m.box((0, 0, 3.0), (L - 6, 1.0, 3.0), BLACK, shine=0.1)                                    # rib between the cells
    for x, y in ((27.6, -17.5), (-27.6, 17.5)):
        m.prism((x, y), 1.7, 16, -3.3, 0.0, BLACK)
    m.prism((35.8, 17.5), 0.79, 12, -1.57, 0.0, BLACK)
    n = 24                                                                                     # cells, lying along x
    for y in (-9.55, 9.55):
        for x0, x1, rad, colour in ((-32.5, 30.5, r, CELL), (30.5, 32.0, r - 1.2, WHITE), (32.0, 33.5, 3.0, TIN)):
            pts = [(x, y + rad * math.cos(2 * math.pi * k / n), zc + rad * math.sin(2 * math.pi * k / n))
                   for x in (x0, x1) for k in range(n)]
            faces = [list(range(n - 1, -1, -1)), list(range(n, 2 * n))]
            faces += [[k, (k + 1) % n, (k + 1) % n + n, k + n] for k in range(n)]
            m.shapes.append((pts, ''.join(','.join(map(str, f[::-1])) + ',-1,' for f in faces).rstrip(','), colour, 0.4))
    m.write('BatteryHolder_Keystone_1049_2x18650.wrl',
            'Keystone 1049 holder with two 18650 cells (generated from the catalog drawing)')


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        rec.work['models'] = 4
        usb_b()
        v_switch()
        fuse_1812()
        holder_1049()
