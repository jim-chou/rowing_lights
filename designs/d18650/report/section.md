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

- **Cell:** one 18650 of 2500–3500 mAh, not chosen yet. The figures here use the Panasonic/Sanyo NCR18650GA as a reference cell ({{kf.cell.rated_mAh}} mAh rated, {{kf.cell.typical_mAh}} mAh typical).
- **Sidelights sized for 2 nm,** the range needed on eights (12–20 m). The red sidelight gives about {{kf.red.dead_ahead_cd}} cd dead ahead in the worst case considered, 3% over the 4.3 cd minimum; the green about {{kf.green.dead_ahead_cd}} cd.
- **Stern light raised to {{kf.white.total_mA}} mA** for about {{kf.stern.runtime_h}} hours on the reference cell, roughly {{kf.white.dead_astern_cd}} cd dead astern in the worst case considered.
- **Runtime:** nav mode about {{kf.nav.runtime_h}} hours ({{kf.nav.runtime_range_h}}), which misses the {{kf.nav.target_h}}-hour target; stern mode about {{kf.stern.runtime_h}} hours ({{kf.stern.runtime_range_h}}).
- **Charging:** an IP2312U switching charger at {{kf.charge.current_A}} A, about {{kf.charge.hours_to_full}} hours to full.
- **Cost:** about $88 per boat delivered at 10 boats with two combined boards (Option A), $95 with a nav and a stern board (Option B); at 50 boats $64 and $56. Both beat RowKraft's $70 pair from about 17 boats, and Option B is the cheaper of the two from there up.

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
| White, both faces | {{kf.white.leds}} ams OSRAM DURIS E 2835, 4000 K (C5220767): D20–D23 starboard, D24–D27 port; two strings of 4, 10 Ω ballast each | U4 in stern mode; 2.55 Ω ∥ (R9 3.9 Ω + Q1) = {{kf.white.sense_ohm}} Ω | {{kf.white.total_mA}} mA, about {{kf.white.string_mA}} mA per string |

The red LEDs stand in one column 8 mm from the LED edge (eleven of them, 4 mm apart, over the same span as the three green LEDs on the other face) with the twelfth beside them; the white LEDs are in a column 13 mm from the LED edge, back to back on the two faces. If one red string fails open, the other carries the full 111 mA, 74% of its LEDs' rating: half the light, about 2.2 cd, still enough for 1 nm.

SW1 toggles the light on and off through a flip-flop and a high-side switch; SW2 toggles nav and stern. The light starts off and in nav mode when a cell is put in, and keeps its mode while switched off.

**Changing mode while on.** Going from stern to nav while U4 is running discharges U4's output capacitor into the green string. The simulation (sim/swap.py, with the 2.2 µF output capacitor and 129 mA stern current) gives a peak of 0.76 A in the green string, 0.94 A in the worst case, for about 20 µs, with U4's feedback pin at most 2.27 V. That is inside the green LED's 1.2 A continuous rating and the pin's 3.0 V absolute maximum, so no gate resistors were added. It is to be checked on the bench with the first board.

## Runtime

Reference cell: NCR18650GA, unprotected, 65 mm. Usable energy to the 3.0 V cutoff, from published discharge curves for a new cell at room temperature: about {{kf.cell.energy_to_3V0_Wh.nav}} Wh at the nav-mode current and {{kf.cell.energy_to_3V0_Wh.stern}} Wh at the stern-mode current.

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
| Colour | 625–632 nm; COLREG asks for 616 nm or longer | 492–512.5 nm groups; COLREG green is about 494–510 nm, and JLCPCB cannot choose the group | 4000 K, bin XX55: inside the COLREG white region, by a small margin on its green side |

- **The tube wall decides 2 nm dead ahead.** It has not been measured. If it turns out fully diffusing and passing 50–65%, the sidelights have more margin than shown here; with a wall that scatters mostly forward, the red has 3%.
- **The holder shadows part of the green face.** The green dims by 6–13% aft of the beam, and the stern light by 35–40% from dead astern to 30° toward starboard (an estimate made at the earlier stern current, when its worst case was 5.9 cd).
- **All-round white is not met** with margin by this layout: about 4.1–4.5 cd forward on the holder side. The stern light only has to cover its 135° arc astern.
- Renders of the light in its tube and on an eight are in Appendices A and B.

## Open decisions

As listed in design.json. Some entries were written before later changes on Dec 8 (for example, the cell-size runtimes were estimated at lower currents than the design now uses); the runtime section above has the current figures.

<!-- include: build/open_decisions.md -->

