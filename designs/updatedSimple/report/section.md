<!--
The updatedSimple design's section of "Boat Light Design Report.pdf". Edit this file, then run:
    python designs/updatedSimple/report/build_section.py     (this section, then the whole report)
or  python report/build.py --design updatedSimple            (the same)
The {{...}} values and the files under build/ are written by build_section.py from the run-time model,
the board files, the cost model, the renders and review/REVIEWS.md; its docstring lists them. The
fuller notes are in ../README.md.
Supported Markdown: see report/mdconv.py. # starts this design's major section.
-->

# updatedSimple: the RowKraft circuit on an 18650

The RowKraft Beacon's circuit with more energy and more LEDs, and nothing cleverer: no controller, no boost converter and no LED drivers. It keeps RowKraft's 55 × 109 mm outline, lever switch and USB sockets, puts a protected 18650 cell in a holder where the 1000 mAh pouch cell was, and has 24 LEDs in place of 12. Each bank of LEDs runs from the cell through one resistor, so the light dims as the cell runs down, as RowKraft's does.

It was drawn on Dec 13, 2026 and last quoted by JLCPCB on Dec 23, 2026. **None of its boards has been built.**

## The three boards

| Board | What it is | LEDs | Footprints, tracks |
| --- | --- | --- | --- |
| **bow** | Bow light, through-hole, for hand soldering or JLCPCB's through-hole assembly | 12 red and 12 green 5 mm ovals | {{pcb.bow.footprints}}, {{pcb.bow.tracks}} |
| **bow_smt** | Bow light, surface-mount, with two jumpers for a 4-hour or an 8-hour mode | 12 red and 12 green 2835 parts | {{pcb.bow_smt.footprints}}, {{pcb.bow_smt.tracks}} |
| **bowstern_smt** | Bow or stern light, chosen by one jumper | 6 red, 6 green and 12 white 2835 parts | {{pcb.bowstern_smt.footprints}}, {{pcb.bowstern_smt.tracks}} |

The three share the charger, fuse, switch, holder and USB sockets. The switch and the cell holder are fitted by hand on all of them.

**USB face, which faces port.** Left to right: bow, bow_smt, bowstern_smt. The red LEDs are on this face, along the edge that faces the bow. On bowstern_smt half the LED positions are left empty on purpose. The red and green LEDs sit back to back at the same heights, and so do the white LEDs of the two faces, in the rows between.

![bow, USB face](../bow/fab/render_usb_face.png) ![bow_smt, USB face](../bow_smt/fab/render_usb_face.png) ![bowstern_smt, USB face](../bowstern_smt/fab/render_usb_face.png)

**Battery face, which faces starboard.** The same order. The green LEDs, the cell holder and the lever switch are on this face.

![bow, battery face](../bow/fab/render_battery_face.png) ![bow_smt, battery face](../bow_smt/fab/render_battery_face.png) ![bowstern_smt, battery face](../bowstern_smt/fab/render_battery_face.png)

These are KiCad 3D renders. The two bow boards are drawn with sockets their builds leave off: only the USB-C socket J2 is fitted there. On the bow/stern board the USB-B socket J1 is fitted (by hand) but not drawn (only its holes show), and the second USB-C socket J3 is drawn but not fitted. The holder is drawn with a sister part's model, which is 19.0 mm tall against the real part's 21.3 mm.

## Summary

- **Run time:** the bow/stern board runs about {{sim.bowstern_bow.hours_to_3V0}} hours as a bow light and {{sim.bowstern_stern.hours_to_3V0}} as a stern light, down to 3.0 V at the cell. The through-hole bow light runs about {{sim.main.hours_to_3V0}} hours, the surface-mount one {{sim.smt.hours_to_3V0}} hours in its 8-hour mode and {{sim.smt_4h.hours_to_3V0}} in its 4-hour mode.
- **It dims.** After 8 hours, or when the cell runs out if that is sooner, each board gives roughly 45 to 60% of the light it started with. The exception is bow_smt in its 4-hour mode: about 35 to 40% when its cell runs out after 5.5 hours.
- **Brightness:** at the LEDs, the bow boards start two to five times as bright as the model's figure for RowKraft's bow light. How much of that gets through the tube has not been worked out properly for this design (see Visibility).
- **Charging:** about 5 hours at 1 A, with the light switched off.
- **Cost:** {{us.C.10}} per boat delivered at 10 boats with bow/stern boards at both ends, against {{us.RowKraft.10}} for RowKraft's pair of replacement boards. It becomes the cheaper of the two from about {{cross.C}} boats.
- **Biggest unknowns:** how warm the LEDs get and how much they vary from batch to batch, which decide whether red stays brighter than green on the bow/stern board; how the holder fits the cell and the tube; and heat, which has not been simulated.

