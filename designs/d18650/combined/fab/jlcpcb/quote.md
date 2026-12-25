# JLCPCB: d18650 combined board

**Gerbers since 2026-12-24, evening (rounded tracks):** made again from commit 00e5d42, with the corners of the long and wide tracks rounded (DL-34). Only the two copper layers changed, and the commit, code and date printed in the silkscreen; mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. Quoted late the same evening (eleventh quote, below): $283.36 for 10 boards, 6 cents less, all of it in the parts. **The JLCPCB cart entry (not ordered) has these gerbers.**

**The files quoted on 2026-12-23 and 2026-12-24** (the eighth to tenth quotes, below; the eleventh has the rounded tracks) were the gerbers made from commit 7f2d409 (`gerbers.zip`, called `d18650_combined_gerbers.zip` since later on 2026-12-24) and the present `bom.csv` and `cpl.csv`.

**`port_face/` since 2026-12-24:** a shorter `bom.csv` and `cpl.csv` for Economic assembly, which fits one side only: the rows of the port face, copied unchanged from the full list, with the same gerbers. Quoted below at $143.52 for 10 boards; the 14 parts of the cell face are then fitted by hand (DO-26). If a part changes in the full list, change it there too.

**C23 since 2026-12-23:** changed from 10 µF (C15850) to 22 µF (C98190, the part C14, C21, C22 and C24 already use) (DO-18). `bom.csv` now has four C15850 and five C98190 per board; no part line is added or removed, and `cpl.csv` is the same. DO-18 put the difference at about $0.17 on 10 boards; in the eighth quote the two lines together cost $0.15 more than in the seventh, and the whole parts list one cent less. The gerbers were made again from commit 7f2d409 the same day. Three of their files differ from the b6abaec ones described next (F_Cu, B_Cu, B_Silkscreen): they carry the printed commit, its QR code and the date. Before that printing, the board gave the same gerber and drill files as before the change.

**Gerbers since 2026-12-21 (silkscreen cleanup):** made again from commit b6abaec, with the printing tidied on both faces (DL-30). Only the two silkscreen layers changed; copper, mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. Not quoted on their own: the eighth quote is the first with this printing.

## Order notes (in the cart entry since 2026-12-24)

The three notes are in the cart entry as its assembly remark, added at the user's request on 2026-12-24. The field takes 500 characters, so they were shortened to this text (497):

> 1) J1,J2 (C3197666): after reflow please hand-solder all 4 shell legs of each from the top side, filling the slots; check the contact row under the body. 2) D4-D9,D12-D17,D31,D33 (C2827313): corner mark = ANODE, board dot = CATHODE (pin 1). Placement file is correct, do not turn them. 3) J1,J2 legs stick out 0.5mm on the top side, by SW1 and BT1. Which side is soldered first? Will the stencil sit flat? Does BT1 need glue, fixture or hand soldering? Please confirm 1) and 3) and any extra cost.

Nothing is ordered, and JLCPCB has not answered. The form marks the remark "Quote after review": any charge for it is set after JLCPCB reviews the order, and is not in the total. To have the answers and the price before paying, ask JLCPCB separately. The full texts:

