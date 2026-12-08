<!--
Source of "Boat Light Production Cost Report.pdf". Edit this file, then run:
    python report/build.py
Supported Markdown: # / ## / ### headings, paragraphs, "- " bullets, pipe tables,
**bold**, *italic*, [links](url), ![images](path). [TOC] lists the ## headings.
An image whose path ends in .json is drawn as a chart from that file
(see chart_landed_cost.json). Images on one line sit side by side.
-->

# Boat Light Production Cost Report

Dec 8, 2026 · Jim

Prices: JLCPCB parts data published Dec 7, 2026 at 18:20 UTC (12:20 pm in Austin), downloaded Dec 8, 2026 at 12:41 am Austin time. JLCPCB assembly fees from its online quote of Dec 8, 2026 for 10 combined boards. Battery, shipping and tariff figures were not rechecked.

**Contents**

[TOC]

## Summary

There are two ways to build the light set: **Option A**, one combined board that serves as either the nav or the stern light (two per boat), and **Option B**, split boards (a dedicated nav board and a dedicated stern board, one of each per boat). Option A costs less below about 9 boats, because it needs only one order and one set of setup fees. From about 9 boats up, Option B costs less: $92.78 vs $94.98 per boat at 10 boats, and $55.45 vs $70.67 at 50.

Shipping, tariffs and sales tax add about 55–80% to the factory price. US contract assembly would likely cost $150–400 or more per boat at these quantities.

Tariffs are the largest uncertainty. This report uses 37.5% on the assembled boards, the rate for parts of marine navigation lights (HTS 8531.90.30.00). If the rate were 27.5%, landed costs would fall by about $115–170 at 50 boats.

RowKraft sells a complete nav or stern light for $35, battery included, shipped from within the US. With shipping and sales tax that comes to about $76–78 per boat. It is the cheapest choice below about 16 boats. From about 16 boats up, Option B is cheapest: $6.72 per boat less than RowKraft at 20 boats and $25.24 less at 100. Option A beats RowKraft from about 28 boats, but by under $2 per boat until about 33, which is within the uncertainty of these estimates. It is clearly cheaper only from about 40 boats, by $3.54 per boat.

The lights are not equally bright. As built, this board's sidelights are about 3 times brighter in red and 2.5–4 times in green than RowKraft's estimated output, and hold the 2 nm range for the whole charge; RowKraft's reach about 1 nm and dim as the battery runs down. The cost of that brightness is runtime: 4.7 hours in nav mode on this board's 1800 mAh cell, against RowKraft's 8 hours on 1200 mAh. Set to 1 nm, this board runs about 21 hours on its cell, or about 14 on RowKraft's. The stern light gives about 9 cd per face for 7.9 hours, about twice RowKraft's brightness on a full charge. RowKraft's 8 hours at 1 nm probably also depends on a green outside the COLREG colour limit. Appendix D has the details; the RowKraft figures are estimates, not measurements.

## Design options

- **Option A, combined board:** one board design does both jobs. The SW2 button switches it between nav and stern mode, and each boat uses two of them. This is the board as designed today.
- **Option B, split boards:** a dedicated nav board and a dedicated stern board, one of each per boat. Each is the combined board with the unused circuits taken out.

The combined board has 85 parts, the nav board 63 and the stern board 51. Appendix A lists exactly what each board leaves out.

## Cost per board without setup fees

Not counting setup fees, a combined board costs about $16. In Option B, a nav board costs about $11 and a stern board about $8, so a boat's pair costs about $20 against about $32 for two combined boards.

| Boards per order | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| 5 | $16.78 | $11.93 | $8.81 |
| 10 | $16.18 | $11.33 | $8.21 |
| 20 | $15.98 | $11.13 | $8.01 |
| 50 | $15.78 | $10.93 | $7.81 |
| 100 | $15.68 | $10.83 | $7.71 |

These figures cover the bare PCB, parts at JLCPCB's single-unit prices, and JLCPCB's per-board assembly charges (machine placement, hand-soldering the battery connector, packaging and the USB-C handling fee). They leave out setup, stencil and fixture fees, Extended-part fees, the battery, shipping, tariffs and tax.

