# updatedSimple: the RowKraft light on a protected 18650

The RowKraft circuit with more energy and more LEDs, and nothing cleverer: no controller, no boost converter. It keeps RowKraft's 55 x 109 mm outline, lever switch and USB sockets (copied from `RowKraft/combined_usbc`), swaps the 1000 mAh pouch cell for a protected 18650 in a holder, doubles the LEDs to 12 red and 12 green, and charges the cell at 1 A with a TP4056 in place of RowKraft's 0.5 A charger. Drawn 2026-12-13; not built.

Two boards:

| Board | What it is |
| --- | --- |
| `combined/` | Through-hole: Cree 5 mm oval LEDs, axial resistors, the MPD holder. For hand soldering, or JLCPCB's through-hole assembly |
| `combined_smt/` | Board variant with surface-mount LEDs, resistors, capacitors, diodes and fuse, for JLCPCB assembly, and two jumpers for a 4-hour and an 8-hour mode (since 2026-12-13, below). The switch and the cell holder are still fitted by hand: no surface-mount holder is specified for protected cells |

## What changed from RowKraft

- **Cell and holder.** BT1 is an MPD BH-18650-PC holder on the battery face, where the pouch cell was. It is the only one-piece holder found whose maker says it takes protected cells (about 69 mm long). The reference cell is Liion Wholesale's "Protected 3500mAh 10A" (NCR18650GA inside, 69.1 x 18.6 mm, 3350 mAh minimum). The holder's cavity length is not dimensioned on its drawing, so check a sample with the cell before ordering boards.
- **Reverse-cell protection.** A cell in a holder can go in backwards. F1 (PTC fuse: 1.85 A hold on the through-hole board, 2 A on the surface-mount one, because the 1 A charge current passes through it too) is in series with the cell and D26 (5 A Schottky) is across it after the fuse: a reversed cell drives D26, F1 opens, and the charger and LEDs see about -0.5 V.
- **LEDs (moved to one edge on 2026-12-13).** 24 in place of 12, all along the long edge at x = 0 (absolute x 100; the left edge seen from the USB face, the right one from the battery face), like the d18650 board (DA-27). That edge faces the bow: the boards carry a `<--- BOW` arrow on the USB face and `BOW --->` on the battery face, at that edge just above the LEDs (y 70.2 and 67.6), and PORT (USB face) and STARBOARD (battery face) under J3. Each label is as large as the space there allows without new DRC findings: PORT 1.65 mm, the USB-face arrow 1.45 mm, and 1.15 mm for both on the battery face, where the switch body leaves 10.5 mm beside the edge. The USB face also carries "Austin Rowing Club" in 3.5 mm text, reading up the board between the holder's pegs (x 133.5) and the charger column (y 81 to 133). Above it is "Designed for" in 0.8 mm italics. Under it, in 0.8 mm text (the board's minimum), are the board name and LED count, the design's address (github.com/jim-chou/rowing_lights/tree/main/designs/updatedSimple) and "Based on RowKraft Beacon/Water Buffalo light". In the bottom corner away from the LEDs, a 17.1 mm QR code (29 modules of 0.59 mm, error correction M, KiCad's own barcode item) links to the repository, https://github.com/jim-chou/rowing_lights. That is as large as DRC allows: KiCad keeps 1 mm clear round a barcode, and the code sits 1.0 mm from BT1's peg pad on one side and from the rounded board corner on the other. On the surface-mount board, J5's reference sits above its header and J4's below its header, out of the text column (2026-12-13). They stand in two staggered columns: 12 rows at 7.1 mm pitch from y 76.84, with an outer LED (cathode at x 108.67, the old left column's place) and an inner one (cathode at x 111.2) in each row, one red on the USB face and one green on the battery face, red and green swapping column from row to row. A single column at 3.4 mm pitch would put each LED's holes inside its neighbours' courtyards. Each bank of six shares one resistor, as before: rows 1 to 6 are bank A (red R2, green R1) and rows 7 to 12 bank B (red R7, green R8); R2 and R7 are 8.2 ohm, R1 and R8 10 ohm. The resistors and D27 stand in a column at x 117.5 beside the LEDs.
- **Cell off-centre.** With the other edge free of LEDs, the holder moved 6 mm towards it (BT1 centre at x 133.5 instead of 127.5), which leaves a 10 mm strip at x 145 to 155 for F1, D26 and the charger (U1, C1, C2, R3, R4). In the measured 56.3 mm bore, with the board on the tube's axis, the holder's end walls clear the wall by 0.60 mm (0.21 mm with the board's side play) if the holder is as tall as its datasheet's 21.3 mm, and 2.4 mm at the 19.0 mm of its sister part's 3D model; the reference cell itself clears it by 5 to 7 mm (UR-1, worked out in `common/antigravity_review_response.md` for AG-45). An earlier figure here, about 1 mm at 9.4 mm off-centre in a 55 mm bore, was wrong. The tall parts left near the wall are the radial capacitors C1 and C2 on the through-hole board (about 11 mm, with about 11.7 mm of room at x 151.5): check them in a tube.
- **Red and green fade together.** With plain resistors red would lose brightness more slowly than green as the cell runs down, so the colours would drift apart. D27, a 1N4001 in the red feed, takes about 0.78 V off the red rail, which makes the red current fall at about the rate the green does. Red stays within 20 % of green for the whole 8 hours.
- **Charger (changed twice on 2026-12-13).** U1 is a TP4056 linear charger set to 1 A: a full charge takes about 5 hours (4.5 to 5.5, depending on how hot the charger runs) instead of 8. It needs the same few parts as RowKraft's MCP73831, which cannot give more than 0.5 A: R4 sets the current (1200 / 1.2 kohm = 1 A), C1 and C2 are its input and output capacitors. 1 A is 60 % of the 1.675 A the cell's datasheet (NCR18650GA) allows at 10 to 45 C.
  - **Why not faster.** For some hours on 2026-12-13 both boards had the d18650 board's IP2312U switching charger at 1.35 A (about 3 hours to full; commits 1c01563 and bec306d). It needed an inductor and nine other small parts. The TP4056 was chosen instead for the short parts list and for hand soldering.
  - **The hole under U1.** The TP4056's ground pad is under its body, where an iron cannot reach. Its land has a 1.6 mm plated hole (footprint `ESOP-8_3.9x4.9mm_P1.27mm_EP2.3x3.1mm_SolderHole1.6mm` in `RowKraft.pretty`): solder the eight leads, turn the board over, and feed solder into the hole from the battery face until it wets the pad. U1 sits in the strip between the cell holder and the long edge without LEDs, so the hole is not under the holder. The pad is the ground and the heat path: left unsoldered, the charger overheats and throttles well below 1 A.
  - **Heat.** A linear charger turns the voltage it drops into heat: about 1.3 W in mid-charge and up to 2 W on a low cell. The TP4056 lowers its current by itself when it gets hot, which is why the charge time is a range. Not simulated.
  - **No temperature cut-off.** The TEMP pin is grounded, so nothing stops a charge in the cold (the IP2312U layout had a thermistor). The cell's datasheet halves the allowed current to 0.84 A between 0 and 10 C: charge indoors.
  - **Charge LED.** D13 is on while charging and off when the cell is full or the cable is out, as before: VBUS to D13 to R3 (3.3 kohm) to the charger's CHRG pin, which pulls low while charging. The STDBY ("full") pin is left open. Since 2026-12-13 it stands on end between J1 and J2 at the top edge, as on the RowKraft USB-C board (RX-15), with the On/Off labels under it. On the through-hole board it is the 3 mm Everlight 204-10UYD/S530-A3-L (C85160), and its two leads come through under the lever switch's base: two more pth_inside_courtyard errors, accepted by the user like RowKraft's (8 in all; the surface-mount board, with an 0805 D13, has 6).
  - **USB source.** The board draws 1 A from USB while charging. A 0.5 A port is too small; 2.0 kohm for R4 gives 0.6 A.
  - **Standby drain.** About 2 uA from the cell with no cable in, by JLCPCB's listing for this part; not checked in a datasheet.
- **Removed.** The push-button holes SW2.

## Run time and brightness

From `sim/runtime_model.py` (`sim/results_runtime.json`), +/-15 %. Intensity is the sum of the on-axis intensities of one face's LEDs, bare, with no tube.

| | Cell current, full | Hours to 3.0 V | Red, start / 8 h | Green, start / 8 h |
| --- | --- | --- | --- | --- |
| `combined`, parts list as drawn (Cree ovals, 8.2 and 10 ohm) | 409 mA | 13.7 | 28.4 / 16.6 cd | 34.7 / 16.1 cd |
| `combined`, as JLCPCB can fit it (straw-hat green, 12 and 12 ohm) | 359 mA | 14.6 | 20.8 / 12.8 cd | 21.1 / 13.0 cd |
| `combined_smt`, 8-hour mode (OSRAM red and 2835 green, 9.3 and 9.3 ohm in effect) | 468 mA | 10.9 | 16.9 / 9.3 cd | 19.3 / 9.6 cd |
| `combined_smt`, 4-hour mode (3.9 and 1.5 ohm) | 963 mA | 5.4 | 32.1 / 17.6 cd at 4 h | 39.3 / 17.7 cd at 4 h |
| `combined_smt` before the mode change (TUOZHAN red, 3528 green, 6.8 and 10 ohm) | 489 mA | 10.7 | 13.5 / 6.8 cd | 13.7 / 7.0 cd |
| RowKraft bow build (33 and 47 ohm, 1000 mAh) | 87 mA | 15.6 | 6.7 / 5.1 cd | 7.0 / 4.2 cd |
| RowKraft as photographed (15 and 27 ohm) | 180 mA | 7.3 | 13.9 cd at the start | 6.6 cd at the start |

- The resistor values come from the model's search (`--search`): at least 8 hours, every LED inside its rating for a low-voltage batch, red and green within 1.25x of each other from 0.5 h to 8 h, and of those the pair with the brightest dimmer colour at 8 h.
- 24 LEDs is what the LED edge holds in two staggered columns. The cell could feed more: the limit on brightness at 8 hours is the falling cell voltage, not the capacity.
- The light dims as the cell runs down, as RowKraft's does: at 8 hours it gives a little over half its starting intensity. It then keeps going, dimmer, to about 13.7 hours.
- The surface-mount LEDs are wide-angle parts (120 degrees in every direction), so for the same current they put about 40 % as much light on the axis as the ovals (about 100 x 45 degrees), and more above and below. Their figures are fluxes from the datasheets (red 21-34.5 lm at 150 mA, green 12-20 lm at 60 mA) turned into intensity as a Lambert emitter; the red's forward-voltage curve is fitted to OSRAM's graph.
- Lensed 2835 parts would put more of the light on the axis: JLCPCB lists JNJ red and green 2835 LEDs with 60 degree domes at catalogue figures of 8 cd at 60 mA (C7500161) and 5.3 cd at 20 mA (C7500149). Their datasheets were not read, and 60 degrees is narrower across the bow than the ovals' 100.

## Two modes (surface-mount board, 2026-12-13)

The surface-mount board has a 4-hour mode about twice as bright as its 8-hour mode. Each colour's feed has a mode resistor, R9 (2.7 ohm, 2010) in the red feed after D27 and R10 (3.9 ohm, 1206) in the green feed after the switch, and a 3-pin 2 mm right-angle header beside it, J4 (red) and J5 (green), the same XKB part (C917590) as the d18650 board's jumpers. A cap on pins 1-2 shorts the resistor: 4-hour mode. A cap parked on pins 2-3 leaves it in: 8-hour mode. Set both the same; red and green are matched in either mode, not with one cap in each. Ship them parked (8-hour). The new nets are VGRN (green banks, after R10) and VRED_D (D27's cathode, before R9); D27 moved east of the resistor column to make room, with R10, J5, R9 and J4 beside it on the USB face.

- **LEDs.** Red: OSRAM GR JTLPS1.23-G7H4-45-1-150-R33 (C17189008), 619-626 nm (inside the COLREG red), rated 10 to 200 mA, 21-34.5 lm at 150 mA. Its large pad is the anode, as on the TUOZHAN part it replaces, so it keeps the `LED_PLCC_2835_REV` footprint; OSRAM's package mark is on the anode corner, so check the polarity in JLCPCB's preview. Green: TOGIALED TJ-S2835UG2W8TLC2G-A5 (C440448), the 60 mA 2835 version of the old 3528 green, 515-530 nm, on KiCad's `LED_PLCC_2835` (large pad the cathode). Both in stock at JLCPCB on 2026-12-13: 12,044 red and 4,545 green; the resistors and headers in thousands or more (1,045 headers).
- **Resistors.** Bank resistors R2, R7 3.9 ohm (2010) and R1, R8 1.5 ohm (1206). In the 8-hour mode each bank sees 9.3 ohm in effect (its own resistor plus twice the mode resistor, as the feed carries both banks). Dissipation on a full cell: R2 and R7 0.29 W each in the 4-hour mode, R9 0.22 W and R10 0.13 W in the 8-hour mode, all at or under half their ratings. The jumper carries up to 0.55 A (rated 3 A).
- **Why not more.** The model's search, at least 4 hours to 3.0 V with every LED under 90 % of its rating for a low-voltage batch and red and green within 1.25x: 17.5 cd for the dimmer colour at 4 hours, 963 mA from the cell. A brighter 4-hour mode runs into the cell current and the green's 60 mA rating (worst green LED 47 mA here).
- **Heat in the 4-hour mode.** About 3.7 W goes into the tube (LEDs, resistors, D27), against about 1.9 W in the 8-hour mode (on a full cell). A rough estimate puts the cell above 60 C on nights warmer than about 30 C; not simulated. Try it in a tube before relying on it in summer.
- **Green colour.** Both green parts, old and new, peak at about 525 nm, outside COLREG's green (about 494 to 508 nm), the same accepted risk as on the d18650 board. The red is inside.
- **Through-hole board unchanged.** No 5 mm oval red rated above 50 mA was found in stock (Broadcom's 70 mA HLMP-HD30 is obsolete and less efficient), and the Cree parts show no stock at LCSC, Newark, Avnet or TME. At most about 1.35x is available there.
- **Cost.** Not re-quoted. The OSRAM reds cost about $0.27 each against $0.06, so components rise about $2.75 a board; R1 and R8 leave JLCPCB's basic library and R9, R10 and the headers are new, four more extended part numbers at $1.55 each in feeder loading. About $34 more for 10 boards.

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
| Dimmer colour at 8 h | 4.2 cd | 12.8 cd | 6.8 cd (9.3 cd since the mode change, 8-hour mode) |

- The surface-mount board is $24 cheaper per 10 than the through-hole one at JLCPCB (about $4 a board landed), and about $4.30 a board dearer than RowKraft's own build.
- It is also the dimmest of the two new boards: about half the through-hole build JLCPCB can fit, and about 40 % of the through-hole board with the Cree ovals. It is still above RowKraft at every hour.
- **Both updatedSimple columns are the quotes with the IP2312U charger** (2026-12-13 14:10 and 14:15), which the boards no longer have. The TP4056 build has ten fewer parts and eight fewer part numbers (six on the surface-mount board), the same counts as the first quotes with the MCP73831 ($155.08 and $133.96 at 01:00), and the TP4056 costs about $0.20 against the MCP73831's $0.65: expect about $150 for 10 through-hole boards and about $130 for 10 surface-mount ones. Not re-quoted.
- The JLCPCB quotes for the two new boards include the USB-C socket ($0.75 a board); RowKraft's has its USB-B socket among the hand-fitted parts.
- Not quoted: the through-hole board as bare PCBs with the Cree parts from Mouser, soldered by hand. Estimated in `combined/fab/quote.md` (2026-12-13): about $23 a board on JLCPCB's bare boards, and about $29 to $37 a board on OSH Park's (US-made, purple, $46.45 for 3 on its upload page or $185.85 for 12 or 20), with 24 LEDs, the charger IC and the USB-C socket to solder on each.

## Open

- D13's placement rows are unchecked in JLCPCB's preview on the updatedSimple boards: the through-hole one copies RowKraft's checked row (270, same footprint in the same place), the surface-mount 0805 is 90 from KiCad's turn. Look for the anode toward the top edge.
- Holder fit with the reference cell: check a sample.
- F1 on the through-hole board is a Bourns MF-R185 (1.85 A hold, JLCPCB C208484) drawn on KiCad's MF-RG300 footprint, which has the same 5.1 mm lead spacing: its body was not checked against D7 and D27, on paper or on a part.
- With the larger fuse a reversed cell pushes more current through D26 (5 A Schottky) before F1 opens than with the first 1.1 A fuse: F1 trips at about 3.7 to 4 A. Whether D26 survives the seconds F1 takes was not worked out.
- The solder hole under U1 has not been tried. At JLCPCB the paste on that land may run into the hole; ask them, or top the hole up by hand afterwards.
- No heat estimate for U1 at 1 A, and no temperature cut-off on charging.
- No TVS diode on VBUS (the d18650 board has one).
- The holder's 3D model is a stand-in. KiCad 10 has a footprint for the BH-18650-PC but not the STEP file it names, so BT1 uses the sister part's model (`BatteryHolder_MPD_BH-18650-PC2.step`, since 2026-12-13). That part has the same pins and pegs, but it is 19.0 mm tall against the BH-18650-PC's 21.3 mm and about 0.6 mm shorter. The renders and anything else that reads BT1's height from the model show the lower holder.
- The surface-mount board's new parts (OSRAM red, 2835 green, J4, J5, R9, R10, and D27's new place) have `cpl.csv` rows from KiCad's turns, not from JLCPCB's preview: the headers copy the d18650 board's checked offset (none, top side). Check the red's anode and the green's cathode in the preview.
- The 4-hour mode's heat in a closed tube is not worked out (see Two modes).
- `cpl.csv` rotations in both `fab/jlcpcb/` folders were not checked against JLCPCB's preview (the through-hole LEDs follow RowKraft's checked file). The TP4056 (U1) is in a new place and has not been through the preview: its row is 0, which is KiCad's 90 less the quarter turn JLCPCB's preview showed for the IP2312U in the same package; unchecked. D26 and D27 were the right way round on 2026-12-13. After the LED move every moved part's row was set from its new pads and its turn in KiCad (a bottom-side part turned by +d gets -d), not from a new export; half the LEDs and R2, R7 and R8 turned half a turn, so look at their polarity in the preview.
- One via pair carries the reverse-cell fault current to D26; doubled on 2026-12-13 after the Opus check.
- D26 leaks a few tens of microamps across the cell all the time (more when hot).
- DRC shows the same 6 errors as the RowKraft boards: the unused USB-B socket's pins under the switch.
