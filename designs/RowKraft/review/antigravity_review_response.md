# Responses to Antigravity's reviews of RowKraft

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-14 | [RowKraft second independent review](#2026-12-14-rowkraft-second-independent-review) | AG-142 to AG-154 | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [RowKraft independent review](archive/antigravity_review_response_2026-12-14-rowkraft-independent-review.md#2026-12-14-rowkraft-independent-review) | AG-101 to AG-115 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |

---

<a id="2026-12-14-rowkraft-second-independent-review"></a>

## 2026-12-14: RowKraft second independent review (AG-142 to AG-154)

Finding numbers: the review's R-1 to R-13 are filed as AG-142 to AG-154 (R-n = AG-141+n).

Claude checked the 13 findings (AG-142 to AG-154) in [Antigravity's review](antigravity_review.md#2026-12-14-rowkraft-second-independent-review) on 2026-12-14, against `b0237db` on `netlabel-versions`. The only uncommitted change was to `common/ai_human_review.md`, which is outside this design. Positions were read from copies of both boards with KiCad 10's Python (`pcbnew.LoadBoard`). The USB face of the USB-C board was rendered from a copy with `kicad-cli pcb render`, which draws SW1's model with its nuts. Values come from `netlist.md`, the parts lists, `stern_white.md`, `sim/runtime_model.py` and the ERC and DRC reports run on 2026-12-14. `common/fab/variant_check.py` was read and run with `--help` only, because a normal run appends to the performance log; the build parts lists were compared with a separate script. One datasheet wording was looked up on the web (the MCP73831's output capacitor). No other datasheet was opened. As the user asked, each finding that holds was compared with the real RowKraft and Water Buffalo boards in `reference/`. The real board has been in production and in use for over ten years, so where the drawing matches it, that record counts for more than a calculation. No hardware was built or measured.

### Summary

- **One new fault, and it must be fixed before the USB-C board is ordered (AG-142, High holds).** D14, the SS54 added by RX-18, sits under the hex nut of SW1's right-hand M3 screw on the USB face. Measured from the nut's centre (138.203, 63.361): D14's drawn body edge is 2.74 mm away. A 5.5 mm nut reaches 2.66 to 2.75 mm across its flats and 3.01 to 3.18 mm at its corners. So the nut fits only with one flat facing D14, and it cannot turn. A nut driver does not fit. The diode would end up holding the nut against the tightening torque. The render shows the nut's corner on D14's body. The real board has nothing that close to its nut except the USB-B shell on one side. This affects every build that fits D14: bow, sealed, stern and the JLCPCB build quoted at $136.96. It does not affect `usbb`.
- **The review's short circuit does not hold.** The photos show no washer (`switch_side.jpg`, `top_rectified_upper.jpg`). The screw sits in a non-plated hole and has no net. The nut clears D14's /VBUS pad by 0.16 mm, but the body lies between the nut and the pad. The fault is mechanical, not electrical.
- **Three more problems were left behind by RX-18, all confirmed.** First, `usbb`'s `differs` list in `board.json` leaves out D14, D16 and R9. `variant_check.py` drops the Qty column before comparing, so it cannot see a part that is fitted in one build and not in another (AG-143). Second, the four `combined_usbc/fab` renders date from `f27311c` (2026-12-13), before RR-9 and RX-18 (AG-144). Third, the schematic note added in `6e05e8f` lies over C2's GND label (AG-154).
- **Eleven findings right, one partly right, none not shown, one wrong.** Seven of the right ones repeat records: AG-145 to AG-151 are RX-10, RR-10, AG-102 to AG-111, RX-7 and RX-15, and the drawing matches the real board for all but the switch current. The wrong one is AG-153. The MCP73831 datasheet allows a 4.7 µF aluminium electrolytic at the output for up to 500 mA, and the real board has used the same capacitors for ten years.
- **What the review missed:** a courtyard around the nuts would flag J1 on both boards, because the real board's nut sits beside the USB-B shell. Any keep-out added for the nuts has to allow for that (see "What to do next").

### What to do next

1. **Before ordering USB-C boards:** move D14 clear of the right-hand nut with `board_apply.py`. Its body should end at least 0.5 mm outside the nut's corner circle (3.18 mm radius, so body edge 3.7 mm or more from (138.203, 63.361)). Better, keep it outside about 4.3 mm so that a nut driver fits. That means D14 about 1 mm or more lower, or turned and moved east, with R5, R6 and the "On: Charging" legend moved if needed. Not laid out here. Then edit D14's `cpl.csv` row, regenerate the gerbers and the renders, look at them, and check the JLCPCB 2D preview again. The BOM lines and the price do not change.
2. Draw the two nuts on SW1's footprint so that the next check can see them. An `F.Fab` hexagon is enough for the render-and-look step. An `F.CrtYd` circle would let DRC catch the next part placed there, but it also adds a courtyard overlap with J1 on both boards. That overlap matches the real board and would have to be accepted, like RR-4.
3. In `combined_usbc/board.json`: add D14, D16 and R9 to `usbb.differs` and correct its description (D16 fitted; D14 and R9 not). Remove the stale clauses in `status`. Add the `jlcpcb` build, which is RR-12.
4. In `variant_check.py`: compare whether each ref is fitted (Qty 0 or more than 0) between builds, and raise its version.
5. Regenerate and look at the four `combined_usbc/fab` renders, after step 1.
6. At the next schematic change: move the RX-18 note off C2's GND label, add the new nets to the net-name note (VBUS_J1, VBUS_J2, VBUS_J3, CC1, CC2, CC1_J3, CC2_J3), and clear RR-12.
7. On the first boards, as before: charge time and U1's temperature, the cell's fit, the stern LEDs' currents, and the switch in use. Add: idle-port VBUS while charging, if J3 is fitted with J2.

### Findings

| Finding | Verdict | Analysis | Against the real board | Action |
| --- | --- | --- | --- | --- |
| AG-142 SW1's right nut collides with D14 | **Right**; the short is wrong | SW1 is at (126.625, 59.4), rotation 0. Its right NPTH hole is at (138.203, 63.361), and the nuts are on the USB face (F.Cu side, the same side as D14). This follows from the README, `make_models.py` (nut from z 0 to 2.4 on the top face) and the photos. D14 (D_SMA, F.Cu) is at (140.0, 67.6), rotation 0, with its drawn body at x 137.7–142.3, y 66.1–69.1. Distance from the hole centre to the body edge: 2.74 mm. The M3 nut is 5.32–5.5 mm across flats (2.66–2.75 mm radius) and 6.01–6.35 mm across corners (3.01–3.18 mm). With a flat facing D14 the clearance is 0.09 mm, or an overlap of up to 0.01 mm. A corner overlaps the body by 0.27–0.44 mm. A real SS54 body may be narrower than the drawn one; across the SMA range (2.29–2.92 mm wide) a corner still overlaps by up to 0.40 mm, and at best clears by only 0.08 mm. Pad 1 (/VBUS) ends 3.34 mm from the centre, 0.16 mm beyond the nut's corner. The nut cannot turn, and D14's body becomes the stop against the tightening torque. A 5.5 mm nut driver (about 7.5–9 mm across, not measured) cannot reach down past D14, which is about 2 mm tall against the nut's 2.4 mm. The render of a copy shows the nut's corner on D14. DRC misses it because SW1's footprint has no courtyard on the USB face. The washer short is wrong: no washer is used, and the screw has no net. Other copper near the nut: a /STAT via 3.46 mm from the centre and a /VBUS track 3.74 mm away, both clear and under mask | Departs from the real board. Its nuts sit straight on the board with no washer (`switch_side.jpg`). The nearest parts are the USB-B shell on one side, about 0.5 mm away, and D13 and its legend, about 3 mm away (`top_rectified_upper.jpg`). Nothing sits under the nut's footprint | RR-13, open: move D14 before ordering (step 1); nut outline on SW1's footprint (step 2) |
| AG-143 `usbb.differs` leaves out D14, D16, R9; `variant_check.py` ignores Qty; stale `status` | **Right**, severity overstated (bookkeeping) | Between `fab/bom.csv` and `fab/usbb/bom.csv`, D14 goes from 1 to 0, D16 from 0 to 1 and R9 from 1 to 0. Their other columns are equal, and the list holds only J1, J2, R5 and R6. `parse_bom` keeps every column except Designator and Qty (line 151), so the check passes. `status` still says J3 is "wired in parallel" (RX-14 wording) and that "gerbers and renders not regenerated yet": the gerbers were regenerated (`1c0da96`, `0211fc5`) but the `fab` renders were not. The missing `jlcpcb` build is known (RR-12). The README's "Builds" table has the right parts for `usbb` | Not applicable | RX-19: `board.json` and `variant_check.py` (steps 3, 4) |
| AG-144 Stale renders in `combined_usbc/fab/` | **Right** | `render_usb_face.png`, `render_battery_face.png` and the two `usbb/` renders were last changed in `f27311c` (2026-12-13 06:42), before `f4f0f85` (RR-9) and `6e05e8f` (RX-18). `board_top.svg` and `board_bottom.svg` were updated in `6e05e8f`, but they are layer plots and do not show SW1's 3D nuts. So the step that would have shown AG-142 is the one that was skipped | Not applicable | RX-19: regenerate after RR-13 (step 5) |
| AG-145 Stern build: current sharing, shorted LED, run time, beam | **Right**, known | 19.3 mA per LED (24.3 mA for a low-Vf batch) and 7.3 h are in `stern_white.md` and RX-10. 6.9 h at 950 mAh follows. The review uses the green curve's 18 ohm per LED; with five LEDs sharing the node, a 0.1 V lower LED takes about 4.9 mA more, not 5.5 mA. That gives about 24 mA, or about 29 mA on a low-Vf batch, over the 25 mA rating. This is an estimate, not modelled per LED. The shorted LED (2.1 W) and the all-round beam are AG-103 and AG-107 | The same circuit: six LEDs on one resistor, with reds at about 23 mA, for ten years | None (RR-10, RX-10). Measure each LED's current on a first stern unit; 10 ohm stays the option |
| AG-146 U1 thermal limit at 500 mA beside C1 | **Right**, known | (5.0 − 3.0…3.2) × 0.5 A = 0.9–1.0 W on `combined`. With D14's 0.35–0.4 V, about 0.7–0.8 W on `combined_usbc`, so the diode takes about 0.2 W off U1. The chip then reduces its own current, as AG-102 found. The review's regulation temperature was not checked | The same SOT-23-5 on thin tracks beside an electrolytic (RR-10) | None. Time a charge on the first board |
| AG-147 No reverse-cell, fuse or USB clamp | **Right**, known | None of these parts is in either `netlist.md` | The same (CS-2, RR-10) | None |
| AG-148 Bow builds under the switch's 160 mA minimum | **Right**, known | 87–93 mA on a full cell (README, `runtime_model.py`). The "about 30 mA" at the end was not rechecked | Differs: the real board drew about 180 mA | None (RX-12, AG-104) |
| AG-149 Jauch cell 0.2 mm a side and 0.15 mm from the bottom edge | **Right**, known | As AG-110: 35.2 mm between the LED bodies against 34.8 mm; 52.5 mm from y 106.35 reaches y 158.85, against the edge at 159.0 | The real 603450 also fills the space from LED to LED and down to the edge (`cell.jpg`) | None (RX-9, RR-10). Trial fit |
| AG-150 D13's leads under SW1's base | **Right**, known | DRC on the copy: 8 `pth_inside_courtyard` on `combined_usbc` (J1's 6 plus D13's 2 at (138.65, 53.73) and (138.65, 56.27)), 6 on `combined`. The README has the cut-flush step (RR-11). The review's new point: say it in `jlcpcb/quote.md` too | The real switch rested on J1's cut pins (`under_switch.jpg`) | Add one line to `combined_usbc/fab/jlcpcb/quote.md` (RX-19) |
| AG-151 JLCPCB bow build: green dimmer than red | **Right**, known | 3.6 cd against 5.3 cd with C331033 and 47 ohm (RX-7, AG-111). Green colour as AG-107 | Not comparable: different LEDs | None: the user's choice |
| AG-152 SS54 headroom; bleeders against leakage | **Partly right** | Headroom: right but small. At 4.75 V less 0.1 V in the cable and about 0.25 V across the diode near the end of charge, VDD is about 4.4 V against a 4.2 V cell, so the charge still ends. A port below the USB minimum (4.5 V) may not finish. Leakage: the 0.5 mA figure is the maximum at the full 40 V. At about 4.6 V of reverse bias it is far lower, so the review's figure does not show that 157 µA is reached. It applies only when J3 (D15, R10) is fitted beside J2; the bow build fits neither D15 nor R10. Not measured | Not on the real board (one USB-B, no diode) | Measure idle-port VBUS if J3 is ever fitted with J2 (step 7) |
| AG-153 Electrolytic C1, C2 against the datasheet's ceramics | **Wrong** | The MCP73831 datasheet says that a 4.7 µF ceramic, tantalum or aluminium electrolytic at the output is usually enough for stability up to 500 mA (wording found on the web, not in Microchip's own PDF). The 10 µF parts are above that. Cold ESR without a cell was not measured, and the review did not show it either | The same Rubycon-class 10 µF 25 V electrolytics on the real board for ten years (README, RR-2) | None |
| AG-154 Schematic note overlap, stale notes, warnings | **Right** (mostly known) | In `combined_usbc/kicad/schematic.png` the RX-18 note covers C2's GND label. It does not reach D16's text, as the review says it does. The net-name note at the bottom still lists only the base board's nets. ERC has 88 warnings (73 off-grid, 15 library-symbol) on both boards; DRC is 29 (`combined`) and 30 (`combined_usbc`) as recorded. The 700C note, the "Green straw-hat" value and the Amphenol file are RR-12, which `6e05e8f` did not clear | Not applicable | RX-19 (schematic note); RR-12 stays open |

