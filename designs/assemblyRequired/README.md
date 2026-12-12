# assemblyRequired: 18650 bow light for hand assembly

The RowKraft circuit (`../RowKraft`) rebuilt so an amateur can solder it in the US: a protected 18650 in a holder, more LEDs, USB-C, and through-hole parts wherever possible. Same 55 x 109 mm outline, switch position and enclosure as RowKraft and d18650.

The KiCad project in `combined/kicad/` is **generated** by `gen/build.py` and is in KiCad 7 format (KiCad 10 opens it and converts on save). To change the design, change the script and run it again.

## Check before ordering boards
- **Keystone 1043P footprint.** The 71.64 mm pin spacing and 1.9 mm holes came from distributor listings, not the Keystone drawing. Two extra wire pads beside the pins take a flying-lead holder if the spacing is wrong.
- **USB-C footprint** is KiCad's own for the GCT USB4125 and was not compared with the GCT drawing.

## Cell
- Protected version of the d18650 reference cell: Panasonic/Sanyo NCR18650GA with a protection board, for example Keeppower P1835J. About 69 x 18.6 mm, 3300 mAh rated, 3450 mAh typical.
- d18650's holder is for the 65 mm unprotected cell, so this design uses the Keystone 1043P, which takes protected-length cells. Through-hole, stainless contacts.
- The cell's own protection covers over-discharge, so the board has no cut-off. F1 and D26 handle a cell put in backwards: D26 conducts and F1 trips.

## Changes from RowKraft
| Area | RowKraft | assemblyRequired |
|---|---|---|
| Cell | 603450 pouch, 1000 mAh, soldered | Protected NCR18650GA in Keystone 1043P on the battery face |
| LEDs | 6 red + 6 green | 12 red on the USB face + 12 green on the battery face |
| Ballast | One shared resistor per colour | One resistor per LED: 100 ohm red, 27 ohm green |
| Reversed cell | Not possible (soldered) | PTC fuse F1 and Schottky D26 |
| Charger | SOT-23-5 | Same MCP73831, on hand-solder pads |
| Resistors | 1/8 W | Standard 1/4 W. LED resistors stand on end (2.54 mm hairpin), the rest lie flat |
| Charge LED resistor | 3.3 k | 1 k (brighter) |
| USB socket | Full-size USB-B | USB-C, GCT USB4125-GF-A-0190, with two 5.1 k CC resistors |
| Switch | Omron V-154-1C25 | Same, same holes |

## Layout
- Board stands upright in the tube, USB-C and switch under the lid. Red LEDs face port from the USB face, green face starboard from the battery face, as on the RowKraft board.
- LEDs sit in two columns 7.4 mm from the long edges, 12 rows at 7.2 mm. Along each column the faces alternate, and the two columns are offset by one row, so each face has 12 LEDs spread over the whole length.
- Silk beside each resistor says `R` (red LED on this face, 100 ohm) or `G` (green LED on the other face, 27 ohm).
- The holder covers x 17.1 to 37.9, y 31.4 to 108.6 on the battery face. No through-hole lead lands under it except its own pins.
- The 4 mm strips along the long edges hold no pads except the switch tab pad at the top left, which is where the RowKraft board has it. The LED flanges reach to 4.5 mm from the edge, as on the RowKraft board.

## USB-C socket
- **GCT USB4125-GF-A-0190** (LCSC C5246813; Digi-Key and Mouser list it, stock looked patchy). Power only, rated 20,000 mating cycles and 3 A.
- Six surface-mount pads about 0.7 x 1.2 mm on roughly 1 mm centres, plus four through-hole shell stakes. The -0190 suffix is the long-stake version for a 1.6 mm board.
- Chosen over the all-through-hole GCT USB4085-GF-A, which has 16 pins at 0.85 mm pitch with 0.15 mm between pads: harder for a beginner than six larger pads.
- HRO TYPE-C-31-M-17 (LCSC C283540) fits the same footprint.
- Contacts are gold flash and the socket is not sealed. Fit a silicone port plug. The shell material was not confirmed as stainless.
- R27 and R28 (5.1 k) are required: without them a USB-C charger does not switch 5 V on.

