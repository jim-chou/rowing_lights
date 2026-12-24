# RowKraft board: parts and where to buy them

<!-- "Parts Sourcing.pdf" is made from this file: after an edit run `python common/fab/sourcing_pdf.py` and commit both. -->

Written 2026-12-12 for 10 hand-assembled boards: **5 bow lights** (red and green) and **5 stern lights** (white). Prices, stock and tariff notes were read on 2026-12-12, the cell's on 2026-12-21; nothing was ordered or put in a cart. Every price is for delivery in Texas (8.25 % sales tax).

Each part row links to the page where it can be bought. Quantities are exactly what 10 boards need (no spares), rounded up only where a larger price break costs less.

**The cell is the YDL Battery YDL603450** (chosen by the user 2026-12-16, RX-20). The plans and totals were worked out again for it on 2026-12-21. **They leave out the cell's freight from China**, which YDL shows only at checkout: every $10 of it adds $10.83 with sales tax to a total, $1.08 a light.

## Summary

| Before the cell's freight | Total, 10 boards | Bow light, each | Stern light, each | Against the cheapest |
| --- | --- | --- | --- | --- |
| **Cheapest: Arrow + Mouser + YDL** | **$186.75** | **$17.99** | **$19.36** | |
| Appendix A: Mouser + YDL | $202.91 | $19.93 | $20.65 | +8.7 % |

- A bow light is the common parts plus D1-D12 (green and red), R1 47 ohm and R2 33 ohm. A stern light is the common parts plus twelve white LEDs, D1-D12 on both faces, with R1 and R2 both 8.25 ohm: every LED position is fitted and lit (user, 2026-12-12; `stern_white.md`).
- One vendor cannot supply everything: the cell comes only from YDL. Mouser has all the other parts. So every plan has at least two orders, plus JLCPCB for the bare boards.
- The cheapest plan takes the USB-B socket J1 and the white LEDs from marketplace offers listed on Arrow.com. The J1 offer is a fifth of every other price with 29 in stock; if it is gone, the plan in Appendix A costs $16.16 more.
- The cell is $3.20 a board with duty and tax, before freight. The Jauch cell in the plans until 2026-12-21 was $14.22 a board landed, and the cheapest plan with it $296.93. For 10 boards the YDL cell stays cheaper unless its freight is over about $100.

## Parts, cheapest plan

### Cheapest plan: Arrow + Mouser + YDL

Vendors: Arrow, Mouser, YDL Battery, and JLCPCB for the bare boards. Total $186.75 for 10 boards, before the cell's freight.

| Vendor | Lines | Parts | Tariff surcharges | Shipping | Sales tax | Order total |
| --- | --- | --- | --- | --- | --- | --- |
| Arrow | 2 | $16.56 | $1.04 | $6.99 | $2.03 | **$26.62** |
| Mouser | 12 | $74.31 | $4.39 | free | $6.49 | **$85.19** |
| YDL Battery | 1 | $21.00 | $8.59 (40.9 % duty) | not known | $2.44 | **$32.03** |
| JLCPCB (bare boards) | 1 | $11.20 | $3.92 (35 % duty) | $24.82 | $2.97 | **$42.91** |
| **All** | | $123.07 | $17.94 | $31.81 | $13.93 | **$186.75** |

**Common parts** (every board, 10 boards): landed $145.54, $14.55 a board, before the cell's freight

