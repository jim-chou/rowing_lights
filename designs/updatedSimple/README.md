# updatedSimple: the RowKraft light on a protected 18650

The RowKraft circuit with more energy and more LEDs, and nothing cleverer: no controller, no boost converter. It keeps RowKraft's 55 x 109 mm outline, lever switch, USB sockets and charger (copied from `RowKraft/combined_usbc`), swaps the 1000 mAh pouch cell for a protected 18650 in a holder, and doubles the LEDs to 12 red and 12 green. Drawn 2026-12-13; not built and not quoted.

Two boards:

| Board | What it is |
| --- | --- |
| `combined/` | Through-hole: Cree 5 mm oval LEDs, axial resistors, the MPD holder. For hand soldering, or JLCPCB's through-hole assembly |
| `combined_smt/` | Board variant with surface-mount LEDs, resistors, capacitors, diodes and fuse, for JLCPCB assembly. The switch and the cell holder are still fitted by hand: no surface-mount holder is specified for protected cells |

## What changed from RowKraft

- **Cell and holder.** BT1 is an MPD BH-18650-PC holder on the battery face, where the pouch cell was. It is the only one-piece holder found whose maker says it takes protected cells (about 69 mm long). The reference cell is Liion Wholesale's "Protected 3500mAh 10A" (NCR18650GA inside, 69.1 x 18.6 mm, 3350 mAh minimum). The holder's cavity length is not dimensioned on its drawing, so check a sample with the cell before ordering boards.
- **Reverse-cell protection.** A cell in a holder can go in backwards. F1 (PTC fuse, 1.1 A hold) is in series with the cell and D26 (5 A Schottky) is across it after the fuse: a reversed cell drives D26, F1 opens, and the charger and LEDs see about -0.5 V.
- **LEDs.** 24 in place of 12, which fills both edge columns (12 positions each at 7.1 mm pitch, red and green alternating down each column, red on the USB face and green on the battery face as before). Each column of six shares one resistor: R2 and R7 (8.2 ohm) for red, R1 and R8 (10 ohm) for green.
- **Red and green fade together.** With plain resistors red would lose brightness more slowly than green as the cell runs down, so the colours would drift apart. D27, a 1N4001 in the red feed, takes about 0.78 V off the red rail, which makes the red current fall at about the rate the green does. Red stays within 20 % of green for the whole 8 hours.
- **Charger.** Unchanged at 500 mA, so a full charge takes about 8 hours. R4 = 1.0 kohm would give 1 A if the USB source allows; not done.
- **Removed.** The push-button holes SW2.

## Run time and brightness

From `sim/runtime_model.py` (`sim/results_runtime.json`), +/-15 %. Intensity is the sum of the on-axis intensities of one face's LEDs, bare, with no tube.

| | Cell current, full | Hours to 3.0 V | Red, start / 8 h | Green, start / 8 h |
| --- | --- | --- | --- | --- |
| `combined`, parts list as drawn (Cree ovals, 8.2 and 10 ohm) | 409 mA | 13.7 | 28.4 / 16.6 cd | 34.7 / 16.1 cd |
| `combined`, as JLCPCB can fit it (straw-hat green, 12 and 12 ohm) | 359 mA | 14.6 | 20.8 / 12.8 cd | 21.1 / 13.0 cd |
| `combined_smt` (6.8 and 10 ohm) | 489 mA | 10.7 | 13.5 / 6.8 cd | 13.7 / 7.0 cd |
| RowKraft bow build (33 and 47 ohm, 1000 mAh) | 87 mA | 15.6 | 6.7 / 5.1 cd | 7.0 / 4.2 cd |
| RowKraft as photographed (15 and 27 ohm) | 180 mA | 7.3 | 13.9 cd at the start | 6.6 cd at the start |

