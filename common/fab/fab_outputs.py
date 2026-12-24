"""Make a board's gerbers, drill files and renders, with the board's commit filled in.

    python common/fab/fab_outputs.py designs/updatedSimple/bow            # stamp, regenerate, write
    python common/fab/fab_outputs.py designs/updatedSimple/bow --check    # is the stamp up to date?

A board can print a link to the commit it was made from: board text such as
github.com/jim-chou/rowing_lights/commit/${BOARD_COMMIT}, with BOARD_COMMIT defined in Board Setup >
Text Variables (default "main", so a plot made without this script still links somewhere). The hash is not
kept in the board file: writing it there would change the board, and the hash would always be one commit
behind. This script supplies it when plotting, with kicad-cli's --define-var.
It also supplies BOARD_COMMIT_DATE, the commit's date (YYYY-MM-DD, committer date), for a board that prints
when it was made (d18650 under its commit QR code); define it in Board Setup too, or DRC reports it.

KiCad does not fill text variables inside a barcode (a QR code), so a QR code whose text holds
${BOARD_COMMIT} (for example https://github.com/jim-chou/rowing_lights/commit/${BOARD_COMMIT}) is filled in
on the temporary copy before plotting, with KiCad's own Python (pcbnew; set KICAD_PYTHON if it is not in the
default Windows folder). With --allow-dirty there is no hash, and such a code keeps the variable's name.

The board's commit is the last commit that changed one of its design files: the .kicad_pcb, the .kicad_sch,
and the bom.csv and cpl.csv files under fab/. So the order after a board, schematic or BOM change is:
commit that change, run this script, then commit what it wrote (the gerbers, the renders and
fab/jlcpcb/board_commit.txt). None of those are design files, so that second commit leaves the stamp
correct. If a design file has uncommitted changes the script refuses, unless --allow-dirty, which plots
with the board's default value instead of a hash (for a look only, never for an order).

What it writes, in <board folder>:
  fab/jlcpcb/<design>_<board>_gerbers.zip  (the name is made by gerbers_name.py)
                                 12 files with the names already in the zip, flat, made with the options in
                                 AGENTS.md (drill/place origin); left alone if nothing but dates changed.
                                 --new-names: take the names kicad-cli gives instead, for a zip with the old
                                 names (.gbl, .gtl, one .drl) or a board that has no zip yet
  fab/render_usb_face.png        top and bottom renders at the size of the existing pictures (default
  fab/render_battery_face.png    1120 x 2128), or the paths in board.json "renders": "top" and "bottom"
                                 (or "usb_face" and "battery_face", the names on the updatedSimple boards)
  the renders of each build      every entry of board.json "builds" that has "renders" and a "bom" gets its own
                                 pictures, showing only the parts that build fits: a part with Qty 0 in the
                                 build's bom.csv is drawn without its 3D model
                                 (a list with no Qty column, such as JLCPCB's own, is skipped). A part that is on the board but
                                 not in the list is drawn. If a build and the plain renders name the same file,
                                 the build's picture is the one made. When a fitted part's own 3D model file is
                                 missing on this machine, its hidden stand-in model (if it has one) is drawn
  fab/jlcpcb/board_commit.txt    the hash used
Works on a copy of the kicad folder in a temporary folder; never changes a KiCad file. Needs KiCad 10
(kicad-cli; set KICAD_CLI if it is not in the default Windows folder) and git.

Exit codes: 0 done (or --check: up to date), 1 --check: stale or missing, 2 refused or failed.
"""
import argparse
import os
import sys

VERSION = "0.7.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog="Examples:\n"
               "  .venv/Scripts/python.exe common/fab/fab_outputs.py designs/updatedSimple/bow\n"
               "  .venv/Scripts/python.exe common/fab/fab_outputs.py designs/updatedSimple/bow --check\n"
               f"\nVersion: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("board_dir", help="board folder holding kicad/ and fab/, e.g. designs/updatedSimple/bow")
    ap.add_argument("--check", action="store_true", help="only say whether fab/jlcpcb/board_commit.txt matches the board's commit")
    ap.add_argument("--allow-dirty", action="store_true",
                    help="plot even if a design file has uncommitted changes, with the board's default value (preview only)")
    ap.add_argument("--new-names", action="store_true", help="name the files in the zip as kicad-cli does now, not as in the existing zip")
    ap.add_argument("--no-render", action="store_true", help="skip the renders")
    ap.add_argument("--var", default="BOARD_COMMIT", help="name of the text variable to fill in")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import csv
