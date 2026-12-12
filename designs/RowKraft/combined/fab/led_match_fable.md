# RowKraft: matching the red and green LEDs

Written by Fable 5.2 (claude-fable-5-2), 2026-12-12. Effort level not known to the model.

Sources: JLCPCB's local parts database (copy dated 2026-12-08), JLCPCB part pages and LCSC datasheets read in the browser on 2026-12-12. Nothing was downloaded, ordered or saved to a cart. No KiCad or BOM file was changed.

## Short answer

- **A (better red):** no red at the TOGIALED's price is brighter over a wide beam. The best step up is the **Cree C5SMF-RJE-CU14QBB2 (C6138614)** with **R2 changed from 15 to 33 ohm**. It matches the green (about 95 %), costs about $6 more per 10 boards than now, about $32 less than the Kingbright, and halves the red bank's current. Its beam is oval, about 100 x 45 degrees, not round.
- **B (cheaper pair):** JLCPCB stocks no other wide-beam red and green pair for this footprint that is as bright. The only matched pair at today's price is the present one with new resistors: **R1 120 ohm, R2 20 ohm**. Red is then about 70 % of green, but both banks are dim (about 1.3 to 2.5 cd).
- **Two problems found with the present design**, whatever is chosen:
  1. Both TOGIALED datasheets give an **absolute maximum of 20 mA**. The red runs at about 19 mA at 3.7 V and about **24 mA on a full cell** with R2 = 15 ohm.
  2. The TOGIALED figures in the BOM (3 cd and 400 mcd) are the datasheets' **maximum** values, not typical. The tables give minimum and maximum only: green 2.0 to 3.0 cd, red 200 to 400 mcd.

## What the datasheets say

