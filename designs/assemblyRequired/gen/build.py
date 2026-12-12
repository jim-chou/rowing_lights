"""Generate the assemblyRequired KiCad project: the RowKraft pattern rebuilt for hand assembly around a protected 18650.

    FREEROUTING_JAR=/path/to/freerouting.jar python designs/assemblyRequired/gen/build.py

Writes designs/assemblyRequired/combined/kicad/ (project, assemblyRequired.pretty, schematic.pdf, board_top.svg,
board_bottom.svg) and designs/assemblyRequired/combined/fab/ (gerbers.zip, bom.csv, drc_report.txt). It replaces
those files: the project is generated, so change this script, not the KiCad files. 12 red LEDs stand on the USB
face and 12 green on the battery face, each with its own resistor. Needs what common/fab/kgen.py lists. Takes no
other arguments.
"""
import sys

if __name__ == "__main__" and {"-h", "--help"} & set(sys.argv[1:]):
    print(__doc__)
    sys.exit()
if __name__ == "__main__" and sys.argv[1:]:
    sys.exit(f"unknown arguments: {' '.join(sys.argv[1:])} (see --help)")

import os
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'common' / 'fab'))
from kgen import *  # noqa: E402

NAME = 'assemblyRequired'
OUT = str(HERE.parent / 'combined' / 'kicad')
JAR = os.environ.get('FREEROUTING_JAR') or sys.exit('set FREEROUTING_JAR to a Freerouting jar (see --help)')
W, H = 55.0, 109.0                  # same outline as the RowKraft board and d18650
CX = W / 2
LIB = OUT + '/assemblyRequired.pretty'
os.makedirs(LIB, exist_ok=True)

HX0, HX1, HY0, HY1 = CX - 10.4, CX + 10.4, 31.4, 108.6     # Keystone 1043P body keep-out on the battery face
HPIN = 35.82                                                # half pin spacing (71.64 mm) - VERIFY against Keystone drawing
HYC = (HY0 + HY1) / 2
# ---------------------------------------------------------------- custom footprints
switch_footprint(LIB + '/SW_Vsize_Flat_Bottom.kicad_mod', spare_holes=False, silk_labels=True)
footprint_file(LIB + '/BatteryHolder_Keystone_1043P_Bottom.kicad_mod', 'BatteryHolder_Keystone_1043P_Bottom',
  'Keystone 1043P through-hole holder for one PROTECTED 18650 (about 69-70 mm), mounted on the bottom side. Pin spacing 71.64 mm and hole size are from distributor listings and MUST be checked against the Keystone drawing. Extra wire pads allow any flying-lead holder. Drawn as viewed from the top side; origin = holder centre.',
  '\n'.join([gtext('reference', 'REF**', 0, -4, 'B.SilkS', 1.2, True), gtext('value', 'VAL', 0, 0, 'B.Fab', 1.2, True, angle=90),
    th('1', 0, -HPIN, 3.6, 1.9, 'rect'), th('2', 0, HPIN, 3.6, 1.9),
    th('1', -7.0, -HPIN + 1.0, 2.6, 1.3), th('2', -7.0, HPIN - 1.0, 2.6, 1.3),
    grect(-10.325, -38.525, 10.325, 38.525, 'B.Fab'), grect(-10.325, -38.525, 10.325, 38.525, 'B.SilkS'),
    grect(-9.4, -34.9, 9.4, 34.9, 'B.Fab'), grect(-10.4, -38.6, 10.4, 38.6, 'B.CrtYd', 0.05),
    gtext('user', '+', 5.5, -HPIN, 'B.SilkS', 2.5, True), gtext('user', '-', 5.5, HPIN, 'B.SilkS', 2.5, True),
    gtext('user', '+', 4.5, -HPIN, 'F.SilkS', 2.0), gtext('user', '-', 4.5, HPIN, 'F.SilkS', 2.0),
    gtext('user', 'PROTECTED 18650 ONLY', 0, 10, 'B.SilkS', 1.5, True, angle=90)]))