- The resistor values come from the model's search (`--search`): at least 8 hours, every LED inside its rating for a low-voltage batch, red and green within 1.25x of each other from 0.5 h to 8 h, and of those the pair with the brightest dimmer colour at 8 h.
- 24 LEDs is what the two edge columns hold. The cell could feed more: the limit on brightness at 8 hours is the falling cell voltage, not the capacity.
- The light dims as the cell runs down, as RowKraft's does: at 8 hours it gives a little over half its starting intensity. It then keeps going, dimmer, to about 13.7 hours.
- The surface-mount LEDs are wide-angle parts (120 degrees in every direction), so for the same current they put about 40 % as much light on the axis as the ovals (about 100 x 45 degrees), and more above and below. Their figures are the datasheet values recorded for the d18650 board; the red's is a flux (16-24 lm at 150 mA) turned into intensity as a Lambert emitter.
- Lensed 2835 parts would put more of the light on the axis: JLCPCB lists JNJ red and green 2835 LEDs with 60 degree domes at catalogue figures of 8 cd at 60 mA (C7500161) and 5.3 cd at 20 mA (C7500149). Their datasheets were not read, and 60 degrees is narrower across the bow than the ovals' 100.

## Cost, 10 boards assembled by JLCPCB (2026-12-13)

Quotes in `combined/fab/quote.md` and `combined_smt/fab/quote.md`; RowKraft's in `designs/RowKraft/combined/fab/quote.md` (2026-12-12 15:00). Landed adds shipping, JLCPCB's flat 35 % duty and 8.25 % sales tax. Hand-fitted parts are bought in the US: the switch for all three, the USB-B socket for RowKraft, the cell holder for the two updatedSimple boards. No cell in any figure.

| | RowKraft `jlcpcb` build | `combined` (through-hole) | `combined_smt` |
| --- | --- | --- | --- |
| JLCPCB total | $123.21 | $155.08 | $133.96 |
| of which components | $21.33 | $42.36 | $28.53 |
| of which hand soldering, manual assembly, fixture | $26.95 | $32.53 | none |
| of which feeders and stencil | $9.82 | $14.47 | $38.24 |
| Landed, a board | $21.76 | $26.46 | $22.97 |
| Hand-fitted parts, a board | $7.04 | $8.57 | $8.57 |
| **All-in, a board** | **$28.80** | **about $35.00** | **about $31.50** |
| Dimmer colour at 8 h | 4.2 cd | 12.8 cd | 6.8 cd |

- The surface-mount board is $21 cheaper per 10 than the through-hole one at JLCPCB (about $3.50 a board landed), and about $2.70 a board dearer than RowKraft's own build.
- It is also the dimmest of the two new boards: about half the through-hole build JLCPCB can fit, and about 40 % of the through-hole board with the Cree ovals. It is still above RowKraft at every hour.
- The JLCPCB quotes for the two new boards include the USB-C socket ($0.75 a board); RowKraft's has its USB-B socket among the hand-fitted parts.
- Not quoted: the through-hole board as bare PCBs with the Cree parts from Mouser, soldered by hand. From RowKraft's bare-board figures it would be roughly $23 a board, with 24 LEDs, the charger IC and the USB-C socket to solder on each.

## Open

- Holder fit with the reference cell: check a sample.
- The schematic's title block still reads "RowKraft Beacon bow light": Konnect cannot change it; it needs the Schematic Editor's Page Settings.
- F1 is on KiCad's Bourns MF-RG300 footprint (5.1 mm lead spacing, as the MF-R110): not checked on a part.
- The holder's 3D model is missing from the renders.
- `cpl.csv` rotations in both `fab/jlcpcb/` folders were not checked against JLCPCB's preview (the through-hole LEDs follow RowKraft's checked file).
- One via pair carries the reverse-cell fault current to D26; doubled on 2026-12-13 after the Opus check.
- D26 leaks a few tens of microamps across the cell all the time (more when hot).
- DRC shows the same 6 errors as the RowKraft boards: the unused USB-B socket's pins under the switch.
