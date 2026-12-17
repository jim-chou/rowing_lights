# updatedSimple: the RowKraft light on a protected 18650

The RowKraft circuit with more energy and more LEDs, and nothing cleverer: no controller, no boost converter. It keeps RowKraft's 55 x 109 mm outline, lever switch and USB sockets (copied from `RowKraft/combined_usbc`), swaps the 1000 mAh pouch cell for a protected 18650 in a holder, doubles the LEDs to 12 red and 12 green, and charges the cell at 1 A with a TP4056 in place of RowKraft's 0.5 A charger. Drawn 2026-12-13; not built.

Three boards:

| Board | What it is |
| --- | --- |
| `bow/` | Through-hole: Cree 5 mm oval LEDs, axial resistors, the MPD holder. For hand soldering, or JLCPCB's through-hole assembly |
| `bow_smt/` | Board variant with surface-mount LEDs, resistors, capacitors, diodes and fuse, for JLCPCB assembly, and two jumpers for a 4-hour and an 8-hour mode (since 2026-12-13, below). The switch and the cell holder are still fitted by hand: no surface-mount holder is specified for protected cells |
| `bowstern_smt/` | Board variant of `bow_smt` that is the bow light or the stern light, by one jumper: six OSRAM red and six OSRAM green LEDs (2026-12-14, UX-17), plus 12 white ones (2026-12-15, UX-19; 24 before), and no 4-hour / 8-hour jumpers (2026-12-13, "Bow or stern by a jumper" below) |

## What changed from RowKraft

- **Cell and holder.** BT1 is an MPD BH-18650-PC holder on the battery face, where the pouch cell was. It is the only one-piece holder found whose maker says it takes protected cells (about 69 mm long). The reference cell is Liion Wholesale's "Protected 3500mAh 10A" (NCR18650GA inside, 69.1 x 18.6 mm, 3350 mAh minimum). The holder's cavity length is not dimensioned on its drawing, so check a sample with the cell before ordering boards.
- **Reverse-cell protection.** A cell in a holder can go in backwards. F1 (PTC fuse, 2 A hold, 1812 surface mount on all three boards since 2026-12-14, because the 1 A charge current passes through it too; the through-hole board had a radial 1.85 A part, UR-11) is in series with the cell and D26 (5 A Schottky) is across it after the fuse: a reversed cell drives D26, F1 opens, and the charger and LEDs see about -0.6 V until the cell's protection or F1 opens. That is past the -0.3 V limit of the TP4056's BAT pin; not tested (UR-9).
- **LEDs (moved to one edge on 2026-12-13).** 24 in place of 12, all along the long edge at x = 0 (absolute x 100; the left edge seen from the USB face, the right one from the battery face), like the d18650 board (DA-27). That edge faces the bow: the boards carry a `<--- BOW` arrow on the USB face and `BOW --->` on the battery face, at that edge just above the LEDs (y 70.2 and 67.6), and PORT (USB face) and STARBOARD (battery face) under J3. Each label is as large as the space there allows without new DRC findings: PORT 1.65 mm, the USB-face arrow 1.45 mm, and 1.15 mm for both on the battery face, where the switch body leaves 10.5 mm beside the edge. The USB face also carries "Austin Rowing Club" in 3.5 mm text, reading up the board between the holder's pegs (x 133.5) and the charger column (y 81 to 133). Above it is "Designed for" in 0.8 mm italics. Under it, in 0.8 mm text (the board's minimum), are the board name and LED count, the design's address (github.com/jim-chou/rowing_lights/tree/main/designs/updatedSimple) and "Based on RowKraft Beacon/Water Buffalo light". In the bottom corner away from the LEDs, a 17.1 mm QR code (29 modules of 0.59 mm, error correction M, KiCad's own barcode item) links to the repository, https://github.com/jim-chou/rowing_lights. That is as large as DRC allows: KiCad keeps 1 mm clear round a barcode, and the code sits 1.0 mm from BT1's peg pad on one side and from the rounded board corner on the other. On the surface-mount board, J5's reference sits above its header and J4's below its header, out of the text column (2026-12-13).
  - **Later the same day:** the "updatedSimple" line was dropped on both boards, leaving "12 red + 12 green, 18650". On the through-hole board the column is centred between the two long edges (x 127.5, x 120.8 to 134.2). "Austin Rowing Club" is 4 mm there (y 85 to 145), and the Red and Green labels are 1 mm, beside their resistors at x 119.9. Under the design link is a link to the board's own commit, `github.com/jim-chou/rowing_lights/commit/${BOARD_COMMIT}`. The hash is not kept in the board: `BOARD_COMMIT` is a text variable (Board Setup > Text Variables) whose default, `main`, is a working link. `common/fab/fab_outputs.py` fills in the hash when it makes the gerbers and renders: the last commit that changed the board, schematic, `bom.csv` or `cpl.csv`. The hash it used is in `fab/jlcpcb/board_commit.txt`. The surface-mount board carries the same commit line under its design link (added later on 2026-12-13, its own `BOARD_COMMIT` defaulting to `main`). "Designed for" is 2 mm on both boards (KiCad italic: serif fonts were tried, but Times New Roman needs 3.5 mm and Georgia 2.5 mm before DRC accepts their thin strokes), and it ends level with the start of "Austin". On the through-hole board, that puts the column 1 mm off centre, to keep it clear of the Green label and R8. After a change to any of those files, commit the change, then run `.venv/Scripts/python.exe common/fab/fab_outputs.py designs/updatedSimple/bow` (and `.../bow_smt`) and commit what it wrote. `--check` says whether the stamp is up to date. They stand in two staggered columns: 12 rows at 7.1 mm pitch from y 76.84, with an outer LED (cathode at x 108.67, the old left column's place) and an inner one (cathode at x 111.2) in each row, one red on the USB face and one green on the battery face, red and green swapping column from row to row. A single column at 3.4 mm pitch would put each LED's holes inside its neighbours' courtyards. Each bank of six shares one resistor, as before: rows 1 to 6 are bank A (red R2, green R1) and rows 7 to 12 bank B (red R7, green R8); R2 and R7 are 8.2 ohm, R1 and R8 10 ohm. The resistors and D27 stand in a column at x 117.5 beside the LEDs.
  - **Labels redone (evening of 2026-12-13), both boards.** The text links are gone. Two 14.3 mm QR codes sit side by side at the bottom of the USB face: "Github Link:" (the repository; 29 modules of 0.49 mm) at x 116.6 to 130.9, and "Commit link:" (`https://github.com/jim-chou/rowing_lights/commit/${BOARD_COMMIT}`; 33 modules of 0.43 mm) centred between BT1's pin 2 and the edge, both 2 mm from the bottom edge, with 1.5 mm captions above. KiCad does not fill text variables inside a barcode, so `fab_outputs.py` (0.2.0) writes the hash into the commit code on its temporary copy before plotting; a plot made any other way encodes the literal `${BOARD_COMMIT}`. The column reads "Designed for:" (2 mm KiCad italic), "Austin Rowing Club" (Gentium Book Basic bold italic), "12 red + 12 green, 18650" (1.2 mm), "Inspired by RowKraft Beacon/Water Buffalo light" (1.3 mm; "Based on" until 2026-12-14) and "Open source, MIT License" (1.2 mm). On the through-hole board Austin is 4 mm, the column is centred on y 103.8 with an empty line before "Inspired by", and the licence line is left of R4. On the surface-mount board J4/J5 and BT1's pins on one side and D26 and U1 on the other leave 11 mm instead of 15: Austin is 3.6 mm, the lines follow it with no empty line, and the licence line is right of R4, near the edge. Since the longer "Inspired by" wording (2026-12-14) that line ends left of D26, 0.7 mm clear of its outline, and the rest of the column moved left with it: 2.1 mm on `bowstern_smt`; on `bow_smt`, where J4 and J5's pins are in the way, Austin and "Designed for:" moved 0.55 mm and the LED line moved 1.95 mm left and down beside "Austin", below the "g". On the battery face, both boards carry "** Protected Battery Only **" (Rubik Bold, 1.8 mm) along both long sides of the holder, centered on it (y 115.6, moved up from 123 on 2026-12-14; 0.5 mm below exact center keeps the letters off a via), the second turned 180 degrees; BT1's "+" is 3.5 mm with a 0.7 mm stroke (changed on the board, so an update from the library would undo it), with a matching "-" bar below the holder. STARBOARD moved to the other side of the switch, beside CC1 and CC2, and the battery-face BOW label up to its old height. Both BOW labels are Rubik Bold (2.6 mm on the USB face, 2.2 mm on the battery face) with a drawn arrow (shaft and filled head) in place of the dashes. Gentium Book Basic and Rubik are both under the SIL Open Font License; the boards embed them (Board Setup > Board Data > Embedded Files, "Embed fonts"), so they plot the same on a machine without them. The bold-italic Gentium file had to be added there by hand: KiCad embedded only the bold one. Don't use Windows' own fonts here: they may not be redistributed in a public repository.
