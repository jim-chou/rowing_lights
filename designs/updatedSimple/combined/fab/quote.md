# JLCPCB quote, updatedSimple through-hole board

**Out of date since 2026-12-13 07:00.** Everything below was quoted or estimated with the old charger (MCP73831, 0.5 A). The board now has the IP2312U switching charger at 1.35 A: 10 more parts a board (L1, C3 to C6, R9 to R12, TH1), a larger fuse, and R3 and R4 at new values. `jlcpcb/bom.csv`, `cpl.csv` and `gerbers.zip` are the new board (50 placements); they have not been uploaded. From JLCPCB's catalogue prices the new parts cost about $0.70 a board, and the 6 or 7 extra part numbers about $1.55 each in feeder loading: roughly $12 to $15 more per 10 boards. The charger parts' rotations in `cpl.csv` are KiCad's and have not been through JLCPCB's preview.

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

**From before the charger change of 2026-12-13** (IP2312U at 1.35 A in place of the MCP73831, a 3 A fuse): the new charger's parts add roughly $2 to $3 a board bought in tens, not priced here.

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
- OSH Park's boards are purple with gold pads, not white, and JLCPCB's assembled price buys straw-hat greens and 12 ohm resistors, a dimmer light than this parts list (20.8 against 34.7 cd green at the start).
- Each board needs 24 LEDs, 6 axial resistors, 2 capacitors, D27, F1, the holder and SW1 soldered by hand, plus five surface-mount parts: U1 (SOT-23-5), D26 (SMA), R5, R6 (0805) and the USB-C socket J2.