## Power and charging

| Function | Part | Notes |
| --- | --- | --- |
| Cell | Protected 18650, Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside) | 69.1 × 18.6 mm, {{capacity_mAh}} mAh minimum. The protection against over-discharge is inside the cell |
| Cell holder | MPD BH-18650-PC (BT1) | The only one-piece holder found whose maker says it takes protected cells. Its drawing does not give the length of the cavity, so check a sample with the cell first. It stands 6 mm off-centre, away from the LEDs |
| Cell put in backwards | Fuse F1 (resettable, 2 A hold) and Schottky diode D26 (5 A) | The diode conducts and the fuse opens. Until it does, the charger sees about −0.6 V, past its −0.3 V limit. Not tested |
| Charger | TP4056 (U1), linear, set to 1 A | About 5 hours to full (4.5 to 5.5), against 8 for RowKraft's 0.5 A charger. It needs a USB source that can give 1 A, and slows down below about 5.2 V at the socket |
| USB sockets | USB-C (J2) fitted, and on the bow/stern board a full-size USB-B (J1), TE 292304-1 with a stainless steel shell, fitted by hand; a place for a second USB-C (J3) | Each has its own diode, so chargers on two sockets are never joined. D55 clamps surges |
| Charge light | D13, at the top edge | On while charging, off when full or unplugged |
| Switch | Lever switch (SW1), as on the RowKraft board | Bolted on and wired by hand |

- **Switch the light off to charge.** The LEDs are fed from the same point as the cell, so with the switch on the charge never finishes and a flat cell may not start charging at all. Nothing is damaged. The battery face says "OFF TO CHARGE" next to the switch.
- **Charge indoors.** There is no temperature cut-off, and the cell's datasheet halves the allowed current below 10 °C.
- **The charger gets hot,** about 1.3 W in mid-charge and up to 2 W on a low cell, and lowers its own current when it does. Its ground pad is soldered through a hole from the battery face; left unsoldered, it overheats.

## LEDs and resistors

| Board and mode | Red | Green | White |
| --- | --- | --- | --- |
| bow, as drawn | 12 Cree ovals, 8.2 Ω per six, {{sim.main.start.red_mA_per_led}} mA each | 12 Cree ovals, 10 Ω per six, {{sim.main.start.green_mA_per_led}} mA each | none |
| bow, as JLCPCB can fit it | The same LEDs, 12 Ω per six, {{sim.main_jlcpcb.start.red_mA_per_led}} mA each | 12 straw-hat LEDs, 12 Ω per six, {{sim.main_jlcpcb.start.green_mA_per_led}} mA each | none |
| bow_smt, 8-hour mode | 12 OSRAM, 9.3 Ω per six in effect, {{sim.smt.start.red_mA_per_led}} mA each | 12 TOGIALED, 15.0 Ω per six in effect, {{sim.smt.start.green_mA_per_led}} mA each | none |
| bow_smt, 4-hour mode | 3.9 Ω per six, {{sim.smt_4h.start.red_mA_per_led}} mA each | 5.6 Ω per six, {{sim.smt_4h.start.green_mA_per_led}} mA each | none |
| bowstern_smt | 6 OSRAM, 6.8 Ω per three, {{sim.bowstern_bow.start.red_mA_per_led}} mA each | 6 OSRAM, 43 Ω per three, {{sim.bowstern_bow.start.green_mA_per_led}} mA each | 12 OSRAM 3000 K, 10 Ω per three, {{sim.bowstern_stern.start.red_mA_per_led}} mA each |

Currents are on a full cell, from the run-time model.

- **Red and green fade together.** On plain resistors red would lose brightness more slowly than green. A rectifier diode (D27) in the red feed takes about 0.8 V off it, which makes red fall at about green's rate. The bow/stern board's greens need less voltage, so there D27 is a Schottky diode that takes about 0.35 V.
- **The mode jumpers on bow_smt** (J4 for red, J5 for green) each short out one extra resistor. Both caps on 4H gives about twice the light for half the time. Set both the same, or red and green no longer match.
- **The bow/stern jumper on bowstern_smt** (J4) sends the switched cell to the red and green LEDs or to the white ones, never both. With no cap nothing lights. The whites are on both faces because the stern light's arc is centred on the board's LED edge.

