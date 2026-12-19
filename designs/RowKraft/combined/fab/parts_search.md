# JLCPCB parts search, RowKraft board

2026-12-12 13:00-13:25. Candidates were found in the local copy of JLCPCB's database (`%APPDATA%/konnect/jlcpcb.db`, dated 2026-12-08). Stock, price, library type and assembly type for the picks were then read live on `jlcpcb.com/partdetail/<LCSC>` in the built-in browser on 2026-12-12. Prices are JLCPCB's unit prices at the quantity of 1, in USD. Rows marked "(db)" were not opened live.

Nothing here changes `bom.csv` or the schematic. These are proposals.

**Library type.** Every through-hole part in these categories is **Extended**. The database has no Basic or Preferred through-hole LED, axial resistor, leaded electrolytic, USB connector or switch. So there is no Basic option for any part on this board except U1's category, and U1 is already Extended. JLCPCB lists the THT parts with assembly type "Wave Soldering". The snap switches are listed as "SMT Assembly", which looks like a data error.

**Quantity.** 10 boards need 60 green LEDs, 60 red LEDs, 20 capacitors and 10 of every other part, plus JLCPCB's attrition extras for THT parts (a few per line). "Enough" below means at least about 1.5 times that.

## Summary

| Ref | Pick (LCSC) | MPN | Stock 2026-12-12 | Unit price | Enough for 10? | Footprint change? |
| --- | --- | --- | --- | --- | --- | --- |
| D1-D6 | **C331033** | TOGIALED TJ-L5FCMXHTCGSFLC2G-A5 | 2,245 | $0.05 | Yes | No |
| D7-D12 | **C6138614** (chosen 2026-12-12; was C331040, before that C6350249) | Cree C5SMF-RJE-CU14QBB2 | 1,454 | $0.15 | Yes | No |
| D13 | **C88602** | Everlight 333-2UYD/S530-A3-L | 20,758 | $0.04 | Yes | No |
| R1 (47R) | **C385516** (2026-12-18, AG-218; was C119150, CCO MF1/8W-47Ω±1% T, 125 mW, since 2026-12-12, RX-7; before that C119144, 27R) | UniOhm RN1/2WS, 47 ohm 1 %, 500 mW | 2,642 (2026-12-18) | $0.02 | Yes | No: longer body (6.5 mm) on the same 7.62 mm holes |
| R2 (33R) | **C1375039** (2026-12-12; was C5768266, 15R) | YAGEO MF0207FTE52-33R (600 mW, 0207) | 4,613 | $0.02 | Yes | Yes: to DIN0207 P7.62 (same pad positions) |
| R3 (3.3k) | **C18724297** (in bom.csv since 2026-12-12; was C1364631) | UNI-ROYAL MF0S4FF3301A50 | 3,748 | $0.01 | Yes | No |
| R4 (2.0k) | **C18724310** (in bom.csv since 2026-12-12; was C1364910) | UNI-ROYAL MF0S4FF2001A50 | 4,497 | $0.01 | Yes | No |
| C1 C2 | **C88807** (in bom.csv since 2026-12-12; was C1580384) | Rubycon 25TWL10MEFC5X11 | 14,221 | $0.05 | Yes | No |
| J1 | **none: Digi-Key, hand-soldered** (C3197714 has 0 stock; fallback C86462) | Mill-Max 897-43-004-90-000000 | 0 at JLCPCB | Digi-Key price | n/a | No (TE fallback: pattern matches) |
| SW1 | **none: hand-fitted, from a distributor** (C5123508 has 0 stock) | Omron V-154-1C25 | 0 at JLCPCB | about $2.20-2.80 (distributors) | n/a | No |
| U1 | keep C424093 | Microchip MCP73831T-2ACI/OT | 10,525 (db) | $0.77 (db) | Yes | No |
| BT1 | **none**: JLCPCB has no cells | YDL Battery YDL603450 (ydlbattery.com) | - | - | - | Hand-solder |

