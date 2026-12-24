"""RETIRED 2026-12-12 (RowKraft RR-6): the KiCad files were converted to KiCad 10 and are now the source. This script
refuses to run, because it would overwrite them and the hand-finished bom.csv. Kept as the record of how the first
version was made.

Generate the RowKraft Beacon reverse-engineered KiCad project (schematic, footprints, routed board, fab files).

    FREEROUTING_JAR=/path/to/freerouting.jar python designs/RowKraft/gen/build.py

Writes designs/RowKraft/combined/kicad/ (project, RowKraft.pretty, schematic.pdf, board_top.svg, board_bottom.svg)
and designs/RowKraft/combined/fab/ (RowKraft_combined_gerbers.zip, bom.csv, drc_report.txt). It replaces those files: the project is
generated, so change this script, not the KiCad files. Positions are scaled from photographs of a real board onto
the measured 55 x 109 mm outline. Needs what common/fab/kgen.py lists. Takes no other arguments.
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
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)
    with perflog.run(__file__, VERSION):
        sys.exit("retired 2026-12-12: designs/RowKraft/combined/kicad is now the source (see --help)")

from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'common' / 'fab'))
from kgen import *  # noqa: E402

NAME = 'RowKraft'
OUT = str(HERE.parent / 'combined' / 'kicad')
JAR = os.environ.get('FREEROUTING_JAR') or sys.exit('set FREEROUTING_JAR to a Freerouting jar (see --help)')
W, H = 55.0, 109.0                  # measured on a real board (designs/d18650/design.json constraints.board)
CX = W / 2
LIB = OUT + '/RowKraft.pretty'
os.makedirs(LIB, exist_ok=True)

# ---------------------------------------------------------------- custom footprints
switch_footprint(LIB + '/SW_Vsize_Flat_Bottom.kicad_mod', spare_holes=True, silk_labels=False)
footprint_file(LIB + '/LiPo_603450_WirePads.kicad_mod', 'LiPo_603450_WirePads',
  '603450 1000 mAh Li-polymer pouch cell with PCM on the bottom side, flying leads to two wire pads, held by a wire strap through two holes. Drawn as viewed from the top side. Origin = midpoint of wire pads.',
  '\n'.join([gtext('reference', 'REF**', 0, 30, 'B.Fab', 1.0, True), gtext('value', 'VAL', 0, 33, 'B.Fab', 1.0, True),
    th('1', -5.08, 0, 2.6, 1.3), th('2', 5.08, 0, 2.6, 1.3),
    th('', -20.14, 20.85, 1.9, 1.0), th('', 20.14, 20.85, 1.9, 1.0),
    grect(-17.0, 6.3, 17.0, 57.5, 'B.Fab'), gline(-20.14, 20.85, 20.14, 20.85, 'B.Fab'),
    gtext('user', '+', -2.5, 0, 'F.SilkS', 1.5), gtext('user', '-', 2.5, 0, 'F.SilkS', 1.5),
    gtext('user', 'RED', -9.5, 0, 'B.SilkS', 1.3, True), gtext('user', 'BLACK', 11.5, 0, 'B.SilkS', 1.3, True)]))

# ---------------------------------------------------------------- parts / nets
R_FP = 'Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal'
LED_FP = 'LED_THT:LED_D5.0mm_Clear'
P = {}
def add(ref, lib_id, value, fp, conn, **fields): P[ref] = dict(lib_id=lib_id, value=value, fp=fp, conn=conn, fields=fields)
add('J1', 'Connector:USB_B', 'USB-B', 'Connector_USB:USB_B_OST_USB-B1HSxx_Horizontal', {'1': 'VBUS', '2': None, '3': None, '4': 'GND', '5': 'GND'},
    MPN='897-43-004-90-000000', Manufacturer='Mill-Max', Distributor='Digi-Key ED90064-ND', LCSC='C3197714')
add('U1', 'Battery_Management:MCP73831-2-OT', 'MCP73831T-2ACI/OT', 'Package_TO_SOT_SMD:SOT-23-5', {'1': 'STAT', '2': 'GND', '3': 'VBAT', '4': 'VBUS', '5': 'PROG'},
    MPN='MCP73831T-2ACI/OT', Manufacturer='Microchip')
add('C1', 'Device:C_Polarized', '10uF 25V', 'Capacitor_THT:CP_Radial_D5.0mm_P2.50mm', {'1': 'VBUS', '2': 'GND'})
add('C2', 'Device:C_Polarized', '10uF 25V', 'Capacitor_THT:CP_Radial_D5.0mm_P2.50mm', {'1': 'VBAT', '2': 'GND'})
add('R1', 'Device:R', '27R', R_FP, {'1': 'VSW', '2': 'GRN_A'})
add('R2', 'Device:R', '15R', R_FP, {'1': 'VSW', '2': 'RED_A'})
add('R3', 'Device:R', '3k3', R_FP, {'1': 'VBUS', '2': 'CHG_A'})
add('R4', 'Device:R', '2k0', R_FP, {'1': 'PROG', '2': 'GND'})
for i in range(1, 7):  add('D%d' % i, 'Device:LED', 'Green straw-hat', LED_FP, {'1': 'GND', '2': 'GRN_A'})
for i in range(7, 13): add('D%d' % i, 'Device:LED', 'Red straw-hat', LED_FP, {'1': 'GND', '2': 'RED_A'})
add('D13', 'Device:LED', 'Yellow 5mm, charging', 'LED_THT:LED_D5.0mm', {'1': 'STAT', '2': 'CHG_A'})
add('SW1', 'Switch:SW_SPDT', 'V-154-1C25', 'RowKraft:SW_Vsize_Flat_Bottom', {'1': 'VSW', '2': 'VBAT', '3': None},
    MPN='V-154-1C25', Manufacturer='Omron', Distributor='Digi-Key Z4619-ND', LCSC='C5123508', Alternate='D2VW-5L3-1HS (IP67 sealed, same mounting)')
add('BT1', 'Device:Battery_Cell', '603450 LiPo 1000mAh +PCM', 'RowKraft:LiPo_603450_WirePads', {'1': 'VBAT', '2': 'GND'})

# ---------------------------------------------------------------- schematic
s = Sch(NAME, 'RowKraft Beacon bow light - reverse engineered', 'A (c.2012 board)', 'A3', 'Traced from photographs; see README for confidence levels')
pos = {'J1': (40, 60), 'C1': (70, 60), 'U1': (105, 60), 'R4': (85, 85), 'R3': (135, 45), 'D13': (150, 60), 'C2': (140, 85),
       'BT1': (170, 80), 'SW1': (200, 60), 'R1': (235, 50), 'R2': (235, 150)}
for i in range(6): pos['D%d' % (i + 1)] = (265 + 22 * i, 60); pos['D%d' % (i + 7)] = (265 + 22 * i, 160)
for ref, d in P.items(): s.part(ref, d['lib_id'], *pos[ref], d['value'], d['fp'], d['conn'], d['fields'])
s.text('USB 5 V charging input (data pins unused)', 25, 35); s.text('MCP73831 single-cell Li-ion charger\\nPROG 2k0 = 500 mA.  STAT low while charging -> D13 on', 90, 35)
s.text('Lever switch pressed by the lid, in series with the LED rails', 190, 40)
s.text('STARBOARD - 6 x green on the battery face (B.Cu), one shared 27R resistor', 235, 35)
s.text('PORT - 6 x red on the USB face (F.Cu), one shared 15R resistor', 235, 135)
s.text('Same-named labels are connected.  Net names: VBUS, VBAT, VSW (switched battery), GND, PROG, STAT, CHG_A, GRN_A, RED_A', 25, 200)
s.write(OUT + '/%s.kicad_sch' % NAME)

# ---------------------------------------------------------------- pcb (mm from the top-left corner, seen from the USB face)
p = Pcb(W, H)
def place(ref, **kw):
    d = P[ref]; lib, name = d['fp'].split(':')
    if lib == NAME: lib = LIB
    return p.fp(ref, d['value'], lib, name, {k: v for k, v in d['conn'].items() if v}, fields=d['fields'], **kw)
place('J1', rot=90, x=27.9 - 1.25, y=15.77 - 16.5 + 15.01)     # shell centre x 27.9, rear of shell at y 15.77
place('SW1', x=SW_ORIGIN[0], y=SW_ORIGIN[1])
place('BT1', x=CX, y=50.05)
place('U1', x=39.73, y=46.13)
place('C1', x=26.40, y=37.90); place('C2', x=37.52, y=40.28)
place('R3', x=23.77, y=42.89); place('R4', x=23.77, y=46.77)
place('R1', x=12.50, y=26.55, rot=270); place('R2', x=42.59, y=26.55, rot=270)
place('D13', center=(46.88, 4.67))
XL, XR = 7.4, W - 7.4
ROW = (26.44, 32.94, 55.68, 62.01, 84.80, 91.30)
red_top = {'D7': (XL, ROW[1]), 'D8': (XL, ROW[3]), 'D9': (XL, ROW[4]), 'D10': (XR, ROW[0]), 'D11': (XR, ROW[3]), 'D12': (XR, ROW[5])}
grn_bot = {'D1': (XL, ROW[0]), 'D2': (XL, ROW[2]), 'D3': (XL, ROW[5]), 'D4': (XR, ROW[1]), 'D5': (XR, ROW[2]), 'D6': (XR, ROW[4])}
for r, c in red_top.items(): place(r, center=c)
for r, c in grn_bot.items(): place(r, center=c, bottom=True)
p.text('RowKraft', 22.1, 68.3, 7.2, 90, thick=1.3); p.text('Beacon', 32.0, 76.1, 7.2, 90, thick=1.3)
p.text('LLC', 21.9, 43.5, 2.4, 90, thick=0.3); p.text('rowkraft.com', 38.4, 84.4, 2.0, 90, thick=0.25); p.text('(c)2012', 41.1, 88.0, 2.0, 90, thick=0.25)
p.text('Green', 15.4, 30.7, 1.9, 90, thick=0.25); p.text('Red', 39.8, 30.7, 1.9, 90, thick=0.25)
p.text('On: Charging', 42.9, 8.0, 1.3, 90, thick=0.2); p.text('Off: Complete', 51.6, 8.4, 1.3, 90, thick=0.2)
p.text('ET', 31.4, 107.5, 1.0, 0, bottom=True)
p.route(OUT, JAR)
for f in ('r.dsn', 'r.ses'): os.remove(os.path.join(OUT, f))
p.save(OUT + '/%s.kicad_pcb' % NAME)
open(OUT + '/%s.kicad_pro' % NAME, 'w').write('{\n  "meta": {"filename": "%s.kicad_pro", "version": 1}\n}\n' % NAME)
open(OUT + '/fp-lib-table', 'w').write('(fp_lib_table\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s.pretty")(options "")(descr ""))\n)\n' % (NAME, NAME))
check_and_export(OUT, NAME)
