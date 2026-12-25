## Assembly

None of the three boards has been built, so none of the steps below has been tried on a real board. The USB face (F.Cu, port) carries the red LEDs, the charger U1, the USB-C socket J2, the resistors and the diodes. The battery face (B.Cu, starboard) carries the green LEDs, on bowstern_smt also half the white ones, the cell holder BT1 and the lever switch SW1.

All three boards share the charger circuit (U1, R4, R5, R6, R15, C1, C2), the fuse F1, the clamp D55, the USB-C socket J2, the holder BT1 and the switch SW1. JLCPCB never fits BT1 or SW1, and the cell is bought separately on every board.

Shared steps for every board, whoever solders the rest:

- Tools: soldering iron with a fine tip, flux, solder wick, flush cutters, multimeter, and conformal coating for the switch joints.
- U1's exposed ground pad is soldered through a 1.6 mm plated hole. Solder the eight leads on the USB face, turn the board over, and feed solder into the hole from the battery face until it wets the pad. Unsoldered, U1 overheats and lowers its charge current. On a JLCPCB board the paste may have run into the hole: top it up the same way.
- Cut flush any leads that come through under SW1's base before SW1 goes on: J1's pins on bowstern_smt, D13's leads on bow.
- SW1 bolts flat to the battery face through its two holes. The screw size is not recorded for this design (the RowKraft board uses M3 with nuts). Its tabs do not go into the board: join them to the pads with short wires. COM goes to pad 2 (VBAT), NO to pad 1 (VSW). NC is not used, but it is live when the light is off: cut it short or sleeve it. Coat the terminal joints. The sealed switch is wired differently (next step).
- Sealed switch (D2VW-5L3-1HS): it bolts to the same two M3 holes and its lever sits where the V-154's does, but its body is 5.2 mm longer at the terminal end and its terminals stick out a further 8.4 mm, far enough to hit the tube wall. Before bolting it on: (1) Find the terminals with a meter: COM and NO connect only while the lever is pressed. Cut COM and NO to 5 mm from the body. Cut NC to about 2 mm and sleeve it. (2) Solder an insulated wire to each of SW1's pads first, because pad 1 ends up under the terminals. Then solder the wires flat along the terminals (the cut goes through their wire holes), with nothing past the ends: pad 1 (VSW) to COM, pad 2 (VBAT) to NO. This way round, NC is dead when the light is off. (3) Coat the joints, which are outside the IP67 rating. Bolt the switch on and check that the terminals clear the tube wall before fitting the cell. (4) If the spare USB-C socket J3 is fitted, first cut its shell legs flush on the battery face and tape over them: they come through under the switch and its terminals. These lengths are worked out from the datasheet drawings and the tube measurements, not tried on a real switch.
- BT1 goes on the battery face, its pins soldered on the USB face. Check first that the cell fits it: the holder's cavity length is not dimensioned.
- The cell is the Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside), or another protected 18650. Only protected cells: the board has no protection of its own. Fit it + to the holder's + end.
- First power-up: before fitting the cell, check with a meter that VBAT and GND are not shorted. Fit the cell. With SW1 off, plug in USB-C: D13 (yellow) lights while the cell charges and goes out when it is full. The charge current is set to 1 A by R4 (1.2 kohm), so a full charge takes about 5 hours. With SW1 on, the charge does not finish and D13 stays lit: switch off to charge, and charge indoors. Unplug, switch on, and check that every LED lights and the cell current is near the modelled figure given for each board below (model, +/-15 %, not measured).

### bowstern_smt

The bow or stern light, chosen by the jumper J4. It has the most complete US parts list in the repository (fab/bom.csv, DigiKey numbers of 2026-12-15, checked again below).

#### Finishing a board assembled by JLCPCB

