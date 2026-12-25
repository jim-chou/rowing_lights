# JLCPCB quote, updatedSimple bow/stern board

**Gerbers since 2026-12-24, evening (rounded tracks):** made again from commit 00e5d42, with the corners of the long and wide tracks rounded (UX-27). Only the two copper layers changed, and the commit, code and date printed in the silkscreen; mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The USB-face list was quoted with them the same evening (first section below); the other quotes are of older gerbers. **The JLCPCB cart entry (USB face only, $78.17, not ordered) has these gerbers.**

**A one-sided list, `jlcpcb/usb_face/` (2026-12-23, UX-26), quoted the same day (fourth section below) and twice on 2026-12-24, last at $78.17, now in the JLCPCB cart, not ordered (first section below):** the full list without the 12 LEDs of the battery face, so that JLCPCB can use Economic assembly: $77.59 for 10, against $155.31 for the full list. It was quoted with the gerbers stamped b73cb71, the first quote since the silkscreen cleanup.

**Gerbers since 2026-12-21 (silkscreen cleanup):** made again from commit b6abaec, with the printing tidied on both faces. Only the two silkscreen layers changed; copper, mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The full list's quote of 2026-12-24 is the first with the gerbers stamped b73cb71; its older quotes are of older files.

**`cpl.csv` corrected (2026-12-19):** J2 (USB-C socket, C5246813) moved from Y -53.35 to **-54.49**. JLCPCB's model of it has its reference point 1.14 mm from KiCad's, so the old row put the contacts 1.14 mm off their pads (found on powerOnly, 2026-12-18; here by `fab_check.py`, which now compares JLCPCB's library pads with the board's). Every other IC, connector and polarized part is turned and placed right. J2's new row is the same as on updatedSimple's `bow`, where JLCPCB's preview of 2026-12-19 showed the contacts on their pads and the mouth flush with the top edge. The full list's quotes up to 2026-12-16 were made with the old row; no price depends on it. The quote of 2026-12-24 has the new one.

## 2026-12-24, 23:00, `jlcpcb/usb_face/` list (USB face only), Economic, 10 boards, in the cart

The first quote with the rounded tracks (gerbers of commit 00e5d42). JLCPCB's website, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "updatedSimple_bowstern_smt_gerbers_Y16", assembly number SMT026122561167-14…. The cart was empty when it was opened, with no orders in the account's history; this entry replaces Y9 of the next section.

**Options:** as there: white mask, 1.6 mm, HASL with lead, Economic, Top Side, **Confirm Parts Placement: Yes**. After an order JLCPCB sends a placement drawing and goes ahead after 72 hours: check the white LEDs' direction in that time.

**BOM and placement:** all 15 lines matched and in stock; J2 came up unticked and was ticked by hand. The whole top side was looked at this time: every part drawn is on its pads. The white LEDs and R2/R7 have no body in the preview, as before. Nothing moved.

| Line | Price | Change |
|---|---|---|
| PCB (engineering $4.00, board $5.80) | $9.80 | |
| Setup | $8.24 | |
| Stencil | $1.55 | |
| Components (15 items) | $30.50 | +$0.12 |
| Extended components | $24.72 | |
| SMT assembly | $1.62 | |
| Confirm parts placement | $0.45 | |
| Special components | $0.30 | |
| Nitrogen reflow | $0.99 | |
| **Total before shipping** | **$78.17** | **+$0.12** |

Component lines (quantity bought): C1/C2 $0.44 (20), D7-D12 $12.39 (60), D13 $0.15 (10), D26/D27/D52/D53 $1.74 (40), white LEDs $1.47 (64), D55 $0.57 (14), F1 $0.80 (14), J2 $7.47 (10), J4 $1.86 (10), R1/R8 $0.37 (22), R2/R7 $0.46 (22), R3/R4 $0.08 (20), R5/R6/R15 $0.08 (30), R9-R12 $0.79 (50), U1 $1.83 (10). Weight 1.06 kg. Build time: PCB 24 hours, assembly 1 to 2 days.

## 2026-12-24, later, `jlcpcb/usb_face/` list (USB face only), Economic, 10 boards

