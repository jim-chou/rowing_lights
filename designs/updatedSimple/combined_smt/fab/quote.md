# JLCPCB quote, updatedSimple surface-mount variant

**Out of date since 2026-12-13 07:00.** Everything below was quoted or estimated with the old charger (MCP73831, 0.5 A). The board now has the IP2312U switching charger at 1.35 A: 10 more parts a board (L1, C3 to C6, R9 to R12, TH1), a larger fuse, and R3 and R4 at new values. `jlcpcb/bom.csv`, `cpl.csv` and `gerbers.zip` are the new board (50 placements); they have not been uploaded. From JLCPCB's catalogue prices the new parts cost about $0.70 a board, and the 6 or 7 extra part numbers about $1.55 each in feeder loading: roughly $12 to $15 more per 10 boards. The charger parts' rotations in `cpl.csv` are KiCad's and have not been through JLCPCB's preview.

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
