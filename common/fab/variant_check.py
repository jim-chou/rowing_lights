"""Check that design variants differ from their base only where they say they do.

    python common/fab/variant_check.py                    # every design, files as they are on disk
    python common/fab/variant_check.py designs/RowKraft   # one design
    python common/fab/variant_check.py --staged           # the files staged in git (the pre-commit hook uses this)

Two kinds of variant, both declared in a board's board.json (designs/README.md, "Variants"):

  Board variant: a board folder whose board.json has
      "variant_of": {"board": "combined", "base_commit": "<commit>", "differs": {"refs": [...], "nets": [...]}}
    It is compared with its base board, a sibling folder in the same design:
      - parts in netlist.md: value, footprint and each pin's net, for every ref not in differs.refs;
      - nets in netlist.md: the pins of every net not in differs.nets, leaving out pins of refs in differs.refs;
      - footprints in the .kicad_pcb: library footprint, side, position and rotation, for every ref not in
        differs.refs. Tracks, zones and text are not compared.
    It also warns, without failing, when the base's netlist.md or board has changed since base_commit: port
    the change to the variant, then set base_commit to the commit ported from.

  Build: one board, several parts lists for the same gerbers, in board.json "builds". A build with
      "variant_of": "<base build>", "differs": [refs]
    has its bom.csv compared with the base build's, row by row per ref: every column but Designator and Qty must
    match for the refs not in differs, and both must list the same refs. Both files need the same columns.
    The build that matches the schematic (the one other builds are variants of) must list exactly the parts in
    netlist.md; it may also list a footprint that is on the board with no schematic symbol (such as the holes
    for an optional part). A part a build leaves out keeps its row, with Qty 0.

Reads files only, and runs git for --staged and for the base_commit warning. Exit code 0 when everything
matches (warnings allowed), 1 when something differs, 2 when a file is missing or cannot be read.
"""
import argparse
import os
import sys

VERSION = "0.1.3"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("designs", metavar="DESIGN", nargs="*",
                    help="design folder(s) or name(s) to check (default: all designs)")
    ap.add_argument("--staged", action="store_true",
                    help="read files from the git index instead of the working tree")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import csv
import io
import json
import re
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]


class Files:
    """Reads repository files from the working tree, or from the git index with staged=True."""

    def __init__(self, staged):
        self.staged = staged

    def git(self, *args):
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, encoding="utf-8")

    def read(self, path):
        path = str(PurePosixPath(path))
        if self.staged:
            r = self.git("show", f":{path}")
            return r.stdout if r.returncode == 0 else None
        p = ROOT / path
        return p.read_text(encoding="utf-8") if p.is_file() else None

    def board_jsons(self, design=None):
        """designs/<design>/<board>/board.json paths, for one design or for all."""
        if self.staged:
            found = [PurePosixPath(p) for p in self.git("ls-files", "--", "designs/*/*/board.json").stdout.split()]
        else:
            found = [PurePosixPath(p.relative_to(ROOT).as_posix()) for p in (ROOT / "designs").glob("*/*/board.json")]
        return sorted(p for p in found if len(p.parts) == 4 and (design is None or p.parts[1] == design))

    def changed_since(self, commit, paths):
        args = ["diff", "--quiet"] + (["--cached"] if self.staged else []) + [commit, "--"] + [str(p) for p in paths]
        return self.git(*args).returncode == 1


class Problems:
    def __init__(self):
        self.errors, self.warnings, self.missing = [], [], []

    def report(self):
        for kind, items in (("MISSING", self.missing), ("DIFFERS", self.errors), ("warning", self.warnings)):
            for m in items:
                print(f"{kind}: {m}")
        return 2 if self.missing else 1 if self.errors else 0


def natkey(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]


def parse_netlist(text):
    """netlist.md -> ({ref: (value, footprint, pins)}, {net: set of 'REF.PIN'})."""
    parts, nets, ref = {}, {}, None
    for line in text.splitlines():
        if m := re.match(r"- \*\*(\S+)\*\* · (.*) · `([^`]*)`( · DNP)?$", line):
            ref = m.group(1)
            parts[ref] = [m.group(2) + (m.group(4) or ""), m.group(3), ""]   # not fitted (DNP) counts as another value
        elif ref and (m := re.match(r"\s+- pins: (.*)$", line)):
            parts[ref][2] = m.group(1)
        elif m := re.match(r"- \*\*(.+?)\*\* \(\d+\): (.*)$", line):
            ref = None
            nets[m.group(1)] = {re.sub(r" \(.*\)$", "", p.strip()) for p in m.group(2).split(", ")}
    return {k: tuple(v) for k, v in parts.items()}, nets


