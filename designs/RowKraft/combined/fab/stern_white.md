# RowKraft board as a stern light: white LEDs (estimate, 2026-12-12)

The board stays as it is. Only D1-D12 and the two bank resistors R1 and R2 change. Nothing in KiCad or the BOM files was changed; this is a study.

**Decided 2026-12-12 (user, RX-10):** the stern light fits and lights **all twelve LEDs**: Cree C535A-WJN white in D1-D12, with R1 and R2 both 8.25 ohm (R1 Vishay MBA02040C8258FCT00, Mouser 594-MBA02040C8258FCT, 0204, 0.4 W; R2 YAGEO MF0207FTE52-8R25, 0207, 0.6 W). Each bank draws about 116 mA on a full cell, so each resistor dissipates about 0.11 W. From the table below: about 19 mA per LED on a full cell (24 mA for a low-Vf batch, under the Cree's 25 mA), and about **7.3 h** to 3.0 V on the 1000 mAh cell, under RowKraft's "at least 8 hours". With both faces lit, the second face shines forward, so the light works as an all-round white rather than a 135-degree stern light (see "Is it bright enough?"). The six-LED rows below are kept as the record. Hand-built prices are in `parts_sourcing.md`: $19.36 a stern light with the YDL cell, before the cell's freight (2026-12-21; $30.38 with the Jauch cell).

Sources: JLCPCB's local parts database (copy dated 2026-12-08), the TOGIALED datasheet read through LCSC's viewer, findchips.com for US stock and prices, and secondary listings for the Cree C535A-WJN (its Cree data sheet, CLD-CT877, was not opened). Nothing was downloaded or ordered.

## White LEDs that fit the footprint (5 mm, two leads, wide beam)

| Part | Where | Beam | Intensity at 20 mA | Vf at 20 mA | Max current | Colour | Price, stock |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **TOGIALED TJ-L5FCMYGTDLSFLC6TW-A5** (straw-hat, same family as the present green) | JLCPCB **C331025** | 110 deg | 1.5 min, 2.5 max cd (datasheet) | 2.8-3.6 V | 20 mA | 5000-8000 K | JLCPCB 6,999 at $0.082 (1+); LCSC $0.064 at 100+ |
| **Cree C535A-WJN** (5 mm round, e.g. C535A-WJN-CU0W0231) | Mouser, Digi-Key, Newark | 110 deg | CU0 bin 1.52-2.13 cd (family table, secondary source) | 3.2 typ, 4.0 max | 25 mA | cool white | Mouser 10,333 at $0.26 (1+), about $0.25 at 10+; not at JLCPCB |
| Hongli HL-798H256WC-MD 6500K | JLCPCB C568949 | 120 deg | 2.23 cd | 3.2 V | not read | 6500 K | JLCPCB 10,268 at $0.049; datasheet not read |
| Everlight 6324/T2C9-6LPC (4.6 mm) | JLCPCB C2992735 | 100 deg | 1.43-3.6 cd | 2.8-3.6 V | not read | white | 260 in stock only |

Every other 5 mm white in JLCPCB's database is a 15-45 deg lamp; there is no oval white like the Cree red. The Mouser number for the Cree is not confirmed (Cree's Mouser numbers follow the pattern 941- plus the part number without dashes).

## Resistors and currents

Each bank is six LEDs in parallel on one resistor, both banks switched together, as on the nav light. Model: the RowKraft runtime model (`designs/RowKraft/sim/runtime_model.py`, moved from the assemblyRequired design when it was deleted on 2026-12-12) with a white InGaN curve of 3.2 V at 20 mA, 1000 mAh LiPo, 0.2 ohm in the cell and switch; a low-Vf batch is 0.35 V lower. Intensity taken as proportional to current to the power 0.9.

