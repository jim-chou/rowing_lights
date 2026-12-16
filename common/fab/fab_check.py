"""Check each board's fab files against its board and netlist, so that no AI review has to.

    python common/fab/fab_check.py                      every design but the archived one
    python common/fab/fab_check.py d18650 updatedSimple  only these designs
    python common/fab/fab_check.py --strict             exit 1 on known differences too

For every designs/<design>/<board>/ with a kicad/netlist.md and a fab/jlcpcb/ folder it compares:
  bom.csv     each part against netlist.md: LCSC and MPN where both files give one, the footprint's name, listed
              parts that do not exist, parts with an LCSC number that are not listed, parts marked DNP that are
              still listed, and a part listed twice
  cpl.csv     each row against the .kicad_pcb: the part exists, is on that side, and sits within --tolerance of
              the footprint's origin, or for a through-hole footprint of the middle of its pads; every placed part
              is in bom.csv, and every bom.csv part has a row
  gerbers     fab/jlcpcb/board_commit.txt against the last commit that changed a design file
              (the same rule as fab_outputs.py --check)

Rotations and values are NOT compared: cpl.csv's rotations are hand-corrected for JLCPCB (see JLCPCB_QUOTES.md). The frame of cpl.csv
(the sheet's or the drill/place origin's) is found per board: the one that fits more parts.

A difference that is meant goes in fab/jlcpcb/fab_check.json: {"known": {"<message's start>": "<reason>"}}. It is then
only counted (--known prints it), and reported as stale when it no longer occurs.

A listed part whose schematic symbol has no LCSC number cannot be compared: those are named as "not compared".

Reads files only, and runs git. Exit code 0 when nothing new differs, 1 when something does, 2 for a bad argument.
"""
import argparse
import os
import sys

VERSION = "0.1.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("designs", metavar="DESIGN", nargs="*", help="design folder name(s) under designs/; all if left out")
    ap.add_argument("--tolerance", type=float, default=0.05, metavar="MM", help="largest position difference allowed")
    ap.add_argument("--known", action="store_true", help="print the known differences with their reasons")
    ap.add_argument("--strict", action="store_true", help="fail on known differences too")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import csv  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from variant_check import natkey, parse_footprints  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
ARCHIVED = {"preliminary"}


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.DictReader(f) if any(r.values())]


def _git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, encoding="utf-8").stdout.strip()


def read_parts(text: str) -> dict[str, dict]:
    """netlist.md -> {ref: {lcsc, mpn, footprint, dnp}}."""
    out = {}
    for line in text.splitlines():
        m = re.match(r"- \*\*(\S+)\*\* · (.*)`([^`]*)`( · DNP)?$", line)
        if not m:
            continue
        lcsc, mpn = re.search(r"· LCSC (\S+)", line), re.search(r"· MPN (.+?) ·", line)
        out[m.group(1)] = {"lcsc": lcsc.group(1) if lcsc else "", "mpn": mpn.group(1) if mpn else "",
                           "footprint": m.group(3), "dnp": bool(m.group(4))}
    return out


def check_bom(parts: dict[str, dict], bom: list[dict[str, str]], board_only: set[str]) -> tuple[list[str], set[str]]:
    msgs, fitted = [], set()
    listed: set[str] = set()
    for r in bom:
        refs = [x for x in re.split(r"[\s,]+", r["Designator"].strip()) if x]
        off = (r.get("Qty") or "").strip() == "0"
        for ref in refs:
            if ref in listed:
                msgs.append(f"bom {ref}: listed twice")
            listed.add(ref)
            if not off:
                fitted.add(ref)
            p = parts.get(ref)
            if p is None:
                if ref not in board_only:
                    msgs.append(f"bom {ref}: not in netlist.md or on the board")
                continue
            if p["dnp"] and not off:
                msgs.append(f"bom {ref}: marked DNP in the schematic but listed")
            for key, col in (("lcsc", "JLCPCB Part #"), ("mpn", "MPN")):
                b = (r.get(col) or "").strip()
                if b and p[key] and b != p[key]:
                    msgs.append(f"bom {ref}: {col} {b}, schematic has {p[key]}")
            fb, fs = (r.get("Footprint") or "").split(":")[-1], p["footprint"].split(":")[-1]
            if fb and fs and fb != fs:
                msgs.append(f"bom {ref}: footprint {fb}, schematic has {fs}")
    for ref in sorted(set(parts) - listed, key=natkey):
        if not parts[ref]["dnp"] and parts[ref]["lcsc"]:
            msgs.append(f"bom {ref}: in the schematic with LCSC {parts[ref]['lcsc']} but not listed")
    return msgs, fitted


def pad_centres(pcb: str) -> dict[str, tuple[float, float]]:
    """.kicad_pcb -> {ref: centre of the box around its pads' centres, in sheet coordinates}, through-hole footprints only."""
    out = {}
    for block in re.split(r"\n\t\(footprint ", pcb)[1:]:
        at = re.search(r"\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)", block)
        ref = re.search(r'\(property "Reference" "([^"]*)"', block)
        pads = re.findall(r'\n\t\t\(pad "[^"]+" [^\n]*\n\t\t\t\(at ([-\d.]+) ([-\d.]+)', block)
        if not (at and ref and pads and re.search(r"\n\t\t\(attr through_hole\b", block)):
            continue
        xs, ys = [float(x) for x, _ in pads], [float(y) for _, y in pads]
        cx, cy, a = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, math.radians(float(at.group(3) or 0))
        out[ref.group(1)] = (float(at.group(1)) + cx * math.cos(a) + cy * math.sin(a),
                             float(at.group(2)) - cx * math.sin(a) + cy * math.cos(a))
    return out