# ---------------------------------------------------------------- parts / nets
R_FP = 'Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal'
RV_FP = 'Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical'      # LED resistors stand on end (hairpin)
LED_FP = 'LED_THT:LED_D5.0mm_Clear'
NSIDE = 12                          # LEDs per colour: red all on the USB face, green all on the battery face
P = {}
def add(ref, lib_id, value, fp, conn, **fields): P[ref] = dict(lib_id=lib_id, value=value, fp=fp, conn=conn, fields=fields)
add('J1', 'Connector:USB_C_Receptacle_PowerOnly_6P', 'USB-C power only', 'Connector_USB:USB_C_Receptacle_GCT_USB4125-xx-x-0190_6P_TopMnt_Horizontal',
    {'A5': 'CC1', 'B5': 'CC2', 'A9': 'VBUS', 'B9': 'VBUS', 'A12': 'GND', 'B12': 'GND', 'S1': 'GND'}, MPN='USB4125-GF-A-0190', Manufacturer='GCT', Distributor='Digi-Key / Mouser (640-USB4125-GF-A-0190)', LCSC='C5246813', Alternate='HRO TYPE-C-31-M-17 (LCSC C283540), same footprint')
add('R27', 'Device:R', '5k1', R_FP, {'1': 'CC1', '2': 'GND'})
add('R28', 'Device:R', '5k1', R_FP, {'1': 'CC2', '2': 'GND'})
add('U1', 'Battery_Management:MCP73831-2-OT', 'MCP73831T-2ACI/OT', 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering', {'1': 'STAT', '2': 'GND', '3': 'VBAT', '4': 'VBUS', '5': 'PROG'},
    MPN='MCP73831T-2ACI/OT', Manufacturer='Microchip')
add('C1', 'Device:C_Polarized', '10uF 25V', 'Capacitor_THT:CP_Radial_D5.0mm_P2.50mm', {'1': 'VBUS', '2': 'GND'})
add('C2', 'Device:C_Polarized', '10uF 25V', 'Capacitor_THT:CP_Radial_D5.0mm_P2.50mm', {'1': 'VBAT', '2': 'GND'})
for i in range(1, NSIDE + 1):
    add('D%d' % i, 'Device:LED', 'GREEN', LED_FP, {'1': 'GND', '2': 'GA%d' % i}, MPN='C5SMF-GJF (or 4.8 mm straw-hat green)', Manufacturer='CreeLED')
    add('R%d' % i, 'Device:R', '27R', RV_FP, {'1': 'VSW', '2': 'GA%d' % i})
    j = i + NSIDE
    add('D%d' % j, 'Device:LED', 'RED', LED_FP, {'1': 'GND', '2': 'RA%d' % i}, MPN='C5SMF-RJF (or 4.8 mm straw-hat red)', Manufacturer='CreeLED')
    add('R%d' % j, 'Device:R', '100R', RV_FP, {'1': 'VSW', '2': 'RA%d' % i})
add('D25', 'Device:LED', 'YELLOW 5mm (CHG)', 'LED_THT:LED_D5.0mm', {'1': 'STAT', '2': 'CHG_A'})
add('R25', 'Device:R', '1k0', R_FP, {'1': 'VBUS', '2': 'CHG_A'})
add('R26', 'Device:R', '2k0', R_FP, {'1': 'PROG', '2': 'GND'})
add('F1', 'Device:Polyfuse', 'PTC 1.1A hold', 'Fuse:Fuse_Bourns_MF-RG300', {'1': 'VCELL', '2': 'VBAT'}, MPN='MF-R110', Manufacturer='Bourns')
add('D26', 'Device:D_Schottky', '1N5819', 'Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal', {'1': 'VBAT', '2': 'GND'}, MPN='1N5819')
add('SW1', 'Switch:SW_SPDT', 'V-154-1C25', 'assemblyRequired:SW_Vsize_Flat_Bottom', {'1': 'VSW', '2': 'VBAT', '3': None},
    MPN='V-154-1C25', Manufacturer='Omron', Distributor='Digi-Key Z4619-ND', LCSC='C5123508', Alternate='D2VW-5L3-1HS (IP67 sealed, same mounting)')
add('BT1', 'Device:Battery_Cell', 'Protected NCR18650GA in Keystone 1043P', 'assemblyRequired:BatteryHolder_Keystone_1043P_Bottom', {'1': 'VCELL', '2': 'GND'},
    MPN='1043P', Manufacturer='Keystone', Distributor='Digi-Key 36-1043P-ND', LCSC='C3029535')

# ---------------------------------------------------------------- schematic
s = Sch(NAME, 'assemblyRequired - 18650 bow light, 12 red + 12 green, hand-solder', '1', 'A2', 'Derived from the RowKraft Beacon reverse-engineered design')
pos = {'J1': (35, 62), 'R27': (65, 155), 'R28': (85, 155), 'C1': (70, 60), 'U1': (105, 60), 'R26': (85, 90), 'R25': (135, 45), 'D25': (150, 62), 'C2': (140, 90),
       'BT1': (40, 130), 'F1': (65, 125), 'D26': (95, 130), 'SW1': (135, 130)}
