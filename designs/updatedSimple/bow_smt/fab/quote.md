# JLCPCB quote, updatedSimple surface-mount variant

**Gerbers since 2026-12-24, evening (rounded tracks):** made again from commit 00e5d42, with the corners of the long and wide tracks rounded (UX-27). Only the two copper layers changed, and the commit, code and date printed in the silkscreen; mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The quotes below are all of older gerbers; no price change is expected, so the board was not quoted again.

**A one-sided list, `jlcpcb/usb_face/` (2026-12-23, UX-26), quoted the same day (second section below):** the full list without the 12 green LEDs of the battery face, so that JLCPCB can use Economic assembly: $87.02 for 10, against $156.83 for the full list. It was quoted with the gerbers stamped b73cb71, the first quote since the silkscreen cleanup.

**Gerbers since 2026-12-21 (silkscreen cleanup):** made again from commit b6abaec, with the printing tidied on both faces. Only the two silkscreen layers changed; copper, mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The full list's quote of 2026-12-24 is the first with the gerbers stamped b73cb71; its older quotes are of older files.

**`cpl.csv` corrected (2026-12-19):** J2 (USB-C socket, C5246813) moved from Y -53.35 to **-54.49**. JLCPCB's model of it has its reference point 1.14 mm from KiCad's, so the old row put the contacts 1.14 mm off their pads (found on powerOnly, 2026-12-18; here by `fab_check.py`, which now compares JLCPCB's library pads with the board's). Every other IC, connector and polarized part is turned and placed right. J2's new row is the same as on updatedSimple's `bow`, where JLCPCB's preview of 2026-12-19 showed the contacts on their pads and the mouth flush with the top edge. The full list's quotes up to 2026-12-16 were made with the old row; no price depends on it. The quote of 2026-12-24 has the new one.

## 2026-12-24, JLCONE, 10 boards, `jlcpcb` build (full list) with the present files

JLCPCB's desktop app, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "simple_bow_smt_gerbers_Y6", assembly number SMT026122464667-14… (gone from the cart later that day, cause unknown). Options as in the full list's quotes below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). Files: `jlcpcb/gerbers.zip` (stamped b73cb71), `bom.csv` and `cpl.csv`; the gerbers were uploaded from a copy with the board's name in the file name, because a cart entry takes it from there. Every file uploaded was byte for byte the committed one. This is the first quote of the full list with the corrected J2 row (2026-12-19) and the gerbers made after the silkscreen cleanup.

All 17 BOM lines matched; J2 came up unticked with quantity 0 and was ticked. Placement preview looked at on both sides: every part on its pads, nothing moved.

| Line | Price | Against 2026-12-14 10:43 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (17 items) | $46.41 | -$0.16 |
| Feeders loading (17 x $1.55) | $26.35 | |
| SMT assembly | $2.21 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$156.83** | **-$0.16** |

Component lines (quantity bought): C1/C2 C15850 $0.66 (30), green C440448 $5.87 (124), red C17189008 $24.68 (120), D13 C2296 $0.30 (20), D26/D53 C22452 $1.04 (24), D27 C95872 $0.20 (20), D55 C19077523 $0.57 (14), F1 C18198340 $0.79 (14), J2 C5246813 $7.44 (10), J4/J5 C917590 $1.42 (22), R1/R8 C3013282 $0.33 (30), R2/R7 C3013307 $0.30 (22), R3/R4 C17379 $0.13 (30), R5/R6/R15 C27834 $0.11 (40), R9 C421873 $0.52 (14), R10 C2999571 $0.23 (20), U1 C16581 $1.83 (10). Build time: PCB 24 hours, assembly 3-4 days. Weight 1.53 kg.

**Not in the quote:** SW1, the cell holder BT1, the two jumper caps, the cell, and J1 and J3 with their parts. **Landed:** as worked out for the full list on 2026-12-14, less about 2 cents a board.

## 2026-12-23 10:15, `jlcpcb/usb_face/` list (USB face only), Economic, 10 boards

