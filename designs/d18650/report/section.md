<!--
The d18650 design's section of "Boat Light Design Report.pdf". Edit this file, then run:
    python designs/d18650/report/build_section.py     (this section, then the whole report)
or  python report/build.py --design d18650            (the same)
{{kf.x.y}} is filled in from design.json key_figures, {{pcb.combined.x}} from the KiCad layout
(read only). "include:" comments pull in Markdown written by the build: the open decisions and
cost status from design.json (build_section.py), the render appendices from common/render
(KiCad's Python; cached in build/renders/ until their inputs change).
Supported Markdown: see report/mdconv.py. # starts this design's major section.
-->

# 18650 cell design

One 18650 Li-ion cell in a surface-mount holder instead of the preliminary design's 1800 mAh LiPo pouch, on the same 55 × 109 mm board, with the same edges and the same white translucent tube. Started on Dec 8, 2026 from a copy of the preliminary combined board. Everything in this section comes from designs/d18650/design.json and the simulations in designs/d18650/sim, as of Dec 9, 2026, except the layout counts, which the build reads from the KiCad board, and the renders.

The combined board's schematic is drawn and its layout has started: {{pcb.combined.on_board}} of its {{pcb.combined.footprints}} footprints are on the board and {{pcb.combined.tracks}} tracks are routed. Still beside the board: {{pcb.combined.beside_refs}}. The nav and stern boards are not drawn; they are priced as the combined board with parts removed (see Cost).

## Summary

- **Cell:** one Panasonic/Sanyo NCR18650GA, unprotected flat top, 65 mm long ({{kf.cell.rated_mAh}} mAh rated, {{kf.cell.typical_mAh}} mAh typical). The boards ship from JLCPCB without cells; the cells are fitted after the boards are delivered.
- **Sidelights sized for 2 nm,** the range needed on eights (12–20 m). The red sidelight gives about {{kf.red.dead_ahead_cd}} cd dead ahead in the worst case considered, 3% over the 4.3 cd minimum; the green about {{kf.green.dead_ahead_cd}} cd.
- **Stern light raised to {{kf.white.total_mA}} mA** for about {{kf.stern.runtime_h}} hours on this cell, roughly {{kf.white.dead_astern_cd}} cd dead astern in the worst case considered.
- **Runtime:** nav mode about {{kf.nav.runtime_h}} hours ({{kf.nav.runtime_range_h}}), which misses the {{kf.nav.target_h}}-hour target; stern mode about {{kf.stern.runtime_h}} hours ({{kf.stern.runtime_range_h}}).
- **Charging:** an IP2312U switching charger at {{kf.charge.current_A}} A, about {{kf.charge.hours_to_full}} hours to full.
- **Cost:** about $80 per boat delivered at 10 boats with two combined boards (Option A), $88 with a nav and a stern board (Option B); at 50 boats $56 and $48. Option A beats RowKraft's $70 pair from about 12 boats and Option B from about 14; Option B is the cheaper of the two from about 17.

## Power and charging

| Function | Part | Notes |
| --- | --- | --- |
| Cell holder | MYOUNG BH-18650-B1BA002 (BT1, LCSC C2988620), on the green face | 68.9 mm between the end walls: 65 mm unprotected cells fit; 69–70 mm protected cells are tight. In the 55 mm bore, about 1.2–1.5 mm clear of the wall for the cell and 1.5 mm for the holder. The holder accepts a cell either way round |
| Cell protection | XySemi XB5352A (U2), low side | 4.30 V overcharge, 2.40 V over-discharge, 3.2 A typical overcurrent, 45 mΩ switches. Replaced a DW01A and S8205A pair on Dec 8 |
| Reverse cell | AO3401A (Q2) switched by AO3400A (Q3); red "wrong polarity" LED D33 | As in the preliminary design. R26 lets USB recharge the cell after the protector has cut off |
| Charger | Injoinic IP2312U (U1), synchronous buck, {{kf.charge.current_A}} A (R5 100 kΩ ∥ R30 1 MΩ) | {{kf.charge.hours_to_full}} h to full on 3000–3500 mAh, about 0.35 W lost, about {{kf.charge.usb_current_A}} A from USB. Thermistor TH1 against the holder stops charging below 0 °C and above about 45 °C. Replaced the TP4056 at 580 mA |
| USB-C inputs | J1 and J2, ORed through SS54 Schottky diodes (D28, D29), SMF5.0A surge diode | Full charge current needs about 4.9 V at the connector; weaker sources charge more slowly |
| Cutoff | Siproin SSP61CN3002MR supervisor (U9), {{kf.cutoff_V}} V ±2%, measured at the cell | Turns the light off at about 3.02–3.04 V at the cell; no low-battery warning before that |
| Charge indicators | D31 red (charging), D32 green (full) | On the port face between SW1 and J2 |
| Buttons | SW1 power, SW2 mode: KSC641JLFS, IP67 | The tube is not sealed, so the switches are |

With no USB power the charger draws 30–50 µA from the cell, about 0.3–0.4 mAh a day.

## Drivers and LED currents

Two TPS61165 boost drivers. Red has its own (U3). Green and white share U4, which works because nav mode (red and green) and stern mode (white) are never on together: Q4 connects the green string and Q5 the two white strings to U4's sense resistor, and in stern mode Q1 adds R9 in parallel to raise the current. An earlier study kept one TPS61165 per colour rather than a multichannel driver; the shared green and white driver came after it.

| Light | LEDs | Driver and sense | Current |
| --- | --- | --- | --- |
| Red, port face | {{kf.red.leds}} TUOZHAN S2-2835SRTA-150mA (C2827313), two strings of 6, 10 Ω ballast each | U3; R14 2.2 Ω ∥ R15 10 Ω = {{kf.red.sense_ohm}} Ω | {{kf.red.total_mA}} mA, about {{kf.red.string_mA}} mA per string |
| Green, starboard face | {{kf.green.leds}} OSRAM LV CRBP.01 (C17387904), one string | U4 in nav mode; R16 ∥ R17 = {{kf.green.sense_ohm}} Ω | {{kf.green.total_mA}} mA |
| White, both faces | {{kf.white.leds}} ams OSRAM DURIS E 2835, 3000 K (C5220765): D20–D23 starboard, D24–D27 port; two strings of 4, 10 Ω ballast each | U4 in stern mode; 2.55 Ω ∥ (R9 3.9 Ω + Q1) = {{kf.white.sense_ohm}} Ω | {{kf.white.total_mA}} mA, about {{kf.white.string_mA}} mA per string |

The red LEDs stand in one column 8 mm from the LED edge (eleven of them, 4 mm apart, over the same span as the three green LEDs on the other face) with the twelfth beside them; the white LEDs are in a column 13 mm from the LED edge, back to back on the two faces. If one red string fails open, the other carries the full 111 mA, 74% of its LEDs' rating: half the light, about 2.2 cd, still enough for 1 nm.

SW1 toggles the light on and off through a flip-flop and a high-side switch; SW2 toggles nav and stern. The light starts off and in nav mode when a cell is put in, and keeps its mode while switched off.

**Changing mode while on.** Going from stern to nav while U4 is running discharges U4's output capacitor into the green string. The simulation (sim/swap.py, with the 2.2 µF output capacitor and 129 mA stern current) gives a peak of 0.76 A in the green string, 0.94 A in the worst case, for about 20 µs, with U4's feedback pin at most 2.27 V. That is inside the green LED's 1.2 A continuous rating and the pin's 3.0 V absolute maximum, so no gate resistors were added. It is to be checked on the bench with the first board.

## Runtime

Cell: NCR18650GA, unprotected, 65 mm. Usable energy to the 3.0 V cutoff, from published discharge curves for a new cell at room temperature: about {{kf.cell.energy_to_3V0_Wh.nav}} Wh at the nav-mode current and {{kf.cell.energy_to_3V0_Wh.stern}} Wh at the stern-mode current.

| Mode | Drivers' output | From the cell | Runtime | At 0–5 °C |
| --- | --- | --- | --- | --- |
| Nav (red and green) | red 1.51 W, green 0.63 W | about {{kf.nav.cell_power_W}} W, {{kf.nav.cell_current_mA}} mA | **{{kf.nav.runtime_h}} h** ({{kf.nav.runtime_range_h}}) | about {{kf.nav.runtime_cold_h}} h |
| Stern (white) | about 1.6 W | about {{kf.stern.cell_power_W}} W, {{kf.stern.cell_current_mA}} mA | **{{kf.stern.runtime_h}} h** ({{kf.stern.runtime_range_h}}) | about {{kf.stern.runtime_cold_h}} h |

Basis: TPS61165 efficiency 85% typical, with the ranges covering 80–88%, plus about 0.2 Ω in the reverse-cell switch, the protector, the power switch and the holder. Nav mode misses the {{kf.nav.target_h}}-hour target: that would need about 1.9 W from the cell instead of 2.6 W. Measure the cell current in both modes on the first board.

The drivers hold the LED current constant, so the lights keep full brightness until the cutoff turns them off.

## Visibility

COLREG Annex I asks for 0.9 cd for 1 nm and 4.3 cd for 2 nm. Boats of 12–20 m, which includes eights, need 2 nm sidelights; every boat needs a 2 nm sternlight. This design sizes both for 2 nm. Its brightness figures use a deliberately pessimistic basis. {{kf.intensity_basis}}.

| | Red, port | Green, starboard | White, stern |
| --- | --- | --- | --- |
| Dead ahead (astern for white), worst case considered | {{kf.red.dead_ahead_cd}} cd | about {{kf.green.dead_ahead_cd}} cd, at the {{kf.green.dead_ahead_mA}} mA first studied; U4 now sets {{kf.green.total_mA}} mA | roughly {{kf.white.dead_astern_cd}} cd |
| How it was found | Scaled linearly in flux from the preliminary design's cylinder-model results (75.4 lm gives 4.7 cd), red taken warm. A model run of this layout gave 5.35 cd for 71 lm at that wall, before the warm allowance | Scaled linearly from the preliminary design's cylinder model results; not re-run with the holder | Cylinder model with the holder as a box at 39 mA, scaled by 1.6 for 65 mA per string; not re-modelled |
| 2 nm minimum | 4.3 cd | 4.3 cd | 4.3 cd |
| Colour | 625–632 nm; COLREG asks for 616 nm or longer | 492–512.5 nm groups; COLREG green is about 494–510 nm, and JLCPCB cannot choose the group | 3000 K, bin XX57: inside the COLREG white region with about 6 times the margin of the 4000 K bin on its green side; the bin can reach about 2870 K |

- **The tube wall decides 2 nm dead ahead.** It has not been measured. If it turns out fully diffusing and passing 50–65%, the sidelights have more margin than shown here; with a wall that scatters mostly forward, the red has 3%.
- **The holder shadows part of the green face.** The green dims by 6–13% aft of the beam, and the stern light by 35–40% from dead astern to 30° toward starboard (an estimate made at the earlier stern current, when its worst case was 5.9 cd).
- **All-round white is not met** with margin by this layout: about 4.1–4.5 cd forward on the holder side. The stern light only has to cover its 135° arc astern.
- Renders of the light in its tube and on an eight are in Appendices A and B.

## Open decisions

As listed in design.json, with the review IDs that track them. Decided items are in the sections above.

<!-- include: build/open_decisions.md -->

## Cost

<!-- include: build/cost_status.md -->

Option A is two combined boards per boat; Option B is one nav and one stern board per boat, ordered together. Parts and assembly fees come from JLCPCB's online quote of Dec 9, 2026 for 10 combined boards, $278.79 before shipping, re-quoted after the change to 3000 K white LEDs (recorded in designs/d18650/combined/fab/jlcpcb/quote.md). Changes since that quote are priced from JLCPCB's catalogue or the quote's own lines: the switch-node snubbers R34/C25 and R35/C26 add one feeder-loading fee for their new 220 pF line, and merging part numbers removes three (C4/C7 to 10 µF, C14 to 2.2 µF, and R6/R7 to 470 Ω, with R36–R38 added in parallel with R7 for the green charge LED). The nav and stern boards are not drawn: the model prices each as the combined board with the parts it does not need taken off (listed in each board.json), using the quote's line prices. The cell, an NCR18650GA, adds $3.94 a board (Li-ion Wholesale).

| Board | Per boat | Parts | Part numbers (feeder fees) | Joints | Parts per board |
| --- | --- | --- | --- | --- | --- |
| A: Combined | 2 | 118 | 41 | 319 | $12.48 |
| B: Nav (red, green) | 1 | 95 | 38 | 261 | $11.00 |
| B: Stern (white) | 1 | 78 | 38 | 211 | $5.81 |

- **Not on either split board:** the mode switch (SW2, R21, C11, U8 and its decoupling C20, R22, C12) and the red-disable FET Q7. The light comes on in its one mode with the power button.
- **Not on the nav board:** the white strings D20–D27 with their ballast R18 and R19, the white switch Q5, the stern current step Q1 and R9, and the green switch Q4 (the green string goes straight to the driver's sense node).
- **Not on the stern board:** the red channel (U3, L1, D34, C4–C6, D4–D9, D12–D17, R12–R15, R27), the green LEDs D1–D3 with Q4, and the switches Q5 and Q1: both white strings go straight to the sense node and R9 straight to ground, so the stern current (129 mA) is fixed.

Each split board still has 38 of the combined board's 41 part numbers, so each pays almost the full feeder-loading and setup fees. That is why Option B costs more than Option A below about 17 boats.

At 10 boats Option A costs $79.90 per boat delivered, $7.26 less than the preliminary design's Option A ($87.16), and Option B $86.82 ($91.37 for the preliminary design). The cell is the difference: $3.94 from a US retailer with no tariff, against $5.50 plus a 35% tariff for the preliminary design's LiPo pouch from China; the parts cost about $0.94 more and this quote has no fixture charge.

Option A beats RowKraft from about 12 boats ($75.08 against $76.68 per boat) and Option B from about 13 ($75.98 against $76.61). Option B overtakes Option A at about 17 boats ($67.31 against $67.90) and pulls ahead from there: $48.08 per boat at 50 boats and $43.10 at 100, against $56.41 and $53.29 for Option A. Delivered, a stern board gets under $35 from 13 boats and a nav board from 22; a combined board from about 32 boards (16 boats).

### Cost per board without setup fees

<!-- model: per_board -->
| Boards per order | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| 5 | $14.82 | $13.22 | $7.93 |
| 10 | $14.22 | $12.62 | $7.33 |
| 20 | $14.02 | $12.42 | $7.13 |
| 50 | $13.82 | $12.22 | $6.93 |
| 100 | $13.72 | $12.12 | $6.83 |
<!-- end model -->

### Landed cost per order

<!-- model: breakdown -->
**Option A (combined board): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $313 | $49 | $40 | $111 | $30 | **$544** |
| 10 | 20 | $491 | $60 | $40 | $163 | $45 | **$799** |
| 15 | 30 | $667 | $70 | $40 | $214 | $61 | **$1,052** |
| 20 | 40 | $843 | $80 | $40 | $266 | $76 | **$1,306** |
| 25 | 50 | $1,019 | $91 | $40 | $317 | $92 | **$1,559** |
| 30 | 60 | $1,195 | $101 | $40 | $368 | $107 | **$1,811** |
| 50 | 100 | $1,897 | $142 | $40 | $572 | $168 | **$2,820** |
| 100 | 200 | $3,643 | $246 | $40 | $1,079 | $321 | **$5,329** |

**Option B (split boards): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $399 | $49 | $40 | $152 | $37 | **$678** |
| 10 | 20 | $532 | $60 | $40 | $187 | $49 | **$868** |
| 15 | 30 | $667 | $70 | $40 | $223 | $61 | **$1,062** |
| 20 | 40 | $803 | $80 | $40 | $259 | $73 | **$1,255** |
| 25 | 50 | $936 | $91 | $40 | $295 | $85 | **$1,447** |
| 30 | 60 | $1,070 | $101 | $40 | $330 | $97 | **$1,638** |
| 50 | 100 | $1,606 | $142 | $40 | $472 | $144 | **$2,404** |
| 100 | 200 | $2,938 | $246 | $40 | $823 | $263 | **$4,310** |

**Both options, delivered**

| Boats | A: per board | A: order total | B: nav board | B: stern board | B: order total | Lower-cost option |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | $54.37 | $544 | $72.24 | $63.29 | $678 | A, by $134 |
| 10 | $39.95 | $799 | $47.78 | $39.04 | $868 | A, by $69 |
| 15 | $35.07 | $1,052 | $39.70 | $31.08 | $1,062 | A, by $10 |
| 20 | $32.64 | $1,306 | $35.65 | $27.11 | $1,255 | B, by $51 |
| 25 | $31.18 | $1,559 | $33.18 | $24.69 | $1,447 | B, by $112 |
| 30 | $30.18 | $1,811 | $31.53 | $23.08 | $1,638 | B, by $173 |
| 50 | $28.20 | $2,820 | $28.22 | $19.87 | $2,404 | B, by $416 |
| 100 | $26.64 | $5,329 | $25.68 | $17.42 | $4,310 | B, by $1,019 |
<!-- end model -->

### Landed cost per boat

![Delivered cost per boat](chart_landed_cost.json)

<!-- model: per_boat -->
| Boats | A: Combined | B: Split | RowKraft |
| --- | --- | --- | --- |
| 5 | $108.75 | $135.53 | **$77.94** |
| 10 | $79.90 | $86.82 | **$76.86** |
| 15 | **$70.15** | $70.78 | $76.50 |
| 20 | $65.28 | **$62.76** | $76.32 |
| 25 | $62.35 | **$57.87** | $76.21 |
| 30 | $60.37 | **$54.60** | $76.14 |
| 50 | $56.41 | **$48.08** | $75.99 |
| 100 | $53.29 | **$43.10** | $75.88 |
<!-- end model -->

### Assumptions

| Item | Assumption |
| --- | --- |
| Parts | $124.02 for 10 boards in JLCPCB's quote of 2026-12-09 (re-quoted after the 3000 K LED change), including the spares JLCPCB buys: $12.40 per board. 111 parts on 43 JLCPCB part numbers at the quote; the parts added since (the four snubber parts, and R36–R38) and the three part numbers merged away (design.json changed_after_quote) bring it to 118 parts on 41 part numbers, $12.48 per board; the cell holder BT1 is $1.28 of that. Nav and stern boards: each line's cost shared equally among its parts, with lines that lose all their parts dropped; JLCPCB's spares and minimum quantities on the smaller lines are ignored, so the split boards' parts are slightly understated. Line costs not read from the quote page are JLCPCB catalogue prices scaled to the quote's total (quote_lines.json). Volume price breaks would lower larger orders |
| Assembly | Per order and board design: $51.50 setup, $16.54 stencils, and a $1.55 feeder-loading fee for each part number (41 on the combined board, $63.55; 38 on each split board, $58.90), which Standard assembly charges on Basic and Extended parts alike. Per board: $0.62 machine placement for the combined board's 319 joints (pro rata for the others), $0.05 packaging and $0.06 for the two USB-C sockets. No fixture, hand-soldering or manual assembly charge |
| Bare boards, tariffs, JLCPCB shipping, brokerage, sales tax, RowKraft | As for the preliminary design |
| Battery | Panasonic/Sanyo NCR18650GA, unprotected flat top, fitted after the boards are delivered, $3.94 each from Li-ion Wholesale (marked down from $6.99, no quantity breaks, in stock for at least 100 on 2026-12-09). Shipping by UPS Ground to Austin, $9.64 for 20 cells and $12.41 for 100 at checkout, modelled as $9.00 + $0.035 a cell. No tariff: bought in the US. Fallback: 18650 Battery Store at $5.99 each, $5.50 for 12+, $5.00 for 24+, $4.75 for 50+ and $4.50 for 200+, UPS Ground $11.06 for 20 and $12.84 for 100; that adds about $0.56–1.06 a board |

- **Quote files:** the BOM and placement files were uploaded as they stood on Dec 9. JLCPCB's model of the cell holder BT1 is turned 90° from KiCad's footprint, so cpl.csv gives BT1 0° instead of the board's 90° (checked in JLCPCB's placement preview). Seventeen more parts' rotations are corrected in cpl.csv: D20-D23 and U2 on top; Q1-Q4, Q6, U9, U6, D28, D31, D32 and D35 turned 180°, and U1 and U5 turned 270°, on the bottom. A re-upload showed every polarized part's pin-1 or + mark on the right pad (see quote.md).
- **Firm totals:** for other quantities, get a JLCPCB quote with delivered-duty-paid shipping, and a cell quote with shipping.

## Sources and basis

- designs/d18650/design.json: power, drivers, studies (sidelight_leds, sidelight_2nm, stern_white_leds, shared_white_driver, multichannel_drivers, charger_18650, runtime_ncr18650ga), open_decisions and key_figures. Each entry there names its datasheets.
- designs/d18650/sim/README.md: mode-change simulation, Dec 8, 2026.
- common/optics/sidelight_cylinder_model.py: the cylinder model behind the intensity figures.
- [MYOUNG BH-18650-B1BA002 holder datasheet](https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2204021730_MYOUNG-BH-18650-B1BA002_C2988620.pdf)
- Panasonic NCR18650GA datasheet and lygte-info.dk discharge measurements, for the cell.

## Appendix A: The light in its enclosure

<!-- include: build/renders/enclosure.md -->

## Appendix B: On a racing eight at night

<!-- include: build/renders/eight.md -->
