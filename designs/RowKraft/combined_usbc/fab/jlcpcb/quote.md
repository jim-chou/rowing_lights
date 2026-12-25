# JLCPCB quotes, RowKraft USB-C board (`combined_usbc`)

**Gerbers since 2026-12-24, evening (rounded tracks):** made again from commit 00e5d42, with the corners of the long and wide tracks rounded (RX-27). Only the two copper layers changed; silkscreen, mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. Quoted with them the same evening: the full list, `greens_by_hand/` and the bare boards (the first three sections below); the other quotes are of older gerbers. **The two JLCPCB cart entries (`greens_by_hand/` at $65.45 and the bare boards with a stencil at $18.42, not ordered) have these gerbers.**

**Changed on 2026-12-24; since then the full list, the bare board and `greens_by_hand/` have been quoted (first sections below):** the surface-mount ballasts are higher-power parts, because one shorted LED puts the full cell across its ballast (RR-15): R101 is C2759134 (UNI-ROYAL HP06W2F470JT5E, 47 ohm 1%, 0.5 W) in place of C137268, and R102 is C5759775 (YAGEO SR1206JR-7T33RL, 33 ohm 5%, 0.75 W) in place of C137308, in `bom.csv` and `greens_by_hand/bom.csv`. Both are 1206, so `cpl.csv` is unchanged. The silkscreen has new wording and large PORT, STARBOARD and BOW labels, so the gerbers were made again; copper, mask, paste, outline and holes are the same. Both resistors were in stock on 2026-12-24. `ledless/` and `ledless_j1j3/` have neither resistor.

**A third short list, `greens_by_hand/` (2026-12-23, RX-24), quoted the same day (section of 2026-12-23 below):** the full list without the six green LEDs D1-D6, so that everything JLCPCB fits is on the USB face and Economic assembly can be used: $65.00 for 10, and on 2026-12-24, with the new resistors, $65.35 and then $65.45 with the rounded tracks, now in the JLCPCB cart, not ordered. The gerbers did not change: made again from commit b73cb71, the zip came out the same as the one of the silkscreen cleanup.

**Gerbers since 2026-12-21 (silkscreen cleanup):** made again from commit b6abaec, with the printing tidied on both faces. Only the two silkscreen layers changed; copper, mask, paste, outline and holes are the same, and so are `bom.csv` and `cpl.csv`. The quotes of 2026-12-21 below were made with commit a9212cb's gerbers, from before it. The price should not change, so the board was not quoted again: upload the gerbers in this folder for an order.

**Gerbers since 2026-12-21 (RR-14), quoted the same day (section of 2026-12-21 below):** the through-hole footprints R106, R108, R109 and D115 and one via moved so that no hole opens in a surface-mount pad, and D15 moved 1.55 mm down with its row in the three `cpl.csv` files. The gerbers were made again from commit a9212cb (and once more since, with new silkscreen only: paragraph above); don't use the files uploaded for the quotes of 2026-12-20 and before. No part or `bom.csv` change, the same holes, vias and board size, and the new quotes show the same prices for the same parts.

**Parts and placement files are now the surface-mount build (2026-12-19):** the board has a through-hole and a surface-mount footprint for C1, C2, D13-D16 and R1-R10 since that day (the alternates are C101, C102, D113-D116 and R101-R110), and `bom.csv` and `cpl.csv` here were written again for the build `../smt/bom.csv`: 12 lines, 30 parts a board (11 lines since 2026-12-20, next paragraph). At the user's request it fits the parts of all three USB sockets: D14, R5, R6, R9 (J2), D15, R7, R8, R10 (J3) and D16 (J1). Of the sockets themselves only J2 is in the list; J1 and J3 can be soldered in by hand later. The LEDs D1-D6 are JLCPCB's TOGIALED C331033, as in the quotes below, not the Cree part of the hand lists. **Quoted on 2026-12-20 ($145.90 for 10) and, with the parts of the next paragraph, on 2026-12-21 ($141.91) and 2026-12-24 ($142.39, with the new R101 and R102); every older quote is for the earlier list** (through-hole C1, C2, D13 and R1-R4 with surface-mount D14, R5, R6 and R9, 25 parts; in git at f7fd0de). New rows in `cpl.csv`: C101, C102, D15, D16, D113, R7, R8, R10 and R101-R104, with KiCad's positions and angles. D15 and D16 are D14's part, whose angle was checked in the preview of 2026-12-14. D113 (yellow LED, C125091 then, C2296 since 2026-12-20, also 90) is turned right at 90: JLCPCB's library footprint has its pin 1, the cathode, on the left as KiCad's does, so it lands on pad 1, the pad farther from the top edge (EasyEDA's library, read 2026-12-19; confirmed in JLCPCB's placement preview, 2026-12-20). J2 also has to be ticked by hand on the BOM page, as before.

**Three parts changed after the first quote of 2026-12-20 (same day):** C101 and C102 are now Samsung CL21A106KAYNNNE (C15850, 10 uF 25 V, Basic) in place of C84416; D113 is Hubei KENTO KT-0805Y (C2296, Basic) in place of the Lite-On C125091; R103 is 2.0 kohm (C17604), the same part as R104, in place of 3.3 kohm. `bom.csv` here has them, with 11 lines. The full list was quoted with them on 2026-12-21: $141.91 for 10, against $145.90.

**Two shorter lists for JLCPCB (2026-12-20):** `ledless/` leaves off the LEDs D1-D12 and their resistors R101 and R102, so every part is on one side and one assembled core serves as a bow or a stern light; the LEDs and the two resistors are soldered in by hand (47 and 33 ohm for bow, 8.25 ohm twice for stern). `ledless_j1j3/` is the same with the USB-B socket J1 and the spare USB-C socket J3 fitted by JLCPCB. The gerbers are the same for all three lists.

**`cpl.csv` corrected (2026-12-19):** J2 (USB-C socket, C5246813) moved from Y -53.35 to **-54.49**. JLCPCB's model of it has its reference point 1.14 mm from KiCad's, so the old row put the contacts 1.14 mm off their pads (found on powerOnly, 2026-12-18; here by `fab_check.py`, which now compares JLCPCB's library pads with the board's). Every other IC, connector and polarized part is turned and placed right. J2's new row is the same as on updatedSimple's `bow`, where JLCPCB's preview of 2026-12-19 showed the contacts on their pads and the mouth flush with the top edge. C1 and C2 (C88807) are turned as on that board too. The quotes up to 2026-12-17 were made with the old row; no price depends on it. The quote of 2026-12-20 uses the new one, and its preview shows J2 on its pads.