def parse_footprints(text):
    """.kicad_pcb -> {ref: (library footprint, side, x, y, rotation)}. Reads the text only."""
    out = {}
    for block in re.split(r"\n\t\(footprint ", text)[1:]:
        fpid = re.match(r'"([^"]*)"', block)
        layer = re.search(r'\n\t\t\(layer "([^"]*)"\)', block)
        at = re.search(r"\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)", block)
        ref = re.search(r'\(property "Reference" "([^"]*)"', block)
        if fpid and ref and at:
            out[ref.group(1)] = (fpid.group(1), layer.group(1) if layer else "?",
                                 float(at.group(1)), float(at.group(2)), float(at.group(3) or 0))
    return out


def parse_bom(text):
    """bom.csv -> (columns, {ref: tuple of the row without Designator and Qty})."""
    rows = list(csv.reader(io.StringIO(text)))
    head = rows[0]
    di = head.index("Designator")
    keep = [i for i, h in enumerate(head) if h not in ("Designator", "Qty")]
    out = {}
    for r in rows[1:]:
        if not any(r):
            continue
        for ref in re.split(r"[\s,]+", r[di].strip()):
            out[ref] = tuple(r[i] for i in keep)
    return head, out


def board_files(files, folder, board, probs):
    """netlist.md and .kicad_pcb text of a board folder, from its board.json "kicad" entry."""
    pro = board.get("kicad")
    if not pro:
        probs.missing.append(f"{folder}/board.json has no \"kicad\" entry")
        return None, None
    kdir = PurePosixPath(folder, pro).parent
    net = files.read(kdir / "netlist.md")
    pcb = files.read(PurePosixPath(folder, pro).with_suffix(".kicad_pcb"))
    for name, text in (("netlist.md", net), (PurePosixPath(pro).with_suffix(".kicad_pcb").name, pcb)):
        if text is None:
            probs.missing.append(f"{kdir}/{name}")
    return net, pcb


def check_board_variant(files, folder, board, probs):
    v = board["variant_of"]
    base_folder = folder.parent / v["board"]
    base_text = files.read(base_folder / "board.json")
    if base_text is None:
        probs.missing.append(f"{base_folder}/board.json (base of {folder})")
        return
    base = json.loads(base_text)
    allowed_refs = set(v.get("differs", {}).get("refs", []))
    allowed_nets = set(v.get("differs", {}).get("nets", []))
    net_v, pcb_v = board_files(files, folder, board, probs)
    net_b, pcb_b = board_files(files, base_folder, base, probs)
    if None in (net_v, pcb_v, net_b, pcb_b):
        return
    name = f"{folder.name} vs {base_folder.name}"

    (parts_v, nets_v), (parts_b, nets_b) = parse_netlist(net_v), parse_netlist(net_b)
    for ref in sorted(set(parts_v) | set(parts_b), key=natkey):
        if ref in allowed_refs:
            continue
        a, b = parts_v.get(ref), parts_b.get(ref)
        if a != b:
            what = "only in the base" if a is None else "only in the variant" if b is None else \
                ", ".join(k for k, x, y in zip(("value", "footprint", "pins"), a, b) if x != y)
            probs.errors.append(f"{name}: part {ref} differs ({what}) and is not in differs.refs")
    drop = lambda pins: {p for p in pins if p.split(".")[0] not in allowed_refs}
    for net in sorted(set(nets_v) | set(nets_b), key=natkey):
        if net in allowed_nets:
            continue
        a, b = drop(nets_v.get(net, set())), drop(nets_b.get(net, set()))
        if a != b:
            extra = sorted(a - b, key=natkey)
            gone = sorted(b - a, key=natkey)
            probs.errors.append(f"{name}: net {net} differs (variant adds {', '.join(extra) or 'nothing'}; "
                                f"lacks {', '.join(gone) or 'nothing'}) and is not in differs.nets")

    fp_v, fp_b = parse_footprints(pcb_v), parse_footprints(pcb_b)
    for ref in sorted(set(fp_v) | set(fp_b), key=natkey):
        if ref in allowed_refs:
            continue
        a, b = fp_v.get(ref), fp_b.get(ref)
        if a is None or b is None:
            probs.errors.append(f"{name}: footprint {ref} only in the {'base' if a is None else 'variant'} board")
        elif a[:2] != b[:2] or any(abs(x - y) > 1e-4 for x, y in zip(a[2:], b[2:])):
            probs.errors.append(f"{name}: footprint {ref} moved or changed on the board "
                                f"({b[0]} {b[1]} {b[2]:g},{b[3]:g} {b[4]:g} deg -> {a[0]} {a[1]} {a[2]:g},{a[3]:g} {a[4]:g} deg)")

    commit = v.get("base_commit")
    if not commit:
        probs.warnings.append(f"{name}: no base_commit in variant_of")
    else:
        pro = PurePosixPath(base_folder, base["kicad"])
        watched = [pro.parent / "netlist.md", pro.with_suffix(".kicad_pcb")]
        if files.changed_since(commit, watched):
            probs.warnings.append(f"{name}: {base_folder} has changed since base_commit {commit}; port the change "
                                  f"(git diff {commit} -- {' '.join(map(str, watched))}), then update base_commit")


