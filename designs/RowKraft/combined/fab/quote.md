# JLCPCB quotes, RowKraft board

**Gerbers since 2026-12-21 (silkscreen cleanup):** made again from commit b6abaec, with the printing tidied on both faces. Only the two silkscreen layers changed; copper, mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The quote of 2026-12-24 is the first with them; the ones below it are of older files.

**Rotations checked (2026-12-19):** `fab_check.py` now compares JLCPCB's library pads with the board's; every IC, connector and polarized part in `cpl.csv` is turned and placed right. C1 and C2 (C88807) are turned as on updatedSimple's `bow`, where JLCPCB's preview showed their "+" on the board's. No change to the files.

## 2026-12-24, JLCONE, 10 boards, `jlcpcb` build with the present files

JLCPCB's desktop app, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "rowkraft_usbb_gerbers_Y4", assembly number SMT026122464583-14… (gone from the cart later that day, cause unknown). Same options as below (Standard, both sides, 10 boards, white mask, LeadFree HASL, edge rails by JLCPCB). Files: `jlcpcb/gerbers.zip` (stamped b6abaec), `bom.csv` and `cpl.csv`, uploaded from copies with the board's name in the file name, because a cart entry takes it from there. Every file uploaded was byte for byte the committed one. This is the first quote with R1 as C385516 (0.5 W, AG-218) and with the gerbers of 2026-12-21, so it closes RX-26.

All 9 BOM lines matched and ticked. Placement preview looked at on both sides: nothing moved, nothing odd. R2 (C1375039) shows no body there.

| Line | Price | Change since 2026-12-12 15:00 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (9 items) | $21.28 | -$0.05 |
| Feeders loading | $1.55 | |
| SMT assembly | $0.09 | |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $6.80 | |
| PCB assembly fixture and packaging | $17.06 | |
| **Total** | **$123.16** | **-$0.05** |

The last line was not read on the page: it is what the total leaves over the other lines, and equals the $16.54 and $0.52 of 2026-12-12.

Component lines (quantity bought): C1/C2 C88807 $1.28 (24), green LEDs C331033 $3.33 (61), red LEDs C6138614 $9.10 (60), D13 C88602 $0.47 (11), **R1 C385516 $0.24 (15)**, R2 C1375039 $0.20 (11), R3 C18724297 $0.14 (12), R4 C18724310 $0.13 (12), U1 C424093 $6.40 (10). Build time: PCB 24 hours, assembly 4-5 days. Weight 1.35 kg.

**Not in the quote:** J1, SW1 and the battery with its connector, as before. **Landed:** as worked out below, to within a cent a board.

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

Component lines that changed: D7-D12 C6138614 $9.13 (60; was $3.02 for 61 TOGIALED), R2 C1375039 $0.21 (11; was $0.20). The rest as at 14:20.

**After this quote (2026-12-12, RX-7):** R1 in `jlcpcb/bom.csv` changed from C119144 (27 ohm) to C119150 (47 ohm), the same CCO series, size and $0.011 price, both Extended, so the total should not change. Not requoted. **Again on 2026-12-18 (AG-218):** R1 changed from C119150 (CCO, 125 mW) to C385516 (UniOhm RN1/2WS 47 ohm 1 %, 500 mW, D2.4 x L6.5 mm body, Extended, $0.016 against $0.011), because a shorted green LED puts 0.37 W in R1; the reasons are in `../../combined_usbc/fab/jlcpcb/quote.md`. So `jlcpcb/bom.csv` now has C385516, and only the quote of 2026-12-24 at the top of this file includes it: every R1 line below is C119144 or C119150. Build time: PCB 24 hours, assembly 4-5 days. Weight 1.35 kg. Nothing saved to the cart.