**Also after those quotes (2026-12-18, AG-217, AG-223):** SW2's unused pads are off their nets, the R1-R2 track goes round one of them, and both faces have a port or starboard mark. Gerbers made again; no part, `bom.csv` or `cpl.csv` change. In the quote of 2026-12-20.

**After the 2026-12-17 quotes (2026-12-18, AG-218, RR-13):** D14, R5 and R6 moved 1.7 mm down (RR-13), so their `cpl.csv` rows changed and the gerbers were made again. R1 in `bom.csv` changed from C119150 (CCO 47 ohm, 125 mW) to C385516 (UniOhm RN1/2WS 47 ohm 1 %, 500 mW, D2.4 x L6.5 mm body, Extended, 2,642 in stock, $0.016 against $0.011), because a shorted green LED puts 0.37 W in R1. Its body is longer than the old part's (6.5 against 3.2 mm) but fits the 7.62 mm hole pitch and clears the LEDs. This through-hole R1 was never quoted, and the surface-mount files use R101 in its place. C385516 is about $0.005 dearer than C119150 and both are Extended, so the older totals would not change by more than a few cents.

## 2026-12-24 23:06, full list, Standard, both sides, 10 boards

JLCPCB's website, signed in. The committed files: the gerbers of commit 00e5d42 (rounded tracks), `bom.csv` (11 lines, 30 parts) and `cpl.csv`. The first quote of the full list with the higher-power R101 and R102 (RR-15), the new silkscreen and the rounded tracks (RX-27). **Nothing saved to the cart, nothing ordered.**

**$142.39 for 10 boards, $0.48 more than on 2026-12-21**, nearly all of it the two new resistors.

**Options:** as on 2026-12-21. FR-4, 2 layers, 55 x 109 mm, 1.6 mm, white mask, 1 oz, LeadFree HASL, PCB Qty 10; Standard assembly, Both Sides, PCBA Qty 10, edge rails by JLCPCB (71 x 109 mm), Confirm Parts Placement No, 24 h PCB, everything else default.

**BOM step:** all 11 lines matched the right part and were in stock, R101 as C2759134 and R102 as C5759775. J2 came up unticked again; I ticked it.

**Placement preview, nothing moved, nothing odd:** R101 and R102 on their pads; D14-D16, D113, U1 and J2 as on 2026-12-21; the red LEDs D7-D12 on the USB face and the green D1-D6 on the battery face, on their outlines.

| Line | 2026-12-24 | 2026-12-21 | Change |
| --- | --- | --- | --- |
| PCB (engineering $4.00, surface finish $1.50, board $7.50) | $13.00 | $13.00 | none |
| Setup | $51.50 | $51.50 | none |
| Stencil | $8.27 | $8.27 | none |
| Components (11 lines) | $29.71 | $29.21 | +$0.50: R102 about $0.35 more, R101 $0.03, the rest small rises in U1, J2 and the LEDs |
| Feeder loading (9 x $1.55) | $13.95 | $13.95 | none |
| SMT assembly | $1.00 | $1.02 | -$0.02: the page does not say why |
| Hand-soldering labor | $3.61 | $3.61 | none |
| Manual assembly | $3.99 | $3.99 | none |
| PCB assembly fixture | $16.54 | $16.54 | none |
| Packaging | $0.52 | $0.52 | none |
| Special components fee (J2) | $0.30 | $0.30 | none |
| **Total before shipping** | **$142.39** | **$141.91** | **+$0.48** |

Component lines, price (quantity bought): C101/C102 C15850 $0.66 (30), D1-D6 C331033 $3.34 (61), D7-D12 C6138614 $9.13 (60), D14-D16 C22452 $1.48 (34), D113 C2296 $0.30 (20), J2 C5246813 $7.47 (10), R5-R10 C27834 $0.19 (70), R101 C2759134 $0.16 (20), R102 C5759775 $0.48 (15), R103/R104 C17604 $0.07 (30), U1 C424093 $6.42 (10); unrounded they add to $29.71. Weight 1.31 kg. Build time: PCB 24 hours, assembly 4 to 5 days.

## 2026-12-24, 23:00, `greens_by_hand/` list, Economic, 10 boards, in the cart

The first quote of this list with the rounded tracks (gerbers of commit 00e5d42). JLCPCB's website, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "RowKraft_combined_usbc_gerbers_Y14", assembly number SMT026122561141-14…. The cart was empty when it was opened, with no orders in the account's history; this entry replaces Y10 of the next section but one.

**Options:** as there: white mask, 1.6 mm, HASL with lead, Economic, Top Side, Confirm Parts Placement No.

**BOM and placement:** all 10 lines matched and in stock; J2 came up unticked and was ticked by hand. The parts in view were on their pads; nothing moved.

| Line | Price | Change |
|---|---|---|
| PCB (engineering $4.00, board $5.80) | $9.80 | |
| Setup | $8.24 | |
| Stencil | $1.55 | |
| Components (10 items) | $25.77 | +$0.10 |
| Extended components | $12.36 | |
| SMT assembly | $0.85 | |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $1.98 | |
| Special components | $0.30 | |
| Nitrogen reflow | $0.99 | |
| **Total before shipping** | **$65.45** | **+$0.10** |

Component lines (quantity bought): C101/C102 $0.44 (20), D7-D12 $9.13 (60), D14-D16 $1.31 (30), D113 $0.15 (10), J2 $7.47 (10), R5-R10 $0.16 (60), R101 $0.16 (20), R102 $0.48 (15), R103/R104 $0.05 (20), U1 $6.42 (10). Weight 1.12 kg. Build time: PCB 24 hours, assembly 2 to 3 days.

## 2026-12-24, 23:00, 10 bare boards with a stencil, in the cart

Same session, with the rounded tracks. **Saved to the JLCPCB cart, not ordered**: entry "RowKraft_combined_usbc_gerbers_Y15" with stencil SO12612250379-14…, in place of Y11 below. White, 1.6 mm, lead-free HASL, 10 boards, 3 days; stencil without frame, Top only, 100 x 150 mm, 1 piece. **$18.42**, unchanged: boards $11.20, stencil $7.22. Weight 0.65 kg.

