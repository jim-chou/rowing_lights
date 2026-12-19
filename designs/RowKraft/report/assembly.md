## Assembly

Two boards are still active: combined (USB-B) and its variant combined_usbc (USB-C). Both are mostly through-hole: the only surface-mount parts are the charger U1 (SOT-23-5) and, on combined_usbc, J2's tails, D14 and the 0805 resistors. Neither board has been built, so none of the steps below has been tried on a real board. The USB face is F.Cu (red LEDs, the charger, the sockets); the battery face is B.Cu (green LEDs, the switch, the cell).

Shared by every build of both boards: C1 and C2, R3, R4 and U1. The builds differ only in the LEDs with R1 and R2 (bow or stern), the socket and its own parts, and the switch.

### combined (USB-B)

Builds: bow (the base list below), stern (white LEDs) and jlcpcb (the bow light as JLCPCB delivers it).

#### Finishing a board assembled by JLCPCB

JLCPCB fits C1, C2, D1-D13, R1-R4 and U1 (fab/jlcpcb/bom.csv, quote of 2026-12-12). Its green LEDs are the TOGIALED straw-hat C331033, not the Cree of the hand-built bow, and D13 is an Everlight 333-2UYD. It leaves off three parts:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| J1 | 1 | USB-B socket, through hole, stainless shell | Mill-Max 897-43-004-90-000000 | [ED90064-ND](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/897-43-004-90-000000/947072) |
| SW1 | 1 | V-size snap switch, simulated roller lever, silver contacts | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| BT1 | 1 | LiPo pouch cell 3.7 V 1200 mAh with protection board | YDL Battery YDL603450 | [ydlbattery.com 603450 1200 mAh](https://ydlbattery.com/products/3-7v-1200mah-603450-lithium-polymer-battery) (not sold by DigiKey; ships from China, minimum 4) |

Looked up 2026-12-19: J1 and SW1 in stock at DigiKey. One board at quantity-1 prices: $7.07 at DigiKey, plus the cell at $2.40 (YDL, at 4 to 9; repository price of 2026-12-16, not read again).

- Tools: soldering iron, flush cutters, multimeter, polyimide tape, two M3 screws with nuts for SW1 (length not recorded; the original used pan-head screws with the nuts on the USB face).
- Solder J1 on the USB face, its body front at the top edge.
- On the battery face, cut flush J1's four pins and two shell legs where they come through under SW1's base, and put polyimide tape over that area. On the original the switch wore the mask through to copper on uncut pins.
- Bolt SW1 to the battery face through its two M3 holes. Its 0.187 in tabs do not go through the board: solder a short straight wire (a cut-off lead) along each tab and pass it through the tab's pad hole. Pad 2 is VBAT, pad 1 is VSW (the LEDs); NC is not used.
- Cut the cell's PH 2.0 plug off one lead at a time, and find + with a meter: the seller sells both polarities. Solder + to BT1's + pad (VBAT) and - to GND, with the cell on the battery face. How the cell is held down on this board is not recorded (the original used a wire strap across it).
- First power-up: plug in USB. D13 (yellow) lights while the cell charges and goes out when it is full; the charge current is set to about 500 mA by R4 and the cell ends at 4.2 V. With the lever released the LEDs light; on a full cell the bow light draws about 87 mA (modelled, sim/runtime_model.py, not measured).

#### Assembling a bare board

Base list, the bow build (fab/bom.csv):

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| U1 | 1 | Li-ion charger 4.2 V, SOT-23-5 | Microchip MCP73831T-2ACI/OT | [MCP73831T-2ACI/OTCT-ND](https://www.digikey.com/en/products/detail/microchip-technology/MCP73831T-2ACI-OT/964301) |
| R1 | 1 | 47 ohm 1 % metal film, 0204, 0.4 W | Vishay MBA02040C4709FCT00 | [BC3277CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C4709FCT00/5062695) |
| R2 | 1 | 33 ohm 1 % metal film, 0207, 0.6 W | YAGEO MF0207FTE52-33R | [13-MF0207FTE52-33RCT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FTE52-33R/9125693) |
| R3 | 1 | 3.3 kohm 1 % metal film, 0204 | Vishay MBA02040C3301FCT00 | [BC3270CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C3301FCT00/5062564) |
| R4 | 1 | 2.0 kohm 1 % metal film, 0204 | Vishay MBA02040C2001FCT00 | [BC3254CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C2001FCT00/5062395) |
| C1, C2 | 2 | 10 uF 25 V electrolytic, 5 x 11 mm | Rubycon 25TWL10MEFC5X11 | [25TWL10MEFC5X11-ND](https://www.digikey.com/en/products/detail/rubycon/25TWL10MEFC5X11/3562855) |
| D1-D6 | 6 | Green LED, 5 mm oval, tight brightness bin | Cree C5SMF-GJE-CW34Q7T2 | [Mouser 941-C5SMFGJECW34Q7T2](https://www.mouser.com/ProductDetail/941-C5SMFGJECW34Q7T2) (DigiKey lists it with none in stock; its stocked C5SMF-GJE-CX14Q7T2 is a brighter bin and would upset the red/green match) |
| D7-D12 | 6 | Red LED, 5 mm oval | Cree C5SMF-RJE-CU14QBB2 | [C5SMF-RJE-CU14QBB2CT-ND](https://www.digikey.com/en/products/detail/cree-led/C5SMF-RJE-CU14QBB2/4794049) |
| D13 | 1 | Yellow LED, 5 mm diffused, charge indicator | Kingbright WP7113SYD | [754-1739-ND](https://www.digikey.com/en/products/detail/kingbright/WP7113SYD/2184375) |
| J1 | 1 | USB-B socket, through hole | Mill-Max 897-43-004-90-000000 | [ED90064-ND](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/897-43-004-90-000000/947072) |
| SW1 | 1 | V-size snap switch, simulated roller lever | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| BT1 | 1 | LiPo pouch cell 1200 mAh with protection board | YDL Battery YDL603450 | [ydlbattery.com 603450 1200 mAh](https://ydlbattery.com/products/3-7v-1200mah-603450-lithium-polymer-battery) (not sold by DigiKey) |

Stern build (fab/stern/bom.csv), the rows that differ:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| D1-D12 | 12 | White LED, 5 mm round, 110 deg | Cree C535A-WJN-CU0W0231 | [C535A-WJN-CU0W0231-ND](https://www.digikey.com/en/products/detail/cree-led/C535A-WJN-CU0W0231/5823264) |
| R1 | 1 | 8.25 ohm 1 % metal film, 0204, 0.4 W | Vishay MBA02040C8258FCT00 | [Mouser 594-MBA02040C8258FCT](https://www.mouser.com/ProductDetail/594-MBA02040C8258FCT) (DigiKey has no 8.2 or 8.25 ohm 0204 part in stock, only 5,000-piece reels on order) |
| R2 | 1 | 8.25 ohm 1 % metal film, 0207, 0.6 W | YAGEO MF0207FTE52-8R25 | [13-MF0207FTE52-8R25CT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FTE52-8R25/9126006) |

Looked up 2026-12-19: every DigiKey row in stock at single quantities (R1 47 ohm only 55 on cut tape, R2 33 ohm 105); the two Mouser rows and the cell were not read again today. One bow board at quantity-1 prices: $10.89 at DigiKey, plus $1.66 for the green LEDs (Mouser, $0.276 each on 2026-12-12) and $2.40 for the cell, about $14.95. Stern: $12.24 at DigiKey (the twelve white LEDs at the 10-piece price) plus the cell and R1 (Mouser, price not recorded).

- Tools: fine-tip iron, flux, flush cutters, multimeter, polyimide tape, two M3 screws with nuts.
- U1 first, on the USB face: the only surface-mount part, SOT-23-5 at 0.95 mm pitch. Tack one pin, check the alignment, then the rest, with flux; a fine tip is enough.
- The axial resistors R1-R4, on the USB face, lying flat. R2 is the larger 0207 body.
- C1 and C2 on the USB face: bend their 2.0 mm leads out to the 2.5 mm holes; + to the square pad (C1 + on VBUS, C2 + on VBAT).
- The LEDs: D7-D12 on the USB face, D1-D6 on the battery face, each with its flat (cathode) toward the middle of the board, as the silkscreen shows, and the oval's wide axis horizontal. Then D13 on the USB face.
- J1 on the USB face, its front at the top edge. Then cut flush every lead under SW1's outline on the battery face and tape it, as for the JLCPCB board above.
- SW1, then the cell, as for the JLCPCB board above.
- Checks before the cell: no bridges on U1, and no short between VBUS and GND or VBAT and GND with a meter. First power-up as above; the stern build draws about 230 mA on a full cell (README, not measured).

### combined_usbc (USB-C board)

The same circuit and the same parts as combined, with build options. Builds: bow (the base, USB-C socket J2), usbb (USB-B socket J1 in place of J2), sealed (the sealed lever switch on SW1's holes) and stern (white LEDs). The spare USB-C socket J3 and the SW2 holes are fitted in no build.

#### Finishing a board assembled by JLCPCB

JLCPCB's files (fab/jlcpcb/, quote of 2026-12-14) are for the bow build only: JLCPCB fits C1, C2, D1-D14, J2, R1-R6 and R9 and U1, with the TOGIALED green C331033 in place of the Cree and the Everlight 204-10UYD yellow. It leaves off two parts:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| SW1 | 1 | V-size snap switch, simulated roller lever | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| BT1 | 1 | LiPo pouch cell 1200 mAh with protection board | YDL Battery YDL603450 | [ydlbattery.com 603450 1200 mAh](https://ydlbattery.com/products/3-7v-1200mah-603450-lithium-polymer-battery) (not sold by DigiKey) |

For the sealed build, fit the Omron D2VW-5L3-1HS ([SW1058-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1HS/368552)) as SW1 instead. Looked up 2026-12-19: both switches in stock at DigiKey. One board: $4.91 at DigiKey ($5.99 with the sealed switch), plus the cell at $2.40.

- On the battery face, cut flush D13's two leads, which JLCPCB leaves about 1-2 mm long under SW1's base, and put polyimide tape over that area.
- SW1 (lever switch): bolt it on and wire its tabs as on combined.
- Sealed switch instead: bolt it to the same two M3 holes. Join COM to SW1's pad 2 (VBAT) and NO to pad 1 (VSW) with two insulated wires of about 30 and 40 mm, leave NC unused, and coat the terminal joints, which are outside its IP67 rating.
- The cell and the first power-up as on combined, with a USB-C charger in J2.

#### Assembling a bare board

The base list is combined's bow list above, without J1, with these rows changed or added for the bow build (fab/bom.csv):

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| D13 | 1 | Yellow LED, 3 mm diffused, charge indicator | Kingbright WP710A10YD (in place of Everlight 204-10UYD/S530-A3-L) | [754-1602-ND](https://www.digikey.com/en/products/detail/kingbright/WP710A10YD/2769824) (equivalent, not yet built: the Everlight is sold only by the 3,000 reel, none in stock; the Kingbright is the BOM's own alternate, same 3 mm body, dimmer at 15 mcd) |
| J2 | 1 | USB-C socket, power only, 6 pin | GCT USB4125-GF-A-0190 | [2073-USB4125-GF-A-0190CT-ND](https://www.digikey.com/en/products/detail/gct/USB4125-GF-A-0190/14559038) |
| D14 | 1 | Schottky diode 40 V, SMA | onsemi MBRA340T3G (in place of MDD SS54) | [MBRA340T3GOSCT-ND](https://www.digikey.com/en/products/detail/onsemi/MBRA340T3G/918606) (equivalent, not yet built: the BOM's own US alternate, SMA (DO-214AC), 3 A against the charger's 0.5 A) |
| R5, R6, R9 | 3 | 5.1 kohm 1 % thick film, 0805 | Panasonic ERJ-6ENF5101V (in place of UNI-ROYAL 0805W8F5101T5E) | [P5.10KCCT-ND](https://www.digikey.com/en/products/detail/panasonic-industry/ERJ-6ENF5101V/1746513) (equivalent, not yet built: the BOM's YAGEO RC0805FR-075K1L has no cut tape in stock; same value, tolerance, size and 1/8 W) |

The other builds, the rows that differ from the bow build:

- **usbb:** leave out J2, D14, R5, R6 and R9; fit J1 (Mill-Max 897-43-004-90-000000, [ED90064-ND](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/897-43-004-90-000000/947072)) and its diode D16 (onsemi MBRA340T3G, [MBRA340T3GOSCT-ND](https://www.digikey.com/en/products/detail/onsemi/MBRA340T3G/918606), equivalent as for D14).
- **sealed:** SW1 is the Omron (now Aratas) D2VW-5L3-1HS, [SW1058-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1HS/368552).
- **stern:** D1-D12, R1 and R2 from combined's stern table above.
- **Spare socket J3, any build:** J3 (GCT USB4125-GF-A-0190), its diode D15 (MBRA340T3G) and R7, R8, R10 (5.1 kohm 0805), the same DigiKey numbers as J2, D14 and R5. Each socket has its own diode, so any of J1, J2 and J3 may be fitted together.

Looked up 2026-12-19: every DigiKey row in stock. One board at quantity-1 prices (the white LEDs at the 10-piece price), DigiKey only: bow $10.56, usbb $11.75, sealed $11.64, stern $11.91 (plus R1 from Mouser); add $1.66 for the green LEDs (Mouser) on the red/green builds and $2.40 for the cell. The J3 set adds $1.92.

- Tools: fine-tip iron, flux, magnifier, flush cutters, multimeter, polyimide tape, two M3 screws with nuts.
- U1 first, then the 0805 resistors R5, R6, R9 and the diode D14 (cathode band to the silkscreen bar), all on the USB face.
- J2 on the USB face, its body front flush with the top edge: the six tails sit in one exposed row at about 1 mm pitch, the hardest joints on the board; use flux, a fine tip and a magnifier, and check for bridges. Then solder its four shell legs from the battery face.
- The axial resistors, C1 and C2, and the LEDs as on combined. D13 is a 3 mm LED standing on end between J1 and J2 at the top edge.
- On the battery face, cut flush D13's leads (and on usbb J1's pins and shell legs) under SW1's outline and tape over them. Then SW1 (or the sealed switch, wired as above) and the cell as on combined.
- Checks and first power-up as on combined, with a USB-C charger: R5 and R6 make the charger turn VBUS on, so a C-to-C cable should charge.