## Runtime
`sim/runtime_model.py` steps a Li-ion discharge curve through generic red and green LED curves, with the protected cell as 3350 mAh and 0.15 ohm. Read the results as +/-15 %.

| LEDs per colour | Current at full charge | Mean red / green | To 3.0 V | Green above a quarter of its start |
|---|---|---|---|---|
| 6 | 291 mA | 93 / 94 mA | 17.2 h | 15.9 h |
| 8 | 384 mA | 124 / 124 mA | 13.0 h | 12.0 h |
| 10 | 476 mA | 154 / 153 mA | 10.5 h | 9.7 h |
| **12** | **565 mA** | **184 / 181 mA** | **8.8 h** | **8.1 h** |

- 12 + 12 with 100 and 27 ohm is the count that brings runtime down to eight hours, and it gives the two colours the same mean current.
- Per LED at full charge: red about 20 mA, green about 27 mA (C5SMF green is rated 35 mA).
- Brightness falls as the cell discharges. Green falls faster because its forward voltage is close to the cell voltage.
- For a longer run, leave LED and resistor pairs out.
- Charging at 500 mA takes about 8 hours.

## Are different LEDs better than the straw-hats?
Yes, an oval LED is the better choice, and the board takes either without change.

- **Straw-hat, as on the RowKraft board.** About 120 degrees wide in every direction and easy to solder. Standing on an upright board they look abeam, which is the right way, but half their light goes up and down instead of along the horizon. Digi-Key and Mouser do not sell them; marketplace sellers give no reliable data.
- **Recommended: CreeLED C5SMF-RJF (red) and C5SMF-GJF (green), 5 mm oval, through-hole.** About 100 x 40 degrees, roughly 1 to 4 cd red and 2 to 8 cd green at 20 mA, stocked by Digi-Key. Nearly as wide as the straw-hat along the horizon and much narrower vertically, so more of the light is useful. They solder exactly like the straw-hats, standing straight, no lead bending.
  - The footprints put the two leads side by side across the board's width. Confirm in the datasheet that the wide axis lies along the lead row; if it is across it, turn the LED footprints 90 degrees in `gen/build.py`.
- **Dead ahead** is 90 degrees off the LED axis for either type. Both rely on the white tube to scatter light forward.
- **Alternate: Wurth 150141RS73100 / 150141GS73100, 3528 PLCC-2.** Easy to hand-solder and 120 degrees wide, but dim in red (about 0.3 cd) and needs a new footprint.
- **Green forward voltage.** Every suitable green is 3.1 to 3.4 V typical, so green dims well before the cell is empty. A constant-current or boost driver, as in d18650, fixes that at the cost of fine-pitch SMD parts.
- LED figures came from distributor listings in search results; the green C5SMF bin checked was on backorder, so check other bin suffixes.

## Assembly order
1. U1 and the six pads of J1, the only surface-mount joints. Solder J1's four shell stakes too.
2. Flat resistors R25 to R28, D26, F1, C1, C2.
3. Stand-up resistors R1 to R24: 27 ohm at `G`, 100 ohm at `R`.
4. Red LEDs on the USB face, then green LEDs on the battery face. The square pad is the cathode.
5. Trim R27, R28 and the J1 stakes flush on the battery face, because the switch body sits over them.
6. Holder on the battery face, then bolt on the switch and solder its COM and NO tabs to the marked pads.
7. Conformal-coat the board. Use dielectric grease on the holder contacts and a plug in the USB-C port.

## Checks run
- Schematic netlist and board nets match (0 mismatches); 0 unconnected nets.
- DRC (`combined/fab/drc_report.txt`): no copper, clearance or courtyard errors. The items listed are silkscreen overlaps and "library not configured" notices from running KiCad without a user profile.
- No electrical rules check: KiCad 7's command line has none.
- Not built.

## Files
| Path | Holds |
|---|---|
| `gen/build.py` | Generates everything under `combined/` (`--help` says how) |
| `sim/runtime_model.py` | Runtime model |
| `combined/kicad/` | KiCad project, `assemblyRequired.pretty` (switch and holder footprints), `schematic.pdf`, `board_top.svg` (USB face), `board_bottom.svg` (battery face) |
| `combined/fab/` | `gerbers.zip`, `bom.csv`, `drc_report.txt` |
