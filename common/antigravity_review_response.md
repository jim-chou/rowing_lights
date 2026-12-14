# Responses to Antigravity's reviews

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-13 | [updatedSimple battery and LED placement](#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | `a9b8e08`, then `0768ea4` |
| 2026-12-10 | [d18650 final review before the prototype order](#2026-12-10-d18650-final-review-before-the-prototype-order) | AG-31 to AG-44 | `99999e4` plus uncommitted changes |
| 2026-12-10 | [Both designs](#2026-12-10-both-designs) | AG-1 to AG-30 | `04a7c3e` |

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

### Preliminary design

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-14 PCBWay order is out of date | **Right, important** | The order went in at 8:05 am on 2026-12-08. The fixes for flat packs (R25), the turn-on dip (R26, C23) and the overloaded red LEDs (D32, D33, R2, R4) came at 11:06 am and 1:40 pm. The submitted parts list has none of them. The quote file said to upload again but not plainly that the order must not go ahead. The narrow solder mask at U5 and U8 was known (PX-13) and is workable | Order cancelled; recorded in BO-1 and the PCBWay quote file |
| AG-15 No battery temperature check while charging | Right, already decided | PX-15: you decided against a thermistor, with charging at 10–35 °C in the open. The 46.9 °C figure is for a closed tube, where the sockets cannot be reached. Charging below 10 °C still depends on the user | None |
| AG-16 No sector cut-off; 2 nm fails warm | Right | 2 nm when warm was known (PX-16). The cut-off had never been recorded for this design. Calculated now: about 3 cd of each colour 30° onto the wrong side | Added PX-17 and a paragraph in the report |
| AG-17 Slow edges into U5 and U8; capacitors on U5's outputs | Right, overstated | Both are outside the datasheet, and the earlier review gave 10 ms where one is 100 ms. A clear input that chatters only clears again, and the output surge lasts a few µs, so a prototype should work | Corrected the earlier review (N4); PX-18 |
| AG-18 Nav runtime 5.1 h; green too dim for its rating on the 1 nm option | Right, known | PR-S2, PR-S8 | None |
| AG-19 Thin margin on boost diodes and inductors | Right for a next version | The diodes are rated 40 V against an open-LED limit of up to 39 V. Inductor peaks are 0.5 A in simulation against a 1.05 A rating; only a fault reaches the 1.44 A switch limit | PX-18 |
| AG-20 Battery plug may be wired the other way round | Right, small | The board has a "+" at the right pin and survives a reversed pack, but the light stays off until the wires are swapped | Added PX-19 |
| AG-21 No conformal coating | Right, known | As AG-7 | None |
| AG-22 Cut-off with little hysteresis | Right, known | PR-S5. The flip-flop latches, so it does not chatter; d18650 has the better circuit | PX-18 points to it |
| AG-23 No leakage with USB unplugged | Agreed | Not a fault | None |
| AG-24 Old 49 °C temperatures in `design.json` | Right | The report text was already correct | Replaced with the 43 °C results |
| AG-25 Two light models in one report; joint counts | Noted | The report says which model each table uses. The 236 joints are labelled surface-mount only, so leaving out the through-hole pins is correct | None |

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
