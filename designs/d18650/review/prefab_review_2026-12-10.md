# d18650 combined board: independent pre-fabrication review, 2026-12-10

**Fixed on the board the same day** (DL-18 to DL-20, DF-6): C21 turned round (S1, 18.8 to 5.2 mm), paste on the USB shell pads (S2; it only tacks the legs, which still need hand soldering, DF-6), a ground via beside C8 (O1, 10.2 to 9.6 mm) and larger jumper labels with a line between them (O3). Later that evening J1 and J2 were replaced by Amphenol sockets with 2.10 mm legs (DA-26), so S2 and O8 describe the old part. The rest of this note describes the board before these changes.

Done by a review subagent on copies of the files. Checked again by script on the board file afterwards:

- **S1 confirmed** (18.8 mm), but the suggested fix needs more than vias: F.Cu carries other nets under U1's ground pad, and the nearest spot with ground on both sides is 5 mm away. One via beside C21 and one at (48.4, 43.0) only bring it to 11.7 mm. Moving C21, or clearing F.Cu under U1, is needed for a short loop.
- **S2 confirmed:** none of the eight shell pads has a paste opening.
- **O1 confirmed** (10.2 mm from C8's ground pad to U4's ground pin, through two vias), and so are **O3's** text sizes.
- The other findings were not checked a second time.
- S3's last point needs no change: `References.md` already says D32's datasheet symbol has pin 1 as the anode.

Coordinates are in the drill/place origin frame (x 0.8 front/LED edge, y 0 USB end). "NEW" means not in `REVIEWS.md` before this review. All work was done on copies; nothing in the repository was changed.

## (a) Verdict

**No critical fault found. The board can be fabricated as a prototype**, with two things to do first:

1. Add ground vias at the charger's input capacitor C21 (S1). It is a small layout change.
2. Ask JLCPCB how the USB-C shell legs will be soldered (S2). As drawn, they get no solder paste.

Pinouts, polarity, BOM, placement file, ERC, DRC and fab limits pass. The committed `gerbers.zip` matches the current board.

## (b) Findings

### Critical

None.

### Should fix

**S1. Charger input capacitor C21 has a long ground return (NEW)**
- Location: U1 (43.5, 44.25) and C21 (47.75, 41.0), B.Cu.
- Evidence: C21 to VIN is 2.5 mm, but C21's GND pad to U1's ground pad is about 19 mm along the copper. The pour goes up and round L3, because the VBUS track and via cut the direct way. There is no GND via in x 36-56, y 28-52, so F.Cu gives no shortcut. I measured this with a shortest-path script and confirmed it on the rendered layer. C1 is the other VBUS capacitor, about 18 mm away. The IP2312U datasheet asks for the input capacitors close to the chip with the smallest possible ground loop. `review/routing_2026-12-09.md` gives 8.2 mm for this loop, which fits the straight-line distance, not the copper.
- Consequence: more ringing and noise on VIN while charging. U1's VIN absolute maximum is 6.5 V (9 V pulse) and its over-voltage cutoff is 5.6 V, so the margin is modest. Charging will probably work; I did not simulate the ringing.
- Fix: put 2 GND vias beside C21.2 and 2-4 in or beside U1's ground pad, joined through the F.Cu pour. Check F.Cu is clear there. Or re-place C21 so its GND pad faces C24.2 and U1's pad. Then refill, run DRC, and regenerate the gerbers.

**S2. J1/J2 shell legs: no solder paste, and shorter than the board is thick**
- Known for the preliminary board (N3: legs short). Missing from the d18650 list; the paste point is NEW.
- Location: J1 (45.5, 7.8), J2 (32.3, 7.8), pads SH.
- Evidence: the SH pads are on copper and mask only. The datasheet recommends a 0.8 +/-0.10 mm board; the legs reach 1.34 mm below the seat and the board is 1.6 mm. `design.json` counts the 8 shell pins as machine-placed, and the quote has no hand-solder charge.
- Consequence: unless JLCPCB adds paste or solders by hand, the six small signal pads take all the plug force. The joint also cannot be seen from the far side. Some stock KiCad USB-C footprints omit this paste too, so JLCPCB may already handle it; I could not confirm that.
- Fix: ask JLCPCB before ordering. Otherwise add paste on the SH pads (component side). Inspect and touch up the shell joints on arrival. Add it to BO-2.

