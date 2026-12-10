# Preliminary design: references

Outside sources and datasheets behind the 1800 mAh LiPo design. Links checked 2026-12-09, except Octopart and dtsheet.com, whose sites refuse automated checks.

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
| RowKraft: [KraftLight Beacon](https://rowkraft.com/the-kraftlight-beacon/), [shop page](https://rowkraft.com/shop/kraftlight-beacon/), [replacement parts](https://rowkraft.com/shop/beacon-replacement-parts/), [support](https://rowkraft.com/support/) | The enclosure the board fits, its photos and claims (8 hours, 1 mile), and the $35 replacement board used as the cost target |
| [RowKraft nav board study](../../common/enclosure/rowkraft_nav_board_2026-12-09.md) | What RowKraft's photos show: LEDs, resistors, switch and 1000 mAh cell, behind the brightness comparison; it lists each photo |
| [Enclosure and optics study](../../common/enclosure/enclosure_optics_2026-12-09.md) | The tube wall and light-loss assumptions; it lists its own sources for tube materials, straw-hat LEDs and colour calculations |

### Battery

| Source | Used for |
| --- | --- |
| [YDL 113442 product page](https://ydlbattery.com/products/ydlll-3-7v-1800mah-113442-rechargeable-lipo-battery) | Battery price used in the cost model ($5.50 for one, down to $3.30 each for 100 or more); size, weight and current limits in the [heat study](review/heat_and_battery_2026-12-10.md) |
| [LiPol Battery: LiPo safety precautions](https://www.lipolbattery.com/LiPo-Battery-Safety-Precautions.html) | Usual LiPo limits (charge 10–45 °C, discharge -20–60 °C), used because YDL gives none |
| [Ufine 113942, 1800 mAh](https://www.ufinebattery.com/products/3-7-v-1800mah-lithium-ion-battery-113942/) | Internal resistance of a like pouch (under 160 mΩ), because YDL gives none; read from a search summary |
| [YDL shipping policy](https://ydlbattery.com/policies/shipping-policy) | Battery shipping cost |
| [YDL: tariff impact for US customers](https://ydlbattery.com/pages/tariff-impact-on-your-order-for-us-customers) | Tariff on the batteries |

### Board making and cost

| Source | Used for |
| --- | --- |
| [JLCPCB quote for this board](combined/fab/jlcpcb/quote.md) | Board, parts and assembly prices |
| [PCBWay quote for this board](combined/fab/pcbway/quote.md) | Comparison prices for bare boards and assembly |
| JLCPCB: [US tariff changes](https://jlcpcb.com/news/logistics-update-us-china-tariff), [US tariff FAQ](https://jlcpcb.com/help/article/us-tariff-policy-faq) | Tariff rates on the boards and stencils |
| [Octopart: The 2026 tariff reset](https://octopart.com/pulse/p/tariff-reset-pcb-workarounds) | Background on US tariffs in 2026 |
| [EEVblog forum: JLC tariffs etc. to US](https://www.eevblog.com/forum/manufacture/jlc-tarriffs-etc-to-us/) | Shipping, customs and tariff costs other buyers paid |
| [Amtech: Low-volume PCB assembly](https://buildamtech.com/low-volume-pcb-assembly/) | Typical US assembly prices |
| [MacroFab platform](https://www.macrofab.com/platform) | The US assembler worth quoting |
| [JLCPCB PCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities), [PCBWay capabilities](https://www.pcbway.com/capabilities.html) | Smallest solder-mask bridge by mask colour |
| [Solder-mask colour study](review/mask_color_2026-12-09.md) | Choosing a white board; lists its own sources |
| [PCBWay mask-bridge question](review/pcbway_mask_bridge_2026-12-09.md) | PCBWay's 0.22 mm minimum between IC pads on a white board, and which pads fall under it |

## Datasheets

The main components on the combined board and the battery it runs from. Parts that were considered or used earlier and then dropped are not listed, and neither are the ordinary resistors and capacitors. The full parts list is in [bom.csv](combined/fab/jlcpcb/bom.csv), with makers and prices in [parts.csv](combined/fab/parts.csv).

The LCSC links use LCSC's part number, which is also the JLCPCB part number.

### Power and charging

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| – | YDL 113442 | The battery: 1800 mAh LiPo pouch with a JST-PH plug | No datasheet: the download link on the [product page](https://ydlbattery.com/products/ydlll-3-7v-1800mah-113442-rechargeable-lipo-battery) is empty. The page gives size, weight, connector and current limits, but no temperature limits or internal resistance |
| J2 | JST S2B-PH-K-S | Battery connector | [LCSC C173752](https://www.lcsc.com/datasheet/C173752.pdf) |
| U1 | Top Power TP4056-42-ESOP8 | Linear charger, set to 580 mA | [LCSC C16581](https://www.lcsc.com/datasheet/C16581.pdf) |
| U9 | 3PEAK TPV803S-3STR | 2.93 V low-battery cutoff | [LCSC C2842356](https://www.lcsc.com/datasheet/C2842356.pdf) |
| Q1, Q3 | AOS AO3401A | Reverse-battery switch and power switch (P-channel) | [AOS](http://www.aosmd.com/pdfs/datasheet/AO3401A.pdf), [LCSC C15127](https://www.lcsc.com/datasheet/C15127.pdf) |
| Q2 | AOS AO3400A | Drives Q1's gate, so Q1 turns on only with the battery the right way round (N-channel) | [AOS](http://www.aosmd.com/pdfs/datasheet/AO3400A.pdf), [LCSC C20917](https://www.lcsc.com/datasheet/C20917.pdf) |
| J1, J3 | SHOU HAN TYPE-C 6PFS 4J-H7.5 IPX8 | Waterproof USB-C sockets | [LCSC C3020034](https://www.lcsc.com/datasheet/C3020034.pdf) |
| D28, D30 | JSCJ B5819W SL | Schottky diodes joining the two USB inputs | [LCSC C8598](https://www.lcsc.com/datasheet/C8598.pdf) |
| D31 | SMF5.0A | Surge protection (TVS) on the USB supply | [LCSC C19077497](https://www.lcsc.com/datasheet/C19077497.pdf) |

### LED drivers

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| U2, U3, U4 | TI TPS61165DBVR | Constant-current boost drivers: U2 green, U3 red, U4 white | [TI (SLVS790)](https://www.ti.com/lit/ds/symlink/tps61165.pdf), [LCSC C58756](https://www.lcsc.com/datasheet/C58756.pdf) |
| L1, L2, L3 | Sunlord SWPA4020S220MT | Boost inductors, 22 µH | [JLCPCB C82401](https://jlcpcb.com/partdetail/Sunlord-SWPA4020S220MT/C82401) (part page with the datasheet; LCSC's usual link does not work for this part) |
| D15, D16, D17 | JSCJ B5819W SL | Boost diodes, 40 V 1 A Schottky | [LCSC C8598](https://www.lcsc.com/datasheet/C8598.pdf) |
| C4, C6, C11 (and C22) | Samsung CL21B105KBFNNNE | Boost output capacitors, 1 µF 50 V (C22: filter at U9's input) | [LCSC C28323](https://www.lcsc.com/datasheet/C28323.pdf) |

### LEDs

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| D1, D3, D5 | ams OSRAM LV CRBP.01 (OSLON Signal) | Green starboard light | [ams OSRAM](https://look.ams-osram.com/m/53c96e256a2fdc48/original/LV-CRBP-01.pdf), [LCSC C17387904](https://www.lcsc.com/datasheet/C17387904.pdf) |
| D7, D9, D11, D25–D27, D32, D33 | TUOZHAN S2-2835SRTA-60MA | Red port light | [LCSC C2827311](https://www.lcsc.com/datasheet/C2827311.pdf) |
| D18–D23 | Samsung SPMWHD32AMH0XAR0PR (LM301H EVO) | White stern light, 5000 K | [LCSC C17397252](https://www.lcsc.com/datasheet/C17397252.pdf) |
| D13, D24 | NationStar NCD0805R1 | Red indicators: charging, wrong polarity | [LCSC C84256](https://www.lcsc.com/datasheet/C84256.pdf) |
| D14 | KENTO KT-0805G | Green indicator: fully charged | [LCSC C2297](https://www.lcsc.com/datasheet/C2297.pdf) |

### Buttons and logic

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| SW1, SW2 | C&K KSC641JLFS | Sealed (IP67) power and mode buttons | [LCSC C226344](https://www.lcsc.com/datasheet/C226344.pdf) |
| U6, U7 | TI SN74LVC1G14DBVR | Schmitt inverters that debounce the buttons: U6 mode, U7 power | [TI](https://www.ti.com/lit/ds/symlink/sn74lvc1g14.pdf), [LCSC C7835](https://www.lcsc.com/datasheet/C7835.pdf) |
| U5, U8 | Wuxi I-core AiP74LVC1G74YA8 | Flip-flops: U5 nav/stern, U8 on/off | [LCSC C7425509](https://www.lcsc.com/datasheet/C7425509.pdf) |

### Not on the board

| Part | Used for | Datasheet |
| --- | --- | --- |
| OptoSupply OSW44L56A1A | White straw-hat LED. Its beam shape stands in for RowKraft's LEDs in the brightness comparison | [dtsheet.com](https://dtsheet.com/model/2890349) |
| OptoSupply OSCR56A1A | Red straw-hat LED, for the same comparison | [OptoSupply (PDF, Ropla)](https://elektronik.ropla.eu/pdf/stock/ops/oscr56a1a-op.pdf) |