## Run time and brightness

From designs/updatedSimple/sim/runtime_model.py, ±15%. The intensities are the sum of one face's LEDs, bare, with no tube around them, so they are not what an observer would see and cannot be compared with the 18650 cell design's figures.

| Board and mode | Cell current, full | Hours to 3.0 V | On an aged cell | Red, start / 8 h | Green, start / 8 h |
| --- | --- | --- | --- | --- | --- |
| bow, as drawn | {{sim.main.start.cell_mA}} mA | **{{sim.main.hours_to_3V0}}** | {{sim.main.cold_or_aged_cell_hours}} | {{sim.main.points.0.red_cd}} / {{sim.main.points.8.red_cd}} cd | {{sim.main.points.0.green_cd}} / {{sim.main.points.8.green_cd}} cd |
| bow, as JLCPCB can fit it | {{sim.main_jlcpcb.start.cell_mA}} mA | **{{sim.main_jlcpcb.hours_to_3V0}}** | {{sim.main_jlcpcb.cold_or_aged_cell_hours}} | {{sim.main_jlcpcb.points.0.red_cd}} / {{sim.main_jlcpcb.points.8.red_cd}} cd | {{sim.main_jlcpcb.points.0.green_cd}} / {{sim.main_jlcpcb.points.8.green_cd}} cd |
| bow_smt, 8-hour mode | {{sim.smt.start.cell_mA}} mA | **{{sim.smt.hours_to_3V0}}** | {{sim.smt.cold_or_aged_cell_hours}} | {{sim.smt.points.0.red_cd}} / {{sim.smt.points.8.red_cd}} cd | {{sim.smt.points.0.green_cd}} / {{sim.smt.points.8.green_cd}} cd |
| bow_smt, 4-hour mode | {{sim.smt_4h.start.cell_mA}} mA | **{{sim.smt_4h.hours_to_3V0}}** | {{sim.smt_4h.cold_or_aged_cell_hours}} | {{sim.smt_4h.points.0.red_cd}} / {{sim.smt_4h.points.4.red_cd}} cd at 4 h | {{sim.smt_4h.points.0.green_cd}} / {{sim.smt_4h.points.4.green_cd}} cd at 4 h |
| bowstern_smt, bow | {{sim.bowstern_bow.start.cell_mA}} mA | **{{sim.bowstern_bow.hours_to_3V0}}** | {{sim.bowstern_bow.cold_or_aged_cell_hours}} | {{sim.bowstern_bow.points.0.red_cd}} / {{sim.bowstern_bow.points.6.red_cd}} cd at 6 h | {{sim.bowstern_bow.points.0.green_cd}} / {{sim.bowstern_bow.points.6.green_cd}} cd at 6 h |
| RowKraft's bow light, redrawn | {{sim.rowkraft_bow.start.cell_mA}} mA | **{{sim.rowkraft_bow.hours_to_3V0}}** | {{sim.rowkraft_bow.cold_or_aged_cell_hours}} | {{sim.rowkraft_bow.points.0.red_cd}} / {{sim.rowkraft_bow.points.8.red_cd}} cd | {{sim.rowkraft_bow.points.0.green_cd}} / {{sim.rowkraft_bow.points.8.green_cd}} cd |

As a stern light, bowstern_smt draws {{sim.bowstern_stern.start.cell_mA}} mA from a full cell, runs **{{sim.bowstern_stern.hours_to_3V0}} hours** ({{sim.bowstern_stern.cold_or_aged_cell_hours}} on an aged cell) and gives {{sim.bowstern_stern.points.0.red_cd}} cd a face at the start and {{sim.bowstern_stern.points.8.red_cd}} cd after 8 hours. Until Dec 15, 2026 it had 24 of another OSRAM white: {{sim.stern_jtlps1_24.points.0.red_cd}} and {{sim.stern_jtlps1_24.points.8.red_cd}} cd, with {{sim.stern_jtlps1_24.hours_to_3V0}} hours ({{sim.stern_jtlps1_24.cold_or_aged_cell_hours}} aged). The 12 new ones use fewer parts, run longer and are sold in the USA too, for a little less light.

"Aged" is a cell at 85% of its capacity.