**S3. No LED polarity note with the order**
- Partly known: `quote.md` "Before ordering" asks for a note, preliminary S9. BO-2 does not list it.
- Evidence: the red 2835 (C2827313: D4-D17, D31, D33) has its corner mark at the **anode**, while the board's silkscreen dot is at the **cathode**. D32 (C440443) is the other way: its chamfer is at the **cathode**. I checked D32 in the datasheet tape drawing and in JLCPCB's own footprint preview; they agree, so the board and placement are right.
- Consequence: an operator who matches mark to dot would reverse the red LEDs (14 sidelight, 2 indicators). The placement file itself is correct.
- Fix: assembly note: "Red 2835 (C2827313): package corner mark = anode, goes opposite the silkscreen dot. D32: chamfer = cathode, at the dot." Also correct the project's note that D32's datasheet calls pin 1 the cathode: the datasheet symbol has pin 1 as anode, JLCPCB's symbol has pin 1 as cathode.

### Optional

| ID | Location | Evidence | Consequence | Fix | Known? |
|---|---|---|---|---|---|
| O1 | U4 (14.75, 94.75), C8 output loop | C8.2 to U4.4 is about 10.5 mm through two single vias (16.78, 93.08) and (13.61, 96.6); the COMP_GW track cuts the B.Cu pour. DL-3 says 10.0 mm for the whole loop, with no vias. The red driver U3 is fine (4.2 mm) | More ringing than simulated. The switch pin is rated 40 V, so damage is unlikely | Second GND via at each end, or reroute COMP_GW. Re-measure the loop and rerun `ringing.py` | NEW; contradicts DL-3, probably since DL-9's reroute |
| O2 | U4, C7 (13.5, 99.25) | C7.1 to the VIN pin is about 14 mm with 2 vias (5.6 mm straight). TI's datasheet asks for the capacitor close to VIN | Some supply noise at U4 | 100 nF at U4.1 in the next revision | NEW |
| O3 | Jumper labels STERN/NAV/8HR/FULL, y 14.5 | 0.9 mm high, 0.135 mm stroke; JLCPCB's minimum is 1.0 and 0.15 mm. NAV (x 37) and 8HR (x 41) read as one label | May print poorly; a cap could go on the wrong way | Enlarge, and separate NAV from 8HR | NEW |
| O4 | J3/J4 | SMD-only 2.0 mm headers with no locating pegs | Pads could peel when a cap is pulled | Hold the header while changing caps; fine for rare use | NEW |
| O5 | GND pads joined solidly to the pour | No thermal relief anywhere | Reflow risk is low at 0805; hand rework of J3.3, J4.3, SW1 and the USB shells needs a strong iron or preheat | Accept for prototypes | DL-2 |
| O6 | BT1 vias in pad | 5 vias in BT1.1 (the notes say 4), 1 in TP2 | Slight solder wicking | Accept; correct the count | DL-8, DL-9 |
| O7 | SW1 KSC641J | Contact minimum 1 mA; the board passes about 40 uA | Possible unreliable presses with age | Alps part already proposed | DO-12 |
| O8 | J1/J2 C3020034 | 296 in stock at LCSC today; 20 needed. Others fine (table below) | Could run out; footprint is specific to it | Reserve before ordering | NEW |
| O9 | Enclosure bore | Fit assumes 55 mm; board is 55.0 mm (routing +/-0.2 mm) | A bore of exactly 55 mm leaves no room for the board itself | Measure the tube (test plan A1, A2) before ordering | CS-3 |

## (c) Checklist

