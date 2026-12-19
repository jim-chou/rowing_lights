"""Render one design's light: in its enclosure, and on a racing eight at night.

Usage:  .venv/Scripts/python.exe -I common/render/run.py DESIGN [--force] [--jobs N] [--engine ENGINE]

Needs numpy and Pillow; with numba (.venv has it) the two slow loops are compiled (render_kernel.py),
which is several times faster. KiCad's bundled Python has no numba and uses the numpy loops instead. The
images are the same. report/section.py picks the Python when it calls this for a report.

Reads the design's light from light.py (board.json "optics" block, the KiCad layout, design.json).
Writes to designs/<DESIGN>/report/build/renders/:
  tube_maps.npz             wall illuminance maps (tube.py)
  enclosure_<mode>_<view>.png   the light in its tube, nav and stern mode, four views
  eight_<view>_<distance>m.png  two lights on a racing eight, four views, 10, 50 and 100 m
  enclosure.md, eight.md    the section text, images and tables, included by the design's section.md
  manifest.json             the inputs' hash, run times and the figures in the section text
The renders are skipped when their inputs (the light from light.py and the rendering code in light.py,
tube.py, eight.py and render_kernel.py) are unchanged since the last run, or when any worktree of this repository has
rendered the same inputs before: finished renders are kept in the main checkout's
report/build/render_cache/ (render_cache.py; the 40 used last are kept). --force renders anyway and
refreshes the entry there. Names and notes (title, label, flux notes, sources) are not inputs. The
section text and the manifest's "light" are rewritten on every run, so editing a note or run.py's wording
needs no re-render.

The racing-eight images are made in --jobs processes; the result is the same for any number of them. The performance log's cpu_s and peak_rss_mb are the main process's only.

Examples (with .venv's Python, or KiCad's):
  python.exe -I common/render/run.py d18650
  python.exe -I common/render/run.py d18650 --force --jobs 4 --engine numpy
"""
import argparse
import os
import sys

VERSION = "0.2.0"
DEFAULT_JOBS = max(1, min(12, (os.cpu_count() or 2) - 2))   # 12: one process per racing-eight image


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _jobs(text):
    n = int(text)
    if not 1 <= n <= 60:            # Windows waits on at most about 60 worker processes
        raise argparse.ArgumentTypeError("must be 1 to 60")
    return n


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("design", metavar="DESIGN", help="design name under designs/")
    ap.add_argument("--board", default="combined", help="board folder under designs/DESIGN/")
    ap.add_argument("--force", action="store_true", help="redo renders even if inputs are unchanged")
    ap.add_argument("--jobs", type=_jobs, default=DEFAULT_JOBS, metavar="N",
                    help="worker processes; 1 renders in this process")
    ap.add_argument("--engine", choices=("auto", "numba", "numpy"), default="auto",
                    help="compiled or numpy loops; auto is numba where it is installed")
    ap.add_argument("--cache", metavar="DIR", help="shared render cache; None is the main checkout's "
                    "report/build/render_cache")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import hashlib
import io
import json
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import light  # noqa: E402
import render_cache  # noqa: E402

# Parts of the light that only the text uses; tube.py and eight.py never read them. Anything not listed
# counts as an input, so a new field is safe by default.
TEXT_ONLY = {"design", "board", "title", "label", "led_source", "flux_notes"}
TEXT_ONLY_IN = {"tube": {"source"}, "wall": {"note"}, "battery": {"note"}}
RENDERS = 2     # raise when run.py's render() changes what it makes (files, figures)


def render_inputs(spec):
    """The light without its text-only parts: all that the images and figures depend on."""
    s = {k: v for k, v in spec.items() if k not in TEXT_ONLY}
    for k, drop in TEXT_ONLY_IN.items():
        s[k] = {a: b for a, b in s[k].items() if a not in drop}
    return s


def inputs_hash(spec):
    h = hashlib.sha1(json.dumps([RENDERS, render_inputs(spec)], sort_keys=True).encode())
    for f in ("light.py", "tube.py", "eight.py", "render_kernel.py"):   # the rendering code; run.py only writes the text
        h.update((HERE / f).read_bytes().replace(b"\r\n", b"\n"))     # git may check out either line end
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


