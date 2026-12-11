# PCBWay: combined board

> **Cancelled on 2026-12-10, unpaid** (user decision): its files were from before the fixes below. By then PCBWay had priced the parts: $33.49 for the 10 boards and $253.83 for assembly ($88.00 labor, $165.83 components), $287.32 in all before shipping and duty. That price is for the old files; PCBWay still had open questions on the boards and was reviewing the assembly. For a new quote, start again with the current files.
>
> **Files changed after this quote (2026-12-08 afternoon):** the board now adds R25, R26 and C23 (all Basic parts) and two red LEDs (D32, D33), moves the sidelight LEDs and J1, and adds fiducials and test pads. Re-upload the current files in this folder before ordering; the price change should be a few cents per board. The counts to enter are now 33 unique parts (the lines of `bom.csv`), 89 SMD and 1 through-hole.

**Status:** cancelled (above). It was submitted for PCBWay's review on 2026-12-08 at 8:05 am Austin time: 10 boards with turnkey assembly on both sides, white mask. Both items then showed "Subject to audit" in the cart (PCB W1279800AS1V1, assembly T-1V2W1279800A). The cart showed $0 for components until PCBWay had priced them.

Files were sent the way the PCBWay Plug-in for KiCad does it: gerbers, BOM, positions and IPC-356 netlist in one zip. PCBWay detected a 2-layer board, 109.05 × 55.05 mm.

Board options: FR-4 TG130-140 (upgraded to TG150 free), 1.6 mm, 6/6 mil, 0.3 mm min hole, **white mask, black silkscreen**, HASL lead free, 1 oz copper, tented vias. All are PCBWay defaults except the mask; PCBWay switched the silkscreen to black with it.

## Bare boards

Prices below are for green mask with a 24-hour build. White mask cost the same at 10 boards ($33.49) but takes 3–4 days.

| Quantity | Total | Per board |
| --- | --- | --- |
| 5 | $28.56 | $5.71 |
| 10 | $33.49 | $3.35 |
| 15 | $38.17 | $2.54 |
| 50 | $70.18 | $1.40 |
| 75 | $93.30 (3–4 days) | $1.24 |
| 100 | $109.99 (3–4 days) | $1.10 |

JLCPCB for comparison: $10 for 10, $30 for 50, $50 for 100.

## Assembly labor (turnkey, both sides, single pieces)

Entered: 34 unique parts, 84 SMD, 0 BGA/QFP, 1 through-hole (J2). The online price did not change with these counts.

| Quantity | Shown | Note |
| --- | --- | --- |
| 10 | $29.00 | promotional; list price $142.00 |
| 20 | $29.00 | promotional |
| 50 | $180.04 | $3.60 per board |
| 200 | $294.15 | $1.47 per board |

The page says assembly prices exclude parts and PCB, and the final price follows PCBWay's review.

## Shipping (DHL 2–4 days to the US)

| Order | Weight | Shipping |
| --- | --- | --- |
| 5 bare boards | 0.11 kg | $26.55 |
| 10 assembled boards | 0.71 kg | $28.95 (shown discounted to $0 as a new-customer offer) |

Customs duties and VAT are not included.

## Still needed for a full comparison

| Item | Figure |
| --- | --- |
| Parts per board | $16.58 for the old files; needs a new quote |
| Parts PCBWay can't source | after review (watch the LV CRBP.01 green LED, C17387904) |
| Stencil | not shown; ask whether it is included with assembly |
| Assembly at the report's quantities without the promotion | after review |
| Lead time with assembly | after review |
