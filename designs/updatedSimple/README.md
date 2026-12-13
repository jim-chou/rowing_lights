# updatedSimple: the RowKraft light on a protected 18650

The RowKraft circuit with more energy and more LEDs, and nothing cleverer: no controller, no boost converter. It keeps RowKraft's 55 x 109 mm outline, lever switch and USB sockets (copied from `RowKraft/combined_usbc`), swaps the 1000 mAh pouch cell for a protected 18650 in a holder, doubles the LEDs to 12 red and 12 green, and charges the cell at 1.35 A with the d18650 board's switching charger. Drawn 2026-12-13; not built.

Two boards:

| Board | What it is |
| --- | --- |
| `combined/` | Through-hole: Cree 5 mm oval LEDs, axial resistors, the MPD holder. For hand soldering, or JLCPCB's through-hole assembly |
| `combined_smt/` | Board variant with surface-mount LEDs, resistors, capacitors, diodes and fuse, for JLCPCB assembly. The switch and the cell holder are still fitted by hand: no surface-mount holder is specified for protected cells |

## What changed from RowKraft

- **Cell and holder.** BT1 is an MPD BH-18650-PC holder on the battery face, where the pouch cell was. It is the only one-piece holder found whose maker says it takes protected cells (about 69 mm long). The reference cell is Liion Wholesale's "Protected 3500mAh 10A" (NCR18650GA inside, 69.1 x 18.6 mm, 3350 mAh minimum). The holder's cavity length is not dimensioned on its drawing, so check a sample with the cell before ordering boards.
- **Reverse-cell protection.** A cell in a holder can go in backwards. F1 (PTC fuse: 3 A hold on the through-hole board, 2.6 A on the surface-mount one, because the charge current passes through it too) is in series with the cell and D26 (5 A Schottky) is across it after the fuse: a reversed cell drives D26, F1 opens, and the charger and LEDs see about -0.5 V.
- **LEDs.** 24 in place of 12, which fills both edge columns (12 positions each at 7.1 mm pitch, red and green alternating down each column, red on the USB face and green on the battery face as before). Each column of six shares one resistor: R2 and R7 (8.2 ohm) for red, R1 and R8 (10 ohm) for green.
- **Red and green fade together.** With plain resistors red would lose brightness more slowly than green as the cell runs down, so the colours would drift apart. D27, a 1N4001 in the red feed, takes about 0.78 V off the red rail, which makes the red current fall at about the rate the green does. Red stays within 20 % of green for the whole 8 hours.
- **Charger (changed 2026-12-13).** 1.35 A, so a full charge takes about 3 hours instead of 8. The cell's datasheet (NCR18650GA) gives one charge current, 1.675 A "or less" at 10 to 45 C, and no higher maximum, so the recommended current is also the limit; the board is set to 80 % of it, which keeps the charger's +/-10 % tolerance under the limit. RowKraft's MCP73831 cannot give more than 0.5 A, so U1 is now the d18650 board's IP2312U switching charger (4.2 V), with its inductor L1, capacitors C3 to C6 and resistors R9 to R12, all surface-mount on the USB face of both boards. R4 sets the current: 135000 / 100 kohm = 1.35 A (80.6 kohm would give the full 1.675 A; 150 kohm gives 0.9 A).
  - **Temperature.** The thermistor TH1 with R12 stops charging below about 10 C and above about 48 C, which matches the datasheet's 10 to 45 C window for this current. TH1 is on the USB face under the middle of the cell holder, so it reads the cell through the board and the holder's floor: it lags the cell.
  - **Charge LED.** D13 (through R3, 470 ohm) is on while charging and off when the cell is full or the cable is out, as before. The charger's second pin ("full") is left open.
  - **USB source.** At 1.35 A into the cell the board draws about 1.3 A from USB. A 0.5 A port is too small; what the charger does on one was not checked.
  - **Standby drain.** The IP2312U draws 30 to 50 uA from the cell when no cable is in (its datasheet), against about 2 uA for the MCP73831: about 0.4 Ah a year, so take the cell out for winter storage.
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
| JLCPCB total | $123.21 | $169.40 | $144.93 |
| of which components | $21.33 | $43.68 | $29.67 |
| of which hand soldering, manual assembly, fixture | $26.95 | $32.49 | none |
| of which feeders and stencil | $9.82 | $26.87 | $47.54 |
| Landed, a board | $21.76 | $28.55 | $24.55 |
| Hand-fitted parts, a board | $7.04 | $8.57 | $8.57 |
| **All-in, a board** | **$28.80** | **about $37.10** | **about $33.10** |
| Dimmer colour at 8 h | 4.2 cd | 12.8 cd | 6.8 cd |

- The surface-mount board is $24 cheaper per 10 than the through-hole one at JLCPCB (about $4 a board landed), and about $4.30 a board dearer than RowKraft's own build.
- It is also the dimmest of the two new boards: about half the through-hole build JLCPCB can fit, and about 40 % of the through-hole board with the Cree ovals. It is still above RowKraft at every hour.
- **Both updatedSimple quotes were made again with the new charger** (2026-12-13 14:10 and 14:15). It added $14.32 per 10 through-hole boards and $10.97 per 10 surface-mount ones, nearly all of it feeder loading for the new part numbers ($1.55 each); the parts themselves added little over $1, because the IP2312U costs less than the MCP73831. The quote found the charger IC a quarter turn off in `cpl.csv`; corrected in both files.
- The JLCPCB quotes for the two new boards include the USB-C socket ($0.75 a board); RowKraft's has its USB-B socket among the hand-fitted parts.
- Not quoted: the through-hole board as bare PCBs with the Cree parts from Mouser, soldered by hand. Estimated in `combined/fab/quote.md` (2026-12-13): about $23 a board on JLCPCB's bare boards, and about $29 to $37 a board on OSH Park's (US-made, purple, $46.45 for 3 on its upload page or $185.85 for 12 or 20), with 24 LEDs, the charger IC and the USB-C socket to solder on each.

## Open

- Holder fit with the reference cell: check a sample.
- F1 on the through-hole board is a Bourns MF-RG300 on KiCad's footprint for it; JLCPCB stocks only 6, so its build takes the MF-R250 (2.5 A hold, same lead spacing, a 12 mm disc that clears D27's pad by about 0.3 mm on paper): not checked on a part.
- With the larger fuse a reversed cell pushes more current through D26 (5 A Schottky) before F1 opens: the fuse trips at about 5 A, and a protected cell's own cut-out is above that. Whether D26 survives the seconds F1 takes was not worked out.
- The charger layout was not simulated and no heat estimate was made for U1 at 1.35 A (the d18650 board runs the same part at 1.5 A).
- No TVS diode on VBUS (the d18650 board has one); the input has the R9 + C6 snubber only.
- The holder's 3D model is missing from the renders.
- `cpl.csv` rotations in both `fab/jlcpcb/` folders were not checked against JLCPCB's preview (the through-hole LEDs follow RowKraft's checked file). The charger parts went through the preview on 2026-12-13: U1 was a quarter turn off and its row is corrected (180), D26 and D27 are the right way round.
- One via pair carries the reverse-cell fault current to D26; doubled on 2026-12-13 after the Opus check.
- D26 leaks a few tens of microamps across the cell all the time (more when hot).
- DRC shows the same 6 errors as the RowKraft boards: the unused USB-B socket's pins under the switch.
