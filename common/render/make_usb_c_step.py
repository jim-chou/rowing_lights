"""Write the generic USB-C socket 3D model used by the boards, as a STEP file.

    .venv-cad/Scripts/python.exe common/render/make_usb_c_step.py      into every design that has the model

Needs build123d (requirements-cad.txt). Drawn from scratch to look like a sealed horizontal USB-C
socket, not a copy of a manufacturer's model: the steel shell around the opening, a steel cover over
the body with its four solder tabs, black end pieces, the tongue with contacts, six solder legs and
two locating pegs. Pad, slot and hole positions come from this repo's own footprint
(USB_C_Receptacle_SHOUHAN_TYPE-C-6PFS-4J-H7.5-IPX8), and the opening from the USB Type-C receptacle's
standard size. The body's size is approximate: do not use the model to check clearances. The file
keeps the footprint's name so that the boards find it.

Model axes: x across the socket, y toward the solder legs, z up from the board. The footprint places
it turned 180 degrees and moved 4.045 mm, so footprint (fx, fy) is model (-fx, fy + 4.045).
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
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

from datetime import datetime
from pathlib import Path

from build123d import (Axis, Box, Color, Compound, Cylinder, Plane, Pos, RectangleRounded, SlotOverall, chamfer,
                       export_step, extrude, fillet)

ROOT = Path(__file__).resolve().parents[2]
NAME = "USB_C_Receptacle_SHOUHAN_TYPE-C-6PFS-4J-H7.5-IPX8.step"
DY = 4.045          # footprint y to model y
ZC = 2.45           # height of the opening's centre above the board

BLACK, STEEL, GOLD = Color(0.05, 0.05, 0.055), Color(0.62, 0.63, 0.65), Color(0.80, 0.60, 0.20)


def along(sketch, fy0, fy1, z=ZC):
    """Extrude an (x, z) profile along the socket, from footprint y fy0 to fy1."""
    plane = Plane(origin=(0, fy0 + DY, z), x_dir=(-1, 0, 0), z_dir=(0, 1, 0))
    return extrude(plane * sketch, fy1 - fy0)


def block(x0, x1, fy0, fy1, z0, z1):
    return Pos((x0 + x1) / 2, (fy0 + fy1) / 2 + DY, (z0 + z1) / 2) * Box(x1 - x0, fy1 - fy0, z1 - z0)


def socket():
    parts = []

    def add(label, shape, color):
        shape.label, shape.color = label, color
        parts.append(shape)

    # Steel shell: the opening, with a rounded lip, standing out of the front end piece
    shell = along(SlotOverall(8.94, 3.26), -7.795, -1.6)
    lip = shell.faces().sort_by(Axis.Y)[0].edges()
    shell = fillet(lip, 0.14) - along(SlotOverall(8.34, 2.66), -7.795, -1.6)
    add("shell", shell, STEEL)

    # Black end pieces, front one around the shell
    front = along(RectangleRounded(10.2, 4.8, 1.5), -6.75, -5.75)
    front = chamfer(front.faces().sort_by(Axis.Y)[0].edges(), 0.15) - along(SlotOverall(8.94, 3.26), -6.75, -5.75)
    add("front end", front, BLACK)
    rear = along(RectangleRounded(10.2, 4.8, 1.5), -1.25, -0.6)
    add("rear end", chamfer(rear.faces().sort_by(Axis.Y)[-1].edges(), 0.15), BLACK)

    # Steel cover between them: a bent sheet over the top and sides, ending in the solder tabs
    outer, inner = RectangleRounded(10.1, 4.7, 1.4), RectangleRounded(9.5, 4.1, 1.1)
    cover = along(outer, -5.75, -1.25) - along(inner, -5.75, -1.25) - block(-6, 6, -5.75, -1.25, -1, 1.5)
    for x in (-2.4, 2.4):                                     # latch windows in the top
        cover -= block(x - 0.6, x + 0.6, -4.3, -2.9, 4, 6)
    for sx in (-1, 1):
        x = sorted((sx * 4.75, sx * 5.05))
        for fy in (-4.955, -1.955):
            cover += block(*x, fy - 0.5, fy + 0.5, -1.3, 1.55)
    add("cover", cover, STEEL)
    core = along(RectangleRounded(9.5, 4.1, 1.1), -5.75, -1.25) - along(SlotOverall(8.94, 3.26), -5.75, -1.6)
    add("core", core, BLACK)

    # Tongue with contacts on both faces (0.5 mm pitch)
    tongue = along(RectangleRounded(6.69, 0.7, 0.15), -7.2, -1.6)
    add("tongue", chamfer(tongue.faces().sort_by(Axis.Y)[0].edges(), 0.12), BLACK)
    for i in range(12):
        x = -2.75 + 0.5 * i
        for z0, z1 in ((ZC + 0.34, ZC + 0.38), (ZC - 0.38, ZC - 0.34)):
            add("contact", block(x - 0.125, x + 0.125, -6.9, -3.5, z0, z1), GOLD)

    for x in (-3.0, -1.8, -0.6, 0.6, 1.8, 3.0):
        add("leg", block(x - 0.25, x + 0.25, -0.6, 0.35, 0.02, 0.22), STEEL)
    for x in (-3.25, 3.25):
        add("peg", Pos(x, -2.495 + DY, -0.4) * Cylinder(0.42, 1.0), BLACK)
    return Compound(label="Generic USB-C socket", children=parts)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.phase("build")
        model = socket()
        rec.phase("export")
        targets = sorted(ROOT.glob(f"designs/*/combined/kicad/3dmodels/{NAME}"))
        rec.work["outputs"] = len(targets)
        for old in targets:
            export_step(model, old, timestamp=datetime(2026, 12, 9))
            print("wrote", old.relative_to(ROOT), f"({old.stat().st_size / 1024:.0f} KB)")