## 2026-12-24, later, `greens_by_hand/` list, Economic, 10 boards

JLCPCB's website, signed in. **Saved to the JLCPCB cart at the user's request, not ordered**: entry "RowKraft_combined_usbc_gerbers_Y10", assembly number SMT026122466410-14… (gone from the cart by late evening, cause unknown; Y14 above replaces it). The committed gerbers with `greens_by_hand/bom.csv` and `cpl.csv`; the first quote with the higher-power R101 and R102 (RR-15).

**Options:** as in the quote of 2026-12-23 (white mask, 1.6 mm, HASL with lead, Economic, Top Side, Confirm Parts Placement No). Choosing lead-free HASL greyed out Economic and turned the form to Standard, so the finish is leaded.

**BOM and placement:** all 10 lines matched and in stock, R101 as C2759134 and R102 as C5759775; J2 came up unticked and was ticked by hand. Every visible part was on its pads; nothing moved.

| Line | Price |
|---|---|
| PCB (engineering $4.00, board $5.80) | $9.80 |
| Setup | $8.24 |
| Stencil | $1.55 |
| Components (10 items) | $25.67 |
| Extended components | $12.36 |
| SMT assembly | $0.85 |
| Hand-soldering labor | $3.61 |
| Manual assembly | $1.98 |
| Special components | $0.30 |
| Nitrogen reflow | $0.99 |
| **Total before shipping** | **$65.35** ($65.00 on 2026-12-23) |

Component lines (quantity bought): C101/C102 $0.44 (20), D7-D12 $9.10 (60), D14-D16 $1.30 (30), D113 $0.15 (10), J2 $7.44 (10), R5-R10 $0.16 (60), R101 $0.16 (20), R102 $0.48 (15), R103/R104 $0.05 (20), U1 $6.40 (10). Weight 1.12 kg. Build time: PCB 24 hours, assembly 2 to 3 days.

## 2026-12-24, later, 10 bare boards with a stencil

Same session, for the user's own builds. **Saved to the JLCPCB cart, not ordered**: entry "RowKraft_combined_usbc_gerbers_Y11" with stencil SO12612250199-14… (gone from the cart by late evening too; Y15 above replaces it). White, 1.6 mm, lead-free HASL, 10 boards, 3 days; stencil without frame, Top only, 100 x 150 mm, 1 piece. **$18.42**: boards $11.20, stencil $7.22, the same prices as at 10:29 (next section, with shipping and what the stencil is good for). Weight 0.65 kg; shipping estimate $30.60 by UPS, $25.68 without the stencil.

## 2026-12-24 10:29, bare boards, with and without a stencil, 10 boards

Website, signed in. Gerbers as committed (`board_commit.txt` 2b2bd89: the new wording and the large PORT, STARBOARD and BOW labels); JLCPCB read them as 2 layers, 109 x 55 mm. No assembly, so the full list and `greens_by_hand/` need the same board and this is one quote for both; the new R101 and R102 don't affect it. Nothing saved to the cart.

**Options:** FR-4, 2 layers, 1.6 mm, white mask, black silkscreen, 1 oz, tented vias, PCB Qty 10, 3 days, everything else default. **Stencil:** ordered with the PCB, no frame, Top only, custom size 100 x 150 mm, 1 piece, everything else default.

| Line | Bare boards | With the stencil |
|---|---|---|
| Engineering | $4.00 | $4.00 |
| Board | $5.80 | $5.80 |
| Lead-free HASL (with lead: $0.00) | $1.40 | $1.40 |
| Stencil | | $7.22 |
| **Total** | **$11.20** ($9.80 with leaded HASL) | **$18.42** |
| Weight | 0.33 kg | 0.65 kg |
| Shipping: UPS Express Saver, 2-4 business days | $25.68 | $30.60 |
| Shipping: Global Standard Direct Line, 8-10 business days | $10.91 | $18.08 |
| **Landed for 10 (estimate), UPS** | **$43.84** | **$59.51** |
| **Landed for 10 (estimate), Global Standard Direct** | **$27.85** | **$45.96** |

**Landed** with the quoted shipping, 35 % duty and 8.25 % tax on goods and shipping. The price is the same as JLCONE's on 2026-12-17.

**Stencil size matters:** the default 380 x 280 mm sheet is also $7.22 but adds 0.95 kg: 1.28 kg in all and $37.05 by UPS.

**Is a stencil worth it?** All 57 paste openings are on the USB face, 10 of them J3's; the narrowest pad is 0.6 mm (U1) and the sockets' are 0.7 mm. The through-hole build has two surface-mount parts, U1 and J2: no stencil. The surface-mount build has 18 a board (without J3), all coarse enough for an iron or paste from a syringe; a stencil saves time when several of these boards are built with paste and a hot plate or oven. Cover J3's openings with tape when J3 is not fitted.

## 2026-12-23 10:12, `greens_by_hand/` list, Economic, 10 boards

Website, signed in. Gerbers as committed (`board_commit.txt` b73cb71; the zip of the silkscreen cleanup, quoted here for the first time; JLCPCB read it as 2 layers, 109 x 55 mm) with `greens_by_hand/bom.csv` and `cpl.csv`: the full list without the green LEDs D1-D6, 10 lines, 24 parts a board, all on the USB face. One quote, nothing saved to the cart.

**Options:** as for the Economic quotes of 2026-12-21. FR-4, 2 layers, 109 x 55 mm, 1.6 mm, white mask, HASL with lead, 1 oz, PCB Qty 10, PCBA Economic, Top Side, PCBA Qty 10, tooling holes by JLCPCB, Confirm Parts Placement No, 24 h PCB, everything else default.

**BOM step:** all 10 lines matched the right part. J2 came up unticked again; I ticked it.

**Placement preview, nothing moved, nothing odd:** all 24 parts on the top side and on their pads. Economic took the six through-hole red LEDs D7-D12: it charged hand-soldering labor and manual assembly, and no fixture.