Stock changed between the database copy (2026-12-08) and today: **R3's C1364631 went from 100 to 0** (pre-order only, minimum 22), and C1580384 went from 86 to 76.

## D1-D6, green, battery face

Original: clear wide-angle straw-hat, about 5 mm. bom.csv had Cree C5SMF-GJF-CV0Y0791 (oval, 110 x 40 deg), which JLCPCB does not have; since 2026-12-12 15:30 it has the tight-bin C5SMF-GJE-CW34Q7T2 with R1 = 47 ohm, also not at JLCPCB. Footprint `LED_THT:LED_D5.0mm_Clear`, 2.54 mm pitch.

**Pick: C331033, TOGIALED TJ-L5FCMXHTCGSFLC2G-A5.** Extended. 2,245 in stock, $0.05 (2026-12-12). 5 mm straw-hat ("FCM" body; TOGIALED's RGB parts with the same prefix are described as "5mm straw hat lamp head"), water clear, InGaN emerald green 515-530 nm (518 nm typical), 110 deg, 3 cd at 20 mA, Vf 2.7-3.6 V, 108 mW, -20 to +80 C.

- It is the like-for-like part: a round clear straw-hat with a wide beam, as on the original. The Cree oval is a substitute for a part the US distributors don't carry.
- Wavelength is in the same band as the Cree (527 nm) and Kingbright's green (520-525 nm).
- The greens run at about 7 mA each through one shared 27 ohm resistor. Six LEDs in parallel share current according to their Vf, and the 2.7-3.6 V spread is wide. A single reel batch usually spreads much less, but the brightness of the six may differ. The original had the same arrangement.
- No straw-hat green in the same family as D7-D12 (Kingbright WP9294) is stocked well enough.

Alternatives:

1. **C6025987, Kingbright WP9294ZGC/G.** Same 4.8 mm body as D7-D12, water clear, 520-525 nm, 3.1-4.5 cd, but **70 deg** (narrow for a side light). 67 in stock (db), $0.95. Too few for 60 plus attrition.
2. **C331048 or other TOGIALED 30-45 deg greens** (C440417, C330743): 5 mm round lens, well stocked, but 30 deg. Not suitable for an all-round light.

## D7-D12, red, USB face

**Changed 2026-12-12 (user): C6138614, Cree C5SMF-RJE-CU14QBB2, with R2 = 33 ohm (C1375039).** 5 mm oval, about 100 x 45 deg, 1.52-2.56 cd at 20 mA, 50 mA maximum; about 9-11 mA each here. Matches the green within about 10 %, costs about $6 more per 10 boards than the TOGIALED, and keeps the red within its rating (the TOGIALED's 20 mA maximum was exceeded on a full cell with 15 ohm). The comparison and its assumptions are in `led_match_fable.md`. The text below is the earlier choice.

**Chosen 2026-12-12 (user): C331040, TOGIALED TJ-L5FCMXHTFCSFLC2R-A5.** Extended. 1,279 in stock, $0.05. 5 mm straw-hat, water clear, 620-630 nm, 110 deg, 400 mcd at 20 mA, Vf 1.8-2.6 V. Same body family and beam as the green pick, so both faces look alike. Same footprint (`LED_D5.0mm_Clear`, 2.54 mm pitch) and the same schematic value, so no KiCad change.

What it gives up against the Kingbright WP9294SEC/J3 (C6350249, now the Alternate; 228 in stock, $0.71, 4.8 mm, 625 nm, 130 deg, 700 mcd):

- About $42 cheaper per 10 boards (60 LEDs plus attrition).
- About half as bright on axis. From the typical datasheet figures, at about 23 mA each the six reds give about 2.8 cd against about 4.8 cd with the Kingbright, while the six greens (C331033, 3 cd at 20 mA, at about 7 mA each) give about 6.6 cd. So the red bank is about 40 % of the green, against about 70 % with the Kingbright. Bins can differ by 2x either way.
- The wider Vf range shares the 15 ohm resistor less evenly between the six.
- To bring the green down to match, R1 could go from 27 to about 47-56 ohm (also a little more runtime). Not done; it would need checking against the runtime model.

## D13, yellow charge LED

Original: Kingbright WP7113SYD, 5 mm yellow **diffused** (not in JLCPCB's database). Footprint `LED_THT:LED_D5.0mm`. It runs at about 0.85 mA (3.3 k from USB 5 V into the MCP73831 STAT pin), so a diffused AlGaInP part bright enough at low current is what matters.

**Pick: C88602, Everlight 333-2UYD/S530-A3-L.** Extended. 20,758 in stock, $0.04 (2026-12-12). 5 mm round, frosted (diffused) yellow lens, 589 nm (591 nm), 35 deg, 160-320 mcd at 20 mA, Vf 2.0-2.4 V, -40 to +85 C.

- Diffused yellow 5 mm, the same kind of part as the WP7113SYD. Well stocked.
- It is the same LED as the Alternate already in bom.csv (C124645, 333-2UYD/S530-A3: 9,930 in stock, $0.06), with about twice the stock.

Alternatives:

1. **C124645, Everlight 333-2UYD/S530-A3.** As above.
2. **C417348, MEIHUA MHL5013UYDYT.** Frosted yellow, 590 nm, 40 deg, 9,519 in stock (db), $0.06.

The README gives no viewing angle for the original. If a wide glow matters more than a bright spot, C7470706 (TONYU DY-333YD-SN-A3(EL), frosted yellow, 100 deg, 631 in stock, db) is the wide option.

## R1, 27 ohm, green ballast

**Changed 2026-12-18 (AG-218): C385516, UniOhm RN1/2WS 47 ohm 1 %, 500 mW** (Extended, 2,642 in stock, $0.016), in place of C119150, because that part is rated 125 mW and a shorted green LED puts 0.37 W in R1. Same value, so the currents and brightness below hold. Not requoted (`quote.md`).

**Changed 2026-12-12 (user, RX-7): C119150, CCO MF1/8W-47Ω±1% T**, the 47 ohm part in the same series (Extended, 9,944 in stock, $0.011), to match the schematic's 47R for the Cree C5SMF-GJE green. With the TOGIALED green (C331033) the JLCPCB build still fits, the bank runs at about 3.3 mA per LED at 3.7 V and gives about 3.6 cd (2.8-4.3 over the bin; 4.9 on a full cell, 2.7 at 3.4 V), against about 5.2 cd with 27 ohm and the red's 5.3 cd: the green is about a third dimmer than the red. Same method as `led_alternatives_fable.md`. The 27 ohm pick below is kept as the record.

Footprint `R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`. Dissipation: about 42 mA (6 x 7 mA), so 27 x 0.042² = about 0.05 W.

**Pick: C119144, CCO MF1/8W-27Ω±1% T.** Extended. 9,607 in stock, $0.01 (2026-12-12). Metal film, 1 %, 100 ppm/C, 125 mW, D1.8 x L3.2 mm (0204 size). 125 mW is 2.5 times the dissipation. It is already the Alternate in bom.csv.

Alternatives:

1. **C3442811, YAGEO CFR-12JT-52-27R.** Carbon film, 5 %, 167 mW, D1.9 x L3.4 mm. 9,500 in stock, $0.01. (JLCPCB lists its assembly type as "SMT Assembly", which is wrong for an axial part; check that it is accepted.)
2. **C2848521, VO CR1/8W-27Ω±5%-ST52.** Carbon film, 5 %, 125 mW, D2.3 x L3.7 mm. 1,572 in stock (db), $0.003. (The UNI-ROYAL MF0S4 series used for R3 and R4 has no 27R in the database.)

## R2, 15 ohm, red ballast

Dissipation (README, "R2"): about **0.28 W** on a full cell (137 mA in the red bank: 15 x 0.137² = 0.28 W).

**No 0204-size part at JLCPCB is rated for this.** The 0204-size 15R parts top out at 250 mW (TyoHM RD1/4WS15RJT/B, C5200381, carbon film 5 %), which is below the dissipation. Vishay MBA0204 (0.4 W in a 0204 body) has no 15R at JLCPCB.

**Pick: C5768266, YAGEO MF0207FTE52-15R.** Extended. 3,467 in stock, $0.02 (2026-12-12). Metal film, 1 %, 50 ppm/C, **600 mW**, D2.4 x L6.3 mm (0207 size). It runs at 47 % of its rating.

**Does an 0207 body fit on the 7.62 mm pitch?** Yes, on this board:

- KiCad has the standard footprint `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal`: the same 7.62 mm pad spacing, so **the pad positions and the tracks stay where they are**. Its pads are 1.6 mm with 0.8 mm holes, against 1.4 mm and 0.7 mm now. The body sits 0.66 mm from each pad centre, so the leads are bent close to the body.
- Courtyard check, from a copy of the board (pcbnew, 2026-12-12): R2 sits at x 142.59, vertical, pads at y 76.55 and 84.17 (KiCad absolute). The 0207 courtyard (±1.5 mm across the body) runs x 141.09-144.09. The nearest part on the same face, D10, has its courtyard from x 144.35, so 0.26 mm clear. SW1's courtyard ends at y 72.41 and C1's starts at y 87.5, both outside R2's span. Nothing overlaps.
- Changing R2's footprint is a board change (`board_apply.py` or Konnect), followed by DRC, gerbers and the pictures. Without the change, the 0207 part would still go into the 0.7 mm holes (check the lead diameter in Yageo's datasheet; about 0.55 mm is usual for this size), but the silkscreen and courtyard would show the smaller body.

Alternatives:

1. **C1373930, YAGEO MFR50SFTE52-15R.** Metal film, 1 %, 500 mW, D2.4 x L6.3 mm (0207 size). 1,002 in stock, $0.02.
2. **C5200381, TyoHM RD1/4WS15RJT/B.** The only 0204-size choice: carbon film, 5 %, 250 mW, D1.7 x L3.5 mm. 4,300 in stock (db), $0.01. It would run at **112 % of its rating** on a full cell (about 100 % at 3.7 V). Not recommended. The original board may have used a part like this; it was not identified.

## R3, 3.3 k, charge LED resistor (changed 2026-12-12)

**C1364631 (Vishay MBA02040C3301FC100) is now 0 in stock** (pre-order, minimum 22, 2026-12-12). It had 100 on 2026-12-08. Dissipation is about 2.4 mW.

**Pick, now in bom.csv (2026-12-12): C18724297, UNI-ROYAL MF0S4FF3301A50.** Extended. 3,748 in stock, $0.01 (2026-12-12). Metal film, 1 %, 50 ppm/C, 250 mW, D1.9 x L3.3 mm (0204 size). Same footprint, far more than enough rating.

Alternatives:

1. **C3406496, YAGEO MFR-12FTF52-3K3.** Metal film, 1 %, 167 mW, D1.9 x L3.4 mm. 4,652 in stock (db), $0.01.
2. **C119190, CCO MF1/8W-3.3KΩ±1% T.** 125 mW, D1.8 x L3.2 mm. 226 in stock (db).

## R4, 2.0 k, MCP73831 PROG (changed 2026-12-12)

**C1364910 (Vishay MBA02040C2001FC100)**: 90 in stock, $0.36 (2026-12-12). Enough for 10 boards. It sets the 500 mA charge current, so 1 % matters; it carries almost no power.

**Now in bom.csv (2026-12-12): C18724310, UNI-ROYAL MF0S4FF2001A50.** C1364910 has no JLCPCB footprint model, which added a day to the assembly quote, and cost $3.48 for 10 against about $0.15. Extended. 4,497 in stock, $0.01 (2026-12-12). Metal film, 1 %, 50 ppm/C, 250 mW, D1.9 x L3.3 mm (0204 size). Same tolerance and tempco as the Vishay part, same footprint. It also makes R3 and R4 the same series.

Other alternative: **C1369497, YAGEO MFR-12FTF52-2K** (1 %, 167 mW, D1.9 x L3.4 mm, 1,255 in stock, db).

## C1 C2, 10 uF 25 V electrolytic (changed 2026-12-12)

**C1580384 (Panasonic ECA-1EM100)**: 76 in stock, $0.17 (2026-12-12). Enough for 20 capacitors, but it has 2.0 mm leads on a 2.5 mm footprint (`CP_Radial_D5.0mm_P2.50mm`), as bom.csv notes.

**Now in bom.csv (2026-12-12): C88807, Rubycon 25TWL10MEFC5X11.** Extended. 14,221 in stock, $0.05 (2026-12-12). 10 uF 20 %, 25 V, D5 x L11 mm, 2.0 mm lead spacing, 85 C 2000 h: the same size and rating as the Panasonic, from a Japanese maker.

- Every stocked 5 mm 10 uF 25 V part at JLCPCB has 2.0 mm leads, so the 2.5 mm footprint means bending the leads out by 0.25 mm each side, as with the Panasonic. JLCPCB inserts THT parts by hand. No footprint change is needed.

Alternatives:

1. **C19576, CX GR106M025D11RR0VH4FP0.** 10 uF 25 V, D5 x L11, 2.0 mm, **105 C** 2000 h. 13,697 in stock, $0.02. Better temperature rating than the original.
2. **C19712075, Samwha RD1E106M05011BB15P.** 105 C, D5 x L11. 3,303 in stock (db), $0.05.

## J1, USB-B socket

**C3197714 (Mill-Max 897-43-004-90-000000) is on JLCPCB:** Extended, assembly type Wave Soldering, **0 in stock**. Pre-order is offered: minimum 7, estimated $1.33 each, plus a $9.34 line on the page (pre-order fee, 2026-12-12). Pre-order means JLCPCB buys it in for your parts library before the assembly order. Lead time is not shown.

It is the only stainless-shell socket found (README), so for corrosion it is worth the pre-order or buying it elsewhere (Digi-Key ED90064-ND) and fitting it by hand.

Stocked fallback: **C86462, TE Connectivity 292304-1.** Extended, Wave Soldering. 6,953 in stock, $0.58 (2026-12-12). Full-size USB-B, right angle, through hole, 4 contacts, 1 A 30 V, -55 to +85 C. Its shell is not stainless. **Wrong (corrected 2026-12-16): TE's customer drawing 292304 (rev D4, 2017) gives the shell as stainless steel, tin-plated, and the contacts as gold over palladium-nickel over nickel, for -1, -2 and -3; updatedSimple's bowstern_smt uses it as J1 since UX-22.** **Drawing checked against `USB_B_OST_USB-B1HSxx_Horizontal` (2026-12-12): the hole pattern is the same.** TE's recommended layout has contact holes 0.92 mm on a 2.5 x 2.0 mm grid, shell-peg holes 2.3 mm, 12.04 mm apart, 4.77 mm from the pin-1 line and 4.71 mm from the pin-1 row (2.71 mm from the second row). The KiCad footprint has the same numbers (drills 0.92 and 2.33 mm). Not checked: where its mouth sits against the board's top edge (TE's body is 15.71 mm long; the Mill-Max is about 16.5). Place its 3D model and render before using it.

Other alternatives (same kind of part, check the drawing likewise):

Stock read live on jlcpcb.com/partdetail, 2026-12-12 afternoon (the page's "In Stock" figure):

| LCSC | MPN | Stock | Price (1+) | Note |
| --- | --- | --- | --- | --- |
| C86462 | TE 292304-1 | 6,953 | $0.58 | pattern checked, matches; recommended stocked pick |
| C305923 | TE 292304-2 | 644 | $1.08 | same part, gold-flash contacts (thicker plating) |
| C114097 | Molex 67068-8000 | 12,434 | $1.01 | standard pattern per its description; drawing not checked |
| C588407 | Molex 67068-9001 | 2,361 | $1.19 | as above |
| C254704 | Amphenol 61729-1011BLF | 3,918 | $1.01 | drawing not checked |
| C2972786 | Amphenol 61729-1010BLF | 1,972 | $1.24 | drawing not checked |
| C598579 | Amphenol 61729-0010BLF | 0 | $0.97 | pre-order |
| C5141737 | Foxconn UC11123-11KB-4F | 2,135 | $0.41 | drawing not checked |
| C397338 | XKB U241-041N-1BR85-1 | 11,181 | $0.29 | drawing not checked |
| C720549 | XUNPU USB-B10-BRW | 84,765 | $0.14 | generic; drawing not checked |

None of these lists a stainless shell; the Mill-Max part is still the only one (but see the correction above: TE 292304-1 has one too). The TE part is the safe stocked choice because its pattern is the one the footprint copies.

## SW1, V-size snap switch

**C5123508 (Omron V-154-1C25) is on JLCPCB:** Extended, **0 in stock**. Pre-order: minimum 4, estimated $2.33 each (2026-12-12). JLCPCB gives its operating height as 18.7 mm. JLCPCB lists it as "SMT Assembly", which is wrong.

In practice SW1 is a **hand-fitted part** whatever the source: on the original it is bolted down with its .187 in tabs joined to round pads by short soldered wires (RR-4), and the USB socket's pins under it must first be cut flush. JLCPCB would not do that. Buy it elsewhere (Mouser lists it under Aratas, 89 in stock per the README) or pre-order it into the JLCPCB parts library, and fit it by hand.

Stocked Omron V-size switches with the same body, .187 tabs and the same 22.2 x 10.3 mm mounting, but a different lever (the lid presses the lever, so check the operating position before choosing one):

| LCSC | MPN | Lever | Operating height | Stock | Price |
| --- | --- | --- | --- | --- | --- |
| C397118 | V-152-1C25 | Hinge lever (straight) | 15.2 mm | 425 | $1.48 |
| C231409 | V-155-1C25 | Hinge roller lever | about 20.7 mm (JLCPCB gives 20.7 for its V-155-1A5 sibling) | 136 | $1.64 |
| C397115 | V-156-1C25 | Short hinge roller lever | 20.7 mm | 130 | $1.49 |

Stock re-read live on 2026-12-12 afternoon: unchanged. The V-154 (C5123508) is still 0, and so is the V-153 (C397117).

**No stocked V-size switch at JLCPCB has a simulated-roller lever** (searched the local database by Omron V-/D3V-/D2VW-, Honeywell V7/V15, DLL KW7, XKB DV-16, Legion RT-M1, and by the 27.8 mm body length). The other V-size switches it has in stock are worse fits:

| LCSC | MPN | Lever | Stock | Price | Why not |
| --- | --- | --- | --- | --- | --- |
| C2885406 | XKB DV-16-263GN-1 | Hinge roller | 96 | $0.98 | Clone; drawing gives 27.8 mm body and 22.2 mm holes, operating position about 21 mm, so higher than the V-154 like the V-156. Contact rating for low current not given |
| C52939548 | DLL KW7-2-G07 | Roller | 25 | $2.19 | Clone, low stock, no datasheet on JLCPCB |
| C18221870 | Legion RT-M1-1C3B16A050 | not stated | 97 | $0.80 | Clone, lever not described |
| C2896776 | Omron VX-56-1A3 | Short hinge roller | 100 | $3.69 | 20.7 mm, PCB pins rather than .187 tabs |

The 15 A silver-contact Omron V-xx-1C25 parts are fine at SW1's current (Omron gives their minimum load as 160 mA at 5 V DC; SW1 carries more when it is on).

So for SW1 the choice is between: the exact V-154 (pre-order at JLCPCB, minimum 4, or Mouser); the V-152 (in stock, same kind of lever, operates 3.5 mm lower, so the lid must press 3.5 mm further); or the V-155/V-156 (in stock, roller, operates 2 mm higher, so it switches 2 mm earlier as the lid closes). Since SW1 is fitted by hand anyway, buying the V-154 where it is in stock costs nothing extra in assembly.

## U1 (already chosen)

C424093, MCP73831T-2ACI/OT: 10,525 in stock (db, 2026-12-08), $0.77. No change. It is the only SMD part.

## BT1, LiPo pouch cell: JLCPCB cannot supply or fit it

JLCPCB's database has no lithium cells at all (no 603450, 523450 or any 950-1000 mAh pouch cell). JLCPCB does not ship lithium cells on boards, and a wire-lead pouch cell is not an assembled part anyway.

What to do: buy the cell separately (bom.csv: YDL Battery YDL603450) and solder its leads to the RED/BLACK pads by hand after delivery, then fit the wire strap, as on the original. Leave BT1 out of the JLCPCB BOM, or mark it "do not place".

## What JLCPCB would and would not do

- **Can assemble from stock:** D1-D13, R1-R4, C1, C2 and U1 with the picks above.
- **Bought elsewhere and fitted by hand (decided 2026-12-12):** J1 (Mill-Max, Digi-Key), SW1 (Omron V-154, distributor) and BT1.
- **Hand work after delivery:** solder J1 and cut its pins flush under SW1 (RR-4), then bolt SW1 and wire its tabs, then fit BT1.
- D1-D6 are THT on the back face and the rest on the front, so THT assembly is needed on both sides. JLCPCB's THT is hand-soldered and priced per joint, so this costs more than an SMT board.

## Open decisions

1. **R2:** change its footprint to `R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` and fit the 600 mW Yageo part (recommended), or keep the 0204 footprint with a 250 mW part that runs at its limit.
2. **J1:** decided 2026-12-12: the stainless Mill-Max 897-43-004-90-000000 for the best corrosion resistance (1,500 cycles; nothing with a verified higher rating was found), bought at Digi-Key (ED90064-ND) and soldered by hand. A JLCPCB pre-order would hold the board order for about 2-4 weeks (JLCPCB buys at once only when the supplier's lead time is 18 days or less, and the parts must reach its warehouse first). Its JLCPCB part number is removed from bom.csv so a BOM upload leaves it out. Stocked fallback if ever needed: TE 292304-1 (C86462), hole pattern checked.
3. **SW1:** decided 2026-12-12: the exact lever, Omron V-154-1C25, bought from a distributor (TTI, Mouser under Aratas, or others; about $2.20-2.80 each by aggregator prices, not checked at checkout) and fitted by hand. JLCPCB cannot fit it and does not ship loose parts, so its stocked V-152/V-155/V-156 bring no saving. Its JLCPCB part number is removed from bom.csv so a BOM upload leaves it out. Fallback if none is in stock: V-156-1C25 (Mouser 653-V1561C25, 588 in stock, $3.22 at 10; switches 2 mm higher).
4. **D7-D12:** decided 2026-12-12: Cree C6138614 with R2 = 33 ohm (was TOGIALED C331040 with 15 ohm). Open: check one LED's oval beam in the tube.
5. **R3:** changed to C18724297 on 2026-12-12. **R4:** changed to C18724310 and **C1/C2** to C88807 on 2026-12-12.
