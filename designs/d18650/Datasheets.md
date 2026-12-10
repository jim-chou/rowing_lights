# d18650: datasheets

Datasheets for the main components on the combined board and the cell it runs from. Parts that were considered or used earlier and then dropped are not listed, and neither are the ordinary resistors and capacitors. The full parts list is in [bom.csv](combined/fab/jlcpcb/bom.csv), and every pin and net is in [netlist.md](combined/kicad/netlist.md).

The LCSC links use LCSC's part number, which is also the JLCPCB part number. Links checked 2026-12-09.

## Power and charging

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| – | Panasonic/Sanyo NCR18650GA | The cell: unprotected, 65 mm, 3300 mAh rated (fitted after delivery) | [Sanyo (PDF, Battery Junction)](https://files.batteryjunction.com/frontend/files/sanyo/datasheet/SANYO-NCR18650GA-3500-Datasheet.pdf), [measured discharge curves (lygte-info.dk)](https://lygte-info.dk/review/batteries2012/Sanyo%20NCR18650GA%203500mAh%20%28Red%29%20UK.html) |
| BT1 | MYOUNG BH-18650-B1BA002 | Cell holder | [LCSC C2988620](https://www.lcsc.com/datasheet/C2988620.pdf) |
| U1 | Injoinic IP2312U_VSET | 1.5 A switching charger | [LCSC C605432](https://www.lcsc.com/datasheet/C605432.pdf) |
| TH1 | HNTC0805-104F3950FB | 100 kΩ thermistor, stops charging when the cell is too cold or hot | [LCSC C49247664](https://www.lcsc.com/datasheet/C49247664.pdf) |
| L3 | YJYCOIN YNR5040-1R0N | Charger inductor, 1 µH | [LCSC C341029](https://www.lcsc.com/datasheet/C341029.pdf) |
| R32 | FOJAN FRL0805FR500TS | 0.5 Ω resistor at the charger's BAT pin | [LCSC C2934267](https://www.lcsc.com/datasheet/C2934267.pdf) |
| U2 | XySemi XB5352A | Cell protection: overcharge, over-discharge, overcurrent | [LCSC C154943](https://www.lcsc.com/datasheet/C154943.pdf) |
| U9 | Siproin SSP61CN3002MR | 3.0 V low-battery cutoff | [LCSC C277905](https://www.lcsc.com/datasheet/C277905.pdf) |
| Q2, Q6 | AOS AO3401A | Reverse-cell switch and power switch (P-channel) | [AOS](http://www.aosmd.com/pdfs/datasheet/AO3401A.pdf), [LCSC C15127](https://www.lcsc.com/datasheet/C15127.pdf) |
| J1, J2 | SHOU HAN TYPE-C 6PFS 4J-H7.5 IPX8 | Waterproof USB-C sockets | [LCSC C3020034](https://www.lcsc.com/datasheet/C3020034.pdf) |
| D28, D29 | MDD SS54 | Schottky diodes joining the two USB inputs | [LCSC C22452](https://www.lcsc.com/datasheet/C22452.pdf) |
| D30 | SMF5.0A | Surge protection (TVS) on the USB supply | [LCSC C19077497](https://www.lcsc.com/datasheet/C19077497.pdf) |

## LED drivers

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| U3, U4 | TI TPS61165DBVR | Constant-current boost drivers: U3 red, U4 green and white | [TI (SLVS790)](https://www.ti.com/lit/ds/symlink/tps61165.pdf), [LCSC C58756](https://www.lcsc.com/datasheet/C58756.pdf) |
| L1, L2 | cjiang FNR5040S220MT | Boost inductors, 22 µH | [LCSC C167971](https://www.lcsc.com/datasheet/C167971.pdf) |
| D34, D35 | DSK16 | Boost diodes, 60 V 1 A Schottky | [LCSC C22466351](https://www.lcsc.com/datasheet/C22466351.pdf) |
| C5, C8 (and C14) | Samsung CL21A225KBQNNNE | Boost output capacitors, 2.2 µF 50 V (C14: filter at U9's input) | [LCSC C377773](https://www.lcsc.com/datasheet/C377773.pdf) |
| Q4, Q5 | AOS AO3422 | Switch the green and white strings | [AOS](http://www.aosmd.com/pdfs/datasheet/AO3422.pdf), [LCSC C37130](https://www.lcsc.com/datasheet/C37130.pdf) |
| Q1, Q3, Q7, Q8 | AOS AO3400A | Stern current step, reverse-cell gate, red disable, "Full" LED (N-channel) | [AOS](http://www.aosmd.com/pdfs/datasheet/AO3400A.pdf), [LCSC C20917](https://www.lcsc.com/datasheet/C20917.pdf) |

## LEDs

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| D1–D3 | ams OSRAM LV CRBP.01 (OSLON Signal) | Green starboard light | [ams OSRAM](https://look.ams-osram.com/m/53c96e256a2fdc48/original/LV-CRBP-01.pdf), [LCSC C17387904](https://www.lcsc.com/datasheet/C17387904.pdf) |
| D4–D9, D12–D17 | TUOZHAN S2-2835SRTA-150mA | Red port light | [LCSC C2827313](https://www.lcsc.com/datasheet/C2827313.pdf) |
| D20–D27 | OSRAM GW JTLPS1.EM-KKLL-XX57-1 (DURIS E 2835) | White stern light, 3000 K | [LCSC C5220765](https://www.lcsc.com/datasheet/C5220765.pdf) |
| D31, D33 | TOGIALED TJ-S3528UG6W9TLC2R-A5 | Red indicators: charging, wrong polarity | [LCSC C440441](https://www.lcsc.com/datasheet/C440441.pdf) |
| D32 | TOGIALED TJ-S3528UG6W9TLC2G-A5 | Green indicator: fully charged | [LCSC C440443](https://www.lcsc.com/datasheet/C440443.pdf) |

D32's datasheet draws pin 1 as the anode in its symbol. Its package drawing and JLCPCB's own symbol and footprint say pin 1 is the cathode, which is what the board uses (`design.json` `power.indicators`).

## Buttons and logic

| Ref | Part | Used for | Datasheet |
| --- | --- | --- | --- |
| SW1, SW2 | C&K KSC641JLFS | Sealed (IP67) power and mode buttons | [LCSC C226344](https://www.lcsc.com/datasheet/C226344.pdf) |
| U5 | Nexperia 74HC14D | Schmitt inverters: button debounce and reset shaping | [LCSC C5605](https://www.lcsc.com/datasheet/C5605.pdf) |
| U6, U8 | Wuxi I-core AiP74LVC1G74YA8 | Flip-flops: on/off and nav/stern | [LCSC C7425509](https://www.lcsc.com/datasheet/C7425509.pdf) |
