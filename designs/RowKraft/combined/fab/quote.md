# JLCPCB quotes, RowKraft board

## 2026-12-12 13:05, bare PCB, 10 boards

Website (cart.jlcpcb.com/quote), signed in ("My Account" shown). Gerbers: `gerbers.zip` as of 2026-12-12 13:00 (kicad-cli). JLCPCB read it as "2 layer board of 109x55mm".

**Options:** FR-4, 2 layers, 55 x 109 mm, PCB Qty 10, Industrial/Consumer electronics, 1 design, single PCB, 1.6 mm, **White** mask (silkscreen Black, set by the page), FR4 TG135, **LeadFree HASL**, 1 oz outer copper, tented vias, via plating not specified, min via 0.3 mm, outline ±0.2 mm, Confirm production file No, Mark on PCB "Remove Mark" (the page's selection, no charge shown), flying probe fully test, no gold fingers, castellations, edge plating, blind slots, UL mark or humidity card. No assembly, no stencil.

**Charge Details:**

| Line | Price |
| --- | --- |
| Engineering fee | $4.00 |
| Via Covering | $0.00 |
| Surface Finish (LeadFree HASL) | $1.40 |
| Board | $5.80 |
| PCB Build Time: 3 days | $0.00 |
| **Calculated price (web)** | **$11.20** |

- Build time: 3 days (the only option offered; "24 hours, PCBA only" also listed at $0.00).
- Desktop price (JLCONE): "From $9.20".
- Shipping estimate shown by the page: $24.82, UPS Express Saver (DDP), 2-4 business days, 0.33 kg. Not selected; import duty may be extra (see AGENTS.md).
- Coupons offered: "Save $20.00" and "Save $15.00" (not applied; these need a minimum order).
- The page notes "Additional charges may apply for special cases".
- Nothing saved to the cart.

## Assembly quote: not done

The assembly quote stopped at this point. Too many parts lack a JLCPCB part to quote assembly without substituting parts:

| Part | Status |
| --- | --- |
| BT1 (LiPo pouch cell on wire pads) | No JLCPCB part; a wire-lead cell is hand-soldered, not assembled |
| D1-D6 (green straw-hat, Cree C5SMF) | No JLCPCB part # in bom.csv (alternate TOGIALED C331033 is a substitute, 108 not 110 deg) |
| D13 (yellow) | No JLCPCB part # (alternate Everlight C124645 is 30 deg, not the original) |
| R1 (27R), R2 (15R) | No JLCPCB part #; R2 needs 0.4 W, which LCSC has no 0204 part for |
| J1 (USB-B, C3197714) | Not in JLCPCB's assembly database (local copy, 2026-12-12) |
| SW1 (Omron V-154-1C25, C5123508) | Not in JLCPCB's assembly database |
| C1 C2 (C1580384) | In database, Extended, only 86 in stock |
| D7-D12 (C6350249) | In database, Extended, 228 in stock |
| R3 (C1364631), R4 (C1364910) | In database, Extended, 100 and 90 in stock |
| U1 (C424093, MCP73831) | In database, Extended, 10525 in stock |

Also: D1-D6 are THT parts on the back side, so a full assembly would be through-hole on both sides. Only U1 is SMD.

kicad-cli's position export (`pcb export pos --use-drill-file-origin`) gives the same frame as the gerbers: absolute KiCad coordinates, board at x 100-155, y -50 to -159. The board has no drill/place origin set. The gerbers use the same frame, so a CPL built this way would line up.
