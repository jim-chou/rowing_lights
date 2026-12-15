# powerOnly: a 12 V supply for a light on the cap

A board with no LEDs. It goes in the RowKraft Beacon's tube in place of the RowKraft board and gives 12 V to a ready-made, USCG-certified 12 V bow light mounted on the screw cap. Drawn 2026-12-15 from `updatedSimple/bowstern_smt`, whose outline and USB-C socket it keeps. The same day the USB-B socket was taken off, the 12 V socket moved to the middle of the top edge, and the lever switch gave way first to a sealed toggle and then to a sealed push button with a latch circuit. **Not built, not quoted.**

| | |
| --- | --- |
| Source of truth | `board/kicad/powerOnly.kicad_sch`, drawn with net labels. Edit only this one |
| Generated | `board/kicad/wired.png`, the same circuit with drawn wires: `.venv/Scripts/python.exe common/fab/wired.py designs/powerOnly/board/kicad/powerOnly.kicad_sch` |
| To read the circuit | `board/kicad/netlist.md` (`python common/fab/netlist_md.py <the .kicad_sch>`) |
| Gerbers and renders | `.venv/Scripts/python.exe common/fab/fab_outputs.py designs/powerOnly/board` |
| Simulations | `sim/README.md` |

## How it works

USB-C feeds an IP2312U charger at 1.48 A. Two 18650 cells in parallel sit in one Keystone 1049 holder, each behind its own 2 A resettable fuse and XB5352A protector. A push button works a latch, which turns a P-channel MOSFET on and off, and that feeds a TPS55340 boost converter set to 12.13 V. The light plugs into J4, a JST PH 2-pin side-entry socket at the middle of the top edge.

- **The button (SW1)** is a C&K KSC641J LFS, sealed to IP67, 7.7 mm tall, facing up from the board at the top left. One press turns the light on, the next turns it off. It carries only about 70 uA; the current goes through Q1. **The cap does not work it:** press it before screwing the cap on, and the light stays on until it is pressed again.
- **The latch (U5, MAX16054)** ignores contact bounce (50 ms) and drives Q1 (DMP2035U, 23 to 45 mohm). It always starts off when cells are fitted, or after a protector has cut off and come back.
- **Off is not quite zero.** U5 stays on the cells and draws 7 uA typical, 20 uA at most: under 0.2 Ah a year from 6.7 Ah of cells.
- **Soft start.** R17 and C19 turn Q1 on over about a millisecond, so charging C9 and C10 takes 2.2 A at most from the cells in simulation, not the 40 A or so calculated for a plain switch.
- **Finger room:** about 14 mm between the button and the tube wall, calculated.

- **Output:** 12.13 V, 0.4 A continuous from two cells, 0.3 A from one (design limits, not measured). Pin 1 of J4 is +, marked on the board. JST rates a PH contact at 2 A.
- **The cable.** The cap takes about two turns to screw on, so the cable needs enough slack to twist twice, and a soft two-wire cable (silicone, stranded). Unplug it at J4 to take the cap right off. Its length, how it seals through the cap and how many openings it survives have not been tried.
- **Run time,** calculated, +/-15 %, with two 3350 mAh cells and a light of constant power:

| Light at 12 V | Two cells | One cell |
| --- | --- | --- |
| 1.5 W | 14.4 h | 7.1 h |
| 2.5 W | 8.6 h | 4.2 h |
| 3.5 W | 6.0 h | 2.9 h |
| 5.0 W | 4.1 h | 1.9 h (above the one-cell limit) |

- **Charging** takes about 5 hours (two cells at 0.74 A each), with the switch off. D13 is lit while charging. No charging below about 11 C or above about 48 C at TH1.

## Why these chips

Asked for: a power-bank chip that charges and protects, or one chip with a 12 V output. None fitted.

| Looked at | Why not |
| --- | --- |
| IP5356M, IP5328P (power-bank chips with 12 V) | Their 12 V is a fast-charging voltage: the load has to ask for it over USB, and a plain light cannot. The IP5356M also turns its output off below about 60 mA. The IP5328P is from a search summary; its datasheet was not read |
| IP5306 (common power-bank chip) | 5 V output only, so a 12 V converter is needed anyway, and it turns off at light load (from a secondary source) |