- **Cell off-centre.** With the other edge free of LEDs, the holder moved 6 mm towards it (BT1 centre at x 133.5 instead of 127.5), which leaves a 10 mm strip at x 145 to 155 for F1, D26 and the charger (U1, C1, C2, R3, R4). In the measured 56.3 mm bore, with the board on the tube's axis, the holder's end walls clear the wall by 0.60 mm (0.21 mm with the board's side play) if the holder is as tall as its datasheet's 21.3 mm, and 2.4 mm at the 19.0 mm of its sister part's 3D model; the reference cell itself clears it by 5 to 7 mm (UR-1, worked out in `designs/updatedSimple/review/antigravity_review_response.md` for AG-45). An earlier figure here, about 1 mm at 9.4 mm off-centre in a 55 mm bore, was wrong. The tall parts left near the wall are the radial capacitors C1 and C2 on the through-hole board (about 11 mm, with about 11.7 mm of room at x 151.5): check them in a tube.
- **Red and green fade together.** With plain resistors red would lose brightness more slowly than green as the cell runs down, so the colours would drift apart. D27, a 1N4001 in the red feed, takes about 0.78 V off the red rail, which makes the red current fall at about the rate the green does. Red stays within 20 % of green for the whole 8 hours.
- **Charger (changed twice on 2026-12-13).** U1 is a TP4056 linear charger set to 1 A: a full charge takes about 5 hours (4.5 to 5.5, depending on how hot the charger runs) instead of 8. It needs the same few parts as RowKraft's MCP73831, which cannot give more than 0.5 A: R4 sets the current (1200 / 1.2 kohm = 1 A), C1 and C2 are its input and output capacitors. 1 A is 60 % of the 1.675 A the cell's datasheet (NCR18650GA) allows at 10 to 45 C.
  - **Why not faster.** For some hours on 2026-12-13 both boards had the d18650 board's IP2312U switching charger at 1.35 A (about 3 hours to full; commits 1c01563 and bec306d). It needed an inductor and nine other small parts. The TP4056 was chosen instead for the short parts list and for hand soldering.
  - **The hole under U1.** The TP4056's ground pad is under its body, where an iron cannot reach. Its land has a 1.6 mm plated hole (footprint `ESOP-8_3.9x4.9mm_P1.27mm_EP2.3x3.1mm_SolderHole1.6mm` in `RowKraft.pretty`): solder the eight leads, turn the board over, and feed solder into the hole from the battery face until it wets the pad. U1 sits in the strip between the cell holder and the long edge without LEDs, so the hole is not under the holder. The pad is the ground and the heat path: left unsoldered, the charger overheats and throttles well below 1 A.
  - **Heat.** A linear charger turns the voltage it drops into heat: about 1.3 W in mid-charge and up to 2 W on a low cell. The TP4056 lowers its current by itself when it gets hot, which is why the charge time is a range. Not simulated.
  - **No temperature cut-off.** The TEMP pin is grounded, so nothing stops a charge in the cold (the IP2312U layout had a thermistor). The cell's datasheet halves the allowed current to 0.84 A between 0 and 10 C: charge indoors.
  - **Charge LED.** D13 is on while charging and off when the cell is full or the cable is out, as before: VBUS to D13 to R3 (3.3 kohm on the through-hole board; 1.2 kohm on the surface-mount boards since 2026-12-14, about 2.5 mA, so that R3 shares R4's part number, C17379, and one feeder fee goes) to the charger's CHRG pin, which pulls low while charging. The STDBY ("full") pin is left open. Since 2026-12-13 it stands on end between J1 and J2 at the top edge, as on the RowKraft USB-C board (RX-15), with the On/Off labels under it. On the through-hole board it is the 3 mm Everlight 204-10UYD/S530-A3-L (C85160), and its two leads come through under the lever switch's base: two more pth_inside_courtyard errors, accepted by the user like RowKraft's (8 in all; the surface-mount board, with an 0805 D13, has 6).
  - **Sockets (since 2026-12-14, UX-15).** Each socket feeds VBUS through its own SS54 Schottky (D52 for J1, D53 for J2, D54 for J3), so any sockets may be fitted together and two chargers at once are never joined. J3 has its own CC pull-downs R13, R14; R15 and R16 bleed an idle USB-C socket's VBUS. D55, an SMAJ5.0A, clamps VBUS after the diodes. Fit D52 with J1, and D54, R13, R14, R16 with J3. The diode drops about 0.45 V at 1 A.
  - **USB source.** The board draws 1 A from USB while charging. A 0.5 A port is too small; 2.0 kohm for R4 gives 0.6 A.
  - **Switch off to charge.** The LEDs are fed from the charger's output, so with SW1 on the charge never finishes (the LEDs draw more than the 100 mA at which the TP4056 stops), D13 stays lit, and a flat cell may not start charging at all. Nothing is damaged; RowKraft's board behaves the same way (UR-6). The battery face of all three boards says "OFF TO CHARGE" (Rubik Bold, 1.6 mm) under STARBOARD, beside SW1 and J2 (2026-12-14).
  - **Standby drain.** About 2 uA from the cell with no cable in, by JLCPCB's listing for this part; not checked in a datasheet.
- **Removed.** The push-button holes SW2.

## Run time and brightness

From `sim/runtime_model.py` (`sim/results_runtime.json`), +/-15 %. Intensity is the sum of the on-axis intensities of one face's LEDs, bare, with no tube.

| | Cell current, full | Hours to 3.0 V | Red, start / 8 h | Green, start / 8 h |
| --- | --- | --- | --- | --- |
| `bow`, parts list as drawn (Cree ovals, 8.2 and 10 ohm) | 409 mA | 13.7 | 28.4 / 16.6 cd | 34.7 / 16.1 cd |
| `bow`, as JLCPCB can fit it (straw-hat green, 12 and 12 ohm) | 359 mA | 14.6 | 20.8 / 12.8 cd | 21.1 / 13.0 cd |
| `bow_smt`, 8-hour mode (OSRAM red and 2835 green, 9.3 and 15.0 ohm in effect; since 2026-12-14) | 451 mA | 10.8 | 17.0 / 9.4 cd | 17.6 / 10.3 cd |
| `bow_smt`, 4-hour mode (3.9 and 5.6 ohm; since 2026-12-14) | 884 mA | 5.5 | 32.9 / 18.0 cd at 4 h | 31.7 / 18.3 cd at 4 h |
| `bow_smt` before 2026-12-14 (green 1.5 ohm, R10 3.9 ohm), with the green's datasheet curve | 523 mA (8-hour), 1208 mA (4-hour) | 9.3, 4.0 | | green up to 96 mA a LED in the 4-hour mode (rating 60) |
| `bow_smt` before the mode change (TUOZHAN red, 3528 green, 6.8 and 10 ohm) | 489 mA | 10.7 | 13.5 / 6.8 cd | 13.7 / 7.0 cd |
| `bowstern_smt`, jumper on bow (6 OSRAM red on 2 x 6.8 ohm after D27, an SS54; 6 OSRAM green on 2 x 43 ohm; since the evening of 2026-12-14, UX-17) | 549 mA | 7.8 | 27.9 / 17.8 cd at 6 h | 19.5 / 12.2 cd at 6 h |
| `bowstern_smt`, jumper on bow, earlier on 2026-12-14 (6 TUOZHAN red on 2 x 6.8 ohm after an M7, 12 TOGIALED green on 2 x 10 ohm; green on its datasheet curve, UR-13) | 580 mA | 8.6 | 15.2 / 5.7 cd | 23.0 / 10.0 cd |
| `bowstern_smt`, jumper on bow, before 2026-12-14 (12 OSRAM red, 10 ohm per bank of six) | 443 mA | 11.5 | 15.9 / 9.1 cd | 18.6 / 9.6 cd |
| `bowstern_smt`, jumper on stern (12 OSRAM JTLMS1 3000 K white, 10 ohm per bank of three, no diode; white, both columns; since 2026-12-15, UX-19) | 464 mA | 10.7 | 37.2 / 20.3 cd per face | (same LEDs) |
| `bowstern_smt`, jumper on stern, before 2026-12-15 (24 OSRAM JTLPS1 3000 K white, 10 ohm per bank of six) | 499 mA | 9.9 | 46.3 / 23.2 cd per face | (same LEDs) |
| RowKraft bow build (33 and 47 ohm, 1000 mAh) | 87 mA | 15.6 | 6.7 / 5.1 cd | 7.0 / 4.2 cd |
| RowKraft as photographed (15 and 27 ohm) | 180 mA | 7.3 | 13.9 cd at the start | 6.6 cd at the start |

- The resistor values come from the model's search (`--search`): at least 8 hours, every LED inside its rating for a low-voltage batch (as the model has it: the whole bank lowered together, UR-8). Since 2026-12-14 the 2835 green has a curve anchored at its datasheet's 2.8 to 3.6 V at 60 mA (3.2 V taken as typical, 2.8 V as the low batch; not measured, UR-7); before, it had the generic green curve, 0.7 V higher at 60 mA, which hid that `bow_smt`'s 4-hour mode overran the green's rating, red and green within 1.25x of each other from 0.5 h to 8 h, and of those the pair with the brightest dimmer colour at 8 h.
- 24 LEDs is what the LED edge holds in two staggered columns. The cell could feed more: the limit on brightness at 8 hours is the falling cell voltage, not the capacity.
- The light dims as the cell runs down, as RowKraft's does: at 8 hours it gives a little over half its starting intensity. It then keeps going, dimmer, to about 13.7 hours.
- The surface-mount LEDs are wide-angle parts (120 degrees in every direction), so for the same current they put about 40 % as much light on the axis as the ovals (about 100 x 45 degrees), and more above and below. Their figures are fluxes from the datasheets (red 21-34.5 lm at 150 mA, green 12-20 lm at 60 mA) turned into intensity as a Lambert emitter; the red's forward-voltage curve is fitted to OSRAM's graph.
- Lensed 2835 parts would put more of the light on the axis: JLCPCB lists JNJ red and green 2835 LEDs with 60 degree domes at catalogue figures of 8 cd at 60 mA (C7500161) and 5.3 cd at 20 mA (C7500149). Their datasheets were not read, and 60 degrees is narrower across the bow than the ovals' 100.

## Two modes (surface-mount board, 2026-12-13)

The surface-mount board has a 4-hour mode about twice as bright as its 8-hour mode. Each colour's feed has a mode resistor, R9 (2.7 ohm, 2010) in the red feed after D27 and R10 (4.7 ohm, 1210; 3.9 ohm 1206 before 2026-12-14) in the green feed after the switch, and a 3-pin 2 mm right-angle header beside it, J4 (red) and J5 (green), the same XKB part (C917590) as the d18650 board's jumpers. A cap on pins 1-2 shorts the resistor: 4-hour mode. A cap parked on pins 2-3 leaves it in: 8-hour mode. Set both the same; red and green are matched in either mode, not with one cap in each. Ship them parked (8-hour). The new nets are VGRN (green banks, after R10) and VRED_D (D27's cathode, before R9); D27 moved east of the resistor column to make room, with R10, J5, R9 and J4 beside it on the USB face.

- **LEDs.** Red: OSRAM GR JTLPS1.23-G7H4-45-1-150-R33 (C17189008), 619-626 nm (inside the COLREG red), rated 10 to 200 mA, 21-34.5 lm at 150 mA. Its large pad is the anode, as on the TUOZHAN part it replaces, so it keeps the `LED_PLCC_2835_REV` footprint; OSRAM's package mark is on the anode corner, so check the polarity in JLCPCB's preview. Green: TOGIALED TJ-S2835UG2W8TLC2G-A5 (C440448), the 60 mA 2835 version of the old 3528 green, 515-530 nm, on KiCad's `LED_PLCC_2835` (large pad the cathode). Both in stock at JLCPCB on 2026-12-13: 12,044 red and 4,545 green; the resistors and headers in thousands or more (1,045 headers).
- **Resistors.** Bank resistors R2, R7 3.9 ohm (2010) and R1, R8 5.6 ohm (1210, 0.5 W; 1.5 ohm 1206 before 2026-12-14, UR-7). In the 8-hour mode each bank sees its own resistor plus twice the mode resistor, as the feed carries both banks: 9.3 ohm red, 15.0 ohm green. Dissipation on a full cell: R2 and R7 0.30 W each and R1, R8 0.15 W in the 4-hour mode, R9 0.22 W and R10 0.12 W in the 8-hour mode. With a green batch at the datasheet's 2.8 V and a low-resistance cell (0.15 ohm), R1 and R8 reach 0.33 W in the 4-hour mode and R10 0.23 W in the 8-hour mode, hence 1210s. R1, R8 FOJAN FRC1210F5R60TS (C3013282), R10 FRC1210F4R70TS (C2999571). The jumper carries up to 0.55 A (rated 3 A).
- **Why not more.** With the green's datasheet curve (2026-12-14), searching R1/R8 and R10 together for at least 4 and 8 hours, every green under 90 % of its rating for a 2.8 V batch on a 0.15 ohm source, and red and green within 1.25x in both modes: 5.6 and 4.7 ohm give 18.0 cd for the dimmer colour at 4 hours (x1.03 red to green) and 9.4 cd at 8 hours (x1.10), worst green 41 mA, 884 mA from the cell in the 4-hour mode. The old 1.5 ohm put a 2.8 V green at 96 mA in the 4-hour mode, past its 60 mA rating (UR-7). The green's curve is still not measured: measure a few LEDs at 20, 40 and 60 mA before relying on the 4-hour mode.
- **Heat in the 4-hour mode.** About 3.7 W goes into the tube (LEDs, resistors, D27), against about 1.9 W in the 8-hour mode (on a full cell). A rough estimate puts the cell above 60 C on nights warmer than about 30 C; not simulated. Try it in a tube before relying on it in summer.
- **Green colour.** Both green parts, old and new, peak at about 525 nm, outside COLREG's green (about 494 to 508 nm). That is worse than the d18650 board, whose OSRAM OSLON green (492-512.5 nm groups) is nominally inside and only at the limit at low current (FR-3): here even a typical part is outside. The red is inside.
- **Through-hole board unchanged.** No 5 mm oval red rated above 50 mA was found in stock (Broadcom's 70 mA HLMP-HD30 is obsolete and less efficient), and the Cree parts show no stock at LCSC, Newark, Avnet or TME. At most about 1.35x is available there.
- **Cost.** Not re-quoted. The OSRAM reds cost about $0.27 each against $0.06, so components rise about $2.75 a board; R1 and R8 leave JLCPCB's basic library and R9, R10 and the headers are new, four more extended part numbers at $1.55 each in feeder loading. About $34 more for 10 boards. (2026-12-14: built up from the bow/stern board's quoted line prices instead, the whole board came to about $155 for 10; quoted the same day with the per-socket diodes at $156.99, the OSRAM reds $24.77 of it; see Cost.)

## Bow or stern by a jumper (`bowstern_smt`, 2026-12-13)

One board for both lights, in place of a separate stern parts list. It is a board variant of `bow_smt` (`variant_of` in its `board.json`), with the same outline, charger, fuse, switch, holder and USB sockets.

- **The jumper.** J4, a 3-pin 2.54 mm right-angle header (C5242196; 2 mm, C917590, before 2026-12-14), beside the LEDs on the USB face, its pins pointing at the top edge (the USB end) so the cap goes on from the lid end (turned on 2026-12-14; it pointed across the board before). Its middle pin is the switched cell (VSW). Seen from the USB face with the top edge up, BOW is the left pair and STERN the right (swapped on 2026-12-14): a cap on pins 2-3, the pair marked BOW, feeds the red and green LEDs; on pins 1-2, marked STERN, the white ones. Since 2026-12-14 it stands 9.5 mm nearer the top edge (pads at y 94.5), as far as it goes before its pin tips (y 82.0) reach the VBAT track at y 81.5; and 2 mm nearer the LEDs (centre x 127), so that pin 1 clears BT1's 3.2 mm peg hole at (133.5, 87.1) by 2.0 mm in plan and the header's body by 1.1 mm, in case the holder's peg comes through the board. Pad 3 sits on the VBOW track at x 124.2. With no cap nothing lights. Only one set can be lit. There are no 4-hour / 8-hour jumpers on this board: one jumper only.
- **USB-B socket fitted (2026-12-16, UX-21, user request).** J1, the full-size USB-B socket, is fitted as well as the USB-C socket J2: Mill-Max 897-43-004-90-000000 (stainless shell, as on RowKraft), soldered by hand after assembly like SW1 and BT1, since JLCPCB has none in stock (C3197714). Its SS54 D52 is placed by JLCPCB, on the line D26, D27 and D53 already use. Both were on the board and in the schematic, not flagged as not fitted, only left out of the parts lists, so no copper changed. J1's pads stay under SW1, as on RowKraft (the 6 accepted DRC errors). J3, the second USB-C, is still not fitted.
- **White LEDs (2026-12-15, UX-19, user decision).** 12 ams OSRAM GW JTLMS1.EM-GVH3-XX57-1-60-R33, 3000 K (C17215415, about $0.02 each at JLCPCB; also at DigiKey), 6 on each face: D28-D38 even on the USB face, D40-D50 even on the battery face (UX-20; D41-D51 odd for a few hours before), so each white has one at the same height on the other face. Those are the rows whose red or green position is empty, so no colour LED stands between a lit white and the edge. The other 12 positions keep their pads, not fitted. Until then it was 24 GW JTLPS1.EM-KKLL-XX57-1 (C5220765, the d18650 board's white), which Mouser lists as obsolete. Its large pad is the cathode, so it takes KiCad's `LED_PLCC_2835` as it is. Both faces are lit because the faces point abeam: the stern light's 135 degree arc is centred on the LED edge, pointing aft, and needs both. It also shows forward, except where the holder is in the way, which a stern light on a rowing shell may do (it is then an all-round white).
- **Where the LEDs stand.** On each face the colour LEDs are now one column, the outer one (x 107.4, 7.4 mm from the edge), and the whites the inner one (x 112.47), 12 rows at 7.1 mm on both. `bow_smt` staggers red and green between the two columns, which it inherited from the through-hole board's hole spacing; with whites in the same rows a stagger would make the colour and white anode rails cross on both layers. So six LEDs of each colour moved out (D20-D25, D14-D19). The colours have the edge because dead ahead is the bow light's weakest bearing, and the white has light to spare. Since 2026-12-14 only six of each are fitted. **Red and green are at the same heights, and so are the whites of the two faces (2026-12-15, UX-20, user request):** reds D7-D12 and greens D14-D19 back to back in rows 2, 4, 6, 8, 10 and 12 from the top, whites D28-D38 and D40-D50 (even) back to back in rows 1, 3, 5, 7, 9 and 11. D1-D6, D20-D25 and the odd ones of D29-D51 keep their pads, not fitted. From UX-17 to UX-20 the greens were on D1-D6, 7.1 mm above the reds. No copper moved, and every resistor still feeds three LEDs.
- **Feeds.** Bow: pin 3 (VBOW; pin 1 before 2026-12-14) goes straight to the green resistors and through D27 (SS54; an M7 before UX-17) to the red ones, so red still dims with the cell at green's rate. Stern: pin 1 (VWHT; pin 3 before 2026-12-14) goes to the white resistors with no diode, since there is no second colour to match.
- **Red and green LEDs (evening of 2026-12-14, UX-17, user decision).** Six ams OSRAM reds (GR JTLPS1.23-G7H4-45-1-150-R33, C17189008; D7-D12) and six ams OSRAM greens (GT JTLPS1.13-KKLN-25-1-150-R33, C17637249; D1-D6 then, D14-D19 since UX-20), two banks of three of each. Same footprints (red's large pad the anode, green's the cathode), so no copper moved; D14-D19 became DNP like D20-D25 (D1-D6 in their place since UX-20). `cpl.csv`: the reds went back to 180, as on `bow_smt`, the greens stay at 0. Both follow from JLCPCB's library footprints (the OSRAM red's large pad is on the other side from the TUOZHAN's, the OSRAM green's on the same side as the TOGIALED's); not yet seen in the placement preview. Why these: "Red brighter than green" below.
- **Red LEDs before that (2026-12-14, UX-14).** Six TUOZHAN S2-2835SRTA-150mA (C2827313, the d18650 board's red, $0.057 each) in place of twelve OSRAM GR JTLPS1.23 ($0.21 each at JLCPCB): D7-D12, two banks of three, about 60 mA each, where the twelve OSRAMs ran at 22.5 mA. Same footprint (`LED_PLCC_2835_REV`, large pad the anode), so no copper moved; D20-D25 are marked DNP in the schematic and on the board, and their rows left `bom.csv` and `cpl.csv`. 625-632 nm, inside the COLREG red. Its `cpl.csv` rows are KiCad's rotation plus 180 (0), checked in JLCPCB's preview. Fewer, brighter LEDs give about the same red for the same current in the model, but from six points 14.2 mm apart instead of twelve at 7.1 mm, and one failed LED takes a third of its bank's light.
- **Resistors.** All 1 % 2010, 0.75 W: R2, R7 (red) 6.8 ohm (FOJAN FRC2010F6R80TS, C3013311); R1, R8 (green) 43 ohm (FOJAN FRC2010F43R0TS, C7467404; 10 ohm before UX-17); R9-R12 (white) 10 ohm (FOJAN FRC2010F10R0TS, C2999588), one per three whites since UX-19. Until 2026-12-14 all eight were 10 ohm, one part number. For the TUOZHAN reds, 6.8 ohm came from the model with a forward-voltage curve read off the TUOZHAN datasheet's graph (about 1.95 V at 60 mA); the generic red curve the model had used for this part sits 0.4 V higher and pointed to 4.7 ohm, which would run the reds at 82 mA and miss 8 hours on an aged cell.

From `sim/runtime_model.py` (`bowstern_bow`, `bowstern_stern`), on the 3350 mAh cell:

| | Bow | Stern |
| --- | --- | --- |
| Cell current, full cell | 549 mA | 464 mA |
| Hours to 3.0 V (on 85 % of the capacity) | 7.8 (6.6) | 10.7 (9.1) |
| Per LED, full cell | red 78.7 mA, green 12.8 mA | 38.7 mA |
| Worst LED, low-voltage batch (rating) | red 88.7 mA (200), green 14.4 mA (200) | 42.7 mA (150) |
| One face, start / 6 h (bow), 8 h (stern) | red 27.9 / 17.8 cd, green 19.5 / 12.2 cd | 37.2 / 20.3 cd |
| One face, at 3.0 V | red 13.2 cd, green 8.9 cd (7.8 h) | |
| Each resistor, full cell (rated 0.75 W) | red 0.38 W, green 0.06 W | 0.13 W |

- **The LEDs before UX-17, with the green's datasheet curve (2026-12-14, UR-13):** the 2835 green comes out brighter than the generic curve made it, so red is only 0.57-0.66 of green over 8 hours, past the 1.25x match, and the cell gives 8.6 hours to 3.0 V (7.3 on an 85 % cell), short of 8. On that curve 18 ohm in place of 10 for the green banks would match (red 0.88-1.02 of green, 9.9 hours, 7.3 cd red at 8 hours). Not changed: measure the green first. The rest of this paragraph is from the generic curve.
- **Options studied for the bow setting (2026-12-14, UX-16). None was adopted; the board changed later that evening (UX-17, below).** `sim/runtime_model.py`'s method, +/-15 %, bare LEDs, green on its datasheet curve. "Margin" is how far one red's forward voltage can be below the others in its bank before it passes its rating on a full cell.

| Reds | Greens | Cell, full | Hours (aged) | Red, start / 8 h | Green, start / 8 h | Red / green, start to 8 h | Margin |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **6 x 150 mA, 2 x 6.8 ohm (the board then)** | **12, 2 x 10 ohm** | 580 mA | 8.6 (7.3) | 15.2 / 5.7 cd | 23.0 / 10.0 cd | 0.66-0.57 | 0.14 V |
| the same | 12, 2 x 18 ohm | 502 mA | 9.9 (8.4) | 15.5 / 7.3 cd | 15.2 / 8.3 cd | 1.02-0.88 | 0.14 V |
| 12 x 150 mA, 2 x 6.8 ohm | 12, 2 x 10 ohm | 590 mA | 8.3 (7.1) | 15.6 / 5.6 cd | 22.9 / 9.4 cd | 0.68-0.60 | 0.18 V |
| 12 x 150 mA, 2 x 3.3 ohm | 12, 2 x 10 ohm | 864 mA | 5.7 (4.8) | 28.0 cd / empty | 21.4 cd / empty | 1.31-1.06 (at 5.7 h) | 0.10 V |
| 12 x 150 mA, 2 x 6.8 ohm | 12, 2 x 22 ohm | 492 mA | 10.0 (8.5) | 16.0 / 7.9 cd | 13.1 / 7.3 cd | 1.23-1.08 | 0.18 V |
| 12 x 150 mA, 2 x 6.8 ohm | 6, 2 x 13 ohm | 534 mA | 9.3 (7.9) | 15.9 / 7.1 cd | 15.7 / 7.6 cd | 1.01-0.94 | 0.18 V |
| 12 x 60 mA (C2827311), 2 x 6.8 ohm | 12, 2 x 10 ohm | 579 mA | 8.6 (7.3) | 19.2 / 7.2 cd | 23.0 / 10.1 cd | 0.84-0.71 | 0.06 V |
| 12 x 60 mA, 43 ohm each | 12, 2 x 15 ohm | 507 mA | 9.8 (8.4) | 18.7 / 8.7 cd | 17.4 / 9.3 cd | 1.08-0.93 | large |

  - The user wants red brighter than green. With the greens as they are, that takes 3.3 ohm for the reds and leaves 5.7 hours, so red brighter and 8 hours needs less green: 12 reds on 6.8 ohm with 22 ohm for the greens does both.
  - The 60 mA red gives about 1.27 times the light per mA, but on shared resistors one LED 0.06 V low passes its rating. It is only usable with a resistor per LED, which needs the red column rerouted (not tried). The twelve OSRAM reds match best without other changes, but cost about $2 a board more: ruled out by the user.
  - Currents then, against the maximum: red 59 of 150 mA (40 %), green 19 of 60 mA (31 %), white 21 of 250 mA (8 %, four banks of six). One red 0.10 V below its bank takes about 130 mA.
  - Candela already weights light by the day-adapted eye. A dark-adapted eye sees green better than that from the corner of the eye, one more reason to want red the brighter.
- **Red brighter than green (evening of 2026-12-14, UX-17): on the board.** The user wants red always brighter than green, LEDs that can also be bought in the USA, at least 6 hours, and then more light in exchange for run time (6 hours on an aged cell). Six OSRAM reds and six OSRAM greens do it, with D27 an SS54 (C22452) in place of the M7. In the model, by the resistors (R2, R7 red / R1, R8 green), LED chips at 25 C unless said otherwise:

| Red / green | Cell, full | Hours (aged) | Start, red / green | At 6 h, red / green | Red / green | Red / green, 60 C chips |
| --- | --- | --- | --- | --- | --- | --- |
| 10 / 62 ohm (first proposal) | 400 mA | 10.8 (9.2) | 20.3 / 14.3 cd | 14.6 / 10.1 cd | 1.42-1.50 | 1.06-1.12 |
| 7.5 / 47 ohm | 508 mA | 8.4 (7.2) | 25.8 / 18.1 cd | 17.1 / 11.8 cd | 1.42-1.49 | 1.06-1.11 |
| **6.8 / 43 ohm (the board)** | **549 mA** | **7.8 (6.6)** | **27.9 / 19.5 cd** | **17.8 / 12.2 cd** | **1.43-1.49** | **1.06-1.11** |
| 6.2 / 39 ohm | 591 mA | 7.2 (6.1) | 30.0 / 21.2 cd | 18.2 / 12.6 cd | 1.41-1.47 | 1.05-1.10 |

  - A new cell no longer reaches 8 hours: the user chose light over the 8-hour preference. The model is good to about +/-15 %, so the aged cell's 6.6 hours could be 5.6: time a board.
  - Why the diode: this green needs only 2.3 V, so it fades slowly; with the M7's 0.75 V drop red would fade faster. With the SS54 they fade together.
  - Red dims more than green as it warms (datasheet graphs): at 45 C chips the ratio is about 1.20-1.25, at 60 C 1.06-1.11, and somewhere near 67 C (extrapolated) green would take the lead. How warm the chips get in the tube has not been worked out; the board now takes 2.2 W from a full cell.
  - Sharing: one red 0.10 V below its bank takes 114 mA, 0.20 V below 151 mA (rating 200).
  - Part spread: the dimmest red group with the brightest green one gives 0.63 of these ratios, so no balanced value is safe for every batch. Measure red against green on the first boards and change R1, R8 if needed.
  - The greens run at 13 mA falling to 6, from about the third hour under the 10 mA minimum in their datasheet: they may match each other less well there, and their colour is some nm longer than 525 nm, further outside the COLREG green.
  - US stock, Mouser, 2026-12-14: red 43,425, green 29,559, $0.33 each ($0.16 at 100). JLCPCB: 12,044 and 10,167. The LEDs cost about $2.77 a board against $0.95 before (10 boards), the whole board $1.76 more, $0.12 of it J4's 2.54 mm header: $157.19 for 10, quoted 2026-12-14 23:40 ($154.54 since UX-19), with the LEDs' directions checked in the preview (`bowstern_smt/fab/quote.md`).
  - A legal green would need a new footprint: the review names ams OSRAM's 495 nm SYNIOS P2222 (C45579806, also at Mouser). Not studied here.
  - Full review and check: `review/antigravity_review_response.md`, AG-169 to AG-175.
- Bow, with the six TUOZHAN reds, on the old generic green curve (2026-12-14): red 0.85-0.91 of green over the 8 hours. The cheaper red draws more current for its light, so the cell runs down faster: 530 mA against 443 mA with the twelve OSRAMs, 9.8 hours to 3.0 V against 11.5, and at 8 hours 7.1 cd red and 7.8 cd green against 9.1 and 9.6 (about a fifth less). Still 8.3 hours on a cell at 85 % of its capacity. The red's brightness is the datasheet's 16-24 lm at 150 mA taken as linear in current, as d18650 does; at 60 mA real LEDs give a little more per mA than that.
- With the twelve OSRAMs it was `bow_smt`'s 8-hour mode within a few percent, by other resistors: 10 ohm per bank where that board has 3.9 + 2.7 x 2 and 1.5 + 3.9 x 2, red and green within 1.16x.
- Stern (since UX-19): 10 ohm leaves 9.1 hours on a cell at 85 % of its capacity, an hour more than the 8 asked for. Astern, where each face is seen edge on, d18650's tube study found roughly a third of one face's on-axis sum: about 7 cd at 8 hours, against the 4.3 cd a 2 nm light needs. That ratio is d18650's, not worked out for this board.

- **Fewer whites, sold in the USA (2026-12-14, UX-18): studied, not on the board.** Superseded by UX-19 below. The white of that day (24 GW JTLPS1.EM) is obsolete at Mouser. For 8 hours on an aged cell, 8 Lumileds L128-4070HA35000H1 (4000 K, 113,968 at Mouser) on the 10 ohm resistors already fitted run 8.2 h aged and give 32.9 cd a face over those 8 hours, against 31.2 cd from the 24 whites now. JLCPCB does not have them. Its colour margin inside the COLREG white is smaller (0.0015 for the whole 4000 K bin, 0.0077 at 3000 K). Table, the OSRAM alternative and the check: `review/antigravity_review_response.md`, AG-176 to AG-182. The white's light figures on this page were corrected the same day (AG-176): they were 54.1 and 29.0 cd.
- **US parts list for the same bare board (2026-12-15, UX-19).** `bowstern_smt/fab/bom.csv` lists a part sold by DigiKey for every fitted position, with no change to the copper; `fab/jlcpcb/bom.csv` stays the list for boards JLCPCB assembles. All 19 lines were in stock at DigiKey on 2026-12-15: $15.80 a board for 10 boards ($22.06 for one), $7.74 of it the switch and holder. With the USB-B socket J1 and its diode D52 (2026-12-16, UX-21), 20 lines, $18.11 a board for 10 ($24.99 for one), at DigiKey's prices of 2026-12-16 for the two added parts; without bare board, assembly, shipping, tax and the cell. Both builds use the same red, green and white LEDs, USB-C socket and holder. Since the evening of 2026-12-15 the US list has the sealed (IP67) Omron D2VW-5L3-1HS as SW1 (user's choice, UR-21): $0.90 a board more than the unsealed V-154-1C25, on the same two holes, with COM wired to SW1's pad 2 (VBAT) and NO to pad 1 (VSW). Its solder terminals are not sealed: coat the joints. The V-154-1C25 stays as the alternate, and the costs of the JLCPCB builds still count it.
  - Different parts: the charger (3PEAK TPB4056B2X for the TP4056, which DigiKey sells only on modules), J4 (Harwin M20-8890345), the Schottky diodes (Comchip CDBA540-HF, true SMA case), the fuse (Bel 0ZCG0200AF2B), and the resistors, capacitors and charge LED by brand only.
  - Checked against the makers' datasheets: the white's pads and polarity, the charger's pinout, charge-current formula, float voltage and pad, J4's land and pin length, the diodes' case, and the fuse's land and ratings. Not checked: no board has been built with these parts.
  - **White LED sold by both: on the board since 2026-12-15, 12 of them (user decision).** OSRAM GW JTLMS1.EM-GVH3-XX57-1-60-R33, 3000 K: C17215415, 14,288 at JLCPCB (live page), 84,010 at DigiKey, both 2026-12-15. 24 on the fitted 10 ohm resistors run 8.2 h on an aged cell and give 28.7 cd a face over those 8 hours (the white before: 8.4 h, 31.2 cd). 12 of them, three a bank, on the same resistors: 9.1 h and 26.1 cd, so half the LEDs and 0.7 hours more for a sixth less light than the 24 before. Its colour bin keeps 0.013 inside the COLREG white. The Cree JE2835 2700 K fits too, but JLCPCB had 58. The Lumileds of UX-18 is not at JLCPCB, so it is dropped.

**Open.**

- J4 was turned and moved after the quote (now at 129, 104, rotation 180 in `cpl.csv`): its new row was checked in JLCPCB's preview the same day (tails on the pads, pins to the top edge) and the total is still $158.17.
- Quoted at JLCPCB on 2026-12-15 at 11:03 with the 12 new whites (UX-19): **$154.54 for 10 boards assembled** (`bowstern_smt/fab/quote.md`; the LEDs moved to the same heights afterwards, UX-20, with the same parts, not uploaded again), about $26.50 a board landed, before the switch, holder and cell. Nothing is in the cart.
- **The whites' direction is not confirmed by JLCPCB's preview**, which draws no body for C17215415. Their `cpl.csv` rows (USB face 0, battery face 180) follow from the part's library footprint, whose large cathode pad is on the other side from the old white's, and agree with the greens, which the preview did confirm. Before an order, choose "Confirm Parts Placement: Yes" and check them.
- Earlier: quoted at JLCPCB on 2026-12-14 at 10:46, with the six TUOZHAN reds and the per-socket diodes and VBUS clamp (UX-15): **$139.63 for 10 boards assembled** (`bowstern_smt/fab/quote.md`; $136.94 at 00:56 before UX-15), about $24.30 a board landed, before the switch, holder and cell. The reds are $3.61 of it; with the twelve OSRAMs it was $158.17, the reds $24.77. Nothing is in the cart.
- JLCPCB's preview draws no body for the 6.8 ohm part (C3013311), only its pads and a placement mark; its rows are the 10 ohm parts' old ones.
- JLCPCB's placement preview showed two LED groups reversed, now corrected in `cpl.csv`: the USB-face whites (to 180, for the white of that time) and the greens (to 0). The green part's datasheet drawing agrees with the footprint (small pad the anode, large pad the cathode), so the board is right and only the placement rows were wrong. `bow_smt/fab/jlcpcb/cpl.csv` had the same error and its 12 green rows were turned by the same half turn on 2026-12-14, without a preview of that board: an order of `bow_smt` before that date's files would have had its green LEDs fitted backwards.
- Heat: in every row the two faces' LEDs are back to back (colour and white rows alternate), so a lit pair heats the same spot of the board from both sides; only one set is lit. Stern mode puts 1.3 W in the whites and 0.5 W in the resistors on a full cell; not worked out for the tube.
- The white's colour through the tube is taken from d18650, whose white is another 3000 K part (0.0074 inside the COLREG white region there; the new white's bin is 0.013 inside on its own, bare).
- The white LED's 3D model (`3dmodels/LED_PLCC_2835_white.wrl`) and SPICE model (`models/spice/LED_white_2835_JTLMS1_generated.lib`) are generated, not the maker's; the SPICE model is not assigned to the symbols and was checked in ngspice (2026-12-15). The red's SPICE model (`models/spice/LED_red_2835_TUOZHAN_generated.lib`, 2026-12-14) is generated too, from the TUOZHAN datasheet, and was checked in ngspice; not assigned to the symbols. The red 3D model is the generated 2835 body drawn for the OSRAM.
- The white-bank part of the schematic is wired; the rest keeps `bow_smt`'s net labels.

## Cost, 10 boards assembled by JLCPCB (2026-12-14)

Quotes in `bow/fab/quote.md` and `bow_smt/fab/quote.md`; RowKraft's in `designs/RowKraft/combined/fab/quote.md` (2026-12-12 15:00). Landed adds shipping, JLCPCB's flat 35 % duty and 8.25 % sales tax. Hand-fitted parts are bought in the US: the switch for all three, the USB-B socket for RowKraft and `bowstern_smt` (since 2026-12-16), the cell holder for the two updatedSimple boards. No cell in any figure.

| | RowKraft `jlcpcb` build | `bow` (through-hole) | `bow_smt` |
| --- | --- | --- | --- |
| JLCPCB total | $123.21 | $154.01 | $156.99 |
| of which components | $21.33 | $38.32 | $46.57 |
| of which hand soldering, manual assembly, fixture | $26.95 | $32.16 | none |
| of which feeders and stencil | $9.82 | $17.57 | $42.89 |
| Landed, a board | $21.76 | $26.32 | $26.69 |
| Hand-fitted parts, a board | $7.04 | $8.57 | $8.57 |
| **All-in, a board** | **$28.80** | **about $34.90** | **about $35.30** |
| Dimmer colour at 8 h | 4.2 cd | 12.8 cd | 9.3 cd (8-hour mode) |

- **Both updatedSimple columns are the boards as they are now**, quoted 2026-12-14 at about 10:40 after the per-socket diodes and VBUS clamp (UX-15). The through-hole board was $150.84 before (2026-12-13 22:55) and $169.40 with the IP2312U. The surface-mount one was last quoted at $144.93 with the IP2312U and the older LEDs (2026-12-13 14:15); since then the OSRAM reds ($24.77 of its $46.57 of components) and the mode jumpers have made it the dearer of the two by $2.98, after an estimate of about $153.50 before D55.
- The surface-mount board has 17 feeders at $1.55 and a two-sided stencil where the through-hole one pays for hand soldering, manual assembly and a fixture; the two come out within $3 of each other. It is about $6.50 a board dearer than RowKraft's own build all-in.
- In its 8-hour mode it is also the dimmer of the two new boards at 8 hours: 9.3 cd for the dimmer colour, about 75 % of the through-hole build JLCPCB can fit (12.8 cd) and about 60 % of the through-hole board with the Cree ovals (16.1 cd). Its 4-hour mode gives 17.6 cd at 4 hours. It is still above RowKraft at every hour.
- The JLCPCB quotes for the two new boards include the USB-C socket ($0.75 a board); RowKraft's has its USB-B socket among the hand-fitted parts.
- Not quoted: the through-hole board as bare PCBs with the Cree parts from Mouser, soldered by hand. Estimated in `bow/fab/quote.md` (2026-12-13): about $23 a board on JLCPCB's bare boards, and about $29 to $37 a board on OSH Park's (US-made, purple, $46.45 for 3 on its upload page or $185.85 for 12 or 20), with 24 LEDs, the charger IC and the USB-C socket to solder on each.

## Cost model (2026-12-14)

Generated by `report/cost_model.py` from each board's JLCPCB quote (its `board.json` "quote" and "cost") and the design's battery and options (`design.json` "battery", "cost_options", "cost_note"); the tables between the model markers are rewritten by `.venv/Scripts/python.exe report/cost_model.py --design updatedSimple --write`, so don't edit them by hand. The same assumptions as the d18650 report's cost model: bare boards at JLCPCB's prices for each batch size (scaled to the $13.00 these quotes showed for 10), duty at JLCPCB's flat 35 % on the boards and 90 % on the stencil, 8.25 % sales tax on everything and the shipping, JLCPCB shipping at $30 + $1 a board, and $40 brokerage per order. Parts, assembly and fees scale from the quote: one setup, stencil, fixture and feeder charge per assembly order, the rest per board. Hand-fitted parts bought in the US pay sales tax but no duty. The reference, RowKraft's pair of boards, is $70 a pair plus $10 shipping a order, with tax.

A boat takes a bow and a stern light. `bow` and `bow_smt` are bow lights only, so their options use a `bowstern_smt` board as the stern light, set by its jumper, in its own assembly order. Option C uses `bowstern_smt` at both ends, one order of twice as many boards. Every board adds SW1 and the cell holder ($7.92 before tax) and the protected cell ($11.99, $11.76 at 3-24; no price known for more; shipping $9.00 + $0.035 a cell). Quotes: `bow/fab/quote.md` 10:41, `bow_smt/fab/quote.md` 10:43, `bowstern_smt/fab/quote.md` 10:46, all 2026-12-14.

**JLCPCB cost per board, without the setup fees** (bare board, parts and assembly; no cell, no hand-fitted parts, no shipping or duty)

<!-- model: per_board -->
| Boards per order | A: updatedSimple board, through-hole | A: updatedSimple board, bow or stern by a jumper (stern) | B: updatedSimple board, surface-mount variant (bow) | B: updatedSimple board, bow or stern by a jumper (stern) | C: updatedSimple board, bow or stern by a jumper |
| --- | --- | --- | --- | --- | --- |
| 5 | $7.62 | $7.00 | $7.04 | $7.00 | $7.00 |
| 10 | $6.84 | $6.22 | $6.26 | $6.22 | $6.22 |
| 20 | $6.58 | $5.96 | $6.00 | $5.96 | $5.96 |
| 50 | $6.32 | $5.70 | $5.74 | $5.70 | $5.70 |
| 100 | $6.19 | $5.57 | $5.61 | $5.57 | $5.57 |
<!-- end model -->

<!-- model: breakdown -->
**Option A (Through-hole bow, bow/stern board at the stern): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $457 | $49 | $40 | $102 | $42 | **$690** |
| 10 | 20 | $721 | $60 | $40 | $122 | $64 | **$1,007** |
| 15 | 30 | $987 | $70 | $40 | $143 | $87 | **$1,327** |
| 20 | 40 | $1,253 | $80 | $40 | $164 | $110 | **$1,647** |
| 25 | 50 | $1,517 | $91 | $40 | $184 | $133 | **$1,965** |
| 30 | 60 | $1,781 | $101 | $40 | $205 | $155 | **$2,283** |
| 50 | 100 | $2,839 | $142 | $40 | $286 | $246 | **$3,554** |
| 100 | 200 | $5,473 | $246 | $40 | $488 | $472 | **$6,718** |

**Option B (Surface-mount bow, bow/stern board at the stern): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $463 | $49 | $40 | $108 | $42 | **$703** |
| 10 | 20 | $724 | $60 | $40 | $127 | $65 | **$1,016** |
| 15 | 30 | $987 | $70 | $40 | $147 | $87 | **$1,332** |
| 20 | 40 | $1,250 | $80 | $40 | $167 | $110 | **$1,648** |
| 25 | 50 | $1,511 | $91 | $40 | $187 | $132 | **$1,961** |
| 30 | 60 | $1,773 | $101 | $40 | $206 | $155 | **$2,275** |
| 50 | 100 | $2,818 | $142 | $40 | $284 | $244 | **$3,529** |
| 100 | 200 | $5,424 | $246 | $40 | $475 | $468 | **$6,652** |

**Option C (Bow/stern board at both ends): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $370 | $49 | $40 | $63 | $35 | **$557** |
| 10 | 20 | $642 | $60 | $40 | $83 | $58 | **$883** |
| 15 | 30 | $913 | $70 | $40 | $103 | $81 | **$1,206** |
| 20 | 40 | $1,183 | $80 | $40 | $122 | $104 | **$1,529** |
| 25 | 50 | $1,453 | $91 | $40 | $141 | $127 | **$1,853** |
| 30 | 60 | $1,723 | $101 | $40 | $160 | $150 | **$2,175** |
| 50 | 100 | $2,801 | $142 | $40 | $236 | $243 | **$3,462** |
| 100 | 200 | $5,482 | $246 | $40 | $422 | $473 | **$6,663** |

**All options, delivered**

| Boats | A: bow board | A: stern board | A: order total | B: bow board | B: stern board | B: order total | C: per board | C: order total | Lowest-cost option |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | $66.72 | $71.34 | $690 | $69.44 | $71.22 | $703 | $55.74 | $557 | C, by $133 |
| 10 | $48.91 | $51.77 | $1,007 | $49.81 | $51.75 | $1,016 | $44.15 | $883 | C, by $124 |
| 15 | $43.09 | $45.38 | $1,327 | $43.40 | $45.37 | $1,332 | $40.21 | $1,206 | C, by $121 |
| 20 | $40.18 | $42.18 | $1,647 | $40.20 | $42.19 | $1,648 | $38.24 | $1,529 | C, by $118 |
| 25 | $38.39 | $40.21 | $1,965 | $38.23 | $40.22 | $1,961 | $37.05 | $1,853 | C, by $108 |
| 30 | $37.19 | $38.90 | $2,283 | $36.92 | $38.91 | $2,275 | $36.24 | $2,175 | C, by $100 |
| 50 | $34.79 | $36.28 | $3,554 | $34.29 | $36.29 | $3,529 | $34.62 | $3,462 | C, by $67 |
| 100 | $32.93 | $34.25 | $6,718 | $32.26 | $34.26 | $6,652 | $33.32 | $6,663 | B, by $11 |
<!-- end model -->

**Delivered cost per boat**, both lights with their cells and hand-fitted parts (the lowest in each row in bold)

<!-- model: per_boat -->
| Boats | A: Through-hole bow, bow/stern board at the stern | B: Surface-mount bow, bow/stern board at the stern | C: Bow/stern board at both ends | RowKraft |
| --- | --- | --- | --- | --- |
| 5 | $138.06 | $140.66 | $111.48 | **$77.94** |
| 10 | $100.68 | $101.56 | $88.31 | **$76.86** |
| 15 | $88.47 | $88.78 | $80.42 | **$76.50** |
| 20 | $82.36 | $82.39 | $76.47 | **$76.32** |
| 25 | $78.60 | $78.45 | **$74.10** | $76.21 |
| 30 | $76.09 | $75.83 | **$72.48** | $76.14 |
| 50 | $71.07 | $70.58 | **$69.25** | $75.99 |
| 100 | $67.18 | **$66.52** | $66.63 | $75.88 |
<!-- end model -->

## Open

- D13's placement row is unchecked in JLCPCB's preview on the through-hole board, which copies RowKraft's checked row (270, same footprint in the same place). The surface-mount 0805 (90) was checked in `bow_smt`'s preview on 2026-12-14: anode toward the top edge, as it should be.
- Holder fit with the reference cell: check a sample.
- F1 on the through-hole board was a Bourns MF-R185 (radial, 12.0 x 18.4 x 3.0 mm at most) drawn on the smaller MF-RG300 outline: on paper it overlapped D26's cathode pad and was too tall for the tube at its outer edge, and it could not move inward without its leads coming through under the cell holder. Since 2026-12-14 it is the surface-mount boards' 1812 PTC (LUTE 1812L200/16GR, C18198340), in the same place as on `bow_smt` (UR-11). Its footprint courtyard is now the part's real size.
- The 1812 fuse (2 A hold, 4 A trip, trips in at most 2 s at 8 A) behaves much like the 1.85 A radial one here. With the larger fuse a reversed cell pushes more current through D26 (5 A Schottky) before F1 opens than with the first 1.1 A fuse: F1 trips at about 3.7 to 4 A. Whether D26 survives the seconds F1 takes was not worked out.
- The solder hole under U1 has not been tried. At JLCPCB the paste on that land may run into the hole; ask them, or top the hole up by hand afterwards.
- No heat estimate for U1 at 1 A, and no temperature cut-off on charging.
- No TVS diode on VBUS (the d18650 board has one).
- The holder's 3D model is a stand-in. KiCad 10 has a footprint for the BH-18650-PC but not the STEP file it names, so BT1 uses the sister part's model (`BatteryHolder_MPD_BH-18650-PC2.step`, since 2026-12-13). That part has the same pins and pegs, but it is 19.0 mm tall against the BH-18650-PC's 21.3 mm and about 0.6 mm shorter. The renders and anything else that reads BT1's height from the model show the lower holder.
- The surface-mount board's new parts (OSRAM red, 2835 green, J4, J5, R9, R10, and D27's new place) have `cpl.csv` rows from KiCad's turns, not from JLCPCB's preview: the headers copy the d18650 board's checked offset (none, top side). Check the red's anode and the green's cathode in the preview. Since 2026-12-14 the bow/stern board's preview has settled part of this for the same parts: the red's large pad is the anode at 180 in the outer column (D7-D12 here are 180), and the greens' 12 rows were turned to match (D1-D6 0, D14-D19 180). `bow_smt`'s own preview, checked later on 2026-12-14 (`bow_smt/fab/quote.md`): both red columns (D7-D12 at 180, D20-D25 at 0), both green columns, D13, J4, J5, R9 and R10 are right; no row changed.
- The 4-hour mode's heat in a closed tube is not worked out (see Two modes).
- `cpl.csv` rotations in both `fab/jlcpcb/` folders were not checked against JLCPCB's preview (the through-hole LEDs follow RowKraft's checked file). The TP4056 (U1) row is 0 (KiCad's 90 less the quarter turn JLCPCB's preview showed for the IP2312U in the same package); it was checked in the 2D preview of the through-hole board's 2026-12-13 22:55 quote (pin-1 mark on pad 1, leads on the pads). The surface-mount boards use the same row and place. D26 and D27 were the right way round on 2026-12-13. After the LED move every moved part's row was set from its new pads and its turn in KiCad (a bottom-side part turned by +d gets -d), not from a new export; half the LEDs and R2, R7 and R8 turned half a turn, so look at their polarity in the preview.
- One via pair carries the reverse-cell fault current to D26; doubled on 2026-12-13 after the Opus check.
- D26 leaks a few tens of microamps across the cell all the time (more when hot).
- DRC errors, all pth_inside_courtyard and accepted: `bow` 8 (6 from the unused USB-B socket J1's pads under SW1, as on the RowKraft boards, and 2 from D13's through-hole leads under the switch), `bow_smt` 6 (J1 only).
