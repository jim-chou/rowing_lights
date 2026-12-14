---
doc: design-reviews-summary
scope: preliminary
updated: 2026-12-14
human_version: "Preliminary Design Review Summary.pdf"
generator: "python report/review_summary.py"
---

# Preliminary design: reviews and optimizations

**Archived on 2026-12-14.** This design was made only to test AI tools. No work is done on it after that date, except to remove copyrighted material, so the open items below stay open, and the findings of the last outside review (AG-87 to AG-100) were not checked.

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../../../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`.
<!-- /agent-only -->

## Design

| Design | Folder | Summary | State on 2026-12-10 |
| --- | --- | --- | --- |
| Preliminary | `designs/preliminary/` | TPS61165 boost drivers, 1800 mAh LiPo pouch, TP4056 charger. Nav: 8 red at 40 mA, 3 green at 62.5 mA. Stern: 6 white at 39.2 mA | Combined board laid out, reviewed and fixed; fab files for JLCPCB and PCBWay; PCBWay order W1279800AS1V1 submitted 2026-12-08, cancelled unpaid 2026-12-10. Nav and stern boards are cost estimates only |

## Pre-fabrication review (2026-12-08)

Full review: `designs/preliminary/review/design_review_2026-12-08.md`. Final checks on the fixed board: ERC 0, DRC 0, fab files re-exported and identical to fresh exports.

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| PR-M1 | Open | 2026-12-08 | JLCPCB placement rotations uncorrected | Check every IC, diode and LED in JLCPCB's placement preview before ordering. The same check on d18650 found 18 parts wrong (DF-1, DF-2), so expect the same here | `designs/preliminary/combined/fab/README.md` |
| PR-M2 | Fixed | 2026-12-08 | A pack whose protector has tripped could not be recharged | R25 47 kΩ from VBAT to BAT_RAW lets USB restart a 0 V pack; reverse protection still holds | `designs/preliminary/sim/revpol.py`, commit 7f9afa8 |
| PR-M3 | Open | 2026-12-08 | Sidelights weak dead ahead | LEDs moved toward the LED edge and fab files re-exported. Left: mount the LED edge forward, mark the enclosure, measure the real cylinder | commit 66fecf1 |
| PR-S1 | Fixed | 2026-12-08 | R21 drained an empty cell | R21 raised to 1 MΩ; drain now 2.9 µA | commit 7f9afa8 |
| PR-S2 | Fixed | 2026-12-08 | Red LEDs above their derating curve when warm | Two red LEDs added (D32, D33), eight at 40 mA; safe to about 48 °C air around the LED (was 40 °C), reached at about 41 °C outside (PX-16); red output +15 %; nav runtime 5.5 → 5.1 h | commit 752566b |
| PR-S3 | Fixed | 2026-12-08 | VBAT dipped to 1.96 V at power-on | R26 47 kΩ and C23 100 nF on Q3's gate; simulated minimum now 2.92 V. Measure on the first board at TP1 | `designs/preliminary/sim/logic.py` |
| PR-S4 | Fixed | 2026-12-08 | Standby drain and supervisor misstated in notes | Notes now give about 20 µA and name the TPV803S | `designs/preliminary/sim/README.md` |
| PR-S5 | Fixed | 2026-12-08 | U9 hysteresis misstated | Notes now give about 2.94 V and 6 mV | `designs/preliminary/sim/README.md` |
| PR-S6 | Fixed | 2026-12-08 | USB-C sockets only 12.3 mm apart | J1 moved; pitch now 13.2 mm | commit 7f9afa8 |
| PR-S7 | Open | 2026-12-08 | Full charge needs close to 5.0 V at the socket | No action needed; mention in user notes when written | review file |
| PR-S8 | Open | 2026-12-08 | The 1 nm option would run green below its minimum current | Use PWM dimming if that option is built | review file |
| PR-S9 | Open | 2026-12-08 | Red LED polarity mark is on the anode side | Send the assembly note with the order | `designs/preliminary/combined/fab/README.md` |
| PR-S10 | Fixed | 2026-12-08 | No fiducials or test points | FID1–FID6 (three per face), TP1 VBAT, TP2 VLED, TP3 VBUS, TP4 GND. No mounting holes: enclosure not defined | commit 7f9afa8 |
| PR-S11 | Open | 2026-12-08 | Notes and title block out of date | Notes updated (commit 961c439; title-block date and revision still open: PR-F8). Reopened 2026-12-14 (AG-67): the board's title-block comment 3 still reads 6x red and 2x TPS61165, but the board has 8 red LEDs and 3 TPS61165. Correct it with `common/fab/board_apply.py` when the board is next revised | `designs/preliminary/review/antigravity_review_response.md` |
| PR-N6–N9 | Fixed | 2026-12-08 | Stray REF** silk, MPN with maker name, comments layer in PCBWay zip, no "+" at J2 | All corrected | commit 961c439 |
| PR-N1–N5, N10–N15 | Open | 2026-12-08 | Nice-to-have items | None blocks an order | review file |
| PR-F1 | Fixed | 2026-12-08 | Quotes predate R25, R26, C23, D32, D33 | Cost report now adds them at catalogue prices; re-quote before ordering | review file |
| PR-F2 | Fixed | 2026-12-08 | `logic.py` drew 3 % over its stated loads | Fixed and rerun | commit 9d96daf |
| PR-F3 | Fixed | 2026-12-08 | Notes wrongly said the turn-on dip trips U9 | Corrected | `designs/preliminary/sim/README.md` |
| PR-F4–F6 | Fixed | 2026-12-08 | Stale renders, a loose cost-table row, PCBWay export script not reproducing committed files | Re-rendered, corrected, script fixed | review file |
| PR-F7 | Superseded | 2026-12-09 | JLCPCB charged 16 "Extended part-sides" where the files give 15 | Explained by CM-2: the fee is $1.55 per part number loaded on a feeder (32 × $1.55 = $49.60), not per Extended part | CM-2 |
| PR-F8 | Open | 2026-12-08 | Title-block date and revision unchanged since 2026-12-03 / 2.0 | Needs a revision-number decision | review file |
| PR-F9 | Open | 2026-12-08 | Cosmetic silkscreen crowding (club name under SW2, D25/D9 and D26/D11 labels) | DRC clean; nothing on a pad | review file |
| PR-F10 | Open | 2026-12-08 | No record of how the JLCPCB BOM/CPL were exported | Files match the board; stale plugin output removed | review file |

## Other work

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| PX-1 | Done | 2026-12-03 | Stern light added | White stern LEDs and a NAV/STERN mode switch | commit b2f052e |
| PX-2 | Decided | 2026-12-05 | Switch scheme | Tried a slide switch, an IP67 pushbutton with a toggle flip-flop, and one-button control; settled on two sealed tact switches: SW1 power (soft latch), SW2 mode | commits 6936dac, 23afb5e, 9f0593b, 5e31d82 |
| PX-3 | Done | 2026-12-05 | Red sidelights for 2 nm | OSLON red replaced by S2-2835SRTA LEDs; a trial of OSRAM DURIS E red was reverted | commits 4fa3e82, 628aef1, f361a00 |
| PX-4 | Done | 2026-12-05 | Battery reverse-polarity protection | P-FET protection plus a red wrong-polarity warning LED | commit b2f459f |
| PX-5 | Done | 2026-12-05 | Cost: Extended to Basic parts | Four Extended parts swapped for JLCPCB Basic equivalents (fewer loading fees) | commit 8bc3900 |
| PX-6 | Done | 2026-12-06 | USB-C input protection | Input diodes and a TVS on the USB-C inputs | commit 1a16616 |
| PX-7 | Done | 2026-12-06 | Low-battery cutoff | 3.0 V supervisor U9 on the power flip-flop's /CLR (later TPV803S, 2.93 V) | commits b8db597, a630493 |
| PX-8 | Done | 2026-12-06 | Mode memory | Nav/stern mode kept across power-off | commit 4739699 |
| PX-9 | Done | 2026-12-06 | Edge keepouts | Parts at least 4 mm from the long edges and 6 mm from SW1 and the USB-C sockets; third USB-C socket J4 removed | commits 928bbab, 7c580fb, bc225ad |
| PX-10 | Done | 2026-12-07 | Stern runtime | R3 set to 5.1 Ω (a Basic part) for about 8 h stern runtime | commits fb62b0a, 726f8c4 |
| PX-11 | Done | 2026-12-07 | Flip-flop part | U5 and U8 swapped to I-core AiP74LVC1G74 | commit 27d98aa |
| PX-12 | Decided | 2026-12-09 | Solder mask colour | Keep white mask with black silk: about 5–15 % more light out of the tube (estimate), same price; green would not rescue the VSSOP-8 mask bridges | `designs/preliminary/review/mask_color_2026-12-09.md` |
| PX-13 | Done | 2026-12-09 | PCBWay mask-bridge query on the submitted order | Analysed: only U5/U8 (VSSOP-8, 0.05 mm bridge) truly need a gang mask opening, which is standard with stencil and reflow; USB-C and LM301H bridges (0.20 mm) are low risk | `designs/preliminary/review/pcbway_mask_bridge_2026-12-09.md` |
| PX-14 | Open | 2026-12-10 | Battery temperature limits unknown | YDL gives none for the 113442. Calculated nav battery temperature is 53 °C (51–56) at 43 °C (110 °F) outside, the hottest night considered, against the usual 60 °C limit for LiPo pouches; stern 47 °C. Ask YDL for the datasheet, then measure on the first board | `designs/preliminary/review/heat_and_battery_2026-12-10.md` |
| PX-15 | Decided | 2026-12-10 | Charger does not check battery temperature | TP4056 TEMP pin is grounded, so charging never stops for heat or cold. Charging needs the enclosure open (USB-C inside the tube). With the board out the battery passes 45 °C at about 41 °C in the room (37 °C worst case): tell users to charge at 10–35 °C. Heat while charging is not a concern with the enclosure open, so no thermistor (user decision) | `designs/preliminary/review/heat_and_battery_2026-12-10.md` |
| PX-16 | Open | 2026-12-10 | Red LEDs on hot nights | Over their derating curve above about 41 °C outside. Warm red is about 80 % of the cold figure at 25 °C outside and 70 % at 43 °C (110 °F), so 2 nm dead ahead holds only with a 65 % diffusing wall on a mild night, and with no wall modelled at 43 °C; 1 nm is safe | `designs/preliminary/review/heat_and_battery_2026-12-10.md` |
| PX-17 | Open | 2026-12-10 | Light outside its sector | Same fault as d18650 (DO-16), not recorded here before. With no screens, at the 65 % diffusing wall about 3 cd of red and of green show 30° onto the wrong side of the bow (about 1.5–2 cd at the forward-scattering wall), where COLREG wants almost none past 1–3°, and the stern light shows all round at about 9–13 cd (calculated with the cylinder model, cold LEDs) | `common/optics/sidelight_cylinder_model.py`, `designs/preliminary/review/antigravity_review_response.md` (AG-16) |
| PX-18 | Optional | 2026-12-10 | Carry d18650's fixes over if this board is built | (1) Clean edges into U5 and U8's clear pins, which ramp over 10 ms and 100 ms against the 10 ns/V allowed, and no 100 nF straight on U5's outputs (over the pins' 50 mA for a few µs at each mode change), as DA-17. (2) 60 V boost diodes, larger inductors and snubbers, as DL-3 and DL-4: the diodes are rated 40 V against a 39 V open-LED limit, and the inductors 1.05 A against a 1.44 A switch limit (0.5 A simulated in normal use). (3) No mask expansion on U5 and U8, as DF-4. None is expected to stop a prototype working | `designs/preliminary/review/antigravity_review_response.md` (AG-14, AG-17, AG-19, AG-22) |
| PX-19 | Open | 2026-12-10 | Battery plug polarity | J2 expects plus on pin 2, marked "+" on the board. Plugs of this type are sold wired both ways and YDL's order is not recorded. A reversed pack does no harm (PX-4), but the light stays off. Check the wires against the mark before plugging in, or state the order when buying | `designs/preliminary/review/antigravity_review_response.md` (AG-20) |
| PX-20 | Open | 2026-12-11 | Sidelights on the wrong sides of the boat | Same fault as d18650 had (DA-27): with the USB-C end up and the LED edge to the bow, the green face looks to port. Move the LEDs of both faces to the other long edge before this board is ordered. Its light model was mirrored in the same way, so its candela figures stand | `designs/d18650/review/fable_review.md` FR-1 |

## Before ordering

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| BO-1 | Open | 2026-12-11 | Preliminary board | Re-quote with current files (PR-F1), check JLCPCB rotations (PR-M1), send the red-LED assembly note (PR-S9), decide the revision (PR-F8), give JLCPCB a customs description. The PCBWay order W1279800AS1V1 was cancelled unpaid on 2026-12-10 (user decision): it had been submitted before the fixes of 2026-12-08, so its files were out of date (AG-14). The sidelights are on the wrong sides (PX-20): fix the layout first | `designs/preliminary/review/design_review_2026-12-08.md` |

## Appendix: work done on this design

<!-- agent-only -->
A record of what has been done, not a list of findings: add a line when a simulation is run or rerun, a study is made, or the design changes. Findings and decisions still go in the record tables above, and a line here may name their ID.
<!-- /agent-only -->

### Simulations

ngspice transients through KiCad 10's `ngspice.dll`, run from `designs/preliminary/sim/` (see its README for commands and model limits).

| Script and cases | What it checks | Main result | Last run |
| --- | --- | --- | --- |
| `common/sim/drivers.py`, `cases_drv.json` → `results_drivers.json` | The three TPS61165 drivers from 2.6 to 4.2 V, with high- and low-Vf LEDs: LED current, efficiency, ripple, battery current | Red 40 mA, green 62.5 mA, white 39.2 mA held down to UVLO; efficiency 88–95 %; worst-case red duty 88.7 % against the 90 % limit (2.6 V, high-Vf LEDs) | 2026-12-08, after the S2 fix (commits 6bce517, 752566b) |
| `logic.py`, `cases_logic.json` (with `lg_an.py`, `plot_logic.py`) | Power and mode logic: reverse polarity, power and mode toggles, Q3 switch, button bounce, mode memory | Mode survives power-off/on from 2.7 to 4.2 V with up to 3 ms of bounce; a new battery starts in nav | 2026-12-09, nav load 1.20 W |
| `dip.py` | VBAT dip at turn-on, mode retention, standby current | Turn-on minimum 2.92 V at a 3.0 V cell with R26/C23 (was 1.96 V); standby about 3.7 µA simulated, about 20 µA estimated real (PR-S3, PR-S4) | 2026-12-09, nav load 1.20 W |
| `revpol.py` | Reverse-polarity circuit, D24 indicator, charge path, R25 jump start | A 0 V pack behind 25 kΩ or more restarts on USB; a reversed pack keeps Q1 off (PR-M2) | 2026-12-09, nav load 1.20 W |
| `logic.py cases_cutoff.json`, `sup_an.py` | U9 battery cutoff on U8 /CLR | Light off at 3.008 V (nav) and 2.974 V (stern) open-circuit; stays off until the cell recovers | 2026-12-09, nav load 1.20 W |
| `thermal.py` → `results_thermal.json` (own heat model, not ngspice) | Battery, LED and tube-air temperatures: nav, stern, charging with the enclosure open | Nav at 25 / 43 °C: battery 36 / 53 °C, red chips 50 / 66 °C; charging at 25 / 35 °C: battery 30 / 39 °C (PX-14 to PX-16) | 2026-12-10 |

`logic.py` and `revpol.py` were rerun on 2026-12-09 with the 1.20 W nav load of the S2 fix (1.12 W before): the nav cutoff rose by 5 mV, nothing else changed materially.

### Studies and analyses

| Study | Where | Result |
| --- | --- | --- |
| Pre-fabrication design review: ERC, DRC, netlist, design audits, both vendors' fab files re-exported and compared | `review/design_review_2026-12-08.md` | 0 ERC and DRC errors after the fixes; findings PR-M1 to PR-F10 |
| Runtime and visibility (cylinder optics model) | `report/section.md` "Runtime and visibility", `common/optics/sidelight_cylinder_model.py` | Nav 5.1 h (4.3–5.7), stern 9.2 h on 1800 mAh; red 5.7 cd, green 6.6 cd, white 10.9 cd with a 65 % diffusing wall |
| Brightness against the RowKraft beacon | `report/section.md` "Brightness compared with the RowKraft beacon", `common/enclosure/calc/rowkraft_drive.py` | RowKraft's resistor drive over a discharge against this board |
| Renders: board, light in its tube, on a racing eight | `report/section.md` (the board at its start), "The light in its enclosure", "On a racing eight at night", `common/render/` | Rebuilt from the final board |
| Production cost: Options A and B, JLCPCB and PCBWay quotes, US assembly | `report/section.md`, `report/cost_model.py` | At 10 boats A $82.72, B $86.92 per boat delivered, with the duty rates of 2026-12-12 (CM-4, CM-6) |
| Battery and LED heat | `review/heat_and_battery_2026-12-10.md` | Battery about 53 °C in nav on a 43 °C (110 °F) night; no temperature check while charging (PX-14 to PX-16) |
| Solder mask colour | `review/mask_color_2026-12-09.md` | Keep white mask (PX-12) |
| PCBWay mask-bridge query | `review/pcbway_mask_bridge_2026-12-09.md` | Gang openings only needed on U5/U8 (PX-13) |
| Antigravity's outside review, each finding checked | `designs/preliminary/review/antigravity_review.md`, `designs/preliminary/review/antigravity_review_response.md` | PCBWay order out of date (BO-1); PX-17 to PX-19 |

### Design changes, in order

| Date | Change | Commits |
| --- | --- | --- |
| 2026-12-06 | Project started from the earlier boat_light board (its 2026-12-03 fab files are archived in `combined/fab/archive/2026-12-03/`) | eaaacf2 |
| 2026-12-06 | White stern light and nav/stern mode added; white raised to 46.5 mA | b2f052e, 0146476 |
| 2026-12-06 | Four Extended parts swapped for Basic parts | 8bc3900 |
| 2026-12-06 | Battery reverse-polarity protection and warning LED | b2f459f, 9223df9 |
| 2026-12-06 | Red sidelights: OSLON replaced by S2-2835SRTA for 2 nm; a DURIS E red trial reverted | 4fa3e82, 628aef1, f361a00 |
| 2026-12-06 to 07 | Switches: Alps IP67 tact (reverted), IP67 pushbutton with toggle flip-flop, one-button control (reverted), then two KSC641J tact switches with a soft power latch | 2ed83ce, 53c5719, 6936dac, 23afb5e, 9f0593b, 5e31d82 |
| 2026-12-07 | Mode kept across power-off | 4739699 |
| 2026-12-07 | White mask, black silkscreen set in the stackup | 34b8ee7 |
| 2026-12-07 | 3.0 V battery cutoff (U9) | b8db597 |
| 2026-12-07 | USB-C input diodes and TVS | 1a16616 |
| 2026-12-07 | Third USB-C socket J4 added, then removed | 313421c, bc225ad |
| 2026-12-07 | Parts kept 4 mm from the long edges and 6 mm from SW1 and the USB-C sockets | 928bbab, 7c580fb |
| 2026-12-07 | Silkscreen and DRC warning clean-up | 24359d9, 15c782c, e63faa0 |
| 2026-12-08 | U9 changed to TPV803S | a630493 |
| 2026-12-08 | R3 set to 5.6 Ω, then 5.1 Ω (Basic) for about 8 h stern | fb62b0a, 726f8c4 |
| 2026-12-08 | Flip-flops U5/U8 changed to AiP74LVC1G74 | 27d98aa |
| 2026-12-08 | Sidelight LEDs moved forward; pre-fab review written | 66fecf1 |
| 2026-12-08 | Review fixes (R25, R26/C23, R21, J1 move, fiducials, test pads), DRC/ERC cleared | 7f9afa8, 961c439 |
| 2026-12-08 | Two more red LEDs, red string at 40 mA (PR-S2) | 752566b |
| 2026-12-08 | PCBWay fab files and quote; JLCPCB quote; PCBWay order submitted (white mask, turnkey) | 14c8fd9, afc1546, 6fdd89a |
| 2026-12-09 | Feeder-loading fee corrected in the cost model (CM-2) | ce04e1e |