for i in range(NSIDE):
    pos['R%d' % (i + 1)] = (200 + 30 * i, 55); pos['D%d' % (i + 1)] = (200 + 30 * i, 80)
    pos['R%d' % (i + 13)] = (200 + 30 * i, 155); pos['D%d' % (i + 13)] = (200 + 30 * i, 180)
for ref, d in P.items(): s.part(ref, d['lib_id'], *pos[ref], d['value'], d['fp'], d['conn'], d['fields'])
s.text('USB-C 5 V charging input (power-only socket)', 25, 35); s.text('5k1 CC pull-downs: needed so USB-C sources turn VBUS on', 55, 143); s.text('MCP73831 charger, PROG 2k0 = 500 mA (about 8 h for a 3400 mAh cell)\\nSTAT low while charging -> D25 on', 90, 33)
s.text('Protected NCR18650GA (about 69 mm) in holder.  F1 + D26: a cell inserted backwards is clamped by D26 and F1 trips', 25, 110)
s.text('STARBOARD - 12 x green on the battery face (B.Cu), 27R each', 195, 38)
s.text('PORT - 12 x red on the USB face (F.Cu), 100R each', 195, 138)
s.text('Same-named labels are connected.  VSW = switched battery rail.  Model: ~570 mA at full charge, mean ~185 mA per colour, about 8 h (sim/runtime_model.py)', 25, 215)
s.write(OUT + '/%s.kicad_sch' % NAME)

# ---------------------------------------------------------------- pcb (mm from the top-left corner, seen from the USB face)
p = Pcb(W, H, track=0.6)
def place(ref, **kw):
    d = P[ref]; lib, name = d['fp'].split(':')
    if lib == NAME: lib = LIB
    return p.fp(ref, d['value'], lib, name, {k: v for k, v in d['conn'].items() if v}, fields=d['fields'], **kw)
place('J1', rot=180, x=CX, y=3.4)          # footprint 'PCB edge' line (local y=+3.4) on the board edge
place('R27', x=23.7, y=10.6); place('R28', x=23.7, y=14.0)
place('SW1', x=SW_ORIGIN[0], y=SW_ORIGIN[1])
place('BT1', x=CX, y=HYC)
place('U1', x=28.6, y=19.2)
place('C1', x=23.0, y=24.3); place('C2', x=31.2, y=24.3)
place('R26', x=18.7, y=28.6); place('R25', x=28.65, y=28.6)
place('D25', center=(46.88, 4.67))
place('F1', center=(46.6, 11.5)); place('D26', x=6.2, y=17.9)
Y0, PITCH = 24.13, 7.2
XLED = 7.4                                  # LED axis, same as the RowKraft board; keeps the 4 mm edge strips clear
XRB = 16.08                                # resistor body pin; the bare lead is 2.54 mm outboard
ng = nr = 0
for k in range(NSIDE):
    y = Y0 + PITCH * k
    for left in (True, False):
        red = (k % 2 == 0) == left          # left column: even rows red; right column: odd rows red
        if red: nr += 1; n = nr + NSIDE
        else:   ng += 1; n = ng
        x = XLED if left else W - XLED
        place('D%d' % n, center=(x, y), bottom=not red)
        place('R%d' % n, x=XRB if left else W - XRB, y=y, rot=180 if left else 0)
        p.text('R' if red else 'G', 11.6 if left else W - 11.6, y, 1.2, 0, thick=0.2)
p.text('assemblyRequired', CX - 4.5, HYC, 4.2, 90, thick=0.7); p.text('RowKraft-pattern bow light', CX + 1.5, HYC, 2.2, 90, thick=0.3)
p.text('R: red LED this face, 100R.  G: green LED other face, 27R', CX + 5.5, HYC, 1.5, 90, thick=0.22)
p.text('Protected 18650 on back.  USB-C 5 V charge', CX + 8.5, HYC, 1.5, 90, thick=0.22)
p.text('CHG', 46.88, 1.2, 1.0, 0, thick=0.15)
p.route(OUT, JAR)
for f in ('r.dsn', 'r.ses'): os.remove(os.path.join(OUT, f))
p.save(OUT + '/%s.kicad_pcb' % NAME)
open(OUT + '/%s.kicad_pro' % NAME, 'w').write('{\n  "meta": {"filename": "%s.kicad_pro", "version": 1}\n}\n' % NAME)
open(OUT + '/fp-lib-table', 'w').write('(fp_lib_table\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s.pretty")(options "")(descr ""))\n)\n' % (NAME, NAME))
check_and_export(OUT, NAME)
