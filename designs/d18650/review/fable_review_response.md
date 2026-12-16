# Responses to Fable's reviews of d18650

Claude's checks of the findings in [fable_review.md](fable_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/fable_review_response.md` and every review in `common/fable_review.md`. Responses from before that date use those paths.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-10 | [d18650](#2026-12-10-d18650) | FR-1 to FR-16 | `99999e4` plus uncommitted changes |

---

<a id="2026-12-10-d18650"></a>

## 2026-12-10: d18650 (FR-1 to FR-16)

Claude's check of the 16 findings (FR-1 to FR-16) in [Fable's review](fable_review.md#2026-12-10-d18650), made on 2026-12-11 against commit 99999e4 plus uncommitted changes. [Antigravity's final review](archive/antigravity_review_2026-12-10-d18650-final-review-before-the-prototype-order.md#2026-12-10-d18650-final-review-before-the-prototype-order) of the same files (AG-31 to AG-44) was checked at the same time, and where both found the same thing both numbers are given. Nothing was measured on hardware.

### Summary

- **The main finding is right, and nobody had seen it before.** With the USB-C end up, red and green were on the wrong sides of the boat (FR-1). The user confirmed which end is up, and the layout was turned round (DA-27).
- **Also right and fixed:** the solder mask and peg hole of the USB-C sockets (FR-2, FR-9), the reversed cell at U9 (FR-7), U1's ground pad (FR-11) and the mirrored light model (FR-14).
- **Right, and open until a light is built:** the green colour at low current (FR-3), water on the on/off circuit (FR-4), the charger's input margin (FR-6) and the smaller electrical points (FR-8, FR-10, FR-12, FR-13).
- **Already known:** the three targets missed on paper (FR-5) and the cost (FR-16).
- **None of the findings turned out to be wrong.**

### What to do next

1. Measure the tube's bore and wall before ordering (CS-3, FR-15).
2. On the first boards, do the bench checks in DO-5 and measure the green through the tube at both jumper settings (DO-19).
3. Coat the boards by hand before any use on the water (DO-21).
4. Move the preliminary board's LEDs to the other edge before that board is ordered (PX-20).

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| FR-1 Sidelight colours on the wrong faces | **Right**, the most important finding of any review | The board conventions could not all be true: LED edge to the bow, USB-C end up, and the front face to starboard. The user confirmed that the USB-C end is up. The tube is round, so the board can be turned, but that puts the LED edge aft, which Fable showed is too dim ahead | LEDs of both faces moved to the x 55.8 edge, which now faces the bow. Green stays on the cell's side, because it is the brighter colour (user decision). An arrow with the word BOW is printed on both faces (DA-27, DL-23). The preliminary board has the same fault (PX-20) |
| FR-2 Solder mask between the USB-C pads too narrow (AG-31) | **Right** | 0.10 mm against JLCPCB's 0.13 mm minimum for white mask. DF-4 gave the old socket's figure | Mask expansion of J1 and J2 set to 0, which leaves 0.20 mm (DF-9) |
| FR-3 Green moves toward yellow-green at low current | **Right**, and new | We had used the group limits, which are measured at 350 mA. The shift, about 3.5 nm at 66 mA and 4.5 nm at 39 mA, is Fable's reading of OSRAM's curves; it puts a typical 505 nm part at about the limit | DO-19 corrected: expect a typical reel to be at the limit, not only a rare one. Measure it on the first boards. If it is outside, the next version needs a shorter group or another LED |
| FR-4 Water on the on/off circuit | Likely right; an estimate | The jumper pins were covered (DO-14), these three 100 kΩ nodes were not. It depends on how well the water film conducts | No change for the prototypes: bench use is fine. Coat the boards before any use on the water; consider about 10 kΩ for R20 and R25 on the next version (DO-21) |
| FR-5 Runtime, red range and cut-off missed on paper (AG-39) | Right, known | DO-1, DO-3 and DO-16. The figures agree with ours | None on the board. Measure a real tube first |
| FR-6 Little input voltage to spare for charging (AG-38) | Right | D28 and D29 take 0.30–0.45 V, so a 4.75 V supply may charge slowly or not start | Tests at 4.75, 5.0 and 5.25 V and with a long thin cable added to DO-5 |
| FR-7 Reversed cell pulls U9's input below its limit (AG-34) | **Right** | With the chips' own clamp diodes in the model the input reaches −0.40 V against a limit of −0.3 V. Our earlier fix DA-18 caused it. Minor is a fair rating, but the cure was a single connection | R24 moved to VBAT. Now −0.28 V at worst. The light goes off about 0.05 V earlier, which costs about 1 % of the nav runtime (DA-28) |
| FR-8 D36 leaks round U2's cut-off (AG-37) | Likely right | DA-18 assumed 1 µA. The datasheet only gives limits at 60 V, where warm leakage is far higher | No change for the prototypes. Measure it at room temperature and at 50 °C (DO-5); a small silicon diode on the next version if it is high |
| FR-9 Oval peg holes too narrow (AG-32) | **Right** | JLCPCB's minimum for an unplated slot is 1.0 mm; ours was 0.65 mm | Round 0.80 mm hole, which clears the oval peg (DF-9) |
| FR-10 Plug-in spike longer than recorded (AG-38) | **Right** | DO-18's 16–27 µs left out the 5.5 V supply, where it is up to 191 µs | DO-18 corrected. Measure VBUS at TP3 when a live cable is plugged in |
| FR-11 U1's ground pad and paste too large | **Right**, and new | 2.4 × 3.2 mm against the part's 2.09 × 2.09 mm | Pad and paste now 2.1 × 2.1 mm. No vias under it: U1 runs at about 55 °C while charging at 25 °C (DF-10) |
| FR-12 U2's charge over-current limit is not in its datasheet | Right, and new | It can only be settled by a test | First full charge from empty, watching for a cut-out, added to DO-5 |
| FR-13 No charging below about 11 °C | Right, known as a decision (DA-19) | It protects the cell, but nothing tells the user why charging does not start | What D31 and D32 show in that state added to DO-5. It still has to go into the user's instructions, which are not written yet |
| FR-14 Light model and renders are a mirror image | **Right** | It is the same mistake as FR-1. The model is its own mirror image, so the candela figures were right, as Fable says | `sidelight_cylinder_model.py` and `common/render/light.py` now take the bow edge from `board.json` (`bow_edge`) |
| FR-15 Two tube sizes in use | Right | 55 mm inside for the holder's fit, 57 mm for the light model. Neither has been measured on a real tube | Noted in CS-3: measure first, then use one size in both |
| FR-16 $35 target not met for prototypes | Right, known | CM-4 and CM-6. The extras Fable lists (leg soldering, caps, coating, duty) are in `quote.md` as notes, not in the total | None for the prototypes |

### Where Fable disagrees with earlier conclusions

- **Board conventions, DF-4, DO-18 and DO-19:** agreed. Each is corrected in its own record or replaced by a newer row (DA-27, DF-9).
- **DO-15, coating only optional:** agreed for use on the water. DO-21 now makes it a condition; DO-15 stays optional for the bench.
- **AG-35, J3's cap against J1's shell leg:** Fable is right that it was a tight fit and not a clash. It no longer matters, because J3 moved to the other side of the board.
- **AG-33, soldering order:** agreed that it is a question for JLCPCB and not a blocker (DF-11).
- **AG-36, bare supply pins on the jumpers:** agreed that it is minor and worth the cheap fix. The resistors are 220 Ω and not 470 Ω, because that holds the jumper's setting better against salt water (DA-29).

### Prompt for this response

The user asked for this file on 2026-12-11, after the fixes had been made:

````text
add the review response file for fable like the antigravity one
````

The messages that settled what to change are the same as in the [response to Antigravity's final review](archive/antigravity_review_response_2026-12-10-d18650-final-review-before-the-prototype-order.md#2026-12-10-d18650-final-review-before-the-prototype-order).
