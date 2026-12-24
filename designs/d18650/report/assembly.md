## Assembly

Only the combined board is laid out. The nav board is a cost estimate only: the combined board with the parts it does not need taken off, so it has no assembly steps of its own. The stern board is a cost estimate too, priced the same way, and has no assembly steps either.

### Combined board

The same board builds as a bow light or a stern light. Nothing is fitted differently: the mode is chosen with SW1 after the cell is in (see the steps below).

#### Finishing a board assembled by JLCPCB

JLCPCB fits 129 parts, the cell holder BT1 included. These are left off:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| SW3 | 1 | Lever microswitch, power switch pressed by the lid | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| J5 | 1 | USB-B socket, through-hole | TE 292304-1 | [A31725-ND](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/292304-1/773785) |
| (J3 cap) | 1 | Jumper cap, 2.0 mm pitch, for the 8 hour jumper | Sullins SPN02SYBN-RC (equivalent, not yet built) | [S3404-ND](https://www.digikey.com/en/products/detail/sullins-connector-solutions/SPN02SYBN-RC/927356) |
| (SW3) | 2 | M3 screw and nut, to hold SW3 | Length not recorded | Not recorded |
| (BT1) | 1 | 18650 cell, fitted after delivery | Panasonic NCR18650GA | [Li-ion Wholesale](https://liionwholesale.com/products/panasonic-sanyo-ncr18650ga-flat-top-1) (DigiKey does not sell it; the cost model's source) |

Looked up 2026-12-19: SW3, J5 and the cap in stock at DigiKey. $5.10 a board at DigiKey's qty-10 prices, plus the cell, $3.94 on 2026-12-09 (not looked up again), and the screws, not priced.

- **Tools:** soldering iron, flush cutters, a screwdriver for M3, and polyimide tape if the cut pins need covering.
- **Boards from the port-face list** (`fab/jlcpcb/port_face/`, Economic assembly, DO-26) come without the 14 parts of the front (starboard face): D1–D3, D20–D23, D33, C3, U2, TH1, SW1, J3 and BT1. Fit these before J5 and SW3; the parts are in the bare-board table below and in the kit `d18650_port_face_only_finish`. D1–D3 (thermal pad) and D20–D23 need hot air or a hotplate, with care for the parts already on the back: do them first. Large pad = cathode on the white LEDs; D33 as for a bare board. J3's pins point toward the bottom edge. BT1 goes last of these, + end at the top.
- **J5 first.** It goes on the back (port face, B.Cu) between the two USB-C sockets. Solder it, then cut its pins flush on the front, because SW3 sits over them. On RowKraft the switch wore through the mask on cut pins (RR-4); that design used polyimide tape over them.
- **SW3 next.** The body goes on the front (starboard face, F.Cu), held by two M3 screws and nuts; its footprint pads are on the back. Bend the tabs to the COM (pad 2) and NO (pad 1) pads and solder them. The NC contact is not used.
- **USB-C shell legs (DF-6).** The order asks JLCPCB to solder the four shell legs of J1 and J2 by hand from the front, so the plated slots fill. It is not in the quote and not confirmed. If the slots are not filled, solder them. J2's legs come up 0.5 to 0.8 mm from SW1's body (AG-211): keep the iron off the switch.
- **8 hour jumper J3.** Put the cap on the 4HR end (full brightness), which is also where it is stored. Use 8HR only for boats under 12 m. With no cap the light runs at full brightness.
- **Cell.** Insert it with + at the top, at the board's + silkscreen. The holder takes the cell either way round, so check the mark. A reversed cell lights D33.
- **If the light does not start** after a new cell, connect USB once. Whether the protector starts without USB when a cell is fitted is one of the bench checks (DO-5).
- **Choose bow or stern.** With the lid off, hold the lever of SW3 down to see the light and press SW1. A fitted cell starts as a bow light. The choice is lost on a cell change or a protection trip, so check a stern light after each cell change.
- **First power-up.** Measure the cell current with the lever held down: about {{kf.nav.cell_current_mA}} mA in bow (nav) mode and {{kf.stern.cell_current_mA}} mA in stern mode, about {{kf.nav_8h.cell_current_mA}} mA in nav mode with the cap on 8HR (modelled, not measured). Plug in USB: D31 (red) lights while charging, D32 (green) when full. The light should cut off at about 3.07–3.09 V at the cell; after a cut-off the lid must come off to reset it. Standby with the lid off is about 8.6 µA.
- **Bench checks still to do on the first boards (DO-5):** stern-to-nav mode change, cell insertion without USB, TPS61165 regulation at a 3.0–3.3 V cell, the sense-resistor trim (1.79 Ω red, 3.04 Ω green), current and run time with the 8 hour jumper, charge end voltage and both charge LEDs, VBUS at plug-in, the green colour and a reversed cell.
- Conformal coating is not included (about $38 for 10 boards at JLCPCB, not ordered).

#### Assembling a bare board

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| BT1 | 1 | 18650 cell holder | MYOUNG BH-18650-B1BA002 | [LCSC C2988620](https://www.lcsc.com/product-detail/C2988620.html) (DigiKey does not sell it; chosen for the fit in the tube) (no US source found: no US distributor stocks it, and other holders have other pads and may not fit the tube) |
| C1, C2, C4, C7 | 4 | 10 µF 25 V X5R 0805 | Murata GRM21BR61E106KA73L (equivalent, not yet built; Samsung CL21A106KAYNNNE out of stock) | [490-5523-1-ND](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61E106KA73L/2334874) |
| C3, C10, C11, C13, C15, C18, C19 | 7 | 100 nF 50 V X7R 0805 | YAGEO CC0805KRX7R9BB104 | [311-1140-1-ND](https://www.digikey.com/en/products/detail/yageo/CC0805KRX7R9BB104/302874) |
| C5, C8 | 2 | 2.2 µF 50 V X5R 0805 | Samsung CL21A225KBFNNNE (equivalent, not yet built; CL21A225KBQNNNE not stocked) | [1276-6702-1-ND](https://www.digikey.com/en/products/detail/samsung-electro-mechanics/CL21A225KBFNNNE/5961186) |
| C25, C26 | 2 | 220 pF 50 V X7R 0805 | YAGEO CC0805KRX7R9BB221 | [311-1123-1-ND](https://www.digikey.com/en/products/detail/yageo/CC0805KRX7R9BB221/302857) |
| C6, C9 | 2 | 220 nF 50 V X7R 0805 | Murata GCM21BR71H224KA37L (equivalent, not yet built; Samsung CL21B224KBFNNNE out of stock) | [490-4970-1-ND](https://www.digikey.com/en/products/detail/murata-electronics/GCM21BR71H224KA37L/1765218) |
| C27 | 1 | 1 µF 50 V X7R 0805 | YAGEO CC0805KKX7R9BB105 (equivalent, not yet built; Samsung CL21B105KBFNNNE out of stock) | [311-1886-1-ND](https://www.digikey.com/en/products/detail/yageo/CC0805KKX7R9BB105/5195292) |
| C14, C21, C22, C23, C24 | 5 | 22 µF 16 V X5R 0805 | Murata GRM219R61C226ME15K (equivalent, not yet built; Samsung CL21A226MOQNNNE out of stock) | [490-GRM219R61C226ME15KCT-ND](https://www.digikey.com/en/products/detail/murata-electronics/GRM219R61C226ME15K/11618740) |
| D1–D3 | 3 | Green LED, OSLON, starboard | ams OSRAM LV CRBP.01-KXLY-AD-Q525-350-R18 | [475-LVCRBP.01-KXLY-AD-Q525-350-R18CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/LV-CRBP-01-KXLY-AD-Q525-350-R18/17629059) |
| D4–D9, D12–D17, D31, D33 | 14 | Red LED 2835, port, charging and reversed-cell | ams OSRAM GR JTLPS1.23-G7H4-45-1-150-R33 (equivalent, not yet built; the board was designed for TUOZHAN S2-2835SRTA-150mA) | [475-GRJTLPS1.23-G7H4-45-1-150-R33CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/GR-JTLPS1-23-G7H4-45-1-150-R33/16820467) |
| D20–D27 | 8 | White LED 2835, 3000 K | ams OSRAM GW JTLPS1.EM-KKLL-XX57-1-150-R33 (DigiKey lists it as obsolete) | [475-GWJTLPS1.EM-KKLL-XX57-1-150-R33CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/GW-JTLPS1-EM-KKLL-XX57-1-150-R33/13680930) |
| D28, D29, D37 | 3 | Schottky 40 V 5 A, SMA | Slkormicro SS54 (equivalent, not yet built; the BOM has MDD SS54) | [5399-SS54CT-ND](https://www.digikey.com/en/products/detail/shenzhen-slkormicro-semicon-co-ltd/SS54/21853075) |
| D30 | 1 | Surge diode 5 V, SOD-123FL | MCC SMF5.0A-TP (equivalent, not yet built) | [SMF5.0A-TPMSCT-ND](https://www.digikey.com/en/products/detail/mcc-micro-commercial-components/SMF5-0A-TP/2268353) |
| D32 | 1 | Green LED 3528, charged | Kingbright AA3528ZGS (equivalent, not yet built; the board was designed for TOGIALED TJ-S3528UG6W9TLC2G-A5) | [754-1515-1-ND](https://www.digikey.com/en/products/detail/kingbright/AA3528ZGS/2440528) |
| D34–D36 | 3 | Schottky 60 V 1 A, SOD-123F | SMC Diode Solutions DSS16U (equivalent, not yet built; the BOM has DSK16) | [1655-DSS16UCT-ND](https://www.digikey.com/en/products/detail/smc-diode-solutions/DSS16U/8341861) |
| D38 | 1 | Schottky 40 V 350 mA, SOD-323 | MCC SD103AWS-TP | [SD103AWSTPMSCT-ND](https://www.digikey.com/en/products/detail/mcc-micro-commercial-components/SD103AWS-TP/717306) |
| J1, J2 | 2 | USB-C socket | Amphenol 12401598E4#2A | [12401598E4#2ACT-ND](https://www.digikey.com/en/products/detail/amphenol-cs-commercial-products/12401598E4-2A/6051823) |
| J3 | 1 | 3-pin header, 2.0 mm, right-angle SMD | Harwin M22-5330305 (equivalent, not yet built; the board was designed for XKB X4611WRS-03I-C40D28) | [952-3346-ND](https://www.digikey.com/en/products/detail/harwin-inc/M22-5330305/3921964) |
| (J3 cap) | 1 | Jumper cap, 2.0 mm | Sullins SPN02SYBN-RC (equivalent, not yet built) | [S3404-ND](https://www.digikey.com/en/products/detail/sullins-connector-solutions/SPN02SYBN-RC/927356) |
| J5 | 1 | USB-B socket, through-hole | TE 292304-1 | [A31725-ND](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/292304-1/773785) |
| L1, L2 | 2 | 22 µH, 5 × 5 mm, Isat 1.6 A | Bourns SRN5040-220M (equivalent, not yet built; the BOM has FNR5040S220MT) | [SRN5040-220MCT-ND](https://www.digikey.com/en/products/detail/bourns-inc/SRN5040-220M/4867717) |
| L3 | 1 | 1 µH, 5 × 5 mm, 12 mΩ | Bourns SRN5040TA-1R0M (equivalent, not yet built; the BOM has YNR5040-1R0N) | [SRN5040TA-1R0MCT-ND](https://www.digikey.com/en/products/detail/bourns-inc/SRN5040TA-1R0M/9653870) |
| Q1, Q3, Q7–Q10 | 6 | N-MOSFET, SOT-23 | AOS AO3400A | [785-1000-1-ND](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3400A/1855772) |
| Q2, Q6 | 2 | P-MOSFET, SOT-23 | AOS AO3401A | [785-1001-1-ND](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3401A/1855773) |
| Q4, Q5 | 2 | N-MOSFET, SOT-23 | AOS AO3422 | [785-1015-1-ND](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3422/1855787) |
| R1–R4, R24, R39–R41 | 8 | 5.1k 1% 0805 | Stackpole RMCF0805FT5K10 (equivalent, not yet built; the BOM has UNI-ROYAL) | [RMCF0805FT5K10CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT5K10/1760394) |
| R5, R20, R21, R23, R25–R27, R31, R33, R44, R45 | 11 | 100k 1% 0805 | Stackpole RMCF0805FT100K (equivalent, not yet built) | [RMCF0805FT100KCT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT100K/1760712) |
| R6–R8, R36–R38 | 6 | 470R 1% 0805 | YAGEO RC0805FR-07470RL (equivalent, not yet built) | [311-470CRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07470RL/727976) |
| R10, R30 | 2 | 1M 1% 0805 | YAGEO RC0805FR-071ML (equivalent, not yet built) | [311-1.00MCRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071ML/727445) |
| R11, R29, R47 | 3 | 1k 1% 0805 | YAGEO RC0805FR-071KL (equivalent, not yet built) | [311-1.00KCRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071KL/727444) |
| R12, R13, R18, R19, R34, R35, R43 | 7 | 10R 1% 0805 | YAGEO RC0805FR-0710RL (equivalent, not yet built) | [311-10.0CRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710RL/727534) |
| R46 | 1 | 220R 1% 0805 | YAGEO RC0805FR-07220RL (equivalent, not yet built) | [311-220CRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07220RL/727741) |
| R28 | 1 | 2R2 1% 0805 | YAGEO RC0805FR-072R2L (equivalent, not yet built) | [311-2.20CRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-072R2L/727675) |
| R9, R14, R16 | 3 | 5R1 1% 0805 | YAGEO RC0805FR-075R1L (equivalent, not yet built) | [YAG3373CT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-075R1L/5919046) |
| R15, R17, R42 | 3 | 7R5 1% 0805 | YAGEO RC0805FR-077R5L (equivalent, not yet built) | [311-7.50CRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-077R5L/728115) |
| R32 | 1 | 0R5 1% 0805 | YAGEO RL0805FR-070R5L (equivalent, not yet built; the BOM has FRL0805FR500TS) | [311-.50SCT-ND](https://www.digikey.com/en/products/detail/yageo/RL0805FR-070R5L/1037132) |
| SW1 | 1 | Push button, bow/stern | C&K KSC641J LFS | [108-KSC641JLFSCT-ND](https://www.digikey.com/en/products/detail/littelfuse-c-k/KSC641J-LFS/1003852) |
| SW3 | 1 | Lever microswitch | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| (SW3) | 2 | M3 screw and nut | Length not recorded | Not recorded |
| TH1 | 1 | NTC 100k, B 3950, 1%, 0805 | Kamaya JSNC104F395FABXH (equivalent, not yet built; the BOM has HNTC0805-104F3950FB) | [2315-JSNC104F395FABXHCT-ND](https://www.digikey.com/en/products/detail/kamaya-inc/JSNC104F395FABXH/25863604) |
| U1 | 1 | IP2312U charger, SOP-8 with exposed pad | Injoinic IP2312U | [LCSC C605432](https://www.lcsc.com/product-detail/C605432.html) (DigiKey does not sell it) (no US source found: no US distributor listing) |
| U2 | 1 | XB5352A cell protector, SOT-23-5 | XySemi XB5352A | [LCSC C154943](https://www.lcsc.com/product-detail/C154943.html) (DigiKey does not sell it) (no US source found: no US distributor listing) |
| U3, U4 | 2 | TPS61165 LED driver, SOT-23-6 | TI TPS61165DBVR | [296-27597-1-ND](https://www.digikey.com/en/products/detail/texas-instruments/TPS61165DBVR/2340764) |
| U5 | 1 | 74HC14 Schmitt inverters, SOIC-14 | Nexperia 74HC14D,653 | [1727-2783-1-ND](https://www.digikey.com/en/products/detail/nexperia-usa-inc/74HC14D-653/763005) |
| U6 | 1 | D flip-flop, VSSOP-8 0.5 mm | Nexperia 74LVC1G74DC,125 (equivalent, not yet built; the BOM has AiP74LVC1G74YA8.TR) | [1727-4029-1-ND](https://www.digikey.com/en/products/detail/nexperia-usa-inc/74LVC1G74DC-125/1231484) |
| U9 | 1 | Voltage detector 3.0 V, SOT-23 | Torex XC61CN3002MR-G (equivalent, not yet built; the BOM has SSP61CN3002MR; the Torex part was the first choice, same pads) | [893-1034-1-ND](https://www.digikey.com/en/products/detail/torex-semiconductor-ltd/XC61CN3002MR-G/2138078) |
| (BT1) | 1 | 18650 cell | Panasonic NCR18650GA | [Li-ion Wholesale](https://liionwholesale.com/products/panasonic-sanyo-ncr18650ga-flat-top-1) (DigiKey does not sell it) |

Looked up again 2026-12-21: every DigiKey row in stock; TPS61165DBVR had only 85, and the Murata capacitor is ordered as ...ME15K, 4,328 in stock, because ...ME15L, listed with the same values and size, was down to 4. $33.21 a board at DigiKey's qty-10 prices, without the three LCSC rows that have no US source (BT1, U1, U2; prices not looked up), the cell ($3.94) and the screws. FID1–FID6 and TP1–TP4 are copper only.

The three equivalents are not yet built. The OSRAM red (620 nm, 2.2 V at 150 mA, 200 mA maximum) has its large pad as the anode, as on the board's reversed footprint; its own package mark was not compared with the TUOZHAN corner mark, so place it by the pads, not the mark. The TPS61165 sets the port string's current, so only the brightness changes there; D31 and D33 run from resistors, so their current and brightness will differ a little. The Kingbright green is 525 nm and 120° like the TOGIALED part, but rated 600 mcd at 20 mA against 1000 to 2000 mcd, with 3.3 V typical forward voltage, so D32 will be dimmer; its pads and cathode mark were not compared with the footprint, which already warns to check the green's orientation at assembly. The Harwin header is an unshrouded 2.0 mm right-angle SMD strip that takes the jumper cap; its pad size and how far its pins reach past the edge were not compared with the XKB footprint.

- **Tools:** fine-tip iron, flux, solder paste, tweezers, a hot-air station or hotplate, a magnifier or microscope, and flush cutters.
- **Back (port face) first.** It has most of the parts. Paste and reflow it, or solder by hand in this order.
- **U6 first** (VSSOP-8, 0.5 mm pitch): the hardest part to hand-solder. Use flux and a fine tip, or paste and hot air, and check for bridges before fitting anything near it.
- **U1** (IP2312U): the exposed pad needs hot air or a hotplate.
- **Other ICs and SOT parts:** U2, U3, U4, U5, U9, then Q1–Q10.
- **0805 resistors and capacitors**, then TH1.
- **Diodes:** D28, D29, D37 (SMA), D30, D34–D36, D38. Check the cathode band against the board mark.
- **LEDs.** The corner mark on the TUOZHAN red LEDs (D4–D9, D12–D17, D31, D33) is the anode (with the OSRAM equivalent, go by its large pad, the anode); the board's dot marks the cathode (DF-7). On the white LEDs the large pad is the cathode. The green OSLON LEDs (D1–D3) have a thermal pad: use hot air or a hotplate.
- **Inductors** L1–L3.
- **USB-C sockets J1, J2:** a second contact row sits under the body, so use paste and hot air. Then solder the four shell legs of each from the front so the slots fill (DF-6).
- **Front (starboard face):** the green and white LEDs there, SW1, J3 (pins toward the bottom edge), then BT1 last of the SMD parts, + end at the top.
- **Then J5 and SW3**, as in the finishing steps above.
- **Checks before the cell.** Look for bridges on U6, U1 and the USB-C pins. With a meter, check for no short between TP1 (VBAT), TP2 (VLED), TP3 (VBUS) and TP4 (GND).
- **First power-up.** Connect USB first and check VBUS at TP3 against TP4; then fit the cell and do the first power-up checks above.
