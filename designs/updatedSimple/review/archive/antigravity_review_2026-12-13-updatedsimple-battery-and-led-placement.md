> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-13-updatedsimple-battery-and-led-placement"></a>

## 2026-12-13: updatedSimple battery and LED placement (AG-45 to AG-51)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `a9b8e08`, at the user's request ("have ag-n review battery and led placement for these boards"). It read the repository and worked on copies outside it; it changed no file. The text below is Antigravity's own, as it saved it; only the heading levels were lowered to fit this file. The prompt it was given follows it.

- **Reviewer Model:** Gemini 4 Neon (Medium reasoning effort)
- **Repository & Commit:** `C:\Users\Jim\repos\rowing_lights`, commit `a9b8e08` on `main` (read-only)
- **Boards Reviewed:**
  - `designs/updatedSimple/combined/kicad/updatedSimple.kicad_pcb` (through-hole)
  - `designs/updatedSimple/combined_smt/kicad/updatedSimple.kicad_pcb` (surface-mount variant)
- **Method:** Read background documentation (`README.md`, `design.json`, both `board.json`, `review/REVIEWS.md`, `common/enclosure/tube_measurements_2026-12-12.md`, `fab/bom.csv`, `fab/jlcpcb/bom.csv`, `fab/jlcpcb/cpl.csv`, custom footprints, and renders) and compared against `designs/d18650`. Copied both `updatedSimple.kicad_pcb` boards and `designs/d18650/combined/kicad/boatlight.kicad_pcb` to an external scratch directory (`work/`) and ran KiCad 10.0.8 `pcbnew` Python scripts to extract exact coordinates, pads, nets, courtyards, fabrication outlines, and 3D model references, and to compute tube-bore clearances (including board thickness, lateral play, caliper tolerance, and `-20 °C` cold shrinkage), optical shadowing angles, pad-to-body clearances, and center-of-gravity shifts. Silkscreen text changes were ignored per review scope.

---

### Findings

