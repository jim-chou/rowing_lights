# JLCPCB quotes, RowKraft board

## 2026-12-12 15:00, assembly, 10 boards, Cree red LEDs and R2 33 ohm

Same draft order and options as below (Standard, both sides, 10 boards, white mask, LeadFree HASL, edge rails by JLCPCB). Files: the current `jlcpcb/bom.csv` (D7-D12 Cree C5SMF-RJE-CU14QBB2 C6138614, R2 YAGEO MF0207FTE52-33R C1375039) and `jlcpcb/cpl.csv` with the corrected rotations. The gerbers are unchanged: only part values changed, and they are not on the copper or silkscreen. All 9 BOM lines matched and confirmed. In the placement preview the Cree's "-" mark is on the inner (cathode) pad, like the other LEDs, and its oval body lies across the board.

| Line | Price | Change since 14:20 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (9 items) | $21.33 | +$6.11 |
| Feeders loading | $1.55 | |
| SMT assembly | $0.09 | |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $6.80 | -$0.03 |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| **Total** | **$123.21** | **+$6.08** |

Component lines that changed: D7-D12 C6138614 $9.13 (60; was $3.02 for 61 TOGIALED), R2 C1375039 $0.21 (11; was $0.20). The rest as at 14:20. Build time: PCB 24 hours, assembly 4-5 days. Weight 1.35 kg. Nothing saved to the cart.