| Item | Result | How checked |
|---|---|---|
| 1. IC pinouts U1-U6, U9 | Pass | Datasheet pins against pads and nets |
| 1. Transistors Q1-Q10 | Pass | AO3400A (UMW), AO3401A, AO3422 datasheets: 1 G, 2 S, 3 D |
| 1. Diodes and LEDs | Pass; note S3 | Cathode marks against pads and nets |
| 1. BT1, USB-C, headers, SW1, inductors, NTC | Pass except S2 | Datasheet land patterns where the text or drawing was readable |
| 2. BOM existence, MPN, value, rating, package | Pass | All 39 part numbers against the local JLCPCB database |
| 2. BOM vs netlist vs cpl | Pass | Script: 124 parts in each, no differences in LCSC, MPN, reference, position or side |
| 2. cpl rotations | Pass | 22 differ from KiCad, exactly the list in `quote.md`. I did not redo the JLCPCB preview |
| 2. Lifecycle and stock | Pass; O8 | Live LCSC pages for 18 parts, all listed as normal. Some Samsung capacitors are not for new design (DA-23) |
| 3. Decoupling | Fail S1; O1, O2 | Shortest copper path, then rendered layers. U2, U3, U5, U6, U9 acceptable |
| 3. Acute angles | Pass | Only at pad, via and teardrop joins |
| 3. Ground islands | Pass | Every pour island has at least one GND via; some have only one |
| 3. Vias in pads | Pass with O6 | Script |
| 3. Thermal relief | Accepted, O5 | Zone settings |
| 4. Connector direction and edge | Pass | USB fronts flush with the top edge; header pins point to the top edge |
| 4. Jumper labels vs netlist | Pass, O3 | NAV/STERN and FULL/8HR each select what they say |
| 4. Crossed signals | Pass | No TX/RX or SPI on this board. CC1 and CC2 each have their own 5.1k to GND. Cell + and - match the holder |
| 5. Heights vs tube wall, both faces | Pass for a 55 mm bore, O9 | See the table below |
| 5. Edge zone | Pass | R36 and R39 only, both known |
| 5. Mounting holes | None, by design | Board is held by the tube |
| 5. USB plug and cap access | Pass | Sockets 13.2 mm apart: two plugs of the maximum 12.35 mm width just fit. Caps pull toward the open end |
| 6. ERC, DRC | Pass | 0 ERC; 0 DRC, 0 unconnected, 0 parity, on the copy |
| 6. Fab limits | Pass except O3 | https://jlcpcb.com/capabilities/pcb-capabilities ; table below |
| 6. Gerbers up to date | Pass | Re-exported: all 9 layers and both drill files match `gerbers.zip` apart from header lines |

**Wall clearance, board centred in a 55 mm bore (radial, mm)**

| Part | Height | Clearance |
|---|---|---|
| BT1 holder, chamfered top corner | 14.86 | about 1.5 |
| 18650 cell (project's figure) | axis 9.85-10.3 | 1.2-1.5 |
| SW1 | 7.7 | at least 2.8 |
| J1 | 4.76 | at least 3.7 |
| All others | 4.0 or less | more |

The holder passes only because its end profile is chamfered. A square 20.65 x 14.86 mm block would hit the wall by about 0.5 mm. The datasheet does not dimension the chamfer; the project scaled it from the drawing (full width to 8.1 mm, 15.6 mm wide at the top), and my view of the drawing agrees in shape.

**Fab limits**

| Feature | Board | JLCPCB limit |
|---|---|---|
| Track / gap | 0.20 / 0.15 mm | 0.10 / 0.10 |
| Via pad / hole | 0.6 / 0.3 mm | hole + 0.1, 0.15 preferred |
| Mask bridge (white) | 0.15 mm at U6 | 0.13 (DF-4) |
| Copper to routed edge | about 0.3 mm | 0.2 |
| Hole to hole | 0.59 mm | 0.45 for pad holes |
| Shell slots | 0.6 x 1.3 mm, ring 0.25 or more | 0.5 wide, ring 0.18 (0.25 preferred) |

**Live LCSC stock, 2026-12-10:** C3020034 296; C17387904 (D1-D3) 794; C917590 (J3/J4) 1,040; C341029 (L3) 1,450; C2988620 (BT1) 1,501; C7425509 (U6) 2,485; C154943 (U2) 5,940; C2827313 (red LED) 9,600, 140 needed; C277905 9,725; C226344 11,740; C17809 12,600; C58756 (U3/U4) 16,692; C5220765 28,380; C440443 29,630; C605432 50,630; C167971 60,410; C49247664 99,680; C98190 2.37 million.

**Datasheets read:** IP2312U_VSET, XB5352A, SSP61C, TPS61165, AiP74LVC1G74, 74HC14 (Nexperia), AO3400A (UMW), AO3401A, AO3422, SS54, SMF5.0A, DSK16, NTC HNTC0805, BH-18650 holder, USB-C socket, XKB header, KSC6, YNR5040, and the LEDs (red 2835, white OSRAM GW JTLPS1, green OSRAM LV CRBP.01, green TOGIALED 3528).

## (d) Not checked

- The real tube: bore, taper and straightness have not been measured.
- The holder's chamfer and the cell's height in it: not dimensioned in the datasheet. Check with a real holder.
- FNR5040S inductor (L1/L2) and jumper cap C5664: datasheets are images I did not read. L1/L2 use KiCad's footprint for that part.
- Resistor and capacitor datasheets: ratings taken from the JLCPCB database only.
- JLCPCB's handling of the USB shell legs, and its placement preview (sign-in and upload were out of scope).
- No simulation was rerun. S1's and O1's effect on ringing is a judgement, not a calculation.
- On the first board, measure the full-charge voltage, VIN ringing at U1 while charging, and each USB shell joint.
