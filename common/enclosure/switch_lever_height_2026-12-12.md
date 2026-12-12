# Lid-switch lever height above the board's top edge (2026-12-12)

The question: on the two old boards, how far does the lid-pressed snap-switch lever reach above the board's top edge (y = 0, the USB and switch end, under the lid)? Three figures for each board:
- **FP**: the lever free, lid off.
- **OP**: the switch just turns on. This is the highest the lever can be while the switch is on, so it is the **maximum height when activated**. The lid's liner has to come down to at least this height for the light to turn on.
- **TTP**: fully pressed. The lever is lowest here.

Heights are in mm above y = 0, measured along the tube axis, which is the direction the lid presses.

## Result

| Board | Lever | FP (free) | **OP (max height while on)** | TTP (fully pressed) | Basis |
|---|---|---|---|---|---|
| Water Buffalo "Beacon 2-4-11" | Straight hinge lever, about 35 mm, square end, no curl | **6.4 ± 0.8** (measured) | **3.7 ± 1.3** | about 2 ± 1 | FP from the photo. OP and TTP from Omron's hinge-lever data, applied to the measured switch position |
| RowKraft Beacon (c.2012) | Simulated-roller lever: about 32.5 mm, hook at the tip | about 10 ± 2 (estimate) | **7 ± 1.5** | about 4.6 ± 1.3 (taped-down lever in a photo) | OP from Omron's simulated-roller data at the measured switch position. TTP measured on RowKraft's own photo, where tape holds the lever down |

- **The two boards differ mainly in the lever.** Water Buffalo uses a straight hinge lever. RowKraft uses a simulated-roller lever with a hooked tip, which sits about 3 mm higher at the same switch position.
- **Switch position:** the same on both boards to within about 0.5 mm. The silkscreen outlines match.
- **Edges:** neither lever overhangs a long edge. The contact point is 5.5 mm (Water Buffalo) and about 7.8 mm (RowKraft) in from the long edge at x = 55 (USB-face frame). Both levers lie wholly above y = 0, beyond the far end of the switch body. The body's top corner overhangs y = 0 by 0.8–1.3 mm.
- **Lid travel:** to switch the light on, the lid liner must come within about 3.7 mm of the top edge on Water Buffalo and about 7 mm on RowKraft. Its last useful stop is about 2 mm (Water Buffalo) and about 4.6 mm (RowKraft). Below that it presses the lever against its stop, which may be why the levers bend.

## Switch and datasheet geometry

The switch is a BAOLIAN V-size switch, laid flat on the battery face and held by two screws. The lever therefore swings in the plane of the board, and the lid pushes the contact point straight along the board's length.

Omron V data, read on 2026-12-12. Omron's V-154-1C25 is this generation's simulated-roller V-15. The geometry matches the V-164 / V-15G4 drawings:

| Item | Simulated roller (V-164-1□5; V-15G4-1□5-K) | Hinge lever (V-162-1□5; V-15G2-1□5-K) |
|---|---|---|
| Lever length, upper mounting hole to contact point | 32.6 ± 0.8, R3.5 hook | 35.6 ± 0.8 |
| OP, measured from the **lower** mounting-hole centre, normal to the body | 18.7 ± 1.2 | 15.2 ± 1.2 (K: 15.2 +2.6/−3.2) |
| PT max | 4.0 (K: 3.3) | 4.0 (K: 3.3) |
| OT min | 1.6 (K: 2.3) | 1.6 (K: 2.3) |
| MD max | 1.5 (K: 0.8) | 1.5 (K: 0.8) |
| OF max / RF min | 125 / 14 gf | 125 / 14 gf |
| FP, TTP | Not given | Not given |

Body: 27.8 × 15.9 × 10.3 mm. The holes are 22.2 apart along the body and 10.3 apart across it. The upper hole is 2.8 from the lever side and 2.8 from the terminal end; the lower hole is 2.8 from the far end and from the bottom. The lever pivots about 8.1 mm from the upper hole, so the arm to the contact point is about 24.5 mm (simulated roller) or 27.5 mm (hinge lever).

Omron gives FP only as "≈ OP + PT" (PT is a maximum) and TTP only as "≤ OP − OT" (OT is a minimum), so neither is a datasheet value. The Baolian is a copy and is not held to Omron's tolerances.

## Method

### Switch position on the board (both boards)

The silkscreen corner marks of the switch outline lie on the board, so perspective does not shift them.
- **RowKraft** (`reference/bottom_mirrored_upper.jpg`, grid × 1.083 / 1.073): bottom corners at (13.7, 17.4) and (41.2, 15.1). Those are 27.6 mm apart (the body is 27.8), with the body tilted −4.8°.
- **Water Buffalo** (`water_buffalo_battery_face.jpg`, corrected for perspective as below): (13.65, 17.37) and (41.36, 15.05), which is 27.81 mm at −4.8°.

Both are in the USB-face frame. From them:
- Water Buffalo holes: upper (15.34, 4.08), lower (38.32, 12.48).
- RowKraft holes in `README.md`, from the nut photo: (15.55, 4.14) and (38.70, 12.06), which gives −6.0°. The two fits differ by about 0.6 mm in height at the lever tip. That difference is included in the uncertainty.

For a point s mm along the body from the upper hole and t_L mm above the lower hole:

    y = L_y + (s − 22.2)·sin θ − t_L·cos θ          (θ = −4.8° … −6.0°)

### Water Buffalo: free lever measured