| Ref | Need | Part | Vendor (link) | Vendor number | Buy | Each | Cost | Tariff | Stock | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1, C2 | 20 | Panasonic ECA-1EM100I: 10 uF 25 V electrolytic, radial 5 x 11 mm | [Mouser](https://www.mouser.com/ProductDetail/667-ECA-1EM100I) | 667-ECA-1EM100I | 20 | $0.104 | $2.08 | none | 7,650 | BOM alternate; 2.5 mm formed leads fit the footprint as is |
| U1 | 10 | Microchip MCP73831T-2ACI/OT: MCP73831 Li-ion charger, SOT-23-5 | [Mouser](https://www.mouser.com/ProductDetail/579-MCP73831T-2ACIOT) | 579-MCP73831T-2ACIOT | 10 | $0.760 | $7.60 | none | 97,804 | cut tape |
| D13 | 10 | Kingbright WP7113SYD: Yellow 5 mm LED, charge indicator | [Mouser](https://www.mouser.com/ProductDetail/604-WP7113SYD) | 604-WP7113SYD | 10 | $0.239 | $2.39 | $0.53 (22 %) | 5,318 |  |
| R3 | 10 | Vishay MBA02040C3301FCT00: 3.3 kohm 1 % metal film, 0204 | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C3301FCT0) | 71-MBA02040C3301FCT0 | 10 | $0.147 | $1.47 | $0.15 (10 %) | 27,755 |  |
| R4 | 10 | Vishay MBA02040C2001FCT00: 2.0 kohm 1 % metal film, 0204 | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C2001FCT0) | 71-MBA02040C2001FCT0 | 10 | $0.147 | $1.47 | $0.15 (10 %) | 9,155 |  |
| J1 | 10 | Mill-Max 897-43-004-90-000000: USB-B socket, through hole (Mill-Max 897-43-004-90-000000) | [Arrow](https://www.arrow.com/en/products/897-43-004-90-000000/mill-max) | marketplace offer | 10 | $0.345 | $3.45 | $1.04 (30 %) | 29 | marketplace (Verical) offer, 29 in stock; a fifth of other prices: check before relying on it |
| SW1 | 10 | Omron V-154-1C25: Omron V-154-1C25 snap switch, roller lever | [Mouser](https://www.mouser.com/ProductDetail/653-V-154-1C25) | 653-V-154-1C25 | 10 | $4.060 | $40.60 | $2.84 (7 %) | 89 |  |
| BT1 | 10 | YDL Battery YDL603450: LiPo cell 1200 mAh, at most 52 x 34 x 6 mm, protection board, 50 mm leads with a PH 2.0 plug | [YDL Battery](https://ydlbattery.com/products/3-7v-1200mah-603450-lithium-polymer-battery) | YDL603450 | 10 | $2.100 | $21.00 | $8.59 (40.9 %) | in stock | ships from China, freight not included; duty 40.9 %; cut the plug off; protection trip values to confirm (README.md, BT1) |
| PCB | 10 | Bare board, 2 layers, white mask, HASL (`RowKraft_combined_gerbers.zip`) | [JLCPCB](https://cart.jlcpcb.com/quote) | quote of 2026-12-12 13:05 | 10 | $1.12 | $11.20 | $3.92 (35 %, collected by JLCPCB) | | shipping $24.82 UPS DDP; ordered on its own |

**Bow parts** (bow lights only, 5 boards): landed $17.17, $3.43 a board

| Ref | Need | Part | Vendor (link) | Vendor number | Buy | Each | Cost | Tariff | Stock | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-D6 | 30 | CreeLED C5SMF-GJE-CW34Q7T2: Green LED, 5 mm oval, Cree C5SMF-GJE, tight bin | [Mouser](https://www.mouser.com/ProductDetail/941-C5SMFGJECW34Q7T2) | 941-C5SMFGJECW34Q7T2 | 30 | $0.276 | $8.28 | none | 1,722 |  |
| D7-D12 | 30 | CreeLED C5SMF-RJE-CU14QBB2: Red LED, 5 mm oval, Cree C5SMF-RJE | [Mouser](https://www.mouser.com/ProductDetail/941-C5SMFRJECU14QBB2) | 941-C5SMFRJECU14QBB2 | 30 | $0.189 | $5.67 | none | 5,155 |  |
| R1 | 5 | Vishay MBA02040C4709FCT00: 47 ohm 1 % metal film, 0204 (green bank) | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C4709FCT0) | 71-MBA02040C4709FCT0 | 5 | $0.230 | $1.15 | $0.12 (10 %) | 1,101 |  |
| R2 | 5 | YAGEO MF0207FTE52-33R: 33 ohm 1 % metal film 0.6 W, 0207 (red bank) | [Mouser](https://www.mouser.com/ProductDetail/603-MF0207FTE52-33R) | 603-MF0207FTE52-33R | 5 | $0.100 | $0.50 | $0.15 (30 %) | 11,539 |  |

**Stern parts** (stern lights only, 5 boards): landed $24.03, $4.81 a board

| Ref | Need | Part | Vendor (link) | Vendor number | Buy | Each | Cost | Tariff | Stock | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-D12 | 60 | CreeLED C535A-WJN-CU0W0231: White LED, 5 mm round, 110 deg, Cree C535A-WJN, both faces | [Arrow](https://www.arrow.com/en/products/c535a-wjn-cu0w0231/cree-led) | marketplace offer | 60 | $0.218 | $13.11 | none | 500 | marketplace (Verical) offer |
| R1 | 5 | Vishay MBA02040C8258FCT00: 8.25 ohm 1 % metal film 0.4 W, 0204 (white bank, battery face) | [Mouser](https://www.mouser.com/ProductDetail/594-MBA02040C8258FCT) | 594-MBA02040C8258FCT | 5 | $0.470 | $2.35 | $0.23 (10 %) | 4,970 | matches R2's 8.25 ohm; the 8.2 ohm MBA02040C8208FCT00 is the same price |
| R2 | 5 | YAGEO MF0207FTE52-8R25: 8.25 ohm 1 % metal film 0.6 W, 0207 (white bank, USB face) | [Mouser](https://www.mouser.com/ProductDetail/603-MF0207FTE52-8R25) | 603-MF0207FTE52-8R25 | 5 | $0.150 | $0.75 | $0.22 (30 %) | 104 | 8.25 ohm; the 8.2 ohm part is out of stock |

## Every source checked

Prices at the quantity needed, before tariff, shipping and tax. Rows marked * are the ones the cheapest plan uses.

| Ref | Part | Vendor | Vendor number | Each at this quantity | Cost | Tariff | Stock | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Common: C1, C2 (20) | Panasonic ECA-1EM100I | [Mouser](https://www.mouser.com/ProductDetail/667-ECA-1EM100I) * | 667-ECA-1EM100I | $0.104 | $2.08 | none | 7,650 | BOM alternate; 2.5 mm formed leads fit the footprint as is |
| Common: C1, C2 (20) | Rubycon 25TWL10MEFC5X11 | [Mouser](https://www.mouser.com/ProductDetail/232-25TWL10MEFC5X11) | 232-25TWL10MEFC5X11 | $0.118 | $2.36 | 15 % | 2,504 | BOM part; 2.0 mm leads bent out to 2.5 mm |
| Common: C1, C2 (20) | Panasonic ECA-1EM100I | [Newark](https://www.newark.com/search?st=97AM0204) | 97AM0204 | $0.151 | $3.02 | none | 2,000 |  |
| Common: U1 (10) | Microchip MCP73831T-2ACI/OT | [Mouser](https://www.mouser.com/ProductDetail/579-MCP73831T-2ACIOT) * | 579-MCP73831T-2ACIOT | $0.760 | $7.60 | none | 97,804 | cut tape |
| Common: U1 (10) | Microchip MCP73831T-2ACI/OT | [Newark](https://www.newark.com/search?st=34M7499) | 34M7499 | $0.760 | $7.60 | none | 7,142 | cut tape |
| Common: D13 (10) | Kingbright WP7113SYD | [Mouser](https://www.mouser.com/ProductDetail/604-WP7113SYD) * | 604-WP7113SYD | $0.239 | $2.39 | 22 % | 5,318 |  |
| Common: R3 (10) | Vishay MBA02040C3301FCT00 | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C3301FCT0) * | 71-MBA02040C3301FCT0 | $0.147 | $1.47 | 10 % | 27,755 |  |
| Common: R4 (10) | Vishay MBA02040C2001FCT00 | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C2001FCT0) * | 71-MBA02040C2001FCT0 | $0.147 | $1.47 | 10 % | 9,155 |  |
| Common: R4 (10) | Vishay MBA02040C2001FCT00 | [Newark](https://www.newark.com/search?st=65AK2010) | 65AK2010 | $0.153 | $1.53 | 10 % | 4,750 | minimum 10 |
| Common: J1 (10) | Mill-Max 897-43-004-90-000000 | [Mouser](https://www.mouser.com/ProductDetail/575-8974349) | 575-8974349 | $1.840 | $18.40 | 30 % | 18,195 |  |
| Common: J1 (10) | Mill-Max 897-43-004-90-000000 | [Digi-Key](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/897-43-004-90-000000/947072) | ED90064-ND | $1.358 | $13.58 | 30 % | 10,565 | price from a cached listing, not read live |
| Common: J1 (10) | Mill-Max 897-43-004-90-000000 | [Arrow](https://www.arrow.com/en/products/897-43-004-90-000000/mill-max) * | marketplace offer | $0.345 | $3.45 | 30 % | 29 | marketplace (Verical) offer, 29 in stock; a fifth of other prices: check before relying on it |
| Common: SW1 (10) | Omron V-154-1C25 | [Mouser](https://www.mouser.com/ProductDetail/653-V-154-1C25) * | 653-V-154-1C25 | $4.060 | $40.60 | 7 % | 89 |  |
| Common: SW1 (10) | Omron V-154-1C25 | [Digi-Key](https://www.digikey.com/en/products/detail/omron-electronics-inc-emc-div/V-154-1C25/1829023) | Z4619-ND | $4.060 | $40.60 | 7 % | 317 | price from a cached listing, not read live |
| Common: BT1 (10) | YDL Battery YDL603450 | [YDL Battery](https://ydlbattery.com/products/3-7v-1200mah-603450-lithium-polymer-battery) * | YDL603450 | $2.100 | $21.00 | 40.9 % | in stock | read 2026-12-21; ships from China, freight not included |
| Common: BT1 (10) | Jauch LP523450JU+PCM+2 WIRES 70MM | [Digi-Key](https://www.digikey.com/en/products/detail/jauch-quartz/LP523450JU-PCM-2-WIRES-70MM/9560988) | 1908-LP523450JU+PCM+2WIRES70MM-ND | $9.520 | $95.20 | 38 % | 1,596 | the cell until 2026-12-16; price from a cached listing; tariff assumed as Mouser's 38 % on a China LiPo |
| Bow: D1-D6 (30) | CreeLED C5SMF-GJE-CW34Q7T2 | [Mouser](https://www.mouser.com/ProductDetail/941-C5SMFGJECW34Q7T2) * | 941-C5SMFGJECW34Q7T2 | $0.276 | $8.28 | none | 1,722 |  |
| Bow: D7-D12 (30) | CreeLED C5SMF-RJE-CU14QBB2 | [Mouser](https://www.mouser.com/ProductDetail/941-C5SMFRJECU14QBB2) * | 941-C5SMFRJECU14QBB2 | $0.189 | $5.67 | none | 5,155 |  |
| Bow: R1 (5) | Vishay MBA02040C4709FCT00 | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C4709FCT0) * | 71-MBA02040C4709FCT0 | $0.230 | $1.15 | 10 % | 1,101 |  |
| Bow: R2 (5) | YAGEO MF0207FTE52-33R | [Mouser](https://www.mouser.com/ProductDetail/603-MF0207FTE52-33R) * | 603-MF0207FTE52-33R | $0.100 | $0.50 | 30 % | 11,539 |  |
| Bow: R2 (5) | YAGEO MF0207FTE52-33R | [Newark](https://www.newark.com/search?st=82AH7512) | 82AH7512 | $0.057 | $0.57 | 30 % | 260 | minimum 10 |
| Stern: D1-D12 (60) | CreeLED C535A-WJN-CU0W0231 | [Mouser](https://www.mouser.com/ProductDetail/941-C535AWJNCU0W0231) | 941-C535AWJNCU0W0231 | $0.260 | $15.60 | none | 10,333 |  |
| Stern: D1-D12 (60) | CreeLED C535A-WJN-CU0W0231 | [Newark](https://www.newark.com/search?st=49AC0161) | 49AC0161 | $0.261 | $15.66 | none | 3,067 |  |
| Stern: D1-D12 (60) | CreeLED C535A-WJN-CU0W0231 | [Arrow](https://www.arrow.com/en/products/c535a-wjn-cu0w0231/cree-led) * | marketplace offer | $0.218 | $13.11 | none | 500 | marketplace (Verical) offer |
| Stern: R1 (5) | Vishay MBA02040C8258FCT00 | [Mouser](https://www.mouser.com/ProductDetail/594-MBA02040C8258FCT) * | 594-MBA02040C8258FCT | $0.470 | $2.35 | 10 % | 4,970 | matches R2's 8.25 ohm; the 8.2 ohm MBA02040C8208FCT00 is the same price |
| Stern: R2 (5) | YAGEO MF0207FTE52-8R25 | [Mouser](https://www.mouser.com/ProductDetail/603-MF0207FTE52-8R25) * | 603-MF0207FTE52-8R25 | $0.150 | $0.75 | 30 % | 104 | 8.25 ohm; the 8.2 ohm part is out of stock |

Also found and not used:
- **LCSC** (China): the TOGIALED white C331025 (about $0.064 at 100) and the UNI-ROYAL resistors are much cheaper, but an LCSC order adds about $20 or more of international shipping and US duty of 35 % or more, and the Cree LEDs and the cell are not there. Not worth a separate order for these quantities.
- **TME** (Poland): cheaper capacitors, switches and resistors (for example SW1 at $2.72), but international shipping and duty; not priced as a plan.
- **Mouser** does not carry the Jauch cell. Its TinyCircuits ASR00012 (1000 mAh, $9.95 + 38 % tariff) is 50.8 x 33.5 x 5.9 mm (DigiKey's listing, read 2026-12-21) with a JST SH connector: about the size of the 52 x 35 x 5.8 mm wire-lead cell, but not a drop-in, because its plug has to be cut off.
- Newark carries U1, the capacitor, R2 and the white LED at about Mouser's prices, but adds a $5 shipping charge without saving anything.

## Assumptions and limits

- **Shipping.** YDL: by weight at checkout, not known and left out (10 cells weigh about 240 g by its product data; 10 to 20 business days to the US, per its shipping page). Mouser: free at $50 and over (assumed, from earlier Mouser carts; its US threshold was not found in writing; $7.99 below). Digi-Key: free at $50 and over, per its help page ($6.99 below, assumed). Arrow.com: free FedEx Ground over $100, $6.99 below (its shipping page); marketplace offers may ship separately. Newark: free over $49, $5 below (its help page). JLCPCB: UPS Express Saver, duties paid, from the quote page.
- **Tariffs.** Mouser's product pages say a tariff of 7-30 % "may be applied" for US delivery on several of these parts; it is added here as charged. For Digi-Key, Arrow and Newark the same rate is assumed for the same part (it depends on the country of origin). The YDL cell's 40.9 % is the duty on Li-ion cells from China that the cost model uses (`report/cost_model.py`), on the cells' price; any fee the carrier charges for collecting it is not known and left out. The Jauch cell's 38 % is Mouser's rate for a China-made LiPo.
- **Digi-Key** pages are behind a bot check, so its prices (the Jauch cell $9.52, J1 $1.358, SW1 $4.06 at 10) come from cached listings found by web search, not from Digi-Key today. Its other parts were not priced, so a Digi-Key-only order could not be compared.
- **Sales tax** 8.25 % (Texas) on parts, tariffs and shipping.
- **Bare boards**: JLCPCB's 10-board quote of 2026-12-12 13:05 (`quote.md`), with JLCPCB's flat 35 % duty.
- **Not included**: the cell's freight, solder, flux, wire, the enclosure, jumper caps, spares.
- **Parts as in `bom.csv`**, except C1/C2, where the Panasonic ECA-1EM100I (a BOM alternate with 2.5 mm formed leads) is cheaper than the Rubycon and has no tariff, and R1 and R2 on the stern light, 8.25 ohm instead of 8.2 (the 8.2 ohm 0207 part is out of stock at Mouser; R1 uses the same value to match).
- **Green LED and R1 (changed 2026-12-12, from Fable's LED review, `led_alternatives_fable.md`)**: the bow light's green is now Cree C5SMF-GJE-CW34Q7T2 with R1 = 47 ohm (Vishay MBA02040C4709FCT00). Its brightness bin is tight (3.59-5.86 cd, against 2.13-8.2 cd for the C5SMF-GJF-CV0Y0791 it replaces), it matches the red at about 5.2 cd a side, and like the red it has no lead stand-off, so both faces sit at the same height. It costs about $1.32 more for 30. Prices and stock for these two lines were read on Mouser's own pages.

## Appendix A

### Appendix A: Mouser + YDL (+8.7 %)


Vendors: Mouser, YDL Battery, and JLCPCB for the bare boards. Total $202.91 for 10 boards, before the cell's freight.

| Vendor | Lines | Parts | Tariff surcharges | Shipping | Sales tax | Order total |
| --- | --- | --- | --- | --- | --- | --- |
| Mouser | 14 | $108.31 | $9.91 | free | $9.75 | **$127.97** |
| YDL Battery | 1 | $21.00 | $8.59 (40.9 % duty) | not known | $2.44 | **$32.03** |
| JLCPCB (bare boards) | 1 | $11.20 | $3.92 (35 % duty) | $24.82 | $2.97 | **$42.91** |
| **All** | | $140.51 | $22.42 | $24.82 | $15.16 | **$202.91** |

**Common parts** (every board, 10 boards): landed $165.00, $16.50 a board, before the cell's freight

| Ref | Need | Part | Vendor (link) | Vendor number | Buy | Each | Cost | Tariff | Stock | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1, C2 | 20 | Panasonic ECA-1EM100I: 10 uF 25 V electrolytic, radial 5 x 11 mm | [Mouser](https://www.mouser.com/ProductDetail/667-ECA-1EM100I) | 667-ECA-1EM100I | 20 | $0.104 | $2.08 | none | 7,650 | BOM alternate; 2.5 mm formed leads fit the footprint as is |
| U1 | 10 | Microchip MCP73831T-2ACI/OT: MCP73831 Li-ion charger, SOT-23-5 | [Mouser](https://www.mouser.com/ProductDetail/579-MCP73831T-2ACIOT) | 579-MCP73831T-2ACIOT | 10 | $0.760 | $7.60 | none | 97,804 | cut tape |
| D13 | 10 | Kingbright WP7113SYD: Yellow 5 mm LED, charge indicator | [Mouser](https://www.mouser.com/ProductDetail/604-WP7113SYD) | 604-WP7113SYD | 10 | $0.239 | $2.39 | $0.53 (22 %) | 5,318 |  |
| R3 | 10 | Vishay MBA02040C3301FCT00: 3.3 kohm 1 % metal film, 0204 | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C3301FCT0) | 71-MBA02040C3301FCT0 | 10 | $0.147 | $1.47 | $0.15 (10 %) | 27,755 |  |
| R4 | 10 | Vishay MBA02040C2001FCT00: 2.0 kohm 1 % metal film, 0204 | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C2001FCT0) | 71-MBA02040C2001FCT0 | 10 | $0.147 | $1.47 | $0.15 (10 %) | 9,155 |  |
| J1 | 10 | Mill-Max 897-43-004-90-000000: USB-B socket, through hole (Mill-Max 897-43-004-90-000000) | [Mouser](https://www.mouser.com/ProductDetail/575-8974349) | 575-8974349 | 10 | $1.840 | $18.40 | $5.52 (30 %) | 18,195 |  |
| SW1 | 10 | Omron V-154-1C25: Omron V-154-1C25 snap switch, roller lever | [Mouser](https://www.mouser.com/ProductDetail/653-V-154-1C25) | 653-V-154-1C25 | 10 | $4.060 | $40.60 | $2.84 (7 %) | 89 |  |
| BT1 | 10 | YDL Battery YDL603450: LiPo cell 1200 mAh, at most 52 x 34 x 6 mm, protection board, 50 mm leads with a PH 2.0 plug | [YDL Battery](https://ydlbattery.com/products/3-7v-1200mah-603450-lithium-polymer-battery) | YDL603450 | 10 | $2.100 | $21.00 | $8.59 (40.9 %) | in stock | ships from China, freight not included; duty 40.9 %; cut the plug off; protection trip values to confirm (README.md, BT1) |
| PCB | 10 | Bare board, 2 layers, white mask, HASL (`RowKraft_combined_gerbers.zip`) | [JLCPCB](https://cart.jlcpcb.com/quote) | quote of 2026-12-12 13:05 | 10 | $1.12 | $11.20 | $3.92 (35 %, collected by JLCPCB) | | shipping $24.82 UPS DDP; ordered on its own |

**Bow parts** (bow lights only, 5 boards): landed $17.17, $3.43 a board

| Ref | Need | Part | Vendor (link) | Vendor number | Buy | Each | Cost | Tariff | Stock | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-D6 | 30 | CreeLED C5SMF-GJE-CW34Q7T2: Green LED, 5 mm oval, Cree C5SMF-GJE, tight bin | [Mouser](https://www.mouser.com/ProductDetail/941-C5SMFGJECW34Q7T2) | 941-C5SMFGJECW34Q7T2 | 30 | $0.276 | $8.28 | none | 1,722 |  |
| D7-D12 | 30 | CreeLED C5SMF-RJE-CU14QBB2: Red LED, 5 mm oval, Cree C5SMF-RJE | [Mouser](https://www.mouser.com/ProductDetail/941-C5SMFRJECU14QBB2) | 941-C5SMFRJECU14QBB2 | 30 | $0.189 | $5.67 | none | 5,155 |  |
| R1 | 5 | Vishay MBA02040C4709FCT00: 47 ohm 1 % metal film, 0204 (green bank) | [Mouser](https://www.mouser.com/ProductDetail/71-MBA02040C4709FCT0) | 71-MBA02040C4709FCT0 | 5 | $0.230 | $1.15 | $0.12 (10 %) | 1,101 |  |
| R2 | 5 | YAGEO MF0207FTE52-33R: 33 ohm 1 % metal film 0.6 W, 0207 (red bank) | [Mouser](https://www.mouser.com/ProductDetail/603-MF0207FTE52-33R) | 603-MF0207FTE52-33R | 5 | $0.100 | $0.50 | $0.15 (30 %) | 11,539 |  |

**Stern parts** (stern lights only, 5 boards): landed $20.74, $4.15 a board

| Ref | Need | Part | Vendor (link) | Vendor number | Buy | Each | Cost | Tariff | Stock | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-D12 | 60 | CreeLED C535A-WJN-CU0W0231: White LED, 5 mm round, 110 deg, Cree C535A-WJN, both faces | [Mouser](https://www.mouser.com/ProductDetail/941-C535AWJNCU0W0231) | 941-C535AWJNCU0W0231 | 60 | $0.260 | $15.60 | none | 10,333 |  |
| R1 | 5 | Vishay MBA02040C8258FCT00: 8.25 ohm 1 % metal film 0.4 W, 0204 (white bank, battery face) | [Mouser](https://www.mouser.com/ProductDetail/594-MBA02040C8258FCT) | 594-MBA02040C8258FCT | 5 | $0.470 | $2.35 | $0.23 (10 %) | 4,970 | matches R2's 8.25 ohm; the 8.2 ohm MBA02040C8208FCT00 is the same price |
| R2 | 5 | YAGEO MF0207FTE52-8R25: 8.25 ohm 1 % metal film 0.6 W, 0207 (white bank, USB face) | [Mouser](https://www.mouser.com/ProductDetail/603-MF0207FTE52-8R25) | 603-MF0207FTE52-8R25 | 5 | $0.150 | $0.75 | $0.22 (30 %) | 104 | 8.25 ohm; the 8.2 ohm part is out of stock |

## No second alternative

The other plans within 10 % only add a vendor to the ones above. Adding Newark to the cheapest plan is +2.9 %: its $5 shipping, and no part cheaper. Adding Digi-Key to the cheapest plan is +8.7 %, and to Appendix A +9.1 %: J1 is cheaper there, but the shipping costs more than that saves. LCSC and TME were not priced as plans (see above).
