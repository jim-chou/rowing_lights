# JLCPCB quote, updatedSimple through-hole board

**Gerbers since 2026-12-24, evening (rounded tracks):** made again from commit 00e5d42, with the corners of the long and wide tracks rounded (UX-27). Only the two copper layers changed, and the commit, code and date printed in the silkscreen; mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The quotes below are all of older gerbers; no price change is expected, so the board was not quoted again.

**Gerbers since 2026-12-21 (silkscreen cleanup):** made again from commit b6abaec, with the printing tidied on both faces. Only the two silkscreen layers changed; copper, mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The quote of 2026-12-24 is the first with them; the ones below it are of older files.

**`cpl.csv` corrected (2026-12-19):** J2 (USB-C socket, C5246813) moved from Y -53.35 to **-54.49**. JLCPCB's model of it has its reference point 1.14 mm from KiCad's, so the old row put the contacts 1.14 mm off their pads (found on powerOnly, 2026-12-18; here by `fab_check.py`, which now compares JLCPCB's library pads with the board's). Every other IC, connector and polarized part is turned and placed right. In JLCPCB's preview, 2026-12-19 00:22, J2's contacts are on their pads and its mouth is flush with the top edge; C1 (270) and C2 (90), not looked at closely before, have the part's "+" beside the board's and the minus stripe on the GND side. It was opened only for the preview (5 boards, default options), **nothing saved to the cart**. The quotes of 2026-12-14 and before were made with the old row; no price depends on it. The quote of 2026-12-24 has the new one.

## 2026-12-24, JLCONE, 10 boards, `jlcpcb` build with the present files

JLCPCB's desktop app, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "simple_bow_gerbers_Y5", assembly number SMT026122464619-14… (gone from the cart later that day, cause unknown). Options as in the full list's quotes below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). Files: `jlcpcb/gerbers.zip` (stamped b6abaec), `bom.csv` and `cpl.csv`; the gerbers were uploaded from a copy with the board's name in the file name, because a cart entry takes it from there. Every file uploaded was byte for byte the committed one. This is the first quote of the full list with the corrected J2 row (2026-12-19) and the gerbers made after the silkscreen cleanup.

All 14 BOM lines matched; J2 came up unticked with quantity 0 and was ticked. Placement preview looked at on both sides: every part on its pads, nothing moved.

| Line | Price | Against 2026-12-14 10:41 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (14 items) | $38.22 | -$0.10 |
| Feeders loading (6 x $1.55) | $9.30 | |
| SMT assembly | $0.64 | |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $12.01 | |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$153.91** | **-$0.10** |

Component lines (quantity bought): C1/C2 C88807 $1.28 (24), green LEDs C331033 $5.38 (121), red LEDs C6138614 $18.19 (120), D13 C85160 $0.63 (15), D26/D53 C22452 $1.04 (24), D27 C2456 $0.23 (15), D55 C19077523 $0.57 (14), F1 C18198340 $0.79 (14), J2 C5246813 $7.44 (10), R1/R2/R7/R8 C119283 $0.47 (45), R3 C18724297 $0.14 (12), R4 C18724307 $0.12 (12), R5/R6/R15 C27834 $0.11 (40), U1 C16581 $1.83 (10). Build time: PCB 24 hours, assembly 4-5 days. Weight 1.59 kg.

**Not in the quote:** the same parts as in the next section. **Landed:** as worked out there, less about a cent a board.

## 2026-12-14 10:41, assembly, 10 boards, `jlcpcb` build, with J2's own diode and the VBUS clamp (UX-15)

Website, signed in. Files as committed in 0211fc5 (board stamped 6e05e8f): since the quote below, D53 (J2's SS54) joins D26 on the C22452 line, R15 (J2's bleeder) joins the R5, R6 line, D55 (SMAJ5.0A, C19077523) is a new line, and F1 is the 1812 PTC (C18198340, UR-11) in place of the MF-R185. 14 BOM lines, 43 parts a board. JLCPCB read the gerbers as a 2 layer board of 109 x 55 mm. Draft "updatedSimple_th_gerbers"; **nothing saved to the cart**.

