"""Build one design's section of the report.

Called by designs/<design>/report/build_section.py, which supplies the design's summary for the
overview, or by report/build.py --design NAME (which loads that same script). Steps:

1. Cost: if the design has cost data (report/cost_model.py cost_status), rewrite the generated
   tables in its section.md and its chart_landed_cost.json from the model.
2. Renders: if a board.json has an "optics" block (the combined board's, else the first board in
   design.json order that has one), run common/render/run.py on that board with the
   project's .venv (this checkout's or the main one's; its numba makes the renders much faster), or
   without one with KiCad's Python (KICAD_PYTHON, or KiCad 10's default path). The renders are
   cached, in this design's build folder and in one folder shared by all worktrees
   (common/render/render_cache.py): they only rerun when their inputs change (not for a changed
   title, note or source text), or with --renders.
3. Text: designs/<design>/report/section.md, with its include files and {{values}} filled in from
   design.json and the build, converted to HTML (report/mdconv.py) into build/section.html.
4. Summary: build/summary.json, the design's row of the overview and the inputs' hash, which
   report/build.py reads to write the overview and to tell whether the section is out of date,
   and the hashes of the design files it was built from (for report/built_from.json).

Needs no packages.
"""
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DESIGNS = ROOT / "designs"
sys.path.insert(0, str(HERE))

import cost_model  # noqa: E402
import mdconv  # noqa: E402

KICAD_PYTHON = os.environ.get("KICAD_PYTHON", r"C:\Program Files\KiCad\10.0\bin\python.exe")


def config():
    c = json.loads((HERE / "report.json").read_text(encoding="utf-8"))
    c["designs"] = c.get("designs") or c["alternatives"]
    return c


def selected(c):
    return {n.lower() for n in c["designs"] + c["options"] + list(c.get("references", {}))}


def folder(design):
    return DESIGNS / design / "report"


def build_dir(design):
    return folder(design) / "build"


def input_files(design):
    """Every file the section's text depends on (the renders' own inputs are hashed in their manifest)."""
    d = DESIGNS / design
    files = [HERE / "report.json", HERE / "cost_model.py", HERE / "mdconv.py", HERE / "section.py",
             d / "design.json", build_dir(design) / "renders" / "manifest.json"]
    files += sorted(folder(design).glob("*.md")) + sorted(folder(design).glob("*.json")) + sorted(folder(design).glob("*.py"))
    files += sorted(d.glob("*/board.json"))
    for b in d.glob("*/board.json"):
        k = json.loads(b.read_text(encoding="utf-8")).get("kicad")
        if k:
            files.append((b.parent / k).with_suffix(".kicad_pcb"))
    files += [d / f for f in getattr(load_script(design), "INPUTS", ())]   # others the script names
    return [f for f in files if f.exists()]


def digest(data):
    """SHA-1 of a file's bytes, with line ends taken as LF: git may check the same file out with either."""
    return hashlib.sha1(data.replace(b"\r\n", b"\n")).hexdigest()


# the design files that the report must be rebuilt after (report/report_check.py), under designs/<design>/
SOURCES = re.compile(r"design\.json|[^/]+/board\.json|.+\.kicad_(sch|pcb)|(.+/)?bom\.csv|(.+/)?quote(_lines)?\.(md|json)"
                     r"|sim/results_[^/]+\.json|report/(section\.md|build_section\.py)")


def sources(design, paths, read):
    """{path: digest} of the design's files the report is built from, and the pictures in its section.

    paths: the repository's files, from its root with forward slashes. read(path): a file's bytes.
    The build passes the working files, report_check.py the staged ones."""
    top = f"designs/{design}/"
    paths = {p for p in paths if p.startswith(top)}
    found = {p for p in paths if SOURCES.fullmatch(p[len(top):])}
    found |= {top + f for f in getattr(load_script(design), "INPUTS", ())} & paths
    text = top + "report/section.md"
    if text in paths:
        for target in re.findall(r"\]\((\.\./[^)]+)\)", read(text).decode("utf-8")):
            found |= {posixpath.normpath(posixpath.join(top + "report", target))} & paths
    return {p: digest(read(p)) for p in sorted(found)}


