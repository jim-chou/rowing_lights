# Responses to Antigravity's reviews of updatedSimple

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-15 | [bowstern_smt production review](#2026-12-15-bowstern-production-review) | AG-183 to AG-195 | `63a10ba` |
| 2026-12-14 | [bowstern_smt white LEDs](archive/antigravity_review_response_2026-12-14-bowstern-white-leds.md#2026-12-14-bowstern-white-leds) | AG-176 to AG-182 | `6e783c5` |
| 2026-12-14 | [bowstern_smt red/green LED balance](archive/antigravity_review_response_2026-12-14-bowstern-red-green-balance.md#2026-12-14-bowstern-red-green-balance) | AG-169 to AG-175 | `253f42f` |
| 2026-12-14 | [updatedSimple second independent review](archive/antigravity_review_response_2026-12-14-updatedsimple-second-independent-review.md#2026-12-14-updatedsimple-second-independent-review) | AG-155 to AG-168 | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [updatedSimple independent review](archive/antigravity_review_response_2026-12-14-updatedsimple-independent-review.md#2026-12-14-updatedsimple-independent-review) | AG-116 to AG-129 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |
| 2026-12-13 | [updatedSimple battery and LED placement](archive/antigravity_review_response_2026-12-13-updatedsimple-battery-and-led-placement.md#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | `a9b8e08`, then `0768ea4` |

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