1. **Board plane.** I fitted straight lines to the four board edges in `water_buffalo_battery_face.jpg`, with the photo turned the right way up by its EXIF tag (1512 × 2016). Line scatter was 0.4–1.3 px. Their four intersections give a homography to the 55 × 109 mm outline. The two silk marks land within 0.2 mm of the model.
2. **Camera position.** Raised points appear shifted towards the lid end. I fitted a camera foot position and height to seven known points: two screw heads (h ≈ 11.8 mm), three body top-face corners (h = 10.3) and two silk marks (h = 0). The fit puts the camera foot about 23 mm beyond the board's bottom edge, near its centre line and the camera about 207 mm above the board, with 0.4 mm rms residual. The parallax is large: about −7 mm at the switch's top face.
3. **Lever.** The lever is a 4.3 mm wide strip standing on edge, from about 3 to 7.3 mm above the board. In the photo it shows as a band. I took the band's upper edge at h = 7.3 and its lower edge at h = 3.0, and corrected each:
   - Tip: (49.5, −6.4) from the upper edge and (49.1, −5.7) from the lower edge, which agree to within the lever's 0.5 mm thickness.
   - Root: (36.0, −3.55).
   - The lever is straight and rises 11.9° from the board's x axis, 7.1° above the body axis.
   - In the switch frame, the tip is at s = 34.95 (Omron hinge lever: 35.6 ± 0.8) and t_L = 17.9.
   - The tip has no hook, here or in `water_buffalo_usb_face.jpg`, where the lever shows past the top edge behind the yellow LED. So this is a hinge lever, not a simulated roller.
4. **Uncertainty:** ±0.8 mm on the free height. That covers the camera fit (0.4), the lever height on its edge (±1 mm of height gives ±0.4) and the homography (±0.3).
5. **OP:** t_L = 15.2 ± 1.2, which gives 3.7 ± 1.3 mm. Check: FP − OP = 2.7 mm, within PT max 4.0. PT max alone puts OP no lower than 2.4 mm.
6. **TTP:** OP − OT_min gives no more than 2.1 mm. With the lever flat on the body (t_U ≈ 3.3), the tip is at about 2.2 mm, so TTP is about 2 ± 1 mm.

### RowKraft: lever seen only in RowKraft's own photo

The rectified photos stop at about y = −4.3 mm and do not show the lever. Its tip is around y = −5 to −10, and parallax moves it further out of the frame.

RowKraft's photo S6 shows the green face of a lit bow board. It is 1244 × 2560 px; I viewed it in the browser at 2× and measured from a screenshot.
- **The lever is taped down.** Green masking tape runs over the lever side of the body. In S6 and S7 (stern board) the LEDs are lit with the boards out of the tubes, so the switch is held on. That explains the tape noted in `rowkraft_nav_board_2026-12-09.md` §6.
- **The lever** comes off the far end of the body and ends in a hook, a simulated-roller type.
- **Measurement.** I fitted an affine map for the board plane to four points (two silk corners and the two spare holes beside the switch), with 0.3 mm residual. Parallax came from the two screw heads: −0.30 mm in y per mm of height. Checks on the body edges came out within about 1 mm.
- **Readings:**
  - Hook top at s = 32.4 (Omron: 32.6) and t_L = 15.3–16.6, depending on which edge of the lever (h = 3–7.3) the outline shows.
  - That is (47.2, −4.6 ± 1.2) in board coordinates.
  - The straight part sits 0.6–1.0 mm above the body top, as a fully pressed lever would.
  - This is the taped-down position: **4.6 ± 1.3 mm**.
- **OP:** Omron's simulated-roller OP of 18.7 ± 1.2 at the measured switch position gives 7.6 (θ = −6.0°) or 7.0 (θ = −4.8°), so 7.3 ± 1.3. If the taped position is TTP, then OP = TTP + OT, with OT ≥ 1.6 and typically up to about 3, which gives 6.2–7.6. Combined, OP is **7 ± 1.5 mm**.
- **FP:** OP + PT, where PT is up to 4.0 and the Water Buffalo lever's PT is about 2.7. That gives about 10 ± 2 mm, with an upper limit near 12.5. No photo of a free RowKraft lever was found, so this is the least certain figure.
- **Hook height differs from Omron's.** The hook rises about 2.3 mm above the straight part in S6, against about 4.8 mm in Omron's drawing. The Baolian hook may be smaller than Omron's, which would put the RowKraft figures at the lower end of their ranges.

## Limits

- Water Buffalo: FP is measured; OP and TTP rest on Omron data and the board may differ. RowKraft: no free lever was seen, and S6 is only about 11 px/mm.
- A caliper reading, with the board on the bench and the lever free and pressed until it clicks, would replace all of this.
- The lid pushes 5–6° off the switch's own actuation direction. That is included in the figures (cos 6° = 0.995) and makes no practical difference.

## Sources (checked 2026-12-12)

- Omron, V-series snap action switch catalogue, pages 130–131 (thermoplastic simulated-roller and hinge-lever models) and 133 (thermosetting "-K" models): https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2584/V_Series_Snap_Action%20Switch.pdf
- Omron, V Miniature Snap Action Switch (older "-K" datasheet), pages 3 and 6: https://assets.rs-online.com/v1698873340/Datasheets/f10532437ac896bc16293aa3e91b7ca9.pdf
- RS listing for V-154-1C25 (simulated roller, 1.23 N operating force): https://uk.rs-online.com/web/p/micro-switches/6822777
- RowKraft photo S6, bow board lit, lever taped: https://rowkraft.com/wp-content/uploads/20230216_185430-scaled.jpg
- RowKraft photo S7, stern board lit, lever taped: https://rowkraft.com/wp-content/uploads/20230216_185543-scaled.jpg
- Repository photos: `designs/RowKraft/reference/bottom_mirrored_upper.jpg`, `top_rectified_upper.jpg`, `water_buffalo_battery_face.jpg`, `water_buffalo_usb_face.jpg`.
