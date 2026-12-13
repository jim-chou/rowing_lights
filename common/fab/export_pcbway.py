"""Export a board's PCBWay files (gerbers.zip, bom.csv, positions.csv, netlist.ipc) for its fab/pcbway/ folder.

Runs the PCBWay Fabrication Toolkit plugin's own export code with KiCad's Python,
without the GUI. It reads the board and never saves it.

Two things differ from the plugin's own output:
  - the User.Comments gerber is left out of gerbers.zip (it holds notes outside the outline);
  - positions.csv keeps only the parts that are in bom.csv, so the fiducials are dropped
    (the test pads are already excluded from position files in the board).

Usage:  "C:/Program Files/KiCad/10.0/bin/python.exe" -I common/fab/export_pcbway.py PLUGIN_DIR BOARD OUT_DIR
  PLUGIN_DIR  .../KiCad/10.0/3rdparty/plugins/com_github_pcbway_PCBWay-Fabrication-Toolkit-for-KiCad
  BOARD       for example designs/preliminary/combined/kicad/boatlight.kicad_pcb
  OUT_DIR     a scratch folder (it is deleted first); copy the four files into the board's fab/pcbway/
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
    ap.add_argument("plugin_dir", metavar="PLUGIN_DIR", help="path to the PCBWay Fabrication Toolkit plugin folder")
    ap.add_argument("board", metavar="BOARD", help="path to the .kicad_pcb file")
    ap.add_argument("out_dir", metavar="OUT_DIR", help="scratch output folder (deleted first)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import csv, importlib.util, shutil, types
import pcbnew


def main(plug, board_path, out, rec=None):
    if rec is not None:
        rec.add_file(board_path)
        rec.phase("load")
    pkg = types.ModuleType("pcbwaytk"); pkg.__path__ = [plug]; sys.modules["pcbwaytk"] = pkg
    for name in ("config", "utils", "process"):
        spec = importlib.util.spec_from_file_location(f"pcbwaytk.{name}", os.path.join(plug, name + ".py"))
        m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
    board = pcbnew.LoadBoard(board_path)
    pcbnew.GetBoard = lambda: board
    P = sys.modules["pcbwaytk.process"].PCBWayProcess()
    if os.path.exists(out): shutil.rmtree(out)
    g = os.path.join(out, "gerber"); os.makedirs(g)
    if rec is not None:
        rec.phase("export")
    P.get_gerber_file(g); P.get_netlist_file(out); P.get_components_file(out)
    if rec is not None:
        rec.phase("package")
    for f in os.listdir(g):
        if "User_Comments" in f: os.remove(os.path.join(g, f))
    shutil.make_archive(os.path.join(out, "gerbers"), "zip", g); shutil.rmtree(g)
    b = P.get_basename()
    for src, dst in ((b + "_bom.csv", "bom.csv"), (b + "_positions.csv", "positions.csv"), (b + "_netlist.ipc", "netlist.ipc")):
        os.replace(os.path.join(out, src), os.path.join(out, dst))
    with open(os.path.join(out, "bom.csv"), newline="", encoding="utf-8-sig") as f:
        in_bom = {d.strip() for r in csv.DictReader(f) for d in r["Designator"].split(",")}
    pos = os.path.join(out, "positions.csv")
    with open(pos, "rb") as f: lines = f.read().splitlines(keepends=True)
    keep = [lines[0]] + [l for l in lines[1:] if l.split(b",")[4].decode() in in_bom]
    with open(pos, "wb") as f: f.writelines(keep)
    if rec is not None:
        rec.work["bom_parts"] = len(in_bom)
        rec.work["positions_rows"] = len(keep) - 1
    print(P.get_gerber_parameter()); print(sorted(os.listdir(out)))


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.plugin_dir, _ARGS.board, _ARGS.out_dir, rec)
