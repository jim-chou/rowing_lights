"""Change a KiCad board through pcbnew on a checked copy, then replace the real file.

    python common/fab/board_apply.py BOARD.kicad_pcb CHANGE.py [--work DIR]   # step 1: change and check a copy
    python common/fab/board_apply.py --apply DIR                              # step 2: replace the real board

CHANGE.py defines change(board). It gets the copy as a pcbnew BOARD, edits it in place, and must not save:

    import pcbnew
    def change(board):
        fp = board.FindFootprintByReference("R7")
        fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(90.5), pcbnew.FromMM(40)))   # absolute KiCad coordinates

Step 1 never touches the real file. It copies the KiCad folder (to a new temporary folder, or to --work DIR,
which must not exist yet), runs change() under KiCad's own Python, refills the zones, and runs DRC with
schematic parity on the copy before and after the change. Then it compares the two boards item by item, by
UUID, and prints what differs; changes.txt in the work folder has the full list. Read that list: the script
cannot know which changes you meant. A finding that the board did not have before makes the check fail, and
there is no override. A finding it already had, but with other numbers now, is printed as CHANGED and passes:
read those too.

Step 2 installs exactly the file that step 1 checked. It refuses if the check failed, if the board is open in
KiCad, or if the board, schematic, project, rules, footprints or library tables have changed since step 1. The
old board is kept beside the new one as BOARD-<time>.kicad_pcb.bak (ignored by git); copy it back to undo.

Not covered: only the board file is installed, so net classes and design rules that change() sets are lost (they
live in the project file). Nothing here updates cpl.csv, the gerbers or the pictures, and DRC does not check the
edge zone. The zone refill redraws the teardrops; the list says where they changed. Expect a large text diff in
git: KiCad reorders the file when it saves.

Exit codes: 0 passed or installed, 1 check failed, 2 refused or could not run.
Needs KiCad 10; set KICAD_BIN if it is not in the default Windows folder.
"""
import argparse
import os
import sys
from pathlib import Path

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("board", nargs="?", type=Path, help="path to the .kicad_pcb file")
    ap.add_argument("script", nargs="?", type=Path, help="Python file defining change(board)")
    ap.add_argument("--work", type=Path, help="work folder for step 1 (must not exist yet)")
    ap.add_argument("--apply", type=Path, metavar="DIR", help="step 2: install the checked copy from DIR")
    ap.add_argument("--run-change", nargs=2, metavar=("BOARD", "SCRIPT"), help=argparse.SUPPRESS)
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    if (argv is None and len(sys.argv) == 1) or argv == []:
        ap.print_help()
        sys.exit(0)
    a = ap.parse_args(argv)
    if a.run_change:
        if a.apply or a.work or a.board or a.script:
            ap.error("--run-change takes only the board copy and the change script")
    elif a.apply:
        if a.board or a.work:
            ap.error("--apply takes only the work folder")
    elif not (a.board and a.script):
        ap.error("give the board and the change script")
    return a


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import collections
import fnmatch
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import time
import traceback