| Line | `greens_by_hand/`, Economic |
|---|---|
| PCB: engineering | $4.00 |
| PCB: board | $5.80 |
| Setup | $8.24 |
| Stencil | $1.55 |
| Components (10 items) | $25.30 |
| Extended components (4 x $3.09) | $12.36 |
| SMT assembly | $0.87 |
| Hand-soldering labor | $3.61 |
| Manual assembly | $1.98 |
| Special components | $0.30 |
| Nitrogen reflow | $0.99 |
| **Total** | **$65.00** |

Component lines, price (quantity bought): C101/C102 C15850 $0.44 (20), red LEDs D7-D12 C6138614 $9.10 (60), D14-D16 C22452 $1.30 (30), D113 C2296 $0.15 (10), J2 C5246813 $7.44 (10), R5-R10 C27834 $0.16 (60), R101 C137268 $0.13 (20), R102 C137308 $0.13 (20), R103/R104 C17604 $0.05 (20), U1 C424093 $6.40 (10). Five of the lines are Extended parts (the red LEDs, J2, R101, R102 and U1) and four fees were charged; the page does not say which line goes free.

| | `greens_by_hand/`, Economic |
|---|---|
| Assembly time (PCB 24 hours) | 2-3 days |
| Weight | 1.12 kg |
| **Landed for 10 (estimate)** | **$134.25** |
| **Landed a board** | **$13.42** |

**Landed** as below: shipping about $38 (not quoted), 35 % duty, 8.25 % tax on goods and shipping.

**Against the other lists:** $21.29 more than `ledless/` on Economic ($43.71), for which JLCPCB also fits the six red LEDs and both ballasts; $76.91 less than the full list on Standard, both sides ($141.91). RX-24's estimate was $66 to $86: two more Extended fees came, not three, and the fixture it allowed for was not charged.

**Left to fit by hand:** the green LEDs D1-D6 (through-hole, battery face), SW1 and BT1: 8 parts, about 18 joints a board. The board is then a bow light only: a stern light needs white LEDs where JLCPCB has fitted the red ones. `common/orders/kits.md` has the parts (`rowkraft_usbc_greens_by_hand_finish`).

**Before an order:** R101 and R102 became higher-power parts on 2026-12-24 (RR-15, fixed), after this quote; quoted again that day with them, $65.35 and last $65.45 (sections above).

## 2026-12-21 22:21 to 22:31, all three lists with the new gerbers, 10 boards

Website, signed in. Gerbers of board commit a9212cb (after RR-14; JLCPCB read them as 2 layers, 109 x 55 mm) with the lists `ledless/` (7 BOM lines, 16 parts a board), `ledless_j1j3/` (8 lines, 18 parts) and the full `bom.csv` (11 lines, 30 parts). Five quotes, nothing saved to the cart.

| 10 boards | 2026-12-21 | 2026-12-20 | Change |
| --- | --- | --- | --- |
| `ledless/`, Standard | **$76.08** | $76.09 | -$0.01 |
| `ledless/`, Economic | **$43.71** | $43.71 | none |
| `ledless_j1j3/`, Standard | **$93.27** | $93.27 | none |
| `ledless_j1j3/`, Economic | **$60.89** | $60.90 | -$0.01 |
| Full list, Standard | **$141.91** | $145.90 | -$3.99 |

**The new gerbers change no price.** The four quotes without the LEDs have the same parts as on 2026-12-20, and every line is the same but one: Components shows $16.51 for $16.52 (`ledless/`, Standard) and $28.03 for $28.04 (`ledless_j1j3/`, Economic). The part lines behind it are the same to the cent, so this is rounding on JLCPCB's side. The full list is cheaper because of its parts: C101, C102, D113 and R103 were changed after the quote of 2026-12-20 07:11, and this is the first quote of the list as it stands.

**Options:** as on 2026-12-20. FR-4, 2 layers, 109 x 55 mm, 1.6 mm, white mask, 1 oz, PCB Qty 10, PCBA Qty 10, Confirm Parts Placement No, 24 h PCB, everything else default.
- **Standard:** LeadFree HASL, edge rails by JLCPCB (71 x 109 mm); Top Side for the lists without the LEDs, Both Sides for the full list.
- **Economic:** HASL with lead, tooling holes by JLCPCB, no rails, Top Side.

**BOM step:** every line matched the right part. J2 (or J2, J3) came up unticked again; I ticked it.

**Placement preview, nothing moved, nothing odd:**
- **RR-14 parts:** D15 (moved with its `cpl.csv` row), R5, R6, R8 and R9 are on their pads, and the lead holes of R106, R108, R109, D115 and D116 are clear of the surface-mount pads.
- D14-D16: cathode band at K. D113: "+" towards the top edge. U1: pin 1 at the triangle. J2, and J1 and J3 where fitted: mouths at the top edge, J2's and J3's contacts on their pads.
- Full list: D1-D6 on the bottom and D7-D12 on the top, "-" at the flat side of the outline (D3 and D6 only partly in view). C101, C102 and R101-R104 are clear of the lead holes beside them.

**Full list, Standard, both sides:**

| Line | 2026-12-21 | 2026-12-20 07:11 | Change |
| --- | --- | --- | --- |
| PCB (engineering $4.00, surface finish $1.50, board $7.50) | $13.00 | $13.00 | none |
| Setup | $51.50 | $51.50 | none |
| Stencil | $8.27 | $8.27 | none |
| Components (11 lines, was 12) | $29.21 | $31.63 | -$2.42: C101/C102 $2.03 less, D113 $0.36 less, R103 with R104 $0.04 less |
| Feeder loading (9 x $1.55, was 10) | $13.95 | $15.50 | -$1.55: R103 is now the same part as R104, one feeder fewer |
| SMT assembly | $1.02 | $1.04 | -$0.02: the page does not say why; not the gerbers, since the quotes without the LEDs kept theirs |
| Hand-soldering labor | $3.61 | $3.61 | none |
| Manual assembly | $3.99 | $3.99 | none |
| PCB assembly fixture | $16.54 | $16.54 | none |
| Packaging | $0.52 | $0.52 | none |
| Special components fee (J2) | $0.30 | $0.30 | none |
| **Total** | **$141.91** | **$145.90** | **-$3.99** |