**Landed, same assumptions as below** (shipping about $38, duty 37.5 %, Texas tax 8.25 % on goods and shipping): duty $46.20, tax $13.30, **total $220.71, $22.07 a board** ($260.71, $26.07 a board, with the model's $40 brokerage). With the hand-fitted J1 and SW1 from Mouser ($70.36 for 10): **$29.11 a board**, or $33.11 with brokerage. The battery is not included. At JLCPCB's flat 35 % (the rate it collects when it ships duties paid, below): duty $43.12, **$217.63, $21.76 a board**, $28.80 a board with J1 and SW1.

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

Assumptions, from `report/cost_model.py` unless stated: duty **35 %** of the JLCPCB price, bare or assembled. That is what JLCPCB collects at checkout when it ships duties paid (DDP), which individual buyers must use: its US table, unchanged since 2026-03-17 (FAQ updated 2026-10-28), gives 35 % for PCB and SMT orders and 90 % for stencils, and JLCPCB neither refunds nor tops up the difference from the actual duty. The legal rates (reviewed below) would be 12.5 % for the bare boards and 37.5 % for the assembled ones; only a company buyer clearing its own customs (CPT) would pay those; Texas sales tax 8.25 % on goods and shipping. Shipping: UPS Express Saver (DDP) as estimated by the quote page; for 1.31 kg it was read off the page's estimate at nearby weights ($35.82 at 1.17 kg, $40.29 at 1.69 kg), so **about $38**; the 15:00 quote's 1.35 kg is in the same range. The cost model also adds $40 brokerage; with JLCPCB collecting duty at checkout (DDP) there may be none, so totals are given both ways.

| | Bare PCB | Assembled, Cree red (15:00 quote) | Assembled, Kingbright red (estimate) |
| --- | --- | --- | --- |
| JLCPCB price | $11.20 | $123.21 | $155.25 |
| Shipping | $24.82 | about $38 | about $38 |
| Duty (35 %, JLCPCB DDP) | $3.92 | $43.12 | $54.34 |
| Sales tax (8.25 %) | $2.97 | $13.30 | $15.94 |
| **Landed boards, no brokerage** | **$42.91** | **$217.63** | **$263.53** |
| Per board | $4.29 | $21.76 | $26.35 |
| Parts bought from Mouser, with tax | $119.23 (all parts) | $70.36 (J1, SW1) | $70.36 (J1, SW1) |
| **All-in, per board** | **$16.21** | **$28.80** | **$33.39** |
| All-in with $40 brokerage, per board | $20.21 | $32.80 | $37.39 |

The Kingbright column is the 15:00 quote with the Cree reds ($9.13) swapped for the Kingbright reds at their 14:00 price ($41.17 for 60), not a quote of its own. The cell (BT1) is in none of the columns.

Hand-fitted parts bought in the US (no duty), for either assembled option: J1 Mill-Max 897-43-004-90-000000 and SW1 Omron V-154-1C25, 10 each at Mouser's prices read through findchips on 2026-12-12 ($2.11 and $4.39 each; Mouser shipping is free over $50): $65.00, $70.36 with tax, **$7.04 a board**. The cell (BT1) is not priced here.

The bare boards need every part bought and soldered by hand, so their landed cost is not comparable with the assembled boards' on its own.

**Customs rate for the bare boards (reviewed 2026-12-12).** The bare board is HTS 8534.00.0040: printed circuit, rigid, glass-epoxy base, 2 copper layers. From China it pays:
- Column 1 general rate: free.
- Section 301 China List 3, 25 % (9903.88.03): **excluded**. USTR exclusion 57 covers "Printed circuit boards, each with a base wholly of plastics impregnated glass, not flexible, with 2 layers of copper (described in statistical reporting number 8534.00.0040)", claimed under 9903.88.69. USTR's notice of 10 November 2026 (Federal Register 2026-22925) extends all 178 remaining exclusions through 11:59 p.m. ET on **9 January 2027**, with no promise of a further extension. The exclusion text was read in USTR's earlier extension notice.
- Section 301 forced-labour action, 12.5 % on Chinese goods (9903.05.31), in force since 24 July 2026: **applies**, as far as found. Its exemption annexes were not read line by line, so it is not confirmed that 8534 is outside them.
- IEEPA duties (fentanyl and reciprocal): ended for entries from 24 February 2026, after the Supreme Court ruling of 20 February 2026. The Section 122 surcharge of 10 % expired on 23-24 July 2026.
- De minimis: still suspended for all countries, so even a small parcel pays duty.

So, cleared by the buyer, the bare boards would pay **12.5 %** until 9 January 2027 and **37.5 %** after that unless the exclusion is extended again; on this order that is $1.40 against $4.20. Merchandise processing fees on an informal entry (a few dollars) are not counted. The figures come from the Federal Register notice and USTR's PDF plus secondary tariff guides (airliftusa.com's tariff engine gives 37.5 % for multilayer 8534.00.0020 without the exclusion); a customs broker or the carrier decides the actual entry. Shipped duties paid by JLCPCB, as an individual's order must be, they pay JLCPCB's flat 35 % instead ($3.92), so the exclusion saves nothing there. 
**Customs rate for the assembled boards (reviewed 2026-12-12).** The project classes the assembled board as HTS 8531.90.30.00, "printed circuit assemblies" that are parts of electric visual signalling apparatus (heading 8531), as for a navigation light. From China it pays:
- Column 1 general rate: free (USITC HTS, current release).
- Section 301 China List 3, 25 % (9903.88.03): **applies**. 8531.90.30 is on List 3, and none of the 178 exclusions extended to 9 January 2027 names 8531.90 (searched in USTR's exclusion notice).
- Section 301 forced-labour action, 12.5 % (9903.05.31): **applies**, as far as found. The electronics exemption (US note 52(b), 9903.05.86) is reported to cover computers, phones, network gear and most semiconductors; no source lists 8531, but the list was not read line by line.
- IEEPA, Section 122 and de minimis: as for the bare boards, above.

So the legal rate is **37.5 %**; JLCPCB's flat 35 % (DDP) is $3.08 less on this order, and is what the table above uses. The rate depends on the classification, which the broker makes. Other headings that could be argued, all also on List 3:

| Heading | Basis | Rate from China | Duty on $123.21 | Landed a board, with J1 and SW1 |
| --- | --- | --- | --- | --- |
| JLCPCB DDP (used above) | JLCPCB's flat rate for SMT orders | **35 %** | $43.12 | $28.80 |
| 8531.90.30 (project's heading) | Part of a signalling light | 0 + 25 + 12.5 = **37.5 %** | $46.20 | $29.11 |
| 8513.90.40 | Part of a portable battery lamp | 3.5 + 25 + 12.5 = **41 %** | $50.52 | $29.54 |
| 9405.99.40 | Part of a lamp or lighting fitting | 6 + 25 + 12.5 = **43.5 %** | $53.60 | $29.85 |

The spread is under $1 a board. A finished light (8531.80.90, List 4A at 7.5 %) would pay less, 20 %, but these boards ship without the enclosure and cell, so they are parts.

**Bare boards, parts from Mouser (2026-12-12, prices and stock read through findchips.com, except D1-D6 and R1, read on Mouser's own pages at 15:30 after the green change; no spares).** Quantity for 10 boards, at the price break that quantity reaches:

| Part (Mouser number) | Qty | Each | Cost | Mouser stock |
| --- | --- | --- | --- | --- |
| C1, C2 Rubycon 25TWL10MEFC5X11 (232-25TWL10MEFC5X11) | 20 | $0.118 | $2.36 | 2,504 |
| D1-D6 Cree C5SMF-GJE-CW34Q7T2 green (941-C5SMFGJECW34Q7T2) | 60 | $0.276 | $16.56 | 1,722 |
| D7-D12 Cree C5SMF-RJE-CU14QBB2 red (941-C5SMFRJECU14QBB2) | 60 | $0.188 | $11.28 | 5,155 |
| D13 Kingbright WP7113SYD (604-WP7113SYD) | 10 | $0.239 | $2.39 | 5,318 |
| R1 Vishay MBA02040C4709FCT00, 47 ohm (71-MBA02040C4709FCT0) | 10 | $0.147 | $1.47 | 1,101 |
| R2 YAGEO MF0207FTE52-33R (603-MF0207FTE52-33R) | 10 | $0.054 | $0.54 | 11,539 |
| R3 Vishay MBA02040C3301FCT00, 3.3 kohm (71-MBA02040C3301FCT0) | 10 | $0.147 | $1.47 | 27,755 |
| R4 Vishay MBA02040C2001FCT00, 2.0 kohm (71-MBA02040C2001FCT0) | 10 | $0.147 | $1.47 | 9,155 |
| U1 Microchip MCP73831T-2ACI/OT (579-MCP73831T-2ACIOT) | 10 | $0.76 | $7.60 | 97,935 |
| **Parts** | | | **$45.14** | |

- R3 and R4 are the Vishay equivalents of the UNI-ROYAL parts JLCPCB fits, which Mouser does not list.
- The green is the BOM's Cree C5SMF-GJE-CW34Q7T2 with R1 = 47 ohm (since 2026-12-12 15:30, Fable's tight-bin pick in `led_alternatives_fable.md`; it was the wide-bin C5SMF-GJF-CV0Y0791 at $0.232 with 27 ohm, $42.50 in parts, $116.37 with J1, SW1 and tax, $15.93 a board). JLCPCB fits the TOGIALED straw-hat (C331033) instead; its R1 is 47 ohm too since RX-7 (C119150, same price as the 27 ohm C119144 in the 15:00 quote, so the quote should not change).
- **Mouser order:** with J1 and SW1 ($65.00) the order is $110.14. Shipping is free over $50. Tax is $9.09, so the total is **$119.23**.
- **All-in, 10 bare boards:** $42.91 landed boards + $119.23 parts = **$162.14, $16.21 a board** ($20.21 with the $40 brokerage on the boards; $15.96 if cleared by the buyer at 12.5 %). The assembled boards come to $28.80 a board ($32.80).
- **What the difference buys:** the bare boards are about $13 a board cheaper. They need 13 LEDs, 4 resistors, 2 capacitors, J1 and SW1 fitted by hand on every board, plus the SOT-23-5 charger U1, which is the only surface-mount part.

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
