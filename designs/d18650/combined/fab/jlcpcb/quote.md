# JLCPCB: d18650 combined board

## Online quote, 2026-12-09 about 4:30 pm Austin time (third quote)

**Status:** JLCPCB's own quote page, signed in, same options as before: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, 1 oz, tented vias, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv`, `cpl.csv` from this folder as committed in 634aff3 (the RC snubbers R34/C25 and R35/C26, the part-number merge of C4/C7, C14 and R6/R7 with R36-R38, standard 2 mm-mask fiducials, test pads). Not saved to the cart.

JLCPCB matched all 42 BOM lines (118 parts). The same three lines came up unticked as before (BT1, D31/D33, J1/J2) and were ticked; JLCPCB pools D31 and D33 under one part number, so it bills 41 items. The placement preview showed every part on its pads on both sides, polarity marks as before. Every line's cost was read from the BOM step into `quote_lines.json`; they add up to the $124.59 below.

Since this quote: R7 and R36-R38 were moved as a row toward the board edge so the 'Port' label could be centred (`gerbers.zip` bottom layers and four `cpl.csv` rows updated). Part numbers, quantities and joints are unchanged, so the price is too.

Also since this quote (DA-14, not yet re-quoted): R9 to 5.1 ohm on the R16/R17 line (C17724) and R20, R21, R25, R26 to 100k on the R5 line (C149504), removing C137529 and C17713; C5, C8, C14 to the Basic X5R C377773 in place of C2762602. `bom.csv` now has 40 lines on 39 part numbers; `design.json` changed_after_quote prices it at about $5 less per 10-board order.

Also since this quote (review fixes DA-15 to DA-17, not yet re-quoted): R39 and R40 added on the 5.1k line (C27834), R23 moved from the 1M to the 100k line (C149504), R8 and R11 moved to the cell contacts (R8 is now on the bottom side). `bom.csv` still has 40 lines on 39 part numbers, now 120 parts; about $0.15 more per 10-board order. Check the four changed `cpl.csv` rows (R8, R11, R39, R40) in the placement preview at the next quote.

Also since this quote (review fixes DA-18 to DA-20, not yet re-quoted): R31 82k to 100k on the R5 line (C149504), removing C17840; R24 1k to 5.1k on the R1 line (C27834); C14 to 22uF on the C21 line (C45783); Q3's source rerouted (`gerbers.zip` copper and plated drill files, three more vias). `bom.csv` now has 39 lines on 38 part numbers, still 120 parts. No part moved, so `cpl.csv` is unchanged. By `report/cost_model.py`, about $1 less per 10-board order (one feeder fee less, dearer C14).

Also since this quote (DA-18, not yet re-quoted): R41 added on the 5.1k line (C27834) and D36 on the D34/D35 line (C22466351), both on the bottom side near R11. `bom.csv` still has 39 lines on 38 part numbers, now 122 parts; `cpl.csv` has the two new rows, with D36 at 0° like D35 (same orientation on the board); `gerbers.zip` regenerated (bottom copper, mask, paste and silkscreen changed). About $0.35 more per 10-board order at the quote's line prices. Check D36's cathode mark and R41 in the placement preview at the next quote.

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
- **Other rotations (fixed 2026-12-09):** every polarized part was then checked in the preview against the board's pads and pin-1 marks (and, for the white LEDs, the OSRAM datasheet: large pad = cathode). 17 more differ from KiCad, so `cpl.csv` adds to the board's rotation: 180° for D20-D23 and U2 (top), and Q1, Q2, Q3, Q4, Q6, U9, U6, D28, D31, D32 and D35 (bottom); 270° for U1 and U5 (bottom, giving 0°). A third upload (white mask) showed every one with its pin-1 or + mark on the right pad. The rest already matched: BT1 (at 0°), D1-D17, D24-D27, D29, D30, D33, D34, Q5, Q7, Q8, U3, U4, U8, J1, J2. Re-exporting the CPL from KiCad undoes all of these.
- Add an assembly note on diode and LED polarity, as for the preliminary board.
- Customs description: JLCPCB asks for one before the cart.
