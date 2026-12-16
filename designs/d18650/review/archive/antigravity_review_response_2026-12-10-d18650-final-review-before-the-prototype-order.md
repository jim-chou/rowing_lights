> Archived from [`antigravity_review_response.md`](../antigravity_review_response.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-10-d18650-final-review-before-the-prototype-order"></a>

## 2026-12-10: d18650 final review before the prototype order (AG-31 to AG-44)

Claude's check of the 14 findings (AG-31 to AG-44) in [Antigravity's final review](antigravity_review_2026-12-10-d18650-final-review-before-the-prototype-order.md#2026-12-10-d18650-final-review-before-the-prototype-order), made on 2026-12-11 against commit 99999e4 plus uncommitted changes. [Fable's review](../fable_review.md) of the same files (FR-1 to FR-16) was checked at the same time, and where both found the same thing both numbers are given. Nothing was measured on hardware.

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