Component lines, price (quantity bought): C101/C102 C15850 $0.66 (30), D1-D6 C331033 $3.33 (61), D7-D12 C6138614 $9.10 (60), D14-D16 C22452 $1.48 (34), D113 C2296 $0.30 (20), J2 C5246813 $7.44 (10), R5-R10 C27834 $0.19 (70), R101 C137268 $0.13 (20), R102 C137308 $0.13 (20), R103/R104 C17604 $0.07 (30), U1 C424093 $6.38 (10); unrounded they add to $29.21.

**Without the LEDs** (changes from 2026-12-20 in the Components line only, as above):

| Line | Standard | Standard, J1 J3 | Economic | Economic, J1 J3 |
| --- | --- | --- | --- | --- |
| PCB: engineering | $4.00 | $4.00 | $4.00 | $4.00 |
| PCB: surface finish | $1.50 | $1.50 | - | - |
| PCB: board | $7.50 | $7.50 | $5.80 | $5.80 |
| Setup | $25.75 | $25.75 | $8.24 | $8.24 |
| Stencil | $8.27 | $8.27 | $1.55 | $1.55 |
| Components | $16.51 | $28.63 | $15.92 | $28.03 |
| Feeder loading (7 x $1.55) | $10.85 | $10.85 | - | - |
| Extended components (J2/J3 and U1) | - | - | $6.18 | $6.18 |
| SMT assembly | $0.88 | $1.05 | $0.73 | $0.90 |
| Hand-soldering labor | - | $3.61 | - | $3.61 |
| Manual assembly | - | $0.99 | - | $0.99 |
| Packaging | $0.52 | $0.52 | - | - |
| Special components | $0.30 | $0.60 | $0.30 | $0.60 |
| Nitrogen reflow | - | - | $0.99 | $0.99 |
| **Total** | **$76.08** | **$93.27** | **$43.71** | **$60.89** |

The component lines are the ones in the 2026-12-20 table below. The lines shown can add to a cent or so off a total; the totals are the page's.

| 10 boards | `ledless/` Standard | `ledless_j1j3/` Standard | `ledless/` Economic | `ledless_j1j3/` Economic | Full list, Standard |
| --- | --- | --- | --- | --- | --- |
| Assembly time (PCB 24 hours) | 3-4 days | 4-5 days | 1-2 days | 2-3 days | 4-5 days |
| Weight | 0.97 kg | 1.31 kg | 0.79 kg | 1.12 kg | 1.31 kg |
| **Landed for 10 (estimate)** | $150.12 | $174.74 | $103.75 | $128.36 | $244.42 |
| **Landed a board** | $15.01 | $17.47 | $10.38 | $12.84 | $24.44 |

**Landed** as below: shipping about $38 (not quoted), 35 % duty, 8.25 % tax on goods and shipping. For the full list that is duty $49.67 and tax $14.84; with SW1 from Mouser ($4.75 a board with tax) it comes to **$29.19 a board**, against $29.76 on 2026-12-20. What each list leaves to be fitted by hand is unchanged (next two sections).

## 2026-12-20 07:32 to 07:39, boards without the LEDs, with and without J1 and J3, 10 boards

Website, signed in. Gerbers of board commit edb4971 with the lists `ledless/` (7 BOM lines, 16 parts a board) and `ledless_j1j3/` (8 lines, 18 parts). Four quotes, nothing saved to the cart.

| 10 boards | Standard | Economic |
| --- | --- | --- |
| Without J1 and J3 (`ledless/`) | **$76.09** | **$43.71** |
| With J1 and J3 (`ledless_j1j3/`) | **$93.27** | **$60.90** |
| J1 and J3 add | $17.18 | $17.19 |

For comparison, the full board with the LEDs on both sides was $145.90 (next section).

**Options:** FR-4, 2 layers, 109 x 55 mm, 1.6 mm, white mask, 1 oz, PCB Qty 10, PCBA Qty 10, Top Side, Confirm Parts Placement No, 24 h PCB, everything else default.
- **Standard:** LeadFree HASL, edge rails by JLCPCB (71 x 109 mm).
- **Economic:** **HASL with lead**, tooling holes by JLCPCB, no rails. With white mask the page offers Economic only with leaded HASL: LeadFree HASL and ENIG were greyed out. Green or black with LeadFree HASL was offered too, at $11.20 for the bare boards against $9.80. Economic stops at 30 boards an order.

**BOM step:** every line matched the right part. J2 (or J2, J3) came up unticked again; I ticked it.

**J1 is another maker's part here:** TE 292304-1 (C86462, 7,277 in stock in the local JLCPCB database), because the hand list's Mill-Max 897-43-004-90-000000 (C3197714) had no stock at JLCPCB on 2026-12-12. Same hole pattern; its front face ends 0.02 mm short of the Mill-Max's outline; contacts gold over palladium-nickel.

**Placement preview, nothing moved** (with J1 and J3, Standard; the Economic one looked the same):
- D113 (C2296) at 90: "+" on the pad nearest the top edge (pad 2, the anode), "-" on the pad at the closed end of the outline (pad 1).
- J1 at 180: mouth at the top edge, body on its outline, shield legs over their slots.
- J2, J3: mouths at the top edge, contacts on their pads. D14-D16: cathode band at K. U1: pin 1 at the triangle. Capacitors and resistors on their pads.

| Line | Standard | Standard, J1 J3 | Economic | Economic, J1 J3 |
| --- | --- | --- | --- | --- |
| PCB: engineering | $4.00 | $4.00 | $4.00 | $4.00 |
| PCB: surface finish | $1.50 | $1.50 | - | - |
| PCB: board | $7.50 | $7.50 | $5.80 | $5.80 |
| Setup | $25.75 | $25.75 | $8.24 | $8.24 |
| Stencil | $8.27 | $8.27 | $1.55 | $1.55 |
| Components | $16.52 | $28.63 | $15.92 | $28.04 |
| Feeder loading (7 x $1.55) | $10.85 | $10.85 | - | - |
| Extended components (J2/J3 and U1) | - | - | $6.18 | $6.18 |
| SMT assembly | $0.88 | $1.05 | $0.73 | $0.90 |
| Hand-soldering labor | - | $3.61 | - | $3.61 |
| Manual assembly | - | $0.99 | - | $0.99 |
| Packaging | $0.52 | $0.52 | - | - |
| Special components | $0.30 | $0.60 | $0.30 | $0.60 |
| Nitrogen reflow | - | - | $0.99 | $0.99 |
| **Total** | **$76.09** | **$93.27** | **$43.71** | **$60.90** |
| Assembly time | 3-4 days | 4-5 days | 1-2 days | 2-3 days |
| Weight | 0.97 kg | 1.31 kg | 0.79 kg | 1.12 kg |
| **Landed for 10 (estimate)** | **$150.14** | **$174.75** | **$103.75** | **$128.38** |
| **Landed a board** | **$15.01** | **$17.47** | **$10.38** | **$12.84** |