- **On the bow/stern board, red is meant to stay brighter than green.** In the model red is {{sim.bowstern_bow.points.0.red_over_green}} to {{sim.bowstern_bow.points.6.red_over_green}} times green over the first 6 hours, with the LED chips at 25 °C. Red dims more than green as it warms, so the lead shrinks to about 1.1 at 60 °C. How warm the LEDs get in the tube has not been worked out.
- **It gives up the 8-hour target for light.** It runs {{sim.bowstern_bow.hours_to_3V0}} hours on a new cell and {{sim.bowstern_bow.cold_or_aged_cell_hours}} on an aged one. The same LEDs on 10 and 62 Ω would run 10.8 hours (9.2 aged) with about 30% less light at the start. Until Dec 14, 2026 the board had other LEDs, with red only about 0.6 of green.
- **LEDs vary.** On a board with the dimmest reds sold under this part number and the brightest greens, green would still be brighter than red. Compare them on the first boards and change the two green resistors (R1, R8) if needed. The greens also run below their datasheet's 10 mA minimum from about the third hour, so they may match each other less well.
- **One weak LED takes more than its share.** LEDs in a bank share one resistor, so one that happens to need less voltage takes more current. In the bow/stern board's red banks of three, an LED 0.2 V low would take about 150 mA, inside its 200 mA rating.
- **The surface-mount LEDs spread their light wider** than the ovals, so for the same current they put about 40% as much straight out from the face, and more above and below.

## Visibility

COLREG Annex I asks for 0.9 cd for 1 nm and 4.3 cd for 2 nm. Unlike the 18650 cell design, this one has had no proper study of its light through the tube. The only figures are the render model's, for the bow/stern board in a tube wall that passes 50% and scatters it fully. They are a rough guide, and the real wall has not been measured.

| Render model, bowstern_smt | Full cell | Later | Stays above 4.3 cd (2 nm) for |
| --- | --- | --- | --- |
| Red, dead ahead | {{tube.red.start}} cd | {{tube.red.later}} | {{tube.red.two_nm}} |
| Green, dead ahead | {{tube.green.start}} cd | {{tube.green.later}} | {{tube.green.two_nm}} |
| White, dead astern | {{tube.white.start}} cd | {{tube.white.later}} | {{tube.white.two_nm}} |

The "Later" column is the full-cell figure scaled by the run-time model's dimming. Red and green are for 6 hours, because the cell runs out before 8.

- **Racing eights need 2 nm sidelights.** On these figures red keeps that for most of the cell's charge and green for about the first half, and both stay above the 1 nm level until the cell is empty. The 18650 cell design holds its brightness; this one cannot.
- **The green is the wrong shade for COLREG on all three boards.** The LEDs peak at about 520 to 530 nm, and the COLREG green is about 494 to 508 nm. The reds are inside their range.
- **The cell holder shades some of the green** toward the stern, from about 29° aft of the beam on the surface-mount boards and about 40° on the through-hole one. How much is not known.
- **The tube has no screens,** so each colour can be seen past the edge of its sector, as with the other design.

## Heat

Not simulated. The 4-hour mode on bow_smt puts about 3.7 W into the tube on a full cell, against about 1.9 W in its 8-hour mode. A rough estimate has the cell passing its 60 °C limit on nights warmer than about 30 °C (86 °F) in the 4-hour mode, so try that in a tube before relying on it in summer.

## Open items

From the design's review summary (designs/updatedSimple/review/REVIEWS.md), which has the details of each.

<!-- include: build/open_items.md -->

## Cost

A boat takes a bow light and a stern light. Only bowstern_smt can be a stern light, so every option uses it:

- **Option A:** the through-hole bow board, with a bow/stern board at the stern.
- **Option B:** the surface-mount bow board, with a bow/stern board at the stern.
- **Option C:** bow/stern boards at both ends. It is the cheapest of the three at every size: there is only one design to set up.

| JLCPCB quote, 10 boards assembled | bow | bow_smt | bowstern_smt |
| --- | --- | --- | --- |
| Total, before shipping and duty | {{quote.bow}} | {{quote.bow_smt}} | {{quote.bowstern_smt}} |
| Parts fitted per board | {{boards.bow.cost.parts_count_at_quote}} | {{boards.bow_smt.cost.parts_count_at_quote}} | {{boards.bowstern_smt.cost.parts_count_at_quote}} |