**Options:** as below (PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB). All 14 lines matched; J2 came up unticked with quantity 0 and was ticked, then the page reloaded for the counting quirk.

**Placement preview (2D, top side), the first check of these rows:**
- D53 (`cpl.csv` rotation 0): the cathode band is at the left pad, which the preview marks "−", the board's cathode pad on the common VBUS, with the silkscreen's cathode bar on the same end.
- D55 (rotation 270): the "−" pad (cathode, VBUS) is at the top, toward the top edge, with the body's band at that end and the silkscreen's cathode bar there; it looks as D26 (also 270, checked 2026-12-13) does.
- R15 on its pads. The other parts were not looked at again.

| Line | Price | Against 2026-12-13 22:55 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (14 items) | $38.32 | +$0.27 |
| Feeders loading (6 x $1.55) | $9.30 | +$3.10 (D55, and F1 now surface-mount) |
| SMT assembly | $0.64 | +$0.17 |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $12.01 | -$0.37 (F1 no longer through-hole) |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$154.01** | **+$3.17** |

Component lines (quantity bought): C1/C2 C88807 $1.28 (24), green LEDs C331033 $5.41 (121), red LEDs C6138614 $18.26 (120), D13 C85160 $0.59 (15), **D26/D53 C22452 $1.04 (24)**, D27 C2456 $0.24 (15), **D55 C19077523 $0.57 (14)**, F1 C18198340 $0.79 (14), J2 C5246813 $7.47 (10), R1/R2/R7/R8 C119283 $0.47 (45), R3 C18724297 $0.14 (12), R4 C18724307 $0.12 (12), **R5/R6/R15 C27834 $0.11 (40)**, U1 TP4056 C16581 $1.83 (10); they add to $38.32. Build time: PCB 24 hours, assembly 4-5 days. Weight 1.59 kg.

**Not in the quote:** SW1 and the cell holder BT1 (fitted by hand), the cell, and J1 and J3 with their own diodes and resistors (D52 with J1; D54, R13, R14, R16 with J3), fitted by hand only when those sockets are.

**Landed, same assumptions as below** (35 % duty, 8.25 % tax on the order and shipping, shipping about $39.30 at 1.59 kg): duty $53.90, tax $15.95, **about $263.20, $26.32 a board**. With SW1 and the holder bought in the US ($8.57 a board with tax): **about $34.90 a board**. The cell is extra.

## 2026-12-13 22:55, assembly, 10 boards, `jlcpcb` build, with the TP4056 charger

Website (cart.jlcpcb.com/quote), signed in. Files: `jlcpcb/gerbers.zip` from `fab_outputs.py` at board commit 2764e72 (the QR codes and new labels), `jlcpcb/bom.csv` (13 lines, 40 parts a board), `jlcpcb/cpl.csv`. JLCPCB read the gerbers as a 2 layer board of 109 x 55 mm. Draft saved by the page as "updatedSimple_th_gerbers"; nothing saved to the cart.

**Options:** as the quotes below: PCB Qty 10, White mask, LeadFree HASL, 1.6 mm, 1 oz, tented vias; PCB Assembly **Standard**, **Both Sides**, PCBA Qty 10, edge rails added by JLCPCB. All 13 BOM lines matched; J2 (C5246813) came up unticked with quantity 0 and was ticked.

| Line | Price | Against 14:10 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (13 items) | $38.05 | -$5.63 |
| Feeders loading (4 x $1.55) | $6.20 | -$12.40 |
| SMT assembly | $0.47 | -$0.57 |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $12.38 | +$0.04 |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$150.84** | **-$18.56** |