The lines shown can add to a cent or so off a total; the totals are the page's.

Component lines, price (quantity bought):

| Line | Standard | Economic |
| --- | --- | --- |
| C101, C102 C15850 | $0.66 (30) | $0.44 (20) |
| D14-D16 C22452 | $1.48 (34) | $1.30 (30) |
| D113 C2296 | $0.30 (20) | $0.15 (10) |
| J2 C5246813 | $7.44 (10) | $7.44 (10) |
| J2, J3 C5246813, with J1 and J3 | $14.88 (20) | $14.88 (20) |
| J1 C86462, with J1 and J3 | $4.67 (10) | $4.67 (10) |
| R5-R10 C27834 | $0.19 (70) | $0.16 (60) |
| R103, R104 C17604 | $0.07 (30) | $0.05 (20) |
| U1 C424093 | $6.38 (10) | $6.38 (10) |

**Landed** uses the same assumptions as below: shipping about $38, 35 % duty, 8.25 % tax on goods and shipping. The shipping was not quoted for these weights.

**Not in the quotes, fitted by hand:** D1-D12, R101, R102, SW1 and BT1. Per board with 8.25 % tax: SW1 $4.75; twelve LEDs about $3.02 (bow, Cree green $0.276 and red $0.189) or $3.38 (stern, Cree white $0.260), Mouser prices of 2026-12-12 at 30 and 60 pieces, before shipping. So an Economic bow light without J1 and J3 comes to about $18.15 a board before the two resistors and the cell, against $29.76 for the full board below, for 24 LED joints and 4 resistor joints more by hand.

## 2026-12-20 07:11, surface-mount build, assembly, 10 boards

Website, signed in. Files as committed (`gerbers.zip`, `bom.csv`, `cpl.csv`; board commit 2b2882a): the surface-mount bow build with the parts of all three sockets, 12 BOM lines, 30 parts a board. JLCPCB read the gerbers as 2 layers, 109 x 55 mm. Draft saved by the page as "rowkraft_usbc_smt_gerbers"; nothing saved to the cart.

**Options:** as the quotes below. White mask, LeadFree HASL, 1.6 mm, PCB Qty 10, PCB Assembly **Standard**, **Both Sides**, PCBA Qty 10, edge rails by JLCPCB (71 x 109 mm), everything else default.

**BOM step:** all 12 lines matched the right parts. J2 came up unticked again; I ticked it.

**Placement preview (2D), nothing moved:**
- **D113 is the right way round:** the preview puts "+" on the pad nearest the top edge (pad 2, the anode) and "-", with the part's green cathode marks, on the pad away from it (pad 1), where the silkscreen outline is closed. Rotation 90 stays.
- D14, D15, D16: cathode band at the closed (K) end of the outline.
- U1: pin-1 dot at the board's triangle. J2: contacts on their pads, mouth flush with the top edge, so the corrected row (Y -54.49) is right here too.
- C101, C102, R5-R7, R9, R10 and R101-R104: on their pads.
- D7-D11: "-" on the flat side of the outline. D1-D6 (bottom) and D12 are in their places; their rows are the ones used for the quotes below.

| Line | Price | Against 2026-12-14 (mixed list, 25 parts) |
| --- | --- | --- |
| PCB (engineering $4.00, surface finish $1.50, board $7.50) | $13.00 | same |
| Setup | $51.50 | same |
| Stencil | $8.27 | same |
| Components (12 lines) | $31.63 | +$1.98 |
| Feeder loading (10 x $1.55) | $15.50 | +$9.30 (was 4) |
| SMT assembly | $1.04 | +$0.60 |
| Hand-soldering labor | $3.61 | same |
| Manual assembly | $3.99 | -$2.94 |
| PCB assembly fixture | $16.54 | same |
| Packaging | $0.52 | same |
| Special components fee (J2) | $0.30 | same |
| **Total** | **$145.90** | **+$8.94** |

Component lines (quantity bought): C101/C102 C84416 $2.69 (28), D1-D6 C331033 $3.33 (61), D7-D12 C6138614 $9.10 (60), D14-D16 C22452 $1.48 (34, Basic), D113 C125091 $0.66 (20), J2 C5246813 $7.44 (10), R5-R10 C27834 $0.19 (70, Basic), R101 C137268 $0.13 (20), R102 C137308 $0.13 (20), R103 C26010 $0.06 (20, Basic), R104 C17604 $0.05 (20, Basic), U1 C424093 $6.38 (10); they add to $31.63. Build time: PCB 24 hours, assembly 4-5 days. Weight 1.31 kg.

**Not in the quote:** SW1 and BT1 (fitted by hand), and the sockets J1 and J3.

**Landed (estimate)**, same assumptions as below (shipping about $38, 35 % duty, 8.25 % tax on goods and shipping): duty $51.07, tax $15.17, **total $250.14, $25.01 a board**; with SW1 from Mouser ($4.75 a board with tax) **$29.76 a board**. No cell.

## 2026-12-17 19:00, assembled boards, 5 and 10, compared with `combined_shortusbc`

JLCONE desktop app, same options as the 2026-12-17 quote of the 99 mm board (Standard PCBA, both sides, 24 hours, edge rails by JLCPCB, J2 ticked by hand): **$117.69 for 5 and $136.85 for 10** (PCB $9.10 and $13.00, Standard PCBA $108.59 and $123.85). The 99 mm board is $111.89 and $130.25. Full table: `../../../combined_shortusbc/fab/jlcpcb/quote.md`. Nothing saved to the cart.

## 2026-12-17 17:45, bare boards, 5 and 10 (JLCONE)

JLCONE desktop app, signed in. Gerbers as committed (`gerbers.zip`). JLCPCB read them as 2 layers, 55 x 109 mm. Bare boards only, nothing saved to the cart. Options: FR-4, 1.6 mm, White, LeadFree HASL (JLCONE now defaults to OSP), 1 oz, tented, everything else default.

