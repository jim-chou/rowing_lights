# Responses to Antigravity's reviews of d18650

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-14 | [d18650 second independent review](#2026-12-14-d18650-second-independent-review) | AG-130 to AG-141 | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [d18650 independent review](#2026-12-14-d18650-independent-review) | AG-74 to AG-86 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |
| 2026-12-10 | [d18650 final review before the prototype order](#2026-12-10-d18650-final-review-before-the-prototype-order) | AG-31 to AG-44 | `99999e4` plus uncommitted changes |
| 2026-12-10 | [Both designs](#2026-12-10-both-designs) | AG-1 to AG-30; here: AG-1 to AG-13, AG-26 to AG-30 | `04a7c3e` |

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

---

<a id="2026-12-14-d18650-independent-review"></a>

## 2026-12-14: d18650 independent review (AG-74 to AG-86)

Claude's check of the 13 findings (AG-74 to AG-86) in [Antigravity's review](antigravity_review.md#2026-12-14-d18650-independent-review). A subagent did the checking and the main session then confirmed the two results that matter most from the files: `hotplug.py`'s 200 µs window (line 43), and that D28's cathode reaches the rest of VBUS only through the two vias named under AG-84 (a connectivity check on a copy of the board). Checked on 2026-12-14 against the working tree (board file identical to the scratch copy; fab outputs stamped `59848f5`). Nothing in the repository was changed. Method: `netlist.md`; `pcbnew` on the scratch copy for positions, pads, tracks and vias; the existing starboard render; `cpl.csv` compared row by row with the board; the `hotplug.py` loop re-run inline with a longer window and with loads (the same code, not the script itself, so no results file or perf log was written); a small resistor-network solve of the VBUS copper; and four datasheets read as text through LCSC's viewer: IP2312U V1.0 (C605432), SMF5.0A Rev 2.2 (C19077497), DSK12–DSK120 Rev 2.0 (C22466351), SSP61C V1.3 (C277905).

### Summary

- **Nothing here stops a prototype order by itself, and nothing found is a wrong pin, wrong polarity or clearance fault.** 8 findings are right, 4 partly right, 1 not shown, 0 wrong. Seven of the thirteen repeat open records (BO-2, DF-6, DF-11, DO-1, DO-3, DO-5, DO-7, DO-16, DO-18, DO-19) and add nothing; that part of the review is accurate.
- **AG-74 (USB plug-in) is the finding that matters, and it is half right.** The reviewer is right that `hotplug.py` stops at 200 µs and that the "191 µs" in DO-18 and FR-10 is that window, not a duration: D28/D29 make the input a peak-hold, the model has no load, and in that case the input settles at 6.54 V and never comes back. The reviewer is wrong about the size: the ring peak (6.8–7.2 V) is not what is held, because C23 pulls the node down through R28 within about 10 µs. In every 5.0–5.25 V case of the script the input settles at 5.85–6.48 V. It settles above 6.5 V only with D30 at the top of its tolerance (7.0 V), the capacitors at 40 % and either a 5.5 V supply or a long low-resistance cable (5.25 V, 3 µH, 0.15 Ω gives 6.56 V, a case the script does not run). Then it is 0.07–0.7 ms above 6.5 V for 10–1 mA of leakage, by 0.05–0.2 V. Not "High"; DO-18's measurement stands, but its wording and the script need correcting.
- **A cheap fix for AG-74 exists and the review did not find it:** C23 from 10 µF to 22 µF (C98190, already on the board as C14/C21/C22/C24, same 0805 pads) brings every worst case down to 5.3–5.6 V settled and at most 8–14 µs above 6.5 V, in the same model. A value change in the schematic and BOM, no layout change. Not made.
- **AG-75 overstates.** The quote is stale and the placement preview has not been looked at since the layout was turned: true, and it is BO-2. But `cpl.csv` itself is not stale: all 126 rows match the board in position and side (J1 and J2 differ by the 1.1 mm that DF-8 put there on purpose), and every polarised footprint class has one rotation rule across all its parts, Q5, Q7 and Q8 included.
- **The review missed a real thing behind its own AG-84.** The USB input copper is indeed not in `results_paths.json`. Solving it: drops are small (about 9 mV socket to diode, 16–37 mV diode to U1 at 1.4 A). But J1's diode D28 reaches the rest of VBUS only through **two single 0.3 mm vias in series** (at (49.71, 23.64) and (36.79, 22.01), with 19.5 mm of 0.8 mm F.Cu track between). Charging from J1 puts the whole input current, about 1.25–1.5 A, through each. The design's own rule is 0.5 A per via while charging (DL-5), and `paths.py` rates a via at 0.73 A (conservative) to 1.45 A (10 °C). J2's path has no vias.
- **New and right but harmless:** AG-81 (light on while charging keeps the charger from finishing; the datasheet's figures differ from the reviewer's) and AG-82 (a 9 to about 25 ms gap in the reset at cell insertion). AG-78 (FID2 near J1's peg hole) and AG-83 (label near "C3") are geometry that breaks no rule.

### What to do next

1. Decide on the two J1 vias (AG-84): add two vias beside each (three per group, under 0.5 A each) with the next board edit before the order, or accept and charge prototypes mainly from J2. Add the USB input path to `paths.py` either way.
2. Correct DO-18 and `hotplug.py` (AG-74): run to at least 2 ms, print the voltage the input settles at, add a leakage option and the 3 µH case. Wording below.
3. Consider C23 = 22 µF (AG-74) before the order: schematic value, LCSC and MPN fields, `bom.csv`, `netlist.md`; then rerun the corrected `hotplug.py`. User decision.
4. At the first-board plug-in test (DO-18), capture 10 ms or more at TP3 and read the plateau, not only the peak; start from a 5.0 V supply.
5. Carry on with BO-2 as written: new quote, every polarised part in the preview (D30, Q8, U6 first), DF-6, DF-7 and DF-11 notes. No change to `cpl.csv` is called for.
6. Update the stale "State on 2026-12-10" cell in `REVIEWS.md` (wording below). Add AG-81 and AG-82 as records and to DO-5's bench list.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-74 USB plug-in holds VBUS above 6.5 V for milliseconds | **Partly right** (mechanism and script fault right and new; size and severity overstated) | IP2312U V1.0: VIN 9 V for pulses under 10 µs, 6.5 V for longer; over-voltage stop at 5.5/5.6/5.7 V; no input current figure. `hotplug.py` line 43: `T_END = 200e-6`; the model has no load after D28/D29 (docstring: "the charger draws nothing"). Re-run to 2 ms: the one case recorded as 191 µs (5.5 V, 1.5 µH, 0.05 Ω, C × 0.4) settles at 6.540 V and stays (1991 µs of 2000), so the reviewer's reading of 191 = 200 − 9 is right. With 1 mA of load it is 679 µs, with 10 mA 72 µs, with a 1 kΩ bleed 107 µs. All eleven other cases above 6.5 V settle at 5.6–6.48 V after 3–28 µs: the damper C23 through R28 pulls the node down, so the 6.8–7.2 V peak is not "trapped on C1 + C21 + C23" as the review says. Worst in-spec case in the script: 5.25 V settles at 6.475 V (25 mV under). Outside the script's grid: 5.25 V, 3 µH, 0.15 Ω, C × 0.4 settles at 6.56 V; 3 µH at 0.05 Ω at 6.71 V. All of this is with D30 at its 7.0 V maximum; at 6.7 V the worst case is 13 µs and 6.32 V, at 6.4 V 8 µs. What drains the node on the real board: D30 (SMF5.0A Rev 2.2: 6.4–7.0 V at 10 mA, up to 0.4 mA at 5 V), D28/D29 reverse leakage into R39/R40, U1's input (unknown), and D32's 118 Ω branch only if Q8 is on (D2's state in over-voltage is not in the datasheet). So "milliseconds" is the upper end, for a part at the top of D30's tolerance; the overstress is 0.05–0.2 V over a 6.5 V limit. Z0 = 0.34 Ω checked. Known as DO-18, AG-5, AG-38, FR-10; the peak-hold and the cut-off window are new. The settled level is also above U1's 5.6 V stop, so charging starts some milliseconds late: harmless. | Correct DO-18 and `hotplug.py` (texts below). Option before ordering: C23 10 µF → 22 µF (C98190), value only: same model gives 5.27–5.64 V settled and 8–14 µs above 6.5 V in the four worst cases (as built 6.48–6.71 V). A bleed resistor alone does not get under 10 µs. Measure at TP3 as DO-18 says, with a long capture |
| AG-75 `cpl.csv` and quote stale | **Partly right** (quote and preview: right, known; file itself: not stale; "High" overstated) | Quote of 2026-12-10 is before DA-27, DA-29, DL-24: true, and `quote.md` and BO-2 say so. Row-by-row check with `pcbnew`: 126 rows, 126 footprints, none missing or extra (fiducials and test points are left out on purpose); every position and side matches to 0.005 mm except J1 and J2, off by exactly 1.1 mm in Y as DF-8 records. Rotation rule (top: cpl − board; bottom: cpl + board) is one constant per footprint and side for every polarised part: SOT-23 bottom 0 for all 11 (Q5, Q7, Q8 and U9 included), SOT-23-6 0, VSSOP-8 0, D_SMA 180 (both), D_SMF 180, SOD-123F 180 (all three), 2835 red bottom 0 (13), 2835 white bottom 0 / top 180, D33 top 180, U1 and U5 90, U2 180, BT1 270, J1/J2 180. So D30, Q8 and U6 follow the same rule as parts the preview confirmed. The reviewer's hint that `quote.md` omits Q5, Q7, Q8 is a misreading: that list is dated 2026-12-10 and names parts whose angle differs by 180°, which under the mirror rule are only those at 90° or 270°. The reviewer said itself it could not compare the rows. | None beyond BO-2 (new quote, look at every polarised part). Doc fix to the "State" cell below |
| AG-76 J1/J2 shell legs, fine pitch on white mask | **Right** (known, nothing new) | Footprint: `solder_mask_margin 0`, pads 0.30 × 0.70 mm on 0.50 mm pitch, B row at y 8.55 under the body, four plated slots 0.5 × 1.1 mm: as stated. Leg length and side order are DF-6 and DF-11, both open and both in `quote.md`'s order notes. The HASL remark on 0.5 mm pitch is a general caution, not shown for this part | None. Optional: ask the ENIG price at the next quote |
| AG-77 D36 leaks round U2's cut-off when warm | **Right** (as a suspicion; same as AG-37 / FR-8) | DSK16 Rev 2.0: 0.2 mA max at 60 V and 25 °C, 20 mA at 100 °C; the curve against voltage could not be read as text. `revpol.py` line 20 and its model (`IS = 1e-6`) assume 1 µA. Tens of µA at 2.4 V and 35–45 °C is plausible for a part near the limit and not shown for a typical one. The drain is capped by what feeds GND from VBAT after the cut-off: U1's battery standby current (30–50 µA, datasheet), R23 (24 µA), R21 in stern (24 µA) and the logic, so at most about 70–95 µA. Already in DA-18 and DO-5 (measure at room temperature and 50 °C), with "a small silicon diode on the next version" in the AG-37 response | None; DO-5 covers it |
| AG-78 FID2 close to J1's peg hole and shell leg | **Partly right** (one distance right, one wrong; no rule broken; Low at most) | FID2 at (43.8, 9.0) on F.Cu, 1 mm copper, 2 mm mask opening. J1 peg hole 0.65 mm at (41.9, 9.59): centre distance 1.99 mm, so 0.66 mm from the mask opening to the hole edge: right. Shell pad at (41.37, 8.33), 0.9 × 1.5 mm oval: 1.01 mm from the mask opening to its copper, 1.21 mm to the slot, not 0.77 mm. Hole edge is 1.66 mm from the fiducial's centre, outside the usual clear area (1.0 mm minimum, 1.5 mm preferred radius for a 1 mm mark). DRC 0. DL-27's figures (copper 1.12 mm or more, silkscreen 0.63 mm) are not contradicted; it did not list the hole. The leg is hand-soldered after placement, so it cannot disturb the camera | None for the prototypes. If the board is edited anyway, FID2 could go 1–2 mm further from the peg |
| AG-79 D31 on U1's D1/VSET pin may shift the charge voltage | **Not shown** (same as AG-40) | IP2312U V1.0, Fig. 5 and the table beside it: an LED and resistor from D1 to ground with RVSET beside them is the datasheet's own circuit; no resistor = 4.2 V, 43 k = 4.3 V, 75 k = 4.35 V, 100 k = 4.4 V. How the pin is probed is not given, so the effect of a large-die red LED cannot be calculated. The datasheet draws 100 Ω where the board has 470 Ω (R6), which loads the pin less, not more | None; the first bench check already is the end-of-charge voltage, stopping at 4.25 V (DO-5, DO-20) |
| AG-80 2 nm red, green colour, 6 h runtime not met on paper | **Right** (known) | Figures agree with the project's own: 3.44 and 3.01 cd, 69 % / 38 %, 4.39 / 3.45 / 2.41 cd (`led_requirements_2026-12-13.md`, `section.md`), 4.7 h (4.4–4.9), 4.2 h in `results_range_levels.json` (at 118 / 79 mA, a setting studied, not today's), 1.7 and 2.2 cd at 30° (DO-16), 5.11 cd at 180° in `results_screens.json` | None (DO-1, DO-3, DO-16, DO-19) |
| AG-81 Light on while charging keeps U1 from finishing | **Right** (new, Low; the reviewer's figures are not the datasheet's) | The drivers hang on VBAT, the charger's output, with no power path: true. Load at 4.2 V: 527 mA nav, 342 mA stern (`results_drivers.json`), about 300 mA with the 8 hour jumper. IP2312U V1.0: the end-of-charge routine starts when the charge current is under 300 mA near full voltage; then every 4 minutes it pauses and stops if the cell is above 4.15 V. There is no "100–150 mA" threshold. With the light drawing more than 300 mA the routine never starts, so the cell is held at 4.15–4.23 V until the 24 h (20–28 h) total timer, or the 4 h timer if the IC counts this as constant voltage. No over-voltage, only float time. Charging needs the cap off, so this is a bench case | Record (DO-22 below); one line in the user notes: switch the light off to charge |
| AG-82 Reset gap at cell insertion | **Right** (new, harmless) | R23 × C13 = 10 ms: PWR_CLR passes U5's threshold at about 8–9 ms (5–15 ms over the 74HC14's range). R24 × C14 = 112 ms: U9's input reaches its 0.7 V operating minimum (SSP61C V1.3) at about 24 ms, and U9 may need 1–1.5 V to pull 37 µA low, so the gap is from about 9 ms to 25–60 ms. In it U6 is not held cleared, but it was cleared from 0 ms and only a rising PWR_CLK edge can set it; PWR_BTN's own RC gives a falling edge at about 9 ms. A press inside the gap would light the board until U9 wakes, some tens of ms. U9 then holds the reset until its input passes 3.06–3.3 V (2–10 % hysteresis): about 155 ms at 4.2 V, 215 ms at 3.7 V. Came in with DA-20 (R24 5.1 kΩ, C14 22 µF); DA-20 mentions the hold but not the gap | Record (DO-23 below); add "no flash at insertion" to DO-5. No change |
| AG-83 Battery length label runs into "C3" | **Partly right** (close, not touching; cosmetic) | Right-hand label ends at y 97.08 (bounding box x 25.85–28.35); C3's reference box is x 25.82–27.42, y 97.44–99.56: 0.36 mm apart, in line. In the render the last "\*\*" sits just above "C3" and C3's upper pad; both read clearly. DRC has no silkscreen warning. So DL-28's "fitted" stands; "collides" does not | None; optional nudge of the label 0.5–1 mm up at the next board edit |
| AG-84 USB input copper not in `results_paths.json` | **Right** (new), and it hides a real point the review did not see | The file's `charge` list has three paths, none on VBUS, VBUS_J1 or VBUS_J2 (the string "VBUS" does not occur). Solved from the tracks (0.491 mΩ per square, 1.4 A): J1 pads to D28 8.8 mV, J2 pads to D29 7.4 mV, D28 to U1.8 36.7 mV, D29 to U1.8 16.3 mV; widths 0.8–1.2 mm, with 5.4 mm of 0.3 mm stubs at the socket pads shared by four pads. Small against the 0.3–0.45 V of the diodes, as the reviewer guessed. But on B.Cu D28's cathode is an island: it joins the rest of VBUS only through a via at (49.71, 23.64), 19.5 mm of 0.8–0.85 mm track on F.Cu, and a via at (36.79, 22.01); both 0.6 / 0.3 mm, no second via within 3 mm on the net. Charging from J1 puts about 1.25–1.5 A through each. DL-5's target is 0.5 A per via while charging; `results_paths.json` rates a via at 0.73 A conservative and 1.45 A for 10 °C. About 3 mW per via, so warm, not a failure; but it breaks the board's own rule and "power vias at most 0.50 A charging" (Simulations table) is only true of the paths that were modelled | Board change proposed, not made: two more vias beside each of the two (or D28's cathode joined on B.Cu). Add the three USB nets to `paths_dump.py` / `paths.py`. Record DL-29 below |
| AG-85 TH1 halves the charge rate from about 30–35 °C | **Right** (known) | `results_thermal.json` `charge_limits`: half rate above 34.8 °C in room air (30.2 °C hot case), stop above 43.5 °C; at 35 °C TH1 45.2 °C, cell 41.1 °C. As quoted. DO-7 records "full rate up to about 35 °C" and the user's decision | None |
| AG-86 Cost tables leave out hand soldering, use the old quote | **Right** (known) | `quote.md` says both itself ("not in the quote below"; "Not included: conformal coating ... and soldering the sockets' shell legs"); `design.json` carries R45/R46 as an estimate | None until the new quote (BO-2), then the usual cost steps |

### Where Claude disagrees with the review's verdicts on earlier items

Earlier conclusions the review disagreed with: (1) DO-18 / FR-10's 191 µs: the reviewer is right, see AG-74. (2) DL-27: stands, see AG-78. (3) DL-28: stands, see AG-83. (4) The "State on 2026-12-10 ... CPL rotations verified" cell: fair, it reads as current; fix below.

### Not checked

U1's input current and the state of its d2 pin during over-voltage (not in the datasheet); d30's real breakdown and the dsk16's leakage at 2.4 v (curve not readable as text); how u1 probes d1 for the charge voltage; jlcpcb's placement preview; the original `hotplug.py` was not run from a copy (its loop was re-run inline); erc and drc were not rerun (today's reports in the evidence folder show 0 / 0); the ss54 datasheet was not read.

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

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on d18650: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [preliminary](../../preliminary/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [RowKraft](../../RowKraft/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [updatedSimple](../../updatedSimple/review/antigravity_review_response.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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
| AG-53 d18650 cost chart: title and markers contradict its rows | **Right** | Title and markers say 11, 13 and 17 boats; the model gives 12 ($75.70 against $76.68), 14 ($76.42 against $76.55) and 21 ($65.32 against $65.49), as do the chart's rows and `section.md`. `cost_model.py` never checked the title or markers, so it reported the chart as matching | Fixed, and `cost_model.py` now covers them |
| AG-60 Out-of-date cost figures in d18650 and preliminary text | **Partly right** | d18650: right ($80.43 and $89.76 at 10 boats, $57.37 and $51.84 at 50, B beats RowKraft at 14). preliminary: right that B is not cheapest until 14 (by $0.02 at 13), but its `section.md:183` compares B with RowKraft only and is right at 13. The wrong preliminary sentence is generated by `cost_model.py` | Fixed, the template in `cost_model.py` too |
| AG-61 d18650 overview row: stern white "scaled, not modelled" | **Right** | `build_section.py` still printed it; the figure is modelled with `sim/screens.py`. The key name it cites (`white_cd_basis`) does not exist; the text is the `source` field | Fixed |
| AG-62 d18650 summary: "4.3–7.0 cd and just passes" | **Right** | The table gives 6.83, 5.22 and 4.00 cd with the cap; 4.3–7.0 is from before it | Fixed |
| AG-66 Top-level README: two designs, the only laid-out boards, dates, packages | **Right** | Four designs; more laid-out boards (seven with the bow/stern one); `ai_human_review.md` runs to Dec 13; `requirements.txt` has six direct packages | Fixed |
| AG-68 d18650 `design.json`: BT1's 3D model, tube length | **Partly right** | The 3D model text names the Keystone stand-in, replaced on 2026-12-09: right. The 115 mm is the inside length, still unmeasured, so not wrong | Fixed; the length clarified |
| AG-72 A dated path, two index omissions, a count | **Partly right** | Three of four right. The `assemblyRequired` path in the dated 2026-12-12 review was right when written and stays | Fixed, the dated review left |
| AG-73 `updated:` and last-run dates; 1.09 against 1.08 | **Right** | The 1.09 is only in d18650's `REVIEWS.md` | Fixed |

### Prompt

The user's request:

```text
have ag run consistency check on repo
```

---

<a id="2026-12-10-d18650-final-review-before-the-prototype-order"></a>

## 2026-12-10: d18650 final review before the prototype order (AG-31 to AG-44)

Claude's check of the 14 findings (AG-31 to AG-44) in [Antigravity's final review](antigravity_review.md#2026-12-10-d18650-final-review-before-the-prototype-order), made on 2026-12-11 against commit 99999e4 plus uncommitted changes. [Fable's review](fable_review.md) of the same files (FR-1 to FR-16) was checked at the same time, and where both found the same thing both numbers are given. Nothing was measured on hardware.

### Summary

- **The order had to wait, but for a reason this review missed.** Red and green were on the wrong sides of the boat (Fable, FR-1). The layout was turned round to fix it (DA-27), and Antigravity's fixes went in with that change.
- **Right and fixed:** the USB-C footprint (AG-31, AG-32), the reversed cell at U9 (AG-34), the bare supply pins on the jumpers (AG-36) and two errors in the heat model (AG-42).
- **Right, and waiting for JLCPCB's answer:** which side is soldered first (AG-33).
- **No longer applies:** the cap beside the shell leg (AG-35). J3 moved to the other side of the board.
- **Kept for the first boards or the next version:** the rest.

### What to do next

1. Get a new JLCPCB quote for the changed board and check every polarised part in the placement preview.
2. Send JLCPCB the three notes in `quote.md`: shell legs, red LED polarity, soldering order (DF-6, DF-7, DF-11).
3. On the first boards, do the bench checks in DO-5.
4. Coat the boards by hand before any use on the water (DO-21).

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-31 Solder mask between the USB-C pads too narrow (FR-2) | **Right** | 0.10 mm against JLCPCB's 0.13 mm minimum for white mask. DF-4 gave the old socket's figure | Mask expansion of J1 and J2 set to 0, which leaves 0.20 mm (DF-9) |
| AG-32 Peg slot too narrow, thin ring on the rear shell slots (FR-9) | **Right** | JLCPCB's minimum for an unplated slot is 1.0 mm; ours was 0.65 mm | Round 0.80 mm hole, which clears the oval peg; rear shell pads 1.5 mm long (DF-9) |
| AG-33 Soldering order of the two sides | Right to ask; not a blocker by itself | The legs do stick out 0.5 mm on the cell holder's side, and the holder is heavy. But JLCPCB matched and priced both sides without a remark, and the answer is theirs to give | Both notes written in `quote.md`; DF-11 open until JLCPCB answers |
| AG-34 Reversed cell pulls U9's input to about −4 V (FR-7) | **Right on the fault**, high on the figure | With the chips' own clamp diodes in the model the input reaches −0.40 V, not −4.0 V, against a limit of −0.3 V. Still outside, and our earlier fix DA-18 caused it | R24 moved to VBAT as suggested. Now −0.28 V at worst. The light goes off about 0.05 V earlier (DA-28) |
| AG-35 J3's cap against J1's soldered shell leg | Overstated, now gone | Fable found about 0.9 mm between them along the board, since the cap does not reach the pad. J3 is now at x 14.5 and J1 still at 45.5 | None needed after DA-27 |
| AG-36 Bare supply pins on the jumpers | **Right** | A short there was limited only by U2, at about 3 A | 220 Ω in each pin 1 (R45, R46). 470 Ω would have saved a part number, but 220 Ω holds the setting better against salt water: 82 % of the supply against 68 % (DA-29). It limits a short; it does not stop corrosion |
| AG-37 D36 leaks round U2's cut-off (FR-8) | Likely right | DA-18 assumed 1 µA. The datasheet only gives limits at 60 V, where warm leakage is far higher | No change for the prototypes. Measure it warm (DO-5); a small silicon diode on the next version if it is high |
| AG-38 Plug-in spike; little input voltage to spare (FR-6, FR-10) | Right | The spike was known (DO-18); our 16–27 µs left out the 5.5 V supply, where it is up to 191 µs. The loss in D28 and D29 is new: a 4.75 V supply may charge slowly or not start | DO-18 corrected; tests at 4.75, 5.0 and 5.25 V added to DO-5 |
| AG-39 Targets missed on paper; U9 rated to 80 °C | Right; only U9's rating is new | The rest is DO-1, DO-3, DO-8, DO-16, DO-19 and DL-15. In nav on a 43 °C night the board averages 65 °C (72 °C in the hot case) | U9's temperature added to DO-5 |
| AG-40 D31 may disturb the charger's voltage setting | Possible, not shown | D31's leakage at the pin's probe voltage is not in either datasheet. With the wrong setting the charger could go above 4.20 V | Already the first bench check: watch the voltage to the end of the first charge and stop at 4.25 V (DO-5, DO-20) |
| AG-41 Vias in the holder's pad; none under U1 | First part right | U1 runs at about 55 °C while charging, so it does not need vias | Holder vias moved out of the pad (DL-23) |
| AG-42 Errors in the heat model; ballast resistors with one string open | Right, small | The snubber loss was half of what it should be, and a resistor that is off while charging was heated. A third error turned up while checking: the cell holder's place was fixed in the code. With one red string open, R12 or R13 carries its full 125 mW rating, which is a fault case | `sim/thermal.py` corrected and the heat and brightness set rerun. Ballast resistors unchanged |
| AG-43 Back labels, fiducials near the edge, R36 in the edge zone | Right, small | JLCPCB aligns on its own rails, and the fiducials are a backup. R36 and R39 are known exceptions (DL-17) | Labels tidied with the new layout; the rest left |
| AG-44 Red LED split over three BOM lines; caps not included | Known | The lines have different comments on purpose, and `AGENTS.md` lists the ones to tick. The user buys the caps separately | None |

### Where Claude disagrees with the verdicts on earlier items

- **DF-4, DA-18 and DO-14:** agreed, each was true when written or missed a side effect. DF-9, DA-28 and DA-29 replace the parts that no longer held.
- **Blocker ratings:** of the three, AG-31 and AG-32 were worth fixing before paying. AG-33 is a question.

### Prompt for this response

The user's messages that settled what to change, in order, in answer to Claude's questions about Fable's and Antigravity's findings:

````text
USB-C end up
````

````text
the enclosure is a cylinder, the board can be inserted with either long edge facing forward
````

````text
can you just mirror each side
````

````text
Yes, go ahead
````

````text
just swapping the leds won't work, the green leds need to be on the side with the battery since they're brighter. need to move the leds on each side to the other edge and shift parts to fit. battery should stay as far to left on starboard side while still fitting in enclosure.
````

````text
instead of using FORWARD use BOW
````

---

<a id="2026-12-10-both-designs"></a>

## 2026-12-10: Both designs (AG-1 to AG-30)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on d18650: AG-1 to AG-13, AG-26 to AG-30. The shared findings (AG-26 to AG-30) and the sections that cover both designs are in both designs' copies. The other parts: [preliminary](../../preliminary/review/antigravity_review_response.md#2026-12-10-both-designs). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

Claude's check of the 30 findings (AG-1 to AG-30) in [Antigravity's review of both designs](antigravity_review.md#2026-12-10-both-designs), made on 2026-12-10 against commit 04a7c3e. Antigravity reviewed an earlier state (commit 4bc199d with changes on top), so a few details have moved on: the USB-C sockets are new and the JLCPCB quote is now $279.61.

The checks used the repository's files and simulation results, and the datasheets of U1, U2 and D30 read online. Nothing was measured on hardware, and the long simulations were not run again.

### Summary

- **d18650: nothing found that stops an order of prototypes.** The one possible fault that could have stopped the charge lights working, reversed LED pins on the charger (AG-3), is not there: the datasheet shows them wired as they are on the board.
- **Preliminary board: the PCBWay order was out of date** (AG-14, W1279800AS1V1). Its files were from before the fixes made later that day. It was cancelled, unpaid, on 2026-12-10.
- **The lights still do not meet the COLREG cut-off across the bow** (AG-2, AG-16). This was known for d18650 and missing from the preliminary design's records. The tube decides it, not the board.
- **New and useful:** the charger's input margin at plug-in (AG-5), the driver's low-voltage stop (AG-9), current into U2 from a reversed cell (AG-10), the green limit (AG-28), the old battery temperatures (AG-24) and the PCBWay order.
- **No schematic, board or fab file was changed.** The actions were records, report text, one small calculation and extra tests for the first boards.

### What to do next

1. Done: the out-of-date PCBWay order is cancelled (AG-14).
2. On the first d18650 boards, add these to the bench checks (DO-5): 4.20 V at the end of charge and both charge LEDs, VBUS when a live USB cable is plugged in, charging from weak supplies, red light near a 3.0 V cell, the green LEDs' colour, and one board with its cell put in backwards.
3. Measure a real tube before changing LEDs or currents (DO-3, CS-3).

### d18650

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-1 Nav runtime 4.7 h, not 6 h | Right, known | DO-1. No 18650 cell reaches 6 h at full brightness; the 8 hour jumper is for boats under 12 m | None |
| AG-2 No sector cut-off; the report overstates the fin | Right, mostly known | DO-16 is open, not decided as the review says. The wording was too kind: with the fin, 0.5 cd of red and 0.6 cd of green are left at 20°, and about 2 cd at 10°. The suggested septum on the centreline would not help by itself: the board already closes the centreline, and the stray light is the frosted wall's own glow. It takes a screen outside, and a clearer tube | Corrected the report, DO-16 and the ISO 19009 note |
| AG-3 Charger LED pins possibly reversed | **Wrong** | The IP2312U datasheet (V1.0, page 9, Fig. 5) draws each LED from pin to ground: the pins source current, as D31 and Q8 need. It also shows the charge-voltage resistor sharing pin D1 with the LED, and no resistor means 4.20 V | Recorded as DO-20; both are checked on the first board |
| AG-4 2 nm not reached through some walls | Right, known | DO-3. The 4.4 cd in DA-5 is the figure at the time of that decision, and the row points to the newer one | None |
| AG-5 Surge diode D30 clamps above U1's limit | Partly right | D30 starts to conduct at 6.4–7.0 V and holds 9.2 V at 21.7 A; U1 allows 6.5 V, or 9 V for under 10 µs. The board does have the damper U1's datasheet recommends against plug-in spikes (R28, C23). Calculated: with ordinary cables on a 5.0–5.25 V supply the input passes 6.5 V for at most 3 µs; with a very low resistance cable for 16–27 µs, below 9 V. The diode would not save U1 from an adapter that holds too high a voltage | Added `designs/d18650/sim/hotplug.py` and DO-18: measure it; add an over-voltage cut-off on the next version if needed |
| AG-6 Cell 60.8 °C in the hot case; thermistor reads warmer than the cell | Figures right, not new | DO-8 gives 54–61 °C, and you accepted it. The thermistor does slow charging early in warm weather, on the safe side, and the limits in DO-7 already include it | None |
| AG-7 No conformal coating | Right, known | DO-15, optional, priced | None: your decision |
| AG-8 USB-C asks for the default current, charger draws about 1.25 A | Right, known | The charger lowers its current when the supply sags. A supply of 1.5 A or more charges at full speed | Added weak supplies to DO-5 |
| AG-9 Driver could stop before the cell cut-off | Right, small | TI allows the drivers' low-voltage stop to be as high as 2.5 V; the simulation uses the typical 2.2 V. With every limit stacked, U3 would stop at about a 3.04 V cell, against a cut-off at 2.94–3.06 V, so red could blink in the last minutes | Noted in DL-15 and DO-5 |
| AG-10 Reversed cell drives U2's supply pin | Right, small | About 7 mA flows through R8 into a pin rated for -0.3 V; `revpol.py` leaves it out. U2's datasheet lists reversed-battery protection as a feature, but gives no current for this pin. The brief -8.4 V on its VM pin was known (DA-18) | Noted in DA-18; one board to be tested with the cell reversed |
| AG-11 Stern brightness scaled, not modelled | Mostly answered already | `screens.py` traced the present white LEDs: at least 13.2 cd over the stern sector at the reference wall, matching the report's 13 cd. The jumper dimming the stern light too is known | None |
| AG-12 R36 and R39 in the edge zone; tight cell clearance | Right, known | DL-17. The tube's bore is still to be measured (CS-3) | None |
| AG-13 Mismatches in the report text | Partly right | The fin and green limit were wrong. 3.15 against 3.16 cd is the difference between two runs of a random-ray model. The text check is off for d18650 on purpose, and its cost figures are checked by hand (`AGENTS.md`) | Fixed the first two |

### Both designs

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-26 Tube never measured; model leaves out board thickness | Right, mostly known | CS-3, DO-3. The tube's unknowns are far larger than the 1.6 mm board's effect | None |
| AG-27 Simulations leave out some worst-case limits | Right | See AG-9, AG-10 and AG-17. Testing boards tells more than refining the models | Extra bench checks |
| AG-28 Green limit is about 508–509 nm, not 510 | Right | Our own `chroma.py` gives 508 nm inside and 510 nm outside, for LEDs of ordinary spectral width. The green LEDs' groups run to 512.5 nm and JLCPCB cannot choose one | Corrected both reports and the tube test plan; added DO-19 |
| AG-29 Option B costs leave out spares and coating | Right, small | `cost_model.py` says so itself. A quote for the split boards is needed before choosing Option B | None |
| AG-30 Preliminary design lacks `netlist.md`; its quote counts lag | First part right | The quote file already gives the current counts (33 part numbers, 89 surface-mount, 1 through-hole) | Generated `netlist.md` |

### Which board first

I agree with Antigravity: d18650 first. It already has the fixes that PX-18 lists for the preliminary board.

### Prompt for this response

The user's two messages, the first in answer to Claude's offer to check the findings:

````text
Yes, check them
````

````text
when done add an antigravity_review_response.md with your analysis of antigravity's findings and actions taken.
````