#### AG-45 — BT1 outer corner has razor-thin clearance in the 56.3 mm bore at datasheet height; README's 55 mm bore figure is optimistic
- **Severity:** High
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - Board outline is `55.0 × 109.0 mm` (`x = 100.0–155.0`, `y = 50.0–159.0`, center `x = 127.50 mm`, thickness `1.60 mm`).
  - `BT1` (`Battery:BatteryHolder_MPD_BH-18650-PC`, `B.Cu`, `rot = -90°`) is centered at `x = 133.50 mm` (`+6.00 mm` aft of board center). With datasheet width `20.9 mm` (`B.Fab` `x = 123.00–144.00 mm`), its outer edge reaches `x = 143.95 mm` (`dx = 16.45 mm` from board centerline).
  - Subtracting `0.80 mm` (half of the `1.60 mm` PCB thickness) from the circular bore height $\sqrt{R^2 - dx^2}$:
    - **56.30 mm nominal bore (`R = 28.15 mm`):** `avail_z = 22.04 mm`. Against the datasheet height of `21.3 mm`, margin is **`+0.74 mm` Z (`+0.60 mm` radial)** centred, dropping to **`+0.26 mm` Z (`+0.21 mm` radial)** when the `55.0 mm` board shifts toward the holder wall by its `0.65 mm` lateral play (`dx = 17.10 mm`).
    - **56.05 mm (`-0.25 mm` caliper tolerance):** **`+0.59 mm` Z (`+0.47 mm` radial)** centred; **`+0.20 mm` Z (`+0.16 mm` radial)** shifted (`+0.525 mm`).
    - **55.71 mm (`-0.25 mm` caliper + `-0.34 mm` HDPE shrinkage at `-20 °C`):** **`+0.38 mm` Z (`+0.30 mm` radial)** centred; **`+0.11 mm` Z (`+0.09 mm` radial)** shifted (`+0.355 mm`).
    - **55.00 mm bore (basis stated in `designs/updatedSimple/README.md` line 17):** `avail_z = 21.24 mm`, which **interferes by `-0.06 mm`** at `21.3 mm` height (contradicting README's claim of "~1 mm clearance at 9.4 mm off-centre", which appears to omit the `0.8 mm` half-board thickness and/or conflate center vs. edge offset).
  - At the `19.1 mm` 3D-model height cited in `README.md`, radial clearance is comfortable: `+2.33 mm` nominal centred, `+1.91 mm` nominal shifted, and `+1.81 mm` cold worst-case shifted.
- **Recommendation:** Measure an actual MPD `BH-18650-PC` sample's height and top-corner profile (square vs. chamfered) and test-fit it in the `56.3 mm` tube before ordering PCBs. If the real part is close to `21.3 mm` with square corners, shift `BT1` `1.5–2.0 mm` toward the board centerline (which still leaves `~8.5 mm` for the `x = 145–155` charger strip) or select a lower-profile holder.

#### AG-46 — BT1 heavily shadows the green (starboard) LEDs abaft the beam, especially on `combined_smt`
- **Severity:** High
- **Boards:** `combined_smt` (severe), `combined` (moderate)
- **Evidence:**
  - `BT1` sits on `B.Cu` (the green / starboard face) with its bow-facing wall at `x = 123.05 mm`, only **`10.58 mm`** from the inner green column (`D14`–`D19`, `x = 112.47 mm`) and **`15.65 mm`** from the outer green column (`D1`–`D6`, `x = 107.40 mm`).
  - On `combined_smt`, the 3528 green LEDs (`TJ-S3528UG6W9TLC2G-A5`) emit from `z ≈ 1.9 mm` above `B.Cu`, so `BT1` towers `19.4 mm` (`21.3 mm` datasheet) or `17.2 mm` (`19.1 mm` model) above the emitter plane. Direct rays from the LED centers to the tube wall are cut off beyond:
    - Inner green (`D14`–`D19`, 6 of 12 LEDs): **`28.6°` abaft the beam** (`31.6°` at `19.1 mm`).
    - Outer green (`D1`–`D6`): **`38.9°` abaft the beam** (`42.3°` at `19.1 mm`).
  - On `combined` (5 mm Cree ovals, emitting tip `z ≈ 8.7 mm`), direct-ray cut-off occurs at **`40.0°` abaft the beam** (inner) and **`51.2°`** (outer) at `21.3 mm` (`45.5°` / `56.4°` at `19.1 mm`).
  - Although COLREGs sidelight coverage ends at `22.5°` abaft the beam, blocking rays from `28.6°` onward casts a large dark shadow onto the aft half of the translucent tube wall (which is the diffusing source seen at `22.5°` abaft the beam). Meanwhile, the red LEDs on `F.Cu` have no holder shadowing, creating red/green aft asymmetry.
  - By comparison, `designs/d18650/combined/kicad/boatlight.kicad_pcb` places its lower-profile (`14.86 mm`) holder `22.84 mm` from the green LEDs (`D1`–`D3`), delaying shadowing until **`52.3°–59.7°` abaft the beam** (`6–13%` aft dimming per `d18650/design.json`).
- **Recommendation:** Run `common/optics/sidelight_cylinder_model.py` (or bench-test in the tube) with `BT1` at `x = 123.05–143.95`, `z = 21.3 mm` to quantify green intensity at `22.5°` abaft the beam on `combined_smt` before committing to fabrication.

#### AG-47 — Protected 18650 length fit is unverified on paper, and mechanical retention of BT1 and the cell is incomplete
- **Severity:** Medium
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - `BT1` (`MPD BH-18650-PC`, body `77.7 mm`, pins `72.9 mm` apart) is paired with Liion Wholesale's protected 3500 mAh cell (`69.1 × 18.6 mm`; alternate KeepPower P1835J `68.9 mm`). As acknowledged in `README.md`, MPD's drawing does not dimension the internal cavity length, leaving `~8.6 mm` total for both end walls, compressed spring, and `+` contact.
  - **Holder retention:** `BT1`'s footprint includes two `3.2 mm` NPTH mounting holes at `(133.50, 87.095)` and `(133.50, 142.705)` (`55.61 mm` apart), completely clear of `F.Cu` components, **but neither `combined/fab/bom.csv` nor `combined_smt/fab/jlcpcb/bom.csv` lists M3 mounting hardware**. Holding a `~48 g` cell plus insertion/removal prying loads solely on two `1.57 mm` solder pins risks fractured solder joints or lifted pads.
  - **Cell retention:** `BH-18650-PC` is an open-top cradle with no clip or strap; shock can cause momentary contact bounce inside the tube, and the cell can fall out whenever the board is removed from the tube to charge.
- **Recommendation:** (1) Physically test-fit the `69.1 mm` protected cell in a sample `BH-18650-PC` before ordering boards. (2) Add two low-profile/countersunk M3 nylon (or insulated-head) screws and nuts to the BOM for `BT1`'s `3.2 mm` holes so the screw heads cannot abrade the cell wrapper. (3) Add a simple zip-tie, O-ring, or Velcro retention strap around the cell/holder if drop-resistance is desired.

#### AG-48 — `combined_smt` JLCPCB `cpl.csv` offsets all 12 red 2835 LEDs by ±0.24 mm; `D13` is stale in both `cpl.csv` files
- **Severity:** Medium
- **Boards:** `combined_smt` (red LEDs), `both` (`D13`)
- **Evidence:**
  - On `combined_smt`, `D7`–`D12` and `D20`–`D25` use `RowKraft:LED_PLCC_2835_REV`, which has asymmetric pads (`pad 1` at `-1.375 mm`, `pad 2` at `+0.90 mm`) around footprint origin/body center `(0, 0)`. The PCB places body centers at `x = 107.41 mm` (`D7`–`D12`) and `x = 112.47 mm` (`D20`–`D25`).
  - `designs/updatedSimple/combined_smt/fab/jlcpcb/cpl.csv` instead outputs pad midpoints: `Mid X = 107.64 mm` for `D7`–`D12` (`+0.23 mm` error) and `112.23 mm` for `D20`–`D25` (`-0.24 mm` error). By contrast, `designs/d18650/combined/fab/jlcpcb/cpl.csv` uses the footprint origin (`48.600 mm`) for the same `C2827313` part. A `0.24 mm` pick-and-place shift on a `0.55 mm` inter-pad gap increases bridging/skew risk during reflow.
  - In addition, `D13` was moved on both PCBs to `(138.65, 56.27)`, but both `combined/fab/jlcpcb/cpl.csv` (`146.88, -68.60`) and `combined_smt/fab/jlcpcb/cpl.csv` (`146.55, -68.60`) still hold its old coordinates (already listed in `README.md`, Open).
- **Recommendation:** Regenerate both `cpl.csv` files from KiCad's footprint origins (not pad midpoints), update `D13`'s coordinates (and `combined/fab/bom.csv` part number per `README.md`), and verify every LED's position and polarity in JLCPCB's 3D placement preview before ordering.

#### AG-49 — On `combined`, opposite-face LED cathode pads sit flush (0.00 mm gap) against adjacent 5.8 mm LED flanges, and bottom LEDs `D12`/`D19` sit 1.11 mm from the bottom edge
- **Severity:** Medium
- **Boards:** `combined`
- **Evidence:**
  - Each row pairs one `F.Cu` (red) and one `B.Cu` (green) `LED_D5.0mm_Clear` at the same `y` (`x = 107.40` outer, `112.47` inner). The distance from each LED's body center to the opposite-face LED's cathode pad (`pad 1`, `/GND`, `1.8 mm` diameter, `r = 0.90 mm`) is `3.80 mm`.
  - With a `5.8 mm` flange diameter (`r = 2.90 mm`, `Fab` `r = 2.95 mm`), the flange rim sits **`0.00 mm`** from the opposite-face `/GND` pad edge. While the epoxy flange is non-conductive and both pads are `/GND`, any proud solder fillet or untrimmed lead tail from the first side will keep the second side's LED flange from seating flush.
  - At the bottom edge (`y = 159.0 mm`), `D12` (`F.Cu`) and `D19` (`B.Cu`) at `y = 154.94 mm` place their `Fab` flanges at `y = 157.89 mm` (**`1.11 mm`** from the bottom edge) and courtyards at `y = 158.22 mm` (**`0.78 mm`** from the edge). `D12` (`x_fab_min = 104.45 mm`) clears the `3.7 mm` bottom-left corner radius (`x = 103.7 mm`), so it does not overhang, but `1.11 mm` is tighter than `d18650`'s `4 mm` keepout.
- **Recommendation:** Trim leads flush on the first-soldered side before seating the opposite-face LEDs (or mount with a small uniform standoff; outer LEDs retain `3.3–4.4 mm` tube-wall margin even at `11.0 mm` height). Verify that `1.11 mm` clears the closed bottom end's inner fillet in the real tube.

#### AG-50 — `BT1` 3D model path is missing in KiCad 10
- **Severity:** Low
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - Both PCBs point `BT1` to `${KICAD10_3DMODEL_DIR}/Battery.3dshapes/BatteryHolder_MPD_BH-18650-PC.step`, which does not exist in KiCad 10.0.8 (only `BatteryHolder_Keystone_1042_1x18650.step` and `BatteryHolder_MPD_BH-18650-PC2.step` ship in that directory). As a result, `BT1` is absent from `fab/render_battery_face.png` on both boards.
- **Recommendation:** Add a verified STEP/VRML model of `MPD BH-18650-PC` (matching the datasheet `21.3 mm` height or measured sample) under `3dmodels/` and update `BT1`'s model path so 3D renders and mechanical exports reflect the holder.

#### AG-51 — Off-centre battery mass shifts CG aft and toward the starboard/battery face, biasing the board into the tight-clearance side of the tube
- **Severity:** Info
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - Modeling the PCB + small parts (`~22 g` at center), `SW1` (`~6.5 g` at `x = -0.9`, `y = -45.1`), and `BT1` + 18650 cell (`~58 g` at `x = +6.0`, `y = +10.6`, `z ≈ +10.5` on `B.Cu`) yields a total mass of `~86.5 g` with CG shifted **`+4.0 mm` aft, `+3.7 mm` downward, and `+7.5 mm` toward starboard (`B.Cu`)**.
  - The downward shift is slightly helpful for stability, while the aft/starboard bias means the board naturally rests against the aft-starboard tube wall — the exact direction that consumes the `0.65 mm` lateral play in AG-45.
- **Recommendation:** Treat the shifted-board clearance (`+0.65 mm` play) in AG-45 as the nominal resting condition when checking `BT1` fit in the tube.

---

### What Checks Out

1. **Red to port / Green to starboard orientation (both boards):** Verified by 3D right-handed vector check and cross-checked against `d18650`. With the cap/USB-C end (`y = 50.0`) up and the LED edge (`x = 100.0`, `<--- BOW` on USB face / `BOW --->` on battery face) facing the bow, `F.Cu` (USB face, Red `D7`–`D12`, `D20`–`D25`) faces **port** and `B.Cu` (Battery face, Green `D1`–`D6`, `D14`–`D19`) faces **starboard**. This matches `d18650` (which mirrors both face and bow edge).
2. **Opaque cap clearance (both boards):** The screw cap covers `y_rel = 0–15.9 ± 0.75 mm` (`16.65 mm` worst case). The highest navigation LEDs (`D1` green, `D20` red) are centered at `y_rel = 26.84 mm` (`Fab` top at `23.89 mm` on `combined`, `25.39 mm` on `combined_smt`), giving **`7.2–8.7 mm` (`combined`) / `8.7–10.2 mm` (`combined_smt`)** clear margin below the cap. Charge LED `D13` (`y_rel = 6.27 mm`) is intentionally under the cap next to `J2`.
3. **Staggered LED geometry, courtyards, and tube-wall clearance (both boards):** All 24 LEDs lie on an exact `7.10 mm` pitch (`y = 76.84–154.94 mm`) in two staggered columns (`x = 107.40` outer, `112.47` inner) with **zero same-layer courtyard overlaps** and **zero PTH-inside-opposite-courtyard violations** among the 24 nav LEDs. Outer-column LEDs clear the `56.3 mm` bore comfortably even when shifted and at `-20 °C`: `+5.60` to `+6.66 mm` margin for `combined` (`8.7 mm` body height; `+3.30` to `+4.36 mm` at `11.0 mm` with standoff) and `+14.05` to `+14.99 mm` for `combined_smt` (`1.9 mm` height).
4. **LED electrical polarity and Cree 5 mm oval beam axis (both boards):** On both PCBs, all 24 navigation LEDs have `pad 1 (K)` on `/GND` and `pad 2 (A)` on `/RED_A`, `/RED_B`, `/GRN_A`, or `/GRN_B`. On `combined`, the leads of all 24 Cree `C5SMF` oval LEDs run horizontally along `X` (fore-aft), placing the `100°` wide viewing axis horizontally and the `45°` narrow axis vertically as intended.
5. **BT1 polarity, SW1 clearance, and tall-part tube clearances (both boards):** `BT1` places `pad 1` (`+`, `/BAT_RAW`, square pad) at the top (`y = 78.65 mm`) and `pad 2` (`-`, `/GND`) at the bottom (`y = 151.55 mm`), matching `d18650`. `SW1`'s body on `B.Cu` (`B.Fab` `y_max = 68.82 mm`) clears `BT1`'s body (`y_min = 76.20 mm`) by `7.38 mm` (`6.16 mm` courtyard-to-courtyard), and `SW1`'s `COM` pad `(118.45, 71.90)` clears `BT1` by `4.3 mm` in Y and `4.6 mm` in X. Tall `F.Cu` parts near the aft edge clear the `56.3 mm` bore even with board lateral play and `-20 °C` shrinkage: `C1`/`C2` (`5 × 11 mm` radial on `combined`, `dx = 24.05 mm`) have `12.63–13.83 mm` available Z (`+1.63` to `+2.83 mm` margin; `+1.13` to `+2.33 mm` at `11.5 mm` with standoff), and `F1` (`MF-R185`, `~15.2 mm` tall, `dx = 21.05 mm`) has `17.02–17.89 mm` available Z (`+1.82` to `+2.69 mm` margin).
6. **Board-to-board parity (`combined` vs. `combined_smt`):** All shared footprints (`BT1`, `SW1`, `J1`, `J2`, `J3`, `U1`, `D26`, `R5`, `R6`) match identically in layer, coordinates, rotation, and footprint ID, and all 24 LED body centers match within `<0.005 mm` in X and Y on the same layers (the only unintended discrepancy is in `cpl.csv`, covered in AG-48).

### Prompt

````text
You are reviewing a hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit a9b8e08 on main). Do not modify, create or delete any file inside that repository, and do not run git commands that change it. Another agent is adding silkscreen labels to these boards at the same time; ignore silkscreen text changes.

