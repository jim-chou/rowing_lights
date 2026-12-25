## Assembly

Two boards are still active: combined (USB-B) and its variant combined_usbc (USB-C). combined is through-hole except for the charger U1 (SOT-23-5). combined_usbc has a through-hole and a surface-mount footprint for most small parts: JLCPCB's parts list is the surface-mount build, and the steps for a bare board below are for the through-hole one, whose only surface-mount parts are U1 and J2's tails. Neither board has been built, so none of the steps below has been tried on a real board. The USB face is F.Cu (red LEDs, the charger, the sockets); the battery face is B.Cu (green LEDs, the switch, the cell).

Shared by every through-hole build of both boards: C1 and C2, R3, R4 and U1. The builds differ only in the LEDs with R1 and R2 (bow or stern), the socket and its own parts, and the switch.

### combined (USB-B)

Builds: bow (the base list below), stern (white LEDs) and jlcpcb (the bow light as JLCPCB delivers it).

#### Finishing a board assembled by JLCPCB

JLCPCB fits C1, C2, D1-D13, R1-R4 and U1 (fab/jlcpcb/bom.csv, quote of 2026-12-24). Its green LEDs are the TOGIALED straw-hat C331033, not the Cree of the hand-built bow, and D13 is an Everlight 333-2UYD. It leaves off three parts:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| J1 | 1 | USB-B socket, through hole, stainless shell | Mill-Max 897-43-004-90-000000 | [ED90064-ND](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/897-43-004-90-000000/947072) |
| SW1 | 1 | V-size snap switch, simulated roller lever, silver contacts | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| BT1 | 1 | LiPo pouch cell 3.7 V 1000 mAh with protection circuit | TinyCircuits ASR00012 (equivalent, not yet built; the board was designed for YDL Battery YDL603450) | [1832-1053-ND](https://www.digikey.com/en/products/detail/tinycircuits/ASR00012/9808769) |

Looked up 2026-12-19: J1 and SW1 in stock at DigiKey. One board at quantity-1 prices: $7.07 at DigiKey, plus the cell at $9.95 (148 in stock).

The cell is an equivalent, not yet built: YDL ships from China. The TinyCircuits cell is 50.8 x 33.5 x 5.9 mm, inside the 6.0 x 34 mm section of the design's size rule for the cell and 0.8 mm over its 50 mm length (the YDL cell is up to 2 mm over), with a protection circuit included. It holds 1000 mAh, the rule's minimum, so the bow build runs about 15.6 hours instead of 18.7. Not checked: its protection circuit's cut-off voltages and its maximum charge current, which must allow the charger's 500 mA (0.5 C for this cell). Its lead is about 40 mm with a JST SH plug.

- Tools: soldering iron, flush cutters, multimeter, polyimide tape, two M3 screws with nuts for SW1 (length not recorded; the original used pan-head screws with the nuts on the USB face).
- Solder J1 on the USB face, its body front at the top edge.
- On the battery face, cut flush J1's four pins and two shell legs where they come through under SW1's base, and put polyimide tape over that area. On the original the switch wore the mask through to copper on uncut pins.
- Bolt SW1 to the battery face through its two M3 holes. Its 0.187 in tabs do not go through the board: solder a short straight wire (a cut-off lead) along each tab and pass it through the tab's pad hole. Pad 2 is VBAT, pad 1 is VSW (the LEDs). NC is not used, but it is live when the light is off: cut it short or sleeve it.
- Cut the cell's plug (PH 2.0 on the YDL cell, SH on the TinyCircuits cell) off one lead at a time, and find + with a meter: the seller sells both polarities. Solder + to BT1's + pad (VBAT) and - to GND, with the cell on the battery face. How the cell is held down on this board is not recorded (the original used a wire strap across it).
- First power-up: plug in USB. D13 (yellow) lights while the cell charges and goes out when it is full; the charge current is set to about 500 mA by R4 and the cell ends at 4.2 V. With the lever pressed, as the closed lid presses it, the LEDs light, and with it released they are off (the switch is wired COM to NO); on a full cell the bow light draws about 87 mA (modelled, sim/runtime_model.py, not measured).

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
| D1-D6 | 6 | Green LED, 5 mm oval, tight brightness bin | Cree C5SMF-GJE-CW34Q7T2 | [Mouser 941-C5SMFGJECW34Q7T2](https://www.mouser.com/ProductDetail/Cree-LED/C5SMF-GJE-CW34Q7T2?qs=1sbE9T7hb3YrtSGCczBEsw%3D%3D) (none in stock at DigiKey; the brighter bin it does stock needs R1 changed to 62 ohm too, see below the tables) |
| D7-D12 | 6 | Red LED, 5 mm oval | Cree C5SMF-RJE-CU14QBB2 | [C5SMF-RJE-CU14QBB2CT-ND](https://www.digikey.com/en/products/detail/cree-led/C5SMF-RJE-CU14QBB2/4794049) |
| D13 | 1 | Yellow LED, 5 mm diffused, charge indicator | Kingbright WP7113SYD | [754-1739-ND](https://www.digikey.com/en/products/detail/kingbright/WP7113SYD/2184375) |
| J1 | 1 | USB-B socket, through hole | Mill-Max 897-43-004-90-000000 | [ED90064-ND](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/897-43-004-90-000000/947072) |
| SW1 | 1 | V-size snap switch, simulated roller lever | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| BT1 | 1 | LiPo pouch cell 1000 mAh with protection circuit | TinyCircuits ASR00012 (equivalent, not yet built; the board was designed for YDL Battery YDL603450) | [1832-1053-ND](https://www.digikey.com/en/products/detail/tinycircuits/ASR00012/9808769) |

Stern build (fab/stern/bom.csv), the rows that differ:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| D1-D12 | 12 | White LED, 5 mm round, 110 deg | Cree C535A-WJN-CU0W0231 | [C535A-WJN-CU0W0231-ND](https://www.digikey.com/en/products/detail/cree-led/C535A-WJN-CU0W0231/5823264) |
| R1 | 1 | 8.25 ohm 1 % metal film, 0207, 0.6 W | YAGEO MF0207FTE52-8R25 (equivalent, not yet built; the board was designed for Vishay MBA02040C8258FCT00, 0204) | [13-MF0207FTE52-8R25CT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FTE52-8R25/9126006) |
| R2 | 1 | 8.25 ohm 1 % metal film, 0207, 0.6 W | YAGEO MF0207FTE52-8R25 | [13-MF0207FTE52-8R25CT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FTE52-8R25/9126006) |

Looked up 2026-12-19: every DigiKey row in stock at single quantities (R1 47 ohm only 55 on cut tape, R2 33 ohm 105, the cell 148, the 8.25 ohm YAGEO resistor 4,109); the green LEDs about 2,374 in stock at Mouser at $0.23. One bow board at quantity-1 prices: $10.89 at DigiKey, plus $1.38 for the green LEDs (Mouser) and $9.95 for the cell, about $22.22. Stern: $12.40 at DigiKey (the twelve white LEDs at the 10-piece price, R1 $0.16) plus the cell, about $22.35.

Green LEDs from DigiKey instead of Mouser (looked up 2026-12-25): DigiKey has none of the listed C5SMF-GJE-CW34Q7T2, but stocks the next brighter bin, Cree C5SMF-GJE-CX14Q7T2 ([C5SMF-GJE-CX14Q7T2CT-ND](https://www.digikey.com/en/products/detail/cree-led/C5SMF-GJE-CX14Q7T2/4794039), 2,296 in stock, $0.36 each or $0.315 from 10), with the same body, height, colour and beam. It needs a 62 ohm ballast in place of the 47 ohm one: R1, Vishay MBA02040C6209FC100 ([BC3543CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C6209FC100/5059433), 434 in stock, $0.71). The two then give about 5.1 cd a side at 3.7 V, against the red's 5.3 (calculated, not measured). Change both or neither: this LED with 47 ohm is about 19 % brighter than the listed one, and the listed LED with 62 ohm is dimmer than the red.

The stern's R1 is an equivalent, not yet built: no 8.25 ohm 0204 resistor was in stock at DigiKey (Vishay's MBA02040C8258 in every packing, none), and the Mouser listing could not be confirmed; a Vishay notice on Mouser's site says the MBA line is being discontinued. The YAGEO part is R2's, the same value and tolerance, in the larger 0207 body (2.4 x 6.3 mm) on R1's 0204 footprint at 7.62 mm pitch, as R2 sits. Not checked: room around R1 for the larger body; its silkscreen outline is smaller than the body. The cell row is the same TinyCircuits equivalent as in the table above.

- Tools: fine-tip iron, flux, flush cutters, multimeter, polyimide tape, two M3 screws with nuts.
- U1 first, on the USB face: the only surface-mount part, SOT-23-5 at 0.95 mm pitch. Tack one pin, check the alignment, then the rest, with flux; a fine tip is enough.
- The axial resistors R1-R4, on the USB face, lying flat. R2 is the larger 0207 body.
- C1 and C2 on the USB face: bend their 2.0 mm leads out to the 2.5 mm holes; + to the square pad (C1 + on VBUS, C2 + on VBAT).
- The LEDs: D7-D12 on the USB face, D1-D6 on the battery face, each with its flat (cathode) toward the middle of the board, as the silkscreen shows, and the oval's wide axis horizontal. Then D13 on the USB face.
- J1 on the USB face, its front at the top edge. Then cut flush every lead under SW1's outline on the battery face and tape it, as for the JLCPCB board above.
- SW1, then the cell, as for the JLCPCB board above.
- Checks before the cell: no bridges on U1, and no short between VBUS and GND or VBAT and GND with a meter. First power-up as above; the stern build draws about 230 mA on a full cell (README, not measured).

### combined_usbc (USB-C board)

The same circuit and the same parts as combined, with build options. Builds: bow (the base, USB-C socket J2), usbb (USB-B socket J1 in place of J2), sealed (the sealed lever switch on SW1's holes), sealed_leads (the same switch with molded leads) and stern (white LEDs). The spare USB-C socket J3 and the SW2 holes are fitted in no build.

#### Finishing a board assembled by JLCPCB

JLCPCB's files (fab/jlcpcb/, quote of 2026-12-24) are the surface-mount bow build: JLCPCB fits U1, J2, the LEDs D1-D12 (green: TOGIALED C331033 in place of the Cree), the charge LED D113 (KENTO KT-0805Y, 0805), C101, C102, R101-R104, R5-R10 and D14-D16. R7, R8, R10, D15 and D16 serve the sockets J1 and J3, which are left empty and can be soldered in later. Two shorter lists leave off D1-D12, R101 and R102, to be soldered in by hand for a bow or a stern light: fab/jlcpcb/ledless/, and ledless_j1j3/ with J1 and J3 fitted. A third, fab/jlcpcb/greens_by_hand/ (quote of 2026-12-23), leaves off only the green LEDs D1-D6, for a bow light. The full list leaves off two parts:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| SW1 | 1 | V-size snap switch, simulated roller lever | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| BT1 | 1 | LiPo pouch cell 1000 mAh with protection circuit | TinyCircuits ASR00012 (equivalent, not yet built; the board was designed for YDL Battery YDL603450) | [1832-1053-ND](https://www.digikey.com/en/products/detail/tinycircuits/ASR00012/9808769) |

For the sealed build, fit the Omron D2VW-5L3-1HS ([SW1058-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1HS/368552)) as SW1 instead. Looked up 2026-12-19: both switches in stock at DigiKey. For the sealed_leads build, fit the Omron D2VW-5L3-1MS ([SW1172-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1MS/368553)), looked up 2026-12-25 and in stock. One board: $4.91 at DigiKey ($5.99 with the sealed switch, $19.94 with the one with molded leads), plus the cell at $9.95 (the TinyCircuits equivalent described for combined above).

A board made from the third short list (greens_by_hand) needs only the six green LEDs D1-D6 of the table below soldered in by hand, as well as SW1 and BT1. JLCPCB has fitted the red LEDs D7-D12 and both ballasts, so it is a bow light only. Its green ballast R101 is 47 ohm, so use the green LED listed below. DigiKey's C5SMF-GJE-CX14Q7T2 fits too, but needs R101 replaced by 62 ohm, 1206, 0.5 W: YAGEO AC1206FR-7W62RL ([13-AC1206FR-7W62RLCT-ND](https://www.digikey.com/en/products/detail/yageo/AC1206FR-7W62RL/17015575)); with 47 ohm the green side is about 19 % brighter than intended.

A board made from one of the two shorter lists (ledless, ledless_j1j3) also needs its LEDs and their two ballast resistors, soldered in by hand in the through-hole positions. Buy the set for the end of the boat the board will serve; the parts are the ones in combined's tables above:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| D1-D6 | 6 | Bow: green LED, 5 mm oval, tight brightness bin | Cree C5SMF-GJE-CW34Q7T2 | [Mouser 941-C5SMFGJECW34Q7T2](https://www.mouser.com/ProductDetail/Cree-LED/C5SMF-GJE-CW34Q7T2?qs=1sbE9T7hb3YrtSGCczBEsw%3D%3D) |
| D7-D12 | 6 | Bow: red LED, 5 mm oval | Cree C5SMF-RJE-CU14QBB2 | [C5SMF-RJE-CU14QBB2CT-ND](https://www.digikey.com/en/products/detail/cree-led/C5SMF-RJE-CU14QBB2/4794049) |
| R1 | 1 | Bow: 47 ohm 1 % metal film, 0204, 0.4 W | Vishay MBA02040C4709FCT00 | [BC3277CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C4709FCT00/5062695) |
| R2 | 1 | Bow: 33 ohm 1 % metal film, 0207, 0.6 W | YAGEO MF0207FTE52-33R | [13-MF0207FTE52-33RCT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FTE52-33R/9125693) |
| D1-D12 | 12 | Stern: white LED, 5 mm round, 110 deg | Cree C535A-WJN-CU0W0231 | [C535A-WJN-CU0W0231-ND](https://www.digikey.com/en/products/detail/cree-led/C535A-WJN-CU0W0231/5823264) |
| R1, R2 | 2 | Stern: 8.25 ohm 1 % metal film, 0207, 0.6 W | YAGEO MF0207FTE52-8R25 | [13-MF0207FTE52-8R25CT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FTE52-8R25/9126006) |

- Nothing needs cutting under SW1's base: the charge LED D113 is surface-mount. If J1 is fitted, cut its pins and shell legs flush there and cover them with polyimide tape.
- SW1 (lever switch): bolt it on and wire its tabs as on combined.
- Sealed switch (D2VW-5L3-1HS): it bolts to the same two M3 holes and its lever sits where the V-154's does, but its body is 5.2 mm longer at the terminal end and its terminals stick out a further 8.4 mm, far enough to hit the tube wall. Before bolting it on: (1) Find the terminals with a meter: COM and NO connect only while the lever is pressed. Cut COM and NO to 5 mm from the body. Cut NC to about 2 mm and sleeve it. (2) Solder an insulated wire to each of SW1's pads first, because pad 1 ends up under the terminals. Then solder the wires flat along the terminals (the cut goes through their wire holes), with nothing past the ends: pad 1 (VSW) to COM, pad 2 (VBAT) to NO. This way round, NC is dead when the light is off. (3) Coat the joints, which are outside the IP67 rating. Bolt the switch on and check that the terminals clear the tube wall before fitting the cell. (4) If the spare USB-C socket J3 is fitted, first cut its shell legs flush on the battery face and tape over them: they come through under the switch and its terminals. These lengths are worked out from the datasheet drawings and the tube measurements, not tried on a real switch.
- Sealed switch with molded leads (D2VW-5L3-1MS): the same body, holes and lever as the D2VW-5L3-1HS, with three 300 mm leads molded into the terminal end in place of terminals. Never cut or strip at the switch, which would break the seal. (1) Check the leads with a meter: black (COM) and blue (NO) connect only while the lever is pressed; red is NC. (2) Hold the switch in place on the board. A molded collar reaches about 3 mm past the body and leaves about 3.3 to 4.8 mm to the tube wall, so the leads must turn at once; work out their lengths that way. Cut red short and sleeve its end. (3) Take the switch off and solder the leads to SW1's pads, because the collar ends up over pad 1: black to pad 1 (VSW), blue to pad 2 (VBAT). This way round, NC is dead when the light is off. Coat the joints. (4) Bolt the switch on, check that the leads do not press on the lever, and slide the board into the tube before fitting the cell: it must go in without squeezing the leads. J3, if fitted, needs its shell legs cut and taped as for the other sealed switch. None of this has been tried on a real switch, and the collar is scaled from the datasheet drawing: buy one and check it before buying more.
- On a board made from the shorter ledless parts list, check J2's four shell legs and top them up with solder from the battery face: that quote has no hand-soldering line.
- The cell and the first power-up as on combined, with a USB-C charger in J2. On this build the charge LED is D113 with resistor R103 (D13 and R3 on combined), and R104 sets the charge current (R4 on combined).

#### Assembling a bare board

The base list is combined's bow list above, without J1, with these rows changed or added for the bow build (fab/bom.csv):

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| D13 | 1 | Yellow LED, 3 mm diffused, charge indicator | Kingbright WP710A10YD (in place of Everlight 204-10UYD/S530-A3-L) | [754-1602-ND](https://www.digikey.com/en/products/detail/kingbright/WP710A10YD/2769824) (equivalent, not yet built: the Everlight is sold only by the 3,000 reel, none in stock; the Kingbright is the BOM's own alternate, same 3 mm body, dimmer at 15 mcd) |
| J2 | 1 | USB-C socket, power only, 6 pin | GCT USB4125-GF-A-0190 | [2073-USB4125-GF-A-0190CT-ND](https://www.digikey.com/en/products/detail/gct/USB4125-GF-A-0190/14559038) |
| D114 | 1 | Schottky diode 1 A 40 V, DO-41 axial | Vishay SB140-E3/54 | [SB140-E3/54GICT-ND](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/SB140-E3-54/604910) (the BOM's own part) |
| R105, R106, R109 | 3 | 5.1 kohm 1 % metal film, axial 0204 | Vishay MBA02040C5101FCT00 (in place of UNI-ROYAL MFR0W8F5101A50) | [BC3294CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C5101FCT00/6138738) (equivalent, not yet built: the BOM's own US alternate, 1.6 x 3.6 mm body, 0.4 W) |

The other builds, the rows that differ from the bow build:

- **usbb:** leave out J2, D114, R105, R106 and R109; fit J1 (Mill-Max 897-43-004-90-000000, [ED90064-ND](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/897-43-004-90-000000/947072)) and its diode D116 (Vishay SB140-E3/54, [SB140-E3/54GICT-ND](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/SB140-E3-54/604910), as D114).
- **sealed:** SW1 is the Omron (now Aratas) D2VW-5L3-1HS, [SW1058-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1HS/368552).
- **sealed_leads:** SW1 is the Omron (now Aratas) D2VW-5L3-1MS, [SW1172-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1MS/368553).
- **stern:** D1-D12, R1 and R2 from combined's stern table above.
- **Spare socket J3, any build:** J3 (GCT USB4125-GF-A-0190), its diode D115 (SB140-E3/54) and R107, R108, R110 (5.1 kohm axial), the same DigiKey numbers as J2, D114 and R105. Each socket has its own diode, so any of J1, J2 and J3 may be fitted together.

Looked up 2026-12-19, and the diode and the 5.1 kohm resistors on 2026-12-21: every DigiKey row in stock. One board at quantity-1 prices (the white LEDs at the 10-piece price), DigiKey only: bow $10.65, usbb $11.51, sealed $11.73, sealed_leads $25.68 (its switch looked up 2026-12-25), stern $12.16 (with R1, the YAGEO equivalent described for combined); add $1.38 for the green LEDs (Mouser) on the red/green builds and $9.95 for the cell. The J3 set adds $2.01.

- Tools: fine-tip iron, flux, magnifier, flush cutters, multimeter, polyimide tape, two M3 screws with nuts.
- U1 first, on the USB face: with J2's tails, the only surface-mount joints of this build, so it needs no solder paste stencil.
- J2 on the USB face, its body front flush with the top edge: the six tails sit in one exposed row at about 1 mm pitch, the hardest joints on the board; use flux, a fine tip and a magnifier, and check for bridges. Then solder its four shell legs from the battery face.
- The axial resistors, R105, R106 and R109 among them, the diode D114 (cathode band to the silkscreen bar), C1 and C2, and the LEDs as on combined. Leave the surface-mount pads beside them (D14 to D16, R5 to R10) empty: they are for JLCPCB's build. D13 is a 3 mm LED standing on end between J1 and J2 at the top edge.
- On the battery face, cut flush what comes through under SW1's outline and tape over it: D13's leads, D114's lead nearest the switch, both leads of R107 when it is fitted, and on usbb J1's pins and shell legs and D116's lead nearest the switch. Then SW1 (or one of the sealed switches, wired as above) and the cell as on combined.
- Checks and first power-up as on combined, with a USB-C charger: R105 and R106 make the charger turn VBUS on, so a C-to-C cable should charge.
