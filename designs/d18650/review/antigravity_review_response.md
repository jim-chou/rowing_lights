# Responses to Antigravity's reviews of d18650

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-18 | [d18650 final design review](#2026-12-18-d18650-final-review) | AG-206 to AG-213 | `9ff691b` |
| 2026-12-14 | [d18650 second independent review](archive/antigravity_review_response_2026-12-14-d18650-second-independent-review.md#2026-12-14-d18650-second-independent-review) | AG-130 to AG-141 | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [d18650 independent review](archive/antigravity_review_response_2026-12-14-d18650-independent-review.md#2026-12-14-d18650-independent-review) | AG-74 to AG-86 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |
| 2026-12-10 | [d18650 final review before the prototype order](archive/antigravity_review_response_2026-12-10-d18650-final-review-before-the-prototype-order.md#2026-12-10-d18650-final-review-before-the-prototype-order) | AG-31 to AG-44 | `99999e4` plus uncommitted changes |
| 2026-12-10 | [Both designs](archive/antigravity_review_response_2026-12-10-both-designs.md#2026-12-10-both-designs) | AG-1 to AG-30; here: AG-1 to AG-13, AG-26 to AG-30 | `04a7c3e` |

---

<a id="2026-12-18-d18650-final-review"></a>

## 2026-12-18: d18650 final design review (AG-206 to AG-213)

Claude's check of the 8 findings in [Antigravity's review](antigravity_review.md#2026-12-18-d18650-final-review) (Gemini 4 Carbon, medium effort), made on 2026-12-18.

Checked against: `9ff691b` (the review was filed in `d1ff93b`). Nothing in the repository was changed apart from this file.

Method: positions, pads, courtyards, board thickness and the title block were read from a copy of `combined/kicad/boatlight.kicad_pcb` with KiCad 10's Python (`pcbnew.LoadBoard`); coordinates below are in the origin frame (KiCad's less (40, 15)). The switch's 3D model was read as text for its z range. Nets and parts come from `netlist.md`, `bom.csv` and `cpl.csv`; the re-close currents from `sim/results_lever.json`; earlier rows from `report/records.py`. No simulation was run again, no datasheet was opened, and nothing was measured on hardware.

### Summary

- **4 confirmed, 3 partly confirmed, 1 rejected, 0 already known in full.** Three findings extend open rows: AG-206 (DF-12), AG-207 (DO-5) and AG-211 (DF-6).
- **The reviewer's verdict (ready to order as a prototype, with conditions) is justified, but two of its conditions rest on wrong facts.** D31 is not a TOGIALED 3528 part (AG-212, rejected), and a 7 mm washer on SW3's screw does not touch J1 (part of AG-209). Neither needs anything before the order.
- **The review's reason for AG-206 is wrong, though its advice is useful.** The switch's 3D model sits flat on the board face; no "1.60 mm air gap" hides a clash. The model's z = -1.60 mm is the board's thickness, because the footprint is on the other copper layer.
- **No finding needs a board change before a prototype order.** One optional addition (a bleeder on VBUS_J5, AG-208) and one footprint tidy-up (AG-209) can go into the next board edit.
- **What the review missed:** nothing new was noticed in this check. The open pre-order rows stay as they are (BO-2, DF-6, DF-7, DF-12, DO-5 among them).

### What to do next

1. Text only, one pass: the four corrections under AG-213, and the "every closing of the lever starts softly" wording (AG-207); then rebuild the report section.
2. Assembly notes: low solder joints or washers under SW3 (AG-206, add to DF-12); protect SW1 when soldering J2's shell legs (AG-211, add to DF-6).
3. At the next board edit: decide on a 5.1 kohm bleeder for VBUS_J5 (AG-208, the user's decision); give SW3's wire pads a courtyard or record the 0.15 mm overrun as an exception in `design.json` (AG-209).
4. When the nav and stern builds are drawn: remove D38 and C27 and tie U5's unused inputs (AG-210).
5. On the first board: the re-close test already listed in `sim/README.md` (AG-207).

### Findings

| Finding | Verdict | Why | To do | Status |
| --- | --- | --- | --- | --- |
| AG-206 J5's solder joints under SW3; 3D model said to hide it | **Partly confirmed** (joint height: fair; the 3D-model claim: wrong) | All six J5 pads lie inside SW3's courtyard. The model's body starts at z = -1.60 mm, which is the far board face, so it sits flat | Assembly note added to DF-12; leave the model alone | Open under DF-12 |
| AG-207 Re-closing the lever within about 100 ms gives a 13 A spike | **Partly confirmed** (figures right, known as a bench item, risk overstated) | `results_lever.json`: 13.3 to 13.6 A at 1 to 3 ms open, 11.5 to 12.3 A at 10 ms, 5.1 A at 100 ms. The review's 13.56 A is the 3 ms figure; its 3.04 V minimum is 3.205 V; the gate parts are R25 and C15, not R41 | Correct "starts softly"; bench test stays | Open under DO-5 |
| AG-208 No bleeder on VBUS_J5 | **Confirmed**, low | VBUS_J5 has only D37 pin 2 and J5 pin 1; J1 and J2 have R39 and R40 | Add 5.1 kohm at the next revision, if wanted | Open (user's decision) |
| AG-209 SW3's wire pad in the edge zone; washer said to touch J1 | **Partly confirmed** (pad: right, 0.15 mm; washer: wrong) | Pad 1 at (50.35, 14.66), 3.2 mm, copper to x 51.95 against 51.80. A 7 mm washer at (40.753, 5.439) clears J1's nearest pad by 0.90 mm and its body by 0.65 mm | Courtyard on the pads or a recorded exception | Open (minor) |
| AG-210 Nav and stern estimates keep D38 and C27 | **Confirmed** as a note | Both `board.json` files are cost estimates with no schematic; their remove lists lack D38 and C27 | When those builds are drawn | Open (low) |
| AG-211 J2's shell legs close to SW1's body | **Confirmed** | 0.50 mm (rear legs) and 0.81 mm (front legs) to SW1's drawn body; the review has 0.56 and 0.72 to 0.87 | Assembly note added to DF-6 | Open under DF-6 |
| AG-212 D31 and D32 polarity, TOGIALED 3528 | **Rejected** | D31 is a TUOZHAN 2835, C2827313, since DA-24. Only D32 is the TOGIALED 3528, and its part number is C440443, not C440439. The review's coordinates match neither part | None beyond DF-7 and BO-2 | Closed |
| AG-213 Stale text and board fields | **Confirmed** | J3's pins point to the bottom edge, not the top; silk says "Charge", not "Charging"; the title block names J4, which is gone; stackup says ENIG, the quote lead-free HASL | Text now; title block and finish at the next edit | Open |

### AG-206: J5's solder joints under SW3

**Partly confirmed.** SW3 (`SW_Vsize_Flat_Bottom`) is at (29.175, 9.4), with its body on the face opposite J5's. J5's four signal pads, at (26.65, 12.28), (29.15, 12.28), (26.65, 14.28) and (29.15, 14.28), and its two shell pads, at (21.88, 9.57) and (33.92, 9.57), all lie inside SW3's courtyard (x 13.93 to 44.43, y -0.56 to 19.36). So the switch sits on J5's solder side, which is why DF-12 (open) already says to fit J5 first and cut its pins flush. The height of the joints themselves, which the review adds, is a fair point: a joint left proud tilts the switch and moves the lever's operating point.

The review's explanation is wrong. It says the 3D model floats 1.60 mm above the board and so hid the clash. `SW_V_SimRoller_Bottom.wrl` has its body from z = -0.6299 to -4.685 in the file's 0.1 inch units, which is -1.60 to -11.90 mm. The footprint is on B.Cu and the body is on the F.Cu side, and the board is 1.6 mm thick (`pcbnew`), so z = -1.60 mm is the F.Cu surface: the model sits flat on the board, as the real switch does.

To do: add to DF-12's assembly text: keep J5's joints low or file them flat, or put a thin washer under SW3 at each screw, then check where the lever switches. Do not move the 3D model. Open under DF-12.

### AG-207: re-closing the lever within about 100 ms

**Partly confirmed.** `sim/results_lever.json` (the final summary) gives these peak currents through the lever on re-closing after it has been open for:

| Open for | Peak |
| --- | --- |
| 1 ms | 13.26 to 13.51 A |
| 3 ms | 13.38 to 13.62 A |
| 10 ms | 11.51 to 12.33 A |
| 30 ms | 6.76 to 6.89 A (3.77 A with 1 mA load on the rail) |
| 100 ms | 5.08 to 5.18 A (0.37 A with 1 mA) |
| 300 ms | 3.28 to 3.32 A |

So the numbers are real, and the highest over the whole run is 14.86 A. The details in the review are off: 13.56 A is the 3 ms case, not the 10 ms one; the lowest cell voltage is 3.205 V, not 3.04 V; and the gate network is R25 and C15 on Q6_GATE (with Q6 pin 1), not "R41·C15". The risk is overstated: the spike charges about 20 µF through a step of about 2 V, a few tens of microjoules per event into the contact, and Q6 takes 2.2 to 2.4 mJ. From memory, not checked today, the V-15 lever switch is rated for 15 A inrush on its normally-open contact. `sim/README.md` line 47 already lists the re-close test, with a scope on VBAT and VLED, as a bench test.

What is wrong in the repository is the sentence in `design.json` that "every closing of the lever starts softly": that holds only after the lever has been open for some hundreds of milliseconds.

To do: correct that sentence (and the same claim in the report section, if present) to say a bounce or re-close within about 100 ms is not softened, with the simulated peaks. No board change. The bench test stays open under DO-5.

### AG-208: no bleeder on VBUS_J5

**Confirmed, low.** VBUS_J5 has two pins: D37 pin 2 and J5 pin 1. VBUS_J1 and VBUS_J2 have R39 and R40, 5.1 kohm, and `design.json` (`usb_inputs`) gives diode leakage as the reason for them. The same reason applies to J5. One slip in the review: the 5.1 kohm line (C27834) has 8 parts today (R1 to R4, R24, R39, R40, R41), not 7.

To do: add a 5.1 kohm resistor from VBUS_J5 to GND at the next revision (schematic through `sch_apply.py`, board, `bom.csv`, a new `cpl.csv` row, `netlist.md`), or solder one across J5's pins on the prototypes, if the user wants it. Not a hazard: nothing reads that pin. Open, the user's decision. The same point is AG-201 on bowstern_smt.

### AG-209: SW3's wire pad in the edge zone; the washer

**Partly confirmed.** SW3's pad 1 (/VSW) is at (50.35, 14.66) and is 3.2 mm across, so its copper reaches x 51.95; the edge zone ends at 51.80 (`design.json` line 113, `edge_keepout`). The footprint draws no courtyard round its two wire pads, so a courtyard check passes. The overrun is 0.15 mm of a wire pad at a point where the tube leaves about 14.5 mm of height, so nothing collides; but `design.json` says every part other than the listed exceptions keeps the zone, and this pad does not.

The washer part is wrong. The right-hand screw hole is at (40.753, 5.439). J1's nearest shell pad, 1.0 x 1.5 mm at (45.01, 2.39), is 4.40 mm away at its nearest point, its rear pad 4.68 mm, and J1's body edge (x 44.90) 4.15 mm. A 7 mm washer has a 3.5 mm radius, so it clears the pad by 0.90 mm and the body by 0.65 mm.

To do: at the next footprint or board edit, either add courtyards round SW3's wire pads and move the pad 0.15 mm, or add SW3's wire pad to the exceptions in `edge_keepout`. Open, minor.

### AG-210: nav and stern estimates keep D38 and C27

**Confirmed as a note for later.** `nav/board.json` and `stern/board.json` say they are cost estimates with no schematic or layout, and their lists of parts to remove do not include D38 or C27. If the logic supply moves to VBAT in those builds, both parts go, and U5's inputs at pins 1 (PWR_BTN), 3 (MODE_SEL), 5 and 9 (MODE_POR) lose their drivers and must be tied. D38 (C7420360) is $0.2244 in `quote_lines.json`; whether it also carries an extended-part fee was not checked.

To do: nothing on the combined board. When either build is drawn, remove D38 and C27 from its estimate and tie the unused inputs. Open, low.

### AG-211: J2's shell legs close to SW1

**Confirmed.** J2's shell pads come through to F.Cu at (4.81, 2.39) and (13.79, 2.39), 1.0 x 1.5 mm, and (5.17, 8.33) and (13.43, 8.33), 0.9 x 1.5 mm. SW1 is on F.Cu at (9.3, 4.65), with its drawn body from x 6.12 to 12.48 and y 1.5 to 7.8. Measured today, the rear legs are 0.50 mm from the body and the front legs 0.81 mm; the review has 0.56 and 0.72 to 0.87. DF-6 (open) requires those legs to be soldered from F.Cu, so an iron works within a millimetre of a plastic switch. SW1's height was not checked.

To do: add to DF-6's assembly text: solder J2's legs from the outboard side with a fine tip, and shield SW1 (polyimide tape) while doing it. No board change. Open under DF-6.

### AG-212: D31 and D32 polarity

**Rejected.** The finding treats D31 and D32 as two TOGIALED 3528 LEDs. D31 has been a TUOZHAN red 2835 (C2827313, footprint `LED_PLCC_2835_REV`) since DA-24 on 2026-12-10, and `design.json` (`indicators`) says so; it is at (16.15, 2.3), `cpl.csv` "bottom, 270", and is covered by DF-7. Only D32 is a TOGIALED 3528: C440443 (the review gives C440439), at (17.98, 7.15), "bottom, 90", pin 1 the cathode on GRN_FULL_K. The review's coordinates, (16.15, 0.95) and (23.50, 3.50), match neither part. The footprint's note that the datasheets disagree about the cathode mark is real, and it is why BO-2 already requires D32's dot to be checked in JLCPCB's placement preview.

To do: nothing new. Closed. BO-2 and DF-7 stay open as they are.

### AG-213: stale text and board fields

**Confirmed**, all four parts:

- J3 (`PinHeader_1x03_XKB_P2.00_RightAngle_SMD`, at (34.5, 32.0)) has its pads at y 32.0 and its pins from y 36.24 to 40.34, toward the bottom edge. `report/section.md` line 45 says "pins toward the top edge".
- `design.json` line 180 quotes the silkscreen as "Charging"; the board says "Charge".
- The board's title block is rev 2.0, dated 2026-12-09, and its comment names "jumpers J3/J4"; J4 is on neither the board nor the netlist.
- The board's stackup has `copper_finish` "ENIG"; `quote.md` orders lead-free HASL. This was raised in the response to AG-130 to AG-141 as well.

To do: correct `section.md` and `design.json` now and rebuild the report; correct the title block and the stackup finish at the next board edit (`common/fab/board_apply.py`). None affects the gerbers. Open.

### Could not be checked

- The lever switch's inrush rating (AG-207) and SW1's height (AG-211): no datasheet opened.
- Whether D38 carries an extended-part fee at JLCPCB (AG-210).
- The exact wording the review quotes from `design.json` line 188 about the switch sitting flat was not found word for word.
- Nothing was measured on hardware, and no simulation was run again.

### Prompt

The review was started with:

```text
python common/review_brief.py d18650 --focus "final design review before ordering"
```

This check was asked for with:

```text
have ag-c do final design review of the bowstern_smt, d18650, and rowkraft usb-c designs, have fable review when done
```