Component lines (quantity bought): C1/C2 $1.28 (24), green LEDs C331033 $5.41 (121), red LEDs C6138614 $18.26 (120), D13 $0.59 (15), D26 $0.61 (14), D27 $0.24 (15), F1 MF-R185 $1.55 (11), J2 $7.47 (10), R1/R2/R7/R8 $0.47 (45), R3 $0.14 (12), R4 $0.12 (12), R5/R6 $0.08 (30), U1 TP4056 C16581 $1.83 (10). Build time: PCB 24 hours, assembly 4-5 days. Weight 1.59 kg.

**Placement preview (2D, top side):** U1 (TP4056, `cpl.csv` rotation 0) sits with its leads above and below, on the pads, and its pin-1 mark at the lower left, where the board's pad 1 is (x 147.09, y 105.65). This is the first check of that row. The other parts were not looked at again.

**Not in the quote:** SW1 and the cell holder BT1 (fitted by hand), the cell, and J1 and J3 (not fitted).

**Landed, same assumptions as below** (35 % duty, 8.25 % tax on the order and shipping, shipping about $39.30 at 1.59 kg): duty $52.79, tax $15.69, **about $258.60, $25.86 a board**. With SW1 and the holder bought in the US ($8.57 a board with tax): **about $34.40 a board**. The cell is extra.

## 2026-12-13 14:10, assembly, 10 boards, `jlcpcb` build, with the IP2312U charger

Website (cart.jlcpcb.com/quote), signed in. Files: `jlcpcb/gerbers.zip`, `jlcpcb/bom.csv` (21 lines, 50 parts a board), `jlcpcb/cpl.csv`, all from after the charger change (IP2312U at 1.35 A, L1, C3 to C6, R9 to R12, TH1, the 2.5 A fuse, R3 470 ohm, R4 100 kohm). JLCPCB read the gerbers as a 2 layer board of 109 x 55 mm. Draft saved by the page as "updatedSimple_th_gerbers"; nothing saved to the cart.

**Options:** as the quote below: PCB Qty 10, White mask, LeadFree HASL, 1.6 mm, 1 oz; PCB Assembly **Standard**, **Both Sides**, PCBA Qty 10, edge rails by JLCPCB. All 21 BOM lines matched; J2 (C5246813) came up unticked with quantity 0 and was ticked.

| Line | Price | Against 01:05 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (21 items) | $43.68 | +$1.32 |
| Feeders loading (12 x $1.55) | $18.60 | +$12.40 |
| SMT assembly | $1.04 | +$0.64 |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $12.34 | -$0.04 |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$169.40** | **+$14.32** |

Component lines (quantity bought): C1/C2 $1.28 (24), C3-C5 C98190 $1.39 (38), C6 $0.44 (20), green LEDs C331033 $5.40 (121), red LEDs C6138614 $18.25 (120), D13 $0.34 (15), D26 $0.61 (14), D27 $0.24 (15), F1 MF-R250 $2.06 (10), J2 $7.47 (10), L1 $1.13 (14), R1/R2/R7/R8 $0.47 (45), R3 $0.14 (12), R4 $0.12 (12), R5/R6 $0.08 (30), R9 $0.11 (20), R10 $0.06 (20), R11 $0.11 (20), R12 $0.07 (20), TH1 $0.77 (14), U1 IP2312U $3.15 (10). The charger IC is cheaper than the MCP73831 ($6.49), which is why the ten extra parts add only $1.32. Build time: PCB 24 hours, assembly 4-5 days. Weight 1.61 kg.

**Placement preview (2D, top side, charger area):**
- **U1's rotation corrected.** The 2D preview showed U1 (IP2312U, C605432) a quarter turn off: its pin-1 mark at the upper left and its leads left and right, with the board's pads above and below and pin 1 at the upper right. `cpl.csv` had KiCad's 270; it is now **180** in both boards' files. The surface-mount board was uploaded with the corrected file and its preview shows U1's mark on the board's pin-1 dot. This quote was made with the old file; the price does not depend on it.
- D26: the part's cathode band is at the cathode pad (toward the top edge). D27: its band is at the K mark.
- L1, C3 to C6, R9 to R12 and TH1 sit on their pads (no polarity).
- The through-hole LEDs' and the other old parts' rotations were not looked at again.