**Landed, same assumptions as below** (shipping about $38, duty 37.5 %, Texas tax 8.25 % on goods and shipping): duty $46.20, tax $13.30, **total $220.71, $22.07 a board** ($260.71, $26.07 a board, with the model's $40 brokerage). With the hand-fitted J1 and SW1 from Mouser ($70.36 for 10): **$29.11 a board**, or $33.11 with brokerage. The battery is not included.

## 2026-12-12 14:20, assembly, 10 boards, after the R4 and C1/C2 changes

Same draft order and options as the 14:00 quote below (Standard, both sides, 10 boards, white mask, LeadFree HASL, edge rails by JLCPCB). Files: `jlcpcb/bom.csv` and `jlcpcb/cpl.csv` as committed in b792964 (R4 C18724310, C1/C2 C88807, red LEDs TOGIALED C331040). All 9 BOM lines matched and confirmed.

| Line | Price | Change since 14:00 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (9 items) | $15.22 | -$5.43 |
| Feeders loading | $1.55 | |
| SMT assembly | $0.09 | |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $6.83 | +$0.20 |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| **Total** | **$117.13** | **-$5.23** |

Component lines: C1/C2 C88807 $1.28 (24), D1-D6 $3.34 (61), D7-D12 $3.02 (61), D13 $0.47 (11), R1 $0.16 (15), R2 $0.20 (11), R3 $0.14 (12), R4 C18724310 $0.13 (12), U1 $6.49 (10). Build time: PCB 24 hours, assembly **4-5 days** (was 5-6: the day for drawing R4's footprint is gone). Weight 1.31 kg. Nothing saved to the cart.

**Placement check and `cpl.csv` fix (2026-12-12, after this quote).** JLCPCB's preview marks pin 1 with "+". For both LED parts (C331040, C331033), JLCPCB's footprint makes pin 1 the anode (EasyEDA symbol: pin 1 on the triangle). On the board, pad 1 is the square cathode on GND. Before the fix, the preview's "+" sat on the cathode of every top-side LED. The bottom-side greens were right. U1's pin-1 dot was a quarter turn off the board's pin-1 mark.
- Rows changed: D7–D9 180 → 0, D10–D12 0 → 180, D13 0 → 180, U1 180 → 90.
- The bottom LEDs (D1–D6), C1/C2 ("+" on the square pad) and the resistors are unchanged.
- After re-uploading, the preview shows "+" on the outer anode pads of D7, D8, D10, D11, D1, D2, D4 and D5, and on D13's anode. U1's dot sits at pin 1, next to the board's triangle.
- D3, D6, D9 and D12 were off screen. They are the same parts as their neighbours, with the same rotation.
- The price does not depend on rotations; the draft keeps the corrected files.
- Later the same day the reds became Cree C6138614 and R2 33 ohm (C1375039), requoted at 15:00 (above: $123.21). The Cree's EasyEDA footprint also has pin 1 = anode on the square pad, so the corrected rotations stand.

The Kingbright-red variant was not requoted; from the 14:00 figures it would be about $158 (components +$38.15, manual assembly +$2.94).

**Landed, same assumptions as below** (shipping about $38, duty 37.5 %, Texas tax 8.25 %): duty $43.92, tax $12.80, **total $211.85, $21.19 a board** ($251.85 with the model's $40 brokerage). Hand-fitted J1 and SW1 from Mouser add about $7.04 a board, as before.

## 2026-12-12 14:00, assembly, 10 boards, two LED options

Website, signed in. Files in `jlcpcb/`: `gerbers.zip` (copy of `../gerbers.zip`), `bom.csv` (9 lines, 20 parts), `cpl.csv` (pad centres from the board, KiCad absolute frame like the gerbers). The Kingbright variant's BOM differed only in the D7-D12 line and was not kept.

**Not in the JLCPCB BOM:** J1 (Mill-Max, Digi-Key, hand-soldered), SW1 (Omron V-154-1C25, distributor, hand-fitted) and BT1 (cell). Parts not yet chosen in `bom.csv` were taken from `parts_search.md`: D1-D6 C331033, D13 C88602, R1 C119144.

**Options:** as the bare quote below (white mask, LeadFree HASL, 1.6 mm, 1 oz), plus PCB Assembly: **Standard**, **Both Sides**, PCBA Qty 10, edge rails added by JLCPCB (board becomes 71 x 109 mm), everything else default. All 9 BOM lines matched and confirmed. The placement preview put every part on its pads; THT rotations were not checked closely. C1364910 (R4) has no JLCPCB footprint model, which adds one day; R4 was changed to C18724310 after this quote (2026-12-12), which avoids that and should save about $3; C1/C2 were changed to the Rubycon C88807 the same day (about $2.30 less). `jlcpcb/bom.csv` has both, so it differs from the file quoted.

| Line | Current design (TOGIALED red C331040) | Brighter red (Kingbright C6350249) |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | $13.00 |
| Setup fee | $51.50 | $51.50 |
| Stencil | $8.27 | $8.27 |
| Components (9 items) | $20.65 | $58.80 |
| Feeders loading | $1.55 | $1.55 |
| SMT assembly | $0.09 | $0.09 |
| Hand-soldering labor | $3.61 | $3.61 |
| Manual assembly | $6.63 | $9.57 |
| PCB assembly fixture | $16.54 | $16.54 |
| Packaging | $0.52 | $0.52 |
| **Total** | **$122.36** | **$163.45** |

Component lines (current design): C1/C2 $3.36 (20), D1-D6 $3.34 (61), D7-D12 $3.02 (61), D13 $0.47 (11), R1 $0.16 (15), R2 $0.20 (11), R3 $0.14 (12), R4 $3.48 (10), U1 $6.49 (10). Kingbright D7-D12: $41.17 (60). Build time: PCB 24 hours, assembly 5-6 days. Weight 1.31 kg. Nothing saved to the cart.

## Landed cost, 10 boards (estimate, 2026-12-12)

Assumptions, from `report/cost_model.py` unless stated: duty **37.5 %** of the JLCPCB price (the project's figure for HTS 8531.90.30.00, CM-6, unverified; also used for the bare boards, HTS 8534.00, which may differ); Texas sales tax 8.25 % on goods and shipping. Shipping: UPS Express Saver (DDP) as estimated by the quote page; for 1.31 kg it was read off the page's estimate at nearby weights ($35.82 at 1.17 kg, $40.29 at 1.69 kg), so **about $38**. The cost model also adds $40 brokerage; with JLCPCB collecting duty at checkout (DDP) there may be none, so totals are given both ways.

| | Bare PCB | Assembled, current | Assembled, Kingbright red |
| --- | --- | --- | --- |
| JLCPCB price | $11.20 | $122.36 | $163.45 |
| Shipping | $24.82 | about $38 | about $38 |
| Duty (37.5 %) | $4.20 | $45.88 | $61.29 |
| Sales tax (8.25 %) | $2.97 | $13.23 | $16.62 |
| **Landed, no brokerage** | **$43.19** | **$219.47** | **$279.36** |
| Per board | $4.32 | $21.95 | $27.94 |
| Landed, with $40 brokerage | $83.19 | $259.47 | $319.36 |
| Per board | $8.32 | $25.95 | $31.94 |

Hand-fitted parts bought in the US (no duty), for either assembled option: J1 Mill-Max 897-43-004-90-000000 and SW1 Omron V-154-1C25, 10 each at Mouser's prices read through findchips on 2026-12-12 ($2.11 and $4.39 each; Mouser shipping is free over $50): $65.00, $70.36 with tax, **$7.04 a board**. The cell (BT1) is not priced here.

The bare boards need every part bought and soldered by hand, so their landed cost is not comparable with the assembled boards' on its own.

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

## Assembly quote: not done (13:05; done at 14:00, above)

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