| Qty | Board | Engineering fee | Surface finish | **Total** |
| --- | --- | --- | --- | --- |
| 5 | $2.90 | $4.00 | $1.20 | **$8.10** |
| 10 | $5.80 | $4.00 | $1.40 | **$11.20** |

Shipping UPS Express Saver (DDP) $24.82. Compared with the 99 mm `combined_shortusbc` ($3.20 and $6.30), which fits the 100 x 100 mm special offer: `../../../combined_shortusbc/fab/jlcpcb/quote.md`.

## 2026-12-14, bare boards: parts from Mouser, 10 boards

For the bare boards (no assembly), every part of the USB-C build is bought in the US and fitted by hand. The bare boards are the same outline as the combined board's: $11.20 for 10 at JLCPCB, about $43 landed (`../../../combined/fab/quote.md`, 2026-12-12 13:05).

Prices read on mouser.com in the browser pane. The parts in **bold** were read on 2026-12-14. The others are the combined board's Mouser prices of 2026-12-12, which were not read again. Each price is at the break the quantity reaches.

| Part | Mouser number | Qty | Each | Cost | Stock (2026-12-14) |
| --- | --- | --- | --- | --- | --- |
| C1, C2 Rubycon 25TWL10MEFC5X11 | 232-25TWL10MEFC5X11 | 20 | $0.118 | $2.36 | |
| D1-D6 Cree C5SMF-GJE-CW34Q7T2, green | 941-C5SMFGJECW34Q7T2 | 60 | $0.276 | $16.56 | |
| D7-D12 Cree C5SMF-RJE-CU14QBB2, red | 941-C5SMFRJECU14QBB2 | 60 | $0.188 | $11.28 | |
| **D13 Kingbright WP710A10YD, 3 mm yellow diffused** | 604-WP710A10YD | 10 | $0.177 | $1.77 | 21,920 |
| **D14 onsemi MBRA340T3G, Schottky 3 A 40 V, SMA** | 863-MBRA340T3G | 10 | $0.435 | $4.35 | 105,718 |
| **J2 GCT USB4125-GF-A-0190, USB-C** | 640-USB4125-GF-A-190 | 10 | $0.518 | $5.18 | 95,481 |
| R1 Vishay MBA02040C4709FCT00, 47 ohm | 71-MBA02040C4709FCT0 | 10 | $0.147 | $1.47 | |
| R2 YAGEO MF0207FTE52-33R | 603-MF0207FTE52-33R | 10 | $0.054 | $0.54 | |
| R3 Vishay MBA02040C3301FCT00, 3.3 kohm | 71-MBA02040C3301FCT0 | 10 | $0.147 | $1.47 | |
| R4 Vishay MBA02040C2001FCT00, 2.0 kohm | 71-MBA02040C2001FCT0 | 10 | $0.147 | $1.47 | |
| **R5, R6, R9 YAGEO RC0805FR-075K1L, 5.1 kohm 0805** | 603-RC0805FR-075K1L | 30 | $0.018 | $0.54 | 53,784 |
| U1 Microchip MCP73831T-2ACI/OT | 579-MCP73831T-2ACIOT | 10 | $0.76 | $7.60 | |
| SW1 Omron V-154-1C25 | 653-V-154-1C25 | 10 | $4.39 | $43.90 | |
| **Parts** | | | | **$98.49** | |

- **Total:** shipping is free over $50. Texas tax at 8.25 % is $8.13, so the total is **$106.62, $10.66 a board**.
- **All-in, 10 bare boards:** about $43 for the landed boards plus $106.62 for the parts makes **about $150, $15 a board**. The cell is not included.
- **D13:** the BOM's Everlight 204-10UYD/S530-A3-L (Mouser 638-20410UYD/S530A3L) and its other bin 204-10UYD/S530-A3 are not stocked at Mouser: the minimum order is 3,000. The WP710A10YD is a stocked 3 mm diffused yellow at 15 mcd and 10 mA, dimmer than the Everlight; the BOM does not give the Everlight's intensity. The combined board's WP7113SYD is a 5 mm part and does not fit this board's 3 mm footprint.
- **D14:** Mouser does not carry the BOM's MDD SS54 in SMA, and most other makers' SS54 are SMC. The MBRA340T3G is the BOM's alternate. It is rated 3 A, against the charger's 500 mA.
- **Tariff surcharge:** Mouser's pages say a surcharge "may be applied" when shipping to the US: 30 % on J2 and 22 % on the LEDs. It is not in the total. If it applied to every part except SW1, it would add about $14.
- **Not in the list:** BT1, the LiPo cell, is bought from YDL Battery (`../bom.csv`). The spare J3 and its D15, R7, R8 and R10, fitted only in builds that use J3, would add about $1 a board at the prices above.
- The Mouser numbers for D13, D14-D16, J2, J3 and R5-R10 are in the BOMs (`../bom.csv`, `../stern/bom.csv`, `../sealed/bom.csv`, `../usbb/bom.csv`).

## 2026-12-14 10:38, assembly, 10 boards, with J2's own diode (RX-18)

Website, signed in. Files as committed in 0211fc5 (board stamped 6e05e8f): since the quote below, D14 (MDD SS54, C22452, J2's VBUS diode) is a new line and R9 (J2's VBUS bleeder, C27834) joins the R5, R6 line. 12 BOM lines, 25 parts a board. JLCPCB read the gerbers as "2 layer board of 109x55mm". Draft "rowkraft_usbc_gerbers"; **nothing saved to the cart**.

**Options:** as below: PCB Qty 10, White, LeadFree HASL, 1.6 mm, 1 oz, tented; PCB Assembly Standard, Both Sides, PCBA Qty 10, edge rails by JLCPCB. All 12 lines matched; J2 came up unticked with quantity 0 and was ticked, after which the page counted "13 Parts confirmed" of 12, and a reload cleared it (the page quirk in `designs/updatedSimple/bow/fab/quote.md`).

**Placement preview (2D):** D14 (`cpl.csv` rotation 0, the first check of that row): the body's cathode band is at the left pad, which the preview marks "−", the board's cathode pad (pad 1, the common VBUS side), with the silkscreen's cathode bar on the same end. R9 on its pads. The other parts were not looked at again.