JLCPCB's website, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "updatedSimple_bowstern_smt_gerbers_Y9", assembly number SMT026122466398-14… (gone from the cart by late evening, cause unknown; Y16 above replaces it). The committed gerbers with `usb_face/bom.csv` and `cpl.csv`.

**Options:** as in the quote of 2026-12-23 (white mask, 1.6 mm, HASL with lead, Economic, Top Side), but **Confirm Parts Placement: Yes**, because the preview draws no body for the white LEDs. JLCPCB sends a placement drawing after the order and goes ahead after 72 hours: check the white LEDs' direction in that time. Choosing lead-free HASL greyed out Economic and turned the form to Standard, so the finish is leaded.

**BOM and placement:** all 15 lines matched and in stock; J2 came up unticked and was ticked by hand. Only the upper part of the board was looked at in the preview; the parts there were on their pads. The white LEDs and R2/R7 have no body in it. Nothing moved.

| Line | Price | Change from 2026-12-23 |
|---|---|---|
| PCB (engineering $4.00, board $5.80) | $9.80 | |
| Setup | $8.24 | |
| Stencil | $1.55 | |
| Components (15 items) | $30.38 | +$0.01 |
| Extended components | $24.72 | |
| SMT assembly | $1.62 | |
| Confirm parts placement | $0.45 | +$0.45 |
| Special components | $0.30 | |
| Nitrogen reflow | $0.99 | |
| **Total before shipping** | **$78.05** | **+$0.46** |

Component lines (quantity bought): C1/C2 $0.44 (20), D7-D12 $12.34 (60), D13 $0.15 (10), D26/D27/D52/D53 $1.74 (40), white LEDs $1.46 (64), D55 $0.57 (14), F1 $0.79 (14), J2 $7.44 (10), J4 $1.86 (10), R1/R8 $0.37 (22), R2/R7 $0.46 (22), R3/R4 $0.08 (20), R5/R6/R15 $0.08 (30), R9-R12 $0.79 (50), U1 $1.83 (10). Weight 1.06 kg. Build time: PCB 24 hours, assembly 1 to 2 days.

No separate stencil: the parts left are the LEDs of the battery face and the hand-fitted parts, and with the USB face already populated the board would need a support frame under a stencil. Paste from a syringe and hot air do it.

## 2026-12-24, JLCONE, 10 boards, `jlcpcb` build (full list) with the present files

JLCPCB's desktop app, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "simple_bowstern_smt_gerbers_Y7", assembly number SMT026122464723-14… (gone from the cart later that day, cause unknown). Options as in the full list's quotes below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB), but **Confirm Parts Placement: Yes**. Files: `jlcpcb/gerbers.zip` (stamped b73cb71), `bom.csv` and `cpl.csv`; the gerbers were uploaded from a copy with the board's name in the file name, because a cart entry takes it from there. Every file uploaded was byte for byte the committed one. This is the first quote of the full list with the corrected J2 row (2026-12-19) and the gerbers made after the silkscreen cleanup.

All 16 BOM lines matched; J2 came up unticked with quantity 0 and was ticked.

**Placement preview.** Both sides looked at: every part on its pads, nothing moved. The whites and R2/R7 have no body in it, so the whites' direction still can't be seen there. That is why the placement confirmation is on ($0.45): after the order JLCPCB sends a placement drawing. "Do not confirm automatically" was left unticked, so JLCPCB goes ahead by itself after 72 hours: **check the whites on the drawing within that time.**

| Line | Price | Against 2026-12-16 23:41 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (16 items) | $46.01 | -$0.02 |
| Feeders loading (16 x $1.55) | $24.80 | |
| SMT assembly | $2.19 | |
| Confirm Parts Placement | $0.45 | +$0.45 |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$155.31** | **+$0.43** |

