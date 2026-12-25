<!--
The d18650 design's section of "Boat Light Design Report.pdf". Edit this file, then run:
    python designs/d18650/report/build_section.py     (this section, then the whole report)
or  python report/build.py --design d18650            (the same)
{{kf.x.y}} is filled in from design.json key_figures, {{pcb.combined.x}} from the KiCad layout
(read only). "include:" comments pull in Markdown written by the build: the open decisions and
cost status from design.json (build_section.py), the render sections from common/render
(KiCad's Python; cached in build/renders/ until their inputs change).
Supported Markdown: see report/mdconv.py. # starts this design's major section.
-->

# 18650 cell design

One 18650 Li-ion cell in a surface-mount holder instead of the 1800 mAh LiPo pouch of the preliminary design (the appendix), on the same 55 × 109 mm board, with the same edges and the same white translucent tube. Started on Dec 8, 2026 from a copy of the preliminary combined board. Everything in this section comes from designs/d18650/design.json and the simulations in designs/d18650/sim, as of Dec 24, 2026, except the layout counts, which the build reads from the KiCad board, and the renders.

The combined board is laid out and routed, with {{pcb.combined.footprints}} footprints and {{pcb.combined.tracks}} tracks, and was last quoted by JLCPCB on Dec 24, 2026; none has been built. On Dec 11 the layout was turned round, because an outside review found that red and green would have faced the wrong sides of the boat. With the USB-C end up, the LED edge faces the bow, green faces starboard and red faces port; an arrow marked BOW on both faces shows the way. On a stern light the arrow points aft. On Dec 17 the top end was laid out like the updatedSimple bow/stern board (bowstern_smt): two USB-C sockets in the corners with a USB-B socket between them, and a lever switch pressed by the lid that turns the light on. The push button SW1 now chooses bow or stern, in place of a jumper. The nav and stern boards are not drawn; they are priced as the combined board with parts removed (see Cost).

![Front, starboard face](../combined/kicad/boatlight_starboard.png) ![Back, port face](../combined/kicad/boatlight_port.png)

**Left, front (starboard face):** three green LEDs, four white, the cell holder, the lever switch, the bow/stern button and the 8 hour jumper, shown without its cap. **Right, back (port face):** twelve red LEDs, four white, the two USB-C sockets, the USB-B socket and most of the electronics. KiCad 3D renders of the combined board as of Dec 21, 2026, with white mask and black silkscreen as quoted; the LEDs, cell holder and jumpers are simplified models.

## Summary

- **Cell:** one Panasonic/Sanyo NCR18650GA, unprotected flat top, 65 mm long ({{kf.cell.rated_mAh}} mAh rated, {{kf.cell.typical_mAh}} mAh typical). The boards ship from JLCPCB without cells; the cells are fitted after the boards are delivered.
- **Sidelights sized for 2 nm,** the range needed on eights (12–20 m). The red sidelight gives about {{kf.red.dead_ahead_cd}} cd dead ahead on a 25 °C (77 °F) night in the worst case considered, below the 4.3 cd minimum; with a fully diffusing tube wall it gives 4.0–6.8 cd: enough if the wall passes 50 % or more, just short of 4.3 cd at 35 %. The wall has not been measured. 1 nm, enough for boats under 12 m, is met either way; the green about {{kf.green.dead_ahead_cd}} cd.
- **Stern light at {{kf.white.total_mA}} mA** for about {{kf.stern.runtime_h}} hours on this cell, roughly {{kf.white.dead_astern_cd}} cd dead astern in the worst case considered.
- **Runtime:** nav mode about {{kf.nav.runtime_h}} hours ({{kf.nav.runtime_range_h}}) at full brightness, which misses the {{kf.nav.target_h}}-hour target; stern mode about {{kf.stern.runtime_h}} hours ({{kf.stern.runtime_range_h}}). For boats under 12 m, a jumper dims the light for about {{kf.nav_8h.runtime_h}} hours of nav. The shortfall at full brightness is accepted as not met (user, 2026-12-18).
- **Heat:** on a 43 °C (110 °F) night in still air, the hottest considered, the cell reaches about 56 °C, inside its 60 °C limit, and the red LEDs about 88 °C in nav mode (calculated; see Heat in the tube).
- **Charging:** an IP2312U switching charger at {{kf.charge.current_A}} A, about {{kf.charge.hours_to_full}} hours to full. The sockets, two USB-C and one USB-B, are inside the tube, so the enclosure has to be opened to charge.
- **Cost:** about $91 per boat delivered at 10 boats with two combined boards (Option A), $98 with a nav and a stern board (Option B); at 50 boats $68 and $60. RowKraft's pair of replacement boards, $70 before shipping and sales tax, comes to about $76–77 per boat: Option B beats it from about 19 boats and Option A from about 22; Option B is the cheaper of the two from about 17.

## Power and charging

| Function | Part | Notes |
| --- | --- | --- |
| Cell holder | MYOUNG BH-18650-B1BA002 (BT1, LCSC C2988620), on the green face | 68.9 mm between the end walls: 65 mm unprotected cells fit; 69–70 mm protected cells are tight. It sits along the edge away from the LEDs, as far over as the tube allows. In the measured 56.3 mm tube the cell clears the wall by about 2.1 mm with the board centred, 1.6 mm with the board shifted toward the battery edge and 1.1 mm in the worst case (tube 0.25 mm small, −20 °C, cell 19 mm, axis 10.3 mm); the holder by about 1.7–2.2 mm. The holder accepts a cell either way round |
| Cell protection | XySemi XB5352A (U2), low side | 4.30 V overcharge, 2.40 V over-discharge, 3.2 A typical overcurrent, 45 mΩ switches. Replaced a DW01A and S8205A pair on Dec 8 |
| Reverse cell | AO3401A (Q2) switched by AO3400A (Q3); red "wrong polarity" LED D33 | A cell fitted backwards is blocked, with or without USB, and D33 lights. The resistors feeding D33 (R11) and the protector (R8) sit at the cell's own contacts, so the long tracks to them are current-limited. R41 and a Schottky diode (D36) from the cell's negative to ground keep the protector within its rating when a reversed cell meets connected USB, and the cutoff chip U9 is fed from behind the switch, so a reversed cell cannot harm it. R26 lets USB recharge the cell after the protector has cut off |
| Charger | Injoinic IP2312U (U1), synchronous buck, {{kf.charge.current_A}} A (R5 100 kΩ ∥ R30 1 MΩ) | {{kf.charge.hours_to_full}} h to full on 3000–3500 mAh, about 0.35 W lost, about {{kf.charge.usb_current_A}} A from USB. Thermistor TH1, on the board about 2 mm from the holder and not touching it, stops charging below about 11 °C and above about 48 °C at the thermistor, and halves the current from 45 °C (the cell is rated for charging at 10–45 °C). Replaced the TP4056 at 580 mA |
| USB inputs | USB-C J1 and J2 (Amphenol, gold contacts against corrosion) in the two corners, USB-B J5 (TE 292304-1) between them; each feeds the charger through its own SS54 Schottky diode (D28, D29, D37); SMF5.0A surge diode | Full charge current needs about 4.9 V at the connector; weaker sources charge more slowly. J5 is soldered by hand after assembly |
| Cutoff | Siproin SSP61CN3002MR supervisor (U9), {{kf.cutoff_V}} V ±2%, measured after the reverse-cell switch | Turns the light off at about 3.07–3.09 V at the cell in nav mode; no low-battery warning before that. The light then stays off, even if the cell recovers, until the lid is taken off and put back |
| Charge indicators | D31 red (charging), D32 green (full) | On the port face between J5 and J2 |
| Power switch | SW3: Omron V-154-1C25 lever microswitch, held by two M3 screws, pressed by the lid | On when the lid is closed, off when it is open. It carries the LED current. It is not sealed, and lever switches were the second most common failure on the RowKraft lights. Soldered by hand after assembly |
| Bow/stern button | SW1: KSC641JLFS, IP67, on the starboard face near the top edge | Each press changes between bow (nav) and stern |
| 8 hour jumper | J3, full or 8 hours: a 3-pin right-angle header, 2.0 mm pitch | On the starboard face below the lever switch, pins toward the bottom edge. With no cap the light runs at full brightness. A 220 Ω resistor on its supply pin limits a short there to 19 mA |

With no USB power the charger draws 30–50 µA from the cell, about 0.7–1.2 mAh a day. The logic adds about 9 µA with the lid open, or 41 µA when the light has cut off with the lid still closed (simulated).

## Drivers and LED currents

Two TPS61165 boost drivers. Red has its own (U3). Green and white share U4, which works because nav mode (red and green) and stern mode (white) are never on together: Q4 connects the green string and Q5 the two white strings to U4's sense resistor, and in stern mode Q1 adds R9 in parallel to raise the current. An earlier study kept one TPS61165 per colour rather than a multichannel driver; the shared green and white driver came after it.

| Light | LEDs | Driver and sense | Current |
| --- | --- | --- | --- |
| Red, port face | {{kf.red.leds}} TUOZHAN S2-2835SRTA-150mA (C2827313), two strings of 6, 10 Ω ballast each | U3; R14 5.1 Ω ∥ R15 7.5 Ω ∥ (R42 7.5 Ω ∥ R43 10 Ω, through Q9) = {{kf.red.sense_ohm}} Ω | {{kf.red.total_mA}} mA, about {{kf.red.string_mA}} mA per string |
| Green, starboard face | {{kf.green.leds}} OSRAM LV CRBP.01 (C17387904), one string | U4 in nav mode; R16 5.1 Ω ∥ (R17 7.5 Ω, through Q10) = {{kf.green.sense_ohm}} Ω | {{kf.green.total_mA}} mA |
| White, both faces | {{kf.white.leds}} ams OSRAM DURIS E 2835, 3000 K (C5220765): D20–D23 starboard, D24–D27 port; two strings of 4, 10 Ω ballast each | U4 in stern mode; {{kf.green.sense_ohm}} Ω ∥ (R9 5.1 Ω + Q1) = {{kf.white.sense_ohm}} Ω | {{kf.white.total_mA}} mA, about {{kf.white.string_mA}} mA per string |

The red LEDs stand in one column 7.2 mm from the LED edge (eleven of them, 4 mm apart, over the same span as the three green LEDs on the other face) with the twelfth beside them; the white LEDs are in a column 12.2 mm from the LED edge, back to back on the two faces. If one red string fails open, the other carries the full 111 mA, 74% of its LEDs' rating: half the light, about 1.7 cd, still enough for 1 nm. The currents are for full brightness; the 8 hour jumper lowers them (below).

The lid turns the light on: it presses the lever switch SW3, which connects the cell to a high-side switch (Q6) that starts the light softly from rest. After a brief opening of the lever the start is not soft: the simulation (sim/results_lever.json) gives a peak of about 13.6 A when the lever re-closes after 1 to 3 ms and 5.1 A after 100 ms, to be measured on the bench (DO-5). SW1 chooses bow or stern through a flip-flop. The choice is made with the lid off, holding the lever down by hand to see it, and is remembered only while a cell is fitted: after a cell change or a protection trip the light is a bow light again. The combined boards are prototypes that stay at one end of the boat, so check the mode of the stern light after each cell change. The logic has a small supply of its own (D38, C27), so the mode survives a brief loss of contact at the cell. In the simulation (sim/lever.py) a gap longer than about 20 ms with a nearly empty cell, or 50 ms with a fuller one, turns the light off until the lid is taken off and put back.

**Keep the cap on J3.** In each position it ties the signal to the supply (through 220 Ω) or to ground, so water on the pins cannot change the setting. With no cap only a 100 kΩ resistor holds it, and a film of salt water (about 1 kΩ, an estimate) could dim the light to the 8 hour level.

**Changing mode while on.** Going from stern to nav while U4 is running discharges U4's output capacitor into the green string. The simulation (sim/swap.py, with the 2.2 µF output capacitor) gives a peak of 0.67 A in the green string, 0.82 A in the worst case, for about 25 µs, with U4's feedback pin at most 2.33 V, or 2.51 V with the 8 hour jumper. That is inside the green LED's 1.2 A continuous rating and the pin's 3.0 V absolute maximum, so no gate resistors were added. It is to be checked on the bench with the first board. It happens only when SW1 is pressed while the lever is held down.

## Runtime

Cell: NCR18650GA, unprotected, 65 mm. Usable energy to the 3.0 V cutoff, from published discharge curves for a new cell at room temperature: about {{kf.cell.energy_to_3V0_Wh.nav}} Wh at the nav-mode current and {{kf.cell.energy_to_3V0_Wh.stern}} Wh at the stern-mode current. In nav mode the light turns off a little before that, at about 3.07–3.09 V at the cell; the runtimes do not deduct it.

| Mode | Drivers' output | From the cell | Runtime | At 0–5 °C |
| --- | --- | --- | --- | --- |
| Nav (red and green) | red 1.51 W, green 0.53 W | about {{kf.nav.cell_power_W}} W, {{kf.nav.cell_current_mA}} mA | **{{kf.nav.runtime_h}} h** ({{kf.nav.runtime_range_h}}) | about {{kf.nav.runtime_cold_h}} h |
| Nav, 8 hour jumper | red 0.83 W, green 0.30 W | about {{kf.nav_8h.cell_power_W}} W, {{kf.nav_8h.cell_current_mA}} mA | **{{kf.nav_8h.runtime_h}} h** ({{kf.nav_8h.runtime_range_h}}) | about {{kf.nav_8h.runtime_cold_h}} h |
| Stern (white) | about 1.28 W | about {{kf.stern.cell_power_W}} W, {{kf.stern.cell_current_mA}} mA | **{{kf.stern.runtime_h}} h** ({{kf.stern.runtime_range_h}}) | about {{kf.stern.runtime_cold_h}} h |

Basis: TPS61165 efficiency 85% typical, with the ranges covering 80–88%, plus about 0.2 Ω in the reverse-cell switch, the protector, the power switch and the holder. The longer copper to the lever switch and the switch's own contact take about 1% more, which is not included; the ranges cover it. Nav mode at full brightness misses the {{kf.nav.target_h}}-hour target: that takes about 14.8 Wh, more than any 18650 cell holds. Measure the cell current in both modes on the first board.

The drivers hold the LED current constant, so the lights keep full brightness until the cutoff turns them off.

## Visibility

COLREG Annex I asks for 0.9 cd for 1 nm and 4.3 cd for 2 nm. Boats of 12–20 m, which includes eights, need 2 nm sidelights; every boat needs a 2 nm sternlight. This design sizes both for 2 nm. Its brightness figures use a deliberately pessimistic basis. {{kf.intensity_basis}}. The sidelights were remodelled on Dec 11, 2026 for the board as laid out, and on Dec 13 with the tube's opaque cap, which takes about 4% of the light dead ahead and 11% astern.

| | Red, port | Green, starboard | White, stern |
| --- | --- | --- | --- |
| Dead ahead (astern for white), worst case considered | {{kf.red.dead_ahead_cd}} cd | about {{kf.green.dead_ahead_cd}} cd at {{kf.green.total_mA}} mA | roughly {{kf.white.dead_astern_cd}} cd |
| How it was found | Cylinder model of this board's LEDs (sim/brightness.py), at the calculated chip temperature, with the tube's opaque cap | The same, with the cell holder as a box | The same model (sim/screens.py), least over the 135° arc, the lowest brightness group |
| 2 nm minimum | 4.3 cd | 4.3 cd | 4.3 cd |
| Colour | 625–632 nm; COLREG asks for 616 nm or longer | 492–512.5 nm groups; COLREG green is about 494–508 nm. The groups are measured at 350 mA; at this board's currents the colour is about 3.5–4.5 nm longer, so a typical part is at the limit and the longer groups are outside it. JLCPCB cannot choose the group | 3000 K, bin XX57: inside the COLREG white region with about 6 times the margin of the 4000 K bin on its green side; the bin can reach about 2870 K |

- **The tube wall decides 2 nm dead ahead.** It has not been measured. The table shows red dead ahead for the dimmest LED grade, and the share of boards that would reach 4.3 cd once normal part-to-part variation is counted.
- **1 nm is met** at every 75% wall studied, at 25 and 43 °C (110 °F).
- **The holder shadows part of the green face.** The green dims by 6–13% aft of the beam, and the stern light by 35–40% from dead astern to 30° toward starboard (an estimate made at the earlier stern current, when its worst case was 5.9 cd).
- **All-round white is not met** with margin by this layout: about 4.1–4.5 cd forward on the holder side. The stern light only has to cover its 135° arc astern.
- **The light does not stop at the edge of its sector.** The tube has no screens, so red and green can both be seen well to each side of the bow (1.7 cd of red and 2.2 cd of green 30° onto the wrong side, at the 75% wall above and 30 °C), and the stern light shows all round. COLREG asks for a cut-off 1–3° across the bow. Two cheap screens outside the tube help (calculated): black tape with a 90° window on the stern light leaves nothing showing ahead, and a 40 mm black fin ahead of the bow light, on the centreline, cuts the wrong colour to about 0.5 cd at 20° across the bow and to nothing at 30°, though about 2 cd is left at 10° (about 1 cd at 20° if the wall is fully diffusing). Neither gives the sharp edge the rule asks for; that also needs a clearer tube. **Accepted as not met (user, 2026-12-18).** Opaque tape on a perfectly clear tube (translucence ignored; sim/tape.py) would meet both sector edges while covering only the parts of the tube whose light goes outside the sector. Stern light: tape 146 mm wide around the tube and 98 mm long, the whole tube below the cap, leaving a 40 mm window centred on the LED edge. Sidelights: tape 110 × 98 mm, leaving 76 mm clear across the nose. The tape takes at most 6% of the stern light and 9% of the red inside their sectors. A clear tube itself would be too dim, with or without tape: 1.9 cd dead astern and 0.24 cd red and 0.89 cd green dead ahead, far below 2 nm. The two windows differ, so one tape serves only one mode. With the translucent tube the glow past the tape's edge keeps the cut-off unmet.
- **ISO 19009, the small-craft LED light standard, is not met** on a paper check, mainly because of that cut-off; also evenness over the sector, waterproofing, no sign of a failed LED string, the cell's temperature range and the LEDs' colour groups. Its 2 nm minimum is 5.4 cd, not 4.3. ABYC C-5, which is reported to follow it, has not been read. Rowed boats may show an all-round white light instead of sidelights. Details: designs/d18650/review/iso_19009_2026-12-10.md.
- Renders are under "The light in its enclosure" and "On a racing eight at night" below.

| Tube wall, light passed | Red at 25 °C (77 °F) | Red at 43 °C (110 °F) | Boards that reach 2 nm, 25 / 43 °C |
| --- | --- | --- | --- |
| 75%, scatters mostly forward (the table above) | 3.40 cd | 2.97 cd | 66% / 35% |
| 75%, clearest wall studied | 1.73 cd | 1.51 cd | 0% / 0% |
| 75%, fully diffusing | 6.75 cd | 5.90 cd | 100% / 100% |
| 50%, fully diffusing | 5.16 cd | 4.51 cd | 100% / 99% |
| 35%, fully diffusing | 3.96 cd | 3.46 cd | 92% / 70% |

The picture below was drawn on Dec 10, 2026, before the layout was turned round and the lever switch added.

![Sidelight brightness around the boat at 25 °C, dimmest grade](../review/sidelight_brightness_2026-12-10.png)

## Heat in the tube

Calculated from the board's real copper in the closed tube, in still air; nothing has been measured yet. A 3 m/s wind takes about 4 °C off.

| Mode | Outside | LED chips | Cell |
| --- | --- | --- | --- |
| Nav | 25 °C (77 °F) | red 72 °C | 40 °C |
| Nav | 43 °C (110 °F) | red 88 °C | about 56 °C (54–61) |
| Nav, 8 hour jumper | 43 °C (110 °F) | red 70 °C | about 51 °C |
| Stern | 25 °C (77 °F) | white 49 °C | 35 °C |
| Stern | 43 °C (110 °F) | white 66 °C | about 52 °C (50–55) |

- **Red dims with heat:** 66% of its cold light at 25 °C outside and 58% at 43 °C. Green hardly changes.
- **Ground pour around the LEDs.** Forty ground vias and a fuller pour, added on Dec 10, took the red chips from 80 to 71 °C, for about 8% more light. The layout of Dec 17 is at 72 °C.
- **The cell on a hot night.** Panasonic allows the cell up to 60 °C in use. In nav mode it passes that only when the air outside is above about 47 °C (117 °F). Heat and a full charge age any lithium cell, so store the light cool and about half charged. Similar Panasonic cells began to heat themselves only at 132 °C (Sandia), so the concern is faster ageing, not a fire.
- **Charging** is done with the enclosure open, so its heat is not a concern: at 25 °C the cell stays at about 31 °C.

The picture below was drawn on Dec 10, 2026, before the layout was turned round and the lever switch added.

![Board temperatures, 25 °C still air](../review/heat_map_2026-12-10.png)

## 8 hour jumper

A small push-on jumper cap on the 3-pin header J3, below the lever switch, chooses between full brightness and a run of about 8 hours. The 4HR end (full brightness) is also where the cap is stored. **The 8HR position is only for boats under 12 m,** which need 1 nm sidelights; longer boats, including eights, need 2 nm.

| | 4HR (full) | 8HR |
| --- | --- | --- |
| Red / green current | 111 / 66 mA | 66 / 39 mA |
| Stern white current | 105 mA | 78 mA |
| Nav runtime | {{kf.nav.runtime_h}} h | **{{kf.nav_8h.runtime_h}} h** ({{kf.nav_8h.runtime_range_h}}) |
| Stern runtime | {{kf.stern.runtime_h}} h | about 10 h |
| Red dead ahead, 25 / 43 °C | 3.4 / 3.0 cd | 2.4 / 2.1 cd |
| Green dead ahead | 4.4 cd | 2.6 cd |
| Red at the clearest wall, 25 / 43 °C | 1.7 / 1.5 cd | 1.2 / 1.1 cd |
| Cell on a 43 °C (110 °F) night | 56 °C | 51 °C |

- **It looks about 12–23% dimmer,** although it gives 31% less red and 41% less green light: the eye compresses brightness (an estimate). Range falls by about 15–20%.
- **1 nm (0.9 cd) is met** with every 75% wall studied, hot or cold.
- **Both sides dim together.** One signal switches the extra sense resistors of red (Q9) and green (Q10). Stored on 4HR, the cap holds that signal directly, so water on the pins cannot dim the light. Without a cap the light runs at full brightness.
- **Cost:** about $0.65 a board delivered. The cap (2.0 mm pitch), about a cent, is fitted by hand.

**Red and green look about equally bright.** Red looks brighter than green of the same candela, so green should be about 1.1–1.35 times red (an estimate). It is 1.29 at full brightness and 1.09 with the jumper at 25 °C. Red dims as it warms, so the ratio drifts by about ±8% to the eye between 30 and 110 °F; a thermistor to correct that, and a trimmer to dim both sides, were studied and left out.

## Open decisions

As listed in design.json, with the review IDs that track them. Decided items are in the sections above.

<!-- include: build/open_decisions.md -->

## Cost

<!-- include: build/cost_status.md -->

Option A is two combined boards per boat; Option B is one nav and one stern board per boat, ordered together. Parts and assembly fees come from JLCPCB's online quote of Dec 24, 2026 for 10 combined boards, $283.36 before shipping (recorded in designs/d18650/combined/fab/jlcpcb/quote.md). It covers 129 parts on 42 part numbers. It is 36 cents more than the quote of Dec 17, made before the snubber capacitor C23 went from 10 µF to 22 µF, and $3.75 more than the quote of Dec 10, before the lever switch, the third socket and the bow/stern button. Two parts are not in it, because they are bought separately and soldered by hand (DF-12): the lever switch SW3, $4.06, and the USB-B socket J5, $0.98, at DigiKey's prices for 10 on Dec 17. The tables include them, $5.04 a board before sales tax; they do not include the time to fit them, or SW3's two M3 screws and nuts. Soldering the USB-C sockets' shell legs by hand is not included (DF-6). Conformal coating is not included; it would add $38.07 for 10 boards (DO-15). The nav and stern boards are not drawn: the model prices each as the combined board with the parts it does not need taken off (listed in each board.json), using the quote's line prices. The cell, an NCR18650GA, adds $3.94 a board (Li-ion Wholesale). "Factory price" in the breakdown tables is JLCPCB's price plus the cells and the two hand-fitted parts, so it is higher than the quote.

| Board | Per boat | Parts | Part numbers (feeder fees) | Joints | Parts per board |
| --- | --- | --- | --- | --- | --- |
| A: Combined | 2 | 129 | 42 | 363 | $12.90 |
| B: Nav (red, green) | 1 | 107 | 38 | 307 | $11.43 |
| B: Stern (white) | 1 | 83 | 36 | 249 | $6.66 |

Counts and parts cost are for what JLCPCB fits; the hand-fitted SW3 and J5 come on top.

- **Not on either split board:** the bow/stern button and its flip-flop (SW1, R20, C10, U6, C19), the parts that start it in bow (R21, C11) and the red-disable FET Q7. The light comes on in its one mode when the lid is closed.
- **Not on the nav board:** the white strings D20–D27 with their ballast R18 and R19, the white switch Q5, the stern current step Q1 and R9, and the green switch Q4 (the green string goes straight to the driver's sense node).
- **Not on the stern board:** the red channel (U3, L1, D34, C4–C6, D4–D9, D12–D17, R12–R15, R27), the green LEDs D1–D3 with Q4, and the switches Q5 and Q1: both white strings go straight to the sense node and R9 and R17 straight to ground, so the stern current (105 mA) is fixed. It has no 8 hour jumper (J3, Q9, Q10, R42–R44, R46).

Each split board still has most of the combined board's 42 part numbers (38 on the nav board, 36 on the stern board), so each pays almost the full feeder-loading and setup fees. That is why Option B costs more than Option A below about 17 boats.

At 10 boats Option A costs $91.49 per boat delivered, $8.77 more than the preliminary design's Option A ($82.72), and Option B $98.30, $11.38 more ($86.92 for the preliminary design). The hand-fitted lever switch and USB-B socket make up $10.91 of it, sales tax included: without them Option A would be about $80.58 and Option B $87.39. The cell saves money: $3.94 from a US retailer with no tariff, against $4.13 plus a 40.9% tariff for the preliminary design's LiPo pouch from China, which also costs more to ship; this quote also has no fixture charge. On larger orders the gap grows, because the pouch has volume discounts and this cell does not: at 50 boats Option A costs $11.76 more per boat than the preliminary design's, and Option B $14.67 more. The model has no volume discount for the hand-fitted parts either.

Option B overtakes Option A at about 17 boats ($79.20 against $79.52 per boat). Option B beats RowKraft from about 19 boats ($76.07 against $76.34) and Option A from about 22 ($75.62 against $76.27). Option B costs $60.38 per boat at 50 boats and $55.50 at 100, against $68.07 and $64.96 for Option A. Delivered, a stern board gets under $35 from 18 boats and a nav board from 42; a combined board from about 76 boards (38 boats).

### Cost per board without setup fees

<!-- model: per_board -->
| Boards per order | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| 5 | $15.32 | $13.74 | $8.86 |
| 10 | $14.72 | $13.14 | $8.26 |
| 20 | $14.52 | $12.94 | $8.06 |
| 50 | $14.32 | $12.74 | $7.86 |
| 100 | $14.22 | $12.64 | $7.76 |
<!-- end model -->

### Landed cost per order

<!-- model: breakdown -->
**Option A (combined board): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $370 | $49 | $40 | $107 | $35 | **$601** |
| 10 | 20 | $603 | $60 | $40 | $157 | $55 | **$915** |
| 15 | 30 | $835 | $70 | $40 | $207 | $75 | **$1,227** |
| 20 | 40 | $1,067 | $80 | $40 | $257 | $95 | **$1,538** |
| 25 | 50 | $1,298 | $91 | $40 | $306 | $115 | **$1,850** |
| 30 | 60 | $1,529 | $101 | $40 | $356 | $134 | **$2,161** |
| 50 | 100 | $2,453 | $142 | $40 | $553 | $214 | **$3,403** |
| 100 | 200 | $4,753 | $246 | $40 | $1,044 | $412 | **$6,496** |

**Option B (split boards): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $454 | $49 | $40 | $146 | $41 | **$730** |
| 10 | 20 | $644 | $60 | $40 | $181 | $58 | **$983** |
| 15 | 30 | $837 | $70 | $40 | $217 | $75 | **$1,239** |
| 20 | 40 | $1,030 | $80 | $40 | $253 | $92 | **$1,495** |
| 25 | 50 | $1,221 | $91 | $40 | $289 | $108 | **$1,749** |
| 30 | 60 | $1,413 | $101 | $40 | $324 | $125 | **$2,003** |
| 50 | 100 | $2,179 | $142 | $40 | $466 | $191 | **$3,019** |
| 100 | 200 | $4,086 | $246 | $40 | $820 | $357 | **$5,550** |

**Both options, delivered**

| Boats | A: per board | A: order total | B: nav board | B: stern board | B: order total | Lower-cost option |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | $60.13 | $601 | $77.50 | $68.48 | $730 | A, by $129 |
| 10 | $45.74 | $915 | $53.29 | $45.01 | $983 | A, by $68 |
| 15 | $40.89 | $1,227 | $45.30 | $37.30 | $1,239 | A, by $12 |
| 20 | $38.46 | $1,538 | $41.29 | $33.45 | $1,495 | B, by $43 |
| 25 | $37.00 | $1,850 | $38.85 | $31.11 | $1,749 | B, by $101 |
| 30 | $36.01 | $2,161 | $37.22 | $29.54 | $2,003 | B, by $158 |
| 50 | $34.03 | $3,403 | $33.95 | $26.43 | $3,019 | B, by $384 |
| 100 | $32.48 | $6,496 | $31.45 | $24.04 | $5,550 | B, by $946 |
<!-- end model -->

### Landed cost per boat

![Delivered cost per boat](chart_landed_cost.json)

<!-- model: per_boat -->
| Boats | A: Combined | B: Split | RowKraft |
| --- | --- | --- | --- |
| 5 | $120.27 | $145.98 | **$77.94** |
| 10 | $91.49 | $98.30 | **$76.86** |
| 15 | $81.77 | $82.59 | **$76.50** |
| 20 | $76.91 | **$74.74** | $76.32 |
| 25 | $73.99 | **$69.95** | $76.21 |
| 30 | $72.02 | **$66.76** | $76.14 |
| 50 | $68.07 | **$60.38** | $75.99 |
| 100 | $64.96 | **$55.50** | $75.88 |
<!-- end model -->

### Assumptions

| Item | Assumption |
| --- | --- |
| Parts | $129.00 for 10 boards in JLCPCB's last quote of 2026-12-24, including the spares JLCPCB buys: $12.90 per board, 129 parts on 42 JLCPCB part numbers; the cell holder BT1 is $1.28 of that. Nav and stern boards: each line's cost shared equally among its parts, with lines that lose all their parts dropped; JLCPCB's spares and minimum quantities on the smaller lines are ignored, so the split boards' parts are slightly understated. Every line's cost is as JLCPCB's pages showed it for that quote, one line worked out from its unit price (quote_lines.json). Volume price breaks would lower larger orders |
| Hand-fitted parts | $5.04 per board before sales tax on every board: lever switch SW3 (Omron V-154-1C25) $4.06 and USB-B socket J5 (TE 292304-1) $0.98, DigiKey's prices for 10 on 2026-12-17, bought in the US, so no tariff. The same price at every quantity; shipping, screws and labour not included |
| Assembly | Per order and board design: $51.50 setup, $16.54 stencils, and a $1.55 feeder-loading fee for each part number (42 on the combined board, $65.10; 38 on the nav board, $58.90; 36 on the stern board, $55.80), which Standard assembly charges on Basic and Extended parts alike. Per board: $0.71 machine placement for 363 joints, $0.05 packaging and $0.06 for the two USB-C sockets. No fixture, hand-soldering or manual assembly charge |
| Bare boards | $8 for 5, $10 for 10, $16 for 20, $30 for 50, $50 for 100; other sizes rounded up to a batch of 5 and estimated between those; 200 boards estimated at $0.40 each |
| Tariffs | 35% on the assembled boards, the rate JLCPCB collects when it ships duties paid (its rate for PCB and SMT orders since 2026-03-17, not refunded or topped up); the legal rate for parts of marine navigation lights (HTS 8531.90.30.00) is 37.5%: free, plus 25% Section 301 List 3 and 12.5% forced-labour duty, checked 2026-12-12; 90% on stencils (JLCPCB's prepaid US rate, updated 2026-03-17) |
| JLCPCB shipping and brokerage | One combined DHL DDP shipment, $30 + $1 per board, and $40 per shipment for customs clearance |
| Sales tax | 8.25% (Austin, Texas) on goods plus shipping |
| RowKraft | $35 per replacement board, battery included, shipped within the US (no tariffs); $10 shipping per order |
| Battery | Panasonic/Sanyo NCR18650GA, unprotected flat top, fitted after the boards are delivered, $3.94 each from Li-ion Wholesale (marked down from $6.99, no quantity breaks, in stock for at least 100 on 2026-12-09). Shipping by UPS Ground to Austin, $9.64 for 20 cells and $12.41 for 100 at checkout, modelled as $9.00 + $0.035 a cell. No tariff: bought in the US. Fallback: 18650 Battery Store at $5.99 each, $5.50 for 12+, $5.00 for 24+, $4.75 for 50+ and $4.50 for 200+, UPS Ground $11.06 for 20 and $12.84 for 100; that adds about $0.56–1.06 a board |

- **A cheaper way to have the first boards made:** JLCPCB's Economic assembly fits one side only. On Dec 24 it quoted 10 combined boards with only the port face assembled (115 of the 129 parts) at $143.52 before shipping, against $283.67 for both sides ($283.36 when last quoted that evening). The other 14 parts of each board are then soldered by hand: the cell holder, the three green and four white LEDs of the starboard face and six small parts. They cost about $57 to $76 for 10 boards, so about $64 to $83 is left of the saving. The seven LEDs need hot air, and they set the brightness of the starboard and stern lights. The cost tables use the quote for both sides (DO-26).
- **Quote files:** the BOM and placement files uploaded on Dec 23 and again on Dec 24 are the ones in designs/d18650/combined/fab/jlcpcb. The gerbers there are newer: later on Dec 24 the corners of the long and wide tracks were rounded, which changes no connection. The board was quoted again with them that evening, 6 cents less than before, all of it in the parts, and the order saved in the JLCPCB cart has them. The placement file is the one quoted on Dec 17, when the pin-1 or polarity mark of every polarized part that could be seen fully in JLCPCB's placement preview was on the right pad, and D29, D30, Q10 and U1, only partly in view at first, were checked again zoomed in and were right too. On Dec 23 the preview showed every part on its pads and turned as before; the four small parts were not zoomed in on again. On Dec 24 nothing had changed in the preview. The placement file differs on purpose from what KiCad exports, because some of JLCPCB's models are turned or have their reference point elsewhere: BT1 by 90°; D20–D23, D33 and U2 on the top side and D30, D31, D35, D36, D38, Q1–Q4, Q8–Q10, U6, U9, J1 and J2 on the bottom by 180°; U1 and U5 by 270°; J1 and J2 also 1.1 mm (see quote.md).
- **Firm totals:** for other quantities, get a JLCPCB quote with delivered-duty-paid shipping, and a cell quote with shipping.

## The light in its enclosure

<!-- include: build/renders/enclosure.md -->

## On a racing eight at night

<!-- include: build/renders/eight.md -->

<!-- include: assembly.md -->

## Sources and basis

- designs/d18650/design.json: power, drivers, studies (sidelight_leds, sidelight_2nm, stern_white_leds, shared_white_driver, multichannel_drivers, charger_18650, runtime_ncr18650ga), open_decisions and key_figures. Each entry there names its datasheets.
- designs/d18650/sim/README.md: driver, mode-change, copper-path, switch-node and lever-switch simulations, last run Dec 10 to 17, 2026.
- designs/d18650/review/heat_and_brightness_2026-12-10.md: heat, sidelight brightness, the 8 hour jumper and what certification labs test (sim/thermal.py, sim/brightness.py, sim/range_levels.py).
- common/optics/sidelight_cylinder_model.py: the cylinder model behind the intensity figures.
- [MYOUNG BH-18650-B1BA002 holder datasheet](https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2204021730_MYOUNG-BH-18650-B1BA002_C2988620.pdf)
- Panasonic NCR18650GA specification, lygte-info.dk discharge measurements, Batemo's surface temperatures and Sandia's thermal runaway tests, for the cell.
- designs/d18650/References.md: links to the web sources and component datasheets.
