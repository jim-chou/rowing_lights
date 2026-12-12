# RowKraft: alternative red and green LEDs

Written by Fable 5.2 (claude-fable-5-2), 2026-12-12. Effort level not known to the model.

Sources, all read on 2026-12-12: findchips.com price and stock pages (about 120 part-number searches, read in the built-in browser); JLCPCB's local parts database (copy dated 2026-12-08); Cree LED datasheets CLD-CT1240 rev 5 (C5SMF, LCSC's copy) and CLD-CT1442 rev 5 (C4SMA, Mouser's copy); Broadcom datasheets for HLMP-HG64 and HLMP-HG74/HM74 (LCSC's copies); Kingbright USA product pages. Nothing was downloaded, ordered, added to a cart or signed in to. No KiCad, BOM or CSV file was changed. This file is the only write.

Limits of the search: findchips does not list Digi-Key. Digi-Key, Mouser and TME block automated reading of their own pages, so I did not go round that. Mouser, Newark, TME, Arrow, Avnet, TTI and RS figures are as findchips shows them. Findchips searches by part number, so makers whose part numbers I could not guess may be missed (see "Not verified").

## Short answer

- **Best red: keep the Cree C5SMF-RJE-CU14QBB2** (C6138614). No red found is brighter over a wide beam at its price, and it is the only wide red in stock at both JLCPCB (1,454) and Mouser (5,155, $0.188). R2 stays 33 ohm.
- **Best green (Mouser): Cree C5SMF-GJE-CW34Q7T2**, $0.276, 1,722 in stock, with **R1 = 47 ohm**. It is the same LED as the US BOM's green, but in a tight bin: 3.59 to 5.86 cd and 520 to 530 nm. The present order code, C5SMF-GJF-CV0Y0791, allows 2.13 to 8.2 cd (almost 4 to 1) and 520 to 535 nm. With that bin the red/green match can land anywhere from about 30 % to 190 %.
- **Best matched pair: C5SMF-GJE-CW34Q7T2 green with C5SMF-RJE-CU14QBB2 red, R1 = 47, R2 = 33.** Same body, same oval beam (about 100 x 45 deg), both without stand-off, both in tight bins. About 5.2 cd a side at 3.7 V. About $27.84 for 60 + 60 at Mouser, against $25.20 now.
- **Cheapest acceptable pair (Mouser): Cree C4SMA-GGY-CV14Q7D2 green and C4SMA-RGY-CT24QBB2 red, R1 = 68, R2 = 36.** 4 mm oval bodies on the same 2.54 mm leads, the same beam (about 100 x 45 deg, read from the plot), $0.118 and $0.124, over 6,000 of each. About $14.52 for 60 + 60. Two drawbacks: the green's colour bin is wide (520 to 540 nm), and the body has a lead stopper that seats the lens top about 10 mm above the board.
- **JLCPCB:** nothing new. The database still has only the TOGIALED C331033 as a wide green in usable stock. The JLCPCB pair stays as it is (C331033 with R1 = 27, C6138614 with R2 = 33).
- **One thing to fix in the US BOM whatever is chosen:** the green there is a **-GJF** part (with stand-off) and the red is **-RJE** (no stand-off). The two faces will sit at different heights. Use -GJE with -RJE, or -GJF with -RJF.

## Candidates

Beam is the full angle to half intensity. Ovals give wide x narrow; the wide axis lies along the two leads. Prices are the break nearest 60 pieces that findchips shows (usually the 10 or 50 break). "JLC" is the local database, not live.

### Red