Scope: the battery (cell holder BT1 and the protected 18650 cell) placement and the LED placement on both boards of the design "updatedSimple":
- designs/updatedSimple/combined/kicad/updatedSimple.kicad_pcb (through-hole board)
- designs/updatedSimple/combined_smt/kicad/updatedSimple.kicad_pcb (surface-mount variant)
Background: designs/updatedSimple/README.md, designs/updatedSimple/design.json, both board.json files, designs/updatedSimple/review/REVIEWS.md, the renders in each fab/ folder, common/enclosure/tube_measurements_2026-12-12.md (the tube the board fits in: 56.3 mm inside, opaque screw cap over the top 15.9 mm), and the d18650 design (designs/d18650) for comparison. The board is a drop-in replacement for the RowKraft rowing-shell navigation light's board and stands in a translucent tube; the LED edge faces the bow; red shows to port and green to starboard.

Check, with evidence from the board files (coordinates, footprints, courtyards, 3D models) and calculation where you can:
1. Cell holder: fit in the 56.3 mm bore at its off-centre position (both the datasheet height and the 3D model's), clearance to the tube wall and to other tall parts, the cap end, holder orientation and polarity marking, mechanical retention of the cell, whether a protected cell (about 69-70 mm) fits, and its effect on the light (shadowing LEDs, weight balance).
2. LEDs: positions against the board edge and the tube, the two staggered columns, which face each colour is on and whether that puts red to port and green to starboard with the LED edge to the bow, spacing and courtyards, LEDs under the opaque cap (top 15.9 mm of the tube, at the board's top edge y=0 end) or shadowed by the holder or tall parts, orientation and polarity on both boards, and anything that differs between the two boards that should not.
3. Anything else about the battery or LED placement that would stop the board working or fitting.

You may read files, run kicad-cli (C:/Program Files/KiCad/10.0/bin/kicad-cli.exe) or KiCad's Python (C:/Program Files/KiCad/10.0/bin/python.exe) on COPIES you make outside the repository, under C:/Users/Jim/AppData/Local/Temp/claude/s/495813782877/scratchpad/agn/work.

Output: write your review as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/495813782877/scratchpad/agn/review.md. Start it with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and the method. Number findings AG-45, AG-46, ... in order. For each: a short title, severity (Critical / High / Medium / Low / Info), board(s), evidence (file, reference designators, coordinates, figures), and a recommendation. Say plainly when something checks out. Also print a one-paragraph summary to stdout.
````
