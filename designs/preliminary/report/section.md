<!--
The preliminary design's section of "Boat Light Design Report.pdf". It was the whole
"Boat Light Production Cost Report" until Dec 9, 2026. Edit this file, then run:
    python designs/preliminary/report/build_section.py     (this section, then the whole report)
or  python report/build.py --design preliminary            (the same)
The tables between "model:" and "end model" comments and the chart rows in chart_landed_cost.json
come from report/cost_model.py, which reads design.json and each board.json. The section build
runs it with --write; it lists any sentence whose figures no longer match.
Text between "if: NAME" and "endif" comments is left out when NAME (a design, an option or a
reference in report/report.json) is not selected.
"include:" comments pull in Markdown written by the build: the render sections come from
common/render (run with KiCad's Python; cached in build/renders/ until their inputs change).
Supported Markdown: see report/mdconv.py. # starts this design's major section; ## and ###
are its sections. Images on one line sit side by side; an image whose path ends in .json is
drawn as a chart from that file.
-->

# Appendix: Preliminary design (archived)

**Archived.** The preliminary design was made only to test AI tools. It is archived: no work has been done on it after Dec 14, 2026, and none is planned, so its figures, quotes and open review findings stay as they were on that date. It is kept as a record.

TPS61165 boost LED drivers on an 1800 mAh LiPo pouch cell with TP4056 USB-C charging. The combined board is laid out and its fab files were exported on Dec 8, 2026; the nav and stern boards are cost estimates. This section is the production cost report of Dec 8, 2026 for this design, with two rendering sections added.

Prices: JLCPCB parts and assembly fees from its online quote of Dec 8, 2026 for 10 combined boards; PCBWay prices from its review of the same board, submitted that day and read on Dec 10. Battery prices, with YDL's volume discounts, were checked on Dec 9, 2026; shipping and tariff figures were not rechecked. Both quotes were taken before five parts were added to the board later on Dec 8: R25, R26 and C23, and two more red LEDs (D32, D33) that let the red string run cooler (design review S2). The same change made R2 and R4 10 Ω, which leaves the parts price unchanged. The JLCPCB quote is still the base of every JLCPCB figure below; the added parts go on top of it at JLCPCB's catalogue prices with their machine placements: about $0.08 per combined or nav board and $0.03 per stern board. The quote itself has not been rerun.

![Front, starboard face](../combined/kicad/boatlight_starboard.png) ![Back, port face](../combined/kicad/boatlight_port.png)

**Left, front (starboard face):** three green LEDs and three white. **Right, back (port face):** eight red LEDs and three white. KiCad 3D renders of the combined board (Option A), Dec 9, 2026, in the quoted colors; some parts are simplified. Not shown: the charger chip U1, which has no 3D model, and the battery, which sits in the keep-out area on the starboard face.

## Summary

There are two ways to build the light set: **Option A**, one combined board that serves as either the nav or the stern light (two per boat), and **Option B**, split boards (a dedicated nav board and a dedicated stern board, one of each per boat). Option A costs less below about 14 boats, because it needs only one order and one set of setup fees: $82.72 vs $86.92 per boat at 10 boats. From about 14 boats up, Option B costs less: $62.89 vs $67.85 per boat at 20 boats, and $45.71 vs $56.31 at 50.

Shipping, tariffs and sales tax add about 60–80% to the factory price. US contract assembly would likely cost $150–400 or more per boat at these quantities. PCBWay's price for the same 10 boards was about 6% above JLCPCB's before shipping, tariffs and tax.

Tariffs are the largest uncertainty. This report uses 35% on the assembled boards, the rate JLCPCB collects when it ships duties paid; the legal rate for parts of marine navigation lights (HTS 8531.90.30.00) is 37.5%. If the rate were 25%, landed costs would fall by about $100–140 at 50 boats.

RowKraft sells a replacement nav or stern board for $35, battery included, shipped from within the US. With shipping and sales tax that comes to about $76–78 per boat. It is the cheapest choice below about 13 boats. From about 13 boats up, Option B beats RowKraft, and from about 14 it is the cheapest of the three: $13.43 per boat less than RowKraft at 20 boats and $35.15 less at 100. Option A beats RowKraft from about 13 boats too, but by under $2 per boat until about 14, which is within the uncertainty of these estimates. It is clearly cheaper from about 16 boats, by $4.76 per boat.

The lights are not equally bright. As built, this board's sidelights are about 4–6 times brighter in red and 3–5 times in green than RowKraft's estimated output, and hold that brightness for the whole charge; RowKraft's reach about 1 nm and dim as the battery runs down. Whether this board reaches 2 nm dead ahead depends on the enclosure wall (see "Runtime and visibility"). The cost of that brightness is runtime: 5.1 hours in nav mode on this board's 1800 mAh cell, against RowKraft's 8 hours on 1000 mAh. Set to 1 nm, this board runs about 21 hours on its cell, or about 12 on RowKraft's. The stern light gives about 9 cd per face for 9.2 hours, about twice RowKraft's brightness on a full charge. RowKraft's 8 hours at 1 nm probably also depends on a green outside the COLREG colour limit. "Brightness compared with the RowKraft beacon" has the details; the RowKraft figures are estimates, not measurements.

**Heat.** On a 43 °C (110 °F) night, the hottest considered, the battery reaches about 53 °C in nav mode, under the 60 °C limit usual for this kind of battery (calculated; YDL gives no limit). Charge with the enclosure open, at 10–35 °C (50–95 °F). See "Heat in the tube".

## Design options

- **Option A, combined board:** one board design does both jobs. The SW2 button switches it between nav and stern mode, and each boat uses two of them. This is the board as designed today.
- **Option B, split boards:** a dedicated nav board and a dedicated stern board, one of each per boat. Each is the combined board with the unused circuits taken out.

The combined board has 90 parts, the nav board 68 and the stern board 54. "Board differences" lists exactly what each board leaves out.

## Cost per board without setup fees

Not counting setup fees, a combined board costs about $13.50. In Option B, a nav board costs about $10 and a stern board about $7, so a boat's pair costs about $17 against about $27 for two combined boards.

<!-- model: per_board -->
| Boards per order | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| 5 | $14.17 | $10.40 | $7.81 |
| 10 | $13.57 | $9.80 | $7.21 |
| 20 | $13.37 | $9.60 | $7.01 |
| 50 | $13.17 | $9.40 | $6.81 |
| 100 | $13.07 | $9.30 | $6.71 |
<!-- end model -->

These figures cover the bare PCB, parts at the prices in JLCPCB's quote (including the spares it buys) plus the parts added after it (R25, R26, C23, D32, D33) at catalogue prices, and JLCPCB's per-board assembly charges (machine placement, hand-soldering the battery connector, packaging and the USB-C handling fee). They leave out setup, stencil, fixture and feeder-loading fees, the battery, shipping, tariffs and tax.

The biggest single costs are the three OSLON green LEDs ($3.51, nav only), the six LM301H white LEDs ($1.93, stern only), the SW1 on/off circuit (about $1.07, both) and the two USB-C sockets ($0.72, both).

**Battery, not included above.** Each board needs one YDL 113442 battery. Most of its cost is charged per board; only the base shipping charge is per order:

| Battery cost | Charged | 10–49 batteries | 50–99 | 100 or more |
| --- | --- | --- | --- | --- |
| Battery | per board | $4.13 | $3.85 | $3.30 |
| Tariff (40.9% of the battery price) | per board | $1.69 | $1.57 | $1.35 |
| Shipping | per board | $0.40 | $0.40 | $0.40 |
| Sales tax (8.25%) | per board | $0.51 | $0.48 | $0.42 |
| **Total per board** | | **$6.73** | **$6.31** | **$5.47** |
| Shipping base charge, with sales tax | per order | $16.24 | $16.24 | $16.24 |

These are YDL's volume prices. Smaller orders pay $5.50 each, or $4.68 from 4 batteries. With the base charge spread over the order, a battery costs $8.36 per board at 10 batteries, $7.54 at 20, $6.63 at 50 and $5.63 at 100, or about $11–17 per boat, since each boat has two boards in either option. The landed-cost figures later in this report include it.

## Order size needed to reach a price target

The target here is $35 per board, RowKraft's price for a replacement board (the complete light, board in its enclosure, is $55). Our boards are drop-in replacements that reuse RowKraft's enclosure. At factory prices with one battery per board, every board gets under $35 on a small order of 6–9 boards. These are factory prices before shipping, tariffs and tax. Each order also pays fixed fees, whatever its size:

| Fixed cost per order | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| Assembly setup | $51.50 | $51.50 | $51.50 |
| Stencils, both sides | $16.54 | $16.54 | $16.54 |
| Assembly fixture | $16.54 | $16.54 | $16.54 |
| Feeder-loading fees ($1.55 per part number) | $48.05 | $43.40 | $40.30 |
| **Total** | **$132.63** | **$127.98** | **$124.88** |

Option A pays these fees once per production run; Option B pays them twice, once for each board design ($252.86 in all). JLCPCB's Standard assembly loads every part number, Basic or Extended, on a feeder and charges $1.55 for each: 31 on the combined board, 28 on the nav board and 26 on the stern board. J2, the hand-soldered battery connector, needs no feeder. These fees come from JLCPCB's online quote of Dec 8, 2026.

JLCPCB makes bare boards in batches of 5, 10, 15 and so on, but can assemble fewer than it makes. The counts below allow for paying for the whole batch.

| Under $35 per board | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| Factory price, with battery | 9 boards at $33.10 each, $297.90 total (batch of 10) | 7 boards at $33.19 each, $232.35 total (batch of 10) | 6 boards at $33.37 each, $200.24 total (batch of 10) |
| Delivered, with shipping, tariffs and tax | about 36 boards (18 boats) | 19 boards | 14 boards |

Once shipping, tariffs and tax are added, the stern board gets under $35 at 14 boards and the nav board at 19 with both ordered together in equal numbers. The combined board needs about 36 boards (18 boats). For comparison, a RowKraft light comes to about $38–39 delivered once its shipping and sales tax are added.

## Landed cost per order

For 10 boats, Option A costs $827 delivered and Option B $869. At 50 boats it is $2,815 against $2,285. Each boat gets one nav and one stern light, each with a battery. Either option ships from JLCPCB in one combined DHL shipment.

<!-- model: breakdown -->
**Option A (combined board): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $310 | $59 | $40 | $120 | $32 | **$560** |
| 10 | 20 | $483 | $73 | $40 | $183 | $49 | **$827** |
| 15 | 30 | $654 | $87 | $40 | $245 | $65 | **$1,092** |
| 20 | 40 | $826 | $101 | $40 | $308 | $82 | **$1,357** |
| 25 | 50 | $984 | $115 | $40 | $365 | $97 | **$1,601** |
| 30 | 60 | $1,152 | $129 | $40 | $426 | $113 | **$1,860** |
| 50 | 100 | $1,770 | $185 | $40 | $648 | $172 | **$2,815** |
| 100 | 200 | $3,387 | $325 | $40 | $1,234 | $329 | **$5,314** |

**Option B (split boards): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $385 | $59 | $40 | $155 | $38 | **$678** |
| 10 | 20 | $506 | $73 | $40 | $200 | $51 | **$869** |
| 15 | 30 | $628 | $87 | $40 | $245 | $63 | **$1,063** |
| 20 | 40 | $750 | $101 | $40 | $291 | $76 | **$1,258** |
| 25 | 50 | $857 | $115 | $40 | $330 | $87 | **$1,429** |
| 30 | 60 | $976 | $129 | $40 | $373 | $99 | **$1,617** |
| 50 | 100 | $1,394 | $185 | $40 | $525 | $141 | **$2,285** |
| 100 | 200 | $2,514 | $325 | $40 | $937 | $257 | **$4,073** |

**Both options, delivered**

| Boats | A: per board | A: order total | B: nav board | B: stern board | B: order total | Lower-cost option |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | $56.04 | $560 | $70.50 | $65.04 | $678 | A, by $118 |
| 10 | $41.36 | $827 | $45.88 | $41.04 | $869 | A, by $42 |
| 15 | $36.40 | $1,092 | $37.75 | $33.15 | $1,063 | B, by $29 |
| 20 | $33.93 | $1,357 | $33.68 | $29.20 | $1,258 | B, by $99 |
| 25 | $32.01 | $1,601 | $30.78 | $26.37 | $1,429 | B, by $172 |
| 30 | $31.01 | $1,860 | $29.12 | $24.77 | $1,617 | B, by $243 |
| 50 | $28.15 | $2,815 | $24.98 | $20.73 | $2,285 | B, by $530 |
| 100 | $26.57 | $5,314 | $22.45 | $18.28 | $4,073 | B, by $1,241 |
<!-- end model -->

Option A orders two combined boards per boat in one order. Option B orders one nav and one stern board per boat, as two orders that ship together.

## Landed cost per boat

![Delivered cost per boat](chart_landed_cost.json)

RowKraft's line is almost flat at $76–78 per boat, because it has no setup fees to spread. Both JLCPCB options start far above it and fall as setup and shipping costs are shared across more boats.

- **Below about 14 boats,** Option A is cheaper than Option B, because Option B pays setup and stencil fees for two board designs. RowKraft beats both below about 13 boats.
- **From about 14 boats,** Option B is the cheapest of the three, and the gap widens to $35.15 per boat under RowKraft and $12.41 under Option A at 100 boats.
- **From about 13 boats,** Option A also beats RowKraft, but only by $2.23 per boat at 14. That is within the uncertainty of these estimates: a 10-point tariff change alone moves Option A by about $3.40 per boat at these sizes. Option A clearly beats RowKraft from about 16 boats: by $8.46 per boat at 20, $19.69 at 50 and $22.74 at 100.

Option A keeps one design to stock, test and repair; Option B means two designs, but each board is simpler and has no mode to set.

<!-- if: RowKraft -->
## Compared with RowKraft at $35 per board

RowKraft sells a replacement nav or stern board for $35 each, battery included, so a boat's pair costs $70. It ships from within the US, so there are no tariffs, but shipping and sales tax are extra.

<!-- model: per_boat -->
| Boats | A: Combined | B: Split | RowKraft |
| --- | --- | --- | --- |
| 5 | $112.07 | $135.55 | **$77.94** |
| 10 | $82.72 | $86.92 | **$76.86** |
| 15 | $72.81 | **$70.90** | $76.50 |
| 20 | $67.85 | **$62.89** | $76.32 |
| 25 | $64.03 | **$57.15** | $76.21 |
| 30 | $62.01 | **$53.89** | $76.14 |
| 50 | $56.31 | **$45.71** | $75.99 |
| 100 | $53.14 | **$40.73** | $75.88 |
<!-- end model -->

All figures are delivered cost per boat, with batteries, shipping and sales tax, plus tariffs for the JLCPCB options. RowKraft's figures assume $10 for domestic shipping per order and 8.25% Austin sales tax on the lights and the shipping. The lowest in each row is in bold.

- **Below about 13 boats,** RowKraft is cheapest: at 10 boats it is $5.86 per boat less than Option A and $10.06 less than Option B.
- **From about 13 boats up,** Option B is cheaper, saving $5.60 per boat at 15, $13.43 at 20, $30.28 at 50 and $35.15 at 100.
- **From about 13 boats up,** Option A also beats RowKraft, by $8.46 per boat at 20 and $22.74 at 100.

The two are not equally bright: see "Brightness compared with the RowKraft beacon".
<!-- endif -->

## PCBWay and US-based assembly compared

US prototype assemblers are unlikely to beat JLCPCB's delivered price at these quantities. Their setup fees alone are close to or above JLCPCB's whole 10-boat order. The US figures below are general 2026 industry ranges, not quotes for this board.

| For 10 boats | A: Combined board via JLCPCB | B: Split boards via JLCPCB | Typical US prototype assembly |
| --- | --- | --- | --- |
| Setup, stencil and fixture per order | ~$85 (one design) | ~$85 per design, two designs | $600–1,750 per job |
| Feeder-loading fees | $48 | $84 | Usually included in setup |
| Assembly per board | ~$1.03 | ~$0.86 | $50–250 |
| Bare board | ~$0.80 | ~$1 | Often $18–40 for small 2-layer batches |
| Tariffs | 35% on the boards | 35% on the boards | Built into imported part prices |
| **Per boat, with batteries** | **~$83** | **~$87** | **likely $150–400+** |
| **Total for 10 boats** | **~$827** | **~$869** | **likely $1,500–4,000+** |

Buying in the US doesn't avoid tariffs: the LEDs, charger, LED drivers, USB-C sockets and battery are all made in Asia. [MacroFab](https://www.macrofab.com/platform) in Houston is the one US option worth quoting. It takes small runs with no minimums and has shared setup across customers' orders. Being in Texas, its shipping to Austin is cheap ground freight.

### PCBWay

Both Chinese assemblers quoted the same 10 combined boards on Dec 8, 2026: white solder mask, lead-free HASL, turnkey assembly on both sides.

| 10 combined boards, one order | JLCPCB | PCBWay |
| --- | --- | --- |
| Bare boards | $13.00 | $33.49 |
| Assembly fees (setup, stencil, fixture, feeder loading, labor) | $144.28 | $88.00 |
| Parts | $114.79 | $165.83 |
| **Total before shipping, tariffs and tax** | **$272.07** | **$287.32** |
| Shipping to Austin | $25.08 by UPS, duties paid (estimate for the bare boards) | $28.95 by DHL, duties extra; shown as waived for a first order on Dec 8 |
| Build time | PCB 3 days, assembly 4–5 days | PCB 3–4 days; assembly time not given |

PCBWay came out about $15 (6%) dearer before shipping, tariffs and tax. Its assembly labor was about $56 less than JLCPCB's assembly fees, but its bare boards cost about 2.5 times as much and its parts about $51 more. JLCPCB stocks every part on this board; PCBWay buys parts from distributors for each order, which tends to cost more for small quantities. PCBWay's online form had first shown assembly at $29.00 with a promotion, or $142.00 at list price; $88.00 is what it set after its review. The order was cancelled unpaid on Dec 10, 2026, because its files were from before the board fixes made later on Dec 8, so a new order would need a new quote. Both quotes are recorded in fab/jlcpcb/quote.md and fab/pcbway/quote.md.

## Assumptions and caveats

All figures are estimates for ordering from JLCPCB to Austin, Texas. JLCPCB's parts prices and assembly fees come from its online quote of Dec 8, 2026 (recorded in designs/preliminary/combined/fab/jlcpcb/quote.md).

| Item | Assumption |
| --- | --- |
| Parts | Prices from JLCPCB's online quote of 2026-12-08 for 10 combined boards, $114.79 including the spares JLCPCB buys: $11.48 per combined board. The split boards use the same quote lines: $7.86 per nav board, $5.36 per stern board. R25 and R26 (47 kΩ, $0.004 each) and C23 (100 nF, $0.014) were added after the quote on every board, and D32 and D33 (red LEDs, $0.02 each) on the combined and nav boards; they are priced from JLCPCB's catalogue: $11.54, $7.92 and $5.38. Volume price breaks would lower larger orders |
| Assembly | Per order and board design: $51.50 setup, $16.54 stencils, $16.54 assembly fixture, and $1.55 feeder loading for each part number (31 combined, 28 nav, 26 stern; Standard assembly charges it on Basic and Extended parts alike). Per board: about $0.0021 per machine-placed joint, plus about $0.51 for hand-soldering the battery connector, manual assembly, packaging and the USB-C handling fee. From JLCPCB's online quote of 2026-12-08 |
| Bare boards | $8 for 5, $10 for 10, $16 for 20, $30 for 50, $50 for 100; other sizes rounded up to a batch of 5 and estimated between those; 200 boards estimated at $0.40 each |
| Battery | YDL 113442 1800 mAh LiPo with JST-PH plug, $5.50 each with YDL's volume discounts: $4.68 from 4, $4.13 from 10, $3.85 from 50 and $3.30 from 100, counting every battery in the order. From YDL's Dongguan warehouse in China; shipping $15 + $0.40 per battery |
| Tariffs | 35% on the assembled boards, the rate JLCPCB collects when it ships duties paid (its rate for PCB and SMT orders since 2026-03-17, not refunded or topped up); the legal rate for parts of marine navigation lights (HTS 8531.90.30.00) is 37.5%: free, plus 25% Section 301 List 3 and 12.5% forced-labour duty, checked 2026-12-12; 40.9% on the batteries (lithium-ion cells from China, HTS 8507.60: 3.4%, plus 25% Section 301 since 2026-01-01 and 12.5% forced-labour duty); 90% on stencils (JLCPCB's prepaid US rate, updated 2026-03-17) |
| JLCPCB shipping | One combined DHL DDP shipment, $30 + $1 per board |
| Brokerage | $40 per shipment for DHL DDP customs clearance |
| Option B, cost per nav and stern board | Shipping, brokerage and the sales tax on shipping are shared between the two designs in proportion to their factory prices |
| Sales tax | 8.25% (Austin, Texas) on goods plus shipping |
| RowKraft | $35 per replacement board, battery included, shipped within the US (no tariffs); $10 shipping per order |

- **Tariff rate:** rates on goods from China have changed several times since 2025 and may change again. Each 10-point change in the board rate moves the landed cost by about $100–140 at 50 boats.
- **Battery price:** YDL's listed volume prices on 2026-12-09, not a checkout quote.
- **Not included:** the enclosure, attaching the batteries, and any rework.
- **Firm totals:** the Dec 8 quote was for 10 combined boards with assembly on both sides. For other quantities or the split boards, get a JLCPCB quote with delivered-duty-paid (DDP) shipping and a YDL checkout quote for the batteries.

<!-- if: split -->
## Board differences

| Board | Per boat | Parts | Part numbers on feeders | Joints (SMD + through-hole) |
| --- | --- | --- | --- | --- |
| A: Combined | 2 | 90 | 31 | 246 + 10 |
| B: Nav (red, green) | 1 | 68 | 28 | 175 + 10 |
| B: Stern (white) | 1 | 54 | 26 | 152 + 10 |

All three boards need parts on both sides. Option B's boards differ from the combined board as follows:

- **Not on either split board:** the mode switch (SW2, U5, U6, R8, R9, C12, C13, C16, C17). Each LED driver's enable pin connects straight to the switched supply, so the light comes on with the power button.
- **Not on the nav board:** the white channel (U4, L3, D17, C9–C11, R3) and the six LM301H white LEDs (D18–D23).
- **Not on the stern board:** the green and red channels (U2, U3 and their parts), the three OSLON green LEDs (D1, D3, D5) and the eight red 2835 LEDs (D7, D9, D11, D25–D27, D32, D33).
- **On every board in both options:** the TP4056 charger with its D13 (charging) and D14 (charged) LEDs, two USB-C sockets with their input diodes and surge protector, the battery connector, reverse-battery protection with its jump-start resistor (R25), the 2.93 V battery cutoff (U9) and the SW1 on/off circuit with its soft-start parts R26 and C23 (about $1.07 per board).
<!-- endif -->

## Runtime and visibility

This section covers the current design, which applies equally to both options. Option B's nav and stern boards use the same LED strings and currents as the combined board in the matching mode.

### Requirements

COLREG Annex I sets a minimum intensity for each visibility range. The board stands on the fore-aft line inside a white translucent cylinder, faces to port and starboard, so the weakest direction for the sidelights is dead ahead (and dead astern for the sternlight). Figures below come from a ray-trace model of the board in the cylinder (common/optics/sidelight_cylinder_model.py), using each LED's dimmest brightness grade for red and the datasheet flux curve for green, with the LED edge of the board facing forward.

| Visibility range | Minimum intensity |
| --- | --- |
| 1 nm | 0.9 cd |
| 2 nm | 4.3 cd |

| Boat length | Sidelights | Sternlight |
| --- | --- | --- |
| Under 12 m (singles, doubles, fours) | 1 nm | 2 nm |
| 12–20 m (eights, about 17 m) | 2 nm | 2 nm |

The current design is built for 2 nm sidelights, so it covers every boat length. The sternlight must give 2 nm at any length.

### Current design (2 nm)

| | Red, port | Green, starboard | White, stern (each face) |
| --- | --- | --- | --- |
| LEDs | 8× S2-2835 at 40 mA | 3× LV CRBP.01 at 62.6 mA | 3× LM301H at 39.2 mA |
| Dead ahead (astern for white), 65% fully diffusing wall | 5.7 cd | 6.6 cd | 10.9 cd, both faces (typical grade) |
| Dead ahead, 50% fully diffusing wall | 4.9 cd | 5.6 cd | 10.0 cd |
| Dead ahead, 75% wall that scatters mostly forward | 3.1 cd | 4.0 cd | 9.5 cd |
| Abeam, range of walls | 5.0–10.8 cd | 6.7–14.6 cd | 12–14 cd |

The sidelights meet 1 nm dead ahead with any wall modelled. 2 nm dead ahead needs a fully diffusing wall that passes about 42% or more (red) or 35% or more (green). The real tube has not been measured; 1 lux at 1 m from a lux meter is 1 cd. The sternlight meets 2 nm dead astern with every wall modelled. These are for cold LEDs: when warm, red gives about 80% of its figure at 25 °C outside and 70% at 43 °C (see "Heat in the tube").

The light does not stop at the edge of its sector. The tube has no screens, so about 3 cd of red and of green show 30° onto the wrong side of the bow (65% fully diffusing wall, cold LEDs, calculated), and the stern light shows all round. COLREG asks for a cut-off 1–3° across the bow. Screens outside the tube were studied for the d18650 design and would apply here too.

| Mode | LED power | Battery draw | Runtime on 1800 mAh |
| --- | --- | --- | --- |
| Nav (red and green) | 1.10 W | about 333 mA | **5.1 h** (4.3–5.7) |
| Stern (white) | 0.63 W | about 186 mA | **9.2 h** (8.7–9.7) |

With a larger cell:

| Cell | Nav | Stern |
| --- | --- | --- |
| 1800 mAh (current) | 5.1 h | 9.2 h |
| 2500 mAh | 7.0 h | 12.7 h |
| 3000 mAh | 8.5 h | 15.3 h |
| 3600 mAh | 10.2 h | 18.3 h |

### Sidelights reduced to 1 nm

For boats under 12 m, the sidelights only need 1 nm. Lowering the LED currents to that level needs two resistor changes and no other parts:

| | Red, port | Green, starboard |
| --- | --- | --- |
| Sense resistor | 27 Ω, replacing R2 and R4 | 15 Ω, replacing R1 and R7 |
| LED current | 7.4 mA (was 40) | 13.3 mA (was 62.6) |
| At the arc edge, after enclosure loss | 0.96 cd (dimmest grade) | 1.0 cd (dimmest grade) |
| LED power | 0.11 W (was 0.62) | 0.10 W (was 0.48) |

These 1 nm figures still use the earlier basis (30% enclosure loss, 56° off axis) and need rechecking in the real tube. Green at 13.3 mA is also below the LED's 30 mA minimum; use PWM dimming instead (see the design review, S8).

| Mode | LED power | Battery draw | Runtime on 1800 mAh |
| --- | --- | --- | --- |
| Nav at 1 nm | 0.21 W | about 80 mA | **about 21 h** (19–23) |
| Stern (must stay 2 nm) | 0.63 W | about 186 mA | 9.2 h |

A board built this way would not be legal as a sidelight on an eight. Supporting both ratings on one board would need a brightness setting, for example a PWM signal on the drivers' CTRL pin from a small timer or microcontroller.

### What happens as the battery runs down

The drivers hold the LED current constant, so the lights keep full brightness until the battery is nearly empty. When it falls to about 2.93 V, the U9 supervisor switches the light off. There is no low-battery warning before that. Charge before every outing and treat the runtimes above as hard limits.

### Basis of these figures

- **Battery:** 95% of the rated 1800 mAh at 3.7 V is usable.
- **Driver efficiency:** at full brightness, the driver simulation's results at 3.7 V (90–95%), plus about 1.5 mA per driver chip. The ranges in brackets cover the LEDs' forward-voltage spread. The simulation leaves out switching losses, so real efficiency may be a few points lower. At 1 nm, not simulated: 75% (65–80%) plus about 1.5 mA per driver chip.
- **Brightness:** red and green from the datasheet brightness grades scaled to these currents (about ±15%). White is the typical grade only, about 24 lm per LED at 39.2 mA, so it is less certain.
- **Direction:** dead ahead for the sidelights and dead astern for the sternlight, from a ray-trace model of the board in a 57 mm white cylinder, run before the RowKraft tube was measured at 56.3 mm on 2026-12-12; in the d18650 model that change moves the candela by 2% or less (about ±10% for a given wall; the wall itself is the larger unknown). The 1 nm option and the RowKraft brightness comparison still use the earlier basis of 56° off axis with 30% enclosure loss.
- **Low-current colour shift:** at 1 nm currents the red may move 1–2 nm toward orange and the green 2–3 nm toward yellow-green. Check both against the COLREG colour limits (red at least 616 nm, green at most about 508 nm) before switching.
- **Accuracy:** runtimes are about ±10% at 2 nm and ±15% at 1 nm.

## Heat in the tube

Calculated from the board's real copper in the closed tube, in still air; nothing has been measured yet. A 3 m/s wind takes about 2 °C off.

| Mode | Outside | LED chips | Battery |
| --- | --- | --- | --- |
| Nav | 25 °C (77 °F) | red 50 °C | 36 °C (34–39) |
| Nav | 43 °C (110 °F) | red 66 °C | 53 °C (51–56) |
| Stern | 25 °C (77 °F) | white 36 °C | 29 °C (29–31) |
| Stern | 43 °C (110 °F) | white 53 °C | 47 °C (46–48) |
| Charging, board out of the tube | 25 °C (77 °F) | – | 30 °C (28–31) |
| Charging, board out of the tube | 35 °C (95 °F) | – | 39 °C (38–41) |

- **Battery limits.** YDL's page gives no temperature limits and its datasheet link is empty. Pouches like this are usually limited to 60 °C in use and 45 °C while charging. Nav stays at least 4 °C under that on a 43 °C (110 °F) night. Ask YDL for the real limits.
- **Charging needs the enclosure open,** because the USB-C sockets are inside the tube. Charge at 10–35 °C (50–95 °F): the board does not check the battery's temperature.
- **Red dims with heat.** With a 65% diffusing wall, red dead ahead falls from 5.7 cd cold to about 4.6 cd at 25 °C outside and 4.0 cd at 43 °C, against the 4.3 cd that 2 nm needs. With the other walls in the table above it is under 4.3 cd even at 25 °C. 1 nm is safe in every case.
- **Red LED rating.** Above about 41 °C (106 °F) outside, the air in the tube is too warm for the red LEDs' full 40 mA rating, which shortens their life.

<!-- if: RowKraft -->
## Brightness compared with the RowKraft beacon

This board is a drop-in replacement for the RowKraft KraftLight Beacon's board, in RowKraft's own cylindrical white enclosure; the one deliberate change is a sealed manual switch in place of RowKraft's lid-pressed lever switch. Both lights are compared on the same simple basis, 56° off the LED axis with 30% lost in the enclosure, rather than the dead-ahead model in "Runtime and visibility". Board figures use the dimmest LED grade; RowKraft figures are estimates for its 1000 mAh cell with typical straw-hat LEDs, with resistors chosen to last 8 hours.

| Light | RowKraft over its run | This board, 1 nm setting | This board as built (2 nm) |
| --- | --- | --- | --- |
| Red, port | 1.24 → 1.0 cd, below 0.9 after 7.7 h | 0.96 cd, constant | 5.2 cd, constant |
| Green, starboard | 1.5 → 1.1 cd, below 0.9 after 7.7 h | 1.0 cd, constant | 4.7 cd, constant |
| White, stern (per face) | 4.1 → 2.3 cd, then 0.9 at the end | — | about 9 cd, constant |
| Nav runtime on 1000 mAh (RowKraft's cell) | about 8.8 h to 3.0 V | about 11.7 h | about 2.8 h |
| Nav runtime on 1800 mAh | about 16 h | about 21 h | 5.1 h |

1 nm needs 0.9 cd at the arc edge and 2 nm needs 4.3 cd.

- **As built, this board is about 4–6 times brighter in red and 3–5 times in green.** It holds 2 nm all run, and RowKraft never reaches 2 nm. That brightness costs runtime: 2.8 hours on RowKraft's 1000 mAh cell, against about 8.8.
- **At the 1 nm setting, RowKraft is about 1.3–1.5 times brighter on a full charge.** The two are about equal by 7 hours. RowKraft drops below 1 nm after about 7.7 hours, in both colours, while this board stays put. This board also runs about a third longer on the same cell.
- **With low-grade LEDs RowKraft's red never reaches 1 nm** at the arc edge, and its green holds it for only about 1.4 hours.
- **Stern light:** this board gives about twice RowKraft's start-of-charge brightness and four times its brightness late in the run. It holds 2 nm for its full 9.2 hours. RowKraft's never quite reaches 2 nm (4.1 cd at the start) and holds 1 nm for about 8 hours.
- **RowKraft's green is probably not a legal colour.** Reaching 1 nm for most of the run needs a 525 nm green, which is outside the COLREG green limit of about 508 nm. A compliant 505 nm green on the same resistor never reaches 1 nm; with the resistors re-chosen for it, both colours hold 1 nm for only about 3.5 hours with typical LEDs.

### Details

**Why RowKraft dims and this board doesn't.** RowKraft's six LEDs of each colour run in parallel from the battery through one shared resistor, so their current falls with the battery voltage. This board's drivers hold the current constant until U9 cuts off at 2.93 V. To still meet 1 nm near the end of the run, a resistor-driven light has to start brighter than it needs, and on a 1000 mAh cell over 8 hours there is not enough charge to do both.

**Why this board runs longer at the same brightness.** On a 3.7 V battery, about half of the red bank's share of battery power is lost in its resistor, since the LEDs need only about 1.9 V. This board's boost drivers lose about 20%. Starting brighter than needed also costs RowKraft power.

**How long RowKraft stays at 1 nm, by LED quality and green wavelength:**

| Green used | Resistors | LEDs | Red | Green |
| --- | --- | --- | --- | --- |
| 525 nm | chosen for 525 nm | typical | 7.7 h | 7.7 h |
| 525 nm | chosen for 525 nm | low-grade | none | 1.4 h |
| 505 nm (COLREG) | same as 525 nm | typical | 7.7 h | none |
| 505 nm (COLREG) | re-chosen for 505 nm | typical | 3.5 h | 3.6 h |
| 505 nm (COLREG) | either | low-grade | none | none |

**RowKraft bow light hour by hour, typical LEDs, 525 nm green:**

| Time | Battery | Red current | Red | Green current | Green |
| --- | --- | --- | --- | --- | --- |
| Start | 4.18 V | 15.1 mA | 1.24 cd | 9.0 mA | 1.52 cd |
| 4.1 h | 3.76 V | 12.5 mA | 1.01 cd | 6.6 mA | 1.10 cd |
| 7.7 h | 3.55 V | 11.2 mA | 0.90 cd | 5.4 mA | 0.89 cd |
| 8.8 h | 3.00 V | 7.7 mA | 0.61 cd | 2.2 mA | 0.36 cd |

### Assumptions

**RowKraft, as published and seen:** 12 straw-hat LEDs, 6 per side, in the cylindrical enclosure this board drops into; at least 8 hours per charge; visible to 1 mile. RowKraft's parts photos show a 1000 mAh LiPo pouch (603450), one resistor per colour with no driver parts, and a lid-pressed lever switch (see `common/enclosure/rowkraft_nav_board_2026-12-09.md`).

**RowKraft, guessed:** 5 mm straw-hat LEDs, the six of each colour in parallel on one resistor straight off the battery. The resistor values are not readable in the photos. Here they are chosen so the light lasts 8 hours to 3.0 V and the red/green split keeps both colours above 1 nm for the longest:

| Light | Resistor (one per bank of 6) | Current per LED at 3.7 V |
| --- | --- | --- |
| Red | 25 Ω | 12.1 mA |
| Green, 525 nm | 27 Ω | 6.2 mA |
| White (each face) | 16 Ω | 10.0 mA |

**LED efficiency** of straw-hat LEDs at 10–20 mA, in lumens per watt. The figures above use the typical column:

| | Low | Typical | High |
| --- | --- | --- | --- |
| Red, 625 nm | 30 | 45 | 60 |
| Green, 525 nm | 45 | 65 | 90 |
| Green, 505 nm | 25 | 35 | 45 |
| White | 80 | 105 | 130 |

- **Beam:** axis brightness equals total light output divided by 2.2, taken from the OptoSupply OSW44L56A1A white straw hat. At 56° off axis the LEDs give half their axis brightness.
- **Battery:** a typical LiPo discharge curve, 4.18 V full to 3.0 V empty.
- **This board:** "Runtime and visibility" figures: dimmest brightness grade for red and green, typical grade for white, simulated driver efficiency (75% at the 1 nm setting) and 95% of the cell usable. The 1 nm setting is the two resistor changes given there.
- **Both lights:** brightness taken at 56° off axis, the edge of the sidelight arc; 30% lost in the enclosure; the COLREG minimums of 0.9 cd for 1 nm and 4.3 cd for 2 nm.
- **Model:** `common/enclosure/calc/rowkraft_drive.py` (`--check` reproduces this section's earlier 1200 mAh version).
- **Accuracy:** the RowKraft figures could be off by about a factor of 2 either way, because its LEDs, resistor values and green wavelength are guesses. To replace them with measurements, measure both lights with a lux meter, 1 m away at 56° off the LED face; lux at 1 m equals candela. Measure once on a full charge and again near the end of the run.
<!-- endif -->

## The light in its enclosure

<!-- include: build/renders/enclosure.md -->

For this design, the cylinder model in "Runtime and visibility" gives 4.9 cd red, 5.6 cd green and 10.0 cd white with the same 50% fully diffusing wall, dead ahead for the sidelights and dead astern for the stern light. The render model gives less, mostly because it keeps only one reflection inside the tube, and the white least of all, because the white LEDs sit near the middle of the board and reach the LED edge mainly by reflection. The images show where the light leaves the tube, not its exact intensity.

## On a racing eight at night

<!-- include: build/renders/eight.md -->

## Sources

- [JLCPCB: Policy adjustments due to US tariffs on China](https://jlcpcb.com/news/logistics-update-us-china-tariff)
- [JLCPCB: US tariff policy FAQ](https://jlcpcb.com/help/article/us-tariff-policy-faq)
- [EEVblog forum: JLC tariffs etc. to US](https://www.eevblog.com/forum/manufacture/jlc-tarriffs-etc-to-us/)
- [YDL 113442 1800 mAh battery](https://ydlbattery.com/products/ydlll-3-7v-1800mah-113442-rechargeable-lipo-battery)
- [LiPol Battery: LiPo safety precautions](https://www.lipolbattery.com/LiPo-Battery-Safety-Precautions.html), for the usual LiPo temperature limits
- [YDL shipping policy](https://ydlbattery.com/policies/shipping-policy)
- [YDL: Tariff impact for US customers](https://ydlbattery.com/pages/tariff-impact-on-your-order-for-us-customers)
- [Amtech: Low-volume PCB assembly in North America](https://buildamtech.com/low-volume-pcb-assembly-services-north-america/)
- [Octopart: The 2026 tariff reset](https://octopart.com/pulse/p/tariff-reset-pcb-workarounds)
- [MacroFab platform](https://www.macrofab.com/platform)
- [RowKraft: The KraftLight Beacon](https://rowkraft.com/the-kraftlight-beacon/)
- [OptoSupply OSW44L56A1A white straw-hat LED datasheet](https://dtsheet.com/model/2890349)
- [OptoSupply OSCR56A1A red straw-hat LED datasheet](https://elektronik.ropla.eu/pdf/stock/ops/oscr56a1a-op.pdf)
- designs/preliminary/References.md: links to the web sources and component datasheets.
