# Responses to Antigravity's reviews of d18650

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-14 | [d18650 second independent review](#2026-12-14-d18650-second-independent-review) | AG-130 to AG-141 | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [d18650 independent review](archive/antigravity_review_response_2026-12-14-d18650-independent-review.md#2026-12-14-d18650-independent-review) | AG-74 to AG-86 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |
| 2026-12-10 | [d18650 final review before the prototype order](archive/antigravity_review_response_2026-12-10-d18650-final-review-before-the-prototype-order.md#2026-12-10-d18650-final-review-before-the-prototype-order) | AG-31 to AG-44 | `99999e4` plus uncommitted changes |
| 2026-12-10 | [Both designs](archive/antigravity_review_response_2026-12-10-both-designs.md#2026-12-10-both-designs) | AG-1 to AG-30; here: AG-1 to AG-13, AG-26 to AG-30 | `04a7c3e` |

---

<a id="2026-12-14-d18650-second-independent-review"></a>

## 2026-12-14: d18650 second independent review (AG-130 to AG-141)

Claude's check of the 12 findings in [Antigravity's review](antigravity_review.md#2026-12-14-d18650-second-independent-review) (Gemini 4 Neon, medium effort). The reviewer numbered them D-1 to D-12; they are filed as AG-130 to AG-141 (D-n = AG-129+n, so D-1 = AG-130 and D-12 = AG-141). Checked on 2026-12-14 against commit `b0237db` (branch `netlabel-versions`; the one uncommitted change, in `common/ai_human_review.md`, is outside the design). Nothing in the repository was changed. Method: `netlist.md` for the circuits; KiCad 10's `pcbnew` on a copy of `combined/kicad/` for positions, pads, footprint graphics, vias and silkscreen text shapes (every via tested against the outline of every visible silkscreen text); today's ERC and DRC reports (ERC 0; DRC 0 violations, 0 unconnected, 0 footprint errors); `git log` for the age of `results_paths.json`, `boardview.png`, `board.json` and the fab outputs; `bom.csv`, `cpl.csv`, `quote.md`, `board.json`, `stern/board.json`, `report/section.md` and `SharedReviewSummary.md` read at the lines cited; the AOS AO3422 datasheet (Rev 2.1, March 2024) read as text from aosmd.com. Earlier figures (DSK16, SMF5.0A, IP2312U, SSP61C, the `hotplug.py` reruns) were taken from the AG-74 to AG-86 response, not read again. No simulation was run: no verdict turned on a new figure. No hardware. All coordinates are in the drill/place origin frame (KiCad absolute = origin + (40, 15)).

### Summary

- **Nothing here stops a prototype order, and no new electrical fault holds.** 9 findings are right, 2 partly right, 0 not shown, 1 wrong. Eight of the twelve repeat open or decided records (BO-2, DF-6, DF-7, DF-11, DO-1, DO-3, DO-16, DO-18, DO-19, DO-23, DL-29, AG-44, AG-83); those facts are accurate.
- **The two "High"s are known items, not new faults.** AG-130 (stale quote and unchecked placement preview) is BO-2 and holds as a step before ordering. AG-131 (2 nm red, cut-off, green colour) is DO-3, DO-16 and DO-19: "High" for COLREG compliance, not for a prototype order, as the review itself says in its verdict.
- **AG-133 is wrong.** AO3422 Rev 2.1 gives V_GS(th) 0.6 / 1.3 / 2.0 V (min / typ / max) and R_DS(on) under 200 mΩ at V_GS = 2.5 V (157 mΩ typical), as the earlier "Sound" bullet said. At the cut-off (V_GS about 2.74 V) Q5 drops at most about 21 mV at 105 mA.
- **New and right, but cosmetic:** silkscreen over via holes (AG-137) is much wider than "several labels": 87 text and via overlaps on 54 texts and 81 vias, both faces, all tented vias. The stale records in AG-141 are all real.
- **AG-138 is partly right.** J4 did stay beside J2, and the AG-35 response only dealt with J3. But the nearest J4 pin is 1.50 mm from J2's shell pad, not 0.63 mm. The real gap is the jumper cap: about 0.68 mm sideways to the shell-leg pad for a 4.0 mm wide cap, which was already measured in AG-35.
- **AG-140 is partly right.** The D36 part is right and known (AG-37, AG-77, FR-8). The SW1 part is a true fact with no fault behind it: SW1 across C10 (100 nF to 4.2 V, 0.9 µJ) is an ordinary RC debounce.

### What to do next

1. Carry on with BO-2: new quote with the current `gerbers.zip`, `bom.csv` and `cpl.csv`, every polarised part checked in the placement preview, all three C2827313 lines ticked, and the DF-6, DF-7 and DF-11 notes sent. Wording for BO-2 below.
2. Fix the stale records (AG-141): `combined/board.json` status ("gerbers, renders and cpl.csv not regenerated yet"), `REVIEWS.md` Simulations row for `paths.py`, `SharedReviewSummary.md` line 49 ("changed the board" for AG-74 to AG-86 is now 1, DL-29), `report/section.md` dates ("as of Dec 11, 2026") and the stern list at line 170 (add R34/C25), and regenerate `boardview.png` with `common/fab/boardview.py`.
3. Set the board's stackup finish to HASL to match the quotes (Board Setup, through KiCad, not a text edit), or leave it and say why. It does not change the gerbers.
4. Add the USB nets to `paths_dump.py` and `paths.py` (already DL-29's "still to do") and rerun `paths`.
5. On the first board, after J2's shell legs are hand-soldered (DF-6), fit a jumper cap on J4 in both positions (STERN and BOW) and check that it seats freely (AG-138). Add this to DO-5.
6. Optional, at the next layout edit: move silkscreen text off via holes, or move the GND stitching vias that sit under the larger labels (AG-137, DL-30). C23 = 22 µF stays a user decision (DO-18).

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-130 Stale JLCPCB quote and unchecked placement preview | **Right** (known: BO-2, DF-6, DF-7, DF-11) | `quote.md`: last quote 2026-12-10, 124 parts, 39 part numbers, $279.61. Since then DA-27, DA-29 (R45, R46: 126 parts, 40 part numbers), DL-24 and the DL-29 vias. `gerbers.zip` was regenerated in `1c0da96` (`board_commit.txt` = `f4f0f85`). The AG-75 response found `cpl.csv` matches the board; the preview has not been looked at since. The three order notes are not sent. All as stated | BO-2, reworded below |
| AG-131 2 nm red, sector cut-off, green colour group | **Right** (known: DO-3, DO-16, DO-19); "High" is for compliance, not for the prototype order | `results_range_levels.json`: red dead ahead at "T75 lobe 42", 25 °C, 3.45 cd (section.md table 3.44 cd), 3.02 cd at 43 °C, 69 % / 38 % of boards passing; 1.75 cd at the clearest wall. 1.7–2.2 cd at 30° across the bow and 5.11 cd for the stern light dead ahead are DO-16's figures. Green shift of 3.5–4.5 nm at 66 / 39 mA is DO-19 | None (DO-3, DO-16, DO-19) |
| AG-132 Nav runtime 4.7 h against 6 h | **Right** (known: DO-1) | `design.json` `key_figures.nav`: 4.7 h (4.4–4.9), 4.2 h cold, target 6 h. `results_range_levels.json`: 2.47 W, 4.7 h; with the 8 hour jumper 1.38 W, 8.4 h, at least 1.1 cd, boats under 12 m (DA-22) | None (DO-1) |
| AG-133 Q4/Q5 (AO3422) R_DS(on) not specified at 2.7–2.8 V gate drive | **Wrong** | AO3422 Rev 2.1 (AOS, March 2024): V_GS(th) 0.6 / 1.3 / 2.0 V; R_DS(on) < 160 mΩ at 4.5 V and < 200 mΩ at 2.5 V (157 mΩ typical); "operation over a wide gate drive range from 2.5 V to 12 V". The review's "2.4 V maximum, specified to 4.5 V only" is not this datasheet. Circuit (`netlist.md`): gates on NAV_EN / STERN_EN from U5 (VCC = VBAT), sources on FB_GW (0.2 V). At U9's lowest trip (VBAT about 2.94 V) V_GS is about 2.74 V, above the 2.5 V test point, so R_DS(on) ≤ 200 mΩ: about 21 mV at 105 mA (stern) and 13 mV at 66 mA (green). `sim/README.md` models them with V_th 1.5 V. The earlier "Sound" bullet (AG-74 to AG-86) was right | None. Optional: read V_DS at a 3.0 V cell during the DL-15 bench check |
| AG-134 Reset gap at cell insertion | **Right** (known: DO-23); "Medium" overstated, DO-23 found it harmless | R24 × C14 = 5.1 kΩ × 22 µF = 112 ms. To 0.7 V from 4.2 V: 112 × ln(4.2 / 3.5) = 20.4 ms; from 3.7 V 23.5 ms. R23 × C13 = 10 ms, so PWR_CLR passes U5's threshold at about 9 ms. The review's 9–20 ms gap is the low end: U9 may need 1–1.5 V on its input to pull PWR_CLR low, so DO-23 gives about 25–60 ms. Hold to about 3.06–3.3 V: 155–215 ms, as DO-23. U6 is cleared from 0 ms and only a press of SW1 inside the gap gives a short flash. C13 = 1 µF is DO-23's own suggestion | None (DO-23, DO-5) |
| AG-135 USB plug-in overshoot and SS54 drop | **Right** (known: DO-18, AG-38, AG-74, FR-6, FR-10) | (1) SMF5.0A 6.4–7.0 V breakdown, IP2312U 6.5 V (9 V under 10 µs), peak-hold through D28/D29, 6.48–6.71 V settled in the worst cases and 5.3–5.6 V with C23 = 22 µF: all from the AG-74 response and DO-18. (2) D28/D29 drop and charging at 4.75 V: AG-38 and FR-6, already in DO-5 (4.75, 5.0, 5.25 V). The 4.5 V threshold for U1 was not checked against the datasheet. Nothing new | None. C23 = 22 µF stays a user decision (DO-18) |
| AG-136 USB nets missing from `paths.py`; `results_paths.json` older than `f4f0f85` | **Right** (known: DL-29, AG-84); "Medium" overstated | `paths.py` lines 375–381: the `charge` list has VBAT, BAT_RAW and BAT_N only. `results_paths.json` and `paths_copper.json` were last committed in `aec3533` (2026-12-13), before `f4f0f85`. The drops were solved by hand under AG-84 (9–37 mV at 1.4 A) and the via fix is on the board, so only the record is missing. The four new vias are on VBUS, which the script does not model, so the old results are not wrong. CHG_SW is a switch node, not a DC path | Add the three USB nets and rerun (DL-29's "still to do") |
| AG-137 Silkscreen crowding at C3; silkscreen over vias | **Right** (C3 known: AG-83; vias new and wider than stated); cosmetic | C3: 0.36 mm between the label and "C3", not touching (AG-83). Vias: every via was tested against the outline of every visible silkscreen text. 87 overlaps where ink crosses the drill hole: 54 texts, 81 vias, all tented (no mask opening). Among them "On/Off" (vias at (17.00, 3.50) and (20.08, 4.79)), "Wrong polarity!" (3), "Austin Rowing Club" (8), the holder labels "\*\* 18650 flat top ... \*\*" (8), "Open source, MIT License" (3), B.Cu "D4-D9, D12-D17" (6 GND vias in a column at x 52.5), and reference designators such as Q6 (2 VLED vias), Q8, R26, U2, D20. Most are GND stitching vias. Ink over a drilled hole is lost and the letters break; it does not affect function. DRC does not check this | Record DL-30. Optional: move text or stitching vias at the next layout edit |
| AG-138 J4 pin tips 0.63 mm from J2's rear shell legs | **Partly right** (the parts are still close and the AG-35 response missed J4; the figure is the wrong one) | J2 on B.Cu at (32.3, 5.23); rear shell pads 0.9 × 1.5 mm at (28.17, 8.33) and (36.43, 8.33), copper to y 9.08; the legs come through on F.Cu, which is J4's side. J4 on F.Cu at (32.3, 18), 180°; pins x 30.0–30.6, 32.0–32.6, 34.0–34.6, tips at y 9.66 (F.Fab). Tip to pad: 0.58 mm in Y, 1.38 mm in X, **1.50 mm** apart. What matters is the cap: a 4.0 mm cap on BOW (pins 1–2) covers x 31.3–35.3, 0.68 mm from the right pad (35.98), and on STERN (pins 2–3) x 29.3–33.3, 0.68 mm from the left pad (28.62). AG-35 itself measured this 0.68 mm ("better than J3"), and the response (line 133) only dealt with J3. If the cap's closed end reaches past the pin tips toward y 9, a high fillet could touch it. The cap's size was not found (C5664's page gives none). Low | Check on the first board after DF-6's hand soldering (DO-5). No board change |
| AG-139 C2827313 split over three BOM lines | **Right** (known and decided: AG-44) | `bom.csv` lines 10, 14, 16 (D4–D9 and D12–D17; D31; D33), each with its own comment on purpose. `quote.md` line 57: JLCPCB unticked all three at first; all were ticked | Keep the lines; add "tick all three C2827313 lines" to BO-2 |
| AG-140 D36 leakage after U2's cut-off; SW1 shorts C10 | **Partly right** (D36: right, known; SW1: fact right, no fault shown) | D36: DSK16 0.2 mA max at 60 V and 25 °C, 20 mA at 100 °C; `revpol.py` assumes 1 µA; drain capped at about 70–95 µA: the AG-77 response. Tens of µA at 2.4 V and 40–50 °C is possible, not shown. Already in DO-5. SW1: `netlist.md` has SW1 and C10 both from PWR_BTN to GND, R20 100 kΩ to VBAT: the usual RC debounce. A press discharges 0.88 µJ (½ × 100 nF × 4.2²) in a few ns; the 50 mA rating is for switching a steady load. The discharge also wets the contacts, which helps against DO-12's 1 mA minimum. No series resistor is needed | None (DO-5) |
| AG-141 Stale records | **Right** (new; information only) | `combined/board.json` line 5 ends "gerbers, renders and cpl.csv not regenerated yet", but `1c0da96` regenerated the gerbers and renders (cpl.csv did not need it). `REVIEWS.md` line 160 still says "J1's path has two single vias". `SharedReviewSummary.md` line 49 still says "0 so far (via change proposed, DL-29 ...)". `report/section.md` lines 14 and 20 say "as of Dec 11, 2026"; the renders are from 2026-12-14. Line 170 leaves R34/C25 out of the stern list; `stern/board.json` removes them and says so in its note. `boatlight.kicad_pcb` line 82: `(copper_finish "ENIG")`; every quote is lead-free HASL. `boardview.png` was last committed in `150f5e1` (2026-12-13), before DL-28 and DL-29 | Fix on the next documentation pass (What to do next, 2 and 3) |

### Where Claude disagrees with the review's verdicts on earlier items

- **AG-35 / DL-23 ("no longer applies"):** Partly agree. The response dealt only with J3 beside J1. J4 beside J2 stayed, with the 0.68 mm sideways gap to the cap that AG-35 measured. The review's "exact same 0.63 mm" is the gap from the pin tips, not from the cap, and is not the same geometry as J3/J1's 0.18 mm. Low; a check on the first board (AG-138).
- **C23 at 10 µF (DO-18, AG-74 "not made"):** No disagreement on the facts. The review quotes the AG-74 response's figures correctly (5.3–5.6 V settled with 22 µF, C98190, same pads). It is a value change only. Whether to make it before the order is the user's decision, as DO-18 records.
- **AO3422 "Sound" bullet (AG-74 to AG-86):** The earlier bullet was right; the review is wrong (AG-133). AO3422 Rev 2.1: V_GS(th) at most 2.0 V, R_DS(on) under 200 mΩ at 2.5 V.
- **Stale records after `f4f0f85` and `1c0da96`:** Agree (AG-141).
- **Fixes checked as present:** Agree for what was checked again: R24 on VBAT (DA-28), R45 and R46 220 Ω on J4 and J3 pin 1 (DA-29), J2's 0.9 × 1.5 mm rear shell pads and 0.80 mm peg hole (DF-9), U1's 2.1 × 2.1 mm ground pad (DF-10), ERC 0 and DRC 0 (today's reports), `board_commit.txt` = `f4f0f85`.

### Request

The user's requests:

```text
Run separate agn reviews for each design
```

```text
File and check
```