| R per bank | Per LED, full cell | at 3.7 V | Low-Vf batch, full cell | Runtime to 3.0 V, 12 LEDs | 6 LEDs only |
| --- | --- | --- | --- | --- | --- |
| 8.2 ohm (Cree, 25 mA max) | 19.3 mA | 12.9 mA | 24.3 mA | 7.3 h | 14.4 h |
| **10 ohm** (TOGIALED, 20 mA max) | 16.7 mA | 11.2 mA | 20.9 mA | 8.3 h | 16.5 h |
| 15 ohm | 12.2 mA | 8.2 mA | 15.1 mA | 11.2 h | 22.2 h |

10 ohm keeps a low-Vf TOGIALED batch at about its 20 mA limit on a full cell; 8.2 ohm does the same for the Cree's 25 mA.

Parts, same series as now: R1 (0204 footprint) UNI-ROYAL MF0S4FF100JA50, 10 ohm 1 % 0.25 W, **C18724275** ($0.011); R2 (0207) YAGEO MF0207FTE52-10R, 10 ohm 0.6 W, **C513700** ($0.02). US: Vishay MBA02040C1009FCT00 and YAGEO MF0207FTE52-10R (8R2 versions for the Cree).

## Is it bright enough?

A stern light for a vessel under 12 m is 2 nm, 4.3 cd, over 135 deg (67.5 deg each side of dead astern; within 5 deg of the ends it may fall by half).

The faces look abeam in the present mounting, so dead astern is edge-on to both and gets little light. As a stern light the tube must be turned so one face looks aft. Then six LEDs light the arc:

| At 3.7 V, 10 ohm, bare LEDs (no tube) | TOGIALED (2.0 cd mid) | Cree CU0 (1.8 cd mid) |
| --- | --- | --- |
| Dead astern | 7.1 cd | 6.4 cd |
| 62.5 deg off astern (about 38 % of on-axis for a 110 deg beam) | 2.7 cd | 2.4 cd |

So it meets 4.3 cd within about 40-45 deg of dead astern, not across the whole 135 deg arc, before the tube's losses. With 8.2 ohm or a full cell it is about 15-25 % brighter; the TOGIALED's limit stops going lower than 10 ohm.

If both faces are fitted, the second face shines forward. That suits an all-round white light (the white light many rowing rules ask for), not a stern light, which must not show forward of its arc. For a true stern light fit only the aft face, D7-D12 on the USB face (all top side), and leave D1-D6 and R1 off.

## BOM cost, 10 boards

JLCPCB assembly, from the 15:00 quote ($123.21; LEDs $12.47 and R1/R2 $0.37 now):

| Version | LEDs | Resistors | JLCPCB price | Landed (35 % duty, tax, about $38 shipping) | All-in a board with J1 and SW1 |
| --- | --- | --- | --- | --- | --- |
| Now (green + Cree red) | $12.47 | $0.37 | $123.21 | $217.63 | $28.80 |
| 12 x TOGIALED white, R1 = R2 = 10 ohm | $7.81 (122 on one line, 100+ price) | $0.35 | **about $118.53** | $210.93 | **$28.13** |
| 6 x TOGIALED white, aft face only, R2 10 ohm | $4.78 (61) | $0.22 | **about $115.37** | $206.40 | **$27.68** |

Estimates, not a JLCPCB quote. Fitting only the top side might also lower the hand-soldering and manual assembly charges ($10.41 now); not counted.

Bare boards, parts from Mouser (Cree C535A-WJN at about $0.252, 8.2 or 10 ohm Vishay and YAGEO resistors at the present prices):

| Version | Parts | Mouser order with J1, SW1 and tax | All-in a board (with $42.91 landed bare boards) |
| --- | --- | --- | --- |
| Now (Cree green C5SMF-GJE-CW34Q7T2 with R1 47 ohm, and red) | $45.14 | $119.23 | $16.21 |
| 12 x Cree white | $47.54 | $121.82 | **$16.47** |
| 6 x Cree white | $30.95 | $103.87 | **$14.68** |