Component lines (quantity bought): C1/C2 C15850 $0.66 (30), red D7-D12 C17189008 $12.34 (60), D13 C2296 $0.30 (20), green D14-D19 C17637249 $13.55 (60), D26/D27/D52/D53 C22452 $1.91 (44), white D28-D50 (even) C17215415 $2.92 (128), D55 C19077523 $0.57 (14), F1 C18198340 $0.79 (14), J2 C5246813 $7.44 (10), J4 C5242196 $1.86 (10), R1/R8 C7467404 $0.37 (22), R2/R7 C3013311 $0.46 (22), R3/R4 C17379 $0.13 (30), R5/R6/R15 C27834 $0.11 (40), R9-R12 C2999588 $0.79 (50), U1 C16581 $1.83 (10). Build time: PCB 24 hours, assembly 3-4 days. Weight 1.26 kg.

**Not in the quote:** the same parts as on 2026-12-16 23:41: SW1, BT1, J1 (fitted by hand), the jumper cap, the cell, and J3 with its diode and resistors. **Landed:** as worked out there, plus about 6 cents a board.

## 2026-12-23 10:18, `jlcpcb/usb_face/` list (USB face only), Economic, 10 boards

Website, signed in. Gerbers stamped b73cb71 (133,079 bytes; JLCPCB read them as 2 layers, 109 x 55 mm) with `jlcpcb/usb_face/bom.csv` and `cpl.csv`: the full list without the 12 LEDs of the battery face (green D14-D19; white D40, D42, D44, D46, D48, D50), 15 lines, 37 parts a board, all on the USB face (UX-26). **Nothing saved to the cart.**

**Options:** FR-4, 2 layers, 109 x 55 mm, 1.6 mm, white mask, HASL with lead (the only finish Economic offers with white mask), 1 oz, PCB Qty 10; PCB Assembly Economic, Top Side, PCBA Qty 10, tooling holes by JLCPCB, Confirm Parts Placement No, 24 h PCB, everything else default.

**BOM step:** all 15 lines matched the right part. J2 came up unticked with quantity 0 and was ticked.

**Placement preview.** All 37 parts on the top side and on their pads: the LED column (6 red, 6 white), the header J4, U1, J2 at the top edge, D13 and D53. Nothing moved, nothing odd. The whites still have no body in the preview (see below). **Before an order, choose "Confirm Parts Placement: Yes".**

| Line | Price | Full list, 2026-12-16 23:41 |
|---|---|---|
| PCB (engineering $4.00, board $5.80) | $9.80 | $13.00 |
| Setup fee | $8.24 | $51.50 |
| Stencil (one side) | $1.55 | $16.54 (two sides) |
| Components (15 items) | $30.37 | $46.03 (16 items) |
| Extended components fee (8 x $3.09) | $24.72 | feeders $24.80 |
| SMT assembly | $1.62 | $2.19 |
| Special components fee (J2) | $0.30 | $0.30 |
| Nitrogen reflow soldering | $0.99 | - |
| Packaging | - | $0.52 |
| **Total** | **$77.59** | **$154.88** |

Component lines (quantity bought): C1/C2 C15850 $0.44 (20), red D7-D12 C17189008 $12.34 (60), D13 C2296 $0.15 (10), D26/D27/D52/D53 C22452 $1.73 (40), white D28-D38 (even numbers) C17215415 $1.46 (64), D55 C19077523 $0.57 (14), F1 C18198340 $0.79 (14), J2 C5246813 $7.44 (10), J4 C5242196 $1.86 (10), R1/R8 C7467404 $0.37 (22), R2/R7 C3013311 $0.46 (22), R3/R4 C17379 $0.08 (20), R5/R6/R15 C27834 $0.08 (30), R9-R12 C2999588 $0.79 (50), U1 C16581 $1.83 (10); each is rounded to the cent here, and unrounded they add to $30.37. Ten of the lines are not Basic parts and eight fees were charged. D55 and U1 are Preferred parts in the parts database, which would account for the two without a fee; the page does not say.

Weight 1.06 kg. Build time: PCB 24 hours, assembly 1-2 days.

**Not in the quote:** the six LEDs of the battery face that the board's end needs (green D14-D19, ams OSRAM C17637249, for a bow light; white D40, D42, D44, D46, D48 and D50, C17215415, for a stern light; 2835 parts, the large pad is the cathode), and what the full list already leaves off (2026-12-16 23:41 below): J1, SW1, BT1, the jumper cap and the cell. `common/orders/kits.md` has the parts (`us_bowstern_smt_usb_face_only_finish_bow` and `_stern`).