def render(spec, jobs, engine, phase):
    """Make every image and figure. Returns (files as {name: bytes}, record: figures and run times)."""
    import numpy as np
    import tube
    import eight
    design = spec["design"]
    inputs = render_inputs(spec)        # so that a render cannot depend on what the hash leaves out
    times, files = {}, {}

    def add(name, save):
        buf = io.BytesIO()
        save(buf)
        files[name] = buf.getvalue()

    pool = None
    try:
        phase("compile")
        t0 = time.time()
        K = tube.kernel(engine)
        if K:
            K.compile_all()
            times["compile"] = round(time.time() - t0, 1)
            print(f"{design}: compiled loops ready in {times['compile']} s", flush=True)
        phase("wall_maps")
        t0 = time.time()
        M = tube.maps(inputs, engine)
        times["wall maps"] = round(time.time() - t0, 1)
        print(f"{design}: wall maps {times['wall maps']} s", flush=True)
        phase("enclosure_views")
        t0 = time.time()
        for mode in ("nav", "stern"):
            for name, cam, tgt, fov, _ in tube.VIEWS:
                im = tube.view(inputs, M, mode, cam, tgt, fov)
                add(f"enclosure_{mode}_{name}.png", lambda f: im.save(f, "PNG"))
        times["enclosure views"] = round(time.time() - t0, 1)
        print(f"{design}: enclosure views {times['enclosure views']} s", flush=True)
        figs = {"intensity_cd": {c: [round(tube.intensity(inputs, M, c, a), 3) for a in (0, 90, -90, 180)]
                                 for c in ("red", "green", "white")}, "eye_cd": {}}
        phase("racing_eight")
        t0 = time.time()
        if jobs > 1:
            pool = ProcessPoolExecutor(jobs, initializer=eight.start_worker,
                                       initargs=(engine, max(1, (os.cpu_count() or 1) // jobs)))
        pmap = pool.map if pool else map
        todo = [(i, d) for i in range(len(eight.VIEWS)) for d in eight.DISTANCES]
        for (i, d), (im, cd) in zip(todo, pmap(eight.panel_job, [(inputs, M, i, d, engine) for i, d in todo])):
            key, name = eight.VIEWS[i][:2]
            add(f"eight_{key}_{d}m.png", lambda f: im.save(f, "PNG"))
            if d == eight.DISTANCES[-1]:
                figs["eye_cd"][key] = {k: round(v, 3) for k, v in cd.items()}
            print(f"{design}: eight, {name}, {d} m", flush=True)
        times["racing eight"] = round(time.time() - t0, 1)
        print(f"{design}: racing eight {times['racing eight']} s", flush=True)
    finally:
        if pool:
            pool.shutdown(cancel_futures=True)
    add("tube_maps.npz", lambda f: np.savez_compressed(f, **{k: v for k, v in M.items() if isinstance(v, np.ndarray)}))
    return files, {"rendered": time.strftime("%Y-%m-%d %H:%M"), "seconds": times, "figures": figs,
                   "engine": "numba" if K else "numpy"}


def write_text(spec, out, key, names, record):
    """The section text and the manifest, from the current light and the renders' record."""
    rel, figs = "build/renders", record["figures"]
    (out / "enclosure.md").write_text(enclosure_md(spec, rel, figs), encoding="utf-8")
    (out / "eight.md").write_text(eight_md(spec, rel, figs), encoding="utf-8")
    names = [n for n in names if n not in ("enclosure.md", "eight.md", "tube_maps.npz")]
    man = {"design": spec["design"], "inputs": key, "rendered": record["rendered"], "seconds": record["seconds"],
           "total_seconds": round(sum(record["seconds"].values()), 1), "figures": figs,
           "files": names + ["enclosure.md", "eight.md", "tube_maps.npz"],
           "light": {k: spec[k] for k in ("led_source", "flux_lm", "flux_notes", "tube", "wall")}}
    (out / "manifest.json").write_text(json.dumps(man, indent=1, ensure_ascii=False), encoding="utf-8")
    return man


def read_manifest(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def main(design=None, force=False, rec=None, board="combined", jobs=DEFAULT_JOBS, cache=None,
         engine="auto"):
    global VIEWS, E
    if design is None:
        args = _parse_args()
        design, force, board = args.design, args.force, args.board
        jobs, cache, engine = args.jobs, args.cache, args.engine
    phase = rec.phase if rec is not None else lambda name: None
    work = rec.work if rec is not None else {}
    work.update(design=design, board=board, force=force, jobs=jobs)
    phase("load")
    # One BLAS thread per process, set before numpy loads: the workers inherit it, and the sums then
    # round the same way whatever the number of workers.
    for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"
    import tube
    import eight
    VIEWS, E = tube.VIEWS, eight
    spec = light.load(design, board=board)
    out = light.DESIGNS / design / "report" / "build" / "renders"
    out.mkdir(parents=True, exist_ok=True)
    key = inputs_hash(spec)
    folder = Path(cache) if cache else render_cache.default_folder()
    old = read_manifest(out / "manifest.json")
    if not force and old.get("inputs") == key and all((out / f).exists() for f in old["files"]):
        work["cached"] = "build"
        phase("write")
        render_cache.touch(folder, key)
        write_text(spec, out, key, old["files"], old)
        print(f"{design}: renders up to date (inputs unchanged since {old['rendered']}); --force to redo")
        return
    found = None if force else render_cache.load(folder, key)
    work["cached"] = "shared" if found else False
    if not found:
        found = render(spec, jobs, engine, phase)
        work["engine"] = found[1]["engine"]
    phase("write")
    files, record = found
    if not work["cached"]:
        render_cache.store(folder, key, files, record)
    (out / "manifest.json").unlink(missing_ok=True)     # an interrupted copy must not look complete
    for name, data in files.items():
        (out / name).write_bytes(data)
    man = write_text(spec, out, key, list(files), record)
    work["files"] = len(man["files"])
    if work["cached"]:
        print(f"{design}: renders of {record['rendered']} restored from the shared cache; --force to redo")
    else:
        print(f"{design}: renders done in {man['total_seconds']} s with {jobs} process{'es' if jobs > 1 else ''} "
              f"({record['engine']})")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.design, _ARGS.force, rec, _ARGS.board, _ARGS.jobs, _ARGS.cache, _ARGS.engine)
