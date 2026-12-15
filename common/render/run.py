"""Render one design's light: in its enclosure, and on a racing eight at night.

Usage:  "C:/Program Files/KiCad/10.0/bin/python.exe" common/render/run.py DESIGN [--force]

Needs numpy and Pillow, which KiCad's bundled Python has (the report scripts themselves need no
packages; designs/<design>/report/build_section.py calls this with KiCad's Python, or with the
Python in the KICAD_PYTHON environment variable).

Reads the design's light from light.py (board.json "optics" block, the KiCad layout, design.json).
Writes to designs/<DESIGN>/report/build/renders/:
  tube_maps.npz             wall illuminance maps (tube.py)
  enclosure_<mode>_<view>.png   the light in its tube, nav and stern mode, four views
  eight_<view>_<distance>m.png  two lights on a racing eight, four views, 10, 50 and 100 m
  enclosure.md, eight.md    the section text, images and tables, included by the design's section.md
  manifest.json             the inputs' hash, run times and the figures in the section text
The renders are skipped when their inputs (the light from light.py and the rendering code in light.py,
tube.py and eight.py) are unchanged since the last run, unless --force is given; the section text is
still rewritten from manifest.json, so editing run.py's wording needs no re-render.
"""
import argparse
import os
import sys

VERSION = "0.1.2"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("design", metavar="DESIGN", help="design name under designs/")
    ap.add_argument("--board", default="combined", help="board folder under designs/DESIGN/")
    ap.add_argument("--force", action="store_true", help="redo renders even if inputs are unchanged")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import hashlib
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import light  # noqa: E402


def inputs_hash(spec):
    h = hashlib.sha1(json.dumps(spec, sort_keys=True).encode())
    for f in ("light.py", "tube.py", "eight.py"):   # the rendering code; run.py only writes the text
        h.update((HERE / f).read_bytes())
    return h.hexdigest()


def fmt_cd(v):
    return f"{v:.1f}" if v >= 0.95 else f"{v:.2f}"


def enclosure_md(spec, rel, figs):
    s = spec
    fl = s["flux_lm"]
    t = s["tube"]
    nav = " ".join(f"![{v[4]}]({rel}/enclosure_nav_{v[0]}.png)" for v in VIEWS)
    stern = " ".join(f"![{v[4]}]({rel}/enclosure_stern_{v[0]}.png)" for v in VIEWS)
    caps = "; ".join(v[4] for v in VIEWS)
    i = figs["intensity_cd"]
    return f"""The {s['board']} board in its white translucent tube at night, rendered by common/render from this design's own data: the LED positions from {s['led_source']}, the battery from board.json, and the luminous flux per colour from board.json (red {fl['red']:.0f} lm, green {fl['green']:.0f} lm, white {fl['white']:.0f} lm per face, shown at {s.get('white_cct_K', 4000)} K). The tube is {2 * t['radius']:.0f} mm across inside and {t['length']:.0f} mm long ({t['source']}), with opaque end caps. Its wall is taken as passing 50% and reflecting 45%, fully diffusing: the "T50 R45" wall of the optics model, not a measurement.

The exposure is the same in every close-up of every design, so brightness compares between designs and between modes. It shows relative brightness only, not what the eye sees.

**Nav mode, red and green on.** Left to right: {caps}. Seen from ahead, the red port side is on the right, as it is when facing a boat bow-on.

{nav}

**Stern mode, white on.** The same views and exposure. In use the stern light's LED edge faces aft.

{stern}

The render model's own intensities, as a check on the images. Directions are relative to the board: the LED edge points dead ahead in nav mode and dead astern in stern mode.

| Render model, T50 R45 wall | LED edge | Port beam | Starboard beam | Rear edge |
| --- | --- | --- | --- | --- |
| Red (port) | {fmt_cd(i['red'][0])} cd | {fmt_cd(i['red'][1])} cd | {fmt_cd(i['red'][2])} cd | {fmt_cd(i['red'][3])} cd |
| Green (starboard) | {fmt_cd(i['green'][0])} cd | {fmt_cd(i['green'][1])} cd | {fmt_cd(i['green'][2])} cd | {fmt_cd(i['green'][3])} cd |
| White (both faces) | {fmt_cd(i['white'][0])} cd | {fmt_cd(i['white'][1])} cd | {fmt_cd(i['white'][2])} cd | {fmt_cd(i['white'][3])} cd |

These come from a simpler model than the design's intensity figures: one reflection inside the tube, the board and the far wall left out of the light that leaves, LEDs as points. Use them only to read the images; the design's own figures (from common/optics/sidelight_cylinder_model.py or the design notes) are in its visibility section.
"""