### Where Claude disagrees with the review's verdicts on earlier items

- **RX-18 "Done":** agreed that the work is not finished, but RX-18 should not be reopened. Its electrical change is sound, as the review itself says in "Sound". The D14 placement is a new fault (RR-13), and the left-over files are RX-19. RX-18's Outcome should point to both.
- **RR-9 and `board.json` `status`:** agreed. RR-9's fix holds; the "gerbers and renders not regenerated" clause is half stale. The gerbers were regenerated, the `fab` renders were not.
- **RR-12:** agreed. `6e05e8f` changed both KiCad files and cleared none of the leftovers. The row stays open.
- **`common/SharedReviewSummary.md`, AG-101 to AG-115 row:** agreed. "0 so far (… proposed, RR-9)" is out of date: RR-9 was fixed on the board in `f4f0f85`, and RX-18 (`6e05e8f`), which grew from AG-108, changed it again. The count should be 2.

## Proposed REVIEWS.md rows (not part of the response)

New rows, in a new section "Outside review (2026-12-14, second)" or added below RR-12:

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| RR-13 | Open | 2026-12-14 | USB-C board: D14 under SW1's right-hand nut (AG-142) | D14 (SS54, RX-18) at (140.0, 67.6) has its body 2.74 mm from the centre of SW1's right M3 hole (138.203, 63.361), on the USB face where the nut sits. The nut reaches 2.66–2.75 mm across its flats and 3.01–3.18 mm at its corners, so it fits only with one flat toward D14, cannot turn, and leaves no room for a nut driver. The diode would hold the nut against the tightening torque. No short: no washer is used and the screw has no net. DRC cannot see it, because SW1's footprint has no courtyard on that face; the render shows it. The real board has nothing under its nuts. Affects bow, sealed, stern and the JLCPCB build, not `usbb`. Fix before ordering: move D14 so its body is at least 3.7 mm (better 4.3 mm) from the hole centre, with R5, R6 and the legend if needed. Then the `cpl.csv` row, gerbers, renders and the 2D preview. Draw the nuts on SW1's footprint (F.Fab; an F.CrtYd circle would also flag J1 on both boards, as on the real board) | `designs/RowKraft/review/antigravity_review_response.md`, AG-142 |
| RX-19 | Open | 2026-12-14 | USB-C board: records left behind by RX-18 (AG-143, AG-144, AG-150, AG-154) | `board.json` `usbb.differs` lacks D14, D16 and R9, which differ only in Qty, and its description and `status` are stale. `variant_check.py` drops Qty, so it passed: make it compare fitted or not fitted. The four `combined_usbc/fab` renders predate RR-9 and RX-18 (`f27311c`); regenerate them after RR-13. The RX-18 schematic note covers C2's GND label, and the net-name note lacks the new nets. Add the cut-flush step to `jlcpcb/quote.md` | `designs/RowKraft/combined_usbc/board.json`, `common/fab/variant_check.py`, AG-143 |