**USB-C shell legs (DF-6).** Not confirmed or priced by JLCPCB. The [price list](https://jlcpcb.com/help/article/pcb-assembly-price) read on 2026-12-10 gives $3.58 labour per order plus $0.0164 a joint, so about $5 for 80 joints on 10 boards; not in the quote below.

> J1 and J2 (C3197666): after reflow, please hand-solder all 4 shell legs of each socket from the top side, so the plated slots are filled with solder. Please confirm you can do this, and the cost. The second row of contacts is under the body, so please check those joints too.

**Red LED polarity (DF-7).**

> D4-D9, D12-D17, D31 and D33 (C2827313): the corner mark on this part is its ANODE (+). The dot printed on our board marks the CATHODE (-), pin 1. The rotations in our placement file are correct. Please do not turn these LEDs to line the corner mark up with the dot.

**Soldering order (DF-11).**

> J1 and J2 (C3197666, bottom side) have shell legs 2.10 mm long, so they stick out about 0.5 mm on the top side, where J2's legs stand around the push button SW1 and the cell holder BT1 (C2988620) is also fitted. Which side do you solder first? Will the legs keep the stencil off the board, and does BT1 need glue, a fixture or hand soldering? Please confirm any extra cost.

## Online quote, 2026-12-24, 23:00 (eleventh quote)

**Status:** the first quote with the rounded tracks (gerbers of commit 00e5d42). JLCPCB's website, signed in, same options as the tenth quote: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides, Confirm Parts Placement at its default. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "d18650_combined_gerbers_Y13", assembly number SMT026122561127-14…. The cart was empty when it was opened, with no orders in the account's history, so this is a new entry and not a change to the old one. Files: the committed ones, under their own names. The order notes above are in the entry as the assembly remark.

All 44 BOM lines were matched and ticked, none short of stock. In the placement preview both sides were looked at; nothing was visibly off its pads and nothing was moved.

| Item | Price | Change |
|---|---|---|
| PCB (engineering $4.00, finish $1.50, boards $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (42 items, with JLCPCB's spares) | $129.00 | -$0.06 |
| Feeders loading fee ($1.55 × 42) | $65.10 | |
| SMT assembly | $7.10 | |
| Packaging | $0.52 | |
| Special components fee | $0.60 | |
| **Total before shipping** | **$283.36** | **-$0.06** |

The single lines are in `quote_lines.json`, and add up to $129.00. They were read from the parts list the cart entry opens, except three that it shows for only some of the pieces bought: C5220765 ($2.40 for 88) and C49678 ($1.09 for 90) are from the BOM step, and C2827313 is worked out, 148 pieces at $0.045 = $6.66. Build time: PCB 24 hours, assembly 3 to 4 days. Weight 1.73 kg.

**Not in the quote:** the same as for the tenth quote: conformal coating, hand-soldering of the USB-C shell legs (DF-6; asked for in the remark, which JLCPCB prices after reviewing the order), SW3 and J5.

## Online quote, 2026-12-24, later (tenth quote)

**Status:** JLCPCB's website, signed in, same options as the ninth quote: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides, Confirm Parts Placement at its default. **Saved to the JLCPCB cart at the user's request, not ordered** (gone from the cart by late evening, cause unknown; the eleventh quote's entry replaces it): entry "d18650_combined_gerbers_Y8", assembly number SMT026122466379-14…; since the order notes were added the same day, "d18650_combined_gerbers_Y12", assembly number SMT026122466466-14…, with the same options and price. The Y8 entry replaced that of the ninth quote, which was no longer in the cart. Files: the committed ones, under their own names. The order notes above are in the entry as the assembly remark.

All 44 BOM lines were matched and ticked. In the placement preview both sides were looked at; nothing was visibly off its pads and nothing was moved.

| Item | Price | Change |
|---|---|---|
| PCB (engineering $4.00, finish $1.50, boards $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (42 items, with JLCPCB's spares) | $129.06 | -$0.25 |
| Feeders loading fee ($1.55 × 42) | $65.10 | |
| SMT assembly | $7.10 | |
| Packaging | $0.52 | |
| Special components fee | $0.60 | |
| **Total before shipping** | **$283.42** | **-$0.25** |

The single lines were not written down, so `quote_lines.json` had the lines of 2026-12-23 scaled by 1.0033 to the new component total until the eleventh quote. Build time: PCB 24 hours, assembly 3 to 4 days. Weight 1.73 kg; the cart's shipping estimate was $25.68.

**Not in the quote:** the same as for the ninth quote: conformal coating, hand-soldering of the USB-C shell legs (DF-6; asked for in the remark, which JLCPCB prices after reviewing the order), SW3 and J5.

## Online quote, 2026-12-24, Economic, port face only (`port_face/` list)

**$143.52 for 10 boards ($14.35 a board), against $283.67 for the full list the same day**, with 14 more parts a board left to fit by hand. JLCPCB's website, signed in. **Nothing saved to the cart, nothing ordered**; the full list in the cart stays the reference, and the cost model still uses it.

Files: `d18650_combined_gerbers.zip` (stamped 7f2d409, the ones then in the cart; read as 2 layers, 109 x 55 mm) with `port_face/bom.csv` and `port_face/cpl.csv`: the full list without the parts of the cell face, 37 lines, 36 part numbers, 115 parts a board, all on the port face (B.Cu, JLCPCB's bottom side). Every row is a row of the full list, unchanged.

**Options:** FR-4, 2 layers, 1.6 mm, white mask, HASL with lead, 1 oz, tented vias, PCB Qty 10; PCB Assembly Economic, **Bottom Side** ("Both Sides" was greyed out), PCBA Qty 10, tooling holes by JLCPCB, Confirm Parts Placement No, no conformal coating, no board cleaning, everything else default. JLCPCB took the bottom side on Economic, which had not been tried before.

**Lead-free:** this time the page offered white mask on Economic with the other finishes too: lead-free HASL $1.40 more ($11.20 for the boards) and ENIG $18.00 more ($27.80). With lead-free HASL the total would be about $144.92, a sum of the page's figures, not a quote of its own.

**BOM step:** 37 lines read, 37 confirmed, no part refused. Three lines came up unticked with quantity 0 and were ticked: the two C2827313 lines (red LEDs; "Multiple lines in the BOM have been matched to the same part. Please check if the matching is correct.") and J1/J2 C3197666 ("The processing of this component is difficult. A special component fee of $0.0300 per piece will be charged.").

**Placement preview (2D, bottom side).** Every part is on its pads, J1 and J2 with their mouths at the top edge. The upper part of the board was looked at zoomed in, the lower part only at whole-board zoom; its rows are the ones the Standard quotes were checked with. Nothing moved. **Before an order, choose "Confirm Parts Placement: Yes".**

| Line | Economic, port face only | Standard, both sides (ninth quote, 2026-12-24) |
|---|---|---|
| PCB (engineering $4.00, board $5.80) | $9.80 | $13.00 |
| Setup fee | $8.24 | $51.50 |
| Stencil | $1.55 | $16.54 (two sides) |
| Components (36 items, with JLCPCB's spares) | $70.15 | $129.31 (42 items) |
| Extended components fee (15 x $3.09) | $46.35 | feeders $65.10 (42 x $1.55) |
| SMT assembly | $5.84 | $7.10 |
| Special components fee (J1, J2) | $0.60 | $0.60 |
| Nitrogen reflow soldering | $0.99 | - |
| Packaging | - | $0.52 |
| **Total before shipping** | **$143.52** | **$283.67** |

Component lines (quantity bought): C1/C2/C4/C7 C15850 $0.88 (40), C5/C8 C377773 $0.55 (20), C6/C9 C5378 $0.28 (20), C10/C11/C13/C15/C18/C19 C49678 $1.10 (60), C14/C21-C24 C98190 $2.12 (58), C25/C26 C107145 $0.13 (20), C27 C28323 $0.17 (10), red D4-D9/D12-D17/D31 C2827313 $6.00 (134), white D24-D27 C5220765 $1.20 (44), D28/D29/D37 C22452 $1.30 (30), D30 C19077497 $0.42 (15), D32 C440443 $0.80 (14), D34-D36 C22466351 $0.67 (34), D38 C7420360 $0.22 (22), J1/J2 C3197666 $24.23 (20), L1/L2 C167971 $1.38 (23), L3 C341029 $1.13 (14), Q1/Q3/Q7-Q10 C347475 $2.13 (65), Q2/Q6 C15127 $1.58 (20), Q4/Q5 C37130 $3.18 (24), R1-R4/R24/R39-R41 C27834 $0.22 (80), R5/R20/R21/R23/R25-R27/R31/R33/R44/R45 C149504 $0.37 (110), R6-R8/R36-R38 C17710 $0.17 (60), R9/R14/R16 C17724 $0.14 (30), R10/R30 C17514 $0.06 (20), R11/R29/R47 C17513 $0.08 (30), R12/R13/R18/R19/R34/R35/R43 C17415 $0.25 (70), R15/R17/R42 C17809 $0.20 (40), R28 C17521 $0.05 (10), R32 C2934267 $0.11 (20), R46 C17557 $0.03 (10), U1 C605432 $3.14 (10), U3/U4 C58756 $11.23 (20), U5 C5605 $0.72 (10), U6 C7425509 $2.77 (10), U9 C277905 $1.16 (14); each is rounded to the cent here, and unrounded they add to $70.15. The page marked 18 part numbers as Extended and charged 15 fees. D30, D34-D36 and D38 are Preferred parts in the parts database, which would account for the three without a fee; the page does not say.

Weight 1.09 kg (full list 1.73 kg). Build time: PCB 24 hours, assembly 1-2 days.

**Not in the quote: the 14 parts of the cell face, 37 joints a board, fitted by hand.** The last column is what JLCPCB charged for them in the full list, for 10 boards (`quote_lines.json`; a share of the line where the port face uses the part too).

| Part | By hand | 10 boards |
|---|---|---|
| D1-D3, green OSLON | **Difficult:** thermal pad under the body, needs hot air or a hotplate | $35.11 |
| D20-D23, white 2835 | **Difficult:** large pads under the body, hot air; the large pad is the cathode | $1.20 |
| BT1, cell holder | Iron; last of the surface-mount parts | $12.82 |
| SW1, bow/stern button | Iron | $4.94 |
| U2, cell protector, SOT-23-5 | Iron with a fine tip | $1.04 |
| J3, 8-hour header | Iron | $0.78 |
| TH1, 0805 | Iron | $0.56 |
| D33, wrong-polarity red LED, 2835 | Hot air, or an iron on the pad edges; the corner mark is the anode | $0.48 |
| C3, 0805 | Iron | $0.17 |
| **Together** | 140 parts on 10 boards | **about $57** |

The seven hot-air LEDs set the brightness of the starboard and stern lights, and fitting them means heating a board that already carries parts on its other face. DigiKey lists the white LED as obsolete (4,762 in stock on 2026-12-23). In the US the 12 parts DigiKey sells come to $6.23 a board at its prices for 10 (`common/orders/kits.md`, `d18650_port_face_only_finish`: $11.33 with SW3, J5 and the jumper cap, which the full list needs too). BT1 and U2 are sold only at LCSC; at JLCPCB's prices they are about $1.39 a board. So the 14 parts cost about $57 to $76 for 10 boards, before shipping, and the saving of $140.15 comes down to **about $64 to $83 for 10 boards**, for 140 parts soldered by hand.

Also not included, as with the full list: SW3 and J5 ($5.04 a board), the jumper cap, two M3 screws and nuts for SW3, the cell, the USB-C sockets' shell legs (DF-6) and conformal coating (about $38, priced in the fifth quote). The soldering-order question about BT1 and SW1 (DF-11) does not arise with this list, since both are fitted by hand afterwards; J2's shell legs then stand next to SW1 when it is soldered.

**Landed, with the assumptions of the other one-sided quotes** (35 % duty, 8.25 % tax on goods and shipping, shipping taken as about $40, not quoted): duty $50.23, tax $15.14, **about $249, $24.89 a board**, against about $450, $44.97 a board, for the full list worked out the same way; both before the hand-fitted parts.

## Online quote, 2026-12-24 (ninth quote)

**Status:** JLCONE, JLCPCB's desktop app, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "d18650_gerbers_Y3", assembly number SMT026122464540-14…. Later that day the entry was gone from the cart, cause unknown; the tenth quote replaces it. Files: the same as in the eighth quote. The gerbers were uploaded from a copy named `d18650_gerbers.zip`, because a cart entry takes the file's name. Every file uploaded was byte for byte the committed one.

The board was read as 2 layers, 109 × 55 mm, and all 44 BOM lines were matched and ticked (129 parts, 42 part numbers). In the placement preview, both sides, every part was on its pads as before; nothing was moved.

| Item | Price | Change |
|---|---|---|
| PCB (engineering $4.00, finish $1.50, boards $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (42 items, with JLCPCB's spares) | $129.31 | +$0.68 |
| Feeders loading fee ($1.55 × 42) | $65.10 | |
| SMT assembly (363 joints) | $7.10 | |
| Packaging | $0.52 | |
| Special components fee | $0.60 | |
| **Total before shipping** | **$283.67** | **+$0.68** |

Only the parts' prices moved. The single lines were not written down this time, so `quote_lines.json` has the lines of 2026-12-23 scaled by 1.0053 to the new component total. Build time: PCB 24 hours, assembly 3 to 4 days. Weight 1.73 kg.

**Not in the quote:** conformal coating (about $38, see the fifth quote), hand-soldering of the USB-C shell legs (DF-6), and SW3 and J5, which are bought separately and fitted by hand (DF-12).

## Online quote, 2026-12-23 (eighth quote)

**Status:** JLCPCB's website, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. Not saved to the cart. Files: `gerbers.zip` (stamped 7f2d409, committed in bcee268), `bom.csv` (7f2d409) and `cpl.csv` (unchanged since 1ea9854) from this folder.

**Changed since the seventh quote:**

- C23 is 22 µF (C98190) instead of 10 µF (C15850) (DO-18). Each board now has four C15850 and five C98190; the number of part numbers is the same.
- The silkscreen was tidied on both faces on 2026-12-21 (DL-30), and the board carries its commit, a QR code of it and the date in copper and silkscreen. No copper track, pad, hole or outline changed.

JLCPCB read the gerbers as a 2-layer board of 109 × 55 mm and matched all 44 BOM lines (129 parts, 42 part numbers). The same five lines came up unticked and were ticked. Every line's cost is in `quote_lines.json`; they add up to the $128.63 below. The 10 µF line went from $1.32 to $1.10 and the 22 µF line from $1.75 to $2.12, $0.15 more together; small moves on other lines bring the parts to one cent less than before.

**Placement preview:** both sides looked at, the whole board and at a middle zoom. Every part sits on its pads and is turned as in the seventh quote's preview, C23 included. D29, D30, Q10 and U1 were not zoomed in on again: `cpl.csv` is the file whose check on 2026-12-17 found all four right. No change to `cpl.csv`.

| Item | Price | Change |
| --- | --- | --- |
| **PCB (10 boards)** | **$13.00** | none |
| **Assembly (10 boards)** | **$269.99** | -$0.01 |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (42 items, with JLCPCB's spares) | $128.63 | -$0.01 |
| Feeders loading fee ($1.55 × 42) | $65.10 | |
| SMT assembly | $7.10 | (363 joints) |
| Packaging | $0.52 | |
| Special components fee | $0.60 | |
| **Total before shipping** | **$282.99** ($28.30 per board) | -$0.01 |

The PCB price is an engineering fee of $4.00, $1.50 for the surface finish and $7.50 for the boards. Build time PCB 24 hours at no charge, assembly 3-4 days ($49.63 more for 2-3 days). Weight 1.73 kg. Shipping was shown as $25.68 by UPS Express Saver with duties paid; it is not in the total and the cost model works out its own. Not included: conformal coating (about $38, priced in the fifth quote), soldering the sockets' shell legs by hand (order note above), and SW3 and J5, bought and fitted by hand: $4.06 and $0.98 at DigiKey for 10 on 2026-12-17, $5.04 a board before tax, plus two M3 screws and nuts for SW3.

## Online quote, 2026-12-17 (seventh quote)

**Status:** JLCPCB's website, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. Not saved to the cart. Files: `gerbers.zip` (stamped 1ea9854), `bom.csv` and `cpl.csv` from this folder as committed in a002b23.

**Changed since the sixth quote:**

- The layout is turned round so the sidelights face the right way (DA-27), and the port side was tidied (DL-24), both on 2026-12-11. Nearly every row of `cpl.csv` changed.
- R46 (220 ohm, C17557) added on J3's supply pin (DA-29). Its twin on J4, R45, is now a 100k bleeder (C149504).
- R24 takes its supply from VBAT (DA-28). No part changed.
- The USB-C footprint has no extra mask opening, a round 0.80 mm peg hole and longer rear shell pads (DF-9); U1's ground pad and paste are smaller (DF-10).
- The top area is laid out as on updatedSimple/bowstern_smt (DL-31) and the lid turns the light on through a lever switch, with SW1 choosing bow or stern (DA-30). Added: D37 SS54 (C22452), D38 SD103AWS (C7420360), C27 1 uF (C28323), R47 1k (C17513). Removed: the jumper J4.
- SW3 (lever switch) and J5 (USB-B) are fitted by hand and are not in these files (DF-12).

JLCPCB matched all 44 BOM lines (129 parts, 42 part numbers). The same five lines came up unticked and were ticked. Every line's cost is in `quote_lines.json`; they add up to the $128.64 below.

**Placement preview:** both sides compared with the board's pin-1 and cathode marks. Every polarised part that could be seen fully is right. D29, D30, Q10 and U1 were only partly in view, so they were checked again the same day in a second upload of the same files, zoomed in on the bottom side: all four are right. U1's pin-1 dot and Q10's are on pad 1; D29's and D30's cathode bands and "−" marks are on pad 1 (VBUS), inside the closed end of the silkscreen bracket. No change to `cpl.csv`.

| Item | Price | Change |
| --- | --- | --- |
| **PCB (10 boards)** | **$13.00** | none |
| **Assembly (10 boards)** | **$270.00** | +$3.39 |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (42 items, with JLCPCB's spares) | $128.64 | -$1.46 |
| Feeders loading fee ($1.55 × 42) | $65.10 | +$4.65 (three more part numbers) |
| SMT assembly | $7.10 | +$0.20 (363 joints, were 354) |
| Packaging | $0.52 | |
| Special components fee | $0.60 | |
| **Total before shipping** | **$283.00** ($28.30 per board) | +$3.39 |

Build time PCB 24 hours at no charge, assembly 3-4 days ($49.63 more for 2-3 days). Weight 1.73 kg. Not included: conformal coating (about $38, priced in the fifth quote), soldering the sockets' shell legs by hand (order note above), and SW3 and J5, bought and fitted by hand: $4.06 and $0.98 at DigiKey for 10 on 2026-12-17, $5.04 a board before tax, plus two M3 screws and nuts for SW3.

## Online quote, 2026-12-10 about 10:30 pm Austin time (sixth quote)

**Status:** JLCPCB's website, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. Not saved to the cart. Files: `gerbers.zip`, `bom.csv` and `cpl.csv` from this folder.

**Changed since the fifth quote:** J1 and J2 are the Amphenol 12401598E4#2A (C3197666, DA-26) instead of C3020034, flush with the top edge, with new copper around them; R1-R4, R39 and R40 moved; C21 turned round (90° to 270°); one via; FID2 moved and the jumper labels reworded.

JLCPCB matched all 41 BOM lines (124 parts, 39 part numbers). The same five lines came up unticked and were ticked. Every line's cost is in `quote_lines.json`; they add up to the $130.10 below.

**Placement preview: J1 and J2 corrected (DF-8).** With KiCad's 0° both sockets were backwards, contacts at the board edge. Their `cpl.csv` rows are now 180° and Y -6.33; the board has 0° and -5.23, because JLCPCB's model has its reference point 1.1 mm away from KiCad's. After a new upload the pegs sit on their holes, the contacts on their pads, and the mouths are flush with the edge. The other parts look as in the fifth quote.

| Item | Price | Change |
| --- | --- | --- |
| **PCB (10 boards)** | **$13.00** | none |
| **Assembly (10 boards)** | **$266.61** | +$17.71 |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (39 items, with JLCPCB's spares) | $130.10 | +$17.10 (USB-C sockets $24.32, were $7.16) |
| Feeders loading fee ($1.55 × 39) | $60.45 | |
| SMT assembly | $6.90 | +$0.61 (354 joints, were 318) |
| Packaging | $0.52 | |
| Special components fee | $0.60 | |
| **Total before shipping** | **$279.61** ($27.96 per board) | +$17.71 |

Build time PCB 24 hours at no charge, assembly 3-4 days ($49.63 more for 2-3 days). Weight 1.73 kg. Not included: conformal coating (about $38, priced in the fifth quote) and soldering the sockets' shell legs by hand (order note above).

## Online quote, 2026-12-10 about 3 pm Austin time (fifth quote)

**Status:** JLCPCB's website, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv` and `cpl.csv` from this folder as committed in f900ac1, with every change listed under the fourth quote below. Saved to the cart later the same day at the same price, then deleted from it by the user without ordering: $261.90 + $40.72 UPS Express Saver shipping (estimate) - $20.00 coupon = $282.62. Import duty, shown at checkout, was a little under $100 (read by the user).

JLCPCB matched all 41 BOM lines (124 parts, 39 part numbers), including the new C917590 (J3, J4), C347475, C98190 and C17809. Unticked at first: BT1, J1/J2 and the three red LED lines, which share C2827313 ("Multiple lines in the BOM have been matched to the same part"). All were ticked. Every line's cost was read from the BOM step into `quote_lines.json`; they add up to the $113.00 below.

**Placement preview:** J3 and J4 sit on their pads with the pins toward the top edge (the USB-C end). D31 sits the same way round as D4 (same part and footprint angle), and D33 has its cathode mark in the same place relative to pad 1. Q9 and Q10 line up with their pads and pin 1 marks. No change to `cpl.csv`.

| Item | Price | Change |
| --- | --- | --- |
| **PCB (10 boards)** | **$13.00** | none |
| **Assembly (10 boards)** | **$248.90** | -$8.03 |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (39 items, with JLCPCB's spares) | $113.00 | -$9.63 |
| Feeders loading fee ($1.55 × 39) | $60.45 | +$1.55 (one more part number) |
| SMT assembly | $6.29 | +$0.05 |
| Packaging | $0.52 | |
| Special components fee (USB-C sockets) | $0.60 | |
| **Total before shipping** | **$261.90** ($26.19 per board) | -$8.03 |

Build time PCB 24 hours at no charge, assembly 3-4 days ($49.63 more for 2-3 days). Weight 1.73 kg. The quote form shows a lower "Desktop Price" for ordering in JLCONE ("From $11.00" against $13.00 for the bare boards; JLCPCB advertises $1-20 off an order).

**Conformal coating (priced, not included above): $38.07 more for 10 boards, $3.81 a board, making $299.97.**

| Item | Price |
| --- | --- |
| Conformal coating, both sides, acrylic, 50-200 µm, cleaning included | $17.61 |
| Flying probe test, which the form requires with coating ("Other Design", not EasyEDA) | $20.46 |

It adds 3 days. The page leaves both out of its Total Price. JLCPCB sprays the whole board unless a picture marks the areas to avoid, and needs 17 × 17 mm between an avoided area and a sprayed one. It does not guarantee that every joint is covered, and takes no complaints about a board that fails after coating if the soldering is good. See DO-15 in `review/REVIEWS.md`.

## Online quote, 2026-12-10 about 8 am Austin time (fourth quote)

**Status:** JLCPCB's own quote page, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv` and `cpl.csv` from this folder, with every change listed under the third quote below. Not saved to the cart.

JLCPCB matched all 39 BOM lines (122 parts, 38 part numbers). The same three lines came up unticked (BT1, D31/D33, J1/J2) and were ticked. Every line's cost was read from the BOM step into `quote_lines.json`; they add up to the $122.63 below.

**Placement preview, checked against the board's pads and nets:**

- **D36** shows its "+" on the D36-A pad and its cathode on GND, which is right. D34 and D35 (same part) are right too.
- **R39, R40, R41, R8, R11, R7 and R36-R38** (added or moved since the third quote) sit squarely on their pads.
- D28-D33, the LEDs and the ICs look as before. No change to `cpl.csv`.

| Item | Price | Change |
| --- | --- | --- |
| **PCB (10 boards)** | **$13.00** | none |
| **Assembly (10 boards)** | **$256.93** | -$6.60 |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (38 items, with JLCPCB's spares) | $122.63 | -$1.96 |
| Feeders loading fee ($1.55 × 38) | $58.90 | -$4.65 (three fewer part numbers) |
| SMT assembly | $6.24 | +$0.01 (327 joints, was 319; this count and the older ones are 9 too high, because D1-D3's paste openings were counted as pads) |
| Packaging | $0.52 | |
| Special components fee (USB-C sockets) | $0.60 | |
| **Total before shipping** | **$269.93** ($26.99 per board) | -$6.60 |

Build time PCB 24 hours at no charge, assembly 3-4 days ($49.63 more for 2-3 days). Weight 1.76 kg. Choosing 10 boards by script also clicks the 10-layer button, which switches the page to its advanced options; set 2 layers, tented vias and "Not Specified" via plating again.

**Since this quote (DA-21 and DA-22, not yet re-quoted):** R17 to 7.5 ohm, and the 8 hour jumper: J3 (3-pin header, C5160786, top side), Q9 and Q10 (AO3400A line), R42 (7.5 ohm, C17809), R43 (10 ohm line), R44 (100k line), R14 to 5.1 ohm and R15 to 7.5 ohm. `bom.csv` now has 41 lines on 40 part numbers (C5160786 and C17809 are new), 128 parts, 342 joints; `cpl.csv` has six new rows, with Q9 and Q10 turned as Q1-Q4 are, and J3 at 0°; SW2's row moved 0.92 mm (DL-17). By `report/cost_model.py`, about $5.60 more for 10 boards. At the next quote check J3, Q9 and Q10 in the placement preview. The jumper cap is not in the BOM and is fitted by hand. (J3's part and cap have changed since: DA-25 below.)

**Also since this quote (DA-23, not yet re-quoted):** Q1, Q3 and Q7–Q10 moved from C20917 to the UMW AO3400A (C347475, catalogue $0.033), and C14, C21, C22 and C24 from C45783 to the 16 V CL21A226MOQNNNE (C98190, catalogue $0.044). Still 41 lines on 40 part numbers; `cpl.csv` unchanged; `gerbers.zip` regenerated. By `report/cost_model.py`, about $4.20 less for 10 boards, counting Q9 and Q10. At the next quote check that both new numbers are matched.

**Also since this quote (DA-24, not yet re-quoted):** D31 and D33 moved from C440441 to the sidelight red LED (C2827313) on the 2835 footprint. Now 41 lines on 39 part numbers, still 128 parts; `gerbers.zip` regenerated. In `cpl.csv` D31 is 0° (as D4, also on the bottom) and D33 180° (the same part on top). At the next quote check both cathode marks in the placement preview: D31's toward GND, D33's toward BAT_RAW.

**Also since this quote (DA-25, not yet re-quoted):** the mode switch is now a jumper. SW2, U8, C12, C20 and R22 are gone, J4 is new, and J3 and J4 are both the XKB X4611WRS-03I-C40D28 (C917590, 2.0 mm right-angle header, top side, catalogue $0.065, 1,045 in stock on 2026-12-10); C5160786 is gone. Now 124 parts, 41 lines on 39 part numbers, 327 joints. `gerbers.zip` regenerated. In `cpl.csv` J3 is at (46, -18) and J4 at (32.3, -18), both 180°. By `report/cost_model.py`, about $7.30 less for 10 boards. At the next quote check in the placement preview that both headers' pins point toward the top edge (the USB-C end) and that all three legs sit on their pads. The caps are now 2.0 mm ones, two per board (for example C5664, about a cent, 134,744 in stock); they are not in the BOM and are fitted by hand.

## Online quote, 2026-12-09 about 4:30 pm Austin time (third quote)

**Status:** JLCPCB's own quote page, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv`, `cpl.csv` from this folder as committed in 634aff3 (the RC snubbers R34/C25 and R35/C26, the part-number merge of C4/C7, C14 and R6/R7 with R36-R38, standard 2 mm-mask fiducials, test pads). Not saved to the cart.

JLCPCB matched all 42 BOM lines (118 parts). The same three lines came up unticked as before (BT1, D31/D33, J1/J2) and were ticked; JLCPCB pools D31 and D33 under one part number, so it bills 41 items. The placement preview showed every part on its pads on both sides, polarity marks as before. Every line's cost was read from the BOM step into `quote_lines.json`; they add up to the $124.59 below.

Since this quote: R7 and R36-R38 were moved as a row toward the board edge so the 'Port' label could be centred (`gerbers.zip` bottom layers and four `cpl.csv` rows updated). Part numbers, quantities and joints are unchanged, so the price is too.

Also since this quote (DA-14, not yet re-quoted): R9 to 5.1 ohm on the R16/R17 line (C17724) and R20, R21, R25, R26 to 100k on the R5 line (C149504), removing C137529 and C17713; C5, C8, C14 to the Basic X5R C377773 in place of C2762602. `bom.csv` now has 40 lines on 39 part numbers; `design.json` changed_after_quote prices it at about $5 less per 10-board order.

Also since this quote (review fixes DA-15 to DA-17, not yet re-quoted): R39 and R40 added on the 5.1k line (C27834), R23 moved from the 1M to the 100k line (C149504), R8 and R11 moved to the cell contacts (R8 is now on the bottom side). `bom.csv` still has 40 lines on 39 part numbers, now 120 parts; about $0.15 more per 10-board order. Check the four changed `cpl.csv` rows (R8, R11, R39, R40) in the placement preview at the next quote.

Also since this quote (review fixes DA-18 to DA-20, not yet re-quoted): R31 82k to 100k on the R5 line (C149504), removing C17840; R24 1k to 5.1k on the R1 line (C27834); C14 to 22uF on the C21 line (C45783); Q3's source rerouted (`gerbers.zip` copper and plated drill files, three more vias). `bom.csv` now has 39 lines on 38 part numbers, still 120 parts. No part moved, so `cpl.csv` is unchanged. By `report/cost_model.py`, about $1 less per 10-board order (one feeder fee less, dearer C14).

Also since this quote (DA-18, not yet re-quoted): R41 added on the 5.1k line (C27834) and D36 on the D34/D35 line (C22466351), both on the bottom side near R11. `bom.csv` still has 39 lines on 38 part numbers, now 122 parts; `cpl.csv` has the two new rows, with D36 at 0° like D35 (same orientation on the board); `gerbers.zip` regenerated (bottom copper, mask, paste and silkscreen changed). About $0.35 more per 10-board order at the quote's line prices. Check D36's cathode mark and R41 in the placement preview at the next quote.

Also since this quote (DL-16, 2026-12-10, not yet re-quoted): 40 GND vias and a fuller ground pour around the LEDs, and part of the `DW_VCC` track moved (`gerbers.zip` copper and plated drill files). No part changed; `bom.csv` and `cpl.csv` are the same. JLCPCB's page reads the new gerbers as a 2-layer board of 109 x 55 mm. All of these changes are in the fourth quote above.

| Item | Price | Change |
| --- | --- | --- |
| **PCB (10 boards)** | **$13.00** | none |
| **Assembly (10 boards)** | **$263.53** | -$2.26 |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (41 items, with JLCPCB's spares) | $124.59 | +$0.57 (snubbers, R36-R38, merged lines) |
| Feeders loading fee ($1.55 × 41) | $63.55 | -$3.10 (two fewer part numbers) |
| SMT assembly | $6.23 | +$0.27 (319 joints, was 305) |
| Packaging | $0.52 | |
| Special components fee (USB-C sockets) | $0.60 | |
| **Total before shipping** | **$276.53** ($27.65 per board) | -$2.26 |

Build time PCB 24 hours at no charge, assembly 3-4 days ($49.63 more for 2-3 days). Weight 1.76 kg. Shipping estimate for the boards alone $25.08 UPS Express Saver (DDP).

## Online quote, 2026-12-09 about 1:05 pm Austin time (re-quote)

**Status:** JLCPCB's own quote page, signed in, same options as the first quote below: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, tented vias, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv`, `cpl.csv` from this folder as committed in 7b8dc2d (in-pad vias moved, U6/U8 mask expansion 0, white LEDs 3000 K C5220765). Not saved to the cart.

JLCPCB matched all 44 BOM lines, including C5220765 for D20-D27. The same three lines came up unticked as before (BT1, D31/D33, J1/J2) and were ticked. The placement preview drew the white LEDs as before.

Since this re-quote: `bom.csv`'s Comment column was rewritten to plain descriptions (for example "Red LED, cell reversed" for D33, was "Red WRONG POL"; resistors as "10 ohm resistor"). Part numbers, quantities and placements are unchanged, so the price is too. `gerbers.zip` was regenerated after the value update re-made the teardrops (copper changed only there; DRC clean).

| Item | Price | Change |
| --- | --- | --- |
| **PCB (10 boards)** | **$13.00** | none |
| **Assembly (10 boards)** | **$265.79** | +$0.27 |
| Setup fee | $51.50 | |
| Stencil | $16.54 | |
| Components (43 items, with JLCPCB's spares) | $124.02 | +$0.27 (3000 K LEDs) |
| Feeders loading fee ($1.55 × 43) | $66.65 | |
| SMT assembly | $5.96 | |
| Packaging | $0.52 | |
| Special components fee (USB-C sockets) | $0.60 | |
| **Total before shipping** | **$278.79** ($27.88 per board) | +$0.27 |

Build time PCB 24 hours at no charge (the page offered it free this time), assembly 3-4 days. Weight 1.73 kg. Shipping estimate for the boards alone $25.08 UPS Express Saver (DDP).

## First quote, 2026-12-09 about 11:25 am Austin time

**Status:** JLCPCB's own quote page, signed in, with the same options as the preliminary board's quote: 10 boards, white mask, black silkscreen, lead-free HASL, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv`, `cpl.csv` from this folder (board as committed in c464448). Not saved to the cart.

BOM and placement come from the schematic and board: 111 parts on 44 BOM lines, 43 JLCPCB part numbers (D31 and D33 share C440441). Fiducials and test pads are left out. 96 parts are on the bottom (B.Cu) and 15 on the top. JLCPCB matched every line. Three lines came up unticked with quantity 0 until ticked: BT1 (holder, flagged "processing of this component is difficult"), D31/D33 and J1/J2. JLCPCB adds 5 mm edge rails on the short sides (71 × 109 mm for assembly).

| Item | Price |
| --- | --- |
| **PCB (10 boards)** | **$13.00** |
| Engineering fee | $4.00 |
| Surface finish (lead-free HASL) | $1.50 |
| Board | $7.50 |
| **Assembly (10 boards)** | **$265.52** |
| Setup fee | $51.50 |
| Stencil | $16.54 |
| Components (43 items, with JLCPCB's spares) | $123.75 |
| Feeders loading fee ($1.55 per part number, 43) | $66.65 |
| SMT assembly | $5.96 |
| Packaging | $0.52 |
| Special components fee (USB-C sockets) | $0.60 |
| **Total before shipping** | **$278.52** ($27.85 per board) |

No fixture, hand-soldering or manual-assembly charge. Build time: PCB 3 days, assembly 3–4 days ($49.63 more for 2–3 days). Weight 1.73 kg. Shipping is shown at checkout; for 10 bare boards (0.33 kg) the estimate was $25.08 by UPS Express Saver, duties paid. Bare boards alone with these options: $11.20 for 10.

JLCPCB's note on the feeder fee: for Standard PCBA, every component, Basic or Extended, is loaded on a feeder, at $1.55 per component (part number). The preliminary quote's $49.60 is also 32 × $1.55, so the preliminary cost model's reading of it as $3.10 per Extended part per side may be a coincidence worth checking.

## Before ordering

- **BT1 rotation (fixed 2026-12-09):** at the board's 90° JLCPCB's model lay across the outline. `cpl.csv` now gives BT1 0°, and a second upload showed it along the outline with its + end, tab and pin-1 mark at the top, at the board's + silkscreen. JLCPCB's model for C2988620 is 90° off KiCad's footprint, so re-exporting the CPL from KiCad brings back 90°: set BT1 to 0° again. Check the other parts' rotations and polarity in the preview.
- **Rotations in `cpl.csv` on 2026-12-17, against KiCad's own position export:** BT1 270° more; 180° more for D20-D23, D33, U2 (top), D30, D31, D35, D36, D38, J1, J2, Q1-Q4, Q8-Q10, U6, U9 and ten resistors and capacitors (bottom); 270° more for U1 and U5 (bottom). J1 and J2 are also moved 1.1 mm in Y. All other parts are the same. The next item is the list before the layout was turned round.
- **Other rotations (as in `cpl.csv` on 2026-12-10):** 21 more parts differ from KiCad, so `cpl.csv` adds to the board's rotation: 180° for D20-D23, D33 and U2 (top), and Q1-Q4, Q6, Q9, Q10, U6, U9, D28, D32, D35 and D36 (bottom); 270° for U1 and U5 (bottom, giving 0°). Every other part keeps the board's rotation, D31 included. D31 and D33 swapped places in this list when they became the sidelight red LED (DA-24). Each was checked in JLCPCB's preview against the board's pads and pin-1 marks (for the white LEDs, the OSRAM datasheet: large pad = cathode). Re-exporting the CPL from KiCad undoes all of these.
- Add an assembly note on diode and LED polarity, as for the preliminary board.
- Customs description: JLCPCB asks for one before the cart. "Office Appliance and Accessories / LED Board - HS Code 853190" was used on 2026-12-10.