The three boards' quotes are from Dec 24, 2026, made from the present parts and placement files. The gerbers are newer: later that day the corners of the long and wide tracks were rounded on all three boards, which changes no connection and should not change the price. The bow/stern board's quote leaves the USB-B socket J1 to be soldered by hand. Having JLCPCB place it would add $2.58 a board before duty and tax (quote of Dec 16), as it would be the only through-hole part and bring hand soldering, manual assembly and a fixture. JLCPCB's placement preview cannot show which way round it would fit the white LEDs, so check that with JLCPCB before an order; the bow/stern board's quote includes JLCPCB's placement confirmation ($0.45 for the order). The earlier quotes, of Dec 14 and 16, were made before labels changed on the bow boards and before the USB-C socket J2 was moved 1.14 mm in the placement files of all three boards on Dec 19, because JLCPCB measures that part from another point than KiCad does. The new totals differ from them by less than 50 cents for 10 boards. The bow column is the build JLCPCB can fit, with straw-hat greens in place of the Cree ovals.

**One-sided lists (Dec 23, 2026).** The two surface-mount boards were also quoted with only the USB face assembled, which lets JLCPCB use its cheaper Economic assembly: $87.02 for 10 of the surface-mount bow board, against $156.99, and $77.59 for 10 of the bow/stern board ($78.17 when last quoted, on Dec 24), against $154.88. The LEDs of the battery face are then soldered in by hand: 12 green ones on the bow board, and on the bow/stern board the six that its end of the boat needs, green at the bow or white at the stern. The bow board's hand-fitted green LEDs must be the type its resistors were chosen for (UR-23). Economic assembly with a white mask is offered only with leaded solder finish.

### US parts list for bowstern_smt

The same bare bowstern_smt board can be built from parts sold in the USA, with no change to the copper. Every fitted part has a DigiKey part number in the parts list (bowstern_smt/fab/bom.csv, in its Alternate column where the US part is not the one JLCPCB fits), and all were in stock on Dec 15, 2026. They cost $17.26 a board for 10 boards, $7.74 of it the switch and holder and $0.98 the USB-B socket (prices of Dec 15, and Dec 16 for the USB-B socket and its diode). That leaves out the bare board, assembly, shipping, tax and the cell.

All the light's LEDs (red, green and white), the USB-C socket and the holder are the same parts as in the JLCPCB build. The lever switch is a sealed one (IP67), about $0.90 more than the unsealed switch counted for the JLCPCB builds. It bolts to the same holes and is wired to the same two pads, but its terminals must be shortened to clear the tube, and its solder joints need coating. The charger, jumper header, diodes and fuse are other makers' parts, checked against their datasheets but not yet built. Run time and light are the same as for the JLCPCB build.

### Landed cost per boat

Both lights, with their cells, switches and holders.

![Delivered cost per boat](build/chart.json)

<!-- include: build/cost_per_boat.md -->

Options A and B cost more than RowKraft's pair until about {{cross.A}} boats, option C until about {{cross.C}}. At 50 boats option C is {{us.C.50}} a boat and RowKraft {{us.RowKraft.50}}.

### Cost per board without setup fees

Bare board, parts and assembly only: no cell, switch, holder, shipping or duty.

<!-- include: build/cost_per_board.md -->

### Landed cost per order

<!-- include: build/cost_breakdown.md -->

### Assumptions

The rates for bare boards, shipping, brokerage, tariffs, sales tax and RowKraft's boards are the same as in the 18650 cell design's section. What differs:

| Item | Assumption |
| --- | --- |
| Parts and assembly | From each board's own JLCPCB quote for 10. Each board is a separate assembly order with its own setup, stencil and feeder charges |
| Fitted by hand | The lever switch and the cell holder, {{hand_fitted}} a board before sales tax, and on the bow/stern board the USB-B socket ($0.98), bought in the US. The labour is not counted, nor is the jumper cap |
| Cell | $11.99 each, $11.76 from 3. No price is known for larger quantities, so $11.76 is used there too. Shipping $9.00 + $0.035 a cell, no tariff |

## The light in its enclosure

The bow/stern board on a full cell. The through-hole and bow_smt boards were not rendered this way.

<!-- include: build/renders/enclosure.md -->

## On a racing eight at night

<!-- include: build/renders/eight.md -->

<!-- include: assembly.md -->

## Sources and basis

- designs/updatedSimple/README.md: the full design notes, with each choice and what it replaced.
- designs/updatedSimple/sim/runtime_model.py and results_runtime.json: run time and brightness.
- designs/updatedSimple/review/: the review summary, and three Antigravity reviews with the checks made on them.
- The fab/quote.md file in each board's folder: JLCPCB quotes and placement checks.
- report/cost_model.py: the landed-cost model.