**Page quirk:** after ticking J2 the page counted "22 parts confirmed" of 21 and NEXT then asked about unselected parts. Reloading the page (the draft keeps the tick) cleared it.

**Not in the quote:** SW1 and the cell holder BT1 (fitted by hand), the cell, and J1 and J3 (not fitted).

**Landed, same assumptions as below** (35 % duty, 8.25 % tax, shipping about $39.60 at 1.61 kg): duty $59.29, tax $17.24, **about $285.50, $28.55 a board**. With SW1 and the holder bought in the US ($8.57 a board with tax): **about $37.10 a board**. The cell is extra.


## 2026-12-13 01:05, assembly, 10 boards, `jlcpcb` build

Website (cart.jlcpcb.com/quote), signed in. Files: `jlcpcb/gerbers.zip`, `jlcpcb/bom.csv` (13 lines, 40 parts a board), `jlcpcb/cpl.csv`. This is the board as JLCPCB can fit it, not the parts list in `bom.csv`: JLCPCB does not stock the Cree green oval, so the greens are the TOGIALED straw-hat C331033 (as in RowKraft's `jlcpcb` build), and all four ballast resistors are 12 ohm (C119283), which the run-time model picks for that green (`sim/runtime_model.py`, variant `main_jlcpcb`).

**Options:** as the RowKraft quotes: PCB Qty 10, White mask, LeadFree HASL, 1.6 mm, 1 oz; PCB Assembly **Standard**, **Both Sides**, PCBA Qty 10, edge rails added by JLCPCB. All 13 BOM lines matched; J2 (C5246813) came up unticked with quantity 0 and was ticked.

| Line | Price |
| --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 |
| Setup fee | $51.50 |
| Stencil | $8.27 |
| Components (13 items) | $42.36 |
| Feeders loading | $6.20 |
| SMT assembly | $0.40 |
| Hand-soldering labor | $3.61 |
| Manual assembly | $12.38 |
| PCB assembly fixture | $16.54 |
| Packaging | $0.52 |
| Special components fee | $0.30 |
| **Total** | **$155.08** |

Component lines: C1/C2 $1.28 (24), green LEDs C331033 $5.40 (121), red LEDs C6138614 $18.25 (120), D13 $0.34 (15), D26 $0.61 (14), D27 $0.24 (15), F1 $1.48 (11), J2 $7.47 (10), R1/R2/R7/R8 $0.47 (45), R3 $0.14 (12), R4 $0.13 (12), R5/R6 $0.08 (30), U1 $6.49 (10). Build time: PCB 24 hours, assembly 4-5 days. Weight 1.56 kg. Nothing saved to the cart.

**Not in the quote:** the lever switch SW1 and the cell holder BT1 (fitted by hand), the cell, and J1 and J3 (not fitted).

**Placement preview:** every part sat on its pads. The through-hole LEDs' rotations follow RowKraft's checked `cpl.csv`; the other rotations are KiCad's and were **not** checked against the preview.

**Landed, same assumptions as the RowKraft quote** (35 % duty, 8.25 % tax, shipping about $39 at 1.56 kg): duty $54.28, tax $16.03, **about $265, $26.46 a board**. With SW1 and the holder bought in the US ($8.57 a board with tax): **about $35.00 a board**. The cell is extra.

## 2026-12-13, estimate: bare boards from OSH Park, parts soldered by hand

**From before the charger change of 2026-12-13** (IP2312U at 1.35 A in place of the MCP73831, a 3 A fuse): the new charger's parts are not priced here. At JLCPCB they added $1.32 per 10 boards in parts (the 14:10 quote above); bought by hand in tens they will cost more than that. **Since 2026-12-13 15:00 the charger is a TP4056** (ESOP-8, 1.27 mm lead pitch, ground pad soldered through a hole from the back; about $0.20 at LCSC, not stocked by Mouser under that name), with the same count of parts as the MCP73831 build priced below; U1's line and the SOT-23-5 remark below are the MCP73831's.

An estimate, not a quote. The board has RowKraft's 55 x 109 mm outline (9.29 square inches, checked in this board's `jlcpcb/gerbers.zip`), so OSH Park's price is the one worked out for the RowKraft USB-C board in `designs/RowKraft/combined_usbc/fab/oshpark/quote.md` (published rates; nothing was uploaded). Parts are the list in `bom.csv` (Cree ovals, 8.2 and 10 ohm), for 10 boards, no spares.