The biggest single costs are the three OSLON green LEDs ($4.83, nav only), the six LM301H white LEDs ($2.78, stern only), the two USB-C sockets ($0.92, both) and the SW1 on/off circuit ($1.15, both).

**Battery, not included above.** Each board needs one YDL 113442 battery. Most of its cost is charged per board; only the base shipping charge is per order:

| Battery cost | Charged | Amount |
| --- | --- | --- |
| Battery | per board | $5.50 |
| Tariff (35% of the battery price) | per board | $1.93 |
| Shipping | per board | $0.40 |
| Sales tax (8.25%) | per board | $0.64 |
| **Total per board** | | **$8.47** |
| Shipping base charge, with sales tax | per order | $16.24 |

Spread over the order, that is $10.09 per board at 10 batteries, $9.28 at 20, $8.80 at 50 and $8.63 at 100, or about $17–20 per boat, since each boat has two boards in either option. The landed-cost figures later in this report include it.

## Order size needed to reach a price target

The target here is $35 per board, RowKraft's price for a complete light. At factory prices with one battery per board, every board gets under $35 on a small order of 6–11 boards. These are factory prices before shipping, tariffs and tax. Each order also pays fixed fees, whatever its size:

| Fixed cost per order | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| Assembly setup | $51.50 | $51.50 | $51.50 |
| Stencils, both sides | $16.54 | $16.54 | $16.54 |
| Assembly fixture | $16.54 | $16.54 | $16.54 |
| Extended-part fees ($3.10 per part per board side) | $49.60 | $34.10 | $34.10 |
| **Total** | **$134.18** | **$118.68** | **$118.68** |

Option A pays these fees once per production run; Option B pays them twice, once for each board design ($237.36 in all). JLCPCB charges the Extended-part fee once for each side of the board an Extended part is placed on: the combined board has 16 such part-sides, and each split board 11. These fees come from JLCPCB's online quote of Dec 8, 2026.

JLCPCB makes bare boards in batches of 5, 10, 15 and so on, but can assemble fewer than it makes. The counts below allow for paying for the whole batch.

| Under $35 per board | A: Combined board | B: Nav board | B: Stern board |
| --- | --- | --- | --- |
| Factory price, with battery | 11 boards at $34.06 each, $374.66 total (batch of 15) | 7 boards at $34.21 each, $239.48 total (batch of 10) | 6 boards at $34.15 each, $204.93 total (batch of 10) |
| Delivered, with shipping, tariffs and tax | about 114 boards (57 boats) | 26 boards | 17 boards |

Once shipping, tariffs and tax are added, the stern board gets under $35 at 17 boards and the nav board at 26, with both ordered together in equal numbers. The combined board needs about 114 boards (57 boats). For comparison, a RowKraft light comes to about $38–39 delivered once its shipping and sales tax are added.

## Landed cost per order

For 10 boats, Option A costs $950 delivered and Option B $928. At 50 boats it is $3,534 against $2,773. Each boat gets one nav and one stern light, each with a battery. Either option ships from JLCPCB in one combined DHL shipment.

**Option A (combined board): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $351 | $59 | $40 | $139 | $35 | **$624** |
| 10 | 20 | $564 | $73 | $40 | $217 | $56 | **$950** |
| 15 | 30 | $775 | $87 | $40 | $295 | $76 | **$1,273** |
| 20 | 40 | $987 | $101 | $40 | $373 | $96 | **$1,597** |
| 25 | 50 | $1,198 | $115 | $40 | $451 | $116 | **$1,921** |
| 30 | 60 | $1,415 | $129 | $40 | $531 | $137 | **$2,252** |
| 50 | 100 | $2,252 | $185 | $40 | $840 | $217 | **$3,534** |
| 100 | 200 | $4,350 | $325 | $40 | $1,613 | $417 | **$6,745** |

**Option B (split boards): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $396 | $59 | $40 | $165 | $39 | **$699** |
| 10 | 20 | $543 | $73 | $40 | $218 | $54 | **$928** |
| 15 | 30 | $691 | $87 | $40 | $273 | $69 | **$1,160** |
| 20 | 40 | $840 | $101 | $40 | $327 | $84 | **$1,392** |
| 25 | 50 | $987 | $115 | $40 | $381 | $99 | **$1,622** |
| 30 | 60 | $1,135 | $129 | $40 | $435 | $114 | **$1,852** |
| 50 | 100 | $1,724 | $185 | $40 | $650 | $173 | **$2,773** |
| 100 | 200 | $3,191 | $325 | $40 | $1,186 | $322 | **$5,064** |