| Part | LCSC | Body, beam | Intensity at 20 mA | Vf at 20 mA | Colour | Max current | JLCPCB stock, price (2026-12-12) |
|---|---|---|---|---|---|---|---|
| TOGIALED TJ-L5FCMXHTCGSFLC2G-A5 (green, now) | C331033 | 4.8 mm straw-hat, clear, 110 deg | 2.0 min, 3.0 max cd | 2.7 to 3.6 V | 515 to 530 nm | 20 mA | 2,245; $0.0548 (1+), $0.0446 (100+) |
| TOGIALED TJ-L5FCMXHTFCSFLC2R-A5 (red, now) | C331040 | 4.8 mm straw-hat, clear, 110 deg | 200 min, 400 max mcd | 1.7 to 2.5 V | 620 to 630 nm | 20 mA | 1,279; $0.0495 (1+) |
| Kingbright WP9294SEC/J3 (earlier red) | C6350249 | 4.8 mm, clear, 130 deg | 400 min, 700 typ mcd (CIE 127 figures; 700 and 1000 on the older scale) | 2.2 typ, 2.8 max | 625 nm dominant | 30 mA | 228; $0.686 (30+) |
| Cree C5SMF-RJE-CU14QBB2 (red) | C6138614 | 5 mm oval, about 100 x 45 deg (read from the beam plot) | 1.52 to 2.56 cd (this order code's bins) | 2.1 typ, 2.6 max | 619 to 624 nm | 50 mA (10 to 30 mA advised) | 1,454; $0.1909 (1+), $0.1521 (50+) |

The TOGIALED datasheets' curves are generic drawings, so the current-to-light curves below are my own assumptions.

## Other candidates checked and dropped

| Part | LCSC | Why dropped |
|---|---|---|
| Gui guang light 48A2RUC, 4.8 mm red, $0.033, 19,920 in stock | C55827182 | JLCPCB's page gives 45 deg and 100 to 200 mcd. Dimmer and narrower. No datasheet in the database. No green in the same family |
| XINGLIGHT XL-257SURD-L, 2 x 5 x 7 mm rectangular red, $0.036 | C5440569 | The database says 800 mcd; the datasheet says 50 min, 200 typ, 300 max. Red lens, not round. Max 20 mA |
| TOGIALED rectangular pair: C330769 red (200 mcd) and C20613315 green (1.2 cd), 110 deg, $0.043 and $0.054 | | Half as bright as the present pair, not round |
| TOGIALED TJ-L5FPTGCRMFCSFLC2R-A5, 5 mm cylinder red, 300 mcd, 110 deg, frosted red lens | C331030 | No brighter than the present red |
| NationStar NFD4412URC, 4.1 x 3.1 mm oval red, 350 mcd, 100 deg, $0.037 | C20618162 | No brighter; smaller body |
| TOGIALED 30 deg reds, 5 cd (C331032 and others, $0.034 to $0.038) | | Narrow beam. Probably the same chip in a different lens, so no more light in total |
| Kingbright WP9294ZGC/G green, 70 deg | C6025987 | 67 in stock, $0.95, narrow |
| Cree C5SMF-GJE/GJF green (the oval red's partner) | C5567370, C5567373 | 0 in stock at JLCPCB, pre-order only, about $0.37 |
| Two-colour red/green parts (TOGIALED, MEIHUA, TONYU) | | Three leads, wrong footprint |

The database has 340 parts listed as 5 mm through-hole LEDs. Only the two TOGIALED straw-hats and the Kingbright are clear, round, and 100 degrees or wider in red or green.

## How the numbers were worked out

- Each bank: six LEDs in parallel, one resistor. Cell voltage less 0.1 ohm for the protection board, switch and tracks (assumed).
- Voltage across an LED at 20 mA (assumed typical): TOGIALED red 2.0 V, Kingbright 2.2 V, Cree red 2.1 V, TOGIALED green 3.1 V. It falls at lower current (green: about 2.86 V at 7 mA, 2.7 V at 2 mA).
- Light against current: red in proportion to current. Green falls more slowly than the current (power 0.8), because green LEDs are more efficient at low current.
- Bank intensity is six times one LED's on-axis intensity. Three figures are given: low, middle and high of the datasheet range.
- Per 10 boards JLCPCB's quote took 61 LEDs of each colour (`quote.md`).

## Today's design, recalculated

| Bank | Cell | Current per LED | Bank intensity, low / middle / high (cd) |
|---|---|---|---|
| Green C331033, R1 27 | 3.7 V | 5.4 mA | 4.2 / 5.3 / 6.3 |
| | 4.2 V | 8.1 mA | 5.8 / 7.3 / 8.7 |
| Red C331040, R2 15 | 3.7 V | 18.9 mA | 1.1 / 1.7 / 2.3 |
| | 4.2 V | **23.9 mA (over the 20 mA limit)** | 1.4 / 2.2 / 2.9 |
| Red Kingbright, R2 15 | 3.7 V | 16.9 mA | 2.0 / 3.5 / 5.1 |
| | 4.2 V | 21.9 mA | 2.6 / 4.6 / 6.6 |

Red against green, middle figures: TOGIALED about **32 %** at 3.7 V and 30 % at 4.2 V. Kingbright about 67 % and 63 %. The earlier estimates (40 % and 70 %) were close; they used the maximum figures and 7 mA for the green.

## A. Recommended red: Cree C5SMF-RJE-CU14QBB2 (C6138614), R2 = 33 ohm

| R2 | Cell | Current per LED | Red bank, low / middle / high (cd) | Red / green (middle) | R2 heat |
|---|---|---|---|---|---|
| 33 ohm | 3.7 V | 8.6 mA | 3.9 / 5.2 / 6.6 | 99 % | 0.09 W |
| | 4.2 V | 11.0 mA | 5.0 / 6.7 / 8.4 | 92 % | 0.14 W |
| 27 ohm | 3.7 V | 10.3 mA | 4.7 / 6.3 / 8.0 | 120 % | 0.10 W |
| 39 ohm | 3.7 V | 7.3 mA | 3.3 / 4.5 / 5.6 | 85 % | 0.08 W |
| 15 ohm (no change) | 3.7 V | 17.8 mA | 8.1 / 10.9 / 13.7 | 207 % | 0.17 W |

- R1 stays 27 ohm.
- **R2 part:** YAGEO MF0207FTE52-33R, C1375039, 0.6 W, the same series and footprint as today's R2. 4,613 in stock in the database, $0.02. Not checked live.
- **Cost per 10 boards (61 LEDs):** about $9.28, against $3.02 for the TOGIALED red and $41.17 for the Kingbright. So about **$6 more than now, $32 less than the Kingbright**.
- **Battery:** the red bank draws about 52 mA at 3.7 V instead of about 113 mA. Both banks together fall from about 146 mA to about 84 mA, so the 1000 mAh cell lasts roughly 1.7 times as long.
- **Fit:** 5 mm oval body, 2.54 mm leads, no stand-off on the -RJE version. The long side of the oval lies along the two leads. On this board the leads lie across the board (the placement file has the LEDs at 0 and 180 degrees), so the wide beam is horizontal when the board stands in the tube.

Risks:
- The beam is oval: as wide as the straw-hat sideways (about 100 deg), but only about 45 deg up and down. Seen from above or below the red will look dimmer than the green. The two faces will also look different with the light off.
- I read the two beam widths from a small plot, and the datasheet does not say in words which way the wide beam lies. The oval drawing implies it lies along the leads. Check one LED before ordering 60.
- JLCPCB lists the lens as red. The datasheet does not say whether it is tinted or clear.
- The bin range is 1.52 to 2.56 cd, and the green's is 2.0 to 3.0 cd. The match can be off by about 30 % either way. R2 between 27 and 39 ohm trims it.
- 1,454 in stock; only this one order code is stocked.

Second choice for A: keep the Kingbright (about 65 % of green with no resistor change, $41 per 10 boards, 228 in stock).

## B. Matched pair at today's price: keep both TOGIALED parts, R1 = 120 ohm, R2 = 20 ohm

No cheaper or brighter wide-beam pair was found. The only way to match at this price is to dim the green and to bring the red under its 20 mA limit.

| Choice | Cell | Green per LED | Green bank (middle, cd) | Red per LED | Red bank (middle, cd) | Red / green |
|---|---|---|---|---|---|---|
| R1 120, R2 20 | 3.7 V | 1.4 mA | 1.8 | 14.5 mA | 1.3 | 72 % |
| | 4.2 V | 2.1 mA | 2.5 | 18.4 mA | 1.7 | 67 % |
| R1 150, R2 20 | 3.7 V | 1.2 mA | 1.6 | 14.5 mA | 1.3 | 85 % |
| | 4.2 V | 1.7 mA | 2.1 | 18.4 mA | 1.7 | 80 % |
| R1 82, R2 20 | 3.7 V | 2.0 mA | 2.4 | 14.5 mA | 1.3 | 55 % |

- **R1 part:** UNI-ROYAL MF0S4FF1200A50, C27776461, 120 ohm, 0.25 W, the same series as R3 and R4. 4,346 in stock in the database.
- **R2 part:** YAGEO MFR50SFTE52-20R, C173147, 20 ohm, 0.5 W, 0207 size like today's R2. 3,132 in stock in the database. R2 runs at 0.24 W on a full cell.
- Cost: the same as now, within a few cents.
- Battery: about 95 mA at 3.7 V in place of about 146 mA.

Risks:
- Both banks are dim: the low-end figures are about 0.9 cd for red and 1.5 cd for green at 3.7 V, before the tube. The original light's level is not known, so I cannot say this is enough.
- At 1 to 2 mA the six greens share the current less evenly, so some may look dimmer than others.
- The green changes more with cell voltage than the red does. At 3.4 V the green falls to about 1.4 cd and the red to about 1.1 cd.

Even if nothing else changes, **R2 should go to 20 ohm** (or 18 ohm at least) to keep the TOGIALED red within its 20 mA rating on a full cell. That lowers the red to about 25 % of the green with R1 left at 27 ohm.

## Ranking

1. **Cree red C6138614 with R2 = 33 ohm, green unchanged.** Matched at about 5 cd a side, longer battery life, red within its rating. About $6 more per 10 boards. Oval beam.
2. **Present pair with R1 = 120 ohm and R2 = 20 ohm.** Same cost, about 70 % match, but dim (about 1.3 and 1.8 cd).
3. **Kingbright red, no resistor change.** About 65 % match at about 3.5 cd, $38 more per 10 boards than now, few in stock.
4. **No change.** About 30 % match, and the red is over its rated current on a full cell.

## Colour

- Red: all three reds are 619 to 630 nm dominant, inside the wanted 615 to 635 nm.
- Green: the TOGIALED green is 515 to 530 nm, inside the wanted 505 to 530 nm. But the green area in the navigation-light rules (COLREG Annex I) sits toward blue-green, about 500 to 510 nm for a pure colour. By my rough check a 515 to 530 nm LED is on the yellow side of that area and probably outside it. This applies to the present green and to every wide-beam green JLCPCB stocks. I did not measure anything, and the tube's tint moves the colour too. JLCPCB's database has no through-hole blue-green (about 505 nm) LED.
- Green LEDs turn slightly yellower as current falls, by a few nm. Option B makes this a little worse.

## Not verified

- TOGIALED typical intensity, voltage against current, and light against current: the datasheets give ranges and generic curves only. The voltages used are my assumptions.
- The 0.1 ohm for the cell's protection board, switch and tracks.
- How much light the tube passes, and whether it passes red and green equally.
- Which way the Cree's wide beam lies, in words, and whether its lens is tinted.
- Live stock of the three resistors named. LED stock and prices were read on JLCPCB's pages on 2026-12-12.
- The original RowKraft light's intensity, so there is no target in candela.
- The chromaticity check is a rough calculation from wavelength, not a measurement.
