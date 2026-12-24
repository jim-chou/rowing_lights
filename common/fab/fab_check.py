"""Check each board's fab files against its board and netlist, so that no AI review has to.

    python common/fab/fab_check.py                      every design but the archived ones
    python common/fab/fab_check.py d18650 updatedSimple  only these designs
    python common/fab/fab_check.py --strict             exit 1 on known differences too

For every designs/<design>/<board>/ with a kicad/netlist.md and a fab/jlcpcb/ folder it compares:
  bom.csv     each part against netlist.md: LCSC and MPN where both files give one, the footprint's name, listed
              parts that do not exist, parts with an LCSC number that are not listed, parts marked DNP that are
              still listed, and a part listed twice
  cpl.csv     each row against the .kicad_pcb: the part exists, is on that side, and sits within --tolerance of
              the footprint's origin, or for a through-hole footprint of the middle of its pads, or where JLCPCB's
              own pads fit the board's; every placed part is in bom.csv, and every bom.csv part has a row
  rotations   each IC, connector and polarized part (every part but resistors, plain capacitors, inductors,
              fuses, thermistors and switches): JLCPCB's library pads, placed as cpl.csv says, against the board's
              pads, by pad number. The pads are in jlc_footprints.json, beside this script; for a part they are
              not known for, the file holds the rotation confirmed in JLCPCB's preview. A part in neither list is
              reported as not confirmed: look at it in the preview, then add it to the file
  optics      board.json's optics.leds, the LED positions the brightness models read, against cpl.csv
  gerbers     fab/jlcpcb/board_commit.txt against the last commit that changed a design file
              (the same rule as fab_outputs.py --check), and the zip's name: fab/jlcpcb/ holds one zip, called
              <design>_<board>_gerbers.zip (gerbers_name.py)

Values are NOT compared. The frame of cpl.csv (the sheet's or the drill/place origin's) is found per board: the one that fits more parts.

A folder fab/jlcpcb/<build>/ with its own bom.csv and cpl.csv (the same board with other parts fitted) is checked the
same way, with its own fab_check.json. It has no gerbers of its own: those in fab/jlcpcb/ are the board's.

A difference that is meant goes in fab/jlcpcb/fab_check.json: {"known": {"<message's start>": "<reason>"}}. It is then
only counted (--known prints it), and reported as stale when it no longer occurs.

A listed part whose schematic symbol has no LCSC number cannot be compared: those are named as "not compared".

Reads files only, and runs git. Exit code 0 when nothing new differs, 1 when something does, 2 for a bad argument.
"""
import argparse
import os
import sys

VERSION = "0.5.1"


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
from gerbers_name import gerbers_name  # noqa: E402
from variant_check import natkey, parse_footprints  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
ARCHIVED = {"preliminary", "powerOnly"}
ARCHIVED_BOARDS = {"RowKraft/combined_shortusbc"}
JLC = Path(__file__).resolve().with_name("jlc_footprints.json")
NOT_POLARIZED = {"R", "C", "L", "F", "FB", "RT", "TH", "SW"}  # unless a capacitor's footprint is CP_...
PAD_TOL = 0.25    # mm, JLCPCB's pads as a whole against the board's
LAND_TOL = 0.65   # mm, one pad's centre against the board's: land patterns differ in length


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


def board_pads(pcb: str) -> dict[str, list[tuple[str, float, float]]]:
    """.kicad_pcb -> {ref: [(pad number, x, y in sheet coordinates)]}, numbered pads only."""
    out = {}
    for block in re.split(r"\n\t\(footprint ", pcb)[1:]:
        at = re.search(r"\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)", block)
        ref = re.search(r'\(property "Reference" "([^"]*)"', block)
        if not (at and ref):
            continue
        x0, y0, a = float(at.group(1)), float(at.group(2)), math.radians(float(at.group(3) or 0))
        out[ref.group(1)] = [
            (n, x0 + float(x) * math.cos(a) + float(y) * math.sin(a), y0 - float(x) * math.sin(a) + float(y) * math.cos(a))
            for n, x, y in re.findall(r'\n\t\t\(pad "([^"]+)" [^\n]*\n\t\t\t\(at ([-\d.]+) ([-\d.]+)', block)]
    return out