**Landed, same assumptions as before** (35 % duty, 8.25 % tax on goods and shipping, shipping taken as about $40, not quoted): duty $27.16, tax $9.70, **about $154, $15.44 a board**, against $26.52 for the full list, before the hand-fitted parts.

## 2026-12-16 23:41, with the USB-B socket J1 fitted by hand (UX-24), 10 boards

Website, signed in, the same options as below. Files stamped 46f01f6: J1 is off `bom.csv` and `cpl.csv` (it stays on the board and in the schematic, not marked DNP), and the bank resistors are staggered (UX-23). 16 BOM lines, 49 parts a board; all matched, J2 ticked by hand and the page reloaded for the counting quirk. Draft "updatedSimple_bowstern_gerbers"; **nothing saved to the cart**.

| Line | Price | Against 2026-12-16 23:23 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (16 items) | $46.03 | -$4.67 |
| Feeders loading (16 x $1.55) | $24.80 | |
| SMT assembly | $2.19 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$154.88** | **-$25.81** |

Hand-soldering labor ($3.61), manual assembly ($0.99) and the PCB assembly fixture ($16.54) are gone. Component lines: as below without J1, to the cent; they add to $46.03. Weight 1.26 kg. Build time: PCB 24 hours, assembly 3-4 days (2-3 days for $49.63 more).

**Placement preview.** Both sides looked at: no J1, the other parts on their footprints, as before. The whites still have no body (see below). **Before an order, choose "Confirm Parts Placement: Yes".**

**Not in the quote:** SW1 and the cell holder BT1, J1 (fitted by hand; its diode D52 is placed by JLCPCB), the jumper cap, the cell, and J3 with its diode and resistors (not fitted). If J1 goes back to JLCPCB, its `cpl.csv` row needs rotation 180, not the board's 90.

**Landed, same assumptions as before** (35 % duty, 8.25 % tax, shipping taken as about $40): duty $54.21, tax $16.08, **about $265, $26.52 a board**. With SW1, the holder and J1 ($9.63 a board with tax): about $36.15 a board. Against J1 placed by JLCPCB that saves $3.70 a board delivered, $2.64 after buying J1.

## 2026-12-16 23:23, with the USB-B socket J1 placed by JLCPCB (UX-22), 10 boards

Website, signed in, the same options as below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB, Confirm Parts Placement: No). Files stamped 3519b22: since the quote below, J1 (TE Connectivity 292304-1, C86462) is a new line, its diode D52 joins the C22452 line, and the LEDs stand as UX-20 left them. 17 BOM lines, 50 parts a board; all matched, J2 ticked by hand and the page reloaded for the counting quirk. Draft "updatedSimple_bowstern_gerbers"; **nothing saved to the cart**.

| Line | Price | Against 2026-12-15 11:03 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (17 items) | $50.70 | +$4.98 |
| Feeders loading (16 x $1.55; none for J1) | $24.80 | |
| SMT assembly | $2.19 | +$0.03 |
| Hand-soldering labor (J1) | $3.61 | +$3.61 |
| Manual assembly | $0.99 | +$0.99 |
| PCB assembly fixture | $16.54 | +$16.54 |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$180.69** | **+$26.15** |