def working_sources(design):
    """sources() for the files on disk, without those git ignores."""
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", f"designs/{design}"],
                       cwd=ROOT, capture_output=True, check=True)
    return sources(design, [p for p in r.stdout.decode("utf-8").split("\0") if p and (ROOT / p).exists()],
                   lambda p: (ROOT / p).read_bytes())


def inputs_hash(design):
    h = hashlib.sha1()
    for f in input_files(design):
        h.update(f.relative_to(ROOT).as_posix().encode())
        h.update(digest(f.read_bytes()).encode())
    return h.hexdigest()


def pcb_stats(pcb):
    """Footprints on the board and beside it, tracks and vias, read from a .kicad_pcb file (read only)."""
    text = pcb.read_text(encoding="utf-8")
    xs = re.findall(r'\(gr_(?:line|rect)\s*\(start ([-\d.]+) ([-\d.]+)\)\s*\(end ([-\d.]+) ([-\d.]+)\)[^()]*'
                    r'(?:\([^()]*(?:\([^()]*\)[^()]*)*\)\s*)*?\(layer "Edge.Cuts"\)', text)
    pts = [(float(a), float(b)) for x0, y0, x1, y1 in xs for a, b in ((x0, y0), (x1, y1))]
    x_lo, x_hi = min(p[0] for p in pts), max(p[0] for p in pts)
    y_lo, y_hi = min(p[1] for p in pts), max(p[1] for p in pts)
    fps = []
    for m in re.finditer(r'\(footprint "[^"]+"(?:.(?!\(footprint ))*?\(at ([-\d.]+) ([-\d.]+)', text, re.S):
        r = re.search(r'\(property "Reference" "([^"]+)"', text[m.end():m.end() + 4000])
        fps.append((float(m.group(1)), float(m.group(2)), r.group(1) if r else "?"))
    beside = [ref for x, y, ref in fps if not (x_lo <= x <= x_hi and y_lo <= y <= y_hi)]
    key = lambda r: (re.sub(r"\d+", "", r), int(re.sub(r"\D", "", r) or 0))
    return {"footprints": len(fps), "on_board": len(fps) - len(beside), "beside_board": len(beside),
            "beside_refs": ", ".join(sorted(beside, key=key)) or "none",
            "tracks": len(re.findall(r"\(segment\b", text)) + len(re.findall(r"\(arc\b", text)),
            "vias": len(re.findall(r"\(via\b", text)), "zones": len(re.findall(r"\(zone\b", text)),
            "outline_mm": [round(x_hi - x_lo, 2), round(y_hi - y_lo, 2)]}


def render_board(boards):
    """The board the renders show: the combined one if it has an "optics" block, else the first that has, else None."""
    with_optics = [b for b, j in boards.items() if "optics" in j]
    return "combined" if "combined" in with_optics else next(iter(with_optics), None)


def render_python():
    """The Python for the renders: the project's .venv if it has the packages, else KiCad's; None without either."""
    sys.path.insert(0, str(ROOT / "common" / "render"))
    import render_cache
    for root in dict.fromkeys((ROOT, render_cache.main_checkout())):
        exe = root / ".venv" / "Scripts" / "python.exe"
        have = root / ".venv" / "Lib" / "site-packages"
        if exe.exists() and all((have / p).exists() for p in ("numba", "numpy", "PIL")):
            return str(exe)
    return KICAD_PYTHON if Path(KICAD_PYTHON).exists() else None


def run_renders(design, board, force):
    """Run common/render/run.py with render_python(). Returns the render manifest, or None."""
    script = ROOT / "common" / "render" / "run.py"
    man = build_dir(design) / "renders" / "manifest.json"
    python = render_python()
    if not python:
        print(f"{design}: no .venv with numba, and no KiCad Python at {KICAD_PYTHON} (set KICAD_PYTHON); "
              "keeping the last renders")
    else:
        cmd = [python, "-I", str(script), design, "--board", board] + (["--force"] if force else [])
        r = subprocess.run(cmd, cwd=ROOT)
        if r.returncode:
            print(f"{design}: render step failed (exit {r.returncode}); keeping the last renders")
    return json.loads(man.read_text(encoding="utf-8")) if man.exists() else None