**Both options, delivered**

| Boats | A: per board | A: order total | B: nav board | B: stern board | B: order total | Lower-cost option |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | $62.43 | $624 | $72.62 | $67.12 | $699 | A, by $74 |
| 10 | $47.49 | $950 | $49.06 | $43.72 | $928 | B, by $22 |
| 15 | $42.45 | $1,273 | $41.28 | $36.05 | $1,160 | B, by $114 |
| 20 | $39.93 | $1,597 | $37.38 | $32.21 | $1,392 | B, by $205 |
| 25 | $38.41 | $1,921 | $35.01 | $29.88 | $1,622 | B, by $298 |
| 30 | $37.53 | $2,252 | $33.42 | $28.32 | $1,852 | B, by $400 |
| 50 | $35.34 | $3,534 | $30.24 | $25.22 | $2,773 | B, by $761 |
| 100 | $33.73 | $6,745 | $27.80 | $22.85 | $5,064 | B, by $1,681 |

Option A orders two combined boards per boat in one order. Option B orders one nav and one stern board per boat, as two orders that ship together.

## Landed cost per boat

![Delivered cost per boat](chart_landed_cost.json)

RowKraft's line is almost flat at $76–78 per boat, because it has no setup fees to spread. Both JLCPCB options start far above it and fall as setup and shipping costs are shared across more boats.

- **Below about 9 boats,** Option A is cheaper than Option B, because Option B pays setup and stencil fees for two board designs. RowKraft beats both here.
- **From about 16 boats,** Option B is the cheapest of the three, and the gap widens to $25.24 per boat under RowKraft and $16.81 under Option A at 100 boats.
- **From about 28 boats,** Option A also beats RowKraft, but only by $0.26 per boat at 28 and $1.07 at 30. That is within the uncertainty of these estimates: a 10-point tariff change alone moves Option A by about $3.40 per boat. Option A only clearly beats RowKraft from about 40 boats, by $3.54 per boat at 40, $5.32 at 50 and $8.43 at 100.

Option A keeps one design to stock, test and repair; Option B means two designs, but each board is simpler and has no mode to set.

## Compared with RowKraft at $35 per board

RowKraft sells a complete nav light or stern light for $35 each, battery included, so a boat's pair costs $70. It ships from within the US, so there are no tariffs, but shipping and sales tax are extra.

| Boats | A: Combined | B: Split | RowKraft |
| --- | --- | --- | --- |
| 5 | $124.86 | $139.74 | **$77.94** |
| 10 | $94.98 | $92.78 | **$76.86** |
| 15 | $84.89 | $77.33 | **$76.50** |
| 20 | $79.85 | **$69.60** | $76.32 |
| 25 | $76.82 | **$64.88** | $76.21 |
| 30 | $75.06 | **$61.74** | $76.14 |
| 50 | $70.67 | **$55.45** | $75.99 |
| 100 | $67.45 | **$50.64** | $75.88 |

All figures are delivered cost per boat, with batteries, shipping and sales tax, plus tariffs for the JLCPCB options. RowKraft's figures assume $10 for domestic shipping per order and 8.25% Austin sales tax on the lights and the shipping. The lowest in each row is in bold.

- **Below about 16 boats,** RowKraft is cheapest: at 10 boats it is $15.93 per boat less than Option B and $18.13 less than Option A.
- **From about 16 boats up,** Option B is cheaper, saving $6.72 per boat at 20, $11.32 at 25, $20.54 at 50 and $25.24 at 100.
- **From about 28 boats up,** Option A also beats RowKraft, by $1.07 per boat at 30 and $8.43 at 100.

The two are not equally bright: Appendix D compares the RowKraft beacon with this board.

## US-based assembly compared

US prototype assemblers are unlikely to beat JLCPCB's delivered price at these quantities. Their setup fees alone are close to or above JLCPCB's whole 10-boat order. The US figures below are general 2026 industry ranges, not quotes for this board.