Component lines (quantities with JLCPCB's spares): C1/C2 $0.66 (30), red C17189008 $12.32 (60), D13 $0.30 (20), green C17637249 $13.54 (60), **D26/D27/D52/D53 C22452 $1.91 (44)**, white C17215415 $2.92 (128), D55 $0.57 (14), F1 $0.79 (14), **J1 C86462 $4.67 (10)**, J2 $7.43 (10), J4 $1.93 (10), 43 ohm $0.37 (22), 6.8 ohm $0.46 (22), R3/R4 $0.13 (30), R5/R6/R15 $0.11 (40), 10 ohm $0.79 (50), U1 $1.82 (10); they add to $50.70. Weight 1.35 kg. Build time: PCB 24 hours, assembly 4-5 days (3-4 before).

**Placement preview.** J1 first went in at the board's own rotation, 90, and the preview drew its body lying sideways, off its holes. Its `cpl.csv` row is now 180, at the same position (the centre of all its pads). After a second upload the body sat on its footprint, overhanging the top edge as the drawing predicts, and the 3D view from the top edge showed the Type-B mouth facing out, beside J2's USB-C mouth. The whites still have no body in the preview (see below). **Before an order, choose "Confirm Parts Placement: Yes".**

**Landed, same assumptions as before** (35 % duty, 8.25 % tax, shipping taken as about $40): duty $63.24, tax $18.21, **about $302, $30.21 a board**. With SW1 and the holder ($8.57 a board with tax): about $38.80 a board.

## 2026-12-15 11:03, 12 OSRAM JTLMS1 whites (UX-19), 10 boards

**Changed since, not uploaded again (UX-20, the same day):** the greens moved from D1-D6 to D14-D19 and the battery-face whites from D41-D51 odd to D40-D50 even, so that red and green, and the two faces' whites, are at the same heights. Same part numbers, quantities, sides and rotations (greens 0, battery-face whites 180), so the price should not change. Before an order, upload the present files and look at the battery face in the preview.

Website, signed in, the same options as below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). Files stamped e496c75: 12 ams OSRAM GW JTLMS1.EM whites (C17215415, D28-D38 even and D41-D51 odd) in place of 24 GW JTLPS1.EM (C5220765); nothing else changed. 16 BOM lines, 48 parts a board; all matched, J2 ticked by hand. Draft "updatedSimple_bowstern_12white_e496c75"; **nothing saved to the cart**.

| Line | Price | Against 2026-12-14 23:40 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (16 items) | $45.72 | -$2.25 |
| Feeders loading (16 x $1.55) | $24.80 | |
| SMT assembly | $2.16 | -$0.40 |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$154.54** | **-$2.65** |

Component lines: **white C17215415 $2.93 (128)**, against $5.18 (248) for the old one; the other 15 as below, to the cent. Weight 1.26 kg. Build time: PCB 24 hours, assembly 3-4 days (2-3 days for $49.63 more).

**The whites' direction cannot be seen in the preview.** JLCPCB draws no body for C17215415, only its pads and a placement mark (as for R2 and R7). The rows were set from the part's library footprint instead (EasyEDA's, read 2026-12-15): its large pad, the cathode, is on the left, where the old white's was on the right. So all 12 rows were turned by 180 degrees: the USB face to 0, the battery face to 180. Two checks agree: the board's own pads (D28 and D41: pad 1, GND, the large one at -0.9 mm), and the greens, whose library footprint is the same way round and whose direction the preview did confirm. A first upload with the old rows gave the same price. **Before an order, choose "Confirm Parts Placement: Yes" and check the whites in JLCPCB's drawing.** The preview otherwise looks as before.

**Landed, same assumptions as before** (35 % duty, 8.25 % tax, shipping taken as about $40): duty $54.09, tax $16.05, **about $265, $26.47 a board**. With SW1 and the holder ($8.57 a board with tax): about $35.00 a board.

## 2026-12-14 23:40, OSRAM reds and greens on 6.8 and 43 ohm (UX-17), 10 boards

Website, signed in, the same options as below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). Files as merged in 6e783c5 (board stamped b94d293): 6 OSRAM red (C17189008, D7-D12), 6 OSRAM green (C17637249, D1-D6; D14-D19 not fitted), R1 and R8 43 ohm (C7467404), D27 an SS54 on the C22452 line; J4 is the 2.54 mm header (C5242196). 16 BOM lines, 60 parts a board; all matched, J2 ticked by hand. Draft "updatedSimple_bowstern_gerbers"; **nothing saved to the cart**.

| Line | Price | Against 10:46 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (16 items) | $47.97 | +$17.83 |
| Feeders loading (16 x $1.55) | $24.80 | |
| SMT assembly | $2.56 | -$0.27 |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$157.19** | **+$17.56** |