Existing rows to change:

- **RX-18:** add to the Outcome: "**2026-12-14 (AG-142):** D14's place puts it under SW1's right nut: RR-13, open, before ordering. Records left behind: RX-19."
- **RR-9:** change "Gerbers and renders not yet regenerated" to "Gerbers regenerated (`1c0da96`, `0211fc5`); the `fab` renders not yet (RX-19)".
- **RR-10:** add to the Item: "repeated as AG-145 to AG-149 in the second review", with no change to the decision.
- **RR-12:** add: "`6e05e8f` changed both KiCad files without clearing these (AG-154)."
- Outside this file: in `common/SharedReviewSummary.md`, the AG-101 to AG-115 row's "changed the board" should be 2 (RR-9 in `f4f0f85`, RX-18 in `6e05e8f`). Add a row for AG-142 to AG-154 with the counts below.

## Counts

- **Right (11):** AG-142, AG-143, AG-144, AG-145, AG-146, AG-147, AG-148, AG-149, AG-150, AG-151, AG-154. Seven are known: AG-145 to AG-151.
- **Partly right (1):** AG-152
- **Not shown (0):** none
- **Wrong (1):** AG-153
- **Changed the board:** 0. Proposed: move D14, with R5, R6 and the legend as needed (RR-13); draw the nuts on SW1's footprint.

### Request

The user's requests:

```text
Run separate agn reviews for each design
```

```text
File and check
```
