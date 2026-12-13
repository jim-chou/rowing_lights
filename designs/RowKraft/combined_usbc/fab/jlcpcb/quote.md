# JLCPCB quotes, RowKraft USB-C board (`combined_usbc`)

## 2026-12-13 06:47, assembly, 10 boards, the first quote of this board

Website, signed in. The board as committed in f27311c (D13 the 3 mm yellow LED between J1 and J2, RX-15). Draft saved by the page as "rowkraft_usbc_gerbers"; nothing saved to the cart.

**Files** in this folder:
- `gerbers.zip`: kicad-cli from a copy of the committed board, with the commands in AGENTS.md. JLCPCB read it as "2 layer board of 109x55mm".
- `bom.csv` (11 lines, 23 parts): the same parts as the combined board's JLCPCB build (`../../../combined/fab/jlcpcb/bom.csv`), with three changes:
  - D13 is the 3 mm Everlight 204-10UYD/S530-A3-L (C85160).
  - R5 and R6 (C27834) are added.
  - J2, the GCT USB4125-GF-A-0190 (C5246813), is added and fitted by JLCPCB.
- `cpl.csv`:
  - Rows copied from the combined board's checked file for C1, C2, D1-D12, R1-R4 and U1, which sit in the same places (variant_check).
  - New rows for D13, J2, R5 and R6 at their pad centres, in the same frame (KiCad absolute, y negative).

**Not in the JLCPCB BOM** (fitted by hand afterwards): SW1 (Omron V-154-1C25) and BT1 (cell). J1 (USB-B) and the spare J3 are not fitted in this build.

**Options:** as the combined board's quotes. White mask, LeadFree HASL, 1.6 mm, 1 oz, PCB Qty 10, PCB Assembly **Standard**, **Both Sides**, PCBA Qty 10, edge rails by JLCPCB (71 x 109 mm), everything else default.

**BOM step:** all 11 lines matched. J2 came up unticked with quantity 0 and the note "The processing of this component is difficult. A special component fee of $0.0300 per piece will be charged"; I ticked it.

**Placement preview (2D):**
- J2: mouth at the top edge, the six tails on their pads, the four shell legs over their holes.
- D13: "+" on the anode pad (pad 2, CHG_A, toward the top edge), flat on the cathode side.
- U1: the pin-1 dot by the board's triangle, as on the combined board.
- R5, R6: on their pads.
- Rotations used: D13 270, J2 180, R5 180, R6 0.

| Line | Price | Against the combined board (2026-12-12 15:00) |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (11 items) | $29.01 | +$7.68 |
| Feeders loading | $4.65 | +$3.10 (J2 and R5/R6 are SMD) |
| SMT assembly | $0.36 | +$0.27 |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $6.93 | +$0.13 |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | +$0.30 |
| **Total** | **$134.69** | **+$11.48** |

**Component lines:**

| Part | JLCPCB part | Qty bought | Cost |
| --- | --- | --- | --- |
| C1/C2 | C88807 | 24 | $1.28 |
| D1-D6 | C331033 | 61 | $3.34 |
| D7-D12 | C6138614 | 60 | $9.13 |
| D13 | C85160 | 15 | $0.59 |
| J2 | C5246813 | 10 | $7.47 |
| R1 | C119150 | 15 | $0.16 |
| R2 | C1375039 | 11 | $0.21 |
| R3 | C18724297 | 12 | $0.14 |
| R4 | C18724310 | 12 | $0.13 |
| R5/R6 | C27834 | 30 | $0.08 |
| U1 | C424093 | 10 | $6.49 |

Build time: PCB 24 hours, assembly 4-5 days. Weight 1.41 kg. Coupons offered: "Save $20.00" and "Save $15.00" (not applied).

**Landed (estimate)**, with the same assumptions as the combined board's `../../../combined/fab/quote.md`:
- Shipping about $38 (UPS Express Saver DDP, interpolated for 1.41 kg).
- Duty at JLCPCB's flat 35 % (DDP): $47.14.
- Texas tax at 8.25 % on goods and shipping: $14.25.
- **Total $234.08, $23.41 a board** ($274.08 with the model's $40 brokerage).
- SW1 from Mouser, fitted by hand ($4.39 each, $47.52 for 10 with tax): **$28.16 a board**, or $32.16 with brokerage.

The cell (BT1) is not included. For comparison, the combined board came to $28.80 a board with J1 and SW1. The USB-C board costs about $1.65 a board more from JLCPCB. J1 no longer has to be bought and soldered by hand, so all in it comes to $0.64 a board less.
