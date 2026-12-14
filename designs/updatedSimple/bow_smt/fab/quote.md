# JLCPCB quote, updatedSimple surface-mount variant

**Out of date since 2026-12-13 15:00.** The board now has a TP4056 linear charger at 1 A (C16581, with a solder hole under its ground pad) in place of the IP2312U: no L1, C3 to C6, R9 to R12 or TH1, R3 3.3 kohm, R4 1.2 kohm, and a smaller fuse (1812L200/16GR, C18198340). `jlcpcb/bom.csv`, `cpl.csv` and `gerbers.zip` are the new board and have not been uploaded. The parts and part-number counts are back to those of the 01:00 quote below, and the TP4056 costs about $0.20 against the MCP73831's $0.65, so expect about $130 for 10. U1's row in `cpl.csv` is 0: KiCad's 90 less the quarter turn the preview showed for the IP2312U in the same package. It has not been through the preview.

**2026-12-14 (AG-57, AG-58): the paragraph above is superseded.** Later on 2026-12-13 the board also got the OSRAM red (C17189008), the 2835 green (C440448), new ballasts and the mode jumpers (R9, R10, J4, J5): `jlcpcb/bom.csv` now has 17 lines and 44 parts a board, not the 01:00 quote's counts. Built up from the bow/stern board's quoted line prices (`combined_smt_bowstern/fab/quote.md`, 2026-12-14): fixed charges $81.86 (PCB $13.00, setup $51.50, two-sided stencil $16.54, packaging $0.52, J2's fee $0.30), 17 feeders x $1.55 = $26.35, components about $46 (red LEDs about $24.77, J2 $7.47, green $5.88), SMT assembly about $2: **expect about $155 for 10**, a little more than the through-hole board's $150.84. Not re-quoted. U1's row (0) was checked in the through-hole board's preview (`bow/fab/quote.md`, 2026-12-13 22:55); this board's U1 is the same part at the same place and row.

**2026-12-14, later:** R3 (charge LED) changed from 3.3 kohm (C26010) to 1.2 kohm, R4's part (C17379), on this board and the bow/stern board: one BOM line and one $1.55 feeder fee fewer, so 16 lines and about $153.50 for 10. D13 then runs at about 2.5 mA instead of 0.9 mA.

**2026-12-14:** the 12 green LED rows in `jlcpcb/cpl.csv` were turned half a turn (D1-D6 to 0, D14-D19 to 180). The bow/stern board's placement preview showed this part (C440448) with its anode on the cathode pad at the rotation used here (`combined_smt_bowstern/fab/quote.md`). Not yet seen in a preview of this board.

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
