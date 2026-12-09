# JLCPCB: d18650 combined board

## Online quote, 2026-12-09 about 1:05 pm Austin time (re-quote)

**Status:** JLCPCB's own quote page, signed in, same options as the first quote below: 10 boards, white mask, black silkscreen, lead-free HASL, 1.6 mm, tented vias, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv`, `cpl.csv` from this folder as committed in f4762a0 (in-pad vias moved, U6/U8 mask expansion 0, white LEDs 3000 K C5220765). Not saved to the cart.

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

**Status:** JLCPCB's own quote page, signed in, with the same options as the preliminary board's quote: 10 boards, white mask, black silkscreen, lead-free HASL, Standard PCBA on both sides. Files: `gerbers.zip`, `bom.csv`, `cpl.csv` from this folder (board as committed in 0f58679). Not saved to the cart.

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