| For 10 boats | A: Combined board via JLCPCB | B: Split boards via JLCPCB | Typical US prototype assembly |
| --- | --- | --- | --- |
| Setup, stencil and fixture per order | ~$85 (one design) | ~$85 per design, two designs | $600–1,750 per job |
| Extended-part fees | $50 | $68 | Usually included in setup |
| Assembly per board | ~$1.01 | ~$0.84 | $50–250 |
| Bare board | ~$0.80 | ~$1 | Often $18–40 for small 2-layer batches |
| Tariffs | 37.5% on the boards | 37.5% on the boards | Built into imported part prices |
| **Per boat, with batteries** | **~$95** | **~$93** | **likely $150–400+** |
| **Total for 10 boats** | **~$950** | **~$928** | **likely $1,500–4,000+** |

Buying in the US doesn't avoid tariffs: the LEDs, charger, LED drivers, USB-C sockets and battery are all made in Asia. [MacroFab](https://www.macrofab.com/platform) in Houston is the one US option worth quoting. It takes small runs with no minimums and has shared setup across customers' orders. Being in Texas, its shipping to Austin is cheap ground freight.

## Assumptions and caveats

All figures are estimates for ordering from JLCPCB to Austin, Texas. JLCPCB's assembly fees come from its online quote of Dec 8, 2026 (recorded in fab/jlcpcb/quote.md).

