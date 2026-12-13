# JLCPCB quote, updatedSimple through-hole board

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