| Part | Colour (dominant) | Package, beam | Intensity | Vf, max current | Price, stock (findchips) | LCSC / JLC | Datasheet read? |
|---|---|---|---|---|---|---|---|
| Cree C5SMF-RJE-CU14QBB2 (now) | 619-624 nm | 5 mm oval, about 100 x 45 deg, no stand-off | 1.52-2.56 cd at 20 mA | 2.1 typ, 2.6 max; 50 mA | Mouser 5,155, $0.188 | C6138614, 1,454, $0.19 | Yes |
| Cree C5SMF-RJE-CT34QBB2 | 619-624 nm | same | 1.31-2.13 cd at 20 mA | same | Mouser 3,310, $0.18 | none | Yes |
| Cree C5SMF-RJE-CT0W0BB2 (also -RJF-CT0W0BB1/BB2 with stand-off) | 619-624 nm | same | 1.10-4.18 cd at 20 mA (wide bin) | same | Mouser 9,945, $0.168; -RJF-...BB1 Mouser 11,405, $0.155; -RJF-...BB2 Newark 2,500, $0.144, TME 2,023 | none | Yes |
| Cree C4SMA-RGY-CT24QBB2 | 619-624 nm | 4 mm oval (3.9 x 3.0 mm), about 100 x 45 deg (plot), lead stopper | 1.205-1.976 cd at 15 mA (about 1.6-2.6 cd at 20 mA) | 2.0 typ at 15 mA, 2.6 max; 50 mA | Mouser 6,328, $0.124 | none | Yes |
| Broadcom HLMP-HG64-VY0DD | 626 nm | 5 mm oval, 100 x 40 deg, tinted diffused, no stand-off | 1.15-2.40 cd at 20 mA | about 2.1 typ (JLC's figure); 50 mA | Mouser 11,282, $0.755 | C5650291, 50, $1.81 | Yes, except Vf |
| Kingbright WP9294SEC/J3 | 625 nm | 4.8 mm round, 130 deg, clear | 0.4 min, 0.7 typ cd at 20 mA | 2.2 typ, 2.8 max; 30 mA | Mouser 18,428, $0.625 | C6350249, 228, $0.72 | Yes (earlier report) |
| Kingbright WP5603SIDL/SD/J3 | 625 nm | 5 mm oval, 80 x 40 deg, colour diffused | 0.8 min, 1.4 typ cd at 20 mA | 2.8 max; 30 mA (third-party listing) | Mouser 539, $0.511 | none | Maker's product page only |
| OptoSupply OSR7CA56A1A | red, wavelength not read | 4.8 mm round straw-hat, 100 deg | 1.12-1.56 cd | 1.8-2.6 V | TME 1,152, $0.32 | none | No (TME's description) |
| OptoSupply OSHR56A1A-IJ | red | 4.8 mm round straw-hat, 100 deg | 0.35-0.75 cd | 1.8-2.6 V | TME 8,655, $0.50 | none | No |
| Everlight 5484BN/R7DC-AHJB/P/MS | red, about 631 nm peak | 5 mm oval, 100 x 40 deg | 1.22-2.04 cd | about 2.2 V | TME 502, $0.425 | none | No |

### Green

| Part | Colour (dominant) | Package, beam | Intensity | Vf, max current | Price, stock (findchips) | LCSC / JLC | Datasheet read? |
|---|---|---|---|---|---|---|---|
| TOGIALED TJ-L5FCMXHTCGSFLC2G-A5 (JLCPCB BOM now) | 515-530 nm | 4.8 mm round straw-hat, 110 deg, clear | 2.0-3.0 cd at 20 mA | 2.7-3.6 V; 20 mA | not on findchips | C331033, 2,332, $0.055 | Yes (earlier report) |
| Cree C5SMF-GJF-CV0Y0791 (US BOM now) | 520-535 nm | 5 mm oval, about 100 x 45 deg, **with stand-off** | 2.13-8.20 cd at 20 mA (wide bin), 4.4 typ | 3.4 typ, 4.0 max; 35 mA | Mouser 11,016, $0.232 | none | Yes |
| Cree C5SMF-GJE-CV0Y0792 / -CV0Y0791 | 520-535 nm | same, no stand-off | same wide bin | same | Mouser 2,779 / 1,434, $0.232 | none | Yes |
| **Cree C5SMF-GJE-CW34Q7T2** | 520-530 nm | same, no stand-off | 3.59-5.86 cd at 20 mA | same | Mouser 1,722, $0.276 (-GJF-CW34Q7T2 with stand-off: 1,209) | C5567373 is the -GJF-...T1 version; 0 at JLCPCB in the earlier report | Yes |
| Cree C5SMF-GJF-CX14Q7T2 | 520-530 nm | same, with stand-off | 4.18-7.03 cd at 20 mA | same | Mouser 2,600, $0.316 (-GJE: 718, $0.30) | none | Yes |
| Cree C4SMA-GGY-CV14Q7D2 | 520-540 nm (one bin per reel), 527 typ | 4 mm oval, about 100 x 45 deg (plot), lead stopper | 2.13-3.59 cd at **10 mA** | 3.0 typ at 10 mA, 3.8 max; 35 mA | Mouser 6,544, $0.118 | none | Yes |
| Broadcom HLMP-HM74-34CDD | 530 nm typ | 5 mm oval, 100 x 40 deg, tinted diffused, no stand-off | 4.20-6.05 cd at 20 mA | about 3.2 typ (JLC's figure); 30 mA | Mouser 4,600, $1.19 | C6631164, 25, $1.70 | Yes, except Vf |
| Kingbright WP5603ZGDL/SD/G | 525 nm | 5 mm oval, 80 x 40 deg, colour diffused | 5.0 min, 7.0 typ cd at 20 mA | not read | Mouser 17,607, $0.687 | none | Maker's product page only |
| Kingbright WP9294ZGC/G | 520-525 nm | 4.8 mm round, 60-70 deg, clear | 3.1-4.5 cd | 3.2 V | Mouser 12,384, $0.66 | C6025987, 67, $0.95 | Earlier search |
| OptoSupply OSPG5AA1B | green | 5 mm "rocket" shape, 130 deg | 1.56-3.0 cd | not read | TME 980, $0.14 | none | No |
| OptoSupply OSPG53E1A-MN | green | 5 mm flat-top, 140 deg | 1.56-3.0 cd | 2.8-4 V | TME 3,990, $0.75 | none | No |
| Lucky Light LL-504PGC1E-G5-2B | green | 5 mm flat-top, 100 deg | 1.3-2.9 cd | 2.6-3.6 V | TME 447, $0.57 | none | No |

Findchips shows these Cree parts at Mouser almost alone among authorised distributors. The other names it lists for them are brokers at higher prices.

## Checked and dropped

| Part or family | Why dropped |
|---|---|
| Cree C566C (red, green) | 70 x 35 deg: too narrow |
| Cree C566D-RFE-CV0X0BB1 ($0.176, Mouser 12,609), C566D-GFE-CY0Z0792 ($0.252, 5.86-12 cd, Mouser 4,351) | Very bright, but a Digi-Key listing gives 70 x 30 deg. Datasheet not read |
| Cree C4SMB-RGY-CV14QBB1, C4SMB-GGY-CX44Q7D1 (Mouser 814 and 677, about $0.147) | Brighter 4 mm ovals, but beam not verified and stock is thin |
| Cree C503B, C503C, C512A, C513A, C535A | 15 to 55 deg round, or white only |
| Würth 151053RS03000 / GS03000, 151054RS03000 / GS03000 ($0.19-0.23) | 5 and 10 cd, so narrow round lenses (about 30 deg by the part number; not verified) |
| Lite-On LTL2R3, LTL2P3, LTL-4xxx | 22 to 50 deg, or old dim types. No Lite-On oval found by part-number search |
| Inolux INL-5AR30, INL-5AG30 | 30 deg |
| Vishay TLCR5100/5800, TLHR5xxx, TLHG5xxx, TLDR5800 | Narrow, or 565 nm yellow-green, or a few mcd |
| TT/Optek OVLFR3C7, OVLFG3C7, OVLGS0C8B9 | 30 deg or tapered narrow |
| Lumex SSL-LX5093 family | Dim or 565 nm. The SSL-LX5093UEGC is 502 nm blue-green, 1.5 cd (Newark 77, $1.13): see "Colour" |
| Kingbright WP7083 (60 deg), WP1503 (dim), WP483 (140 deg cylinder, a few mcd) | Narrow or dim |
| Bivar 5BC, QT Brightek QBL8, SunLED XLUG/XLM | Two-colour, RGB, or under 250 in stock |
| JLCPCB database, all 5 mm-class through-hole red and green of 80 deg or wider | Same result as the earlier report: only C331033, C331040, C6350249 and the two Broadcom ovals (50 and 25 in stock) |

## How the numbers were worked out

The same method as `led_match_fable.md`:

- Six LEDs in parallel and one resistor per bank. 0.1 ohm added for the protection board, switch and tracks (assumed).
- Red voltage: the datasheet's typical value at its test current, falling by 0.13 V for each factor of e in current (this reproduces the earlier report's 8.6 and 11.0 mA for the Cree red).
- Green voltage: the TOGIALED curve from the earlier report (3.1 V at 20 mA, 2.86 V at 7 mA, 2.7 V at 2 mA), shifted to pass through each part's datasheet typical value: +0.3 V for C5SMF (3.4 V at 20 mA), +0.06 V for C4SMA (3.0 V at 10 mA), +0.2 V assumed for the Kingbright, +0.1 V for the Broadcom.
- Light: red in proportion to current; green as current to the power 0.8.
- Bank intensity is six times one LED's on-axis figure: low / middle / high of the bin (middle is the mid-point, or the datasheet typical where one is given).

## Resistors for about 5 cd a side at 3.7 V

| Bank | Resistor | Current per LED at 3.7 V | Bank cd at 3.7 V, low / middle / high | Middle at 4.2 V | Middle at 3.4 V |
|---|---|---|---|---|---|
| Green TOGIALED C331033 (now) | R1 27 | 5.4 mA | 4.2 / 5.2 / 6.3 | 7.2 | 4.0 |
| Green C5SMF-GJx-CV0Y079x | R1 27 (now) | 3.8 mA | 3.4 / 7.0 / 13.0 | 10.7 | 4.7 |
| | R1 43 | 2.6 mA | 2.5 / 5.1 / 9.6 | 7.7 | 3.6 |
| **Green C5SMF-GJE-CW34Q7T2** | **R1 47** | 2.4 mA | 3.9 / 5.2 / 6.4 | 7.7 | 3.6 |
| Green C5SMF-GJF-CX14Q7T2 | R1 62 | 1.9 mA | 3.8 / 5.1 / 6.4 | 7.5 | 3.6 |
| **Green C4SMA-GGY-CV14Q7D2** | **R1 68** | 2.3 mA | 3.9 / 5.2 / 6.6 | 7.2 | 4.0 |
| Green HLMP-HM74-34CDD | R1 68 | 2.2 mA | 4.3 / 5.2 / 6.2 | 7.2 | 4.0 |
| Green WP5603ZGDL/SD/G | R1 100 | 1.4 mA | 3.6 / 5.0 / 6.5 | 7.1 | 3.8 |
| **Red C5SMF-RJE-CU14QBB2** (now) | **R2 33** | 8.6 mA | 3.9 / 5.3 / 6.6 | 6.7 | 4.4 |
| Red C5SMF-RJE-CT34QBB2 | R2 27 | 10.4 mA | 4.1 / 5.3 / 6.6 | 6.8 | 4.5 |
| Red C5SMF-RJx-CT0W0BBx | R2 36 | 7.9 mA | 2.6 / 5.2 / 10.0 | 6.7 | 4.4 |
| **Red C4SMA-RGY-CT24QBB2** | **R2 36** | 8.2 mA | 4.0 / 5.2 / 6.5 | 6.6 | 4.4 |
| Red HLMP-HG64-VY0DD | R2 30 | 9.4 mA | 3.2 / 5.0 / 6.8 | 6.4 | 4.2 |
| Red WP5603SIDL/SD/J3 | R2 22 | 11.8 mA | 2.8 / 5.0 / 7.1 | 6.4 | 4.1 |
| Red OSR7CA56A1A | R2 22 | 12.5 mA | 4.2 / 5.0 / 5.9 | 6.5 | 4.2 |
| Red WP9294SEC/J3 | R2 12 | 20.6 mA | 2.5 / 4.3 / 6.2 | 5.7 (27 mA, limit 30) | 3.5 |

R2 dissipates at most 0.32 W in this table (the Kingbright round red on a full cell) and 0.14 to 0.19 W for the Cree reds, so the 0.6 W part is enough. R1 dissipates under 0.06 W.

Resistor parts in the JLCPCB database (2026-12-08, not live): 47 ohm C119150 (CCO MF1/8W, 9,944), 68 ohm C119154 (7,272), 43 ohm C119149 (8,318), all the same series as today's R1. 36 ohm in the 0207 size: C1375321 (YAGEO MFR50SFTE52-36R, 0.5 W, 2,946). 27 ohm 0207: C1375259 (247).

## Recommendations

| | Green, R1 | Red, R2 | Red / green at 3.7 V, 4.2 V, 3.4 V (middle) | 60 + 60 LEDs | Notes |
|---|---|---|---|---|---|
| **Best matched pair** | C5SMF-GJE-CW34Q7T2, 47 ohm | C5SMF-RJE-CU14QBB2, 33 ohm | 102 %, 87 %, 122 % | $27.84 (Mouser) | Same body and beam, tight bins, no stand-off on either |
| **Cheapest acceptable pair** | C4SMA-GGY-CV14Q7D2, 68 ohm | C4SMA-RGY-CT24QBB2, 36 ohm | 100 %, 92 %, 110 % | $14.52 (Mouser) | 4 mm ovals with stoppers; green colour bin 520-540 nm |
| US BOM now | C5SMF-GJF-CV0Y0791, 27 ohm | C5SMF-RJE-CU14QBB2, 33 ohm | 76 % (30 % to 190 % across the bins) | $25.20 (Mouser) | Stand-off on green only. If kept, R1 = 43 ohm centres the match |
| JLCPCB BOM now (no change) | TOGIALED C331033, 27 ohm | C5SMF-RJE-CU14QBB2, 33 ohm | 102 %, 93 %, 110 % | about $12 (JLCPCB) | Round green, oval red |
| Round beam both sides | TOGIALED C331033, 27 ohm (JLCPCB only) | Kingbright WP9294SEC/J3, 12 ohm | about 83 %, 79 % | red $37.50 | The only way to a round wide red at a big distributor. No round wide green found at Mouser or Newark |
| Broadcom pair | HLMP-HM74-34CDD, 68 ohm | HLMP-HG64-VY0DD, 30 ohm | 96 % | $116.70 (Mouser) | Diffused lenses, good bins, four times the price. No gain over the Cree pair here |

Best red: **C5SMF-RJE-CU14QBB2**, no change. The C4SMA red is as bright and $0.06 cheaper, but only worth it together with the C4SMA green.

Best green: **C5SMF-GJE-CW34Q7T2** for the Mouser build. For JLCPCB the TOGIALED C331033 stays: no other wide green is stocked there.

Battery: the Cree greens need only about 2 to 2.5 mA each for 5 cd, against 5.4 mA for the TOGIALED. Both banks together draw about 66 mA at 3.7 V with the best matched pair and about 63 mA with the C4SMA pair, against about 84 mA for the JLCPCB pair.

## Risks and things to check

- **Green voltage.** The C5SMF datasheet gives 3.4 V typical at 20 mA, which is high for this kind of LED. If the real figure is 0.3 V lower, the green bank is about 30 % brighter than the tables say. Build one board and trim R1 (39 to 56 ohm for the C5SMF tight bin) before fixing the value.
- **Low green current.** At 2 to 2.5 mA each, six greens on one resistor share the current less evenly, and green LEDs turn a few nm yellower at low current. The earlier report raised the same points for 1 to 2 mA.
- **Cell voltage.** Every green fades faster than the red as the cell runs down. With Cree greens the red is about 10 to 20 % ahead at 3.4 V and behind by about the same on a full cell.
- **C4SMA height and colour.** The stopper seats the lens top about 10 mm above the board (from the drawing). Check that against the tube. The 520-540 nm colour range could give a yellower green than today's; one reel is one bin, so 60 pieces will match each other.
- **Oval beams.** About 45 deg up and down, as for the present Cree red. The earlier advice stands: check one LED in the tube before ordering 60. With an oval pair both colours at least fall off the same way, which the JLCPCB mix (round green, oval red) does not.
- **Lens tint.** Cree's photos show tinted lenses (red, green). The Broadcom and Kingbright ovals are tinted and diffused. Only the TOGIALED and the Kingbright WP9294 are water clear.
- **Bins.** Cree ships one intensity sub-bin range per reel within the order code. The low / high columns show where a reel can land.

## Colour

- Red: all candidates are 619 to 626 nm dominant, inside the wanted 615 to 630 nm.
- Green: the Cree tight bins are 520 to 530 nm; the wide bins reach 535 nm (C5SMF) or 540 nm (C4SMA). The Broadcom is 530 nm typical, the Kingbright 525 nm. The earlier report's point still holds: these are on the yellow side of the navigation-light green area. The only bluer through-hole part seen was Lumex SSL-LX5093UEGC (502 nm, 1.5 cd, Newark 77 at $1.13, RS 1,481 at a 10,000-piece price). Its beam was not read and the stock is thin, so it is not a candidate yet.

## Not verified

- **No datasheet read:** OptoSupply OSR7CA56A1A, OSHR56A1A, OSPG5AA1B, OSPG53E1A; Everlight 5484BN; Lucky Light LL-504; Würth 151053/151054; Cree C566D and C4SMB; Lumex SSL-LX5093UEGC. Their figures are distributors' descriptions.
- **Maker's product page only, not the datasheet:** Kingbright WP5603ZGDL/SD/G and WP5603SIDL/SD/J3 (intensity and beam). Their forward voltages are my assumptions (3.3 V and 2.2 V at 20 mA).
- **Broadcom forward voltages:** not captured from the datasheets; JLCPCB's listed values were used (2.1 V and 3.2 V).
- **Beams of the Cree ovals:** the datasheets give no number. I read about 100 x 45 deg from the far-field plots for both C5SMF (earlier report) and C4SMA. Distributors quote 100 x 40.
- **Digi-Key stock and prices:** not read (not on findchips; its site blocked automated reading).
- **Makers with no usable result:** Lite-On ovals, Dialight, OSRAM, Nichia, SunLED, Stanley, ROHM. The part-number searches I tried found nothing wide in 5 mm; a parametric search at a distributor could still turn something up.
- **Live JLCPCB stock:** not read today. JLCPCB figures are the database copy of 2026-12-08; the C6138614 and C331033 figures in the earlier report were live on 2026-12-12.
- As before: the 0.1 ohm, the tube's effect, and the original light's intensity.