JLCPCB fits every surface-mount part and the USB-B socket's diode D52 (quote of 2026-12-16). It leaves off four parts and the cell:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| J1 | 1 | USB-B socket, through hole, stainless shell | TE Connectivity 292304-1 | [A31725-ND](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/292304-1/773785) |
| BT1 | 1 | Holder for one protected 18650, through hole | MPD BH-18650-PC | [BH-18650-PC-ND](https://www.digikey.com/en/products/detail/mpd-memory-protection-devices/BH-18650-PC/3029216) |
| SW1 | 1 | V-size snap switch, simulated roller lever, IP40 | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| J4 cap | 1 | Jumper cap, 2.54 mm, 2 positions | Sullins QPC02SXGN-RC | [S9337-ND](https://www.digikey.com/en/products/detail/sullins-connector-solutions/QPC02SXGN-RC/2618262) |
| Cell | 1 | Protected 18650, 3350 mAh minimum, 69.1 x 18.6 mm | Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside) | [Liion Wholesale](https://liionwholesale.com/products/protected-panasonic-sanyo-ncr18650ga-button-top) (not sold by DigiKey; out of stock on 2026-12-19) |

Looked up 2026-12-19: all four DigiKey parts in stock. One board at quantity-1 prices: $9.51 at DigiKey, plus the cell at $11.99. The cell was $11.99 and out of stock at Liion Wholesale on 2026-12-19; the same shop's [protected LG MJ1, 3500 mAh 10 A, button top](https://liionwholesale.com/products/protected-mj1-18650-battery-genuine-tested-10a-3500mah-button-top-wholesale-discount) ($9.95, stock not read) is the nearest alternative, its length not checked against BT1. The sealed switch D2VW-5L3-1HS ([SW1058-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1HS/368552), $5.99, in stock) bolts to the same holes, but its terminals must be shortened and wired as in the shared steps.

- A board from the shorter one-sided list (fab/jlcpcb/usb_face/, quote of 2026-12-23) comes without the 12 LEDs of the battery face. Solder in first the six that the board's end of the boat needs: green D14-D19 for a bow light, or white D40, D42, D44, D46, D48 and D50 for a stern light. The other six positions can stay empty; fit all 12 only if the board must stay switchable by J4. The steps are under "Hand-soldering the battery-face LEDs" below: do them, and the test, before J1, BT1 and SW1 go on.
- Solder J1 on the USB face, its mouth at the top edge. On the battery face, trim its six pins flush, since they sit under SW1.
- Fit BT1, then SW1, as in the shared steps.
- Put the cap on J4. Seen from the USB face with the top edge up, the left pair (pins 2-3, marked BOW) feeds the red and green LEDs; the right pair (pins 1-2, marked STERN) feeds the white ones. No cap, no light. The cap goes on from the lid end.
- First power-up as in the shared steps. Modelled cell current on a full cell: 549 mA as a bow light, 464 mA as a stern light.

#### Hand-soldering the battery-face LEDs

Only for a board from the one-sided list. The LEDs are the green and white ones of the bare-board table below. Extra tools for this route: a hot-air station, solder paste in a syringe, tweezers, and a current-limited supply for the test.

These 2835 parts need care because most of each pad is under the body: only about 0.25 mm shows at each end. On both the green and the white LEDs the large pad is the cathode (GND). It joins the ground copper through thermal reliefs, which keep the copper from drawing off too much heat.

- If the meter's diode test can light a loose LED, use it to confirm the polarity: it lights with the black lead on the large pad.
- Put a small dot of paste on the small pad, and two small dots or a short line on the large one. Too much makes the LED float or tilt.
- Place the LED, large pad to large pad. Warm the area, then use gentle hot air until the solder melts and the LED settles. Check that it sits flat.
- Do not use a hotplate: the USB face is already populated. Each of these LEDs has another directly behind it (D7 behind D14, D28 behind D40), so keep the hot air gentle too.
- With an iron only: fine tip, flux, and both pads tinned thinly first; heat each end where the pad shows. The joint under the large pad cannot be seen, so try one board first.
- Test before going on. With the meter, check that neither SW1's pad 1 (VSW) nor the small pad of any new LED is shorted to GND. Put the cap on J4 for the board's end (BOW or STERN, as above). Set the supply to 4.0 V and 0.7 A, and connect + to SW1's pad 1 and - to BT1's pad 2 (GND). The six new LEDs and the six on the USB face that share their setting should all light.
- The LEDs are in parallel in threes, each three behind one resistor: D14-D16, D17-D19, D40/D42/D44 and D46/D48/D50. One dark LED is reversed or has an open joint; three dark together point to a short in that group. A meter's diode test on the board does not prove the green ones: its current can pass through the resistors to the red LEDs, which light at a lower voltage.
- A stencil is not worth it for these 12 joints a board. The populated face would need a support frame, a stencil made from the standard files also opens the LED positions left empty, and hot air is still needed. It starts to make sense when building from bare boards, or when fitting all 12 LEDs on many boards.

#### Assembling a bare board

Parts list as the US parts of fab/bom.csv (its Alternate column, where they differ from JLCPCB's). The charger, jumper header, diodes and fuse are other makers' parts in place of JLCPCB's, checked against their datasheets but not yet built. The LEDs, USB-C socket and holder are the same parts as in the JLCPCB build.

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| U1 | 1 | Li-ion charger 4.2 V, 1 A, ESOP-8 with exposed pad | 3PEAK TPB4056B2X-ES1R (equivalent of the TP4056, not yet built; order B2X, never B3X) | [5503-TPB4056B2X-ES1RCT-ND](https://www.digikey.com/en/products/detail/3peak/TPB4056B2X-ES1R/22228451) |
| C1 C2 | 2 | 10 uF 25 V X5R 0805 | Murata GRM21BR61E106KA73L | [490-5523-1-ND](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61E106KA73L/2334874) |
| D7-D12 | 6 | Red LED 2835, 620 nm (large pad = anode) | ams OSRAM GR JTLPS1.23-G7H4-45-1-150-R33 | [475-GRJTLPS1.23-G7H4-45-1-150-R33CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/GR-JTLPS1-23-G7H4-45-1-150-R33/16820467) |
| D14-D19 | 6 | Green LED 2835, 525 nm (large pad = cathode) | ams OSRAM GT JTLPS1.13-KKLN-25-1-150-R33 | [475-GTJTLPS1.13-KKLN-25-1-150-R33CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/GT-JTLPS1-13-KKLN-25-1-150-R33/16820475) |
| D28-D38 even, D40-D50 even | 12 | White LED 2835 (large pad = cathode) | ams OSRAM GW JTLMS1.EM-GVH3-XX57-1-60-R33 | [475-GWJTLMS1.EM-GVH3-XX57-1-60-R33CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/GW-JTLMS1-EM-GVH3-XX57-1-60-R33/13680867) |
| D13 | 1 | Yellow LED 0805, charge indicator | Lite-On LTST-C170KSKT | [160-1416-1-ND](https://www.digikey.com/en/products/detail/liteon/LTST-C170KSKT/386781) |
| D26 D27 D52 D53 | 4 | Schottky 40 V 5 A, SMA (must be SMA, not SMB or SMC) | Comchip CDBA540-HF | [641-1707-1-ND](https://www.digikey.com/en/products/detail/comchip-technology/CDBA540-HF/5226175) |
| D55 | 1 | TVS 5.0 V 400 W, SMA, unidirectional | Littelfuse SMAJ5.0A | [SMAJ5.0ALFCT-ND](https://www.digikey.com/en/products/detail/littelfuse-inc/SMAJ5-0A/762250) |
| F1 | 1 | Resettable fuse, 2 A hold, 1812 | Bel Fuse 0ZCG0200AF2B | [5923-0ZCG0200AF2BCT-ND](https://www.digikey.com/en/products/detail/bel-fuse-inc/0ZCG0200AF2B/6210545) |
| R1 R8 | 2 | 43 ohm 1% 2010 | YAGEO AC2010FK-0743RL | [13-AC2010FK-0743RLCT-ND](https://www.digikey.com/en/products/detail/yageo/AC2010FK-0743RL/5899041) |
| R2 R7 | 2 | 6.8 ohm 1% 2010 | YAGEO RC2010FK-076R8L | [13-RC2010FK-076R8LCT-ND](https://www.digikey.com/en/products/detail/yageo/RC2010FK-076R8L/5921531) |
| R9-R12 | 4 | 10 ohm 1% 2010 | Vishay Dale CRCW201010R0FKEF | [541-10.0ACCT-ND](https://www.digikey.com/en/products/detail/vishay-dale/CRCW201010R0FKEF/1173910) |
| R3 R4 | 2 | 1.2 kohm 1% 0805 | YAGEO RC0805FR-071K2L | [311-1.20KCRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071K2L/727466) |
| R5 R6 R15 | 3 | 5.1 kohm 1% 0805 | Stackpole RMCF0805FT5K10 | [RMCF0805FT5K10CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT5K10/1760394) |
| J2 | 1 | USB-C socket, 6 pins, power only | GCT USB4125-GF-A-0190 | [2073-USB4125-GF-A-0190CT-ND](https://www.digikey.com/en/products/detail/gct/USB4125-GF-A-0190/14559038) |
| J4 | 1 | 3-pin header, 2.54 mm, right angle, SMD (shorter tails than JLCPCB's part: line them up on the pads) | Harwin M20-8890345 | [952-3232-ND](https://www.digikey.com/en/products/detail/harwin-inc/M20-8890345/6565716) |
| J4 cap | 1 | Jumper cap, 2.54 mm | Sullins QPC02SXGN-RC | [S9337-ND](https://www.digikey.com/en/products/detail/sullins-connector-solutions/QPC02SXGN-RC/2618262) |
| J1 | 1 | USB-B socket, through hole, stainless shell | TE Connectivity 292304-1 | [A31725-ND](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/292304-1/773785) |
| BT1 | 1 | Holder for one protected 18650, through hole | MPD BH-18650-PC | [BH-18650-PC-ND](https://www.digikey.com/en/products/detail/mpd-memory-protection-devices/BH-18650-PC/3029216) |
| SW1 | 1 | Sealed V-size snap switch, simulated roller lever, IP67 except its terminals | Omron (now Aratas) D2VW-5L3-1HS | [SW1058-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/D2VW-5L3-1HS/368552) |
| Cell | 1 | Protected 18650, 3350 mAh minimum | Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside) | [Liion Wholesale](https://liionwholesale.com/products/protected-panasonic-sanyo-ncr18650ga-button-top) (not sold by DigiKey; out of stock on 2026-12-19) |

Looked up 2026-12-19: every DigiKey part in stock. One board at DigiKey's price for 10 of each: $17.52 (J4 at its quantity-1 price, the next break being 76), plus the cell. Section "US parts list" gives $17.26 at the prices of 2026-12-15. Not fitted: D1-D6, D20-D25, the odd-numbered D29-D51, J3, D54, R13, R14, R16.

- Solder U1 first, while the USB face is clear: eight leads at 1.27 mm pitch with an iron and flux, then the exposed pad through the hole from the battery face. No hot air is needed.
- Then the low parts on the USB face: the 0805 resistors and capacitors, D13, the 2010 resistors, F1 (1812), and the SMA diodes D26, D27, D52, D53 and D55 with their cathode bands to the footprint's bar.
- The red LEDs D7-D12 on the USB face: their large pad is the anode (OSRAM's package mark is on the anode corner).
- J2 (USB-C): the signal tails on the USB face, then its shell legs.
- J4, its pins pointing at the top edge.
- On the battery face: the green LEDs D14-D19 and the white LEDs D40-D50 (even numbers); the remaining whites D28-D38 go on the USB face. For green and white the large pad is the cathode.
- Through-hole and mechanical last: J1 (trim its pins flush on the battery face), BT1, SW1 and the J4 cap, as in "Finishing a board assembled by JLCPCB".
- Checks before the cell: no short from VBAT or from either socket's VBUS to GND.
- First power-up as in the shared steps; 549 mA (bow) and 464 mA (stern) modelled on a full cell.

### bow_smt

The surface-mount bow light, with two mode jumpers. There is no US parts list for it in the repository (no fab/bom.csv); the bare-board list below is built from fab/jlcpcb/bom.csv and today's lookups.

#### Finishing a board assembled by JLCPCB

JLCPCB fits every surface-mount part including the headers J4 and J5 (quote of 2026-12-14). It leaves off three parts and the cell. The 2.0 mm jumper caps for J4 and J5 are in no parts list of the repository; the ones below are chosen today.

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| BT1 | 1 | Holder for one protected 18650, through hole | MPD BH-18650-PC | [BH-18650-PC-ND](https://www.digikey.com/en/products/detail/mpd-memory-protection-devices/BH-18650-PC/3029216) |
| SW1 | 1 | V-size snap switch, simulated roller lever, IP40 | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| J4 J5 caps | 2 | Jumper cap, 2.00 mm, open top (chosen for the XKB header, not yet tried on it) | Sullins SPN02SYBN-RC | [S3404-ND](https://www.digikey.com/en/products/detail/sullins-connector-solutions/SPN02SYBN-RC/927356) |
| Cell | 1 | Protected 18650, 3350 mAh minimum | Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside) | [Liion Wholesale](https://liionwholesale.com/products/protected-panasonic-sanyo-ncr18650ga-button-top) (not sold by DigiKey; out of stock on 2026-12-19) |

Looked up 2026-12-19: all three DigiKey parts in stock. One board at quantity-1 prices: $8.46 at DigiKey, plus the cell at $11.99. The cell was $11.99 and out of stock at Liion Wholesale on 2026-12-19; the same shop's [protected LG MJ1, 3500 mAh 10 A, button top](https://liionwholesale.com/products/protected-mj1-18650-battery-genuine-tested-10a-3500mah-button-top-wholesale-discount) ($9.95, stock not read) is the nearest alternative, its length not checked against BT1.

- A board from the shorter one-sided list (fab/jlcpcb/usb_face/, quote of 2026-12-23) comes without the 12 green LEDs of the battery face, D1-D6 and D14-D19. Solder them in first, by the steps in "Hand-soldering the battery-face LEDs" under bowstern_smt (same footprint, large pad = cathode); here no part sits directly behind them, the test needs no jumper cap and should light all 24 LEDs, and the groups of three become two groups of six, D1-D3 with D14-D16 and D4-D6 with D17-D19. They must be the LED the ballasts were chosen for, TOGIALED TJ-S2835UG2W8TLC2G-A5 (LCSC C440448). With the ams OSRAM green of the bare-board table, R1, R8 and R10 would have to change to 24 and 12 ohm (UR-23).
- Fit BT1 and SW1 as in the shared steps. J1 is not fitted on this board, so nothing comes through under SW1.
- Set both jumpers the same. A cap on pins 1-2 of J4 (red) and J5 (green) is the 4-hour mode; a cap parked on pins 2-3 is the 8-hour mode. One cap in each position leaves red and green unmatched. Ship them parked (8-hour).
- The 4-hour mode puts about 3.7 W into the tube, against 1.9 W in the 8-hour mode: try it in a tube before relying on it in summer.
- First power-up as in the shared steps. Modelled cell current on a full cell: 451 mA in the 8-hour mode, 884 mA in the 4-hour mode.

#### Assembling a bare board

The rows marked "as bowstern_smt" are the same DigiKey parts as that board's list, in place of JLCPCB's; the others are chosen today. None of the substitutes has been built.

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| U1 | 1 | Li-ion charger 4.2 V, 1 A, ESOP-8 with exposed pad | 3PEAK TPB4056B2X-ES1R (equivalent of the TP4056, as bowstern_smt; order B2X, never B3X) | [5503-TPB4056B2X-ES1RCT-ND](https://www.digikey.com/en/products/detail/3peak/TPB4056B2X-ES1R/22228451) |
| C1 C2 | 2 | 10 uF 25 V X5R 0805 | Murata GRM21BR61E106KA73L (equivalent, as bowstern_smt) | [490-5523-1-ND](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61E106KA73L/2334874) |
| D7-D12 D20-D25 | 12 | Red LED 2835, 620 nm (large pad = anode) | ams OSRAM GR JTLPS1.23-G7H4-45-1-150-R33 | [475-GRJTLPS1.23-G7H4-45-1-150-R33CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/GR-JTLPS1-23-G7H4-45-1-150-R33/16820467) |
| D14-D19 | 6 | Green LED 2835, 525 nm (large pad = cathode); leave D1-D6 empty | ams OSRAM GT JTLPS1.13-KKLN-25-1-150-R33 (not yet built; the board was designed for twelve TOGIALED TJ-S2835UG2W8TLC2G-A5) | [475-GTJTLPS1.13-KKLN-25-1-150-R33CT-ND](https://www.digikey.com/en/products/detail/ams-osram-ag/GT-JTLPS1-13-KKLN-25-1-150-R33/16820475) |
| D13 | 1 | Yellow LED 0805, charge indicator | Lite-On LTST-C170KSKT (equivalent, as bowstern_smt) | [160-1416-1-ND](https://www.digikey.com/en/products/detail/liteon/LTST-C170KSKT/386781) |
| D26 D53 | 2 | Schottky 40 V 5 A, SMA | Comchip CDBA540-HF (equivalent of SS54, as bowstern_smt) | [641-1707-1-ND](https://www.digikey.com/en/products/detail/comchip-technology/CDBA540-HF/5226175) |
| D27 | 1 | Rectifier 1000 V 1 A, SMA (M7) | Diotec M7 (equivalent, not yet built) | [5245-M7-ND](https://www.digikey.com/en/products/detail/dcomponents/M7/30379549) |
| D55 | 1 | TVS 5.0 V 400 W, SMA, unidirectional | Littelfuse SMAJ5.0A | [SMAJ5.0ALFCT-ND](https://www.digikey.com/en/products/detail/littelfuse-inc/SMAJ5-0A/762250) |
| F1 | 1 | Resettable fuse, 2 A hold, 1812 | Bel Fuse 0ZCG0200AF2B (equivalent, as bowstern_smt) | [5923-0ZCG0200AF2BCT-ND](https://www.digikey.com/en/products/detail/bel-fuse-inc/0ZCG0200AF2B/6210545) |
| R1 R8 | 2 | 24 ohm 1% 1210, 0.5 W (5.6 ohm with the TOGIALED greens) | YAGEO RC1210FR-0724RL (not yet built) | [13-RC1210FR-0724RLCT-ND](https://www.digikey.com/en/products/detail/yageo/RC1210FR-0724RL/5919417) |
| R10 | 1 | 12 ohm 1% 1210, 0.5 W (4.7 ohm with the TOGIALED greens) | YAGEO RC1210FR-0712RL (not yet built) | [13-RC1210FR-0712RLCT-ND](https://www.digikey.com/en/products/detail/yageo/RC1210FR-0712RL/5919231) |
| R2 R7 | 2 | 3.9 ohm 1% 2010, 0.75 W | YAGEO RC2010FK-073R9L (equivalent, not yet built) | [13-RC2010FK-073R9LCT-ND](https://www.digikey.com/en/products/detail/yageo/RC2010FK-073R9L/5921353) |
| R9 | 1 | 2.7 ohm 1% 2010, 0.75 W | YAGEO RC2010FK-072R7L (equivalent, not yet built) | [13-RC2010FK-072R7LCT-ND](https://www.digikey.com/en/products/detail/yageo/RC2010FK-072R7L/5921257) |
| R3 R4 | 2 | 1.2 kohm 1% 0805 | YAGEO RC0805FR-071K2L (as bowstern_smt) | [311-1.20KCRCT-ND](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071K2L/727466) |
| R5 R6 R15 | 3 | 5.1 kohm 1% 0805 | Stackpole RMCF0805FT5K10 (as bowstern_smt) | [RMCF0805FT5K10CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT5K10/1760394) |
| J2 | 1 | USB-C socket, 6 pins, power only | GCT USB4125-GF-A-0190 | [2073-USB4125-GF-A-0190CT-ND](https://www.digikey.com/en/products/detail/gct/USB4125-GF-A-0190/14559038) |
| J4 J5 | 2 | 3-pin header, 2.0 mm, right angle, SMD | Harwin M22-5330305 (equivalent, not yet built; the board was designed for XKB X4611WRS-03I-C40D28) | [952-3346-ND](https://www.digikey.com/en/products/detail/harwin-inc/M22-5330305/3921964) |
| J4 J5 caps | 2 | Jumper cap, 2.00 mm | Sullins SPN02SYBN-RC | [S3404-ND](https://www.digikey.com/en/products/detail/sullins-connector-solutions/SPN02SYBN-RC/927356) |
| BT1 | 1 | Holder for one protected 18650, through hole | MPD BH-18650-PC | [BH-18650-PC-ND](https://www.digikey.com/en/products/detail/mpd-memory-protection-devices/BH-18650-PC/3029216) |
| SW1 | 1 | V-size snap switch, simulated roller lever, IP40 | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| Cell | 1 | Protected 18650, 3350 mAh minimum | Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside) | [Liion Wholesale](https://liionwholesale.com/products/protected-panasonic-sanyo-ncr18650ga-button-top) (not sold by DigiKey; out of stock on 2026-12-19) |

Looked up 2026-12-19, and the green LEDs with R1, R8 and R10 on 2026-12-21: every DigiKey part in stock. One board at DigiKey's price for 10 of each: $16.07 (the six OSRAM greens $1.36, the two Harwin headers $1.08), plus the cell. Not fitted: D1-D6, J1, J3, D52, D54, R13, R14, R16. The cell was $11.99 and out of stock at Liion Wholesale on 2026-12-19; the same shop's [protected LG MJ1, 3500 mAh 10 A, button top](https://liionwholesale.com/products/protected-mj1-18650-battery-genuine-tested-10a-3500mah-button-top-wholesale-discount) ($9.95, stock not read) is the nearest alternative, its length not checked against BT1.

Neither the green set nor the header is built yet. The OSRAM green is the one bowstern_smt uses, on the same footprint with the large pad as the cathode. It is much brighter for its current than the TOGIALED part the board was designed for, so it goes with six LEDs and its own R1, R8 and R10. By sim/runtime_model.py that gives red 17.4 and green 18.3 cd at 366 mA for 12.9 h in the 8-hour mode, and 34.6 and 32.4 cd at 714 mA for 6.6 h in the 4-hour mode. Do not fit twelve of them with the 5.6 and 4.7 ohm resistors: green would be over three times as bright as red (55.3 against 16.8 cd) and the cell would last 9.2 h instead of 10.8 h. The other way is to build the board as drawn: twelve TOGIALED greens from LCSC (C440448) in D1-D6 and D14-D19, with R1 and R8 5.6 ohm and R10 4.7 ohm. The Harwin header is unshrouded, so it takes the jumper caps; its pad size and how far its pins reach were not compared with the XKB footprint.

- Solder U1 first as for bowstern_smt, then the 0805 parts, the 1210 and 2010 resistors, F1, and the SMA diodes (bands to the footprint's bar).
- Red LEDs on the USB face (large pad = anode); green LEDs D14-D19 on the battery face (large pad = cathode), with D1-D6 left empty; with the TOGIALED greens, fill all twelve.
- J2, then J4 and J5 on the USB face.
- BT1, SW1, the jumper caps and the cell last, as in "Finishing a board assembled by JLCPCB".
- Before relying on either mode, measure the current through R1, R8 and R10 and compare red with green by eye or meter: the figures above are modelled, and the TOGIALED green's curve is not measured either.

### bow

The through-hole bow light. It has two builds: the parts list as drawn (fab/bom.csv: Cree 5 mm ovals, 10 and 8.2 ohm ballasts) for building by hand, and the JLCPCB build (fab/jlcpcb/), which has TOGIALED straw-hat greens (C331033) and four 12 ohm ballasts because JLCPCB stocks no Cree green.

#### Finishing a board assembled by JLCPCB

JLCPCB fits every part of its build, the through-hole parts and J2 by hand soldering (quote of 2026-12-14, 43 parts). It leaves off two parts and the cell:

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| BT1 | 1 | Holder for one protected 18650, through hole | MPD BH-18650-PC | [BH-18650-PC-ND](https://www.digikey.com/en/products/detail/mpd-memory-protection-devices/BH-18650-PC/3029216) |
| SW1 | 1 | V-size snap switch, simulated roller lever, IP40 | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| Cell | 1 | Protected 18650, 3350 mAh minimum | Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside) | [Liion Wholesale](https://liionwholesale.com/products/protected-panasonic-sanyo-ncr18650ga-button-top) (not sold by DigiKey; out of stock on 2026-12-19) |

Looked up 2026-12-19: both DigiKey parts in stock. One board at quantity-1 prices: $8.26 at DigiKey, plus the cell at $11.99. The cell was $11.99 and out of stock at Liion Wholesale on 2026-12-19; the same shop's [protected LG MJ1, 3500 mAh 10 A, button top](https://liionwholesale.com/products/protected-mj1-18650-battery-genuine-tested-10a-3500mah-button-top-wholesale-discount) ($9.95, stock not read) is the nearest alternative, its length not checked against BT1.

- Check that D13's leads are cut flush on the battery face where they pass under SW1, then fit BT1 and SW1 as in the shared steps.
- First power-up as in the shared steps. Modelled cell current on a full cell for this build: 359 mA.

#### Assembling a bare board

The parts list as drawn. The charger, the 0204 resistors and the SMA diodes are other makers' parts in place of the list's, not yet built.

| Ref | Qty | Part | Maker and part number | Source |
|---|---|---|---|---|
| U1 | 1 | Li-ion charger 4.2 V, 1 A, ESOP-8 with exposed pad | 3PEAK TPB4056B2X-ES1R (equivalent of the TP4056, as bowstern_smt; order B2X, never B3X) | [5503-TPB4056B2X-ES1RCT-ND](https://www.digikey.com/en/products/detail/3peak/TPB4056B2X-ES1R/22228451) |
| C1 C2 | 2 | 10 uF 25 V electrolytic, radial 5 x 11 mm (bend the 2.0 mm leads out to the 2.5 mm footprint) | Rubycon 25TWL10MEFC5X11 | [25TWL10MEFC5X11-ND](https://www.digikey.com/en/products/detail/rubycon/25TWL10MEFC5X11/3562855) |
| D1-D6 D14-D19 | 12 | Green LED, 5 mm oval, 527 nm | CreeLED C5SMF-GJE-CW34Q7T2 | [Mouser 941-C5SMFGJECW34Q7T2](https://www.mouser.com/ProductDetail/Cree-LED/C5SMF-GJE-CW34Q7T2?qs=1sbE9T7hb3YrtSGCczBEsw%3D%3D) (none in stock at DigiKey) |
| D7-D12 D20-D25 | 12 | Red LED, 5 mm oval, 621 nm | CreeLED C5SMF-RJE-CU14QBB2 | [C5SMF-RJE-CU14QBB2CT-ND](https://www.digikey.com/en/products/detail/cree-led/C5SMF-RJE-CU14QBB2/4794049) |
| D13 | 1 | Yellow LED, 3 mm, diffused | Kingbright WP710A10YD (equivalent, not yet built; the board was designed for Everlight 204-10UYD/S530-A3-L) | [754-1602-ND](https://www.digikey.com/en/products/detail/kingbright/WP710A10YD/2769824) |
| D26 D53 | 2 | Schottky 40 V 5 A, SMA | Comchip CDBA540-HF (equivalent of SS54, as bowstern_smt) | [641-1707-1-ND](https://www.digikey.com/en/products/detail/comchip-technology/CDBA540-HF/5226175) |
| D27 | 1 | Rectifier 50 V 1 A, DO-41 | onsemi 1N4001G | [1N4001GOS-ND](https://www.digikey.com/en/products/detail/onsemi/1N4001G/1485468) |
| D55 | 1 | TVS 5.0 V 400 W, SMA, unidirectional | Littelfuse SMAJ5.0A | [SMAJ5.0ALFCT-ND](https://www.digikey.com/en/products/detail/littelfuse-inc/SMAJ5-0A/762250) |
| F1 | 1 | Resettable fuse, 2 A hold, 1812 | Bel Fuse 0ZCG0200AF2B (equivalent, as bowstern_smt) | [5923-0ZCG0200AF2BCT-ND](https://www.digikey.com/en/products/detail/bel-fuse-inc/0ZCG0200AF2B/6210545) |
| R1 R8 | 2 | 10 ohm 1% metal film, 0207, 0.6 W | YAGEO MF0207FRE52-10R (the list's MF0207FTE52-10R in other packaging; that one is out of stock in cut tape) | [13-MF0207FRE52-10RCT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FRE52-10R/9124676) |
| R2 R7 | 2 | 8.2 ohm 1% metal film, 0207, 0.6 W | YAGEO MF0207FTE52-8R2 | [13-MF0207FTE52-8R2CT-ND](https://www.digikey.com/en/products/detail/yageo/MF0207FTE52-8R2/9126005) |
| R3 | 1 | 3.3 kohm 1% metal film, 0204 | Vishay MBA02040C3301FCT00 (the list's named alternate) | [BC3270CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C3301FCT00/5062564) |
| R4 | 1 | 1.2 kohm 1% metal film, 0204 | Vishay MBA02040C1201FCT00 (equivalent of UNI-ROYAL MF0S4FF1201A50, not yet built) | [BC3293CT-ND](https://www.digikey.com/en/products/detail/vishay-beyschlag-draloric-bc-components/MBA02040C1201FCT00/6138737) |
| R5 R6 R15 | 3 | 5.1 kohm 1% 0805 | Stackpole RMCF0805FT5K10 (as bowstern_smt) | [RMCF0805FT5K10CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT5K10/1760394) |
| J2 | 1 | USB-C socket, 6 pins, power only | GCT USB4125-GF-A-0190 | [2073-USB4125-GF-A-0190CT-ND](https://www.digikey.com/en/products/detail/gct/USB4125-GF-A-0190/14559038) |
| BT1 | 1 | Holder for one protected 18650, through hole | MPD BH-18650-PC | [BH-18650-PC-ND](https://www.digikey.com/en/products/detail/mpd-memory-protection-devices/BH-18650-PC/3029216) |
| SW1 | 1 | V-size snap switch, simulated roller lever, IP40 | Omron (now Aratas) V-154-1C25 | [Z4619-ND](https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/V-154-1C25/1829023) |
| Cell | 1 | Protected 18650, 3350 mAh minimum | Liion Wholesale "Protected 3500mAh 10A" (NCR18650GA inside) | [Liion Wholesale](https://liionwholesale.com/products/protected-panasonic-sanyo-ncr18650ga-button-top) (not sold by DigiKey; out of stock on 2026-12-19) |

Looked up 2026-12-19: every DigiKey part in stock (D13 1,836); the green LEDs about 2,374 in stock at Mouser at $0.23. One board: $13.04 at DigiKey's price for 10 of each, plus $2.76 for the 12 green LEDs at Mouser, so $15.80, plus the cell. Not fitted: J1, J3, D52, D54, R13, R14, R16. The cell was $11.99 and out of stock at Liion Wholesale on 2026-12-19; the same shop's [protected LG MJ1, 3500 mAh 10 A, button top](https://liionwholesale.com/products/protected-mj1-18650-battery-genuine-tested-10a-3500mah-button-top-wholesale-discount) ($9.95, stock not read) is the nearest alternative, its length not checked against BT1.

D13 is the same Kingbright equivalent RowKraft's USB-C board uses: a 3 mm yellow diffused LED, 588 nm, 2.1 V, rated 15 mcd at 20 mA, so the charge light may be dimmer than the Everlight part; its brightness against the Everlight was not compared.

- Surface-mount parts first, on the USB face: U1 (with its pad through the hole, as in the shared steps), the 0805 resistors, F1, the SMA diodes D26, D53 and D55 (bands to the footprint's bar), then J2.
- Through-hole parts from the lowest up: the 0204 resistors R3 and R4, D27 (band to the footprint's bar), the 0207 resistors, then C1 and C2 with their leads bent out to 2.5 mm and the minus stripe to the footprint's minus side.
- D13 on the USB face, cathode to the footprint's flat side. Cut its leads flush on the battery face: they pass under SW1.
- The red LEDs from the USB face and the green LEDs from the battery face, cathode (short lead, flat side) to the footprint's flat side, the wide axis of the oval along the row of leads (horizontal). The height above the board is not recorded.
- BT1, SW1 and the cell last, as in the shared steps.
- First power-up as in the shared steps. Modelled cell current on a full cell: 409 mA.
