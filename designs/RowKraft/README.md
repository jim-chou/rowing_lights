# RowKraft Beacon bow light, reverse engineered

Traced from six photographs of a c.2012 RowKraft Beacon and drawn on the 55 x 109 mm outline measured on a real board (`common/enclosure/rowkraft_nav_board_2026-12-09.md`). It is a reference for the other designs, not a proposal.

The KiCad project in `combined/kicad/` is in KiCad 10 format and is now the source: change it with Konnect, or the board with `common/fab/board_apply.py`, as `AGENTS.md` says. **Variants (2026-12-12, RX-11, RX-12).** Two boards, each with several builds (parts lists for the one PCB): `combined/`, and `combined_usbc/`, a copy of it with holes for a USB-C socket and a push button as well. "Builds" below shows which build fits which part. The builds are listed under `builds` in each board's `board.json`, and `common/fab/variant_check.py` (also run by the pre-commit hook) checks that each board and build differs from its base only in the parts listed there. See `designs/README.md`, "Variants".

It was first written by `gen/build.py` (KiCad 7, Linux); on 2026-12-12 it was converted to KiCad 10 and the generator was retired (RR-6), so `gen/build.py` now refuses to run. Running it would overwrite the hand-finished `bom.csv` and every later change.

## Builds

One column per build. Each parts list has a row for every part on its board; a part the build leaves out has Qty 0.

