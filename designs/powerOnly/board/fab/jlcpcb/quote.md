# powerOnly board: JLCPCB quote

## Quote of 2026-12-19: green, lead-free, Economic assembly, $143.57 for 10 boards

**The chosen options (user, 2026-12-19): green solder mask, white silkscreen, lead-free HASL.**

**Date:** 2026-12-19, about 00:18 local time. Draft only: not saved to the cart, not ordered. Files: commit 2482788's gerbers, with the `bom.csv` and `cpl.csv` of 2026-12-18. The files in this folder are newer: the power button SW1 sits 6.2 mm higher (gerbers and its `cpl.csv` row) the QR codes are printed as white blocks, and the silkscreen was tidied on 2026-12-21 (commit b6abaec, printing only). R18, a third 10k resistor (C17414), was added on 2026-12-24. **This quote was not made from the files now in this folder: repeat it with them (the gerbers of the commit named in `board_commit.txt`, and `cpl.csv`) before an order.** The price should change by cents: one more part on a Basic part number already in the list, and no layer or option differs.

**Options:** PCB Qty 10, green solder mask, white silkscreen, **LeadFree HASL**, 1.6 mm, 1 oz, 2 layers; PCB Assembly **Economic**, top side only, PCBA Qty 10.

| Item | USD |
| --- | --- |
| PCB price | 11.20 |
| Engineering fee | 4.00 |
| Via covering | 0.00 |
| Surface finish | 1.40 |
| Board | 5.80 |
| Economic PCBA price | 132.37 |
| Setup fee | 8.24 |
| Stencil | 1.55 |
| Panel | 0.00 |
| Large size | 0.00 |
| Components (35 items) | 73.44 |
| Extended components fee | 40.17 |
| SMT assembly | 3.74 |
| Hand-soldering labour fee | 3.61 |
| Manual assembly | 0.33 |
| Special components fee | 0.30 |
| Nitrogen reflow | 0.99 |
| **Total price (PCB plus assembly)** | **143.57** |

Build time: PCB 24 hours; assembly 2 to 3 days. Weight 1.12 kg. Shipping and tax are not in the total.

- **Against white with leaded HASL ($142.17, below): $1.40 more**, all of it the surface finish.
- **BOM:** 35 lines detected, 35 confirmed.

## Quote of 2026-12-18: Economic assembly, $142.17 for 10 boards

**Date:** 2026-12-18, about 23:52 local time. Draft only: not saved to the cart, not ordered. Files: commit 2482788's gerbers and `bom.csv` (eight capacitors moved to Basic part numbers: C2, C12, C21, C23, C26 to C377773, C6, C9, C10 to C45783), with the corrected `cpl.csv` below.

**Changed since (2026-12-19):** SW1 moved 6.2 mm up (`cpl.csv` row Y -62.00 to -55.80) and the power label went under it. Same parts, pads and board size, so the price should not change; not quoted again. Upload the new gerbers and `cpl.csv` before ordering, and look at SW1 in the preview.

**Options:** PCB Qty 10, white solder mask, **HASL with lead**, 1.6 mm, 1 oz, 2 layers; PCB Assembly **Economic**, top side only, PCBA Qty 10.

| Item | USD |
| --- | --- |
| PCB price | 9.80 |
| Engineering fee | 4.00 |
| Via covering | 0.00 |
| Surface finish | 0.00 |
| Board | 5.80 |
| Economic PCBA price | 132.37 |
| Setup fee | 8.24 |
| Stencil | 1.55 |
| Panel | 0.00 |
| Large size | 0.00 |
| Components (35 items) | 73.44 |
| Extended components fee | 40.17 |
| SMT assembly | 3.74 |
| Hand-soldering labour fee | 3.61 |
| Manual assembly | 0.33 |
| Special components fee | 0.30 |
| Nitrogen reflow | 0.99 |
| **Total price (PCB plus assembly)** | **142.17** |

Build time: PCB 24 hours; assembly 2 to 3 days. Weight 1.12 kg. Shipping and tax are not in the total.

- **Against the quote of 2026-12-16 ($183.56): $41.39 less.** Not like for like: that one was Standard assembly with lead-free HASL.
- **Finish.** With Economic assembly the page did not offer white with lead-free HASL or with ENIG. It offered white with leaded HASL, and green, black or blue with lead-free HASL. Bare boards in green or black with lead-free HASL showed $11.20, so the total would be about $143.57 (calculated, not quoted).
- **Quantity.** JLCPCB's assembly FAQ (read 2026-12-18) limits Economic assembly to 30 boards an order unless they are panelized. The cost model uses the Standard quote's fees above 30.
- **Extended fee.** The BOM page labels 16 of the 35 lines Extended; the fee equals 13 at $3.09. JLCPCB exempts "Preferred Extended" parts on Economic assembly; which three lines were not charged was not checked.

**BOM:** 35 lines, all matched and ticked. J2 came up with quantity 0 on the first upload and was ticked.

**Placement: five rows of `cpl.csv` were wrong and are corrected.** Seen in JLCPCB's preview and checked by comparing the pads of JLCPCB's library footprints with the board's pads:

| Part | Was | Now |
| --- | --- | --- |
| U1 | 270° | 0° |
| U5 | 180° | 0° |
| U6 | 0° | 90° |
| J4 | 180° | 0° |
| J2 | Y -53.35 | Y -54.49 (JLCPCB's model has its reference point 1.14 mm from KiCad's) |

After the correction, the pads of U1 to U7, Q1, Q2, D1 to D5, D26, D55, J2 and J4 land on the board's pads. U1, U5, U6, J2 and J4 were also looked at in the new preview. F1, F2, L1, SW1 and TH1 were checked by eye only, in the 3D preview: each sits on its pads, the right way round (none is polarized). No arrow buttons were pressed.

# Earlier quote, 2026-12-16: Standard assembly, $183.56

Its `cpl.csv` had the five wrong rows above, and its two capacitor part numbers were the Extended ones.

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