import json
import re
import shutil
import struct
import subprocess
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerbers_name import gerbers_name  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
KICAD_CLI = os.environ.get("KICAD_CLI", r"C:/Program Files/KiCad/10.0/bin/kicad-cli.exe")
KICAD_PYTHON = os.environ.get("KICAD_PYTHON", r"C:/Program Files/KiCad/10.0/bin/python.exe")
KICAD_MODELS = os.environ.get("KICAD10_3DMODEL_DIR") or str(Path(KICAD_CLI).parents[1] / "share" / "kicad" / "3dmodels")
# Run by KiCad's Python on the temporary copy: put the hash into every barcode whose text names the variable.
FILL_BARCODES = """
import sys, pcbnew
path, name, value = sys.argv[1:4]
board = pcbnew.LoadBoard(path)
keep, n = [], 0
for d in board.GetDrawings():
    keep.append(d)
    if d.GetClass() == "BARCODE" and "${" + name + "}" in d.GetText():
        d.SetText(d.GetText().replace("${" + name + "}", value))
        d.AssembleBarcode()
        print(d.GetText())
        n += 1
if n:
    pcbnew.SaveBoard(path, board)
"""
# Run by KiCad's Python: save a copy of the board without the 3D models of the parts a build leaves out.
FIT_MODELS = """
import os, sys, pcbnew
src, dst, kicad_models, left_out = sys.argv[1], sys.argv[2], sys.argv[3], set(filter(None, sys.argv[4].split(",")))
board = pcbnew.LoadBoard(src)
folder = os.path.dirname(os.path.abspath(src))
def there(name):
    name = name.replace("${KIPRJMOD}", folder).replace("${KICAD10_3DMODEL_DIR}", kicad_models)
    return "${" in name or os.path.exists(name)
seen = set()
for fp in board.GetFootprints():
    ref = fp.GetReference()
    seen.add(ref)
    models = fp.Models()
    if ref in left_out:
        models.clear()
        continue
    shown = [m for m in models if m.m_Show]
    if shown and not any(there(m.m_Filename) for m in shown):
        spare = [m for m in models if not m.m_Show and there(m.m_Filename)]
        for m in spare:   # models read from a footprint are copies, so add a visible one
            new = pcbnew.FP_3DMODEL()
            new.m_Filename, new.m_Offset, new.m_Rotation, new.m_Scale = m.m_Filename, m.m_Offset, m.m_Rotation, m.m_Scale
            new.m_Show = True
            fp.Add3DModel(new)
        print("model missing: " + ref + " " + shown[0].m_Filename + (" (stand-in drawn)" if spare else " (not drawn)"))
for ref in sorted(left_out - seen):
    print("not on the board: " + ref)
pcbnew.SaveBoard(dst, board)
"""
GERBER_LAYERS = "F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts"
DEFAULT_RENDER = (1120, 2128)
RENDER_WORKERS = 3   # kicad-cli renders at once
RENDER_PAD = 24   # kicad-cli 10 makes a picture 24 px smaller each way than -w/-h ask for
VOLATILE = re.compile(r"CreationDate|GenerationSoftware|Created by|ProjectId|^;.*DRILL file|\"(CreationDate|GenerationSoftware)\"")