def check_cpl(pcb: str, cpl: list[dict[str, str]], fitted: set[str], tol: float) -> list[str]:
    fps, centres = parse_footprints(pcb), pad_centres(pcb)
    m = re.search(r"\(aux_axis_origin ([-\d.]+) ([-\d.]+)\)", pcb)
    origins = [(0.0, 0.0)] + ([(float(m.group(1)), float(m.group(2)))] if m else [])
    msgs, placed = [], {}
    for r in cpl:
        ref = r["Designator"].strip()
        if ref in placed:
            msgs.append(f"cpl {ref}: listed twice")
        placed[ref] = (float(r["Mid X"].removesuffix("mm")), -float(r["Mid Y"].removesuffix("mm")), r["Layer"].strip().lower())

    def off(ref, o):
        x, y, _ = placed[ref]
        return x - (fps[ref][2] - o[0]), y - (fps[ref][3] - o[1])

    on_board = [r for r in placed if r in fps]
    origin = max(origins, key=lambda o: sum(max(map(abs, off(r, o))) <= tol for r in on_board))
    for ref in sorted(placed, key=natkey):
        if ref not in fps:
            msgs.append(f"cpl {ref}: not on the board")
            continue
        side = "top" if fps[ref][1] == "F.Cu" else "bottom"
        if placed[ref][2] != side:
            msgs.append(f"cpl {ref}: on {placed[ref][2]}, the board has it on {side}")
        dx, dy = off(ref, origin)
        cx, cy = centres.get(ref, fps[ref][2:4])
        at_pads = max(abs(dx + fps[ref][2] - cx), abs(dy + fps[ref][3] - cy))
        if min(max(abs(dx), abs(dy)), at_pads) > tol + 1e-6:
            msgs.append(f"cpl {ref}: {dx:+.2f}, {dy:+.2f} mm from the footprint's origin (y down)")
        if ref not in fitted:
            msgs.append(f"cpl {ref}: placed but not in bom.csv")
    msgs += [f"cpl {ref}: in bom.csv but has no row" for ref in sorted(fitted - set(placed), key=natkey)]
    return msgs


def check_stamp(board: Path, pcb: Path) -> list[str]:
    files = [pcb, pcb.with_suffix(".kicad_sch"), *sorted((board / "fab").rglob("bom.csv")), *sorted((board / "fab").rglob("cpl.csv"))]
    paths = [f.relative_to(ROOT).as_posix() for f in files if f.exists()]
    stamp = board / "fab" / "jlcpcb" / "board_commit.txt"
    if not stamp.exists():
        return ["gerbers: no board_commit.txt, so their age is not known"]
    got, want = stamp.read_text().strip(), _git("log", "-1", "--format=%h", "--abbrev=7", "--", *paths)
    msgs = [f"gerbers: made from {got}, the design last changed in {want}"] if got != want else []
    if _git("status", "--porcelain", "--", *paths):
        msgs.append("gerbers: design files have uncommitted changes")
    return msgs


def check_board(board: Path, tol: float) -> tuple[list[str], list[str], list[str]]:
    """(new differences, known ones, fitted parts with no LCSC number in the schematic) of one board folder."""
    jlc = board / "fab" / "jlcpcb"
    pcb = next((board / "kicad").glob("*.kicad_pcb"))
    parts = read_parts((board / "kicad" / "netlist.md").read_text(encoding="utf-8"))
    text = pcb.read_text(encoding="utf-8")
    msgs, fitted = check_bom(parts, _rows(jlc / "bom.csv"), set(parse_footprints(text)) - set(parts))
    msgs += check_cpl(text, _rows(jlc / "cpl.csv"), fitted, tol)
    msgs += check_stamp(board, pcb)
    kfile = jlc / "fab_check.json"
    known = json.loads(kfile.read_text(encoding="utf-8"))["known"] if kfile.exists() else {}
    new, old, used = [], [], set()
    for m in msgs:
        k = next((k for k in known if m.startswith(k)), None)
        if k is None:
            new.append(m)
        else:
            used.add(k)
            old.append(f"{m} (known: {known[k]})")
    new += [f"fab_check.json: \"{k}\" no longer occurs, remove it" for k in known if k not in used]
    return new, old, sorted((r for r in fitted if r in parts and not parts[r]["lcsc"]), key=natkey)


def main(a: argparse.Namespace, rec) -> int:
    have = sorted(p.name for p in (ROOT / "designs").iterdir() if p.is_dir() and p.name not in ARCHIVED)
    if bad := [d for d in a.designs if d not in have]:
        print(f"fab_check: no such design (or archived): {', '.join(bad)}; there are {', '.join(have)}", file=sys.stderr)
        return 2
    n_boards = n_new = n_known = 0
    for design in a.designs or have:
        for bom in sorted((ROOT / "designs" / design).glob("*/fab/jlcpcb/bom.csv")):
            board = bom.parents[2]
            if not (bom.parent / "cpl.csv").exists() or not (board / "kicad" / "netlist.md").exists():
                continue
            new, old, blind = check_board(board, a.tolerance)
            n_boards, n_new, n_known = n_boards + 1, n_new + len(new), n_known + len(old)
            print(f"{design}/{board.name}: " + (f"{len(new)} to look at" if new else "ok") + (f", {len(old)} known" if old else ""))
            for m in new:
                print(f"  DIFFERS {m}")
            if blind:
                print(f"  not compared: {len(blind)} parts with no LCSC number in the schematic: {' '.join(blind)}")
            if a.known:
                for m in old:
                    print(f"  known   {m}")
    rec.work.update({"boards": n_boards, "new": n_new, "known": n_known})
    return 1 if n_new or (a.strict and n_known) else 0


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        sys.exit(main(_ARGS, rec))
