# powerOnly: a 12 V supply for a light on the cap

A board with no LEDs. It goes in the RowKraft Beacon's tube in place of the RowKraft board and gives 12 V to a ready-made, USCG-certified 12 V bow light mounted on the screw cap. Drawn 2026-12-15 from `updatedSimple/bowstern_smt`, whose outline and USB-C socket it keeps. The same day the USB-B socket was taken off, a sealed toggle switch replaced the lever switch, and the 12 V socket moved to the middle of the top edge. **Not built, not quoted.**

| | |
| --- | --- |
| Source of truth | `board/kicad/powerOnly.kicad_sch`, drawn with net labels. Edit only this one |
| Generated | `board/kicad/wired.png`, the same circuit with drawn wires: `.venv/Scripts/python.exe common/fab/wired.py designs/powerOnly/board/kicad/powerOnly.kicad_sch` |
| To read the circuit | `board/kicad/netlist.md` (`python common/fab/netlist_md.py <the .kicad_sch>`) |
| Gerbers and renders | `.venv/Scripts/python.exe common/fab/fab_outputs.py designs/powerOnly/board` |
| Simulations | `sim/README.md` |

## How it works

USB-C feeds an IP2312U charger at 1.48 A. Two 18650 cells in parallel sit in one Keystone 1049 holder, each behind its own 2 A resettable fuse and XB5352A protector. A sealed toggle switch feeds a TPS55340 boost converter set to 12.13 V. The light plugs into J4, a JST PH 2-pin side-entry socket at the middle of the top edge.

- **The switch (SW1)** is an E-Switch 200AWMSP1T1A1M7QE: latching (the lever stays where it is put), sealed to IP67, silver contacts rated 3 A at 28 V DC, 50,000 cycles at full load. $5.74 at DigiKey, 318 in stock on 2026-12-15. Lever out, away from the board, is on; towards the board is off. The lever lies along the board at the top left, with its tip level with the top edge, so the cap cannot press on it. **The cap no longer works the switch:** turn the light on before screwing the cap on, and it stays on until the cap comes off again.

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

So: the charger and protector already used on d18650, and a separate boost converter that runs as long as the switch is on. The TPS55340 has a 5 A switch, works from 2.9 V and is the costliest part, $3.32 at JLCPCB.

## Limits and open points

1. **A reversed cell beside a good one.** The holder is not keyed. The good cell then puts about -8 V across the reversed cell's protector, which is rated to -6 V. The fuses limit what follows. One reversed cell on its own stays inside the rating. Test on the bench before anyone else fits cells.
2. **Waking up.** A protector may stay off after its cell is fitted until USB is connected once. Bench test.
3. **Nearly empty.** Nothing turns the light off cleanly: the converter stops at about 2.5 V and the cells recover, so the light may pulse. Below that the protectors cut off at 2.4 V.
4. **A shorted 12 V cable** is limited only by the protectors and fuses: a boost converter cannot disconnect its output.
5. **Unequal cells** push current into each other: 1.1 A at 0.3 V apart. Fit two of the same type within 0.1 V, and keep them together.
6. **Fit in the tube** is calculated only: the cells reach about 23.3 mm from the tube's axis, against a 28.15 mm bore radius. The holder's drawing is for plain 18650 cells, about 65 mm long; protected cells (69 mm) do not fit, and are not needed.
7. **The certified light decides a lot:** its current, its start-up surge and whether it minds 12.1 V are unknown until one is chosen. Mounting it on the cap also has to keep it pointing forward: the tube cannot turn in the bow number holder (`common/enclosure/cap_spring_pins_2026-12-15.md`).
8. **Radio noise** from the 600 kHz converter along the cable has not been looked at.
9. **Placement file:** U2, U3, J2 and the diodes turn as on boards already checked in JLCPCB's preview. U1, U4 and J4 are my best reading and have not been checked there.
10. **The switch's closing surge.** Closing SW1 charges C9 and C10 (44 uF) straight from the cells: up to about 40 A for about 5 microseconds by calculation, less in practice because of the wiring's inductance. The datasheet gives no surge rating. Cycle it on the bench and watch for sticking contacts.
11. **Only the switch itself is sealed.** IP67 covers its inside. Its soldered leads, like the rest of the board, rely on the tube and on any coating.

ERC, DRC and the schematic-to-board check show no errors.

## Fitted by hand

BT1 (Keystone 1049), SW1 (E-Switch 200AWMSP1T1A1M7QE; cut its long leads after soldering, about 1.5 mm below the board) and the cells. JLCPCB does not list this switch.

## Switches looked at

| Switch | Seal | Contacts | Why not |
| --- | --- | --- | --- |
| **E-Switch 200AWMSP1T1A1M7QE**, toggle | IP67 | 3 A, 28 V DC | Chosen |
| E-Switch 100A series, toggle | IP67 | 5 A, 28 V DC | The right-angle 5 A versions were out of stock |
| C&K ET01MD1AVGE, toggle | IP57 | 3 A, 28 V DC | $14.80, 11 in stock |
| C&K 8161SHCQE2, latching push button | Terminals only | 3 A, 28 V DC | $12.56 (from the RowKraft notes), not sealed at the button |
| Adam Tech SW-PB9-BBA2RE-7, latching push button | IP67 | 0.4 A, 20 V | Too little current: the converter draws up to about 1.8 A |