|  | **bow** | **stern** | **jlcpcb** | **bow** | **usbb** | **sealed** | **sealed_leads** | **stern** |
|---|---|---|---|---|---|---|---|---|
| Board | `combined/` | `combined/` | `combined/` | `combined_usbc/` | `combined_usbc/` | `combined_usbc/` | `combined_usbc/` | `combined_usbc/` |
| Light | bow | stern | bow | bow | bow | bow | bow | stern |
| Parts list | [bom.csv](combined/fab/bom.csv) | [bom.csv](combined/fab/stern/bom.csv) | [bom.csv](combined/fab/jlcpcb/bom.csv) | [bom.csv](combined_usbc/fab/bom.csv) | [bom.csv](combined_usbc/fab/usbb/bom.csv) | [bom.csv](combined_usbc/fab/sealed/bom.csv) | [bom.csv](combined_usbc/fab/sealed_leads/bom.csv) | [bom.csv](combined_usbc/fab/stern/bom.csv) |
| Render | [USB face](combined/fab/render_usb_face.png), [battery face](combined/fab/render_battery_face.png) | as bow (clear LED model) | [USB face](combined/fab/jlcpcb/render_usb_face.png), [battery face](combined/fab/jlcpcb/render_battery_face.png) | through-hole: [USB face](combined_usbc/fab/render_usb_face.png), [battery face](combined_usbc/fab/render_battery_face.png); surface-mount: [USB face](combined_usbc/fab/smt/render_usb_face.png), [battery face](combined_usbc/fab/smt/render_battery_face.png) | through-hole: [USB face](combined_usbc/fab/usbb/render_usb_face.png), [battery face](combined_usbc/fab/usbb/render_battery_face.png); surface-mount: [USB face](combined_usbc/fab/smt/usbb/render_usb_face.png), [battery face](combined_usbc/fab/smt/usbb/render_battery_face.png) | as bow (no model of this switch) | as bow (no model of this switch) | as bow (clear LED model) |
| D1-D6 (battery face) | green, Cree C5SMF-GJE-CW34Q7T2 | white, Cree C535A-WJN-CU0W0231 | green, TOGIALED TJ-L5FCMXHTCGSFLC2G-A5 (C331033) | green, Cree C5SMF-GJE-CW34Q7T2 | green, Cree C5SMF-GJE-CW34Q7T2 | green, Cree C5SMF-GJE-CW34Q7T2 | green, Cree C5SMF-GJE-CW34Q7T2 | white, Cree C535A-WJN-CU0W0231 |
| D7-D12 (USB face) | red, Cree C5SMF-RJE-CU14QBB2 | white, Cree C535A-WJN-CU0W0231 | red, Cree C5SMF-RJE-CU14QBB2 | red, Cree C5SMF-RJE-CU14QBB2 | red, Cree C5SMF-RJE-CU14QBB2 | red, Cree C5SMF-RJE-CU14QBB2 | red, Cree C5SMF-RJE-CU14QBB2 | white, Cree C535A-WJN-CU0W0231 |
| R1 | 47 ohm | 8.25 ohm | 47 ohm (C385516) | 47 ohm | 47 ohm | 47 ohm | 47 ohm | 8.25 ohm |
| R2 | 33 ohm | 8.25 ohm | 33 ohm | 33 ohm | 33 ohm | 33 ohm | 33 ohm | 8.25 ohm |
| D13 | yellow, Kingbright WP7113SYD | yellow, Kingbright WP7113SYD | yellow, Everlight 333-2UYD/S530-A3-L (C88602) | yellow 3 mm, Everlight 204-10UYD/S530-A3-L (C85160) | yellow 3 mm, Everlight 204-10UYD/S530-A3-L (C85160) | yellow 3 mm, Everlight 204-10UYD/S530-A3-L (C85160) | yellow 3 mm, Everlight 204-10UYD/S530-A3-L (C85160) | yellow 3 mm, Everlight 204-10UYD/S530-A3-L (C85160) |
| J1 | USB-B, Mill-Max 897-43-004-90-000000 | USB-B, Mill-Max 897-43-004-90-000000 | USB-B, Mill-Max 897-43-004-90-000000, by hand afterwards | not fitted | USB-B, Mill-Max 897-43-004-90-000000 | not fitted | not fitted | not fitted |
| J2 | not on this board | not on this board | not on this board | USB-C, GCT USB4125-GF-A-0190, by hand | not fitted | USB-C, GCT USB4125-GF-A-0190, by hand | USB-C, GCT USB4125-GF-A-0190, by hand | USB-C, GCT USB4125-GF-A-0190, by hand |
| J3 | not on this board | not on this board | not on this board | spare USB-C, not fitted | not fitted | spare USB-C, not fitted | spare USB-C, not fitted | spare USB-C, not fitted |
| R5, R6 or R105, R106 | not on this board | not on this board | not on this board | 5.1 kohm axial at R105, R106 | not fitted | 5.1 kohm axial at R105, R106 | 5.1 kohm axial at R105, R106 | 5.1 kohm axial at R105, R106 |
| D14, R9 or D114, R109 (J2's diode and bleeder) | not on this board | not on this board | not on this board | SB140 at D114 and 5.1 kohm axial at R109 | not fitted | SB140 at D114 and 5.1 kohm axial at R109 | SB140 at D114 and 5.1 kohm axial at R109 | SB140 at D114 and 5.1 kohm axial at R109 |
| D16 or D116 (J1's diode) | not on this board | not on this board | not on this board | not fitted | SB140 at D116 | not fitted | not fitted | not fitted |
| D15, R7, R8, R10 (J3's diode, CC pull-downs, bleeder) | not on this board | not on this board | not on this board | not fitted, fit with J3 (D115, R107, R108, R110) | not fitted | not fitted, fit with J3 (D115, R107, R108, R110) | not fitted, fit with J3 (D115, R107, R108, R110) | not fitted, fit with J3 (D115, R107, R108, R110) |
| SW1 | lever, Omron V-154-1C25 | lever, Omron V-154-1C25 | lever, Omron V-154-1C25, by hand afterwards | lever, Omron V-154-1C25 | lever, Omron V-154-1C25 | sealed lever, Omron D2VW-5L3-1HS, wired to SW1's pads | sealed lever with molded leads, Omron D2VW-5L3-1MS, leads soldered to SW1's pads (fit not tried) | lever, Omron V-154-1C25 |
| SW2 | not on this board | not on this board | not on this board | not fitted | not fitted | not fitted | not fitted | not fitted |
| BT1 | YDL Battery YDL603450 | the same | the same, by hand afterwards | the same | the same | the same | the same | the same |

- **In every build:** U1 (MCP73831T-2ACI/OT, SOT-23-5). On `combined/`, and in the through-hole builds of `combined_usbc/`, also C1 and C2 (Rubycon 25TWL10MEFC5X11), R3 (3.3 kohm) and R4 (2.0 kohm).
- **Through-hole or surface-mount, `combined_usbc/` (2026-12-19):** every part but BT1, SW1, SW2, J1-J3, U1 and the LEDs D1-D12 has two footprints on the same nets, and a board is built with one kind only, never a mix. The five `combined_usbc/` columns above are the through-hole builds. Each has a surface-mount twin in `combined_usbc/fab/smt/` ([bow](combined_usbc/fab/smt/bom.csv), [usbb](combined_usbc/fab/smt/usbb/bom.csv), [sealed](combined_usbc/fab/smt/sealed/bom.csv), [sealed_leads](combined_usbc/fab/smt/sealed_leads/bom.csv), [stern](combined_usbc/fab/smt/stern/bom.csv); builds `smt`, `smt_usbb`, `smt_sealed`, `smt_sealed_leads`, `smt_stern` in `board.json`) that differs only in which of each pair has a quantity, with one exception: `smt` (bow) also fits the parts of the two sockets it leaves empty, D16 for J1 and D15, R7, R8 and R10 for J3, so that either can be soldered in later:

  | Job | Through-hole | Surface-mount |
  |---|---|---|
  | Charger input and output capacitors | C1, C2: 10 uF 25 V electrolytic, Rubycon 25TWL10MEFC5X11 | C101, C102: 10 uF 25 V X5R 0805, Samsung CL21A106KAYNNNE (US: Murata GRM21BR61E106KA73L) |
  | Green (battery face) ballast | R1: 47 ohm axial (stern 8.25 ohm) | R101: 47 ohm 1206, 0.5 W 1%, UNI-ROYAL HP06W2F470JT5E (US: YAGEO RC1206FR-7W47RL) (stern 8.25 ohm, RC1206FR-078R25L) |
  | Red (USB face) ballast | R2: 33 ohm axial (stern 8.25 ohm) | R102: 33 ohm 1206, 0.75 W 5%, YAGEO SR1206JR-7T33RL (US: Rohm ESR18EZPJ330) (stern 8.25 ohm, RC1206FR-078R25L) |
  | Charge LED resistor | R3: 3.3 kohm axial | R103: 2.0 kohm 0805, the same part as R104 |
  | Charge LED (yellow) | D13: 3 mm, Everlight 204-10UYD/S530-A3-L, on end at the top edge | D113: 0805, Hubei KENTO KT-0805Y, flat on the board (US: Lite-On LTST-C170KSKT) |
  | Charger PROG | R4: 2.0 kohm axial | R104: 2.0 kohm 0805 |
  | CC pull-downs, J2 / J3 | R105, R106 / R107, R108: 5.1 kohm axial, UNI-ROYAL MFR0W8F5101A50 | R5, R6 / R7, R8: 5.1 kohm 0805 |
  | VBUS bleeders, J2 / J3 | R109 / R110: 5.1 kohm axial | R9 / R10: 5.1 kohm 0805 |
  | VBUS diodes, J2 / J3 / J1 | D114 / D115 / D116: SB140, DO-41 (1 A 40 V) | D14 / D15 / D16: SS54, SMA (5 A 40 V) |

  C101, C102, R103 and D113 were changed to JLCPCB Basic parts on 2026-12-20 to save feeder and part charges. With 2.0 kohm in place of 3.3 kohm the surface-mount charge LED gets about 1.3 mA in place of 0.8 mA; the through-hole R3 stays 3.3 kohm.

  The two footprints of a part sit close together, but since 2026-12-21 (RR-14) no lead hole opens in a surface-mount pad: every one is at least 0.38 mm from the nearest pad, so the solder of the surface-mount build cannot run off through it. For this R106, R108, R109, D115 and D15 moved, and D115 sits at 65 degrees.

  The ballasts are 1206 because the red bank puts about 0.14 W in R2 (0.11 W each in the stern build). The SB140's reverse leakage at 5 V is typically about 5 uA at 25 C and 0.15 mA at 75 C (Vishay sheet 88715, fig. 4), small beside the charge current; its simulation model is the generated `common/models/spice/SB140_generated.lib`. The 0805 capacitors' DC bias was checked on 2026-12-21 against the 4.7 uF the MCP73831 wants (that figure is from copies of its data sheet, not Microchip's own PDF). The makers' typical curves at 25 C leave 5.0 uF at 5 V for the Samsung (4.5 uF at -10% tolerance) and 4.8 uF (4.3 uF) for the Murata; at 4.2 V they leave 5.8 uF (5.2 uF) and 5.7 uF (5.1 uF). So C102, which sees at most the cell's 4.2 V, passes with either part, and C101, on VBUS after the socket's Schottky, is marginal: typically enough, not guaranteed. Aging, temperature and small ripple are not included and can lower the values. The parts stay; at the next board revision C101 could take a larger case or a higher value, after a look at its 5 V curve. Curves: [Samsung](https://product.samsungsem.com/mlcc/CL21A106KAYNNN.do), [Murata](https://pim.murata.com/en-us/pim/details/?partNum=GRM21BR61E106KA73%23). Not checked: the lead diameter of the UNI-ROYAL axial part. The JLCPCB files in `combined_usbc/fab/jlcpcb/` are the `smt` build since 2026-12-19, quoted on 2026-12-20 and again on 2026-12-21; the older quotes there are for the earlier mixed list: see its `quote.md`.
- **Sockets (`combined_usbc`, since 2026-12-14):** each socket feeds VBUS through its own SS54 Schottky diode, so any of J1, J2 and J3 may be fitted together and two chargers at once are never joined. Fit each socket's own parts with it: D16 with J1; D14 and R9 with J2 (R5 and R6 too); D15, R7, R8 and R10 with J3; in a through-hole build their +100 alternates (SB140 at D114-D116, axial resistors at R105-R110). The diode drops about 0.4 V, which still leaves the MCP73831 about 0.4 V over a full cell on a 5 V supply. On the `combined` board, fit J1 only.
- **Switch:** one only. `switch_options` in `combined_usbc/board.json` says how the sealed switches are fitted. `sealed_leads` (RX-29) is the alternative to `sealed` with no exposed terminals at the switch: its leads are molded in, at $19.94 against $5.99, with only about 3.3 to 4.8 mm for them to turn at the tube wall (calculated, not tried). The SW2 holes, connected to nothing since 2026-12-18 (AG-217), are for a latching push button that no build fits: dropped on 2026-12-12, because none in US stock was cheaper than the sealed lever switch and still carried the stern light's current (`switch_options.push_button`).
- **Before SW1 is bolted on (RR-4, AG-105):** cut flush every lead that comes through under its base on the battery face (J1's four pins and two shell legs; on `combined_usbc` also D13's two leads in a through-hole build (JLCPCB's surface-mount list has D113 instead, without leads), both leads of R107 when it is fitted, and the leads of D114 and D116 nearest the switch, pin 1 and pin 2, whose pads lie on the edge of that area), and put polyimide tape over that area. On the real board the switch rested on J1's cut pins and wore the mask through to copper (`reference/under_switch.jpg`).
- **Stern light with another socket or switch:** take the D1-D12, R1 and R2 rows from a stern list and the rest from that build's list.
- **Renders** show only the parts the build fits, from copies of the boards. The `jlcpcb` render is the board as JLCPCB delivers it, before BT1, J1 and SW1 are fitted. The cell BT1 has no model in any of them, and KiCad's model of the yellow LED D13 is red.
- **`combined_usbc/fab/jlcpcb/`** has the JLCPCB files and the quotes (`quote.md`: 2026-12-13, $134.69 for 10 assembled boards; 2026-12-14, $136.96 with J2's diode D14 and bleeder R9, RX-18; 2026-12-20, $145.90 for the surface-mount build; 2026-12-21, $141.91 for the same with cheaper C101, C102, D113 and R103 and the RR-14 gerbers, and the four quotes without the LEDs below; 2026-12-24, $142.39 with the higher-power R101 and R102 and the rounded tracks, RX-28). Since 2026-12-19 `bom.csv` and `cpl.csv` are the surface-mount bow build (`smt`) with the parts of all three sockets, J2 fitted by JLCPCB, and green LED C331033 at D1-D6; SW1 and BT1 are fitted by hand afterwards, and J1 or J3 if wanted. The quotes before 2026-12-20 are for the list before that (the combined board's JLCPCB parts, with the 3 mm D13, plus J2, R5, R6, R9 and D14). It has no column above yet. **Without the LEDs (2026-12-20):** `ledless/` there is a list without D1-D12, R101 and R102, so every part is on the USB face and one assembled core serves as bow or stern light once the LEDs and the two resistors are soldered in by hand; `ledless_j1j3/` also has the sockets J1 (TE 292304-1, C86462) and J3 fitted. For 10 boards (2026-12-21, within a cent of 2026-12-20): $76.08 Standard and $43.71 Economic without J1 and J3, $93.27 and $60.89 with them. With white mask, Economic takes only leaded HASL. **Greens by hand (2026-12-23, RX-24):** `greens_by_hand/` leaves off only D1-D6, so JLCPCB also fits the red LEDs D7-D12 and the ballasts R101 and R102 on the USB face, on Economic: $65.00 for 10, and $65.45 on 2026-12-24 with the higher-power R101 and R102 and the rounded tracks. D1-D6, SW1 and BT1 are fitted by hand, and the board is a bow light only.
- **`combined_shortusbc/` (2026-12-17), archived the same day: a cost experiment, results in its `ARCHIVE.md`; no further work.** board variant of `combined_usbc` cut to 55 x 99 mm, "mostly moving things up from the bottom": D2, D5, D8, D11 up 7 mm; D3, D6, D9, D12 and BT1 up 10 mm; R4 moved beside the charger; the charger's GND, VBAT, PROG and CHG_A tracks rerouted (change script kept outside the repository; `board_apply.py` found no new DRC findings). Same schematic, same parts. `fab/jlcpcb/` has the gerbers, `bom.csv` and `cpl.csv` (usbc's, with the moved parts' nine rows corrected) and `quote.md` (JLCONE, 2026-12-17: bare $3.20 for 5, $6.30 for 10, against $8.10 and $11.20 for `combined_usbc`; assembled $111.89 for 5, $130.25 for 10, against $117.69 and $136.85; under 100 x 100 mm it gets JLCPCB's special offer). Not checked: that the cell still fits between the moved parts, and the shorter board in the enclosure.

## What the photos show
- White two-layer board. It stands upright along a diameter of the tube, USB and switch end under the lid, so the LEDs look abeam.
- 12 clear straw-hat LEDs, about 5 mm: 6 red on the USB face and 6 green on the battery face. On each face they sit in two columns 7.4 mm from the long edges, staggered against the other face's LEDs.
- One shared ballast resistor per colour. The bands read 27 ohm (red, violet, black, gold) beside the silk word "Green" and 15 ohm (brown, green, black, gold) beside "Red". The enclosure note lists these values as unreadable; these photos show them.
- Charger: SOT-23-5 IC with two 10 uF 25 V electrolytics, a 3.3 k and a 2.0 k resistor, and a yellow LED marked "On: Charging / Off: Complete".
- Full-size USB-B socket for 5 V charging, front of the shell about flush with the top edge.
- BAOLIAN V-size snap switch with a simulated-roller lever, bolted flat to the battery face through two holes that straddle the USB socket. The lid presses the lever.
- 603450 3.7 V 1000 mAh pouch cell on the battery face, soldered to pads marked RED/BLACK and held by a wire strap. Its label reads only "Li-ion 603450 3.7V 1000mAh", with no maker or part number (`reference/cell.jpg`). It is wrapped in polyimide tape, and its leads come out of the end nearest the charger. The strap is one insulated wire, soldered into a plated hole beside the cell on each long side and laid across the middle of the cell. The same photo shows the LED outlines on this face with their flats toward the middle of the board, as on the Water Buffalo board (RR-8).
- Corrosion: rust on the USB shell and inside its mouth, rust on the switch lever and weeping from its COM terminal, green corrosion on the charger IC pins.

## How sure each part of the design is
| Item | Confidence | Basis |
|---|---|---|
| Board outline | Good | 55 x 109 mm, measured on a real board. Corner radius measured from the rectified photos (2026-12-12): the two straight edges and the arc were fitted at all four corners, giving 3.52, 3.88, 3.56 and 3.87 mm (fit error under 0.15 mm), so about 3.7 +/- 0.3 mm allowing for the rectification. The drawn board has 3.7 mm since 2026-12-12 (RR-8) |
| Part positions | About +/-0.5 mm | Photos rectified to a mm grid and scaled to the measured outline; LED lead, resistor and battery pad pitches agree |
| Switch mounting holes | About +/-0.5 mm | Centres at (15.55, 4.14) and (38.70, 12.06) mm from the top-left corner, seen from the USB face. The standard 22.2 x 10.3 mm pattern, rotated about 6 degrees; the board's silk corner marks show the same tilt |
| Which LEDs are red | Probable | Colour by face is from the enclosure note; which pads belong to which face is from the photos |
| LED circuit | Good | Resistor colour bands and pad pairs are readable |
| Charger IC = MCP73831T-2ACI/OT | Good | Marked "KD" plus a two-character lot code (`reference/charger_closeup.jpg`, the RowKraft board, 2026-12-12). KD is Microchip's marking code for MCP73831-2ACI (4.20 V, charge LED output), in the datasheet's package-marking table as given by a mirror; the current Microchip datasheet was not opened |
| Which of 3.3 k / 2.0 k sets the charge current | Good | Traced on the Water Buffalo board (RR-2): the 2.0 k resistor (red, black, red) runs from the chip's PROG pin, so the charge current is about 500 mA; the 3.3 k resistor (orange, orange, red) runs from USB 5 V (C2's + pad) to the yellow LED. As drawn. The same photos show C1 and C2 on each other's nets (RR-8) |
| Switch throw used | Probable | Only COM and one end terminal are soldered; the moulded legend nearest it reads NO |
| How the switch is fitted | Good | Side view of a RowKraft board (`reference/switch_side.jpg`): the switch's base sits directly on the battery face, with no spacer, held by two screws whose nuts sit on the USB face beside the socket. The .187 in tabs do not go through the board: each has a short straight wire (a cut-off lead, about 0.6-0.8 mm) soldered along it and passed through its pad's hole. So the round pads need no slots, and a hole of about 1.0 mm would fit the wire better than the present 1.6 mm. Anything under the base, such as the USB socket's pins, must be cut flush |
| Under the switch | Seen | RowKraft board with the switch removed (`reference/under_switch.jpg`): the USB socket's four signal pins and two shell legs come through inside the switch outline, soldered and cut to low domes about 1 mm high. The switch base rested on them. Around them the mask is scratched and scuffed, and a patch of about 3 x 4 mm just above the signal pins has lost its mask down to bare copper. A small plated hole at the lower edge of the outline is rusted, which fits the corrosion weeping from the COM terminal. For a new board: keep copper out from under the switch base where possible, cut the pins flush, and put an insulating film (polyimide tape) under the base |
| Two spare holes near the switch | Good | Empty on the RowKraft board: nothing is fitted in them and no wire goes through (checked by the user, 2026-12-12). Kept as unconnected plated holes; they can be left off a new board |
| Trace routing and copper pours | Copied from the predecessor, partly inferred | The RowKraft board's white mask hides its copper, so the tracks were copied (2026-12-12, RR-8) from the Water Buffalo "Beacon 2-4-11" board, whose yellow mask shows it and whose pads line up with this drawing to a fraction of a millimetre (`reference/water_buffalo_*.jpg`). Seen and copied: the USB face's ground area between the resistors, the switched feed joining the resistors' lower leads, the red buses down both long edges, the charge-LED and charger tracks; on the battery face, USB 5 V to the capacitor by the chip, the cell + track to the switch, the other capacitor and the cell, the switch feed to the Green resistor, the charge-LED track and the green buses. Inferred, because the cell, the LED bodies or the socket hide them: the ground tracks under the cell, where red and green cross under the cell, the charge-status track's hop to the battery face under the top-right red LED (two vias), and the USB socket's ground and 5 V tracks, which go on the USB face so that no copper runs under the switch base (RR-4). Tracks are 0.4-1.0 mm wide, as measured |
| LED polarity orientation | Good | The silk outlines show every LED's flat (cathode) side facing the middle of the board, on both faces (`reference/led_outline_closeup.jpg`, `reference/water_buffalo_battery_face_closeup.jpg`). The drawing matches since 2026-12-12: D7-D9 and D1-D3 were turned (RR-8) |

Rectified photos with a grid are in `reference/`. The grid assumes a 50.8 x 101.6 mm board: multiply x readings by 1.083 and y readings by 1.073. The battery-face photos are mirrored so they overlay the USB face.

`reference/water_buffalo_*.jpg` show the predecessor board, Water Buffalo Equipment "Beacon 2-4-11" (same layout and parts), photographed by the user on 2026-12-12. Its yellow mask shows the copper, so the circuit can be traced (see `review/review_2026-12-12.md`, RR-1). They are not rectified.

## Replacement parts
| Ref | Part | Why | Where |
|---|---|---|---|
| J1 | Mill-Max 897-43-004-90-000000 | Only full-size USB-B through-hole socket found with a stainless steel shell; 30 uin gold over nickel contacts. Decided 2026-12-12: bought at Digi-Key and soldered by hand (a JLCPCB pre-order would hold the board order 2-4 weeks) | Digi-Key ED90064-ND; LCSC C3197714 (no stock when checked) |
| J1 fallback | Samtec USBR-B-S-S-O-TH | 30 uin gold, 15 N high-retention; nickel-plated steel shell | Digi-Key, Arrow |
| J2 (USB-C board) | GCT USB4125-GF-A-0190 | Power-only 6-pin USB-C, chosen 2026-12-12 to be soldered by hand (RX-13): six tails in one exposed row at about 1 mm pitch, four 1.9 mm shell legs that come through the 1.6 mm board, stainless shell, 20,000 cycles. Its contacts are only gold flash over 30 uin nickel: no 6-pin or single-row USB-C with a stated gold thickness was found. The 24-pin Amphenol 12401598E4#2A drawn before has 30 uin gold, but half its pads are under the body at 0.5 mm pitch | LCSC C5246813 |
| J3 (USB-C board) | GCT USB4125-GF-A-0190 | Spare USB-C socket, not fitted (RX-14): the same part as J2, at the top-left corner of the USB face, with its own CC pull-downs R7, R8, its own diode D15 into VBUS and bleeder R10 (since 2026-12-14; before then it was wired in parallel with J2, AG-108). Solder it in, with those four parts, when J2 fails or as a second port: a faulty J2 left in place can no longer load it, and two chargers at once are never joined. The enclosure's top screws off, so it needs no opening |
| SW1 | Omron V-154-1C25 | Unsealed (IP40), stainless simulated-roller lever, silver 15 A contacts, .187 in tabs like the original, same 22.2 x 10.3 mm mounting | Digi-Key Z4619-ND; LCSC C5123508 |
| SW1 fallback | Omron D3V-164-1C25 | Same outline and stainless lever, 16 A silver | TME; Digi-Key number not found |
| SW1 sealed option | Omron D2VW-5L3-1HS | IP67, stainless lever, solder terminals | Digi-Key, Mouser |
| SW1 sealed option, molded leads | Omron D2VW-5L3-1MS | The same switch with its leads molded in: IP67 throughout, no exposed terminals | Digi-Key SW1172-ND |

Why silver contacts: the LEDs draw 130-600 mA depending on the design. Gold-contact versions (VX-014, D3V-014, Honeywell V7-1S17D8-263) are rated only 0.1 A, and the Honeywell lever is plain steel. Omron's recommended minimum for silver is 160 mA at 5 V. The original board drew about 180 mA, just over it; the bow builds now draw about 87-93 mA on a full cell and less as it runs down, under it, while the stern build's 230 mA is over it (`sim/runtime_model.py`, which prints each build's current against every switch option, 2026-12-12). Below the minimum, silver contacts can build up a film and switch unreliably in time, so watch the bow builds' switches in use; a gold-contact switch would suit the bow builds but not the stern (the gold 700C is rated 96 mA at a full cell).

## BOM (checked 2026-12-12)
`combined/fab/bom.csv` now names a real part for every line. Sources, all read on 2026-12-12:
- **Mouser listings**, read in the browser: stock was seen for every Mouser number in the file. Digi-Key's site showed a bot check, so Digi-Key numbers were not checked, except the ones already in the file for J1 and SW1.
- **LCSC numbers** come from the local JLCPCB database (copy dated 2026-12-08). C5123508 (SW1) and C3197714 (J1) were opened on lcsc.com and are out of stock.
- **BT1** (YDL Battery YDL603450, [ydlbattery.com](https://ydlbattery.com/products/3-7v-1200mah-603450-lithium-polymer-battery); chosen by the user 2026-12-16, RX-20): 1200 mAh, at most 52 x 34 x 6 mm, charge and discharge at 0.5 C (600 mA) at most, against the charger's 500 mA. $2.40 each at 4 (the minimum order) to 9, $2.10 at 10, shipped from China. Cut the PH 2.0 plug off its 50 mm leads, one lead at a time, and check which lead is + with a meter before soldering: the seller offers both polarities. **Check before ordering:** this board has no low-voltage cutoff of its own, so the cell's protection board must provide it. The page says one is included, but the trip values printed there belong to another cell (602030, 300 mAh). **Rule (user, 2026-12-12):** the cell must be 1000 mAh or more and no bigger than the original 603450 (6.0 x 34 x 50 mm); this one is up to 2 mm longer, which leaves about 0.6 mm to the bottom edge. It replaces the Jauch LP523450JU+PCM (Digi-Key, about $9.52; RX-9), which was 0.8 mm wider and 0.5 mm longer. Other options are in `combined/fab/bom.csv`.

Choices and things to check:
- **R2 (15 ohm, red bank)** dissipates about 0.28 W on a full cell (137 mA). A 1/8 W 0204 part is too small for it, so all four resistors are Vishay MBA 0204, rated 0.4 W in the same 3.6 x 1.6 mm body. Vishay SFR16S (0.5 W) is end of life. LCSC has no 15 ohm part of that rating in this size. **Changed 2026-12-12:** R2 is now an 0207-size part, YAGEO MF0207FTE52-15R (0.6 W, LCSC C5768266, in stock), on KiCad's `R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` footprint. The pads and tracks stay where they were; the body is 6.3 x 2.4 mm, 0.26 mm clear of D10's courtyard. Other JLCPCB picks are in `combined/fab/parts_search.md`. **Changed again 2026-12-12:** 33 ohm, YAGEO MF0207FTE52-33R (C1375039, same series and footprint), for the Cree reds below; about 0.14 W on a full cell. The original board's 15 ohm suited its own LEDs.
- **Red LEDs (changed 2026-12-12, user):** Cree C5SMF-RJE-CU14QBB2 (LCSC C6138614, $0.15 at 50+, 1,454 in stock), 5 mm oval, 619-624 nm, about 100 x 45 deg with the wide axis along the leads, so horizontal as placed; 1.52-2.56 cd at 20 mA, run at about 9-11 mA through R2 = 33 ohm. The red bank then matches the green within about 10 % (`combined/fab/led_match_fable.md`). Same footprint. Check one LED's beam in the tube before ordering. Before that: TOGIALED TJ-L5FCMXHTFCSFLC2R-A5 (LCSC C331040, $0.05, well stocked), 5 mm straw-hat, water clear, 110 deg, the same family as the green; chosen on 2026-12-12 in place of the Kingbright WP9294SEC/J3 (4.8 mm, 130 deg, 700 mcd, $0.71, 228 in stock), which is now the Alternate. It is about half as bright, so the red bank gives roughly 40 % of the green's intensity instead of about 70 % (typical datasheet figures; `combined/fab/parts_search.md`).
- **Green LEDs:** no distributor stocks a wide-angle round InGaN green. A Cree C5SMF oval (about 100 x 45 deg, the family the assemblyRequired design used before it was deleted on 2026-12-12) is the substitute; fit it with the wide axis horizontal. **Changed 2026-12-12 (user):** C5SMF-GJE-CW34Q7T2 (Mouser 941-C5SMFGJECW34Q7T2, $0.276, 1,722 in stock), a tight brightness bin (3.59-5.86 cd at 20 mA, 520-530 nm) with no lead stand-off, like the red, so both faces sit at the same height; R1 went from 27 to 47 ohm (Vishay MBA02040C4709FCT00), which matches the red at about 5.2 cd a side (`combined/fab/led_alternatives_fable.md`). It was C5SMF-GJF-CV0Y0791 (2.13-8.2 cd, with stand-off). **DigiKey option (2026-12-25, RX-30):** C5SMF-GJE-CX14Q7T2, the next brighter bin, only with a 62 ohm ballast (R1 Vishay MBA02040C6209FC100, or R101 YAGEO AC1206FR-7W62RL), about 5.1 cd a side; listed as an alternate in the BOMs. The JLCPCB build keeps the TOGIALED green, with R1 47 ohm (C119150) since RX-7 (it had 27 ohm, C119144). The like-for-like straw-hats are the TOGIALED parts listed in Alternate (LCSC only).
- **LED maximum currents were not checked:** in the bow build red runs at about 11 mA per LED, green about 3.5 mA, on a full cell (see "Checks run"). No datasheet was opened.
- **C1, C2:** since 2026-12-12 the Rubycon 25TWL10MEFC5X11 (LCSC C88807, 14,221 in stock, $0.05), the same 5 x 11 mm 10 uF 25 V 85 C part as the Panasonic ECA-1EM100I that was there before. Like every stocked 5 mm part at JLCPCB it has 2.0 mm leads, bent out to the 2.5 mm footprint. The Panasonic with 2.5 mm formed leads is the Alternate.
- **SW1:** Mouser now lists the V-154-1C25 under the brand Aratas (89 in stock). It is not marked obsolete. **Decided 2026-12-12:** keep the V-154's exact lever, bought from a distributor and fitted by hand; JLCPCB has none in stock, cannot fit it and does not ship loose parts, so its part number is left out of the JLCPCB columns of bom.csv. Fallback: V-156-1C25 (switches about 2 mm higher).

## Estimated cycle life
| Part | Rated | Use assumed | Wear-out estimate | What actually fails first |
|---|---|---|---|---|
| Switch, V-154-1C25 | 50 million mechanical; 300,000 electrical at 15 A | 300-2,000 operations a year | Effectively unlimited. At under 1 A and 4 V there is almost no arcing, so electrical life approaches mechanical life | Corrosion: silver tarnish, salt on the internal spring, green corrosion at the terminals. About 3-8 years if rinsed and the terminals are protected; 1-3 years if left wet with brackish water |
| Switch, D2VW-5L3-1HS (sealed) | 10 million mechanical; 100,000 electrical at 5 A | Same | Effectively unlimited | Terminal joints; likely outlasts the unsealed switch |
| Switch, D2VW-5L3-1MS (sealed, molded leads) | The same | Same | Effectively unlimited | The joints at the board's pads; none at the switch |
| USB-B, Mill-Max 897-43-004-90 | 1,500 mating cycles minimum | 150-600 charges a year | 2.5-10 years | Corrosion of contacts and shell before wear. About 1-3 years uncapped in a wet boat with a plated-steel part; the stainless shell and 30 uin gold should do better, and a cap, rinse and contact grease help further |
| USB-C, GCT USB4125-GF-A-0190 | 20,000 | Same | Far beyond the boat's life | Gold-flash contacts corrode before they wear: cap the socket, grease the contacts, rinse after salt water |
| USB-B, Samtec USBR-B | 1,500 (stated as maximum tested) | Same | 2.5-10 years | Nickel-plated steel shell rusts first |
| USB-B, Amphenol 61729, Molex 67068, Kycon | 1,500 | Same | 2.5-10 years | Plating |

- No full-size USB-B through-hole socket with a verified rating above 1,500 cycles was found. Amphenol's "up to 12,000" appears only in family-level marketing text; the individual part listings say 1,500.
- The years figures are engineering estimates, not test data.
- Part data came from distributor listings in search results; datasheets could not be opened. Spring and terminal metals for the Omron switches were not confirmed. Check stock and drawings before ordering.
- The USB footprint is KiCad's generic USB-B through-hole pattern. Check it against the Mill-Max drawing before ordering boards.

## Silkscreen
The RowKraft name and copyright are not on this board: the "RowKraft", "Beacon", "LLC", "rowkraft.com" and "(c)2012" text copied from the photos was removed on 2026-12-12, at the user's request. The USB face's empty middle now reads "Reverse-Engineered from RowKraft Beacon and Water Buffalo lights". The functional labels (Green, Red, On: Charging, Off: Complete) stay. The board's stackup (Board Setup) gives white solder mask, black silkscreen and lead-free HASL, as on the original and in the JLCPCB quote, so the 3D view and the gerber job file show them.

On `combined_usbc` (user, 2026-12-24) the text in the USB face's middle reads "Based on RowKraft Beacon and Water Buffalo lights"; `combined` still has the older wording. Each face of `combined_usbc` also has a large side label and a BOW arrow, bigger than on the other boards: PORT (5.4 mm) in the middle of the USB face, between the battery pads and the "Based on" text, and BOW (5 mm) along its bottom, STARBOARD (2.35 mm) and BOW (3.9 mm) on the battery face, between the switch and the cell, where the fitted cell does not cover them. Both arrows point to the long edge at x = 100 (KiCad coordinates), which faces the bow with the USB face to port. "Bow light: this side to" stands in small type above PORT and STARBOARD, because the board also makes a stern light. BOW is Rubik Bold drawn as outlines, so it prints the same on a computer without that font; to change it, delete the group and draw it again.

## 3D models
KiCad's installed library has no model for the USB-B socket or the V-size switch (2026-12-12):
- **J1:** LCSC's own model of the Mill-Max 897-43-004-90-000000 (C3197714), from the **JLCEDA/EasyEDA Official Library** (https://lceda.cn/, https://easyeda.com). JLCEDA/EasyEDA holds its copyright and does not license it for redistribution, so it is not committed: `combined/kicad/3dmodels/lcsc/` is git-ignored, and `combined/kicad/3dmodels/fetch_lcsc_models.py` downloads it there. Without it J1 shows no model; its second, hidden model is a box-built stand-in that can be shown instead.
- **SW1:** the EasyEDA library has no model for C5123508, so `combined/kicad/3dmodels/make_models.py` draws one from Omron's V-series dimensions, the footprint's holes and pads, and the photographs in `reference/` (redrawn 2026-12-12): the 27.8 x 15.9 x 10.3 mm body on the battery face, dark base with a teal cover; the simulated-roller lever fixed at the NO-tab end with its tip about 8 mm past the other end, on the yellow-LED side; the NO tab straight out of the end face and the COM tab bent toward it, both standing on edge with a short wire down to the pad; and the two pan-head screws and nuts. The lever line on the footprint's B.Fab layer was turned the same way on 2026-12-12. It writes the J1 stand-in too.

## Checks run
KiCad 10, 2026-12-12, after the conversion:
- ERC: 0 errors; 88 warnings, all off-grid wire ends and library-symbol mismatches left by the generator.
- DRC (`combined/fab/drc_report.txt`, run again 2026-12-21 after the silkscreen cleanup, RX-23): 6 errors, all `pth_inside_courtyard`: the USB socket's pins come through under the switch, as on the original (RR-4). Warnings: 20 library-footprint mismatches (the footprints were written by the generator). The 3 silkscreen warnings of before (1 overlap, 2 at the edge from the socket's outline) are gone.
- Schematic parity: 1 finding, the switch's unused NC pin, which has no pad. 0 unconnected.
- `combined/kicad/netlist.md` lists every part and net; `schematic.png` shows the sheet. The schematic is drawn with net labels and is the source of truth; `wired.png` is the same circuit drawn with wires, generated by `common/fab/wired.py` (never edit it). There is no `netlabels.png`: the schematic itself is the net-label version.
- Modelled runtime on the 1200 mAh cell (YDL603450; corrected from 1000 mAh 2026-12-18, AG-221): about 18.7 h, starting at about 87 mA (red 11.0 mA per LED, green 3.5 mA) with the Cree reds and R2 = 33 ohm and the Cree C5SMF-GJE green and R1 = 47 ohm (rerun 2026-12-12, RX-6). On the original's 1000 mAh cell it is 15.6 h; on that cell it was 12.6 h from 109 mA with the TOGIALED green and R1 = 27 ohm, and about 7.4 h from 180 mA with R2 = 15 ohm (`sim/runtime_model.py`, moved from the deleted assemblyRequired design on 2026-12-12; `--build original|bow|jlcpcb|stern` prints each build, with the green curve 0.3 V higher for the C5SMF).
- After the Cree change (2026-12-12): ERC 0 errors; DRC unchanged from the list above; schematic parity 1 finding (SW1's NC pin). The schematic note above the red bank was changed to 33R in the Schematic Editor the same day.
- After the green change (R1 47R, 2026-12-12 15:30): ERC 0 errors; DRC unchanged (29: 6 `pth_inside_courtyard`, 2 silkscreen-to-edge, 1 silkscreen overlap, 20 library mismatches); schematic parity 1 finding (SW1's NC pin). R1's value and the note above the green bank were changed with Konnect; R1's value is on the Fab layer only, so the copper, silkscreen and gerbers are unchanged.
- After the silkscreen cleanup (RX-23, 2026-12-21): `combined` has no silkscreen findings. `combined_usbc` has 14 left, of 63: the outlines of D15, D16, D115, D116 and R103, whose surface-mount and through-hole footprints overlap on purpose. Those drawings match KiCad's own libraries, and cutting them would only trade the 14 for 5 library-mismatch findings; JLCPCB takes ink off the pads itself.
- Not built.

## Cost model (2026-12-14)

Generated by `report/cost_model.py` from each board's JLCPCB quote (its `board.json` "quote" and "cost") and the design's battery and options (`design.json` "battery", "cost_options", "cost_note"); the tables between the model markers are rewritten by `.venv/Scripts/python.exe report/cost_model.py --design RowKraft --write`, so don't edit them by hand. The same assumptions as the d18650 report's cost model: bare boards at JLCPCB's prices for each batch size (scaled to the $13.00 these quotes showed for 10), duty at JLCPCB's flat 35 % on the boards and 90 % on the stencil, 8.25 % sales tax on everything and the shipping, JLCPCB shipping at $30 + $1 a board, and $40 brokerage per order. Parts, assembly and fees scale from the quote: one setup, stencil, fixture and feeder charge per assembly order, the rest per board. Hand-fitted parts bought in the US pay sales tax but no duty. The reference, RowKraft's pair of boards, is $70 a pair plus $10 shipping a order, with tax.

A boat takes two boards: the bow build and the stern build of the same board. Each build has its own parts list, so it is its own assembly order with its own setup fees. Only the bow builds are quoted (`combined/fab/quote.md`, 2026-12-24, the `jlcpcb` build; `combined_usbc/fab/jlcpcb/quote.md`, 2026-12-24 23:06, the surface-mount build); the stern build, with white Cree LEDs, is priced as its bow build. Each board adds its hand-fitted parts (USB-B board: J1 and SW1, $7.04; USB-C board: SW1, $4.39) and the YDL cell ($2.40 at 4 to 9, $2.10 at 10, $1.95 at 50, $1.65 at 100, plus duty; freight from China not known, left out).

**JLCPCB cost per board, without the setup fees** (bare board, parts and assembly; no cell, no hand-fitted parts, no shipping or duty)

<!-- model: per_board -->
| Boards per order | A: RowKraft Beacon board (bow) | A: RowKraft Beacon board (stern) | B: RowKraft Beacon board, USB-B or USB-C, lever switch or push button (bow) | B: RowKraft Beacon board, USB-B or USB-C, lever switch or push button (stern) |
| --- | --- | --- | --- | --- |
| 5 | $5.31 | $5.31 | $5.99 | $5.99 |
| 10 | $4.53 | $4.53 | $5.21 | $5.21 |
| 20 | $4.27 | $4.27 | $4.95 | $4.95 |
| 50 | $4.01 | $4.01 | $4.69 | $4.69 |
| 100 | $3.88 | $3.88 | $4.56 | $4.56 |
<!-- end model -->

<!-- model: breakdown -->
**Option A (USB-B board): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $300 | $40 | $40 | $91 | $29 | **$500** |
| 10 | 20 | $429 | $50 | $40 | $112 | $41 | **$672** |
| 15 | 30 | $560 | $60 | $40 | $135 | $53 | **$849** |
| 20 | 40 | $692 | $70 | $40 | $158 | $66 | **$1,025** |
| 25 | 50 | $814 | $80 | $40 | $177 | $77 | **$1,188** |
| 30 | 60 | $942 | $90 | $40 | $198 | $89 | **$1,360** |
| 50 | 100 | $1,425 | $130 | $40 | $271 | $134 | **$2,001** |
| 100 | 200 | $2,669 | $230 | $40 | $470 | $250 | **$3,659** |

**Option B (USB-C board): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 10 | $305 | $40 | $40 | $102 | $29 | **$516** |
| 10 | 20 | $415 | $50 | $40 | $126 | $40 | **$670** |
| 15 | 30 | $526 | $60 | $40 | $151 | $50 | **$828** |
| 20 | 40 | $638 | $70 | $40 | $176 | $61 | **$985** |
| 25 | 50 | $741 | $80 | $40 | $197 | $71 | **$1,129** |
| 30 | 60 | $849 | $90 | $40 | $221 | $81 | **$1,282** |
| 50 | 100 | $1,254 | $130 | $40 | $304 | $120 | **$1,847** |
| 100 | 200 | $2,301 | $230 | $40 | $527 | $220 | **$3,317** |

**Both options, delivered**

| Boats | A: bow board | A: stern board | A: order total | B: bow board | B: stern board | B: order total | Lower-cost option |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | $49.97 | $49.97 | $500 | $51.64 | $51.64 | $516 | A, by $16 |
| 10 | $33.62 | $33.62 | $672 | $33.51 | $33.51 | $670 | B, by $2 |
| 15 | $28.30 | $28.30 | $849 | $27.59 | $27.59 | $828 | B, by $21 |
| 20 | $25.63 | $25.63 | $1,025 | $24.63 | $24.63 | $985 | B, by $40 |
| 25 | $23.76 | $23.76 | $1,188 | $22.58 | $22.58 | $1,129 | B, by $59 |
| 30 | $22.66 | $22.66 | $1,360 | $21.36 | $21.36 | $1,282 | B, by $78 |
| 50 | $20.01 | $20.01 | $2,001 | $18.47 | $18.47 | $1,847 | B, by $154 |
| 100 | $18.30 | $18.30 | $3,659 | $16.59 | $16.59 | $3,317 | B, by $342 |
<!-- end model -->

**Delivered cost per boat**, both lights with their cells and hand-fitted parts (the lowest in each row in bold)

<!-- model: per_boat -->
| Boats | A: USB-B board | B: USB-C board | RowKraft |
| --- | --- | --- | --- |
| 5 | $99.95 | $103.27 | **$77.94** |
| 10 | $67.25 | **$67.02** | $76.86 |
| 15 | $56.60 | **$55.19** | $76.50 |
| 20 | $51.27 | **$49.27** | $76.32 |
| 25 | $47.52 | **$45.16** | $76.21 |
| 30 | $45.32 | **$42.73** | $76.14 |
| 50 | $40.01 | **$36.95** | $75.99 |
| 100 | $36.59 | **$33.17** | $75.88 |
<!-- end model -->

## Files
| Path | Holds |
|---|---|
| `gen/build.py` | Retired 2026-12-12: wrote the first version of `combined/` (KiCad 7). Kept for the record; it refuses to run |
| `combined/kicad/` | KiCad 10 project, `RowKraft.pretty` (switch and cell footprints), `netlist.md`, `schematic.png`, `schematic.pdf`, `board_top.svg` (USB face), `board_bottom.svg` (battery face) |
| `combined/fab/` | `RowKraft_combined_gerbers.zip`, `bom.csv` (bow build, matches the schematic) and its renders, `drc_report.txt`, the quote and the parts studies |
| `combined/fab/stern/` | `bom.csv` for the stern build (RX-10); same gerbers |
| `combined/fab/jlcpcb/` | The JLCPCB-assembled bow build: `bom.csv`, `cpl.csv`, `RowKraft_combined_gerbers.zip`, `board_commit.txt` (the commit the gerbers were made from). Gerbers made again 2026-12-16 with `common/fab/fab_outputs.py`, under the names the other boards use (`.gbr`, separate PTH and NPTH drill files): same copper, mask, paste, outline, holes and silkscreen as the set quoted on 2026-12-12. `../RowKraft_combined_gerbers.zip` is a copy: copy it again after a new run |
| `combined_usbc/` | Board variant of `combined/` for a USB-C socket: `board.json` (`variant_of`, with the parts and nets allowed to differ) and the KiCad project, with J2, R5, R6 and the SW2 holes added (RX-12). Its silkscreen says how a bow light goes in the tube (AG-223): the USB face (red) to port, the battery face (green) to starboard. `3dmodels/make_700c_model.py` draws the push button. |
| `combined_shortusbc/` | Board variant of `combined_usbc/` at 55 x 99 mm: `board.json` (`variant_of`, the moved parts in `differs`) and the KiCad project; `fab/` has the renders and `fab/jlcpcb/` the gerbers, BOM, CPL and `quote.md`. |
| `combined_usbc/fab/` | `bom.csv` for its bow build, and `usbb/`, `sealed/`, `sealed_leads/` and `stern/` for the others, with renders ("Builds"); `jlcpcb/` has the gerbers, JLCPCB BOM and CPL, and `quote.md` |
| `sim/` | `runtime_model.py`, the run-time model (moved from the deleted assemblyRequired design, 2026-12-12): every build with `--build original|bow|jlcpcb|stern`, the 18650 study with `--study 18650`, and each build's switch current against the switch options |
| `reference/` | Rectified photos of the RowKraft board; unrectified photos of the Water Buffalo predecessor board |