| Item | Assumption |
| --- | --- |
| Parts | JLCPCB single-unit prices from its parts database, data published 2026-12-07 18:20 UTC (12:20 pm Austin time); volume price breaks would lower larger orders. JLCPCB's Dec 8 quote priced the parts for 10 combined boards at $114.79, about 19% below this estimate |
| Assembly | Per order and board design: $51.50 setup, $16.54 stencils, $16.54 assembly fixture, and $3.10 for each Extended part on each board side it is placed on. Per board: about $0.0021 per machine-placed joint, plus about $0.51 for hand-soldering the battery connector, manual assembly, packaging and the USB-C handling fee. From JLCPCB's online quote of 2026-12-08 |
| Bare boards | $8 for 5, $10 for 10, $16 for 20, $30 for 50, $50 for 100; other sizes estimated between those; 200 boards estimated at $0.40 each |
| Battery | YDL 113442 1800 mAh LiPo with JST-PH plug, $5.50 each, from YDL's Dongguan warehouse in China; shipping $15 + $0.40 per battery |
| Tariffs | 37.5% on the assembled boards, classed as parts of marine navigation lights (HTS 8531.90.30.00); 35% on the batteries; 90% on stencils (JLCPCB's prepaid US rate, updated 2026-03-17) |
| JLCPCB shipping | One combined DHL DDP shipment, $30 + $1 per board |
| Brokerage | $40 per shipment for DHL DDP customs clearance |
| Sales tax | 8.25% (Austin, Texas) on goods plus shipping |
| RowKraft | $35 per complete light, battery included, shipped within the US (no tariffs); $10 shipping per order |

- **Tariff rate:** rates on goods from China have changed several times since 2025 and may change again. Each 10-point change in the board rate moves the landed cost by about $115–170 at 50 boats.
- **Battery price:** taken from one sale listing; a bulk discount would lower every total.
- **Not included:** the enclosure, attaching the batteries, and any rework.
- **Firm totals:** the Dec 8 quote was for 10 combined boards with assembly on both sides. For other quantities or the split boards, get a JLCPCB quote with delivered-duty-paid (DDP) shipping and a YDL checkout quote for the batteries.

## Sources

- [JLCPCB: Policy adjustments due to US tariffs on China](https://jlcpcb.com/news/logistics-update-us-china-tariff)
- [JLCPCB: US tariff policy FAQ](https://jlcpcb.com/help/article/us-tariff-policy-faq)
- [EEVblog forum: JLC tariffs etc. to US](https://www.eevblog.com/forum/manufacture/jlc-tarriffs-etc-to-us/)
- [YDL 113442 1800 mAh battery](https://ydlbattery.com/products/ydlll-3-7v-1800mah-113442-rechargeable-lipo-battery)
- [YDL shipping policy](https://ydlbattery.com/policies/shipping-policy)
- [YDL: Tariff impact for US customers](https://ydlbattery.com/pages/tariff-impact-on-your-order-for-us-customers)
- [Amtech: Low-volume PCB assembly in North America](https://buildamtech.com/low-volume-pcb-assembly-services-north-america/)
- [Octopart: The 2026 tariff reset](https://octopart.com/pulse/p/tariff-reset-pcb-workarounds)
- [MacroFab platform](https://www.macrofab.com/platform)
- [RowKraft: The KraftLight Beacon](https://rowkraft.com/the-kraftlight-beacon/)
- [OptoSupply OSW44L56A1A white straw-hat LED datasheet](https://dtsheet.com/model/2890349)
- [OptoSupply OSCR56A1A red straw-hat LED datasheet](https://elektronik.ropla.eu/pdf/stock/ops/oscr56a1a-op.pdf)

## Appendix A: Board differences

| Board | Per boat | Parts | Extended-part fees charged (part × side) | Joints (SMD + through-hole) |
| --- | --- | --- | --- | --- |
| A: Combined | 2 | 85 | 16 | 236 + 10 |
| B: Nav (red, green) | 1 | 63 | 11 | 165 + 10 |
| B: Stern (white) | 1 | 51 | 11 | 146 + 10 |

All three boards need parts on both sides. Option B's boards differ from the combined board as follows:

- **Not on either split board:** the mode switch (SW2, U5, U6, R8, R9, C12, C13, C16, C17). Each LED driver's enable pin connects straight to the switched supply, so the light comes on with the power button.
- **Not on the nav board:** the white channel (U4, L3, D17, C9–C11, R3) and the six LM301H white LEDs (D18–D23).
- **Not on the stern board:** the green and red channels (U2, U3 and their parts), the three OSLON green LEDs (D1, D3, D5) and the six red 2835 LEDs (D7, D9, D11, D25–D27).
- **On every board in both options:** the TP4056 charger with its D13 (charging) and D14 (charged) LEDs, two USB-C sockets with their input diodes and surge protector, the battery connector, reverse-battery protection, the 2.93 V battery cutoff (U9) and the SW1 on/off circuit ($1.15 per board).

## Appendix B: Runtime and visibility

This appendix covers the current design, which applies equally to both options. Option B's nav and stern boards use the same LED strings and currents as the combined board in the matching mode.

### Requirements

COLREG Annex I sets a minimum intensity for each visibility range, measured at the edge of the light's arc. This report applies those minimums after 30% is lost in the enclosure, using each LED's dimmest brightness grade.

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
| LEDs | 6× S2-2835 at 46.5 mA | 3× LV CRBP.01 at 62.6 mA | 3× LM301H at 39.2 mA |
| At the arc edge, after enclosure loss | 4.5 cd (dimmest grade) | 4.7 cd (dimmest grade) | about 9 cd (typical grade) |
| Range | 2.0 nm | 2.1 nm | about 2.7 nm |

| Mode | LED power | Battery draw | Runtime on 1800 mAh |
| --- | --- | --- | --- |
| Nav (red and green) | 1.08 W | about 366 mA | **4.7 h** (4.4–5.0) |
| Stern (white) | 0.64 W | about 217 mA | **7.9 h** (7.4–8.4) |

With a larger cell:

| Cell | Nav | Stern |
| --- | --- | --- |
| 1800 mAh (current) | 4.7 h | 7.9 h |
| 2500 mAh | 6.5 h | 10.9 h |
| 3000 mAh | 7.8 h | 13.1 h |
| 3600 mAh | 9.4 h | 15.7 h |

### Sidelights reduced to 1 nm

For boats under 12 m, the sidelights only need 1 nm. Lowering the LED currents to that level needs two resistor changes and no other parts:

| | Red, port | Green, starboard |
| --- | --- | --- |
| Sense resistor | 20 Ω, replacing R2 and R4 | 15 Ω, replacing R1 and R7 |
| LED current | 10 mA (was 46.5) | 13.3 mA (was 62.6) |
| At the arc edge, after enclosure loss | 0.97 cd (dimmest grade) | 1.0 cd (dimmest grade) |
| LED power | 0.11 W (was 0.55) | 0.10 W (was 0.53) |

| Mode | LED power | Battery draw | Runtime on 1800 mAh |
| --- | --- | --- | --- |
| Nav at 1 nm | 0.21 W | about 80 mA | **about 21 h** (19–23) |
| Stern (must stay 2 nm) | 0.64 W | about 217 mA | 7.9 h |

A board built this way would not be legal as a sidelight on an eight. Supporting both ratings on one board would need a brightness setting, for example a PWM signal on the drivers' CTRL pin from a small timer or microcontroller.

### What happens as the battery runs down

The drivers hold the LED current constant, so the lights keep full brightness until the battery is nearly empty. When it falls to about 2.93 V, the U9 supervisor switches the light off. There is no low-battery warning before that. Charge before every outing and treat the runtimes above as hard limits.

### Basis of these figures

- **Battery:** 95% of the rated 1800 mAh at 3.7 V is usable.
- **Driver efficiency:** 80% (75–85%) at full brightness; 75% (65–80%) at 1 nm, plus about 1.5 mA per driver chip.
- **Brightness:** red and green from the datasheet brightness grades scaled to these currents (about ±15%). White is the typical grade only, scaled from about 30 lm per LED at 46.5 mA, so it is less certain.
- **Arc edge:** 56° off axis for all three lights. A sternlight's arc edge is at 67.5°, where white is somewhat lower but still well above 4.3 cd.
- **Low-current colour shift:** at 1 nm currents the red may move 1–2 nm toward orange and the green 2–3 nm toward yellow-green. Check both against the COLREG colour limits (red at least 616 nm, green at most about 510 nm) before switching.
- **Accuracy:** runtimes are about ±10% at 2 nm and ±15% at 1 nm.

## Appendix C: Board renders

KiCad 3D renders of the combined board (Option A), white mask and black silkscreen as ordered.

![Port face](../kicad_project/boatlight_port.png) ![Starboard face](../kicad_project/boatlight_starboard.png)

**Left, port face:** six red LEDs and three white. **Right, starboard face:** three green LEDs and three white.

**Not shown in the renders.** These parts have no 3D model in the design, so only their pads appear. All of them are placed and assembled as normal.

- **All 15 LEDs:** the green OSLON LEDs (D1, D3, D5), the red 2835 LEDs (D7, D9, D11, D25–D27) and the white LM301H LEDs (D18–D23). The red LEDs' footprint points to a KiCad model that isn't installed.
- **The charger chip, U1 (TP4056).**
- **The battery,** which plugs into J2 and sits in the keep-out area marked on the starboard face.

## Appendix D: Brightness: Comparison to RowKraft Beacon

The RowKraft KraftLight Beacon uses the same cylindrical white enclosure. Board figures are from Appendix B (dimmest LED grade); RowKraft figures are estimates for 8 hours on 1200 mAh at 1 nm with typical straw-hat LEDs.

| Light | RowKraft over 8 h | This board, 1 nm setting | This board as built (2 nm) |
| --- | --- | --- | --- |
| Red, port | 1.7 → 1.3 cd, then 0.9 at the end | 0.97 cd, constant | 4.5 cd, constant |
| Green, starboard | 1.9 → 1.1 cd, then 0.55 at the end | 1.0 cd, constant | 4.7 cd, constant |
| White, stern (per face) | 4.9 → 2.9 cd, then 1.4 at the end | — | about 9 cd, constant |
| Nav runtime on 1200 mAh | about 8 h | about 14 h | about 3.1 h |
| Nav runtime on 1800 mAh | about 12 h | about 21 h | 4.7 h |

1 nm needs 0.9 cd at the arc edge and 2 nm needs 4.3 cd.

- **As built, this board is about 3 times brighter in red and 2.5–4 times in green.** It holds 2 nm all run, and RowKraft never reaches 2 nm. That brightness costs runtime: 3.1 hours on RowKraft's 1200 mAh cell, against about 8.
- **At the 1 nm setting, RowKraft is about 1.5–1.8 times brighter on a full charge.** The gap narrows to about 1.1–1.3 times by 7 hours. In the last few percent of charge, RowKraft's green falls below 1 nm while this board's stays put. This board also runs about 75% longer on the same cell.
- **Stern light:** this board gives about twice RowKraft's start-of-charge brightness and three times its brightness late in the run. It holds 2 nm for its full 7.9 hours. RowKraft's meets 2 nm for only about the first hour, then holds 1 nm for the rest.
- **RowKraft's green is probably not a legal colour.** Reaching 8 hours at 1 nm needs a 525 nm green, which is outside the COLREG green limit of about 510 nm. With a compliant 505 nm green, RowKraft's green stays at 1 nm for only about 3.4 hours with typical LEDs.

### Details

**Why RowKraft dims and this board doesn't.** Each RowKraft LED runs from the battery through a resistor, so its current falls with the battery voltage. This board's drivers hold the current constant until U9 cuts off at 2.93 V. To still meet 1 nm near the end of the run, a resistor-driven light has to start brighter than it needs.

**Why this board runs longer at the same brightness.** On a 3.7 V battery, about half of each red LED's share of battery power is lost in its resistor, since the LED needs only about 1.9 V. This board's boost drivers lose about 20%. Starting brighter than needed also costs RowKraft power.

**How long RowKraft stays at 1 nm, by LED quality and green wavelength:**

| Green used | LEDs | Red | Green |
| --- | --- | --- | --- |
| 525 nm | typical | 8.0 h | 7.7 h |
| 525 nm | low-grade | 5.5 h | 4.5 h |
| 505 nm (COLREG) | typical | 7.8 h | 3.4 h |
| 505 nm (COLREG) | low-grade | 1.7 h | none |

**RowKraft bow light hour by hour, typical LEDs, 525 nm green:**

| Time | Battery | Red current | Red | Green current | Green |
| --- | --- | --- | --- | --- | --- |
| Start | 4.18 V | 20.6 mA | 1.73 cd | 10.8 mA | 1.85 cd |
| 3.7 h | 3.76 V | 17.0 mA | 1.40 cd | 7.9 mA | 1.34 cd |
| 7.0 h | 3.58 V | 15.5 mA | 1.27 cd | 6.7 mA | 1.12 cd |
| 8.0 h | 3.09 V | 11.3 mA | 0.91 cd | 3.3 mA | 0.55 cd |

### Assumptions

**RowKraft, as published:** 12 LEDs, 6 per side, in the same cylindrical enclosure as this board; a 1200 mAh LiPo; at least 8 hours per charge; visible to 1 mile.

**RowKraft, guessed:** 4.8 mm straw-hat LEDs, each with its own series resistor straight off the battery. The resistors are chosen to last 8 hours to 3.0 V, and the red/green split keeps both colours above 1 nm for the longest:

| Light | Resistor | Current per LED at 3.7 V |
| --- | --- | --- |
| Red | 108 Ω | 16.5 mA |
| Green, 525 nm | 132 Ω | 7.5 mA |
| White | 78 Ω | 11.8 mA |

**LED efficiency** of straw-hat LEDs at 10–20 mA, in lumens per watt. The figures above use the typical column:

| | Low | Typical | High |
| --- | --- | --- | --- |
| Red, 625 nm | 30 | 45 | 60 |
| Green, 525 nm | 45 | 65 | 90 |
| Green, 505 nm | 25 | 35 | 45 |
| White | 80 | 105 | 130 |

- **Beam:** axis brightness equals total light output divided by 2.2, taken from the OptoSupply OSW44L56A1A white straw hat. At 56° off axis the LEDs give half their axis brightness.
- **Battery:** a typical LiPo discharge curve, 4.18 V full to 3.0 V empty.
- **This board:** Appendix B figures: dimmest brightness grade for red and green, typical grade for white, 80% driver efficiency and 95% of the cell usable. The 1 nm setting is Appendix B's two resistor changes.
- **Both lights:** brightness taken at 56° off axis, the edge of the sidelight arc; 30% lost in the enclosure; the COLREG minimums of 0.9 cd for 1 nm and 4.3 cd for 2 nm.
- **Accuracy:** the RowKraft figures could be off by about a factor of 2 either way, because its LEDs, resistors and green wavelength are guesses. To replace them with measurements, measure both lights with a lux meter, 1 m away at 56° off the LED face; lux at 1 m equals candela. Measure once on a full charge and again near the end of the run.