KICAD_BIN = Path(os.environ.get("KICAD_BIN", r"C:\Program Files\KiCad\10.0\bin"))
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|[()]|[^\s()"]+')
SHOWN = 40          # lines of changes printed; changes.txt has them all
RECORD = "check.json"


def refuse(msg):
    print(f"REFUSED: {msg}")
    sys.exit(2)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# ---------------------------------------------------------------- is the board open?

def window_titles():
    if os.name != "nt":
        return []
    import ctypes
    from ctypes import wintypes
    user32, titles = ctypes.windll.user32, []

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def each(hwnd, _):
        n = user32.GetWindowTextLengthW(hwnd)
        if n and user32.IsWindowVisible(hwnd):
            buf = ctypes.create_unicode_buffer(n + 1)
            user32.GetWindowTextW(hwnd, buf, n + 1)
            titles.append(buf.value)
        return True

    user32.EnumWindows(each, 0)
    return titles


def open_in_kicad(board):
    """Why the board looks open, or None. The title does not give the folder, so a board of the same name
    from another design counts too."""
    lock = board.with_name(f"~{board.name}.lck")
    if lock.exists():
        return f"the lock file {lock.name} is there; one left by a crash goes when KiCad opens and closes the board"
    for t in window_titles():
        if "PCB Editor" in t and board.stem.lower() in t.lower():
            return f'a window is open: "{t}"'
    return None


# ---------------------------------------------------------------- files

SKIP = (".history", "*-backups", "*.bak", "*.lck", "*.png", "_autosave-*")


def inputs(board):
    """Hashes of every file in the KiCad folder that the check depends on."""
    d, out = board.parent, {}
    for pattern in (board.name, "*.kicad_sch", "*.kicad_pro", "*.kicad_dru", "*-lib-table", "*.kicad_mod"):
        for f in d.rglob(pattern):
            rel = f.relative_to(d)
            if not any(fnmatch.fnmatch(part, skip) for part in rel.parts for skip in SKIP):
                out[rel.as_posix()] = sha(f)
    return out


def differing(a, b):
    return sorted(n for n in a.keys() | b.keys() if a.get(n) != b.get(n))


def copy_folder(board, dest):
    shutil.copytree(board.parent, dest, ignore=shutil.ignore_patterns(*SKIP))
    return dest / board.name


# ---------------------------------------------------------------- KiCad steps

def run_change(copy, script):
    """Child process, under KiCad's Python."""
    import importlib.util
    import pcbnew
    spec = importlib.util.spec_from_file_location("board_change", script)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if not callable(getattr(mod, "change", None)):
        sys.exit(f"{script} does not define change(board)")
    board = pcbnew.LoadBoard(copy)
    if board is None:
        sys.exit(f"pcbnew could not load {copy}")
    mod.change(board)
    if not pcbnew.SaveBoard(copy, board):
        sys.exit("pcbnew could not save the copy")
    print("change() finished", flush=True)


def drc(copy, project):
    """Refill the zones, save, and check. Returns the findings as a Counter."""
    # pcbnew may rewrite the project file, which holds the rules and severities: put the real one back
    if project.exists():
        shutil.copy2(project, copy.with_suffix(".kicad_pro"))
    report = copy.parent / "drc.json"
    report.unlink(missing_ok=True)
    r = subprocess.run([str(KICAD_BIN / "kicad-cli.exe"), "pcb", "drc", "--refill-zones", "--save-board",
                        "--schematic-parity", "--severity-all", "--all-track-errors", "--format", "json",
                        "-o", str(report), str(copy)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    if r.returncode or not report.exists():
        refuse(f"kicad-cli drc failed on {copy}:\n{r.stdout}\n{r.stderr}")
    if "Saved board" not in r.stdout:
        refuse(f"kicad-cli did not save the refilled board:\n{r.stdout}")
    data = json.loads(report.read_text(encoding="utf-8"))
    found = collections.Counter()
    for group in ("violations", "unconnected_items", "schematic_parity"):
        for v in data[group]:       # a missing group is an error, not a pass
            ids = tuple(sorted(i.get("uuid") or i.get("description", "") for i in v.get("items", [])))
            what = "; ".join(i.get("description", "") for i in v.get("items", []))
            found[(group, v["type"], v["severity"], ids, v["description"] + " | " + what)] += 1
    return found


def new_findings(before, after):
    """Findings that are new, and findings the same items had before in other words (distances, places)."""
    left = collections.Counter()
    for k, n in (before - after).items():
        left[k[:4]] += n
    new, changed = [], []
    for k in (after - before).elements():
        if left[k[:4]]:
            left[k[:4]] -= 1
            changed.append(k)
        else:
            new.append(k)
    return new, changed


# ---------------------------------------------------------------- comparison

def parse(path):
    stack = [[]]
    for tok in TOKEN.findall(Path(path).read_text(encoding="utf-8")):
        if tok == "(":
            stack.append([])
        elif tok == ")":
            done = stack.pop()
            stack[-1].append(done)
        else:
            stack[-1].append(tok)
    if len(stack) != 1 or len(stack[0]) != 1:
        raise ValueError(f"{path}: brackets do not match")
    return stack[0][0]


def child(node, tag):
    return next((c for c in node if isinstance(c, list) and c and c[0] == tag), None)


def flat(x):
    return "(" + " ".join(map(flat, x)) + ")" if isinstance(x, list) else x


def short(s, n=70):
    s = s.strip('()')
    return s if len(s) <= n else s[:n] + "..."


def reference(fp):
    for c in fp:
        if isinstance(c, list) and c[:2] == ["property", '"Reference"']:
            return c[2].strip('"')
    return "?"


def items(path):
    """Every item of the board by (parent, UUID), each with its own settings; teardrops apart."""
    out, teardrops, dup = {}, collections.Counter(), collections.Counter()

    def add(key, entry):
        dup[key] += 1
        out[key + (dup[key],)] = entry

    def visit(node, parent, owner):
        uid = child(node, "uuid")
        tag = node[0]
        if tag == "zone":
            attr = child(node, "attr")
            if attr and child(attr, "teardrop"):
                teardrops[tuple(flat(child(node, k) or []) for k in ("net", "layer", "polygon"))] += 1
                return
        ref = reference(node) if tag == "footprint" else owner
        settings = collections.defaultdict(list)
        me = uid[1] if uid else f"{tag}"
        for c in node[1:]:
            if not isinstance(c, list):
                settings["(value)"].append(c)
            elif c[0] == "uuid" or (tag == "zone" and c[0] == "filled_polygon"):
                continue
            elif child(c, "uuid"):
                visit(c, me, ref)
            else:
                settings[c[0]].append(flat(c))
        add((parent, me), dict(tag=tag, ref=ref, settings={k: " ".join(v) for k, v in settings.items()}))

    for node in parse(path)[1:]:
        if isinstance(node, list) and node[0] not in ("version", "generator", "generator_version"):
            visit(node, "", "")
    return out, teardrops


def name(e):
    s = e["settings"]
    label = e["tag"]
    if e["ref"]:
        label += f" {e['ref']}"
    if e["tag"] in ("property", "pad", "gr_text", "fp_text"):
        label += f" {short(s.get('(value)', ''), 40)}"
    for k in ("net", "layer"):
        if k in s and e["tag"] not in ("footprint", "property"):
            label += f" [{short(s[k], 40)}]"
    return label


def where(e):
    return " ".join(f"({short(e['settings'][k])})" for k in ("at", "start", "end", "width") if k in e["settings"])


def compare(before, after):
    a, ta = items(before)
    b, tb = items(after)
    lines, counts, moved = [], collections.Counter(), []
    for key in sorted(a.keys() | b.keys(), key=lambda k: (name(a.get(k) or b[k]), k)):
        x, y = a.get(key), b.get(key)
        if x and y and x["settings"] == y["settings"]:
            continue
        e = y or x
        if x and y:
            what = "changed"
            s, t = x["settings"], y["settings"]
            diff = [k for k in sorted(s.keys() | t.keys()) if s.get(k) != t.get(k)]
            lines.append(f"changed  {name(e)}: " + "; ".join(
                f"{k}: {short(s.get(k, 'none'))} -> {short(t.get(k, 'none'))}" for k in diff))
            if e["tag"] == "footprint" and {"at", "layer"} & set(diff):
                moved.append(e["ref"])
        else:
            what = "added" if y else "removed"
            lines.append(f"{what:8} {name(e)} {where(e)}")
            if e["tag"] == "footprint":
                moved.append(e["ref"])
        counts[(what, e["tag"])] += 1
    gone, new = ta - tb, tb - ta
    for net in sorted({k[0] for k in gone + new}):
        n, m = (sum(v for k, v in c.items() if k[0] == net) for c in (gone, new))
        lines.append(f"changed  teardrops [{short(net)}]: {min(n, m)} redrawn, {max(n - m, 0)} lost, "
                     f"{max(m - n, 0)} added")
        counts[("changed", "nets with other teardrops")] += 1
    totals = [collections.Counter(e["tag"] for e in d.values()) for d in (a, b)]
    return dict(lines=lines, counts=counts, moved=sorted(set(moved)), totals=totals, teardrops=(ta, tb),
                lost=sum(ta.values()) - sum(tb.values()))


# ---------------------------------------------------------------- the two steps

def step_check(board, script, work, rec=None):
    if rec is not None:
        rec.work["mode"] = "check"
        rec.add_file(board)
        rec.add_file(script)
    if not board.is_file() or board.suffix != ".kicad_pcb":
        refuse(f"no such board: {board}")
    if not script.is_file():
        refuse(f"no such change script: {script}")
    if why := open_in_kicad(board):
        refuse(f"the board looks open in KiCad ({why}). Save it and close the PCB Editor first.")
    if work is None:
        work = Path(tempfile.mkdtemp(prefix="board_apply_"))
    elif work.exists():
        refuse(f"{work} exists already; give a new folder")
    elif board.parent in work.parents:
        refuse("the work folder must be outside the KiCad folder")
    else:
        work.mkdir(parents=True)

    hashes = inputs(board)
    before = copy_folder(board, work / "before")
    after = copy_folder(board, work / "after")
    shutil.copy2(script, work / "change.py")
    if inputs(before) != hashes or inputs(after) != hashes or inputs(board) != hashes:
        refuse("the KiCad files changed while they were being copied; run it again")

    project = board.with_suffix(".kicad_pro")
    if rec is not None:
        rec.phase("drc_before")
    base = drc(before, project)
    if rec is not None:
        rec.phase("run_change")
    r = subprocess.run([str(KICAD_BIN / "python.exe"), str(Path(__file__).resolve()), "--run-change", str(after),
                        str(script)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1800)
    out = "\n".join(l for l in r.stdout.splitlines() if l.strip())
    if out:
        print(out[-3000:])
    if r.returncode or "change() finished" not in r.stdout:
        print(r.stderr[-3000:])
        refuse(f"the change script failed (exit code {r.returncode}); the real board is untouched")
    now = inputs(after)
    if other := [n for n in differing(now, hashes) if n not in (board.name, project.name)]:
        refuse(f"the change script also changed {', '.join(other)} in the copy; it may change the board only")
    if rec is not None:
        rec.phase("drc_after")
    found = drc(after, project)
    new, changed = new_findings(base, found)
    if rec is not None:
        rec.phase("compare")
    d = compare(before, after)
    if rec is not None:
        rec.work["items_changed"] = len(d["lines"])
        rec.work["new_findings"] = len(new)

    (work / "changes.txt").write_text("\n".join(d["lines"]) + "\n", encoding="utf-8")
    print(f"\nWhat changed ({len(d['lines'])} items):")
    for (what, tag), n in sorted(d["counts"].items()):
        print(f"  {what:8} {n:5}  {tag}")
    for line in d["lines"][:SHOWN]:
        print("  - " + line)
    if len(d["lines"]) > SHOWN:
        print(f"  ... {len(d['lines']) - SHOWN} more in {work / 'changes.txt'}")
    if not d["lines"]:
        print("  nothing")
    t0, t1 = d["totals"]
    print("Totals: " + ", ".join(f"{label} {t0[t]} -> {t1[t]}" for t, label in (
        ("footprint", "parts"), ("segment", "tracks"), ("arc", "arcs"), ("via", "vias"), ("zone", "zones"))))
    ta, tb = d["teardrops"]
    print(f"Teardrops: {sum(ta.values())} -> {sum(tb.values())}")
    if d["lost"] > 0:
        print(f"  NOTE: {d['lost']} fewer teardrops; the list above says on which nets.")
    if d["moved"]:
        print(f"Parts added, removed or moved ({len(d['moved'])}): {', '.join(d['moved'])}\n"
              "  NOTE: edit their cpl.csv rows by hand, and check the edge zone, which DRC does not.")

    print(f"DRC and parity: {sum(base.values())} findings before, {sum(found.values())} after, {len(new)} new")
    for k in new[:SHOWN]:
        print(f"  NEW {k[2]} {k[1]}: {k[4]}")
    if len(new) > SHOWN:
        print(f"  ... {len(new) - SHOWN} more in {after.parent / 'drc.json'}")
    for k in changed[:SHOWN]:
        print(f"  CHANGED {k[2]} {k[1]}: {k[4]}")
    if len(changed) > SHOWN:
        print(f"  ... {len(changed) - SHOWN} more changed in {after.parent / 'drc.json'}")
    if inputs(board) != hashes:
        refuse(f"the real files changed during the check: {', '.join(differing(inputs(board), hashes))}. "
               "Find out what did that, then run it again.")
    ok = not new and bool(d["lines"])
    (work / RECORD).write_text(json.dumps(dict(
        board=str(board), inputs=hashes, checked=sha(after), passed=ok,
        when=time.strftime("%Y-%m-%d %H:%M:%S")), indent=1), encoding="utf-8")
    if not ok:
        print("CHECK FAILED" if new else "NOTHING TO INSTALL: the change script changed nothing")
        print(f"The real board is untouched. Work folder: {work}")
        return 1
    print(f'CHECK PASSED. The real board is untouched. If the list above is what you meant:\n'
          f'  python common/fab/board_apply.py --apply "{work}"')
    return 0


def step_apply(work, rec=None):
    if rec is not None:
        rec.work["mode"] = "apply"
    record = work / RECORD
    if not record.is_file():
        refuse(f"{work} is not a finished check")
    rec = json.loads(record.read_text(encoding="utf-8"))
    board = Path(rec["board"])
    new = work / "after" / board.name
    if not rec["passed"]:
        refuse("that check did not pass")
    if not new.is_file() or sha(new) != rec["checked"]:
        refuse("the checked copy has changed since the check; run step 1 again")
    if why := open_in_kicad(board):
        refuse(f"the board looks open in KiCad ({why}). Save it, close the PCB Editor and run step 1 again.")
    now = inputs(board) if board.is_file() else {}
    if now != rec["inputs"]:
        refuse(f"changed since the check: {', '.join(differing(now, rec['inputs']))}. Run step 1 again.")

    backup = board.with_name(f"{board.stem}-{time.strftime('%Y%m%d-%H%M%S')}.kicad_pcb.bak")
    temp = board.with_name(f"_autosave-board_apply-{os.getpid()}.tmp")
    try:
        shutil.copy2(board, backup)
        shutil.copyfile(new, temp)
        if sha(backup) != rec["inputs"][board.name] or sha(temp) != rec["checked"]:
            refuse("a copy did not match; the real board is untouched")
        os.replace(temp, board)         # in one step, so the board is never half written
    finally:
        temp.unlink(missing_ok=True)
    if sha(board) != rec["checked"]:
        print(f"FAILED: the installed board does not match the checked copy. The old one is {backup}")
        return 1
    print(f"Installed {board}\nOld board kept as {backup.name}\n"
          "Next: open the PCB Editor again, then the gerbers, cpl.csv rows, pictures and notes.")
    return 0


def main(a=None, rec=None):
    if a is None:
        a = _parse_args()
    if a.run_change:       # internal, see run_change
        if rec is not None:
            rec.work["mode"] = "run_change"
            rec.add_file(a.run_change[0])
            rec.add_file(a.run_change[1])
        return run_change(*a.run_change)
    if a.apply:
        return step_apply(a.apply.resolve(), rec)
    return step_check(a.board.resolve(), a.script.resolve(), a.work and a.work.resolve(), rec)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        with perflog.run(__file__, VERSION) as rec:
            sys.exit(main(_ARGS, rec))
    except Exception:
        traceback.print_exc()
        sys.exit(2)