def fail(msg):
    print(f"fab_outputs: {msg}", file=sys.stderr)
    sys.exit(2)


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        fail(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r.stdout.strip()


def rel(p):
    return Path(p).resolve().relative_to(ROOT).as_posix()


def design_files(board_dir, pcb):
    files = [pcb, pcb.with_suffix(".kicad_sch")]
    files += sorted((board_dir / "fab").rglob("bom.csv")) + sorted((board_dir / "fab").rglob("cpl.csv"))
    return [f for f in files if f.exists()]


def board_commit(files):
    paths = [rel(f) for f in files]
    sha = git("log", "-1", "--format=%h", "--abbrev=7", "--", *paths)
    if not sha:
        fail("none of the design files has a commit yet")
    dirty = [line.split(None, 1)[1] for line in git("status", "--porcelain", "--", *paths).splitlines() if line.strip()]
    return sha, dirty


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def cli(*args):
    r = subprocess.run([KICAD_CLI, *args], capture_output=True, text=True)
    if r.returncode:
        fail(f"kicad-cli {args[0]} {args[1]} {args[2]} failed:\n{r.stdout}{r.stderr}")


def stable(data):
    return [ln for ln in data.decode("utf-8", "replace").splitlines() if not VOLATILE.search(ln)]


def left_out(bom):
    """References with Qty 0 in a build's bom.csv, or None when the list has no Qty column."""
    with open(bom, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if "Qty" not in (reader.fieldnames or []):
            return None
        return frozenset(ref for row in reader if (row["Qty"] or "").strip() == "0"
                         for ref in re.split(r"[,\s]+", row["Designator"]) if ref)


def render_jobs(board_dir):
    """[(picture, side, references left out)] from board.json, one per picture."""
    default = {"top": board_dir / "fab" / "render_usb_face.png",
               "bottom": board_dir / "fab" / "render_battery_face.png"}
    side_of = {"top": "top", "bottom": "bottom", "usb_face": "top", "battery_face": "bottom"}
    bj = board_dir / "board.json"
    data = json.loads(bj.read_text(encoding="utf-8")) if bj.exists() else {}
    for k, v in data.get("renders", {}).items():
        if k in side_of and str(v).lower().endswith(".png"):
            default[side_of[k]] = board_dir / v
        elif k in side_of:
            # a report picture (e.g. kicad/board_top.svg) is not a fab render: keep the fab/ default
            print(f"note: board.json renders.{k} = {v} is not a PNG; fab render stays in fab/")
    jobs = {path: (side, frozenset()) for side, path in default.items()}
    for name, build in data.get("builds", {}).items():
        if not isinstance(build, dict) or not build.get("renders") or not build.get("bom"):
            continue
        bom = board_dir / build["bom"]
        if not bom.exists():
            fail(f"board.json builds.{name}: {rel(bom)} not found")
        out = left_out(bom)
        if out is None:
            print(f"note: {rel(bom)} has no Qty column; the pictures of build {name} are not made from it")
            continue
        for k, v in build["renders"].items():
            if k in side_of and str(v).lower().endswith(".png"):
                jobs[board_dir / v] = (side_of[k], out)
    return [(path, side, out) for path, (side, out) in jobs.items()]


def main(a, rec):
    board_dir = (ROOT / a.board_dir).resolve() if not os.path.isabs(a.board_dir) else Path(a.board_dir)
    kicad = board_dir / "kicad"
    pcbs = [p for p in kicad.glob("*.kicad_pcb")]
    if len(pcbs) != 1:
        fail(f"expected one .kicad_pcb in {kicad}, found {len(pcbs)}")
    pcb = pcbs[0]
    jlc = board_dir / "fab" / "jlcpcb"
    stamp_file = jlc / "board_commit.txt"
    files = design_files(board_dir, pcb)
    sha, dirty = board_commit(files)
    rec.work["design_files"] = [rel(f) for f in files]

    if a.check:
        old = stamp_file.read_text().strip() if stamp_file.exists() else None
        if dirty:
            print(f"design files have uncommitted changes ({', '.join(dirty)}): commit them, then run without --check")
            return 1
        if old == sha:
            print(f"up to date: {rel(stamp_file)} = {sha}")
            return 0
        print(f"stale: {rel(stamp_file)} = {old}, board commit = {sha}; run without --check and commit the outputs")
        return 1

    date = git("log", "-1", "--format=%cs", sha)
    defines = ["--define-var", f"{a.var}={sha}", "--define-var", f"{a.var}_DATE={date}"]
    if dirty:
        if not a.allow_dirty:
            fail(f"uncommitted changes in {', '.join(dirty)}: commit them first (or --allow-dirty for a preview)")
        print(f"WARNING: uncommitted design changes ({', '.join(dirty)}); plotting with the board's default {a.var}")
        defines = []
        sha = None
    print(f"board commit: {sha or '(default)'}{' of ' + date if sha else ''}  from {len(files)} design files")

    try:
        zpath = jlc / gerbers_name(board_dir)
    except ValueError as e:
        fail(str(e))
    names, old = [], {}
    if zpath.exists():
        with zipfile.ZipFile(zpath) as z:
            names = [i.filename for i in z.infolist()]
            old = {n: z.read(n) for n in names}
    elif not a.new_names:
        fail(f"{rel(zpath)} not found: its file names are the template (or give --new-names)")

    jobs = render_jobs(board_dir)

    rec.phase("copy")
    with tempfile.TemporaryDirectory(prefix="fab_outputs_") as tmp:
        work = Path(tmp) / "kicad"
        shutil.copytree(kicad, work, ignore=shutil.ignore_patterns("*.bak", "*-backups", "_autosave*", "*.lck"))
        wpcb = work / pcb.name
        out = Path(tmp) / "out"
        out.mkdir()

        if sha and "(barcode" in wpcb.read_text(encoding="utf-8") and "${" + a.var + "}" in wpcb.read_text(encoding="utf-8"):
            rec.phase("barcodes")
            r = subprocess.run([KICAD_PYTHON, "-I", "-c", FILL_BARCODES, str(wpcb), a.var, sha], capture_output=True, text=True)
            if r.returncode:
                fail(f"filling the barcodes failed:\n{r.stdout}{r.stderr}")
            filled = [ln for ln in r.stdout.splitlines() if ln.strip()]
            rec.work["barcodes_filled"] = len(filled)
            for ln in filled:
                print(f"QR code: {ln}")

        rec.phase("gerbers")
        cli("pcb", "export", "gerbers", "--no-protel-ext", "--use-drill-file-origin", "-l", GERBER_LAYERS,
            *defines, "-o", str(out) + os.sep, str(wpcb))
        cli("pcb", "export", "drill", "--excellon-separate-th", "--drill-origin", "plot",
            "-o", str(out) + os.sep, str(wpcb))
        if a.new_names:
            names = sorted(f.name for f in out.iterdir())
        made = {}
        for n in names:
            src = out / n
            if not src.exists():
                fail(f"kicad-cli did not make {n} (the zip's names must match the board file's name; --new-names replaces old names)")
            made[n] = src.read_bytes()
        changed = [n for n in names if n not in old or stable(made[n]) != stable(old[n])]
        changed += [f"{n} (gone)" for n in old if n not in made]
        rec.work["gerber_files"] = len(names)
        rec.work["gerbers_changed"] = changed
        if changed:
            tmpzip = zpath.with_suffix(".zip.new")
            with zipfile.ZipFile(tmpzip, "w", zipfile.ZIP_DEFLATED) as z:
                for n in names:
                    z.writestr(n, made[n])
            os.replace(tmpzip, zpath)
            print(f"wrote {rel(zpath)}: changed {', '.join(changed)}")
        else:
            print(f"{rel(zpath)}: no change but dates, left alone")

        if not a.no_render:
            rec.phase("render")
            boards = {}
            for n, out_refs in enumerate(dict.fromkeys(out_refs for _, _, out_refs in jobs)):
                # beside the original, so that ${KIPRJMOD} and the project file's settings still apply
                fitted = work / f"{pcb.stem}_fit{n}.kicad_pcb"
                pro = work / f"{pcb.stem}.kicad_pro"
                if pro.exists():
                    shutil.copy2(pro, fitted.with_suffix(".kicad_pro"))
                r = subprocess.run([KICAD_PYTHON, "-I", "-c", FIT_MODELS, str(wpcb), str(fitted), KICAD_MODELS,
                                    ",".join(sorted(out_refs))], capture_output=True, text=True)
                if r.returncode or not fitted.exists():
                    fail(f"hiding the parts left out failed:\n{r.stdout}{r.stderr}")
                for ln in r.stdout.splitlines():
                    if ln.startswith(("model missing", "not on the board")):
                        print(ln)
                boards[out_refs] = fitted

            def draw(job):
                dst, side, out_refs = job
                w, h = png_size(dst) if dst.exists() else DEFAULT_RENDER
                cli("pcb", "render", "--side", side, "--quality", "high", "--floor", "--use-board-stackup-colors",
                    "--background", "opaque", "-w", str(w + RENDER_PAD), "-h", str(h + RENDER_PAD), *defines,
                    "-o", str(dst), str(boards[out_refs]))
                got = png_size(dst)
                note = "" if got == (w, h) else f" (asked {w} x {h})"
                return f"wrote {rel(dst)} {got[0]} x {got[1]}{note}, {len(out_refs)} parts left out"

            with ThreadPoolExecutor(RENDER_WORKERS) as pool:
                for line in pool.map(draw, jobs):
                    print(line)
            rec.work["render_workers"] = RENDER_WORKERS
            rec.work["renders"] = len(jobs)

    if sha:
        stamp_file.write_text(sha + "\n")
        print(f"wrote {rel(stamp_file)}: {sha}")
    else:
        print(f"{rel(stamp_file)} not written (preview)")
    return 0


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.work["board_dir"] = _ARGS.board_dir
        code = main(_ARGS, rec)
    sys.exit(code)
