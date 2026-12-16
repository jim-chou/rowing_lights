> Archived from [`antigravity_review_response.md`](../antigravity_review_response.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-13-updatedsimple-battery-and-led-placement"></a>

## 2026-12-13: updatedSimple battery and LED placement (AG-45 to AG-51)

Claude's check of the 7 findings (AG-45 to AG-51) in [Antigravity's review](antigravity_review_2026-12-13-updatedsimple-battery-and-led-placement.md#2026-12-13-updatedsimple-battery-and-led-placement), made on 2026-12-13 against `a9b8e08` and the commits after it (D13's placement rows were fixed in `0768ea4` while the review ran). Nothing was measured on hardware.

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