Component lines (quantities with JLCPCB's spares): C1/C2 $0.66 (30), **green C17637249 $13.57 (60)**, **red C17189008 $12.36 (60)**, D13 $0.30 (20), **D26/D27/D53 C22452 $1.48 (34)**, white C5220765 $5.18 (248), D55 $0.57 (14), F1 $0.79 (14), J2 $7.45 (10), J4 $1.93 (10), **43 ohm C7467404 $0.37 (22)**, 6.8 ohm C3013311 $0.46 (22), R3/R4 $0.13 (30), R5/R6/R15 $0.11 (40), 10 ohm C2999588 $0.79 (50), U1 $1.83 (10); they add to $47.97. The two colour LED lines are $25.93, against $9.49. J4 went from $0.78 to $1.93: it is now the 2.54 mm header (C5242196, since c363439), not the 2.0 mm one (C917590). So about $16.40 of the rise is UX-17 and $1.15 the header. Weight 1.32 kg. Build time: PCB 24 hours, assembly 3-4 days (2-3 days for $49.63 more).

**Placement preview (2D).** Reds at 180 (D8, D9 looked at closely): "+" on the large pad at the bow edge, the anode, as the board has it. Greens at 0 (D2, D3 closely, D4 too): "+" on the small pad at the bow edge, so the large pad is the cathode, as the board has it. The other LEDs of each colour have the same rotation in `cpl.csv`. D14-D25 that were in view show as bare pads. D27 (90): cathode band toward the bottom edge, on the silkscreen's bar. J4's tails sit on its pads and its pins point at the top edge. R2 and R7 show no body, as before. No `cpl.csv` row changed.

**Landed, same assumptions as before** (35 % duty, 8.25 % tax, shipping taken as about $40): duty $55.02, tax $16.27, **about $268, $26.85 a board**. With SW1 and the holder ($8.57 a board with tax): about $35.40 a board.

## 2026-12-14 10:46, with J2's own diode and the VBUS clamp (UX-15), 10 boards

Website, signed in, the same options as below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). Files as committed in 0211fc5 (board stamped 6e05e8f): since the quote below, D53 (J2's SS54) joins D26 on the C22452 line, R15 (J2's bleeder) joins the R5, R6 line, and D55 (SMAJ5.0A, C19077523) is a new line. 16 BOM lines, 66 parts a board; all matched, J2 ticked by hand and the page reloaded for the counting quirk. Draft "updatedSimple_bowstern_gerbers"; **nothing saved to the cart**.

**Placement preview (2D, top side):** D53 (rotation 0) and D55 (rotation 270) as on the through-hole board's preview the same morning (`../../bow/fab/quote.md`): each body's cathode band on the pad the preview marks "−", the board's cathode pad, on the common VBUS; R15 on its pads. The other parts were not looked at again.

| Line | Price | Against 00:56 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (16 items) | $30.14 | +$1.03 |
| Feeders loading (16 x $1.55) | $24.80 | +$1.55 (D55) |
| SMT assembly | $2.83 | +$0.11 |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$139.63** | **+$2.69** |

Component lines (quantities with JLCPCB's spares): C1/C2 $0.66 (30), green C440448 $5.88 (124), red C2827313 $3.61 (64), D13 $0.30 (20), **D26/D53 C22452 $1.04 (24)**, D27 $0.20 (20), white C5220765 $5.21 (248), **D55 C19077523 $0.57 (14)**, F1 $0.79 (14), J2 $7.47 (10), J4 $0.78 (12), 10 ohm C2999588 $1.10 (70), 6.8 ohm C3013311 $0.46 (22), R3/R4 $0.13 (30), **R5/R6/R15 C27834 $0.11 (40)**, U1 $1.83 (10); they add to $30.14. Weight 1.12 kg. Build time: PCB 24 hours, assembly 3-4 days (2-3 days for $49.63 more).

**Not in the quote:** SW1 and the cell holder (fitted by hand), the cell, and J1 and J3 with their own diodes and resistors (D52 with J1; D54, R13, R14, R16 with J3).

**Landed, same assumptions as before** (35 % duty, 8.25 % tax, shipping taken as about $40): duty $48.87, tax $14.82, **about $243, $24.33 a board**. With SW1 and the holder ($8.57 a board with tax): about $32.90 a board.

## 2026-12-14 00:56, six TUOZHAN reds on 6.8 ohm, 10 boards

Website, signed in, the same options as below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). Files stamped ce0fae5: the red LEDs are now 6 x TUOZHAN S2-2835SRTA-150mA (C2827313, D7-D12; D20-D25 not fitted) and R2, R7 6.8 ohm (FOJAN FRC2010F6R80TS, C3013311), and R3 is 1.2 kohm on R4's line (since the quotes below). 15 BOM lines, 63 parts a board; all matched, J2 ticked by hand as before. Draft "updatedSimple_bowstern_gerbers"; **nothing saved to the cart**.