def fit(lib: list[tuple[str, float, float]], pads: list[tuple[str, float, float]], at: tuple[float, float], rot: float,
        bottom: bool) -> tuple[float, float, float]:
    """(dx, dy, worst): how far the library's pads, placed at `at` and turned by rot, sit from the board's pads of the
    same number (y down), and the largest distance left for one pad once that shift is taken out."""
    a = math.radians(rot)
    placed = []
    for n, x, y in lib:
        px, py = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        placed.append((n, at[0] + (-px if bottom else px), at[1] - py))
    count = lambda ps, n: sum(p[0] == n for p in ps)  # noqa: E731
    once = [(p, q) for p in placed for q in pads if p[0] == q[0] and count(lib, p[0]) == count(pads, p[0]) == 1]
    if len(once) < 2:
        raise ValueError("fewer than two pad numbers in common")
    dx = sum(p[1] - q[1] for p, q in once) / len(once)
    dy = sum(p[2] - q[2] for p, q in once) / len(once)
    worst = max(min(math.hypot(x - dx - q[1], y - dy - q[2]) for q in pads if q[0] == n) for n, x, y in placed)
    return dx, dy, worst


def check_turn(ref: str, lcsc: str, fp: tuple, pads: list[tuple[str, float, float]], at: tuple[float, float], rot: float,
               jlc: dict) -> tuple[str | None, bool]:
    """(message or None, whether JLCPCB's pads fit closely enough to prove the position) for one placed part."""
    name, bottom = fp[0].split(":")[-1], fp[1] != "F.Cu"
    lib, seen = jlc["pads"].get(lcsc), jlc["seen"].get(lcsc)
    if lib and name in lib.get("footprints", [name]):
        m = lib.get("map", {})
        numbered = [(m.get(n, n), x, y) for n, x, y in lib["pads"] if m.get(n, n) is not None]
        if missing := sorted({n for n, _, _ in numbered} - {p[0] for p in pads}, key=natkey):
            return f"cpl {ref}: {lcsc}'s pads {' '.join(missing)} are not on {name}: add a map to {JLC.name}", False
        try:
            fits = {k: fit(numbered, pads, at, rot + k, bottom) for k in (0, 90, 180, 270)}
        except ValueError as e:
            return f"cpl {ref}: {lcsc} cannot be compared with {name}: {e}", False
        best = min(fits, key=lambda k: fits[k][2])
        dx, dy, worst = fits[best]
        if worst > LAND_TOL:
            return f"cpl {ref}: {lcsc}'s pads do not fit {name} at any rotation ({worst:.2f} mm off at best)", False
        if best:
            return f"cpl {ref}: rotation {rot:g}, but JLCPCB's pads for {lcsc} fit the board's at {(rot + best) % 360:g}", False
        if math.hypot(dx, dy) > PAD_TOL:
            return (f"cpl {ref}: JLCPCB's pads for {lcsc} land {dx:+.2f}, {dy:+.2f} mm from the board's (y down): "
                    f"add {0 - round(dx, 2):g} to Mid X and {round(dy, 2):g} to Mid Y"), False
        return None, True
    if seen and name in seen["footprints"]:
        want = (seen["turn"] + 180 - fp[4] if bottom else seen["turn"] + fp[4]) % 360
        if abs((rot - want + 180) % 360 - 180) > 0.5:
            return f"cpl {ref}: rotation {rot:g}, but {lcsc} was confirmed at what is {want:g} here", False
        return None, False
    if re.match(r"[A-Z]+", ref + "?").group() in NOT_POLARIZED and not name.startswith("CP_"):
        return None, False
    return f"cpl {ref}: rotation not confirmed: {lcsc or 'no LCSC number'} on {name} is not in {JLC.name}", False


def check_cpl(pcb: str, cpl: list[dict[str, str]], fitted: set[str], tol: float, lcsc: dict[str, str], jlc: dict) -> list[str]:
    fps, centres, pads = parse_footprints(pcb), pad_centres(pcb), board_pads(pcb)
    m = re.search(r"\(aux_axis_origin ([-\d.]+) ([-\d.]+)\)", pcb)
    origins = [(0.0, 0.0)] + ([(float(m.group(1)), float(m.group(2)))] if m else [])
    msgs, placed = [], {}
    for r in cpl:
        ref = r["Designator"].strip()
        if ref in placed:
            msgs.append(f"cpl {ref}: listed twice")
        placed[ref] = (float(r["Mid X"].removesuffix("mm")), -float(r["Mid Y"].removesuffix("mm")), r["Layer"].strip().lower(),
                       float(r["Rotation"]))

    def off(ref, o):
        x, y = placed[ref][:2]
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
        turn, proven = check_turn(ref, lcsc.get(ref, ""), fps[ref], pads[ref], (placed[ref][0] + origin[0], placed[ref][1] + origin[1]),
                                  placed[ref][3], jlc)
        if turn:
            msgs.append(turn)
        if min(max(abs(dx), abs(dy)), at_pads) > tol + 1e-6 and not proven:
            msgs.append(f"cpl {ref}: {dx:+.2f}, {dy:+.2f} mm from the footprint's origin (y down)")
        if ref not in fitted:
            msgs.append(f"cpl {ref}: placed but not in bom.csv")
    msgs += [f"cpl {ref}: in bom.csv but has no row" for ref in sorted(fitted - set(placed), key=natkey)]
    return msgs


