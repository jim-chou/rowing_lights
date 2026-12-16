# Responses to Antigravity's reviews of updatedSimple

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-15 | [bowstern_smt production review](#2026-12-15-bowstern-production-review) | AG-183 to AG-195 | `63a10ba` |
| 2026-12-14 | [bowstern_smt white LEDs](#2026-12-14-bowstern-white-leds) | AG-176 to AG-182 | `6e783c5` |
| 2026-12-14 | [bowstern_smt red/green LED balance](#2026-12-14-bowstern-red-green-balance) | AG-169 to AG-175 | `253f42f` |
| 2026-12-14 | [updatedSimple second independent review](#2026-12-14-updatedsimple-second-independent-review) | AG-155 to AG-168 | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [updatedSimple independent review](#2026-12-14-updatedsimple-independent-review) | AG-116 to AG-129 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |
| 2026-12-13 | [updatedSimple battery and LED placement](#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | `a9b8e08`, then `0768ea4` |

---

<a id="2026-12-15-bowstern-production-review"></a>

## 2026-12-15: bowstern_smt production review (AG-183 to AG-195)

Claude's check of the 13 findings in [Antigravity's review](antigravity_review.md#2026-12-15-bowstern-production-review) (Gemini 4 Carbon, medium effort), made on 2026-12-15 against `63a10ba` (the review itself was filed in `d63542a`). Read for the check: 3PEAK's TPB4056B datasheet (Rev. A.4) and Comchip's CDBA540-HF datasheet (RevC), graph included; DigiKey's live data for all 19 lines of `fab/bom.csv`. The board, gerbers and `cpl.csv` were measured with `pcbnew` on a copy, and ERC and DRC run again. LED currents were worked out with the curves in `sim/runtime_model.py` 0.13.0. Nothing was measured on hardware, and the design was not changed.

### Summary

- **10 right, 3 partly right, 0 not shown, 0 wrong.** Six of the 13 were wholly or mostly on record already (AG-184, 188, 190, 191, 193, 195).
- **The verdict stands, but not for the reasons given.** The board is not ready for a production run because none has been built and the fit is not measured. Of the three "blockers", one is a misread datasheet figure (AG-183), one is a check already written into the quote (AG-184), and one mixes known first-board tests with a small clash of optional screws (AG-185).
- **AG-183, its headline, does not happen as described.** 4.55 V is the bottom of the charger's specified operating range, not its lockout. The lockout is 3.7 V rising (3.5 to 3.9) with 120 to 280 mV of hysteresis, about half a volt below the voltage the review works out. The charge slows on a weak supply, as with the TP4056 (UR-14).
- **Do not apply AG-185's fix as written.** Moving J4 1.5 mm toward the LEDs puts its pin 3 pad (VBOW) on D27's cathode pad (VRED), which shorts out D27.
- **New and useful:** the 5.1 kohm resistor in the US list is out of stock in small quantities (AG-187); M3 nuts do not clear the stern jumper cap (AG-185); solder paste is plotted on 30 unfitted parts (AG-186); the sealed switch is not in the US list (AG-189); a stale line in `3dmodels/SOURCES.md` (AG-194).
- **What it missed:** the US list's charger allows -6 V on BAT and has reverse-battery protection, so the reversed-cell worry about U1 (UR-9) applies to the JLCPCB build only. The review read that datasheet for AG-183, yet gives -0.3 V for U1 in AG-190 without saying so.

### Findings

| Finding | Verdict | Why | Done |
| --- | --- | --- | --- |
| AG-183 US charger's 4.55 V minimum against D53's drop | **Partly right**; not critical | True: at 1 A, D53 drops about 0.43 V (Comchip's graph; 0.55 V is its maximum at 5 A), so with 4.75 to 4.85 V at J2 the charger sees 4.32 to 4.42 V, below the 4.55 V at which its figures are specified. Wrong: "UVLO hiccup" or refusal to charge. UVLO is 3.5 / 3.7 / 3.9 V rising, hysteresis 120 / 200 / 280 mV, so the highest falling threshold is 3.78 V. The current also limits itself first: with the 650 mohm pass transistor, the full 1 A ends at about 3.92 V on the BAT pin with 5.0 V at J2, 3.77 V with 4.85 V and 3.67 V with 4.75 V, then falls, and D53's drop with it. That is the TP4056's behaviour (about 600 mohm), already in UR-14. Neither proposed change is needed for this; a 0 ohm link for D53 is safe only while J1 and J3 stay unfitted | UR-17: test the US charger with UR-14's measurements |
| AG-184 Moved LEDs not previewed; white's direction not drawn | **Right** (known, UX-19, UX-20) | `fab/quote.md` says both, and asks for "Confirm Parts Placement: Yes". All 48 rows of `cpl.csv` match the board to 0.003 mm and are on the right side. The polarity note it proposes is correct (greens and whites: large pad cathode; reds: large pad anode). A step to do at order time, not a fault | None now |
| AG-185 No prototype; tight fit; holder screws foul J4 and the QR code | **Partly right** | Fit and prototypes: known (UR-1, UR-3, UX-7). New and real: the holder's upper hole (133.5, 87.095) is 2.69 mm from the stern jumper cap's edge (nominal 5.08 mm cap), and an M3 nut is 2.75 mm to its flats and 3.18 mm to its corners, a pan head about 2.8 mm. In the bow setting the cap is 5.23 mm away. Corrections: J4's own body is 2.85 mm away, not 2.69, so a nut with a flat toward it just clears; DRC did not miss this "because" of the courtyard, as no courtyard shows a nut, though J4's courtyard does leave out the body and pins. At the lower hole a nut's corner covers at most 0.6 mm of the QR code's edge. **The fix is wrong:** J4.3's pad (x 123.95 to 124.97) moved 1.5 mm reaches x 122.45, over D27.1 (VRED, to x 122.50, y 94.75 to 97.25). About 1.2 mm is the most that keeps 0.2 mm. No screws are in either parts list, so nothing clashes as listed; M2.5 nuts (2.89 mm to the corners) fit if turned, small round ones always | UR-18 |
| AG-186 Solder paste on 30 unfitted parts | **Right**; minor | Counted in `gerbers.zip`: 132 and 48 flashes; all 24 DNP LEDs have paste, and J3, D52, D54, R13, R14, R16, which are unfitted but not marked DNP (nor is J1). It matters only if a stencil is cut from these files: solder lumps on bare pads. J3's bare pads hang on D54, also unfitted, so a bridge there does nothing. How JLCPCB trims its stencil was not checked. Keep the paste if the spare LED places may be used | UR-19 |
| AG-187 5.1 kohm resistor out of stock at DigiKey | **Right** | DigiKey 2026-12-15: 0 in cut tape, Digi-Reel and 5,000 reel, 24 weeks; the 1,090,000 shown are a reseller's 30,000-piece reels. All the other 18 lines have stock (the list has 19, not the review's 20). RMCF0805FT5K10 (98,698) and CRCW08055K10FKEA (130,829) are right: 5.1 kohm 1 % 0805. The list was in stock by its note earlier the same day, or that check read the total | UR-20: replaced by the Stackpole part 2026-12-15 |
| AG-188 Open 1.6 mm hole under U1 in reflow | **Right**, suspected only (known AG-119, AG-158, UX-7) | Footprint as described; 2.01 of 7.13 mm2 is 28 %. `RowKraft.pretty` does hold an ESOP-8 without the hole, but that footprint has no thermal vias either: they would have to be added | None now: inspect and top up on the first boards |
| AG-189 Unsealed switch, live J4, no coating | **Right** | DigiKey: V-154-1C25 is IP40, 291 in stock; D2VW-5L3-1HS is IP67, 2,128 in stock, $4.96 at 10 against $4.06, same 18.7 mm operating position. Not all new: the schematic's note and SW1's Alternate field already offer the D2VW. But `fab/bom.csv` does not, and the README's first aim is a water-resistant switch. The D2VW is wired by its COM and NO terminals. VSW on J4 is behind F1 | UR-21: the sealed switch is in the US list since 2026-12-15 (user); no conformal coating of the board (user); the switch terminals are still to be coated by hand |
| AG-190 Reversed cell; no temperature cut-off | **Partly right** (known UR-9, UX-11) | Right for the JLCPCB build's TP4056 (-0.3 V). Wrong for the US build it also covers: TPB4056B's BAT is rated -6 to +6 V, and below -0.1 V its reverse protection limits the pin's leakage to 100 uA. D26 and F1 still need the test on both. TEMP on GND: known, "charge indoors" in the README. A P-FET is a redesign, not shown to be needed | UR-9 amended |
| AG-191 COLREG limits, warm red/green ratio, 6.6 h aged | **Right** (known UR-2, UR-8, UX-17) | All in the README and the report. Its stacked case was worked out again: batch 0.10 V low and one red 0.20 V lower still, 4.2 V: 169.8 mA in that LED (200 allowed) and 0.58 W in R2 or R7 (0.75 W). White, stacked the same way with a 0.15 V low batch: 77 mA of 150 | None |
| AG-192 No fiducials | **Right**; suggestion | None on the board. JLCPCB's rails carry its own. That US assemblers "require" three a side is too general: ask the one chosen | UR-22 |
| AG-193 Missing part fields, MPN column, `board.json` entry | **Right** (mostly known, UR-16) | 14 of 81 symbols have LCSC and MPN; `fab/jlcpcb/bom.csv` has no MPN column, which `JLCPCB_QUOTES.md` asks for; `board.json` names only the JLCPCB list. UR-16 still said this board has no `fab/bom.csv`: it has had one since UX-19 | UR-16 amended |
| AG-194 SPICE models not assigned; stale 3D-model note | **Right** | Only D52 to D55 have models. The LED models exist and `models/SOURCES.md` says they are not assigned yet. `3dmodels/SOURCES.md` line 6 still gives D1-D6 as the fitted greens: reversed by UX-20 | UR-15 amended; line corrected 2026-12-15 |
| AG-195 DRC errors from J1 under SW1; Konnect's false alarms | **Right** (known baseline) | Run again: 6 `pth_inside_courtyard`, 2 `silk_edge_clearance`, 1 `lib_footprint_mismatch`, 1 parity warning; ERC 0. With J1 removed on a copy all nine go, but its tracks then leave 2 `track_dangling` warnings, and SW1's parity warning has nothing to do with J1. The 24 "0.00 mm" pairs are LEDs back to back on the two faces | None |

### Request

The user asked: "evaluate latest antigravity review of bowstern_smt".

---

<a id="2026-12-14-bowstern-white-leds"></a>

## 2026-12-14: bowstern_smt white LEDs (AG-176 to AG-182)

Claude's check of the 7 findings in [Antigravity's review](antigravity_review.md#2026-12-14-bowstern-white-leds) (Gemini 4 Neon, medium effort), made on 2026-12-14 against `6e783c5`. W-n in the prompt is AG-(175 + n). Read for the check: the present white's datasheet (version 1.8, 2021-08-27) and Lumileds' DS216 (edition 2018-10-19), graphs included, in LCSC's viewer; Mouser's and JLCPCB's live pages. Digi-Key's pages would not load. The newer DS216 (2023) could not be opened. Options were run with `sim/runtime_model.py` 0.11.0. Nothing was measured on hardware, and the board was not changed.

### Summary

- **6 right, 1 partly right, 0 not shown, 0 wrong.** Its main point holds: this light needs far fewer than 24 whites. Claude's own calculation, made before the review was read, gave the same present figure (35.4 cd a face over 6 h) and the same flat curve of light against count.
- **The LED it recommends is real, better and in stock in the USA.** Lumileds L128-4070HA35000H1: 39.8 lm and 2.71 V at 65 mA, 113,968 at Mouser, $0.18 each, $0.122 at 10, $0.085 at 100. Large pad the cathode, as `LED_PLCC_2835`. Not at JLCPCB (live search: nothing found), so it must be consigned or fitted by hand.
- **Its guessed voltage curve was close, on the safe side for run time.** On the datasheet's graph its 12 LEDs on 7.5 ohm run 7.4 h (6.3 aged), not 7.1 (6.0), at 45.9 cd, not 47.0.
- **"12 LEDs is the peak of the curve" is an effect of the resistor steps.** With the exact resistor for the same hours, 24 to 8 of these LEDs give the same light within 1 %.
- **What it missed:** the direct successor of the present white is in stock in the USA: ams OSRAM GW JTLPS3.EM-KLKN-XX37-1, 3000 K, 68-80 lm and 2.96 V at 150 mA, 63,977 at Mouser, $0.15 each, $0.058 at 10. Also not at JLCPCB.
- **Colour margin it understated:** 4000 K lies inside the COLREG white region over its whole ANSI bin by only 0.0015, and the maker's tolerance on x and y is 0.007; the 3000 K white has 0.0077. The 3000 K version of the Lumileds is only sold 120,000 at a time at Mouser.

### Eight hours on an aged cell

The user changed the target to 8 hours on a cell at 85 % of its capacity after the review was started. Standard resistors; light is one face on the aged cell, the mean over 8 hours.

| White LEDs | Ohm per bank | Hours aged (new) | Mean over 8 h | Cell, full | Hours aged if the LEDs are 0.10 V low |
| --- | --- | --- | --- | --- | --- |
| **24 OSRAM JTLPS1 (the board)** | 10 | 8.4 (9.9) | 31.2 cd | 499 mA | 7.6 |
| 8 OSRAM JTLPS1 | 8.2 | 8.4 (9.8) | 30.1 cd | 530 mA | 7.4 |
| 8 OSRAM JTLPS3 (guessed graphs) | 9.1 | 8.1 (9.6) | 29.6 cd | 520 mA | 7.3 |
| **8 Lumileds HE 4000 K** | **10** | **8.2 (9.7)** | **32.9 cd** | **511 mA** | **7.4** |
| 8 Lumileds HE 4000 K | 11 | 8.9 (10.5) | 31.5 cd | 473 mA | 8.0 |
| 12 Lumileds HE 4000 K | 11 | 8.6 (10.2) | 32.3 cd | 484 mA | 7.8 |

Eight Lumileds on the 10 ohm resistors already fitted need no value changed: D29, D32, D35, D38 on the USB face and D41, D44, D47, D50 on the battery face, two on each bank, 21.3 mm apart. One LED 0.10 V below its bank takes at most 130 mA of its 240. How even the tube looks with 21.3 mm between LEDs has not been worked out.

### Findings

| Finding | Verdict | Why | Done |
| --- | --- | --- | --- |
| AG-176 White's light overstated at low current | **Right** | The graph gives about 0.155 of the 150 mA flux at 20 mA; the model had 0.18. The present setting starts at 46 cd a face, not 54, and gives 23 cd at 8 h, not 29 | `runtime_model.py` 0.11.0 uses the graph |
| AG-177 White rated 250 mA, not 150 | **Right** | Datasheet page 3: 10 to 250 mA; 150 mA is the test current | Corrected in the model |
| AG-178 `i_led()` stops at 200 mA | **Right** | Known from AG-175. No setting here comes near it | Noted |
| AG-179 Present white not stocked in the USA | **Partly right** | Mouser lists GW JTLPS1.EM-KKLL-XX57-1 as obsolete and not sold. The claim that Digi-Key still has the -150-R33 version could not be checked, and the review missed the JTLPS3 successor | In UX-18 |
| AG-180 Equal banks need a multiple of 4 | **Right** | Netlist: WHT_A to WHT_D, six LEDs each, two banks a face | In UX-18 |
| AG-181 6500 K outside the COLREG white, 2700-5700 K inside | **Right** | Worked out again for 3000 and 4000 K (0.0077 and 0.0015); it left out the maker's tolerance, as above | In UX-18 |
| AG-182 Recommended LED not at JLCPCB | **Right** | Live search: nothing found | In UX-18 |

### Request

The user asked: "run ag-n to optimize bowstern_smt design white leds - maximize brightness and reduce led count while maintaining 6 hour limit. review led selection and only use parts available in us". Later: "recalculate for 8 hours on aged cell".

---

<a id="2026-12-14-bowstern-red-green-balance"></a>

## 2026-12-14: bowstern_smt red/green LED balance (AG-169 to AG-175)

Claude's check of the 7 findings in [Antigravity's review](antigravity_review.md#2026-12-14-bowstern-red-green-balance) (Gemini 4 Neon, medium effort), made on 2026-12-14 against `253f42f`. L-n in the prompt is AG-(168 + n). Both OSRAM datasheets (version 1.3, 2020-09-02) were read in LCSC's viewer, graphs included. Options were run again with `sim/runtime_model.py` 0.9.0, which now has the OSRAM green's own curve. Stock was read on the live Mouser and JLCPCB pages; Digi-Key's pages would not load. Nothing was measured on hardware, and the board was not changed.

### Summary

- **6 right, 1 partly right, 0 not shown, 0 wrong.** The present board does not meet "red always brighter than green", and the LED pair the review recommends is the right one. Claude's own search, made before the review was read, came to the same pair.
- **Its resistor values do not hold.** It could not see the green's voltage graph and assumed about 2.61 V at 10 mA; the datasheet's graph shows 2.30 V. The green then takes more current than the review worked out. Its recommended 5.6 / 39 ohm with the M7 gives red 0.80-1.16 of green, not 1.12-1.48, and its 5.6 / 47 ohm gives 0.95-1.38.
- **What it missed: D27.** With this green, the M7's 0.75 V drop makes red fade faster than green. An SS54 (already on the parts list) makes them fade together, and its smaller drop leaves room for 10 ohm red resistors, also already on the list.
- **Its useful warning:** red loses more light than green when warm (its section 6, item 3). The datasheets bear it out: at a 45 C chip red gives about 82 % and green 97 %; at 60 C, 70 % and 94 %. So the balance has to be set with red clearly ahead when cold.

### Findings

| Finding | Verdict | Why | Done |
| --- | --- | --- | --- |
| AG-169 Red dimmer than green all the way | **Partly right** | The fault is real and on record (UR-13): 0.66 falling to 0.55. The fix's figures are wrong, as above | Proposal with other values (UX-17) |
| AG-170 Present LEDs not sold in the USA | **Right** | Neither TUOZHAN nor TOGIALED was found at a US distributor. The OSRAM pair was seen in stock at Mouser under the same part numbers: red 43,425, green 29,559, $0.33 each, $0.16 at 100 | UX-17 |
| AG-171 Aged cell misses 8 h | **Right** | 7.3 h (UR-13). Its own option gives 9.5 / 8.1 h on the datasheet curve, not 9.9 / 8.4 | UX-17 |
| AG-172 Red sharing past 150 mA, limits stacked | **Right** | Agrees with UR-8. OSRAM's red is rated 200 mA; with 10 ohm, one LED 0.10 V low takes 89 mA and 0.20 V low 122 mA | UX-17 |
| AG-173 No fixed resistors cover every bin and stay balanced | **Right** | Flux groups alone move the ratio by 0.63 to 1.6 times. Its fix, trimming R1 and R8 once per batch, is the practical one | In UX-17 |
| AG-174 525 nm green outside COLREG | **Right** | Known. At low current this green is 6 to 8 nm longer still. The 495 nm SYNIOS it names (C45579806) was seen at Mouser (4,650, $0.52); JLCPCB's page showed no stock figure. It needs a new footprint; its data were not checked | Noted in the README |
| AG-175 Model: flux typical, 200 mA clamp, J4 labels | **Right** | Red's typical is 24.1 lm against the 27.75 used (green 67.7 against 80, so the ratio hardly moves). The clamp does not bite at these currents | J4 labels corrected in `runtime_model.py`; the rest noted |

### Request

The user asked: "have ag-n review bowstern_smt red/green led design and optimize it for red/green balance. Red should always be brighter than green. Prefer to last 8 hours, no shorter than 6. Review led options at jlcpcb, check that recommended ones are available in USA." Later: "can resistors be changed so it's closer to a 1/1 ratio, with red higher".

---

<a id="2026-12-14-updatedsimple-second-independent-review"></a>

## 2026-12-14: updatedSimple second independent review (AG-155 to AG-168)

Finding numbers: the review's U-1 to U-14 are filed as AG-155 to AG-168 (U-n = AG-(154 + n)).

Claude's check of the 14 findings in [Antigravity's review](antigravity_review.md#2026-12-14-updatedsimple-second-independent-review) (Gemini 4 Neon, medium effort), made on 2026-12-14 against `b0237db` on `netlabel-versions`, the commit reviewed. Nothing in the repository was changed. Every file, line and figure the review cites was opened again: the three `kicad/netlist.md` files, `board.json`, `design.json`, the README, `REVIEWS.md`, each board's `fab/jlcpcb/` files and `quote.md`, the U1 footprint in `RowKraft.pretty`, and `sim/results_runtime.json`, `smt_variant.json` and `runtime_model.py`. The three boards were read with KiCad 10's `pcbnew` on copies in the scratch folder: D55's, D53's and D26's pads, nets and cathode marks, U1's pad 9, and the places of BT1, U1, SW1 and D13. DRC and ERC are this morning's reports in the evidence folder. LED currents with one LED out of step in a bank were worked out by importing `runtime_model.py`'s own curves and solver; it gives the model's figures (884 mA, 27.2 and 35.8 mA a green, and 580 mA) before anything is varied. D53's effect on charging was worked out with a short charge model: cell open-circuit voltage from the model's curve, 0.2 ohm from the BAT pin to the cell, the TP4056's pass transistor taken as 0.6 ohm, and SS54 at 0.40 to 0.45 V at 1 A. The model has no heat and no cell polarisation, so it gives about 3.5 h to full where the README gives about 5; use its times as ratios. TP4056 figures: UVLO 3.8 V typical (3.6 to 4.0 V in one maker's sheet, 3.7 to 3.9 V in another), hysteresis 150 to 250 mV, and VCC-to-BAT lockout 100 mV rising and 30 mV falling. These come from other makers' TP4056 sheets found by a web search, since Top Power's C16581 sheet would not load. No TP4056 sheet gives the pass transistor's resistance or a dropout figure. The 0.6 ohm is the LTC4054's typical value (the TP4056 copies that part); the review assumed the same. The RowKraft comparison is from `designs/RowKraft/README.md` and its photographs' notes. Nothing was measured on hardware and nothing was downloaded.

Another session changed the working tree while this check ran (uncommitted, not part of `b0237db`). It recorded a check of `bow_smt`'s placement preview made later on 2026-12-14, in `bow_smt/fab/quote.md`, `bow_smt/board.json`, `design.json`, the README and UX-6. AG-157 is judged on the commit, with that later check noted.

### Summary

- **The review holds up well: 12 right, 1 partly right, 0 not shown, 1 wrong.** Ten of the 14 were already on record (UR-1, UR-3, UR-6, UR-8, UR-9, UR-13, UX-6, UX-7, UX-11, AG-119, AG-129). The new real items are AG-159 (D53's headroom), AG-165 (stale text after the 2026-12-14 changes), part of AG-167 (no base parts list on the two surface-mount boards) and AG-168 (resistor power in the results file).
- **AG-159 is the useful one, but the reason is not the one the review gives.** The review says D53 makes the TP4056 chatter at its UVLO limit. That was not shown: at 1 A the charger's current limits itself before VCC gets near UVLO. What is wrong is UX-15's claim that 0.35 V of headroom "ends the charge a little sooner in constant voltage". At 0.6 ohm, 0.35 V carries only about 0.58 A. With 5.0 V at J2, the current starts to fall below 1 A once the cell reaches about 3.75 V, still in constant current. Full 1 A all the way to 4.2 V needs about 5.2 to 5.25 V at J2. In this model a full charge takes 4 to 7 % longer at 5.0 V at the socket, 11 to 16 % longer at 4.9 V, 32 to 44 % longer at 4.75 V, and about twice as long at 4.6 V. Nothing is damaged. "High" is overstated: it is a charge-time item, and D53 also takes about 0.45 W off U1, which works against thermal throttling.
- **Wrong: AG-164.** D55's symbol is KiCad's own unidirectional SMAJ5.0A, drawn as one diode with its cathode bar on pin 1. Only the pin names are "A1" and "A2". Pin 1 is on VBUS, pad 1 of `D_SMA` is the cathode, and the silkscreen's closed end is at pad 1 on all three boards. The cathode is on VBUS, as it should be, and JLCPCB's preview agreed.
- **Of the six "High" ratings, AG-159 and AG-155 are overstated.** AG-157 (placement preview) and AG-160 (holder fit) are fair as checks to make before ordering. AG-156 (`bowstern_smt` bow balance) rests on a green curve that has not been measured. AG-158 (solder hole) is a fair concern but was suspected only.
- **Shared with the real RowKraft board** (in use for over ten years): bare LEDs in a frosted tube with no optical study (AG-162); no charge temperature cut-off, and charging with the switch on never ending (AG-163); six LEDs in parallel on one resistor (AG-161, at a third to half of their rating there); and the USB-B socket's pins under the switch (AG-166). The real board has none of these: a holder, a reversible cell, D53, D55, the TP4056, the solder hole, the mode jumpers.
- **What the review missed:** AG-158 also applies to `bow`'s JLCPCB build, which reflows U1 with paste over the same hole. In `bow/board.json` the description's list of surface-mount parts lacks F1 (1812), D52 to D55 and R13 to R16. `REVIEWS.md` line 12 still says "UR-1 to UR-5 so far", and its State cell (line 19) repeats the review list twice. RowKraft's `combined_usbc` README makes the same headroom claim for its own per-socket diodes (line 36). At 0.5 A it matters less there; that is for RowKraft's record.

### What to do next

1. Correct UX-15 and README line 28 (headroom): with D53 the full 1 A lasts to the end of constant current only with about 5.2 V or more at J2. On a 5.0 V source the current starts to fall at about 3.75 V on the cell and the charge takes a little longer. Measure VBUS_J2, VCC, VBAT and the current on the first board with a 5 V adapter and with a weak port or long cable. Whether a lower-drop diode or an ideal diode is worth it is for the user to decide (UR-14).
2. Make the doc fixes listed under AG-165 and in the proposed rows (README, `design.json`, the three `board.json` files, `REVIEWS.md`).
3. Add "OFF TO CHARGE" by SW1 at the next board change, as UR-6 says; two board changes have gone by without it.
4. Add a base `fab/bom.csv` to `bow_smt` and `bowstern_smt` (every schematic part, with BT1, SW1 and the jumper caps), as `designs/README.md` asks of every board, and a `builds` block on `bow_smt`. Fill in the LCSC and MPN fields when the schematics are next opened (AG-129).
5. In `runtime_model.py`, report the mode resistors' own dissipation (R9, R10) next to the per-bank figure, and add the single-LED check UR-8 already asks for.
6. Unchanged, before ordering: the holder's fit with the cell (UR-1, UR-3); on the first boards, the reverse-cell test (UR-9), the solder hole (AG-119), the green's curve (UR-7, UR-13) and the 4-hour mode's heat.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-155 Reversed cell: BAT below -0.3 V; D26 against F1 | **Right** (known UR-9, UX-7); severity overstated | Netlists, all three: BT1.1 to F1 to VBAT; D26 (K on VBAT, A on GND) and U1.5 are after the fuse, so BAT sits at minus D26's drop. SS54 (MDD) is 0.55 V maximum at 5 A, so -0.55 V at 5 A and about -0.65 to -0.75 V at 10 A; the review's -0.85 V is the high end. D26 at 5 to 7 A is 2.8 to 4.5 W for the seconds F1 takes: as UX-7 says. The review's 3.0 to 3.5 A case, a half-charged cell leaving F1 between hold and trip, is unlikely: a reversed cell at 3.6 V into 0.13 to 0.30 ohm drives about 10 to 25 A whatever its charge. Damage to U1 is still not shown (UR-9). Not shared with RowKraft, whose pouch cell is soldered in | None beyond UR-9 (reverse-cell test on a sacrificial board) |
| AG-156 `bowstern_smt` bow: 7.3 h aged, red 0.57 to 0.66 of green | **Right** (known UR-13) | `results_runtime.json`, `bowstern_bow`: 580 mA, 8.6 h, 7.3 h aged, red/green 0.66 at the start and 0.57 at 8 h, 5.7 and 10.0 cd at 8 h: all as quoted. The figures rest on a green curve anchored at the datasheet, not measured (UR-7), which is why UR-13 said to measure first. "High" fits only if this board is built as a bow light before the green is measured | None beyond UR-13 |
| AG-157 Placement rows not seen in a preview: D13 and `bow_smt`'s LEDs, J4, J5 | **Right** at `b0237db` (known UX-6) | At the commit: `bow_smt/fab/quote.md` line 9 lists the turned greens, D20 to D25, J4, J5, R9 and R10 as not looked at. D13 (0805, C2296, rotation 90) had been seen in no preview, and `bowstern_smt`'s quote says D13 "was not looked at closely". Since the commit (uncommitted): `bow_smt`'s preview has been checked: both red columns, both green columns, D13, J4, J5, R9 and R10 right, no row changed. `bowstern_smt`'s D13 has the same part and the same row (138.65, -55.00, 90), so that check covers it too | None; the working-tree update to UX-6 settles it once committed |
| AG-158 U1's 1.6 mm open hole under pasted pad, in reflow | **Right** (known AG-119, UX-11); suspected only | Footprint: pad 9 is a 2.3 x 3.1 mm pad with paste plus a 2.3 mm through-hole pad, 1.6 mm drill, open in both masks; the same on all three boards (`pcbnew`). Missed by the review: `bow`'s JLCPCB build places and reflows U1 too (`bow/fab/jlcpcb/bom.csv`), so it applies there as well. AG-119 found the solder left marginal, not hopeless, and the hole lets the joint be checked and topped up from the battery face. The 145 C regulation figure was not checked. D53 now takes about 0.45 W off U1 at 1 A | None now (AG-119). Ask JLCPCB at order time; inspect and top up on the first boards. If they object, drop the paste over the hole |
| AG-159 D53 cuts U1's VCC headroom | **Partly right**; severity overstated | The loss of headroom is real and UX-15 understates it; the UVLO chatter is not shown. Headroom: VCC = V(J2) - V_F. At 1 A the charger needs VCC - BAT of about 0.6 V (0.6 ohm, assumed). So full 1 A up to BAT = 4.2 V needs about 4.2 + 0.6 + 0.40 to 0.45 = **5.2 to 5.25 V at J2 under load**; below that the current falls before constant voltage. Charge model, time to 98 % against no diode: 5.0 V at J2, taper from cell 3.75 to 3.80 V, +4 to 7 %; 4.9 V, +11 to 16 %; 4.75 V, from 3.50 to 3.55 V, +32 to 44 %; 4.6 V, about x2; 4.4 V, 90 % not reached in about 10 h. Without D53 the current falls below 4.8 V at J2. UVLO: the current limits itself, so VCC stays about 4.0 V even at 4.4 V at J2, against a falling threshold of about 3.6 V (3.85 V at the worst of one maker's figures): no chatter. The review's 3.95 V assumes 1 A flows at a cell voltage where it cannot. Only near the end of charge, on a source at about 4.45 V or less at J2, could VCC - BAT reach the 30 mV sleep threshold and the charger start and stop. Not shown. Heat: D53 moves about 0.45 W out of U1 (in the model, U1's peak falls from 2.05 to 1.6 W at 5.0 V), so the 145 C throttling the README expects sets in later. All three boards are the same (D53 to VBUS, U1.4 and U1.8). Not shared with the real RowKraft board, which feeds its MCP73831 at 0.5 A straight from the socket | Correct UX-15 and README line 28. Measure on the first board with a 5 V adapter and a weak or long-cable source. User to decide whether to fit a lower-drop diode. Record UR-14 |
| AG-160 Holder close to the tube wall; cavity length unknown | **Right** (known UR-1, UR-3, AG-50) | BT1 at x 133.5 on all three boards (`pcbnew`), board 100 to 155. Outer wall 16.45 mm off the axis (17.10 mm with side play). Wall at sqrt(28.15^2 - x^2) = 22.84 and 22.36 mm against 22.1 mm (21.3 + 0.8): 0.74 and 0.26 mm vertically, which is UR-1's 0.60 and 0.21 mm measured radially. The 19.0 mm stand-in model and the undimensioned cavity are in README lines 15 and 138. Not shared with RowKraft (pouch cell) | None beyond UR-1 and UR-3: measure a holder with the cell before ordering |
| AG-161 `bow_smt` 4-hour heat; current sharing among greens | **Right** (known UX-10, UR-8) | `smt_4h`: 884 mA at 3.84 V, 3.4 W at VSW, about 3.7 W in the tube with the cell and fuse: as the README says, not simulated. Sharing, from the model's own curves (green about 9 ohm dynamic at 30 mA), one green out of six lower by 0.15 / 0.20 V on a full cell: typical batch 42 / 47 mA at 0.38 ohm source and 47 / 52 mA at 0.15 ohm. Low (2.8 V) batch: 52 / 57 mA and 57 / **63** mA. So it passes 60 mA only with a low batch, one LED 0.2 V lower still, and a low-resistance cell, all on a full cell. The review's "can hog more than 55 to 60 mA" is that stacked case. The 8-hour mode stays under 36 mA. Parallel LEDs on one resistor are what the real RowKraft board does, at 11 to 23 mA on 50 mA parts | Measure the greens' sharing and the closed-tube heat on the first board (UR-8, UX-10); add the single-LED check to the model |
| AG-162 No optics study; green outside COLREG; low stern-board red | **Right** (known UR-2, UX-10, AG-124) | No `optics` block in any `board.json`. The README says the intensities are bare on-axis sums (line 36) and the green about 525 nm is outside COLREG (line 66). Red 5.7 cd at 8 h / 3 = 1.9 cd dead ahead uses d18650's ratio, as the review says. Shared with the real RowKraft board: bare LEDs, no baffles, frosted tube, never studied optically | None; measure in a tube on the first board |
| AG-163 No charge temperature cut-off; charging with SW1 on | **Right** (known UX-11, AG-123, UR-6) | U1.1 (TEMP) is on GND on all three netlists. SW1 hangs on VBAT after U1.5, so the 409 to 884 mA LED load keeps the charge from ending (UR-6). The new fact: no "OFF TO CHARGE" text on any board. The only charge text is "On: Charging" / "Off: Complete" (`pcbnew`), although UR-6 said "at the next board change" and `f4f0f85` and `6e05e8f` both changed the boards. Shared with the real RowKraft board: its MCP73831 has no temperature input and its LEDs also hang on the cell; ten years of use say neither is a practical danger | Add the silkscreen note at the next board change (UR-6) |
| AG-164 D55 on a bidirectional symbol | **Wrong** | Schematic, all three: `lib_id "Diode:SMAJ5.0A"`, KiCad's own unidirectional TVS (description "400W unidirectional..."). The graphic is one triangle pointing to a bar at pin 1. Only the pin names, "A1" and "A2", come from KiCad's TVS template. Netlists: D55.1 on VBUS, D55.2 on GND. Boards (`pcbnew`): `D_SMA` pad 1 on /VBUS, the silkscreen's closed end at pad 1, the cathode. JLCPCB's preview showed the cathode band on VBUS (`bow/fab/quote.md`). So the cathode is on the right net and the symbol shows the polarity | None |
| AG-165 Stale text after the 2026-12-14 changes | **Right** | Each one confirmed at `b0237db`: README line 137 ("No TVS diode on VBUS"); README line 85 (530 mA, against 580 mA on line 46 and in the results); README lines 121 and 125 and `design.json` line 6 (9.3 / 17.6 cd, 10.9 / 5.4 h, against 9.4 / 18.0 cd and 10.8 / 5.5 h; the `design.json` sentence is dated 2026-12-13 but nothing later updates it); `bow_smt/board.json` description (1206, green 1.5 ohm, R10 3.9 ohm, 5.4 / 10.9 h); `bowstern_smt/board.json` builds description ("63 placed parts, 15 part numbers", against 66 rows in `cpl.csv` and 16 BOM lines); `bow/board.json` builds note ("MF-R185 fuse"); `REVIEWS.md` UX-7 (no TVS, MF-R185), the Simulations row (line 78) and the blank Commits cell (line 96). Also missed: `bow/board.json` description's list of surface-mount parts; `REVIEWS.md` line 12 ("UR-1 to UR-5 so far") and the doubled review list in line 19 | Doc fixes. Record UR-15 |
| AG-166 `bow`: D13's leads under SW1 | **Right** (known AG-59, AG-128) | `bow_drc.rpt`: `pth_inside_courtyard` for D13 pads 1 (/CHG_A) and 2 (/VBUS) at (138.65, 56.27) and (138.65, 53.73), inside SW1's courtyard; 8 such errors on `bow`, 6 on the surface-mount boards, all accepted. The real RowKraft board has its USB-B socket's pins under the same switch base (RR-4) and has been fitted that way for years | None; trim the leads flush (as AG-59) |
| AG-167 LCSC/MPN fields missing; no base `fab/bom.csv` on the surface-mount boards; no `builds` on `bow_smt` | **Right** (fields known AG-129) | Netlists, all three: only D52 to D55, J1 to J3, R5, R6, R13 to R16 and SW1 carry LCSC/MPN. `bow_smt/fab` and `bowstern_smt/fab` have no `bom.csv`, only `fab/jlcpcb/bom.csv`. `designs/README.md` ("Variants") says the board's own `fab/bom.csv` is the base build and matches the schematic; without it, `bom.csv` cannot be checked against fields that are not there (AGENTS.md, "JLCPCB quotes"). `bow_smt/board.json` has no `builds` block | Add the two base parts lists and `bow_smt`'s `builds`; fill in the fields at the next schematic edit. Record UR-16 |
| AG-168 Resistor power in `results_runtime.json` is per bank in effect; SPICE models not assigned | **Right** (info) | `runtime_model.py` lines 194 to 195 use the effective bank resistance. `smt`: red (0.144 A)^2 x 9.3 = 0.19 W, green 0.10 W, a power no single part takes: R2 0.08 W and R9 (both banks, 0.29 A) 0.22 W; R1 0.04 W and R10 0.12 W. The sums agree (0.39 W red). The README (line 63) has the right per-part figures. SPICE: README line 105, known | Model note or split figures (UR-15) |

### Where Claude disagrees with the review's verdicts on earlier items

- **Fixes the review verified (UR-7, UR-10, UR-11, UX-15): agreed.** `bow_smt`'s netlist has R1 and R8 at 5R6 and R10 at 4R7; the three netlists have D52 to D55, R13 to R16, and F1 as `2A PTC 1812`.
- **UX-15's headroom sentence: partly agree.** The review is right that the sentence is wrong: 0.35 V over a full cell carries about 0.58 A, not 1 A, so the current falls during constant current, not only in constant voltage. It is wrong about UVLO chatter, because the charger's current falls before VCC gets near the threshold. It is also wrong to add the D55 symbol: that symbol is unidirectional (AG-164). UX-15 should be corrected (proposed below).
- **UR-6, silkscreen note not added: agree on the fact.** UR-6 said "at the next board change"; `f4f0f85` and `6e05e8f` changed all three boards without it. UR-6 stays open, with that noted.
- **AG-119, "None now" for the solder hole: disagree, keep it.** The review calls the hole an unnecessary risk on machine-built boards. AG-119 weighed it: the paste left is marginal, not hopeless, ground does not depend on it, and the hole lets the joint be seen and topped up from the battery face, which a via array would not. The open question is JLCPCB's view (README Open). Add `bow`'s JLCPCB build to it.
- **UR-12, "Fixed": agree, with the review's point.** UR-12 fixed what it listed; the later changes left new stale text (AG-165). That is a new record (UR-15), not a reopening of UR-12.

## Proposed REVIEWS.md rows (not part of the response)

New rows, in a new section "Review (2026-12-14, at b0237db)" (Antigravity, Gemini 4 Neon, medium; AG-155 to AG-168). Findings already on record (AG-155 to AG-158, AG-160 to AG-163, AG-166) have no new row. AG-164 was wrong and needs none.

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| UR-14 | Open | 2026-12-14 | Per-socket diode D53 and the TP4056's headroom (AG-159) | With D53 (0.40 to 0.45 V at 1 A) and the charger's pass transistor at about 0.6 ohm, the full 1 A lasts to 4.2 V only with 5.2 to 5.25 V at J2 under load. With 5.0 V at J2 the current starts to fall at about 3.75 V on the cell; charge time +4 to 7 % at 5.0 V, +11 to 16 % at 4.9 V, +32 to 44 % at 4.75 V, about x2 at 4.6 V (model, no heat). No UVLO chatter: the current limits itself and VCC stays about 4.0 V at 4.4 V at J2. D53 also takes about 0.45 W off U1. UX-15's "ends the charge a little sooner in constant voltage" was wrong. Measure VBUS_J2, VCC, VBAT and the current on the first board with a 5 V adapter and a weak or long-cable source; user to decide on a lower-drop or ideal diode | `designs/updatedSimple/review/antigravity_review_response.md`, AG-159 |
| UR-15 | Open | 2026-12-14 | Stale text after the 2026-12-14 changes; resistor power in the results (AG-165, AG-168) | README lines 85 (530 mA, now 580), 121 and 125 (9.3 / 17.6 cd, now 9.4 / 18.0), 137 (no TVS: D55 since UX-15); `design.json` status (10.9 h / 9.3 cd, 5.4 h / 17.6 cd); `bow_smt/board.json` description (1206, green 1.5 ohm, R10 3.9 ohm, 5.4 / 10.9 h); `bowstern_smt/board.json` builds (63 parts, 15 numbers, now 66 and 16); `bow/board.json` builds note (MF-R185) and description (surface-mount list lacks F1, D52 to D55, R13 to R16); this file's line 12, the State cell, UX-7, the Simulations row and the UX-15 commits. `results_runtime.json` gives `smt` resistor power per bank in effect (0.19 / 0.10 W); the parts take R9 0.22 W, R10 0.12 W, R2 0.08 W, R1 0.04 W | `designs/updatedSimple/review/antigravity_review_response.md`, AG-165, AG-168 |
| UR-16 | Open | 2026-12-14 | Base parts lists and part fields (AG-167, AG-129) | `bow_smt` and `bowstern_smt` have no `fab/bom.csv` (base build, every schematic part, with BT1, SW1 and the caps), as `designs/README.md` "Variants" asks; `bow_smt/board.json` has no `builds`. Only D52 to D55, J1 to J3, R5, R6, R13 to R16 and SW1 carry LCSC/MPN fields on any board. Add the lists; fill in the fields at the next schematic edit | `designs/updatedSimple/review/antigravity_review_response.md`, AG-167 |

UX-16 is not needed.

Existing rows whose text should change:

- **Line 12 (agent-only note):** "UR-1 to UR-5 so far" to "UR-1 to UR-16 so far".
- **Design row, State (line 19):** replace "Reviewed twice (Antigravity: AG-45 to AG-51, AG-116 to AG-129) (Antigravity, AG-45 to AG-51: UR-1 to UR-5)" with "Reviewed three times by Antigravity: AG-45 to AG-51 (UR-1 to UR-5), AG-116 to AG-129 (UR-6 to UR-13), AG-155 to AG-168 (UR-14 to UR-16)".
- **UR-6:** append "2026-12-14 (AG-163): still not on the boards after the board changes in `f4f0f85` and `6e05e8f`; add it at the next one."
- **UR-8:** append "`bow_smt` 4-hour greens (AG-161): one LED 0.15 / 0.20 V low reaches 42 / 47 mA (typical batch), 57 / 63 mA (2.8 V batch, 0.15 ohm source); the 8-hour mode stays under 36 mA."
- **UX-7:** after "no TVS diode on VBUS" add "(D55 since UX-15)"; replace "F1 (MF-R185 on the through-hole board, 1812L200 on the surface-mount ones)" with "F1 (1812L200 on all three boards since UR-11)". Add: "the solder hole under U1 is reflowed in `bow`'s JLCPCB build too (AG-158)."
- **UX-15:** replace "which still leaves the TP4056 about 0.35 V over a full cell on a 5 V supply; a supply that sags under 1 A ends the charge a little sooner in constant voltage" with "so the full 1 A lasts to 4.2 V only with about 5.2 V or more at J2; on 5.0 V the current starts to fall at about 3.75 V on the cell and the charge takes a little longer (UR-14)". The same correction applies to README line 28.
- **Simulations row (line 78):** surface-mount "10.8 h and 9.4 cd at 8 h in its 8-hour mode, 5.5 h and 18.0 cd at 4 h in its 4-hour mode (green on its datasheet curve, 0.8.0); bow/stern board on bow 8.6 h (7.3 h aged), 5.7 cd red and 10.0 cd green at 8 h (UR-13)".
- **Design changes, UX-15 row (line 96), Commits:** "6e05e8f, a40bf61, 0211fc5, b0237db".
- **UX-6:** the working tree already holds an update from `bow_smt`'s later preview check (uncommitted); no further change.

## Counts

- **Right (12):** AG-155, AG-156, AG-157, AG-158, AG-160, AG-161, AG-162, AG-163, AG-165, AG-166, AG-167, AG-168
- **Partly right (1):** AG-159
- **Not shown (0):** none
- **Wrong (1):** AG-164
- **Severity overstated:** AG-155, AG-159 (and AG-156 while the green's curve is unmeasured)
- **Changed the board: 0.** Board changes worth proposing, none urgent: "OFF TO CHARGE" by SW1 on all three boards (already decided, UR-6); a lower-drop diode in D53's place if the first board charges slowly (user's decision, UR-14); `bowstern_smt` R1, R8 toward 18 ohm after the green is measured (UR-13).

### Request

The user's requests:

```text
Run separate agn reviews for each design
```

```text
File and check
```

---

<a id="2026-12-14-updatedsimple-independent-review"></a>

## 2026-12-14: updatedSimple independent review (AG-116 to AG-129)

Claude's check of the 14 findings (AG-116 to AG-129) in [Antigravity's review](antigravity_review.md#2026-12-14-updatedsimple-independent-review). A subagent did the checking; the main session then confirmed from other sources the result that matters most: JLCPCB's parts database lists the green LED C440448 as 2.8 to 3.6 V and 60 mA, and `sim/runtime_model.py` gives it the generic green curve of `designs/RowKraft/sim/runtime_model.py` (`togi_green_2835`, `curve=rk.GRN`). Checked on 2026-12-14 against the working tree (`d2acfd9` plus the uncommitted document moves). Nothing in the repository was changed. Circuit from each board's `kicad/netlist.md`; boards read with KiCad's `pcbnew` on the copies in the scratch folder; DRC and ERC run again on those copies with `kicad-cli`; LED currents recomputed with my own solver, which reproduces `sim/runtime_model.py`'s cell currents (409, 359, 468, 963 and 530 mA) before anything is varied. Datasheets read as text through LCSC's viewer: TP4056 (C16581, rev 2.4, and an older Top Power sheet), TOGIALED green (C440448), TUOZHAN red (C2827313), MDD SS54 (C22452), Bourns MF-R (C208484), LUTE 1812L (C18198340, first pages). Nothing was measured on hardware.

### Summary

- **All 14 findings have a real basis: 11 right, 3 partly right, none wrong.** Seven are already recorded (AG-119, 121 to 126). The three "High, new" findings (AG-116, 117, 118) are real, but only AG-117 deserves "High".
- **AG-117 matters most, and for a bigger reason than the review gives.** The model's green curve for the 2835 green (C440448) is the generic 5 mm curve: 3.89 V at 60 mA. The datasheet says 2.8 to 3.6 V at 60 mA. The model's "low-voltage batch" (0.35 V lower) is therefore the datasheet's *maximum*. With mid-range parts (3.2 V) `bow_smt`'s 4-hour mode runs every green LED at 59 to 76 mA against a 60 mA absolute maximum, and at 83 to 105 mA with parts at the datasheet minimum; R1 and R8 (1.5 ohm, 1206, 0.25 W) then dissipate 0.19 to 0.59 W. No mismatch inside a bank is needed for this. "Every LED inside its rating" (UX-10, README) does not hold for that mode.
- **AG-117's second half also holds:** on `bowstern_smt` the three TUOZHAN reds per 6.8 ohm resistor share badly, because the fitted curve is nearly flat (about 1.1 ohm at 60 mA). One LED 0.05 V low takes 94 mA and leaves 45 mA each for the others; 0.10 V gives 129 / 29 mA; 0.15 V gives 158 to 170 mA (rating 150). The spread inside one reel is not known (datasheet: 1.8 to 2.4 V, no bins).
- **AG-116 and AG-118 are true but overstated.** Charging with the switch on never ends (LED load 400 to 1300 mA against a 100 mA end threshold), but the TP4056 only holds 4.2 V: no overcharge, and the RowKraft board behaves the same way (its MCP73831 ends at about 37.5 mA, its LEDs draw 87 to 180 mA). A flat cell with the switch on can fail to start charging on the surface-mount boards. The README does not tell the user to switch off. A reversed cell does take U1's BAT pin to about -0.6 V against a -0.3 V limit, for milliseconds to seconds; harm is not shown, and the README already says "-0.5 V".
- **AG-121 used the wrong part size, and the real one is worse.** The Bourns sheet gives MF-R185 as 12.0 x 18.4 x 3.0 mm maximum (10.2 mm is the MF-R160's width). On `bow` that body overlaps D26's cathode pad by up to 1.35 mm in plan, and its outer top edge has 17.2 to 17.95 mm of room under the tube wall: 0.45 to 1.2 mm too little at maximum size.
- **What the review missed:** the green curve above (it also makes the green 20 to 70 % brighter and the cell current up to 150 mA higher than the tables for `bow_smt` 8-hour and `bowstern_smt`, so run times and the red/green match are unverified there); the MF-R185's real size; that a tripped F1 keeps about 0.25 A flowing through D26 from a reversed cell until the cell is taken out; and that in the 4-hour mode the LEDs draw more than the charger's 1 A, so the cell runs down while plugged in.

### What to do next

1. Do not use `bow_smt`'s 4-hour mode as drawn. Measure the forward voltage of a few C440448 greens at 20, 40 and 60 mA (or get a curve from TOGIALED), put that curve in `sim/runtime_model.py` as its own LED entry, and run the search again. Expect R1 and R8 near 3.3 to 3.9 ohm in a 2010 package (a board change on `bow_smt`), and new run-time figures for `bow_smt` and `bowstern_smt`.
2. Add a single-LED mismatch check and a low-source-resistance check (about 0.15 ohm) to `runtime_model.py`, so "worst LED" means one LED in a bank, on a fresh cell.
3. Decide on `bowstern_smt`'s reds: measure sharing on the first boards (current or temperature of each LED at 4.2 V), or give each red its own resistor (6 x 20 ohm in place of 2 x 6.8 ohm: a board change).
4. `bow`: check an MF-R185 against D26 and in a tube before ordering, or plan to lean it toward the board's middle, or move to the 1812 fuse the other boards use (board change).
5. Add "switch off to charge" to the README and, at the next silkscreen change, by the switch. Add 4H / 8H marks at J4 and J5 on `bow_smt`.
6. Correct the stale lines listed under "Proposed records".
7. On the first boards: reversed-cell test on a sacrificial board (VBAT, time to trip, D26, U1 afterwards); look into U1's solder hole from the battery face and top it up.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-116 Charging with SW1 on never ends; trickle can stall | **Partly right** | Netlists: U1.5 (BAT), SW1.2, C2, D26 and F1.2 are all on VBAT; the LEDs hang on VBAT through SW1, as the review says. TP4056 (C16581 sheet): ends the charge at 1/10 of the set current, 100 mA here; trickle 130 mA (120 to 140) below 2.9 V; no safety timer. LED load at 4.2 V, model curves: `bow` 471 mA (402 as JLCPCB fits it), `bow_smt` 539 mA (8-hour) and 1326 mA (4-hour), `bowstern_smt` 624 mA (bow) and 576 mA (stern). So the charge never ends in any mode, D13 stays lit, and in the 4-hour mode the load is more than the charger gives. Wrong part: this is not an overcharge. U1 holds 4.2 V +/-1 % and the cell's own current falls to zero; a cell held at 4.2 V for weeks ages faster, which is a wear matter. Stall: at 2.9 V the LEDs take 65 mA (`bow`), 102 mA (`bow_smt` 8-hour), 107 to 112 mA (`bowstern` bow), 120 mA (stern), 196 to 221 mA (`bow_smt` 4-hour). With a cell whose protection has cut off, the charger must lift VBAT about 0.5 V above the cell to push current in; the LEDs hold it at 2.8 to 3.15 V, so the surface-mount boards can sit there with the LEDs glowing and no charge. Switching off cures it. Shared with RowKraft (same topology; MCP73831-2AC ends at 7.5 % of 500 mA, from memory, against 87 to 180 mA of LEDs), whose ten years of use say the float is not a practical danger. The README has no "switch off to charge" line (searched). New. Severity low to medium, not high | Doc fix (text below). Optional: "OFF TO CHARGE" on the silkscreen by SW1 at the next board change. Record UR-6 |
| AG-117 Parallel LEDs on one resistor; model's worst case and source resistance | **Right** | Code: lines 192 to 194 shift the whole bank and use r = 0.38 ohm, as the review says. (a) Source resistance: the fuse sheets give 0.02 to 0.10 ohm (1812L200) and 0.04 to 0.11 ohm (MF-R185) against the model's 0.20; about 0.15 ohm in all is a fair minimum. At 0.15 ohm the model's own curves give 43 mA per green in the 4-hour mode (review: about 50), VSW up 0.20 V (review: 0.23). (b) One LED low in a bank: `bowstern` reds 94 / 45 mA at 0.05 V, 129 / 29 at 0.10 V, 158 to 170 / 17 to 19 at 0.15 V (review: about 150; right). `bow_smt` reds (OSRAM, 200 mA rating) 104 to 114 / 35 to 42 mA at 0.15 V: uneven, inside the rating. `bow` through-hole 40 / 20 mA red, 17 to 19 / 11 green: inside 50 and 35 mA. RowKraft by the same sum: 25 / 8 mA red, inside its rating, which fits its field record. (c) Not in the review: C440448's datasheet gives 2.8 to 3.6 V at 60 mA, no typical and no graph; the model's curve gives 3.89 V at 60 mA. Anchoring a curve at the datasheet values (result insensitive to the assumed shape), 4-hour mode, matched LEDs: 36 to 49 mA at 3.6 V, 59 to 76 mA at 3.2 V, 83 to 105 mA at 2.8 V, each for r = 0.38 to 0.15 ohm; R1 / R8 at 0.19 to 0.59 W on a 0.25 W part; cell current 1.2 to 1.8 A. The 8-hour mode and `bowstern_smt` stay inside the rating (12 to 26 mA) but the green is brighter and the cell current 435 to 680 mA instead of 468 and 530. New. "High" is fair for `bow_smt`'s 4-hour mode | Board change, `bow_smt`: R1, R8 to a value set from a measured green curve (about 3.3 to 3.9 ohm keeps a 2.8 V part at 52 to 60 mA) in 2010, not 1206. Model change (two checks, own green curve). `bowstern_smt`: measure sharing, or one resistor per red. Records UR-7, UR-8 |
| AG-118 Reversed cell takes U1's BAT pin below -0.3 V | **Partly right** | Path: BT1+ to F1 to VBAT; D26 (K on VBAT, A on GND) and U1.5 are both after the fuse, so BAT sits at minus D26's forward voltage. The C16581 sheet (rev 2.4) lists BAT -0.3 V minimum (its maximum is printed "0.7V", plainly 7 V); an older Top Power sheet gives no BAT voltage at all. Neither claims reverse-battery protection ("reverse discharge protection" is about current back into VCC). SS54 (MDD): 0.55 V maximum at 5 A, 5 A average, 120 A for 8.3 ms, 125 C. Loop resistance 0.13 to 0.30 ohm gives 12 to 28 A at first, so BAT is at about -0.6 to -0.7 V. The cell's own protection probably opens within milliseconds (not checked for this cell); if not, F1 takes up to 2 s at 8 A (1812L200) or 8.7 s at 9.25 A (MF-R185). After F1 trips it still passes about 0.25 A (1 W at 4 V), which leaves BAT near -0.3 V until the cell is removed. So the rating is exceeded: that part is right, and the README's own "-0.5 V" already shows it. Not shown: damage. The Schottky takes almost all the current and nothing powers a latch-up unless USB is in. "High" is well off. The harder question in the same event is D26 itself on `bow` (about 6 W for seconds at twice its current rating), already open in UX-7 | Record UR-9 (extends UX-7). Reversed-cell test on a sacrificial board before relying on it. No board change now; a series P-MOSFET is the clean fix if the test fails. Doc fix (text below) |
| AG-119 1.6 mm plated hole with paste under U1 | **Right** (known, suspected only) | Board files, all three: pad 9 is a 2.3 mm round through-hole pad, 1.6 mm drill, open in both masks, under a 2.3 x 3.1 mm surface pad with full paste. Paste on that land at 0.12 mm is about 0.86 mm3, about 0.43 mm3 of solder; the barrel (8 mm2 of wall) can take roughly a third of it, which leaves about what a thin joint on the 5.1 mm2 of land needs: marginal, not hopeless. Ground does not depend on it (pins 1 and 3 are also ground); heat does. The hole also lets the joint be seen and topped up from the battery face, which a via array would not. Already open: UX-11 and the README ("the paste on that land may run into the hole; ask them, or top the hole up by hand") | None now. First-board check: look into the hole, top up. If JLCPCB objects, drop the paste over the hole's circle (footprint change) |
| AG-120 `bow_smt`: J4, J5 not labelled | **Right** | Board and render: J4 (126.2, 102.0) and J5 (126.2, 93.0) carry only their references. "Red" and "Green" on that face stand by R7 and R8, 12 and 25 mm lower, and mark the banks. Nothing says which jumper is which colour or which pin pair is 4-hour. `bowstern_smt` has BOW and STERN under its J4. New | Board change (silkscreen only): "4H" and "8H" at each header's pin pairs, "RED" at J4, "GRN" at J5. Record UR-10 |
| AG-121 `bow`: F1 against D26 and the tube | **Partly right** | The conclusion holds; the figures are wrong. Bourns sheet: MF-R185 is 12.0 mm wide, 18.4 mm high, 3.0 mm thick at most (the review's 10.2 mm is the MF-R160's width; 15.7 mm is no row I could find). F1's pads are at (147.6, 76.4) and (146.4, 81.5), centre (147.0, 78.95). Body in plan: y 72.95 to 84.95, x 145.5 to 148.5. D26's cathode pad is y 83.6 to 85.4, x 144.35 to 146.85: overlap up to 1.35 mm, and 0.6 mm over the diode's body end (review: 0.05 mm clear). Whether they touch depends on the PTC's body shape and how high it stands; D26 is about 2.3 mm tall. Height: room above the USB face is 17.95 mm at x 148.5 (17.19 mm with 0.65 mm of side play) and 19.5 / 18.9 mm at x 147.0; an 18.4 mm body fouls the wall at its outer edge by 0.45 to 1.2 mm. The footprint's courtyard is the MF-RG300's (7.7 mm long), so DRC cannot see any of this. Known as "not checked" (UX-7, README Open); the size is new | Board or parts change on `bow`: check a part first; then lean it inward, or move F1 about 2 mm up and inward, or use the 1812 fuse. Doc fix (text below). Record UR-11 |
| AG-122 D13 and `bow_smt`'s inner reds, J4, J5, R9, R10 unseen in a preview | **Right** (known) | The README's Open list and UX-6 say exactly this | None (UX-6 stays open) |
| AG-123 Charger heat near the cell, C1, C2, F1; no cold cut-off | **Right** (mostly known) | U1 at (149, 103.2), C1 and C2 5 mm either side on `bow`, TEMP grounded: as stated, and in UX-7, UX-11 and the README. New detail checked: MF-R185 holds 1.26 A at 60 C, 1.13 A at 70 C, 0.96 A at 85 C (Bourns table), so the review's "1.0 to 1.2 A at 60 C" is a little low; the 1812L200's curve was not read. The margin over the 1 A charge is thin only above about 70 C at the fuse. It matters more for `bow_smt`'s 4-hour mode, whose real current may be 1.2 A or more (AG-117) | None beyond UX-7; add the fuse's hold current when hot to the first-board heat test |
| AG-124 No optics model; green outside COLREG | **Right** (known) | No `optics` block in any `board.json`; README lines 34, 63 and 91 say the intensities are bare on-axis sums and the green is outside. UR-2, UX-10 | None |
| AG-125 1 A from any USB source; no TVS on VBUS | **Right** (known) | R5, R6 5.1 kohm only; R4 1.2 kohm; VCC absolute maximum 8 V (datasheet). README "USB source" and Open list, UX-7 | None |
| AG-126 No low-voltage cut-off on the board | **Right** (known) | As the design intends (protected cell only, printed on the board). The floor with an unprotected cell is nearer 2.2 to 2.4 V than the review's 1.7 to 1.8 V, because D27 sits in the red feed; still damaging. RowKraft is the same and relies on its cell's protection too | None |
| AG-127 Stale lines in `bowstern_smt/board.json` and both quote files | **Right** | Each one confirmed: "69 placed parts, 14 part numbers" against 63 rows in `cpl.csv` and 15 BOM lines; the label text "12 red, 12 green, 24 white" against the board's "6 red, 12 green, 24 white; 18650"; "title block still reads as bow_smt's" although cfb0582 fixed it; the "Since these quotes ... about $156.60" paragraph left under the 00:56 quote. Also right, from the review's section 3: the State line of `REVIEWS.md` and `designs/README.md` line 34 still give $158.17 | Doc fixes (below). Record UR-12 |
| AG-128 `bow` as JLCPCB fits it: 0.25 W ballasts; D13's leads under SW1 | **Right** (minor) | C119283 is 12 ohm, 250 mW (JLCPCB database). Red bank: 0.13 W typical, 0.19 W for a low batch on a low-resistance source, 76 % of the rating; green 0.07 to 0.09 W. Inside the rating, with less margin than the hand build's 0.6 W parts. D13's leads: AG-59, known. Noticed beside it: the straw-hat green (C331033) is entered as 20 mA maximum, and one LED 0.15 V low reaches 20 to 21 mA (its datasheet not read) | Optional parts change: a 0.5 or 0.6 W 12 ohm part at JLCPCB. Note in UR-8 |
| AG-129 Cosmetic and parity items | **Right** (cosmetic) | Render: "R10" and the end of "Based on ... light" touch tented vias; DRC does not flag silkscreen over copper on these boards. J4 and J5 on `bow_smt` are at rotation 90, pins toward +x. Only J1 to J3, R5, R6 and SW1 carry LCSC or MPN in the netlists. ERC run again: 94, 94 and 118 warnings, 0 errors. J1 and J3 are not marked DNP on any board and show in the renders | None now; mark J1, J3 DNP at the next schematic change |

### Not checked

The green led's real curve (its datasheet has no graph and no typical value; my figures anchor a curve at the datasheet's 60 ma limits); the tuozhan red's graph (the repository's fit was used) and its spread inside a reel; the protected cell's trip current and delay; the 1812l200's hold current when hot; the mf-r185's body shape and typical size; the straw-hat green's absolute maximum; the mcp73831's thresholds (from memory); how jlcpcb's reflow treats paste over the hole.

### Request

The user's requests:

```text
start independent ag-n reviews of each design
```

```text
check the findings for the other three designs. Start with the base rowkraft design if an item seems valid check the design board against the actual board, noting the actual RowKraft board is in general production and has been in use for over a decade. When done do the other two in parallel
```

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on updatedSimple: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../d18650/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [preliminary](../../preliminary/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [RowKraft](../../RowKraft/review/antigravity_review_response.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

Claude's check of the 22 findings (AG-52 to AG-73) in [Antigravity's review](antigravity_review.md#2026-12-14-repository-consistency-check), made on 2026-12-14 against `5504b6b`, ten commits after the reviewed `06723eb`. Every cited file was opened and every quoted value read again; the cost crossovers were recomputed with `report/cost_model.py`'s own functions, and DRC was run on copies of both updatedSimple boards. Nothing was measured on hardware.

### Summary

- **No finding was wrong, and none changed a board.** 13 are right and 9 partly right: the mismatch is real in each, but in the partly right ones a figure, a citation or a suggested fix is off, or one of several sub-claims is a dated record that should stay.
- **What they are:** text left behind by later changes. updatedSimple moved fastest (charger, fuse, LED placement, the mode jumper, a new board) and has the most: its `REVIEWS.md` still described the IP2312U charger, and `designs/README.md` labelled the two IP2312U quotes as TP4056 ones. The others: d18650's cost chart and summary still quoted crossovers and per-boat costs from before the 35 % duty; RowKraft's notes still had the 27 ohm R1 and the dropped push-button build; the top-level README still said there were two designs.
- **One root cause found:** `report/cost_model.py` checked and rewrote a chart's rows but not its title or markers, and its preliminary text template called Option B "cheapest" from the boat count where it only beats RowKraft. Both fixed in the script.
- **The red LED polarity (AG-52) is right the way updatedSimple has it;** the d18650 note that disagreed had not read the datasheet. JLCPCB's preview of the bow/stern board showed the anode on the large pad. What is still unchecked is the inner column of reds on `bow_smt` (D20 to D25, rotation 0), which no preview has shown yet.
- **What it missed:** the new bow/stern board (`bowstern_smt`, $158.17) was absent from `designs/README.md`, and updatedSimple's `REVIEWS.md` had no row for the TP4056 change at all. It ran before that board was merged, so only the second counts.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-52 Red LED C17189008: footprint polarity contradicts between updatedSimple and d18650 | **Partly right** | The contradiction is real: `d18650/review/led_requirements_2026-12-13.md` says the footprint would change to the plain one, and says its datasheet was not read. But the risk is the other way round from the review's: updatedSimple's `LED_PLCC_2835_REV` is the one the evidence supports, since JLCPCB's preview of the bow/stern board showed "+" on the large pad. Not previewed: `bow_smt`'s inner reds D20 to D25 at rotation 0 | Dated note in the d18650 file; the D20 to D25 preview check stays open in updatedSimple's README |
| AG-54 `designs/README.md` calls the IP2312U quotes TP4056 quotes | **Right** | $169.40 and $144.93 are the 14:10 and 14:25 quotes with the IP2312U; the TP4056 through-hole board was quoted at $150.84 (22:55) and the surface-mount one not since | Fixed |
| AG-55 updatedSimple `REVIEWS.md` describes the old charger and review state | **Right** | "UR- none yet" above UR-1 to UR-5; the IP2312U at 1.35 A and MF-R250 in the design row and UX-7; the change log stops at `bec306d`. Also missed by the review: no UX row records the TP4056 change, and UX-2 still reads IP2312U, Done | Fixed |
| AG-57 `bow_smt` re-quote estimate and brightness ratios out of date | **Partly right** | The text ("$20 cheaper", "about $130", "about half ... 40 %") is out of date, and 17 lines and 44 parts is right. Its own estimate of about $164 is not: the reds' real price on the bow/stern quote is about $19 a board-set above the old ones, not $27.50, which puts the board at about $155 for 10, a little more than the through-hole board | Fixed, with about $155, not re-quoted |
| AG-58 TP4056 quote contradicted in four places | **Partly right** | `design.json`, `board.json` and the README still said the TP4056 build was unquoted and U1 unpreviewed: out of date. The "about $35.00" is not: it sits in the dated OSH Park estimate built on the MCP73831 list. The 20.8 for 21.1 cd green is a real slip, wrong when written | Fixed, the $35.00 left as it is |
| AG-59 DRC count 6 against 8; MF-R250 in `board.json` | **Right** | DRC on copies: 8 `pth_inside_courtyard` errors on the through-hole board (6 under J1, plus D13's two leads), 6 on the surface-mount one. The BOM has the MF-R185 | Fixed |
| AG-66 Top-level README: two designs, the only laid-out boards, dates, packages | **Right** | Four designs; more laid-out boards (seven with the bow/stern one); `ai_human_review.md` runs to Dec 13; `requirements.txt` has six direct packages | Fixed |
| AG-69 updatedSimple run-time and candela rounding | **Partly right** | 5.3 and 10.8 h against 5.4 and 10.9 h in the results: right. 17.5 cd is the `--search` figure (coarser step), and 7.3 against 7.4 h comes from two models with different steps: not errors | The hours fixed |
| AG-70 Fuse note: "not checked against D7 and D27" | **Right** | Both are about 40 mm away since the LEDs moved. Its neighbours are D26 and the holder; J2, which the review names, is 23 mm away | Fixed |
| AG-71 `runtime_model.py` docstring and fuse comment | **Partly right** | Both out of date. Its surface-mount fuse number is wrong: C18198340, not C3755779 | Fixed |

### Prompt

The user's request:

```text
have ag run consistency check on repo
```

---

<a id="2026-12-13-updatedsimple-battery-and-led-placement"></a>

## 2026-12-13: updatedSimple battery and LED placement (AG-45 to AG-51)

Claude's check of the 7 findings (AG-45 to AG-51) in [Antigravity's review](antigravity_review.md#2026-12-13-updatedsimple-battery-and-led-placement), made on 2026-12-13 against `a9b8e08` and the commits after it (D13's placement rows were fixed in `0768ea4` while the review ran). Nothing was measured on hardware.

### Summary

- **The holder is the tight part, not the cell (AG-45).** With the reference protected cell (18.6 mm) in the holder, the cell itself clears the tube by about 5 to 7 mm; the holder's end walls are what come near the wall. Worked out again below.
- **Right and fixed:** the 12 red LEDs' rows in the surface-mount board's `cpl.csv`, 0.235 mm off (AG-48). The check also found what the review missed: J2's row on both boards was 3.08 mm off its footprint (y 56.43 against 53.35), probably since the design was drawn; RowKraft's checked file has 53.35. Both fixed (UR-4).
- **Right, for the user to decide:** the holder's clearance (AG-45, UR-1) and its shadow on the green LEDs aft (AG-46, UR-2).
- **Right, minor:** screws for the holder (AG-47), trimming LED leads (AG-49); the holder's missing 3D model (AG-50) was already listed.
- **Not shown:** where the board rests in the tube because of the cell's weight (AG-51).

### Clearance with the reference cell in the holder

Cross-section of the tube at the holder, 56.3 mm bore (radius 28.15), board centred on the tube's axis unless said otherwise, 0.65 mm of side play. The holder's height is 21.3 mm on MPD's datasheet; KiCad has no model of the BH-18650-PC, and the model of its sister part BH-18650-PC2 is 19.0 mm tall, with a cradle of radius 9.0 mm whose floor is 0.1 mm above the board, and side walls 14.5 mm high in the middle of its length. For the datasheet case the cell is taken 2.3 mm higher as well. Every part's height on the other face is read from its 3D model (the switch from its profile, band by band), C1 and C2 at 11 mm and F1 at 15.2 mm from their datasheets. Script: `fit.py` in Claude's scratch folder, not kept in the repository.

| What | Clearance to the wall, centred | With 0.65 mm side play | 55.71 mm bore (−0.25 mm, −20 °C), with play |
| --- | --- | --- | --- |
| Cell 18.6 mm, holder as its model | 7.0 mm | 6.7 mm | 6.4 mm |
| Cell 18.6 mm, holder as its datasheet | 5.0 mm | 4.7 mm | 4.4 mm |
| Cell 19.0 mm (a fat protected cell), datasheet holder | 4.6 mm | 4.3 mm | 4.0 mm |
| Holder end walls, 19.0 mm | 2.4 mm | 2.0 mm | 1.7 mm |
| **Holder end walls, 21.3 mm** | **0.60 mm** | **0.21 mm** | **−0.1 mm: touches, unless the board moves 0.1 mm toward the USB face, which it can** |
| Through-hole board, C1 and C2 (other face) | 1.15 mm | 0.56 mm | 0.3 mm |
| Switch lever (battery face) | 2.6 mm | 2.0 mm | 1.7 mm |

- **The cell is never the limit:** its centre is only 6 mm off the axis and about 10 mm above the board, inside the holder's walls.
- **Where the board can sit:** a 55 mm board in this tube is not held on the axis by its width alone; it can move toward either face until a part touches the wall. Toward the battery face it can move 0.74 mm with the datasheet holder (3.0 mm with the model's height) before the holder's ends touch; toward the USB face 2.4 mm on the through-hole board (C1 and C2 touch) and 5.2 mm on the surface-mount board. So the board fits in every case worked, cold and with the tube 0.25 mm small, but with the datasheet holder the end walls may rest on the tube.
- **The README's "about 1 mm at 9.4 mm off-centre in a 55 mm bore" does not hold:** in a 55 mm bore the 21.3 mm holder touches at about 5.9 mm off-centre. The figures above replace it.
- **Measure a holder:** its height and the shape of its end walls' top corners (a chamfer gives room) settle AG-45.

### What to do next

1. Measure an MPD BH-18650-PC (height, end-wall corners, cavity length with the reference cell in it) before ordering boards (UR-1, UR-3).
2. Decide on the green shadow (UR-2): run the light model with the holder as a box, or try a board in a tube.
3. Check the red LEDs and J2 in JLCPCB's placement preview at the next quote.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-45 Holder corner close to the wall; README's figure optimistic | **Right** | The geometry checks: 0.60 mm centred, 0.21 mm with side play, at the datasheet's 21.3 mm. The README's figure does not hold. With the cell in place the cell itself has 5 to 7 mm; only the holder's ends are tight. The board can also move a little toward the USB face, which gives room | Clearance worked out (above); README corrected; measure a holder (UR-1) |
| AG-46 Holder shadows the green LEDs aft | **Right** | The angle checks: from the inner green column (x 112.47) to the holder's wall (x 123.05) and its height, direct light past about 29° aft of abeam is cut on the surface-mount board, about 40° on the through-hole one. Red has no such shadow. How much dimmer green gets at 22.5° abaft the beam, the edge of its sector, is not known: the tube's glow is lit by reflected light too | For the user (UR-2) |
| AG-47 Cell length unverified; no screws for the holder | **Partly right** | The cavity length was already an open item. The holder's two 3.2 mm holes are on the board and no screws are in the parts lists: right. "No clip or strap" overstates it: the cell is held by the holder's contact springs, as in every 18650 holder | Screws noted (UR-3) |
| AG-48 Red LEDs 0.24 mm off in `cpl.csv`; D13 stale | **Right** | The rows used each LED's pad midpoint, but `LED_PLCC_2835_REV`'s pads are off-centre; d18650 uses the footprint origin for the same part. D13's rows were stale at `a9b8e08` and fixed in `0768ea4` while the review ran. Missed: J2 3.08 mm off on both boards | All 12 red rows and both J2 rows set to the footprint position; every other row checked (UR-4) |
| AG-49 LED flanges against the other face's pads; bottom LEDs near the edge | **Right** | 3.80 mm from LED centre to the other face's pad, with a 2.9 mm flange radius and a 0.9 mm pad: they touch. Both pads are ground and the flange is plastic; only a lead left long or a big fillet would tilt the LED. 1.1 mm to the bottom edge is inside the tube's 4.5 mm spare length | Trim leads flush before fitting the other face (UR-5) |
| AG-50 Holder's 3D model missing | **Right** | Already in the README's open list | None |
| AG-51 Cell's weight biases the board toward the tight side | **Not shown** | The masses are guesses and which way the board rests depends on how the light is mounted and held; the board's room to move is worked out above instead | None |

### Request

The user asked: "in subagent add port/starboard labels and the bow pointer labels near the top to all updatedSimple variants. have ag-n review battery and led placement for these boards", and after the review: "yes, do both. Also run clearance calculation with reference protected cell installed."