| Line | Price |
| --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 |
| Setup fee | $51.50 |
| Stencil (two sides) | $16.54 |
| Components (15 items) | $29.11 |
| Feeders loading (15 x $1.55) | $23.25 |
| SMT assembly | $2.72 |
| Packaging | $0.52 |
| Special components fee (J2) | $0.30 |
| **Total** | **$136.94** |

Component lines (as the BOM page listed them, quantities with JLCPCB's spares): C1/C2 $0.66 (30), green C440448 $5.88 (124), **red C2827313 $3.61 (64)**, D13 $0.30 (20), D26 $0.61 (14), D27 $0.20 (20), white C5220765 $5.21 (248), F1 $0.79 (14), J2 $7.47 (10), J4 $0.78 (12), 10 ohm C2999588 $1.10 (70), **6.8 ohm C3013311 $0.46 (22)**, R3/R4 $0.13 (30), R5/R6 $0.08 (30), U1 $1.83 (10); they add to $29.11. The red LEDs went from $24.77 to $3.61. Against $158.17: $21.23 less, of which $21.02 is components and $0.21 SMT assembly; the feeder count is unchanged (the 6.8 ohm line replaces the 3.3 kohm one that R3's change removed). Weight 1.09 kg. Build time: PCB 24 hours, assembly 3-4 days.

**Placement preview (2D).** The reds at 0: "+" on the large pad at the bow edge, the anode, with the package mark on that corner, as the board has it; so C2827313 sits half a turn from the OSRAM in JLCPCB's library, as d18650's D33 had shown. D20-D25 show as bare pads. R2 and R7 show their pads and a placement mark but no body: JLCPCB's library seems to have no outline for C3013311. Their rows are the same as before, so they are placed where the 10 ohm parts were. The other parts are as in the upload below.

**Landed, same assumptions as before** (35 % duty, 8.25 % tax, shipping taken as about $40, probably less at 1.09 kg): duty $47.93, tax $14.60, **about $240, $24 a board**. With SW1 and the holder ($8.57 a board with tax): about $32.50 a board.

## 2026-12-14 00:14, the same again with J4 turned

Uploaded again with the files stamped 2da2469 (J4 at 129, 104, rotation 180, pins to the top edge; resistor labels moved), same options, all 15 lines matched and ticked (J2 by hand). **J4 in the 2D preview: its three tails sit on the three pads, the body is above them and the pins point at the top edge, as the board has it.** The LEDs show as in the corrected upload below. Total unchanged, **$158.17**, every line the same. Draft "updatedSimple_bowstern_gerbers"; nothing saved to the cart.

**Since these quotes (2026-12-14):** R3 (charge LED) is 1.2 kohm, R4's part (C17379), in place of 3.3 kohm (C26010): 14 BOM lines, one $1.55 feeder fee fewer, so about $156.60 for 10. Not re-quoted.

## 2026-12-14 00:00, assembly, 10 boards

Website (cart.jlcpcb.com/quote), signed in. Files: `jlcpcb/gerbers.zip` (stamped f242c6c), `jlcpcb/bom.csv` (15 lines, 69 parts a board), `jlcpcb/cpl.csv` with the two corrections below. JLCPCB read the gerbers as a 2 layer board of 109 x 55 mm. Draft saved by the page as "updatedSimple_bowstern_gerbers"; **nothing saved to the cart**.