def eight_md(spec, rel, figs):
    rows = []
    for key, name, _, ref in E.VIEWS:
        imgs = " ".join(f"![{name}, {d} m]({rel}/eight_{key}_{d}m.png)" for d in E.DISTANCES)
        cd = figs["eye_cd"][key]
        rows.append(f"**{name}**, 10, 50 and 100 m from {ref}. Toward the eye at 100 m: "
                    f"nav light {fmt_cd(cd['nav'])} cd, stern light {fmt_cd(cd['stern'])} cd (render model).\n\n{imgs}")
    body = "\n\n".join(rows)
    return f"""Two of these lights on a stern-coxed racing eight at night: a generic hull proportioned like a Vespoli 8+ (17.4 m long, 0.6 m wide), eight rowers in dark kit with oars squared and a cox in the stern. The nav light stands on the bow deck 0.4 m from the bow, LED edge forward; the stern light stands 2 m from the stern behind the cox, LED edge aft. Both are the tube renders of the previous section, lighting the hull, crew and oars. The water reflects 20% with ripples. The eye is 1.5 m above the water at the stated distance, with a 100° field of view, so the boat gets smaller with distance as it would to the eye.

Brightness is the scene's luminance after a simple eye blur (1 arcmin plus glare), on the same logarithmic scale in every panel and for every design. Dimmer lights look dimmer, but the images are not calibrated to what a person sees at night.

{body}

COLREG Annex I asks for 0.9 cd (1 nm) or 4.3 cd (2 nm) at the arc edge; an intensity toward the eye of a few candela is that range in clear weather. The render model's intensities are only a check on the images; see the visibility section for the design figures.
"""


VIEWS = None
E = None


def main(design=None, force=False, rec=None, board="combined"):
    global VIEWS, E
    if design is None:
        args = _parse_args()
        design, force, board = args.design, args.force, args.board
    if rec is not None:
        rec.work["design"] = design
        rec.work["board"] = board
        rec.work["force"] = force
        rec.phase("load")
    spec = light.load(design, board=board)
    out = light.DESIGNS / design / "report" / "build" / "renders"
    out.mkdir(parents=True, exist_ok=True)
    key = inputs_hash(spec)
    man_path = out / "manifest.json"
    old = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    files_ok = old and all((out / f).exists() for f in old.get("files", []))
    import tube
    import eight
    VIEWS, E = tube.VIEWS, eight
    rel = "build/renders"
    if not force and old.get("inputs") == key and files_ok:
        if rec is not None:
            rec.work["cached"] = True
            rec.phase("write")
        (out / "enclosure.md").write_text(enclosure_md(spec, rel, old["figures"]), encoding="utf-8")
        (out / "eight.md").write_text(eight_md(spec, rel, old["figures"]), encoding="utf-8")
        print(f"{design}: renders up to date (inputs unchanged since {old.get('rendered')}); --force to redo")
        return
    if rec is not None:
        rec.work["cached"] = False
        rec.phase("wall_maps")
    import numpy as np
    times, files = {}, []
    t0 = time.time()
    M = tube.maps(spec)
    np.savez_compressed(out / "tube_maps.npz", **{k: v for k, v in M.items() if isinstance(v, np.ndarray)})
    times["wall maps"] = round(time.time() - t0, 1)
    print(f"{design}: wall maps {times['wall maps']} s", flush=True)
    if rec is not None:
        rec.phase("enclosure_views")
    t0 = time.time()
    for mode in ("nav", "stern"):
        for name, cam, tgt, fov, _ in tube.VIEWS:
            f = f"enclosure_{mode}_{name}.png"
            tube.view(spec, M, mode, cam, tgt, fov).save(out / f)
            files.append(f)
    times["enclosure views"] = round(time.time() - t0, 1)
    print(f"{design}: enclosure views {times['enclosure views']} s", flush=True)
    figs = {"intensity_cd": {c: [round(tube.intensity(spec, M, c, a), 3) for a in (0, 90, -90, 180)]
                             for c in ("red", "green", "white")}}
    if rec is not None:
        rec.phase("racing_eight")
    t0 = time.time()
    scene = eight.Scene(spec, M)
    figs["eye_cd"] = {}
    for key_, name, eyef, _ in eight.VIEWS:
        for d in eight.DISTANCES:
            img, cd = eight.panel(scene, eyef, d)
            f = f"eight_{key_}_{d}m.png"
            img.save(out / f)
            files.append(f)
            if d == eight.DISTANCES[-1]:
                figs["eye_cd"][key_] = {k: round(v, 3) for k, v in cd.items()}
            print(f"{design}: eight, {name}, {d} m", flush=True)
    times["racing eight"] = round(time.time() - t0, 1)
    print(f"{design}: racing eight {times['racing eight']} s", flush=True)
    if rec is not None:
        rec.phase("write")
        rec.work["files"] = len(files) + 3
    (out / "enclosure.md").write_text(enclosure_md(spec, rel, figs), encoding="utf-8")
    (out / "eight.md").write_text(eight_md(spec, rel, figs), encoding="utf-8")
    files += ["enclosure.md", "eight.md", "tube_maps.npz"]
    man = {"design": design, "inputs": key, "rendered": time.strftime("%Y-%m-%d %H:%M"),
           "seconds": times, "total_seconds": round(sum(times.values()), 1), "figures": figs, "files": files,
           "light": {k: spec[k] for k in ("led_source", "flux_lm", "flux_notes", "tube", "wall")}}
    man_path.write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{design}: renders done in {man['total_seconds']} s")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.design, _ARGS.force, rec, _ARGS.board)
