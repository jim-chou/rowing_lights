"""Export PCBWay files (gerbers.zip, bom.csv, positions.csv, netlist.ipc) to fab/pcbway/.

Runs the PCBWay Fabrication Toolkit plugin's own export code with KiCad's Python,
without the GUI. It reads the board and never saves it.

Usage:  "C:/Program Files/KiCad/10.0/bin/python.exe" -I fab/export_pcbway.py PLUGIN_DIR BOARD OUT_DIR
  PLUGIN_DIR  .../KiCad/10.0/3rdparty/plugins/com_github_pcbway_PCBWay-Fabrication-Toolkit-for-KiCad
  BOARD       kicad_project/boatlight.kicad_pcb
  OUT_DIR     a scratch folder (it is deleted first); copy the four files into fab/pcbway/
"""
import importlib.util, os, shutil, sys, types
plug, board_path, out = sys.argv[1:4]
pkg = types.ModuleType("pcbwaytk"); pkg.__path__ = [plug]; sys.modules["pcbwaytk"] = pkg
for name in ("config", "utils", "process"):
    spec = importlib.util.spec_from_file_location(f"pcbwaytk.{name}", os.path.join(plug, name + ".py"))
    m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
import pcbnew
board = pcbnew.LoadBoard(board_path)
pcbnew.GetBoard = lambda: board
P = sys.modules["pcbwaytk.process"].PCBWayProcess()
if os.path.exists(out): shutil.rmtree(out)
g = os.path.join(out, "gerber"); os.makedirs(g)
P.get_gerber_file(g); P.get_netlist_file(out); P.get_components_file(out)
shutil.make_archive(os.path.join(out, "gerbers"), "zip", g); shutil.rmtree(g)
b = P.get_basename()
for src, dst in ((b + "_bom.csv", "bom.csv"), (b + "_positions.csv", "positions.csv"), (b + "_netlist.ipc", "netlist.ipc")):
    os.replace(os.path.join(out, src), os.path.join(out, dst))
print(P.get_gerber_parameter()); print(sorted(os.listdir(out)))