**Options:** as `bow_smt`'s quotes: PCB Qty 10, White mask, LeadFree HASL, 1.6 mm, 1 oz; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails added by JLCPCB (71 x 109 mm with them). All 15 BOM lines matched; J2 (C5246813) came up unticked and was ticked, both times the files were processed.

| Line | Price |
| --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 |
| Setup fee | $51.50 |
| Stencil (two sides) | $16.54 |
| Components (15 items) | $50.13 |
| Feeders loading (15 x $1.55) | $23.25 |
| SMT assembly | $2.93 |
| Packaging | $0.52 |
| Special components fee (J2) | $0.30 |
| **Total** | **$158.17** |

Component lines (quantity for 10 boards as the page listed it): C1/C2 $0.66 (20), green LEDs C440448 $5.88 (120), red LEDs C17189008 $24.77 (120), D13 $0.30 (10), D26 $0.61 (10), D27 $0.20 (10), white LEDs C5220765 $5.21 (240), F1 $0.79 (10), J2 $7.47 (10), J4 $0.78 (10), 10 ohm 2010 C2999588 $1.41 (80), R3 $0.06 (10), R4 $0.08 (10), R5/R6 $0.08 (20), U1 TP4056 $1.83 (10). The lines add to $50.13. The red LEDs are half of it: $0.21 each, against $0.02 for the white and $0.05 for the green. Build time: PCB 24 hours, assembly 3-4 days (2-3 days for $49.63 more). Weight 1.56 kg.

**Placement preview (2D, both sides).** The preview marks each LED's anode "+" and cathode "-".

- **White LEDs on the USB face (D28-D39) corrected: 0 to 180.** The first upload drew them with "+" on the cathode pad. This is the offset d18650 found for the same part (its top-side whites are KiCad's rotation plus 180). After the change "-" is on the pad nearer the ground spine, as the board has it.
- **Green LEDs (D1-D6, D14-D19, battery face) corrected: 180 to 0.** The first upload drew them with "+" on pad 1, the cathode pad. After the change "+" is on the pad at the bow edge, the anode. Settled later on 2026-12-14 from the TOGIALED datasheet's drawing (page 2, LCSC's copy): terminal 1 is the anode and the small pad (1.25 mm), terminal 2 the cathode and the large pad (2.2 mm), with the polarity mark on the cathode corner. So KiCad's `LED_PLCC_2835` fits it as it is (large pad 1 = cathode), and at 0 both the polarity and the pad sizes are right. The part's rotation in JLCPCB's library is half a turn from the white's: on the battery face its `cpl.csv` row is KiCad's rotation plus 180. `bow_smt/fab/jlcpcb/cpl.csv` had the same part at KiCad's own rotation, so its 12 green rows were turned too (outer column to 0, inner to 180), by this rule and not from a preview of that board.
- White LEDs on the battery face (D40-D51, 0): "+" on the anode pad, as uploaded.
- Red LEDs (USB face, 180): "+" on the pad at the bow edge, the anode, as uploaded.
- D27 and D26: the bar is on the cathode pad. J4: pads towards the LEDs, pins towards the board's middle, as the board. The eight 2010 resistors sit on their pads.
- U1, D13 and J2 are as `bow_smt`'s files and were not looked at closely this time.

**Not in the quote:** SW1 and the cell holder BT1 (fitted by hand), the jumper cap, the cell, and J1 and J3 (not fitted).

**Landed, same assumptions as `bow_smt`'s quote** (35 % duty, 8.25 % tax; shipping not read for 1.56 kg, taken as about $40): duty $55.36, tax $16.35, **about $270, $27 a board**. With SW1 and the holder ($8.57 a board with tax): about $35.60 a board.

**Since the upload:** `cpl.csv` was committed with the two corrections, so `gerbers.zip` was made again with the new commit stamp. The copper, mask and paste are the same; only the commit text and its QR code differ. Later the same day J4 was turned so its pins face the top edge (row now 129, 104, 180) and the resistor labels moved: the gerbers and J4's row differ from the files quoted, the price should not.