Website, signed in. Gerbers stamped b73cb71 (119,558 bytes) with `jlcpcb/usb_face/bom.csv` and `cpl.csv`: the full list without the 12 green LEDs D1-D6 and D14-D19, 16 lines, 35 parts a board, all on the USB face (UX-26). **Nothing saved to the cart.**

**Options:** FR-4, 2 layers, 109 x 55 mm, 1.6 mm, white mask, HASL with lead (the only finish Economic offers with white mask), 1 oz, PCB Qty 10; PCB Assembly Economic, Top Side, PCBA Qty 10, tooling holes by JLCPCB, Confirm Parts Placement No, 24 h PCB, everything else default.

**BOM step:** all 16 lines matched the right part. J2 came up unticked with quantity 0 and was ticked.

**Placement preview (2D, top side):** all 35 parts on the top side and on their pads: the two red columns, J4 and J5, U1, and J2 at the top edge. Nothing moved, nothing odd.

| Line | Price | Full list, 2026-12-14 |
|---|---|---|
| PCB (engineering $4.00, board $5.80) | $9.80 | $13.00 |
| Setup fee | $8.24 | $51.50 |
| Stencil (one side) | $1.55 | $16.54 (two sides) |
| Components (16 items) | $39.82 | $46.57 (17 items) |
| Extended components fee (8 x $3.09) | $24.72 | feeders $26.35 |
| SMT assembly | $1.60 | $2.21 |
| Special components fee (J2) | $0.30 | $0.30 |
| Nitrogen reflow soldering | $0.99 | - |
| Packaging | - | $0.52 |
| **Total** | **$87.02** | **$156.99** |

Component lines (quantity bought): C1/C2 C15850 $0.44 (20), red C17189008 $24.67 (120), D13 C2296 $0.15 (10), D26/D53 C22452 $0.87 (20), D27 C95872 $0.10 (10), D55 C19077523 $0.57 (14), F1 C18198340 $0.79 (14), J2 C5246813 $7.44 (10), J4/J5 C917590 $1.42 (22), R1/R8 C3013282 $0.33 (30), R2/R7 C3013307 $0.30 (22), R3/R4 C17379 $0.08 (20), R5/R6/R15 C27834 $0.08 (30), R9 C421873 $0.52 (14), R10 C2999571 $0.23 (20), U1 C16581 $1.83 (10). Ten of the lines are not Basic parts and eight fees were charged. D55 and U1 are Preferred parts in the parts database, which would account for the two without a fee; the page does not say.

Weight 1.29 kg. Build time: PCB 24 hours, assembly 1-2 days.

**Not in the quote:** the 12 green LEDs of the battery face, SW1, the cell holder BT1, the two jumper caps and the cell. The hand-fitted greens must be the LED the ballasts were chosen for, TOGIALED C440448 from LCSC, or R1, R8 and R10 change to the 24 and 12 ohm of the OSRAM set (UR-23). They are 2835 parts; the large pad is the cathode. `common/orders/kits.md` has the parts (`us_bow_smt_usb_face_only_finish`).

**Landed, same assumptions as before** (35 % duty, 8.25 % tax on goods and shipping, shipping taken as about $40, not quoted): duty $30.46, tax $10.48, **about $168, $16.80 a board**, about $10 a board less than the full list, before the hand-fitted parts.

## 2026-12-14 10:43, assembly, 10 boards, the board as it is now (TP4056, OSRAM red, 2835 green, mode jumpers, J2's own diode, VBUS clamp)

Website, signed in. Files as committed in 0211fc5 (board stamped 6e05e8f). The first quote of this board since the IP2312U one below: it now has the TP4056, the OSRAM red (C17189008), the TOGIALED 2835 green (C440448), the mode jumpers (R9, R10, J4, J5), R3 on R4's 1.2 kohm part, and from UX-15 D53 (J2's SS54, on D26's C22452 line), R15 (J2's bleeder, on the R5, R6 line) and D55 (SMAJ5.0A, C19077523, a new line). 17 BOM lines, 47 parts a board. JLCPCB read the gerbers as a 2 layer board of 109 x 55 mm. Draft "updatedSimple_smt_gerbers"; **nothing saved to the cart**.

