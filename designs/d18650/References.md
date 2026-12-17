# d18650: references

Outside sources and datasheets behind the 18650 design. Links checked 2026-12-09, except the two cell retailers and Keystone, whose sites refuse automated checks.

## Sources

Everything the design relies on that is not a datasheet.

### Navigation light rules

| Source | Used for |
| --- | --- |
| [COLREG, International Maritime Organization](https://www.imo.org/en/About/Conventions/Pages/COLREG.aspx) and the [US Coast Guard Navigation Rules handbook](https://www.navcen.uscg.gov/sites/default/files/pdf/navRules/navrules.pdf) | Visibility range by boat length (Rule 22), arcs of each light (Rule 21) |
| [33 CFR 84.13](https://www.law.cornell.edu/cfr/text/33/84.13) | Colour limits for red, green and white |
| [33 CFR 84.14](https://www.law.cornell.edu/cfr/text/33/84.14) | Intensity: 0.9 cd for 1 nm, 4.3 cd for 2 nm |
| [33 CFR 84.15](https://www.law.cornell.edu/cfr/text/33/84.15) and [84.16](https://www.law.cornell.edu/cfr/text/33/84.16) | Horizontal and vertical sectors |

### Enclosure and the light it replaces

| Source | Used for |
| --- | --- |
| RowKraft: [KraftLight Beacon](https://rowkraft.com/the-kraftlight-beacon/), [replacement parts](https://rowkraft.com/shop/beacon-replacement-parts/), [support](https://rowkraft.com/support/) | The enclosure the board fits, its photos and claims, and the $35 replacement board used as the cost target |
| [Enclosure and optics study](../../common/enclosure/enclosure_optics_2026-12-09.md) | The tube wall and light-loss assumptions; it lists its own sources for tube materials and colour calculations |

### Cell

| Source | Used for |
| --- | --- |
| [NCR18650GA test, lygte-info.dk](https://lygte-info.dk/review/batteries2012/Sanyo%20NCR18650GA%203500mAh%20%28Red%29%20UK.html) | Measured discharge curves behind the runtime and cutoff-voltage estimates |
| [NCR18650GA specification, 2024 issue, Panasonic Energy (PDF, Conrad)](https://asset.conrad.com/media10/add/160267/c1/-/gl/003367837DS00/tehnicni-podatki-3367837-panasonic-ncr18650ga-specialni-akumulatorji-18650-flat-top-litij-36-v-3300-mah.pdf) | Temperature limits: 60 °C discharging, 45 °C charging, 70 °C surface, storage |
| [Batemo cell explorer, NCR18650GA](https://www.batemo.com/products/batemo-cell-explorer/sanyo-ncr18650-ga/) | Measured surface temperature, behind the cell's own heat in the heat model |
| [Sandia SAND2019-7237J](https://www.osti.gov/pages/servlets/purl/1559489) | Temperatures at which full Panasonic NCA 18650 cells start to heat themselves and run away |
| [NASA TFAWS18-IN-08](https://tfaws.nasa.gov/wp-content/uploads/TFAWS18-IN-08_Paper.pdf) | Heat conduction inside 18650 cells (Samsung 25R) |
| [Li-ion Wholesale](https://liionwholesale.com/products/panasonic-sanyo-ncr18650ga-flat-top-1) | Cell price used in the cost model ($3.94 on 2026-12-09) |
| [18650 Battery Store](https://www.18650batterystore.com/products/panasonic-ncr18650ga) | Fallback cell price |

### Board making and cost

| Source | Used for |
| --- | --- |
| [JLCPCB quotes for this board](combined/fab/jlcpcb/quote.md) | Board, parts and assembly prices |
| [JLCPCB PCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) | Smallest solder-mask bridge on a white board (0.13 mm) |
| JLCPCB: [US tariff changes](https://jlcpcb.com/news/logistics-update-us-china-tariff), [US tariff FAQ](https://jlcpcb.com/help/article/us-tariff-policy-faq) | Tariff rates |
| [EEVblog forum: JLC tariffs etc. to US](https://www.eevblog.com/forum/manufacture/jlc-tarriffs-etc-to-us/) | Shipping, customs and tariff costs other buyers paid |
| [Solder-mask colour study](../preliminary/review/mask_color_2026-12-09.md) | Choosing a white board; made for the preliminary design, and lists its own sources |

### Standards

| Source | Used for |
| --- | --- |
| IPC-2221 (formula only, no link) | Track and via heating in the [power-path analysis](review/power_paths_2026-12-09.md) |

## Datasheets

The main components on the combined board and the cell it runs from. Parts that were considered or used earlier and then dropped are not listed, and neither are the ordinary resistors and capacitors. The full parts list is in [bom.csv](combined/fab/jlcpcb/bom.csv), and every pin and net is in [netlist.md](combined/kicad/netlist.md).

The LCSC links use LCSC's part number, which is also the JLCPCB part number.

### Power and charging

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| – | Panasonic/Sanyo NCR18650GA | The cell: unprotected, 65 mm, 3300 mAh rated (fitted after delivery) | [Sanyo (PDF, Battery Junction)](https://files.batteryjunction.com/frontend/files/sanyo/datasheet/SANYO-NCR18650GA-3500-Datasheet.pdf) |
| BT1 | MYOUNG BH-18650-B1BA002 | Cell holder | [LCSC C2988620](https://www.lcsc.com/datasheet/C2988620.pdf) |
| U1 | Injoinic IP2312U_VSET | 1.5 A switching charger | [LCSC C605432](https://www.lcsc.com/datasheet/C605432.pdf) |
| TH1 | HNTC0805-104F3950FB | 100 kΩ thermistor, stops charging when the cell is too cold or hot | [LCSC C49247664](https://www.lcsc.com/datasheet/C49247664.pdf) |
| L3 | YJYCOIN YNR5040-1R0N | Charger inductor, 1 µH | [LCSC C341029](https://www.lcsc.com/datasheet/C341029.pdf) |
| R32 | FOJAN FRL0805FR500TS | 0.5 Ω resistor at the charger's BAT pin | [LCSC C2934267](https://www.lcsc.com/datasheet/C2934267.pdf) |
| U2 | XySemi XB5352A | Cell protection: overcharge, over-discharge, overcurrent | [LCSC C154943](https://www.lcsc.com/datasheet/C154943.pdf) |
| U9 | Siproin SSP61CN3002MR | 3.0 V low-battery cutoff | [LCSC C277905](https://www.lcsc.com/datasheet/C277905.pdf) |
| Q2, Q6 | AOS AO3401A | Reverse-cell switch and power switch behind SW3 (P-channel) | [AOS](http://www.aosmd.com/pdfs/datasheet/AO3401A.pdf), [LCSC C15127](https://www.lcsc.com/datasheet/C15127.pdf) |
| J1, J2 | Amphenol 12401598E4#2A | USB-C sockets, 30 µin gold contacts, four 2.10 mm shell legs | [LCSC C3197666](https://www.lcsc.com/datasheet/C3197666.pdf) |
| J5 | TE 292304-1 | USB-B socket, power only, stainless shell (fitted by hand) | [LCSC C86462](https://www.lcsc.com/datasheet/C86462.pdf) |
| D28, D29, D37 | MDD SS54 | Schottky diodes joining the three USB inputs | [LCSC C22452](https://www.lcsc.com/datasheet/C22452.pdf) |
| D30 | SMF5.0A | Surge protection (TVS) on the USB supply | [LCSC C19077497](https://www.lcsc.com/datasheet/C19077497.pdf) |

### LED drivers

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| U3, U4 | TI TPS61165DBVR | Constant-current boost drivers: U3 red, U4 green and white | [TI (SLVS790)](https://www.ti.com/lit/ds/symlink/tps61165.pdf), [LCSC C58756](https://www.lcsc.com/datasheet/C58756.pdf) |
| L1, L2 | cjiang FNR5040S220MT | Boost inductors, 22 µH | [LCSC C167971](https://www.lcsc.com/datasheet/C167971.pdf) |
| D34–D36 | DSK16 | Boost diodes, and the reversed-cell clamp with R41 (D36), 60 V 1 A Schottky | [LCSC C22466351](https://www.lcsc.com/datasheet/C22466351.pdf) |
| C5, C8 | Samsung CL21A225KBQNNNE | Boost output capacitors, 2.2 µF 50 V | [LCSC C377773](https://www.lcsc.com/datasheet/C377773.pdf) |
| Q4, Q5 | AOS AO3422 | Switch the green and white strings | [AOS](http://www.aosmd.com/pdfs/datasheet/AO3422.pdf), [LCSC C37130](https://www.lcsc.com/datasheet/C37130.pdf) |
| Q1, Q3, Q7–Q10 | UMW AO3400A | Stern current step, reverse-cell gate, red disable, "Full" LED (N-channel) | [LCSC C347475](https://www.lcsc.com/datasheet/C347475.pdf) |
| J3 | XKB X4611WRS-03I-C40D28, 2.0 mm 3-pin right-angle SMD header | 8 hour jumper (J4, the mode jumper, was removed 2026-12-17); lies flat, about 2 mm high, pins 4.0 mm long | [LCSC C917590](https://www.lcsc.com/datasheet/C917590.pdf) |
| Cap for J3 (fitted by hand) | 2.0 mm open jumper cap, 4.0 x 2.0 x 3.5 mm | 8 hour jumper | [LCSC C5664](https://www.lcsc.com/datasheet/C5664.pdf) |

### LEDs

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| D1–D3 | ams OSRAM LV CRBP.01 (OSLON Signal) | Green starboard light | [ams OSRAM](https://look.ams-osram.com/m/53c96e256a2fdc48/original/LV-CRBP-01.pdf), [LCSC C17387904](https://www.lcsc.com/datasheet/C17387904.pdf) |
| D4–D9, D12–D17, D31, D33 | TUOZHAN S2-2835SRTA-150mA | Red port light; charging and wrong-polarity indicators | [LCSC C2827313](https://www.lcsc.com/datasheet/C2827313.pdf) |
| D20–D27 | OSRAM GW JTLPS1.EM-KKLL-XX57-1 (DURIS E 2835) | White stern light, 3000 K | [LCSC C5220765](https://www.lcsc.com/datasheet/C5220765.pdf) |
| D32 | TOGIALED TJ-S3528UG6W9TLC2G-A5 | Green indicator: fully charged | [LCSC C440443](https://www.lcsc.com/datasheet/C440443.pdf) |

D32's datasheet draws pin 1 as the anode in its symbol. Its package drawing and JLCPCB's own symbol and footprint say pin 1 is the cathode, which is what the board uses (`design.json` `power.indicators`).

### Buttons and logic

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| SW3 | Omron V-154-1C25 | Lever switch pressed by the lid: turns the light on and carries its current; not sealed (fitted by hand) | [LCSC C5123508](https://www.lcsc.com/datasheet/C5123508.pdf) |
| SW1 | C&K KSC641JLFS | Sealed (IP67) bow/stern button | [LCSC C226344](https://www.lcsc.com/datasheet/C226344.pdf) |
| U5 | Nexperia 74HC14D | Schmitt inverters: button debounce, the low-battery cut-off latch and the power-on bow setting | [LCSC C5605](https://www.lcsc.com/datasheet/C5605.pdf) |
| U6 | Wuxi I-core AiP74LVC1G74YA8 | Bow/stern flip-flop |
| D38 | SD103AWS | Schottky diode that keeps the logic supply (VLOGIC, with C27 1 µF) up through short cell-contact gaps | [LCSC C7420360](https://www.lcsc.com/datasheet/C7420360.pdf) | [LCSC C7425509](https://www.lcsc.com/datasheet/C7425509.pdf) |

### Not on the board

| Part | Used for | Datasheet |
| --- | --- | --- |
| Keystone 1042 | The holder that BT1 copies. MYOUNG's datasheet gives no cell height, so the 9.85 mm cell axis height comes from this one | [Keystone](https://www.keyelco.com/product.cfm/product_id/918) |