| Line | Price | Against 2026-12-13 06:47 |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (12 items) | $29.65 | +$0.64 |
| Feeders loading (4 x $1.55) | $6.20 | +$1.55 (D14) |
| SMT assembly | $0.44 | +$0.08 |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $6.93 | |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | |
| **Total** | **$136.96** | **+$2.27** |

Component lines (quantity bought): C1/C2 C88807 $1.28 (24), D1-D6 C331033 $3.34 (61), D7-D12 C6138614 $9.13 (60), D13 C85160 $0.59 (15), **D14 C22452 $0.61 (14, Basic)**, J2 C5246813 $7.47 (10), R1 C119150 $0.16 (15), R2 C1375039 $0.21 (11), R3 C18724297 $0.14 (12), R4 C18724310 $0.13 (12), **R5/R6/R9 C27834 $0.11 (40)**, U1 C424093 $6.49 (10); they add to $29.65. Build time: PCB 24 hours, assembly 4-5 days. Weight 1.41 kg.

**Not in the quote:** SW1 and BT1 (fitted by hand), J1, J3 and their diodes and resistors (D16 with J1; D15, R7, R8, R10 with J3), fitted by hand only in the builds that use them.

**Landed (estimate)**, same assumptions as below (shipping about $38 at 1.41 kg, 35 % duty, 8.25 % tax on goods and shipping): duty $47.94, tax $14.43, **total $237.33, $23.73 a board**; with SW1 from Mouser ($4.75 a board with tax) **$28.48 a board**. No cell.

## 2026-12-13 06:47, assembly, 10 boards, the first quote of this board

Website, signed in. The board as committed in f27311c (D13 the 3 mm yellow LED between J1 and J2, RX-15). Draft saved by the page as "rowkraft_usbc_gerbers"; nothing saved to the cart.

**Files** in this folder:
- `gerbers.zip`: kicad-cli from a copy of the committed board, with the commands in AGENTS.md. JLCPCB read it as "2 layer board of 109x55mm".
- `bom.csv` (11 lines, 23 parts): the same parts as the combined board's JLCPCB build (`../../../combined/fab/jlcpcb/bom.csv`), with three changes:
  - D13 is the 3 mm Everlight 204-10UYD/S530-A3-L (C85160).
  - R5 and R6 (C27834) are added.
  - J2, the GCT USB4125-GF-A-0190 (C5246813), is added and fitted by JLCPCB.
- `cpl.csv`:
  - Rows copied from the combined board's checked file for C1, C2, D1-D12, R1-R4 and U1, which sit in the same places (variant_check).
  - New rows for D13, J2, R5 and R6 at their pad centres, in the same frame (KiCad absolute, y negative).

**Not in the JLCPCB BOM** (fitted by hand afterwards): SW1 (Omron V-154-1C25) and BT1 (cell). J1 (USB-B) and the spare J3 are not fitted in this build.

**Options:** as the combined board's quotes. White mask, LeadFree HASL, 1.6 mm, 1 oz, PCB Qty 10, PCB Assembly **Standard**, **Both Sides**, PCBA Qty 10, edge rails by JLCPCB (71 x 109 mm), everything else default.

**BOM step:** all 11 lines matched. J2 came up unticked with quantity 0 and the note "The processing of this component is difficult. A special component fee of $0.0300 per piece will be charged"; I ticked it.

**Placement preview (2D):**
- J2: mouth at the top edge, the six tails on their pads, the four shell legs over their holes.
- D13: "+" on the anode pad (pad 2, CHG_A, toward the top edge), flat on the cathode side.
- U1: the pin-1 dot by the board's triangle, as on the combined board.
- R5, R6: on their pads.
- Rotations used: D13 270, J2 180, R5 180, R6 0.

| Line | Price | Against the combined board (2026-12-12 15:00) |
| --- | --- | --- |
| PCB (engineering $4.00, finish $1.50, board $7.50) | $13.00 | |
| Setup fee | $51.50 | |
| Stencil | $8.27 | |
| Components (11 items) | $29.01 | +$7.68 |
| Feeders loading | $4.65 | +$3.10 (J2 and R5/R6 are SMD) |
| SMT assembly | $0.36 | +$0.27 |
| Hand-soldering labor | $3.61 | |
| Manual assembly | $6.93 | +$0.13 |
| PCB assembly fixture | $16.54 | |
| Packaging | $0.52 | |
| Special components fee (J2) | $0.30 | +$0.30 |
| **Total** | **$134.69** | **+$11.48** |

**Component lines:**

| Part | JLCPCB part | Qty bought | Cost |
| --- | --- | --- | --- |
| C1/C2 | C88807 | 24 | $1.28 |
| D1-D6 | C331033 | 61 | $3.34 |
| D7-D12 | C6138614 | 60 | $9.13 |
| D13 | C85160 | 15 | $0.59 |
| J2 | C5246813 | 10 | $7.47 |
| R1 | C119150 | 15 | $0.16 |
| R2 | C1375039 | 11 | $0.21 |
| R3 | C18724297 | 12 | $0.14 |
| R4 | C18724310 | 12 | $0.13 |
| R5/R6 | C27834 | 30 | $0.08 |
| U1 | C424093 | 10 | $6.49 |

Build time: PCB 24 hours, assembly 4-5 days. Weight 1.41 kg. Coupons offered: "Save $20.00" and "Save $15.00" (not applied).

**Landed (estimate)**, with the same assumptions as the combined board's `../../../combined/fab/quote.md`:
- Shipping about $38 (UPS Express Saver DDP, interpolated for 1.41 kg).
- Duty at JLCPCB's flat 35 % (DDP): $47.14.
- Texas tax at 8.25 % on goods and shipping: $14.25.
- **Total $234.08, $23.41 a board** ($274.08 with the model's $40 brokerage).
- SW1 from Mouser, fitted by hand ($4.39 each, $47.52 for 10 with tax): **$28.16 a board**, or $32.16 with brokerage.

The cell (BT1) is not included. For comparison, the combined board came to $28.80 a board with J1 and SW1. The USB-C board costs about $1.65 a board more from JLCPCB. J1 no longer has to be bought and soldered by hand, so all in it comes to $0.64 a board less.
