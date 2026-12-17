# powerOnly board: JLCPCB quote

**Date:** 2026-12-16, about 20:35 to 20:40 local time (the draft "powerOnly_gerbers" was last saved 20:32).

**Page:** https://cart.jlcpcb.com/smt-order/?pcbFileNo=REDACTED (draft, not saved to cart, not ordered)

## Options

- PCB: Qty 10, White solder mask (silkscreen Black by itself), LeadFree HASL, 1.6 mm, 1 oz, tented vias, 2 layers, conformal coating No. Board 109 x 55 mm; JLCPCB adds two 5 mm edge rails, so 71 x 109 mm for assembly.
- PCB Assembly: on, Standard, Assembly side **Top Side only** (all 69 parts are on Top, checked in `cpl.csv`), PCBA Qty 10. Edge rails and fiducials added by JLCPCB. Packaging, solder paste and other options at defaults.

## Charge Details, 10 boards

| Item | USD |
| --- | --- |
| PCB price | 13.00 |
| Engineering fee | 4.00 |
| Via covering | 0.00 |
| Surface finish | 1.50 |
| Board | 7.50 |
| Standard PCBA price | 170.56 |
| Setup fee | 25.75 |
| Stencil | 8.27 |
| Panel | 0.00 |
| Large size | 0.00 |
| Components (35 items) | 74.76 |
| Feeders loading fee | 52.70 |
| SMT assembly | 4.32 |
| Hand-soldering labour fee | 3.61 |
| Manual assembly | 0.33 |
| Packaging fee | 0.52 |
| Special components fee | 0.30 |
| **Total price (PCB plus assembly)** | **183.56** |

Build time: PCB 24 hours; assembly 4 to 5 days. Weight 1.31 kg. Shipping estimate (not in the total): $24.82 at the quote of the PCB alone; recheck at checkout.

An earlier read, before the top-side choice, showed a PCB price of $11.20 (engineering $4.00, surface finish $1.40, board $5.80). It is now $13.00 with the board size with edge rails. The later figure is the one in the total.

## BOM and placement

- BOM: 35 lines, all matched. J2 (C5246813, USB-C receptacle) came up with quantity 0 and was ticked, since the board uses it. No other line was unticked. No BT1, J1 or red LED lines exist in this BOM, so none of the d18650 ticks applied.
- Placements: the 3D preview draws every part on the top side. Checked by a zoom on the preview only; no arrow buttons pressed, and no part moved. No reference check of the LEDs and ICs is on file for powerOnly.

## Notes

- Battery is not in the quote (not on the assembly BOM).
- `quote_lines.json` not written: it is a per-line cost file that the main session should write from the Components table above if the cost model needs it.
