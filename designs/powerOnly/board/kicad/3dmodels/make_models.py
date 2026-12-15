"""Write simple VRML models (boxes and prisms) for the parts of the powerOnly board that KiCad 10's 3D library
has no model for: the sealed toggle switch (SW1), the PTC fuses (F1, F2) and the two-cell holder (BT1).
Copied from designs/updatedSimple/bowstern_smt, with the LEDs and the pin headers taken out and the holder added.

These are drawn from the parts'
published dimensions and the board's own footprints, in each footprint's coordinates (x right, y down,
z up from the board's top face; KiCad reads VRML in units of 0.1 inch):

  SW_Toggle_E-Switch_200AWMSP_M7.wrl
                                 E-Switch 200AWMSP1T1A1M7QE sealed toggle: body 8.9 x 5.1 x 8.1 mm, bushing 4.1 mm,
                                 lever 10.2 mm, drawn in its "on" position (12.5 degrees away from the board), from
                                 pages 133 and 134 of the 200A datasheet. Generated, not a maker model.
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

VERSION = "0.6.0"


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
RED = (0.50, 0.10, 0.10)
STEEL, BLACK, TIN = (0.75, 0.76, 0.78), (0.08, 0.08, 0.09), (0.82, 0.82, 0.80)

CELL, WHITE = (0.16, 0.45, 0.62), (0.93, 0.93, 0.90)


def toggle_200a():
    """E-Switch 200A, M7 terminals: lever along -x, drawn away from the board (on). Pad 1 at the origin."""
    m = Model()
    zc, zb = 0.51 + 8.13 / 2, 0.51                    # lever axis and body underside above the board
    m.box((-4.825, 0, zc), (8.89, 5.08, 8.13), RED, shine=0.15)
    m.box((-8.9, 0, zc + 0.1), (0.75, 5.84, 8.4), TIN, shine=0.6)                               # switch support
    m.box((-5.08, 0, -0.9), (0.38, 0.76, 4.0), TIN, shine=0.6)
    for y in (-2.73, 2.73):
        m.box((-6.9, y, zb + 0.4), (4.0, 0.38, 0.8), TIN, shine=0.6)

    def rod(x0, z0, x1, z1, r0, r1, colour, n=16, shine=0.4):
        """Round rod or cone in the plane y = 0 from (x0, z0) to (x1, z1)."""
        length = math.hypot(x1 - x0, z1 - z0)
        nx, nz = -(z1 - z0) / length, (x1 - x0) / length
        pts = [(x + r * nx * math.cos(a), r * math.sin(a), z + r * nz * math.cos(a))
               for x, z, r in ((x0, z0, r0), (x1, z1, r1)) for a in (2 * math.pi * k / n for k in range(n))]
        faces = [list(range(n)), list(range(2 * n - 1, n - 1, -1))] + [[k, k + n, (k + 1) % n + n, (k + 1) % n] for k in range(n)]
        for flip in (1, -1):                          # both windings, so it shows from every side
            m.shapes.append((pts, ''.join(','.join(map(str, f[::flip])) + ',-1,' for f in faces).rstrip(','), colour, shine))

    rod(-9.27, zc, -13.37, zc, 2.4, 2.4, RED, shine=0.15)
    c, s = math.cos(math.radians(12.5)), math.sin(math.radians(12.5))
    rod(-12.6, zc, -13.37 - 9.0 * c, zc + 9.8 * s, 0.9, 1.27, STEEL, shine=0.8)
    rod(-13.37 - 9.0 * c, zc + 9.8 * s, -13.37 - 10.16 * c, zc + 10.96 * s, 1.27, 0.6, STEEL, shine=0.8)
    for x, row in ((0.0, -2.54), (2.54, 0.0), (5.08, 2.54)):                                     # leads, cut 1.5 mm below the board
        z = zc + row
        if x:
            m.box(((x - 0.38) / 2, 0, z), (x + 0.38, 0.76, 0.51), TIN, shine=0.6)
        m.box((x, 0, (z + 0.25 - BOARD - 1.5) / 2), (0.51, 0.76, z + 0.25 + BOARD + 1.5), TIN, shine=0.6)
    m.write('SW_Toggle_E-Switch_200AWMSP_M7.wrl', 'E-Switch 200AWMSP1T1A1M7QE sealed toggle (generated from the datasheet), SW1')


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
        rec.work['models'] = 3
        toggle_200a()
        fuse_1812()
        holder_1049()