So: the charger and protector already used on d18650, and a separate boost converter that runs as long as the power is on. The TPS55340 has a 5 A switch, works from 2.9 V and is the costliest part, $3.32 at JLCPCB.

## Limits and open points

1. **A reversed cell beside a good one.** The holder is not keyed. The good cell then puts about -8 V across the reversed cell's protector, which is rated to -6 V. The fuses limit what follows. One reversed cell on its own stays inside the rating. Test on the bench before anyone else fits cells.
2. **Waking up.** A protector may stay off after its cell is fitted until USB is connected once. Bench test.
3. **Nearly empty.** Nothing turns the light off cleanly: the converter stops at about 2.5 V and the cells recover, so the light may pulse. Below that the protectors cut off at 2.4 V, and U5 between 2.4 V and 1.8 V; after either the light stays off until the button is pressed.
4. **A shorted 12 V cable** is limited only by the protectors and fuses: a boost converter cannot disconnect its output.
5. **Unequal cells** push current into each other: 1.1 A at 0.3 V apart. Fit two of the same type within 0.1 V, and keep them together.
6. **Fit in the tube** is calculated only: the cells reach about 23.3 mm from the tube's axis, against a 28.15 mm bore radius. The holder's drawing is for plain 18650 cells, about 65 mm long; protected cells (69 mm) do not fit, and are not needed.
7. **The certified light decides a lot:** its current, its start-up surge and whether it minds 12.1 V are unknown until one is chosen. Mounting it on the cap also has to keep it pointing forward: the tube cannot turn in the bow number holder (`common/enclosure/cap_spring_pins_2026-12-15.md`).
8. **Radio noise** from the 600 kHz converter along the cable has not been looked at.
9. **Placement file:** U2, U3, J2 and the diodes turn as on boards already checked in JLCPCB's preview. SW1 and Q1 turn as on d18650, which was checked too. U1, U4, U5 and J4 are my best reading and have not been checked there: look at U5's pin 1 first.
10. **Water on the board can press the button.** U5's input has a weak pull-up (63 kohm): a wet path of about 10 kohm or less from SW1's pad to ground counts as a press. Coat the board round SW1 and U5; the button itself is sealed.
11. **Nothing on the board shows that it is on.** A toggle's lever did; now only the light does.

ERC, DRC and the schematic-to-board check show no errors.

## Fitted by hand

BT1 (Keystone 1049) and the cells. JLCPCB fits everything else.

## Switches looked at

| Switch | Seal | Contacts | Verdict |
| --- | --- | --- | --- |
| **C&K KSC641J LFS**, momentary push button, with a MAX16054 latch and a MOSFET | IP67 | 50 mA, 32 V DC | Chosen: faces up, short, at JLCPCB ($0.62, 11,745 in stock on its Dec 8 list) and DigiKey ($0.82, 27,813 on 2026-12-15) |
| E-Switch 200AWMSP1T1A1M7QE, toggle | IP67 | 3 A, 28 V DC | On this board until 2026-12-15 (git history). Not at JLCPCB, fitted by hand, and switched the full surge |
| C&K PVA1 / PVA2, latching push button | None | 0.1 A, silver-plated | Unsealed, steel frame, needs the MOSFET too |
| Alps SPEF210200, latching push button | None | 1 A, 14.5 V DC | Not at DigiKey; plating not stated |
| E-Switch 700CSP7B60M2QEH, latching push button | Terminals only | 3 A, 28 V DC | 26.6 mm tall: no room for a finger in the tube |
| E-Switch 100A series, toggle | IP67 | 5 A, 28 V DC | The right-angle 5 A versions were out of stock |
| C&K ET01MD1AVGE, toggle | IP57 | 3 A, 28 V DC | $14.80, 11 in stock |
| C&K 8161SHCQE2, latching push button | Terminals only | 3 A, 28 V DC | $12.56 (from the RowKraft notes), not sealed at the button |
| Adam Tech SW-PB9-BBA2RE-7, latching push button | IP67 | 0.4 A, 20 V | Faces the edge; too little current without a MOSFET |