## Cost

<!-- include: build/cost_status.md -->

Option A is two combined boards per boat; Option B is one nav and one stern board per boat, ordered together. Parts and assembly fees come from JLCPCB's online quote of Dec 9, 2026 for 10 combined boards, $278.52 before shipping (recorded in designs/d18650/combined/fab/jlcpcb/quote.md). The nav and stern boards are not drawn: the model prices each as the combined board with the parts it does not need taken off (listed in each board.json), using the quote's line prices. The reference cell, an NCR18650GA, adds $7.00 a board.

| Board | Per boat | Parts | Part numbers (feeder fees) | Joints | Parts per board |
| --- | --- | --- | --- | --- | --- |
| A: Combined | 2 | 111 | 43 | 305 | $12.38 |
| B: Nav (red, green) | 1 | 88 | 40 | 247 | $10.95 |
| B: Stern (white) | 1 | 73 | 40 | 201 | $5.69 |

- **Not on either split board:** the mode switch (SW2, R21, C11, U8 and its decoupling C20, R22, C12) and the red-disable FET Q7. The light comes on in its one mode with the power button.
- **Not on the nav board:** the white strings D20–D27 with their ballast R18 and R19, the white switch Q5, the stern current step Q1 and R9, and the green switch Q4 (the green string goes straight to the driver's sense node).
- **Not on the stern board:** the red channel (U3, L1, D34, C4–C6, D4–D9, D12–D17, R12–R15, R27), the green LEDs D1–D3 with Q4, and the switches Q5 and Q1: both white strings go straight to the sense node and R9 straight to ground, so the stern current (129 mA) is fixed.

Each split board still has 40 of the combined board's 43 part numbers, so each pays almost the full feeder-loading and setup fees. That is why Option B costs more than Option A below about 17 boats.

At 10 boats Option A costs $88.03 per boat delivered, $0.65 more than the preliminary design's Option A ($87.38): the cell costs $1.50 more than the LiPo pouch and the parts about $0.83 more, but the cell is bought in the US and pays no tariff, and this quote has no fixture charge. Option B costs $95.47 at 10 boats ($89.11 for the preliminary design).

All three lines cross at about 17 boats: Option B $75.33, Option A $75.57 and RowKraft $76.41 per boat. From there Option B pulls ahead: $55.50 per boat at 50 boats and $50.35 at 100, against $63.65 and $60.43 for Option A. Delivered, a stern board gets under $35 from 16 boats and a nav board from 32; a combined board from about 50 boards (25 boats).

### Cost per board without setup fees

<!-- model: per_board -->
| Boards per order | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| 5 | $14.68 | $13.14 | $7.80 |
| 10 | $14.08 | $12.54 | $7.20 |
| 20 | $13.88 | $12.34 | $7.00 |
| 50 | $13.68 | $12.14 | $6.80 |
| 100 | $13.58 | $12.04 | $6.70 |
<!-- end model -->

### Landed cost per order

<!-- model: breakdown -->
**Option A (combined board): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $346 | $59 | $40 | $112 | $33 | **$590** |
| 10 | 20 | $552 | $73 | $40 | $163 | $52 | **$880** |
| 15 | 30 | $758 | $87 | $40 | $214 | $70 | **$1,169** |
| 20 | 40 | $963 | $101 | $40 | $265 | $88 | **$1,457** |
| 25 | 50 | $1,169 | $115 | $40 | $316 | $106 | **$1,746** |
| 30 | 60 | $1,374 | $129 | $40 | $366 | $124 | **$2,033** |
| 50 | 100 | $2,193 | $185 | $40 | $569 | $196 | **$3,183** |
| 100 | 200 | $4,231 | $325 | $40 | $1,070 | $376 | **$6,043** |

**Option B (split boards): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $435 | $59 | $40 | $154 | $41 | **$729** |
| 10 | 20 | $598 | $73 | $40 | $189 | $55 | **$955** |
| 15 | 30 | $762 | $87 | $40 | $224 | $70 | **$1,184** |
| 20 | 40 | $927 | $101 | $40 | $260 | $85 | **$1,413** |
| 25 | 50 | $1,090 | $115 | $40 | $295 | $99 | **$1,640** |
| 30 | 60 | $1,254 | $129 | $40 | $330 | $114 | **$1,867** |
| 50 | 100 | $1,907 | $185 | $40 | $470 | $173 | **$2,775** |
| 100 | 200 | $3,534 | $325 | $40 | $818 | $318 | **$5,035** |

**Both options, delivered**

| Boats | A: per board | A: order total | B: nav board | B: stern board | B: order total | Lower-cost option |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | $58.99 | $590 | $77.40 | $68.34 | $729 | A, by $139 |
| 10 | $44.01 | $880 | $52.17 | $43.31 | $955 | A, by $75 |
| 15 | $38.96 | $1,169 | $43.82 | $35.09 | $1,184 | A, by $15 |
| 20 | $36.43 | $1,457 | $39.64 | $30.99 | $1,413 | B, by $44 |
| 25 | $34.91 | $1,746 | $37.09 | $28.50 | $1,640 | B, by $106 |
| 30 | $33.88 | $2,033 | $35.39 | $26.83 | $1,867 | B, by $166 |
| 50 | $31.83 | $3,183 | $31.98 | $23.52 | $2,775 | B, by $408 |
| 100 | $30.21 | $6,043 | $29.37 | $20.99 | $5,035 | B, by $1,008 |
<!-- end model -->

### Landed cost per boat

![Delivered cost per boat](chart_landed_cost.json)

<!-- model: per_boat -->
| Boats | A: Combined | B: Split | RowKraft |
| --- | --- | --- | --- |
| 5 | $117.98 | $145.74 | **$77.94** |
| 10 | $88.03 | $95.47 | **$76.86** |
| 15 | $77.91 | $78.91 | **$76.50** |
| 20 | $72.85 | **$70.63** | $76.32 |
| 25 | $69.82 | **$65.59** | $76.21 |
| 30 | $67.77 | **$62.22** | $76.14 |
| 50 | $63.65 | **$55.50** | $75.99 |
| 100 | $60.43 | **$50.35** | $75.88 |
<!-- end model -->

### Assumptions

| Item | Assumption |
| --- | --- |
| Parts | $123.75 for 10 boards in JLCPCB's quote of 2026-12-09, including the spares JLCPCB buys: $12.38 per board. 111 parts on 43 JLCPCB part numbers; the cell holder BT1 is $1.28 of that. Nav and stern boards: each line's cost shared equally among its parts, with lines that lose all their parts dropped; JLCPCB's spares and minimum quantities on the smaller lines are ignored, so the split boards' parts are slightly understated. Line costs not read from the quote page are JLCPCB catalogue prices scaled to the quote's total (quote_lines.json). Volume price breaks would lower larger orders |
| Assembly | Per order and board design: $51.50 setup, $16.54 stencils, and a $1.55 feeder-loading fee for each part number (43 on the combined board, $66.65; 40 on each split board, $62.00), which Standard assembly charges on Basic and Extended parts alike. Per board: $0.60 machine placement for the combined board's 305 joints (pro rata for the others), $0.05 packaging and $0.06 for the two USB-C sockets. No fixture, hand-soldering or manual assembly charge |
| Bare boards, tariffs, JLCPCB shipping, brokerage, sales tax, RowKraft | As for the preliminary design |
| Battery | Reference cell Panasonic/Sanyo NCR18650GA, unprotected flat top, $7.00 each from US retailers (web listings of $6.99–7.50, checked 2026-12-09; the cell is not chosen). Shipping $15 per order plus $0.40 a cell, the preliminary design's assumption, not a quote. No tariff: bought in the US |

- **Quote files:** the BOM and placement files were uploaded as they stood on Dec 9. JLCPCB's model of the cell holder BT1 is turned 90° from KiCad's footprint, so cpl.csv gives BT1 0° instead of the board's 90° (checked in JLCPCB's placement preview); check the other parts before ordering.
- **Firm totals:** for other quantities, get a JLCPCB quote with delivered-duty-paid shipping, and a cell quote with shipping.

## Sources and basis

- designs/d18650/design.json: power, drivers, studies (sidelight_leds, sidelight_2nm, stern_white_leds, shared_white_driver, multichannel_drivers, charger_18650, runtime_ncr18650ga), open_decisions and key_figures. Each entry there names its datasheets.
- designs/d18650/sim/README.md: mode-change simulation, Dec 8, 2026.
- common/optics/sidelight_cylinder_model.py: the cylinder model behind the intensity figures.
- [MYOUNG BH-18650-B1BA002 holder datasheet](https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2204021730_MYOUNG-BH-18650-B1BA002_C2988620.pdf)
- Panasonic NCR18650GA datasheet and lygte-info.dk discharge measurements, for the reference cell.

## Appendix A: The light in its enclosure

<!-- include: build/renders/enclosure.md -->

## Appendix B: On a racing eight at night

<!-- include: build/renders/eight.md -->