def check_builds(files, folder, board, probs):
    builds = {k: b for k, b in board.get("builds", {}).items() if isinstance(b, dict)}
    for key, build in builds.items():
        if "variant_of" not in build:
            continue
        base_key = build["variant_of"]
        if base_key not in builds:
            probs.missing.append(f"{folder}/board.json: build {key} is a variant of {base_key}, which is not listed")
            continue
        texts = {k: files.read(folder / builds[k]["bom"]) for k in (key, base_key)}
        for k, t in texts.items():
            if t is None:
                probs.missing.append(f"{folder}/{builds[k]['bom']}")
        if None in texts.values():
            continue
        (head_v, rows_v), (head_b, rows_b) = parse_bom(texts[key]), parse_bom(texts[base_key])
        name = f"{folder.name} build {key} vs {base_key}"
        if head_v != head_b:
            probs.errors.append(f"{name}: the two bom.csv files have different columns")
            continue
        allowed = set(build.get("differs", []))
        for ref in sorted(set(rows_v) | set(rows_b), key=natkey):
            if ref not in rows_v or ref not in rows_b:
                probs.errors.append(f"{name}: {ref} is only in {'the base' if ref not in rows_v else 'this build'}")
            elif ref not in allowed and rows_v[ref] != rows_b[ref]:
                cols = [h for h in head_v if h not in ("Designator", "Qty")]
                diff = [c for c, x, y in zip(cols, rows_v[ref], rows_b[ref]) if x != y]
                probs.errors.append(f"{name}: {ref} differs in {', '.join(diff)} and is not in differs")
        # the base build matches the schematic
        net, pcb = board_files(files, folder, board, probs)
        if net is not None:
            parts, _ = parse_netlist(net)
            board_only = set(parse_footprints(pcb or "")) - set(parts)
            if set(rows_b) - board_only != set(parts):
                odd = sorted((set(rows_b) - board_only) ^ set(parts), key=natkey)
                probs.errors.append(f"{folder.name} build {base_key}: bom.csv and netlist.md list different parts "
                                    f"({', '.join(odd)})")


def main(designs=(), staged=False, rec=None):
    files = Files(staged)
    names = [Path(a).resolve().name for a in designs]
    probs, checked = Problems(), 0
    for bj in files.board_jsons():
        if names and bj.parts[1] not in names:
            continue
        board = json.loads(files.read(bj))
        if board.get("archived"):          # archived boards are not kept up (AGENTS.md)
            continue
        if "variant_of" in board:
            check_board_variant(files, bj.parent, board, probs)
            checked += 1
        if any(isinstance(b, dict) and "variant_of" in b for b in board.get("builds", {}).values()):
            check_builds(files, bj.parent, board, probs)
            checked += 1
    if rec is not None:
        rec.work["staged"] = staged
        rec.work["checked_boards"] = checked
    code = probs.report()
    if code == 0:
        print(f"variant_check: {checked} variant board{'s' if checked != 1 else ''} checked, all as declared"
              + (f" ({len(probs.warnings)} warning{'s' if len(probs.warnings) != 1 else ''})" if probs.warnings else ""))
    return code


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        sys.exit(main(_ARGS.designs, _ARGS.staged, rec))