**Options:** as below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). All 17 lines matched; J2 came up unticked with quantity 0 and was ticked, then the page reloaded for the counting quirk.

**Placement preview (2D, top side):** D53 (rotation 0) and D55 (rotation 270) look exactly as on the through-hole board's preview the same morning (`bow/fab/quote.md`): each body's cathode band on the pad the preview marks "−", the board's cathode pad, on the common VBUS. R15 on its pads.

**Placement preview, the rest (checked later on 2026-12-14, the same saved draft):** every LED the right way round, compared with the pads' nets on the board. Reds, top side: the outer column (D7-D12, rotation 180) and the inner column (D20-D25, rotation 0) both have the part's "−" on pad 1 (/GND), the cathode, beside the silkscreen dot, and "+" on the large pad, the anode. Greens, bottom side (the 2D view is mirrored): D1-D6 (0) and D14-D19 (180) have "−" and the package's corner mark on the large pad, the cathode (/GND), and "+" on the small pad (/GRN_A), as the TOGIALED drawing has it. D13 (rotation 90): "+" on the /VBUS pad, "−" on /CHG_A, the cathode, where the silkscreen is closed. J4, J5, R9 and R10 sit on their pads in the 3D view. No `cpl.csv` change.

| Line | Price |
| --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 |
| Setup fee | $51.50 |
| Stencil (two sides) | $16.54 |
| Components (17 items) | $46.57 |
| Feeders loading (17 x $1.55) | $26.35 |
| SMT assembly | $2.21 |
| Packaging | $0.52 |
| Special components fee (J2) | $0.30 |
| **Total** | **$156.99** |

Component lines (quantity bought): C1/C2 C15850 $0.66 (30), green C440448 $5.88 (124), red C17189008 $24.77 (120), D13 C2296 $0.30 (20), **D26/D53 C22452 $1.04 (24)**, D27 C95872 $0.20 (20), **D55 C19077523 $0.57 (14)**, F1 C18198340 $0.79 (14), J2 C5246813 $7.47 (10), J4/J5 C917590 $1.43 (22), R1/R8 C3013282 $0.33 (30), R2/R7 C3013307 $0.30 (22), R3/R4 C17379 $0.13 (30), **R5/R6/R15 C27834 $0.11 (40)**, R9 C421873 $0.53 (14), R10 C2999571 $0.23 (20), U1 C16581 $1.83 (10); they add to $46.57. Build time: PCB 24 hours, assembly 3-4 days (2-3 days for $49.63 more). Weight 1.53 kg.

