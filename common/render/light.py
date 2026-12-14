"""One design's light as the renders see it: board, LEDs, fluxes, battery and tube.

Everything comes from the design's files:
  designs/<design>/<board>/board.json "optics" block  board size, LED positions (board x, y in mm),
                                                       luminous flux per colour, battery shape
  designs/<design>/design.json "constraints.enclosure" tube inner radius and length, if given
                                                       (otherwise the optics model's 28.15 mm and 115 mm)
If the optics block has "refs" (reference designators per colour) and the board has a KiCad layout,
the LED positions are read from the .kicad_pcb instead (read only), so the renders follow the layout.

Render coordinates (mm): X forward (toward the LED edge), Y to port, Z up the tube.
Board plane Y = 0: board y -> Z = half_length - y, and board x -> X = x - centre_x when the optics block's
"bow_edge" is "x_max" (USB-C end up, green F.Cu face to starboard), centre_x - x when it is "x_min"
(the default; the preliminary board, whose real faces are mirrored: DA-27).
Red is on the port face (B.Cu, +Y), green on the starboard face (F.Cu, -Y), white on both faces.
The battery sits on the green face.

Usage:  python common/render/light.py DESIGN    print the design's light as JSON; writes nothing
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
    ap.add_argument("design", metavar="DESIGN", help="design name under designs/")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DESIGNS = ROOT / "designs"
BOARD_T = 1.6                      # board thickness, mm; LEDs emit from the face at +-0.8

# The tube wall used by every render: 50% transmitted, 45% reflected, fully diffusing.
# This is the "T50 R45" wall of common/optics/sidelight_cylinder_model.py (the "50% fully
# diffusing wall" of the preliminary design's "Runtime and visibility"). The real tube has not been measured.
WALL = {"transmit": 0.50, "reflect": 0.45, "thickness_mm": 1.5,
        "note": "T50 R45 fully diffusing wall of common/optics/sidelight_cylinder_model.py; not measured"}

COLOURS = {   # display colour only (linear RGB, relative); brightness comes from the flux
    "red": [1.0, 0.08, 0.03],     # about 625 nm
    "green": [0.05, 1.0, 0.62],   # about 505 nm
    "white": [1.0, 0.88, 0.74],   # about 4000 K; see WHITE_TINTS
}
# White tint by colour temperature, chosen by the optics block's "white_cct_K" (default 4000).
# 3000 K is the 4000 K tint times the ratio of the two black-body colours in linear sRGB.
WHITE_TINTS = {4000: [1.0, 0.88, 0.74], 3000: [1.0, 0.65, 0.30]}


def pcb_positions(pcb, refs):
    """Board x, y (mm) of each reference designator, read from a .kicad_pcb file.

    Measured from the drill/place origin (aux_axis_origin), the same frame as cpl.csv and the gerbers,
    so moving the board on its sheet does not move the LEDs here."""
    text = pcb.read_text(encoding="utf-8")
    o = re.search(r'\(aux_axis_origin ([-\d.]+) ([-\d.]+)\)', text)
    ox, oy = (float(o.group(1)), float(o.group(2))) if o else (0.0, 0.0)
    pos = {}
    for m in re.finditer(r'\(footprint "[^"]+"(.*?)\(at ([-\d.]+) ([-\d.]+)(?: [-\d.]+)?\)', text, re.S):
        tail = text[m.end():m.end() + 4000]
        r = re.search(r'\(property "Reference" "([^"]+)"', tail)
        if r and r.group(1) in refs:
            pos[r.group(1)] = (round(float(m.group(2)) - ox, 4), round(float(m.group(3)) - oy, 4))
    missing = [r for r in refs if r not in pos]
    if missing:
        raise SystemExit(f"{pcb}: no footprint {', '.join(missing)}")
    return [pos[r] for r in refs]


def load(design, board="combined"):
    folder = DESIGNS / design
    d = json.loads((folder / "design.json").read_text(encoding="utf-8"))
    bj = json.loads((folder / board / "board.json").read_text(encoding="utf-8"))
    o = bj.get("optics")
    if not o:
        raise SystemExit(f"designs/{design}/{board}/board.json has no \"optics\" block; the renders need one")
    xc, hl = o["centre_x"], o["half_length"]
    oy = o.get("origin_y", 0.0)
    sx = {"x_max": 1.0, "x_min": -1.0}[o.get("bow_edge", "x_min")]
    fwd = lambda x: sx * (x - xc)
    zpos = lambda y: hl - (y - oy)
    leds = {k: [tuple(p) for p in o["leds"][k]] for k in ("red", "green", "white")}
    source = "board.json optics.leds"
    if o.get("refs") and bj.get("kicad"):
        pcb = (folder / board / bj["kicad"]).with_suffix(".kicad_pcb")
        if pcb.exists():
            front = {k: pcb_positions(pcb, o["refs"][k]) for k in ("red", "green")}
            front["white"] = pcb_positions(pcb, o["refs"]["white_starboard"])
            back = pcb_positions(pcb, o["refs"]["white_port"])
            if len(back) != len(front["white"]) or any(
                abs(bx - fx) > 0.05 or abs(by - fy) > 0.05
                for (bx, by), (fx, fy) in zip(sorted(back), sorted(front["white"]))
            ):
                raise SystemExit(f"{pcb}: the port and starboard white LEDs are not back to back")
            leds = front
            source = f"{pcb.relative_to(ROOT).as_posix()} ({', '.join(o['refs']['red'][:1])} etc.)"
    f = o["flux_lm"]
    flux = {"red": f["red"], "green": f["green"], "white": f["white_per_face"]}
    enc = d.get("constraints", {}).get("enclosure", {})
    spec = {
        "design": design, "board": board, "title": d.get("title", design), "label": d.get("label", design),
        "centre_x": xc, "half_width": o["half_width"], "half_length": hl,
        "tube": {"radius": enc.get("inner_radius_mm", 28.15), "length": enc.get("inner_length_mm", 115.0),
                 "source": "design.json constraints.enclosure" if enc else "optics model defaults"},
        "wall": WALL,
        "led_source": source,
        "leds": [],
        "flux_lm": flux,
        "flux_notes": {k: f.get(f"{k}_note", "") for k in ("red", "green", "white")},
        "white_cct_K": o.get("white_cct_K", 4000),
    }
    if spec["white_cct_K"] not in WHITE_TINTS:
        raise SystemExit(f"optics.white_cct_K {spec['white_cct_K']}: no tint in common/render/light.py WHITE_TINTS")
    spec["colours"] = dict(COLOURS, white=WHITE_TINTS[spec["white_cct_K"]])
    # LEDs as (X, Z, face side, colour, flux per LED); flux is split evenly over each colour's LEDs
    for colour, side in (("red", +1), ("green", -1)):
        n = len(leds[colour])
        spec["leds"] += [dict(X=fwd(x), Z=zpos(y), side=side, colour=colour, mode="nav", flux=flux[colour] / n)
                         for x, y in leds[colour]]
    n = len(leds["white"])
    for side in (+1, -1):
        spec["leds"] += [dict(X=fwd(x), Z=zpos(y), side=side, colour="white", mode="stern", flux=flux["white"] / n)
                         for x, y in leds["white"]]
    if "battery_cylinder" in o:
        b = o["battery_cylinder"]
        spec["battery"] = {"shape": "cylinder", "X": fwd(b["x"]), "Y": -(BOARD_T / 2 + b["axis_height"]),
                           "r": b["radius"], "Z": [zpos(b["y"][1]), zpos(b["y"][0])], "note": b.get("note", "")}
    else:
        b = o["battery_block"]
        spec["battery"] = {"shape": "box", "lo": [min(map(fwd, b["x"])), -(BOARD_T / 2 + b["thickness"]), zpos(b["y"][1])],
                           "hi": [max(map(fwd, b["x"])), -BOARD_T / 2, zpos(b["y"][0])], "note": b.get("note", "")}
    return spec


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["design"] = _ARGS.design
        print(json.dumps(load(_ARGS.design), indent=1))