def check_optics(board: Path, cpl: list[dict[str, str]]) -> list[str]:
    """board.json's optics.leds, positions by colour from the drill origin (y down), against the rows of optics.refs in cpl.csv.
    A colour with no positions listed is not modelled, and is skipped."""
    file = board / "board.json"
    optics = json.loads(file.read_text(encoding="utf-8")).get("optics", {}) if file.exists() else {}
    at = {r["Designator"].strip(): (round(float(r["Mid X"].removesuffix("mm")), 2), round(-float(r["Mid Y"].removesuffix("mm")), 2)) for r in cpl}
    msgs = []
    for colour, leds in optics.get("leds", {}).items():
        refs = [r for k, v in optics.get("refs", {}).items() if k == colour or k.startswith(colour + "_") for r in v if r in at]
        listed = {(round(x, 2), round(y, 2)) for x, y in leds}
        if not listed or not refs:
            continue
        msgs += [f"optics {ref}: at {at[ref][0]:g}, {at[ref][1]:g} in cpl.csv, not in board.json's {colour} list" for ref in refs if at[ref] not in listed]
        msgs += [f"optics {colour}: board.json lists {x:g}, {y:g}, where cpl.csv has no such LED" for x, y in sorted(listed - {at[r] for r in refs})]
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


def check_zip(board: Path) -> list[str]:
    want, got = gerbers_name(board), sorted(p.name for p in (board / "fab" / "jlcpcb").glob("*.zip"))
    msgs = [] if want in got else [f"gerbers: no {want} in fab/jlcpcb/"]
    return msgs + [f"gerbers: {n} in fab/jlcpcb/, expected only {want}" for n in got if n != want]


def check_board(board: Path, tol: float, data: dict, build: str = "") -> tuple[list[str], list[str], list[str]]:
    """(new differences, known ones, fitted parts with no LCSC number in the schematic) of one board folder, or of one
    build's files in fab/jlcpcb/<build>/."""
    jlc = board / "fab" / "jlcpcb" / build
    pcb = next((board / "kicad").glob("*.kicad_pcb"))
    parts = read_parts((board / "kicad" / "netlist.md").read_text(encoding="utf-8"))
    text = pcb.read_text(encoding="utf-8")
    bom = _rows(jlc / "bom.csv")
    lcsc = {x: (r.get("JLCPCB Part #") or "").strip() for r in bom for x in re.split(r"[\s,]+", r["Designator"].strip())}
    msgs, fitted = check_bom(parts, bom, set(parse_footprints(text)) - set(parts))
    cpl = _rows(jlc / "cpl.csv")
    msgs += check_cpl(text, cpl, fitted, tol, lcsc, data)
    if not build:
        msgs += check_optics(board, cpl)
        msgs += check_zip(board)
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
    data = json.loads(JLC.read_text(encoding="utf-8"))
    n_boards = n_new = n_known = 0
    for design in a.designs or have:
        for bom in sorted((ROOT / "designs" / design).glob("*/fab/jlcpcb/bom.csv")):
            board = bom.parents[2]
            if f"{design}/{board.name}" in ARCHIVED_BOARDS:
                continue
            if not (bom.parent / "cpl.csv").exists() or not (board / "kicad" / "netlist.md").exists():
                continue
            builds = sorted(p.parent.name for p in bom.parent.glob("*/bom.csv") if (p.parent / "cpl.csv").exists())
            for build in ["", *builds]:
                name = f"{design}/{board.name} {build}".rstrip()
                new, old, blind = check_board(board, a.tolerance, data, build)
                n_boards, n_new, n_known = n_boards + 1, n_new + len(new), n_known + len(old)
                print(f"{name}: " + (f"{len(new)} to look at" if new else "ok") + (f", {len(old)} known" if old else ""))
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