def build(design, summary_fn=None, prepare_fn=None, force_renders=False):
    """Build designs/<design>/report/build/section.html and summary.json. Returns the summary."""
    t0 = time.time()
    c = config()
    d = json.loads((DESIGNS / design / "design.json").read_text(encoding="utf-8"))
    out = build_dir(design)
    out.mkdir(parents=True, exist_ok=True)
    ctx = {"design": d, "kf": d.get("key_figures", {}), "boards": {}, "pcb": {}}
    for b in d["boards"]:
        bj = json.loads((DESIGNS / design / b / "board.json").read_text(encoding="utf-8"))
        ctx["boards"][b] = bj
        if bj.get("kicad"):
            pcb = (DESIGNS / design / b / bj["kicad"]).with_suffix(".kicad_pcb")
            if pcb.exists():
                ctx["pcb"][b] = pcb_stats(pcb)

    # 1. cost
    missing = cost_model.cost_status(design)
    ctx["cost"] = {"missing": missing}
    if not missing:
        mismatched = cost_model.update(design, write=True, quiet=True)
        ctx["cost"].update(cost_model.summary(), mismatched=mismatched)
    else:
        print(f"{design}: no cost data yet")

    # 2. renders
    t1 = time.time()
    board = render_board(ctx["boards"])
    ctx["render"] = run_renders(design, board, force_renders) if board else None
    render_wall = round(time.time() - t1, 1)

    # 3. text
    if prepare_fn:
        prepare_fn(ctx, out)
    src = folder(design) / "section.md"
    md = src.read_text(encoding="utf-8")
    md = mdconv.include(md, src.parent)
    md = mdconv.select(md, selected(c))
    md = mdconv.fill(re.sub(r"<!--.*?-->", "", md, flags=re.S), ctx)
    body = mdconv.Converter(src.parent, id_prefix=f"{design}-").convert(md)
    title = re.search(r'<h1 id="([^"]+)"[^>]*>(.*?)</h1>', body)
    (out / "section.html").write_text(f'<section class="design" id="design-{design}">\n{body}\n</section>\n',
                                      encoding="utf-8")

    # 4. summary
    s = {"design": design, "title": re.sub(r"<[^>]+>", "", title.group(2)) if title else d["title"],
         "label": d.get("label", d["title"]), "anchor": title.group(1) if title else f"design-{design}",
         "built": time.strftime("%Y-%m-%d %H:%M"), "cost": ctx["cost"], "pcb": ctx["pcb"],
         "render": ({"rendered": ctx["render"]["rendered"], "seconds": ctx["render"]["total_seconds"],
                     "check_seconds": render_wall} if ctx["render"] else None)}
    if summary_fn:
        s.update(summary_fn(ctx))
    s["build_seconds"] = round(time.time() - t0, 1)
    s["inputs"] = inputs_hash(design)
    s["sources"] = working_sources(design)
    (out / "summary.json").write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{design}: section built in {s['build_seconds']} s -> {(out / 'section.html').relative_to(ROOT)}")
    return s


def load_script(design):
    """designs/<design>/report/build_section.py as a module, or None."""
    import importlib.util
    p = folder(design) / "build_section.py"
    if not p.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"build_section_{design}", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def build_design(design, force_renders=False):
    m = load_script(design)
    return build(design, getattr(m, "summary", None), getattr(m, "prepare", None), force_renders)


def main_for(design):
    """Entry point of designs/<design>/report/build_section.py: build this section, then the report."""
    args = sys.argv[1:]
    build_design(design, "--renders" in args)
    if "--no-compile" not in args:
        import build as compiler
        compiler.compile_report(html_only="--html-only" in args)