Against the estimate below ($153.50 for 16 lines): $3.49 more, of which $1.55 is D55's feeder and $0.57 its parts; the rest is the D26 line now buying 24 SS54s, the red line's exact price and SMT assembly. Against the last quote ($144.93 with the IP2312U, 2026-12-13 14:15): $12.06 more: the OSRAM reds add $19.19 ($24.77 against the older red's $5.58), and the IP2312U's parts and three fewer feeders take back part of it (components +$16.90, feeders -$4.65, SMT assembly -$0.19).

**Not in the quote:** SW1 and the cell holder BT1 (fitted by hand), the cell, and J1 and J3 with their own diodes and resistors (D52 with J1; D54, R13, R14, R16 with J3).

**Landed, same assumptions as below** (35 % duty, 8.25 % tax on the order and shipping, shipping taken as about $38.80 at 1.53 kg, between the two boards' earlier figures): duty $54.95, tax $16.15, **about $266.90, $26.69 a board**. With SW1 and the holder ($8.57 a board with tax): **about $35.30 a board**. The cell is extra.

## Notes written between the quotes (superseded by the 2026-12-14 10:43 quote above)

**Out of date since 2026-12-13 15:00.** The board now has a TP4056 linear charger at 1 A (C16581, with a solder hole under its ground pad) in place of the IP2312U: no L1, C3 to C6, R9 to R12 or TH1, R3 3.3 kohm, R4 1.2 kohm, and a smaller fuse (1812L200/16GR, C18198340). `jlcpcb/bom.csv`, `cpl.csv` and `gerbers.zip` are the new board and have not been uploaded. The parts and part-number counts are back to those of the 01:00 quote below, and the TP4056 costs about $0.20 against the MCP73831's $0.65, so expect about $130 for 10. U1's row in `cpl.csv` is 0: KiCad's 90 less the quarter turn the preview showed for the IP2312U in the same package. It has not been through the preview.

**2026-12-14 (AG-57, AG-58): the paragraph above is superseded.** Later on 2026-12-13 the board also got the OSRAM red (C17189008), the 2835 green (C440448), new ballasts and the mode jumpers (R9, R10, J4, J5): `jlcpcb/bom.csv` now has 17 lines and 44 parts a board, not the 01:00 quote's counts. Built up from the bow/stern board's quoted line prices (`bowstern_smt/fab/quote.md`, 2026-12-14): fixed charges $81.86 (PCB $13.00, setup $51.50, two-sided stencil $16.54, packaging $0.52, J2's fee $0.30), 17 feeders x $1.55 = $26.35, components about $46 (red LEDs about $24.77, J2 $7.47, green $5.88), SMT assembly about $2: **expect about $155 for 10**, a little more than the through-hole board's $150.84. Not re-quoted. U1's row (0) was checked in the through-hole board's preview (`bow/fab/quote.md`, 2026-12-13 22:55); this board's U1 is the same part at the same place and row.

**2026-12-14, later:** R3 (charge LED) changed from 3.3 kohm (C26010) to 1.2 kohm, R4's part (C17379), on this board and the bow/stern board: one BOM line and one $1.55 feeder fee fewer, so 16 lines and about $153.50 for 10. D13 then runs at about 2.5 mA instead of 0.9 mA.

**2026-12-14:** the 12 green LED rows in `jlcpcb/cpl.csv` were turned half a turn (D1-D6 to 0, D14-D19 to 180). The bow/stern board's placement preview showed this part (C440448) with its anode on the cathode pad at the rotation used here (`bowstern_smt/fab/quote.md`). Seen in this board's preview later on 2026-12-14: right (see the 10:43 quote above).

## 2026-12-13 14:15, assembly, 10 boards, with the IP2312U charger

Website (cart.jlcpcb.com/quote), signed in. Files: `jlcpcb/gerbers.zip`, `jlcpcb/bom.csv` (20 lines, 50 parts a board), `jlcpcb/cpl.csv`, all from after the charger change, with U1's row corrected (below). JLCPCB read the gerbers as a 2 layer board of 109 x 55 mm. Draft saved by the page as "updatedSimple_smt_gerbers"; nothing saved to the cart.

**Options:** as the quote below. All 20 BOM lines matched; J2 (C5246813) came up unticked with quantity 0 and was ticked (then the page reloaded, see the through-hole board's quote for the page quirk).

| Line | Price | Against 01:00 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil (two sides) | $16.54 | |
| Components (20 items) | $29.67 | +$1.14 |
| Feeders loading (20 x $1.55) | $31.00 | +$9.30 |
| SMT assembly | $2.40 | +$0.53 |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$144.93** | **+$10.97** |

Component lines (quantity bought): C1/C2/C6 $0.88 (40), C3-C5 $1.39 (38), green LEDs C440443 $5.82 (124), red LEDs C2827313 $5.58 (124), D13 $0.30 (20), D26 $0.61 (14), D27 $0.20 (20), F1 1812L260 $1.23 (12), J2 $7.47 (10), L1 $1.13 (14), R1/R8 $0.15 (30), R2/R7 $0.46 (22), R3 $0.06 (20), R4/R12 $0.10 (30), R5/R6 $0.08 (30), R9 $0.11 (20), R10 $0.06 (20), R11 $0.11 (20), TH1 $0.77 (14), U1 IP2312U $3.15 (10). Build time: PCB 24 hours, assembly 3-4 days (2-3 days for $49.63 more). Weight 1.09 kg.

**Placement preview (2D, top side, charger area):**
- **U1's rotation corrected.** The 2D preview showed U1 (IP2312U, C605432) a quarter turn off: its pin-1 mark at the upper left and its leads left and right, with the board's pads above and below and pin 1 at the upper right. `cpl.csv` had KiCad's 270; it is now **180** in both boards' files. The surface-mount board was uploaded with the corrected file and its preview shows U1's mark on the board's pin-1 dot. 
- D26 and D27 look as on the through-hole board's preview; the LEDs' polarity marks were **not** checked, as before.

**Not in the quote:** SW1 and the cell holder BT1 (fitted by hand), the cell, and J1 and J3 (not fitted).

**Landed, same assumptions as below** (35 % duty, 8.25 % tax, shipping about $35 at 1.09 kg): duty $50.73, tax $14.84, **about $245.50, $24.55 a board**. With SW1 and the holder ($8.57 a board with tax): **about $33.10 a board**. The cell is extra.


## 2026-12-13 01:00, assembly, 10 boards

Website (cart.jlcpcb.com/quote), signed in. Files: `jlcpcb/gerbers.zip`, `jlcpcb/bom.csv` (14 lines, 40 parts a board), `jlcpcb/cpl.csv`. JLCPCB read the gerbers as a 2 layer board of 109 x 55 mm.

**Options:** as the RowKraft quotes (`designs/RowKraft/combined/fab/quote.md`): PCB Qty 10, White mask, LeadFree HASL, 1.6 mm, 1 oz; PCB Assembly **Standard** (Economic is greyed out with these options), **Both Sides**, PCBA Qty 10, edge rails added by JLCPCB. All 14 BOM lines matched; J2 (C5246813) came up unticked with quantity 0 and was ticked.

| Line | Price |
| --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 |
| Setup fee | $51.50 |
| Stencil (two sides) | $16.54 |
| Components (14 items) | $28.53 |
| Feeders loading (14 x $1.55) | $21.70 |
| SMT assembly | $1.87 |
| Packaging | $0.52 |
| Special components fee | $0.30 |
| **Total** | **$133.96** |

Component lines: C1/C2 $0.66 (30), green LEDs C440443 $5.82 (124), red LEDs C2827313 $5.58 (124), D13 $0.30 (20), D26 $0.61 (14), D27 $0.20 (20), F1 $0.61 (20), J2 $7.47 (10), R1/R8 $0.15 (30), R2/R7 $0.46 (22), R3 $0.06 (20), R4 $0.05 (20), R5/R6 $0.08 (30), U1 $6.49 (10). No hand soldering, manual assembly or fixture lines. Build time: PCB 24 hours, assembly 3-4 days. Weight 1.06 kg. Nothing saved to the cart.

**Not in the quote:** the lever switch SW1 and the cell holder BT1 (fitted by hand), the cell, and J1 and J3 (not fitted).

**Placement preview:** every part sat on its pads. The rotations in `cpl.csv` are KiCad's (bottom side negated) and the polarity marks of the LEDs, D26, D27 and U1 were **not** checked against the preview: check them before ordering. The price does not depend on them.

**Landed, same assumptions as the RowKraft quote** (JLCPCB's flat 35 % duty, Texas tax 8.25 % on goods and shipping, shipping read off the same estimate line, about $35 at 1.06 kg): duty $46.89, tax $13.93, **about $230, $22.97 a board**. With SW1 ($4.39, Mouser) and the holder (MPD BH-18650-PC, $3.53 at Digi-Key, single-unit price) bought in the US, $8.57 a board with tax: **about $31.50 a board**. The cell (about $11.76) is extra.