| Part | Qty | Each | Cost | Price from |
| --- | --- | --- | --- | --- |
| C1, C2 Rubycon 25TWL10MEFC5X11 | 20 | $0.118 | $2.36 | Mouser, 2026-12-12 (RowKraft quote) |
| Green Cree C5SMF-GJE-CW34Q7T2 | 120 | $0.276 | $33.12 | Mouser's price for 60, 2026-12-12 |
| Red Cree C5SMF-RJE-CU14QBB2 | 120 | $0.188 | $22.56 | Mouser's price for 60, 2026-12-12 |
| R1, R2, R7, R8 YAGEO MF0207 | 40 | $0.054 | $2.16 | Mouser, 2026-12-12 (33 ohm of the same series) |
| R3, R4 Vishay MBA0204 | 20 | $0.147 | $2.94 | Mouser, 2026-12-12 |
| U1 MCP73831T-2ACI/OT | 10 | $0.76 | $7.60 | Mouser, 2026-12-12 |
| SW1 Omron V-154-1C25 | 10 | $4.39 | $43.90 | Mouser, 2026-12-12 |
| BT1 MPD BH-18650-PC | 10 | $3.53 | $35.30 | worked back from the $8.57 a board above |
| D13, D26, D27, F1, J2, R5, R6 | 70 | | about $24 | **guessed**, not looked up: D13 $0.24, D26 $0.45, D27 $0.12, F1 $0.45, J2 $0.90, R5/R6 $0.10 |
| **Parts** | | | **about $174** | |
| With 8.25 % tax (shipping free over $50) | | | **about $188, $18.80 a board** | |

| Boards from | Boards bought | Board price | Boards, per light built | Parts | **All-in, a board** |
| --- | --- | --- | --- | --- | --- |
| OSH Park prototype, 4 sets of 3 | 12 | $185.85 | $18.59 (10 built, 2 spare) | $18.80 | **about $37** |
| OSH Park medium run | 20 | $185.85 | $18.59 (10 built, 10 spare) | $18.80 | **about $37**, or **about $28** if all 20 are built |
| OSH Park medium run, if 10 can be had at the $100 minimum | 10 | $100.00 | $10.00 | $18.80 | **about $29** |
| OSH Park prototype, one set | 3 | $46.45 | $15.48 | about $20 (smaller price breaks) | **about $35** |
| JLCPCB bare, landed | 10 | $42.91 | $4.29 | $18.80 | **about $23** |
| JLCPCB assembled (quote above) | 10 | | | | **about $35.00** |

- No sales tax is counted on the OSH Park boards (not known whether it collects for Texas: up to $1.50 a board more). No duty and free shipping.
- The guessed lines are about $24 of the $174: if they are 40 % out, the total moves by $1 a board.
- OSH Park's boards are purple with gold pads, not white, and JLCPCB's assembled price buys straw-hat greens and 12 ohm resistors, a dimmer light than this parts list (21.1 against 34.7 cd green at the start).
- Each board needs 24 LEDs, 6 axial resistors, 2 capacitors, D27, F1, the holder and SW1 soldered by hand, plus five surface-mount parts: U1 (SOT-23-5), D26 (SMA), R5, R6 (0805) and the USB-C socket J2.
