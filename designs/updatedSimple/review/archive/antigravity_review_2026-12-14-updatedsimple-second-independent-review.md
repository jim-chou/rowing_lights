> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-updatedsimple-second-independent-review"></a>

## 2026-12-14: updatedSimple second independent review (AG-155 to AG-168)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `b0237db` (branch `netlabel-versions`) plus one uncommitted change to `common/ai_human_review.md`, which is not part of any design, at the user's request ("Run separate agn reviews for each design"). It is the second Neon review of this design on 2026-12-14; the first was on `d2acfd9`. d18650, RowKraft and updatedSimple were reviewed at the same time, each by its own run, in about 7 minutes (14:58 to 15:05); preliminary was left out because it is archived. It had no shell: it was given today's ERC and DRC reports for each board, the design's git log and its file list, and used its file tools only. It changed no file in the repository. It numbered its findings U-1 to U-14; they became AG-155 to AG-168 when the review was filed, and nothing else in its text was changed. The prompt it was given follows it; "U-1" there is the number AG-155 here.

### Review metadata

- **Model & reasoning effort:** Gemini 4 Neon (Medium)
- **Repository & commit:** `C:\Users\Jim\repos\rowing_lights`, commit `b0237db` on branch `netlabel-versions` (read-only; no files in the repository were modified)
- **Design reviewed:** `designs/updatedSimple` (`bow/`, `bow_smt/`, `bowstern_smt/`)
- **Method:** Independent review (Step 1) was completed and saved to this file before opening any prior review files. Inspected `README.md`, `designs/README.md`, `designs/updatedSimple/README.md`, `design.json`, all three `board.json` files, all three `kicad/netlist.md` files, custom footprints in `RowKraft.pretty/`, `updatedSimple.kicad_pro`, `bow_smt/kicad/updatedSimple.kicad_pcb` (tracks, vias, zones, silkscreen), all `fab/` BOM, CPL, quote, and commit-stamp files, `sim/runtime_model.py`, `sim/results_runtime.json`, `sim/smt_variant.json`, all six board renders (`render_usb_face.png`, `render_battery_face.png`), and the provided `evidence/` ERC, DRC, file list, and git log. In Step 2, compared all Step 1 findings against `designs/updatedSimple/review/REVIEWS.md`, `antigravity_review.md`, `antigravity_review_response.md`, and `common/SharedReviewSummary.md`, tagged each finding `New` or `Known (<ID>)`, and verified fixes recorded since commit `d2acfd9`.

---

### 1. Verdict

**Not ready to order as prototypes yet — `bow` and `bowstern_smt` are close, but several pre-order checks and one or two small fixes are needed first.**

Before placing a JLCPCB prototype order:
1. **Verify physical fit of `BT1` (`MPD BH-18650-PC`)** with the reference 69.1 mm protected 18650 cell inside the 56.3 mm ID tube (cavity length is not dimensioned on the datasheet, and calculated tube-wall clearance is only 0.21–0.74 mm at 21.3 mm height).
2. **Verify unchecked JLCPCB 2D placement preview rotations** before ordering: `D13` (0805 yellow LED, `C2296`) on both `bow_smt` and `bowstern_smt`, plus `D14`–`D19`, `D20`–`D25`, `J4`, `J5`, `R9`, `R10` on `bow_smt`.
3. **Decide on `U1`'s 1.6 mm solder hole on `bow_smt` / `bowstern_smt`:** either replace the 1.6 mm open hole with tented thermal vias for JLCPCB reflow, or confirm with JLCPCB / plan to inspect and hand-fill the hole after delivery.
4. **For `bowstern_smt` bow mode:** decide whether to update green bank resistors `R1`/`R8` (e.g., toward 18 ohm) or measure the 2835 green LEDs first, since the current 10 ohm values yield 7.3 h on an 85% cell and a 0.57–0.66 red/green ratio on the datasheet curve.
5. **Plan to bench-test `D53` VBUS headroom on the first board** across both a 5.0 V adapter and a 4.75 V / long-cable USB source (UX-15 reduced TP4056 `VCC` by ~0.42–0.45 V at 1 A).

---

### 2. Findings

| ID | Short title | Severity | Proven / Suspected | Board(s) | New / Known |
| --- | --- | --- | --- | --- | --- |
| AG-155 | Reverse-cell clamp exceeds TP4056 BAT abs max (-0.3 V) and D26/F1 thermal race is unverified | High | Suspected | All three | Known (UR-9, AG-118, UX-7) |
| AG-156 | `bowstern_smt` bow mode misses 8 h aged-cell runtime (7.3 h) and 1.25x red/green balance | High | Proven | `bowstern_smt` | Known (UR-13) |
| AG-157 | Unverified JLCPCB `cpl.csv` polarity rotations on `D13` (SMT) and `bow_smt` LEDs/jumpers | High | Suspected | `bow_smt`, `bowstern_smt` | Known (UX-6, UX-9, UX-10, AG-52, AG-122) |
| AG-158 | U1's 1.6 mm un-tented hole in pasted EPAD risks solder wicking and thermal throttling in reflow | High | Suspected | `bow_smt`, `bowstern_smt` | Known (UX-11, AG-119) |
| AG-159 | Per-socket Schottky `D53` cuts TP4056 `VCC` headroom, risking early dropout or UVLO chatter | High | Suspected | All three | **New** (introduced in `6e05e8f` / UX-15) |
| AG-160 | Tight tube clearance (0.26–0.74 mm) and unverified cavity length for `BT1` (masked by 19 mm 3D stand-in) | High | Suspected | All three | Known (UR-1 / AG-45, UR-3 / AG-47, AG-50, UX-7) |
| AG-161 | `bow_smt` 4-hour mode (~3.5–3.7 W) unsimulated thermally; parallel green LEDs risk current hogging | Medium | Suspected | `bow_smt` | Known (UX-10, UR-7, UR-8 / AG-117) |
| AG-162 | No tube optics / sector cut-off analysis; 525 nm green outside COLREGs; low `bowstern_smt` 8 h red | Medium | Proven | All three | Known (UR-2 / AG-46, UX-10, AG-124, CS-2) |
| AG-163 | No charge temperature cut-off (`TEMP` grounded); leaving `SW1` ON floats cell at 4.20 V or stalls trickle | Medium | Proven | All three | Known (UX-11, AG-123; UR-6 / AG-116) |
| AG-164 | Unidirectional TVS `D55` (`SMAJ5.0A`) uses bidirectional schematic symbol (`A1`/`A2`) | Low | Proven | All three | **New** (introduced in `6e05e8f` / UX-15) |
| AG-165 | Stale documentation and JSON metadata after 2026-12-14 updates (`f4f0f85`, `6e05e8f`, `b0237db`) | Low | Proven | All three | **New** (new stale lines after UR-12) |
| AG-166 | `bow` through-hole `D13` leads protrude directly under `SW1` base | Low | Proven | `bow` | Known (AG-59, AG-128) |
| AG-167 | Missing `LCSC`/`MPN` fields on most schematic symbols; no base `fab/bom.csv` or `builds` block on `bow_smt` | Low | Proven | All three | Known (AG-129); **New** (`bow_smt` `builds` block) |
| AG-168 | `results_runtime.json` reports combined ballast power for `smt` 8 h mode; SPICE models unlinked | Info | Proven | `bow_smt`, `bowstern_smt` | **New** (`results_runtime.json`); Known (`README.md` for SPICE) |

#### AG-155: Reverse-cell clamp exceeds TP4056 BAT abs max (-0.3 V) and D26/F1 thermal race is unverified
- **Severity:** High | **Suspected** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **Known (UR-9, AG-118, UX-7)**
- **Evidence:** In all three `kicad/netlist.md` files, `BT1.1 (+)` feeds `F1` (`1812L200/16GR`, 2 A hold / 4 A trip, max 2 s trip at 8 A) to `VBAT`, where `D26` (`SS54`, 5 A 40 V Schottky, SMA) clamps `VBAT` to `GND` and `U1.5 (BAT)` connects directly to `VBAT`. With a reversed cell, `D26` conducts 4–10 A until either the cell's internal OCP (typically 10–15 A on a "10A" protected cell) or `F1` opens. At 4–10 A, `SS54` drops 0.55–0.85 V, pulling `U1.5 (BAT)` to `-0.55 V` to `-0.85 V` — past the TP4056 datasheet absolute maximum rating of `-0.3 V`. Furthermore, if cell/holder resistance limits fault current to 5–7 A (below cell OCP), `F1` can take several seconds to trip while `D26` dissipates ~3–5 W in an SMA package; at 3.0–3.5 A (e.g., a partially discharged reversed cell), `F1` is in its indeterminate band (2 A hold / 4 A trip) and may not trip promptly while `D26` overheats.
- **Recommendation:** Bench-test a reversed cell (both full and half-charged) on a sacrificial prototype to verify whether cell OCP or `F1` trips first and whether `U1` and `D26` survive. If true reverse-polarity immunity is needed in a later revision, replace the crowbar with a series P-MOSFET in the battery path.

#### AG-156: `bowstern_smt` bow mode misses 8 h aged-cell runtime (7.3 h) and 1.25x red/green balance
- **Severity:** High | **Proven** | **Boards:** `bowstern_smt` | **Known (UR-13)**
- **Evidence:** In `designs/updatedSimple/sim/results_runtime.json` (`bowstern_bow`), with `R2`/`R7 = 6.8 ohm` (6 TUOZHAN reds) and `R1`/`R8 = 10 ohm` (12 TOGIALED 2835 greens on the datasheet curve), full-cell current is `580 mA`, runtime to 3.0 V is `8.6 h` (`7.3 h` on an 85% aged/cold cell — below the 8 h target), and `red_over_green` is `0.66` at start dropping to `0.57` at 8 h (outside the design's own 1.25x balance criterion, `0.80`–`1.25`). At 8 h, bare red intensity drops to `5.7 cd` vs `10.0 cd` green.
- **Recommendation:** Measure sample TOGIALED 2835 green (`C440448`) and TUOZHAN red (`C2827313`) `I-V` and luminous intensity on the first prototype, then adjust `R1`/`R8` (model suggests ~18 ohm) to restore red/green balance and >8 h aged-cell runtime.

#### AG-157: Unverified JLCPCB `cpl.csv` polarity rotations on `D13` (SMT) and `bow_smt` LEDs/jumpers
- **Severity:** High | **Suspected** | **Boards:** `bow_smt`, `bowstern_smt` | **Known (UX-6, UX-9, UX-10, AG-52, AG-122)**
- **Evidence:** `bow_smt/fab/quote.md` (2026-12-14 10:43) and `bowstern_smt/fab/quote.md` (lines 7, 82) confirm that only `D53`, `D55`, `R15`, `U1`, `D26`, `D27`, `J4` (on `bowstern_smt`), and `bowstern_smt`'s LEDs were checked in JLCPCB's 2D preview. `D13` (0805 yellow LED `C2296`, `cpl.csv` rotation `90`) has never been checked in JLCPCB's preview on either SMT board (`README.md` line 131). On `bow_smt`, the inner red column `D20`–`D25` (`C17189008`, rotation `0`), the turned green LEDs `D1`–`D6` (`0`) and `D14`–`D19` (`180`), and `J4`/`J5` (`90`) have not been zoomed-in and verified in JLCPCB's preview (`bow_smt/fab/quote.md` line 9). If `C2296` is rotated 180 degrees in JLCPCB's library relative to KiCad, `D13` will be soldered backwards and never light.
- **Recommendation:** Inspect every polarized part (`D13`, `D1`–`D25`, `J4`, `J5`) at high zoom in JLCPCB's 2D/3D placement preview before submitting any order.

#### AG-158: U1's 1.6 mm un-tented hole in pasted EPAD risks solder wicking and thermal throttling in reflow
- **Severity:** High | **Suspected** | **Boards:** `bow_smt`, `bowstern_smt` | **Known (UX-11, AG-119)**
- **Evidence:** `RowKraft.pretty/ESOP-8_3.9x4.9mm_P1.27mm_EP2.3x3.1mm_SolderHole1.6mm.kicad_mod` (lines 15–16) defines `pad "9"` as both a `2.3 x 3.1 mm` SMD pad with `"F.Paste"` and a concentric `1.6 mm` plated through-hole (`drill 1.6`) with `"*.Mask"` (un-tented on both sides) and `(zone_connect 2)` (solid). While this hole makes sense for hand-soldering `bow`, on `bow_smt` and `bowstern_smt` (which are machine-assembled by JLCPCB on both sides), reflow paste printed across a 1.6 mm open hole can wick through the barrel, causing solder voiding under the TP4056 exposed pad or solder balls on the bottom side. Without a well-soldered thermal pad, TP4056 dissipating ~1.0–1.5 W at 1 A will hit its 145 °C thermal regulation and throttle charge current.
- **Recommendation:** On `bow_smt` and `bowstern_smt`, replace the 1.6 mm hole with an array of small thermal vias (e.g., 4 x 0.3 mm drill, tented on B.Mask) or confirm with JLCPCB's DFM team and inspect/rework the hole on prototypes.

#### AG-159: Per-socket Schottky `D53` cuts TP4056 `VCC` headroom, risking early dropout or UVLO chatter
- **Severity:** High | **Suspected** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **New**
- **Evidence:** Commit `6e05e8f` (UX-15) inserted `D53` (`SS54`, MDD 5 A 40 V Schottky) in series between `J2` (`VBUS_J2`) and `U1.4 (VCC)` (`VBUS`). At 1.0 A charge current, `SS54` drops ~0.40–0.45 V (`README.md` line 28). With a nominal 5.00 V USB supply and 0.15 V cable drop, `VCC = 4.43 V`. With an in-spec low-end 4.75 V USB supply and a 0.25–0.35 V cable drop, `VCC` falls to `3.95–4.08 V` — right at the TP4056's 4.0 V maximum UVLO threshold, risking UVLO oscillation (turn on -> 1 A load drops `VCC` below UVLO -> turn off -> repeat). Even at nominal `4.43 V`, TP4056's ~0.6 ohm internal PMOS pass FET enters dropout once `VBAT` reaches ~`3.83 V` (cell OCV ~3.65 V, after `F1` + cell resistance), slowing the second half of CC charging beyond the 5-hour estimate. (At 100 mA termination, `SS54` drop falls to ~0.30 V, so `VCC ≈ 4.43–4.68 V`, allowing charge to still finish at 4.20 V once current tapers.)
- **Recommendation:** Measure `VBUS_J2`, `VBUS` (`U1.4`), `VBAT`, and charge current on the first prototype across both a 5.0 V wall adapter and a 4.75 V / long-cable USB source. If UVLO chatter or slow charging occurs, either drop `I_CHG` slightly (e.g., `R4 = 1.5 k` -> 800 mA) or use a lower-`V_F` Schottky / ideal-diode if multiple sockets are needed.

#### AG-160: Tight tube clearance (0.26–0.74 mm) and unverified cavity length for `BT1` (masked by 19 mm 3D stand-in)
- **Severity:** High | **Suspected** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **Known (UR-1 / AG-45, UR-3 / AG-47, AG-50, UX-7)**
- **Evidence:** `BT1` (`MPD BH-18650-PC`) is placed 6.0 mm off-center (`x = 133.5 mm`, board center `127.5 mm`). With width 20.9 mm, its outer wall sits at `16.45 mm` from tube centerline (`17.10 mm` with 0.65 mm board side play in the 56.3 mm ID tube). At its datasheet height of `21.3 mm` above B.Cu (`22.1 mm` from centerline), the tube wall radius `sqrt(28.15^2 - x^2)` is `22.84 mm` centered (`0.74 mm` clearance; `0.60 mm` radial per UR-1) and `22.36 mm` shifted (`0.26 mm` clearance; `0.21 mm` radial per UR-1) — leaving almost no margin for tube ovality, PCB bow, or holder tilt. The KiCad 3D model uses the 19.0 mm sister part (`BH-18650-PC2`), masking this in renders (`README.md` line 138). Additionally, the holder's internal cavity length is not dimensioned on MPD's drawing (`README.md` line 15), so fit with the 69.1 mm protected cell is unverified.
- **Recommendation:** Test-fit a physical `BH-18650-PC` sample with the reference 69.1 mm protected cell inside an actual RowKraft tube before ordering boards.

#### AG-161: `bow_smt` 4-hour mode (~3.5–3.7 W) unsimulated thermally; parallel green LEDs risk current hogging
- **Severity:** Medium | **Suspected** | **Boards:** `bow_smt` | **Known (UX-10, UR-7, UR-8 / AG-117)**
- **Evidence:** In `results_runtime.json` (`smt_4h`), full-cell draw is `884 mA` at `3.84 V` (`3.39 W` in LEDs/resistors/D27 + `0.12 W` in cell, ~3.5–3.7 W total inside a sealed translucent plastic tube right beside the 18650 cell). No thermal simulation exists (`README.md` line 65 notes cell temp may exceed 60 °C above ~30 °C ambient). Additionally, 6 green LEDs (`C440448`, 60 mA max) share each 5.6 ohm resistor (`R1`, `R8`) directly in parallel with no individual ballasting. On a low-`V_F` batch (2.8 V), average green current is 35.8 mA (41 mA on a 0.15 ohm cell); if one LED in a bank has a 0.15–0.20 V lower `V_F` than its neighbors (or runs hotter), it can hog >55–60 mA and exceed its rating.
- **Recommendation:** Measure cell and LED temperatures in a closed tube in 4-hour mode at room temperature and extrapolate to summer ambient (35 °C) before approving 4-hour mode for summer use; measure individual green LED currents across a bank.

#### AG-162: No tube optics / sector cut-off analysis; 525 nm green outside COLREGs; low `bowstern_smt` 8 h red
- **Severity:** Medium | **Proven** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **Known (UR-2 / AG-46, UX-10, AG-124, CS-2)**
- **Evidence:** None of the three `board.json` files has an `optics` block and no tube/sector optics simulation has been run for `updatedSimple` (all intensities in `results_runtime.json` are bare on-axis sums with no tube). Because the board has no optical baffles and sits in a frosted translucent tube, port/starboard light wraps around the edges, softening sector cut-offs. Both SMT and THT green LEDs peak around 520–530 nm (`C440448` 515–530 nm, `C5SMF-GJE` 520–530 nm), outside the COLREGs green chromaticity region (~494–508 nm, noted in `README.md` line 66). On `bowstern_smt`, bare red at 8 h is `5.7 cd` from 6 LEDs at 14.2 mm pitch; using d18650's rough ~1/3 edge-on ratio (`README.md` line 95), dead-ahead red is ~1.9 cd (above 1 nm / 0.9 cd, well below 2 nm / 4.3 cd), unverified for this geometry.
- **Recommendation:** Treat `updatedSimple` as a non-certified 1 nm club/recreational light (as `README.md` disclaimers note), and measure dead-ahead, abeam, and sector-cutoff intensities in an actual RowKraft tube on the first prototype.

#### AG-163: No charge temperature cut-off (`TEMP` grounded); leaving `SW1` ON floats cell at 4.20 V or stalls trickle
- **Severity:** Medium | **Proven** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **Known (UX-11, AG-123; UR-6 / AG-116)**
- **Evidence:** In all three `netlist.md` files, `U1.1 (TEMP)` is tied directly to `GND`, disabling temperature qualification. The NCR18650GA datasheet halves allowed charge current below 10 °C and forbids charging below 0 °C. Also, because `SW1` is downstream of `U1.5 (BAT)` with no load-sharing power path, leaving `SW1` ON while charging draws 409–884 mA (exceeding TP4056's 100 mA termination threshold), so charging never terminates and holds the cell continuously at 4.20 V (accelerating Li-ion degradation); on a flat cell (<2.9 V), the LEDs sink the 100 mA trickle current and prevent the cell from ever reaching CC charge.
- **Recommendation:** Add clear user instructions ("Charge indoors above 10 °C; switch OFF to charge"), add the planned `"OFF TO CHARGE"` silkscreen note near `SW1` (not yet added despite `UR-6`), and verify flat-cell wake-up behavior with `SW1` OFF.

#### AG-164: Unidirectional TVS `D55` (`SMAJ5.0A`) uses bidirectional schematic symbol (`A1`/`A2`)
- **Severity:** Low | **Proven** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **New**
- **Evidence:** In all three `netlist.md` files (e.g., `bow/kicad/netlist.md` lines 94–96), `D55` is `SMAJ5.0A` (unidirectional 5.0 V TVS, `C19077523`), but its schematic pins are `1 A1 -> VBUS; 2 A2 -> GND` (bidirectional symbol). While JLCPCB's 2D preview confirmed the physical part is placed cathode-to-VBUS (`bow/fab/quote.md` line 11), the schematic hides its polarity.
- **Recommendation:** Swap `D55`'s symbol to a unidirectional TVS symbol (`1 K`, `2 A`) on the next schematic edit so polarity is explicit.

#### AG-165: Stale documentation and JSON metadata after 2026-12-14 updates (`f4f0f85`, `6e05e8f`, `b0237db`)
- **Severity:** Low | **Proven** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **New**
- **Evidence:** Several docs/JSON fields were not updated after the 2026-12-14 changes (UR-7, UR-11, UR-13, UX-15):
  - `designs/updatedSimple/README.md` line 137 still says `"No TVS diode on VBUS (the d18650 board has one)"` despite `D55` (`SMAJ5.0A`) being added in `6e05e8f`.
  - `designs/updatedSimple/README.md` line 85 (`bowstern_smt` table) lists full-cell bow current as `530 mA`, conflicting with `580 mA` in `README.md` line 46 and `results_runtime.json` line 176.
  - `designs/updatedSimple/README.md` lines 121, 125 and `design.json` line 6 still quote `bow_smt`'s pre-UR-7 intensities (`9.3 cd` / `17.6 cd`, `10.9 h` / `5.4 h`) instead of `9.4 cd` / `18.0 cd` and `10.8 h` / `5.5 h` in `results_runtime.json`.
  - `bow_smt/board.json` line 4 (`description`) still lists old `1206` resistors (`green 1.5 ohm`, `R10 3.9 ohm`) and old runtimes (`5.4 h`, `10.9 h`) instead of `1210` `5.6 ohm` / `4.7 ohm`.
  - `bowstern_smt/board.json` line 96 (`builds.jlcpcb.description`) still says `63 placed parts, 15 part numbers` instead of `66 placed parts, 16 part numbers` (after `D53`, `R15`, `D55`).
  - `bow/board.json` line 13 (`builds.note`) still mentions `MF-R185 fuse` instead of the `1812` PTC (`1812L200/16GR`).
  - `designs/updatedSimple/review/REVIEWS.md` line 58 (`UX-7`) still lists `"no TVS diode on VBUS; F1 (MF-R185 on the through-hole board...)"`, line 78 (`Simulations` table) still quotes pre-UR-7 figures (`10.9 h`, `9.3 cd`, `5.4 h`, `17.6 cd`, `9.8 h`, `7.1 cd`, `7.8 cd`), and line 96 (`Design changes`) has a blank `Commits` cell for `UX-15`.
- **Recommendation:** Clean up these stale strings in `README.md`, `design.json`, `REVIEWS.md`, and the three `board.json` files.

#### AG-166: `bow` through-hole `D13` leads protrude directly under `SW1` base
- **Severity:** Low | **Proven** | **Boards:** `bow` | **Known (AG-59, AG-128)**
- **Evidence:** `bow_drc.rpt` lines 30–37 report 2 `pth_inside_courtyard` errors for `D13` pads 1 (`CHG_A`) and 2 (`VBUS`) at `(138.65, 56.27)` and `(138.65, 53.73)` inside `SW1`'s courtyard on B.Cu. Visually confirmed in `bow/fab/render_battery_face.png`. Although `SW1`'s housing is plastic (insulating), protruding solder joints or untrimmed leads will tilt `SW1` when bolted down.
- **Recommendation:** Trim `D13` leads completely flush on the battery face (and keep solder fillets low) before bolting `SW1`.

#### AG-167: Missing `LCSC`/`MPN` fields on most schematic symbols; no base `fab/bom.csv` or `builds` block on `bow_smt`
- **Severity:** Low | **Proven** | **Boards:** `bow`, `bow_smt`, `bowstern_smt` | **Known (AG-129); New (`bow_smt` `builds` block)**
- **Evidence:** In all three `kicad/netlist.md` files, only `D52`–`D55`, `J1`–`J3`, `R5`, `R6`, `R13`–`R16`, and `SW1` carry `LCSC` and `MPN` fields; all LEDs, ballast resistors, `C1`, `C2`, `D26`, `D27`, `F1`, `J4`, `J5`, `R3`, `R4`, `U1`, and `BT1` omit them. Also, `bow_smt/` and `bowstern_smt/` have only `fab/jlcpcb/bom.csv` (no base `fab/bom.csv` listing hand-fitted `BT1`, `SW1`, and jumper caps), and `bow_smt/board.json` omits the `builds` block entirely.
- **Recommendation:** Populate `LCSC`/`MPN` fields on the remaining schematic symbols when convenient (matching `AGENTS.md` practice), and add a `builds` block to `bow_smt/board.json`.

#### AG-168: `results_runtime.json` reports combined ballast power for `smt` 8 h mode; SPICE models unlinked
- **Severity:** Info | **Proven** | **Boards:** `bow_smt`, `bowstern_smt` | **New (`results_runtime.json`); Known (`README.md` for SPICE)**
- **Evidence:** `sim/runtime_model.py` (lines 194–195) computes `red_resistor_W` and `green_resistor_W` using the effective per-bank resistance (`9.3 ohm`, `15.0 ohm`), giving `0.19 W` and `0.10 W` in `results_runtime.json` (`smt`), whereas the physical mode resistors `R9` (`2.7 ohm`) and `R10` (`4.7 ohm`) carry both banks (`0.22 W` and `0.12 W` as correctly noted in `README.md` line 63). Also, `bowstern_smt`'s generated SPICE models (`LED_red_2835_TUOZHAN_generated.lib`, `LED_white_2835_3000K_generated.lib`) are not assigned to schematic symbols (`README.md` line 105).
- **Recommendation:** Document the effective-vs-physical power distinction in `results_runtime.json` (or split out `R9`/`R10` power in `runtime_model.py`).

---

### 3. Earlier conclusions disagreed with (and verification of fixes since `d2acfd9`)

**Fixes verified as actually implemented in the current files:**
- **UR-7 (`bow_smt` green resistors):** Verified in `bow_smt/kicad/netlist.md`, `bow_smt/fab/jlcpcb/bom.csv`, `sim/smt_variant.json`, and `sim/results_runtime.json`: `R1, R8` are `5R6` `1210` (`C3013282`) and `R10` is `4R7` `1210` (`C2999571`).
- **UR-10 (`bow_smt` mode jumper labels):** Verified in `bow_smt/kicad/updatedSimple.kicad_pcb` (lines 11288–11335) and `bow_smt/fab/render_usb_face.png`: `GRN 8H`, `GRN 4H`, `RED 8H`, `RED 4H` are present and match pin 1–3 wiring.
- **UR-11 (`bow` F1 changed to 1812 PTC):** Verified in `bow/kicad/netlist.md`, `bow/fab/bom.csv`, `bow/fab/jlcpcb/bom.csv` (`C18198340`), and `bow/fab/render_usb_face.png`.
- **UX-15 (per-socket SS54 diodes, J3 CC/bleeders, D55 SMAJ5.0A):** Verified in all three `netlist.md` files, `fab/jlcpcb/bom.csv`, `cpl.csv`, `board_commit.txt` (`6e05e8f`), `quote.md`, and renders.

**Earlier conclusions disagreed with:**
1. **`REVIEWS.md` (`UX-15` marked `Done` with optimistic VBUS headroom assessment):** `UX-15` states *"the diode drops about 0.45 V at 1 A, which still leaves the TP4056 about 0.35 V over a full cell on a 5 V supply; a supply that sags under 1 A ends the charge a little sooner in constant voltage."* Disagree that this is only a minor CV-end effect: TP4056's internal PMOS (`R_DS(on) ≈ 0.55–0.65 ohm`) needs ~0.6 V headroom at 1 A, so even a 5.0 V supply with 0.15 V cable drop (`VCC = 4.43 V`) enters dropout mid-CC (~3.65 V cell OCV); more importantly, a compliant 4.75 V USB supply with 0.25–0.35 V cable drop puts `VCC` at `3.95–4.08 V`, right at the TP4056's 4.0 V max UVLO threshold and risking UVLO oscillation (AG-159). `UX-15` also used a bidirectional symbol for unidirectional `D55` (AG-164).
2. **`REVIEWS.md` (`UR-6`, "silkscreen note at the next board change"):** Two board-change commits (`f4f0f85` and `6e05e8f`) have occurred since `UR-6` was recorded, yet no `"OFF TO CHARGE"` silkscreen note was added to any of the three boards (confirmed in all six renders).
3. **`antigravity_review_response.md` (`AG-119`, Action: "None now" for U1's 1.6 mm open solder hole on `bow_smt` and `bowstern_smt`):** Partially disagree. Leaving a 1.6 mm open through-hole under a pasted EPAD on machine-assembled SMT boards (`bow_smt`, `bowstern_smt`) creates unnecessary reflow solder-wicking/voiding risk and forces manual post-delivery rework on boards that are not hand-soldered (AG-158).
4. **`REVIEWS.md` (`UR-12` marked `Fixed`):** While `UR-12` fixed the `d2acfd9`-era stale text, the subsequent `f4f0f85`, `6e05e8f`, and `b0237db` updates introduced a fresh batch of stale numbers and notes across `README.md`, `design.json`, all three `board.json` files, and `REVIEWS.md` itself (AG-165).

---

### 4. What to measure on the first boards (priority order)

1. **Mechanical fit (before ordering if possible):** Fit `MPD BH-18650-PC` with the 69.1 mm protected 18650 inside the 56.3 mm RowKraft tube; check radial clearance at the holder end walls (0.21–0.74 mm calculated) and axial cell fit.
2. **Charging & `D53` headroom:** Measure `VBUS_J2`, `VBUS` (`U1.4`), `VBAT`, `I_CHG`, and `U1` case temperature on both a 5.0 V adapter and a 4.75 V / long-cable USB port; confirm no UVLO chatter, check full charge time, inspect `U1`'s 1.6 mm solder hole from the battery face, and verify `D13` lights while charging and extinguishes at termination.
3. **2835 green (`C440448`) & red (`C2827313` / `C17189008`) `I-V` and current sharing:** Measure bank current, per-LED `V_F`, and current sharing across parallel LEDs (especially `bow_smt` 4-hour mode and `bowstern_smt` bow mode) to confirm safe margin below 60 mA on green and refine `bowstern_smt` `R1`/`R8`.
4. **Thermal soak in closed tube:** Run `bow_smt` in 4-hour mode (and `bowstern_smt` in bow/stern modes) inside a sealed tube; log cell surface temperature and `D27`/`R1`/`R2`/`R9` temperatures to verify `< 60 °C` cell limit at 35 °C ambient.
5. **Optical check in tube:** Measure dead-ahead (0°), abeam (90°), and sector-cutoff intensities and visual colour (red/green balance and green hue) in an actual RowKraft tube, both full cell and after 8 hours.
6. **Reverse-cell fault test (sacrificial board):** Insert a reversed protected cell (full and half-charged) and verify `F1`/cell OCP opens cleanly and whether `U1` and `D26` survive.

---

### 5. What was found sound, and what could not be checked

**Sound:**
- **Schematic & ERC/DRC hygiene:** 0 ERC errors and 0 unconnected pads across all three boards; DRC errors are strictly the documented, accepted `pth_inside_courtyard` items (`J1` under `SW1`, plus `D13` on `bow`).
- **Port/starboard/bow orientation:** Visually verified on all six renders — USB face (red) faces PORT and battery face (green) faces STARBOARD when the `BOW` LED edge points forward.
- **Jumper wiring & silkscreen labels:** Verified `J4`/`J5` pin 1–3 coordinates against `GRN 8H`/`4H`, `RED 8H`/`4H` on `bow_smt` and `STERN`/`BOW` on `bowstern_smt` — all match the schematic nets.
- **USB-C CC pull-downs & per-socket OR-ing:** `J2` and `J3` each have independent 5.1 kΩ CC pull-downs (`R5`/`R6`, `R13`/`R14`), VBUS bleeders (`R15`/`R16`), and per-socket SS54 diodes (`D52`–`D54`).
- **Power trace widths & vias:** Verified in `bow_smt/kicad/updatedSimple.kicad_pcb` — `BAT_RAW` (0.8–1.0 mm), `VBAT` (0.8–1.0 mm, dual vias to `SW1`), `VBUS` (0.8–1.0 mm), `VSW` (0.8 mm), and LED rails (0.6–0.8 mm) are well-sized for the currents.
- **Variant tracking:** `bow_smt` and `bowstern_smt` `board.json` `base_commit` (`6e05e8f`) and `differs` lists match `netlist.md` across all three boards.
- **BOM / CPL / quote counts:** `jlcpcb/bom.csv`, `cpl.csv`, `board_commit.txt` (`6e05e8f`), and 2026-12-14 `quote.md` totals match on all three boards (43, 47, and 66 placed parts).

**Could not check:**
- **Contents of `gerbers.zip`:** Binary archive could not be inspected without shell tools.
- **JLCPCB live 2D/3D placement preview & stock:** Could not open JLCPCB's website to verify unchecked `cpl.csv` rotations (`D13`, `bow_smt` LEDs/jumpers) or live component stock.
- **Complete copper/via audit on `bow` and `bowstern_smt` `.kicad_pcb`:** Inspected all six renders, ERC/DRC reports, custom footprints, and full tracks/vias of `bow_smt`; did not read every track line of `bow` and `bowstern_smt` `.kicad_pcb`.
- **Actual component datasheets & physical hardware:** Manufacturer PDFs and physical samples (holder fit, green LED `I-V` curve, reverse-cell survival, tube optics, thermal rise) could not be measured or downloaded.

### Prompt

````text
You are doing an independent design review of ONE hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit b0237db on branch netlabel-versions, plus one uncommitted change to common/ai_human_review.md, which is not part of any design). Do not modify, create or delete any file inside that repository.

The repository holds designs for rowing-shell navigation lights: a nav light (red to port, green to starboard) at the bow and a white stern light, each a 55 x 109 mm board standing in a translucent tube (56.3 mm inside, opaque screw cap over the top 15.9 mm), a drop-in replacement for the RowKraft light's board. Start with README.md, AGENTS.md ("Words the user uses" explains the board edges and coordinates) and designs/README.md.

## Design to review

designs/updatedSimple: the RowKraft circuit on a protected 18650 in a holder, resistor-driven LEDs, TP4056 charger, fuse and diode against a reversed cell, no controller. Boards bow/ (through-hole) and its variants bow_smt/ (surface mount) and bowstern_smt/ (bow or stern by a jumper). Review the variants as part of this design.

Review only this design, including its variants. Other designs may be read for comparison, but report findings on this one only. Never open designs/preliminary (archived).

## Rules

- IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools, and your file write tool for the one report file named below.
- What a shell would have given you is in C:/Users/Jim/AppData/Local/Temp/claude/s/311122471523/scratchpad/agn/updatedSimple/evidence/: git_log.txt (last 40 commits touching the design, with files), files.txt (git ls-files of the design), and for each board <board>_erc.rpt and <board>_drc.rpt (kicad-cli 10, all severities, with schematic parity, run today on copies of the current files).
- For each board read kicad/netlist.md (every part with value, LCSC, MPN, footprint, pins and nets; every net with its pins) where it exists, rather than the .kicad_sch. Read the .kicad_pcb for positions, footprints, tracks and zones. Read fab/ (bom.csv, cpl.csv, quote.md), board.json, design.json, sim/ (scripts, README and results_*.json) and the design's README or report/section.md.
- Give evidence for every finding: file, reference designators, nets, coordinates, datasheet figures, your calculation. Keep proven faults apart from suspected ones, and say what you could not check.

## Step 1: your own review

Do this BEFORE opening anything in designs/updatedSimple/review/, any REVIEWS.md, common/SharedReviewSummary.md, any *_review*.md file or any PDF. Check at least:
1. Schematic: every IC's pins against its datasheet figures as you know them, power path, charging and cell protection, reversed cell or reversed plug, USB input, LED currents and resistor or driver settings, on/off circuit, absolute maximum ratings, what happens at a flat cell and at first power-up.
2. Board: placement against the tube and the edges, LED faces and sides (red to port and green to starboard with the LED edge to the bow), parts under the opaque cap, courtyards, track widths against current, thermal, connectors and mechanical fit, silkscreen and polarity marks, the ERC and DRC reports.
3. Fab files: bom.csv against netlist.md (LCSC, MPN, values, footprints), cpl.csv designators, positions and rotations against the board, quote.md against the BOM, stale or missing files.
4. Requirements: brightness and range (1 nm and 2 nm), sector cut-offs, run time, charge time, cost, as the design's own documents state them, and whether the simulations and results files support the claims.
5. Variants (if any): differences from the base board that are not listed in board.json "variant_of" / "builds", and fixes made to one board and not the others.

Save your Step 1 findings in the report file before Step 2.

## Step 2: compare with earlier reviews

Now read designs/updatedSimple/review/ (REVIEWS.md, the dated reviews, antigravity_review.md, fable_review.md and the response files, where they exist) and common/SharedReviewSummary.md. The design was last reviewed earlier today on commit d2acfd9 and has changed since (git_log.txt). For each of your findings add "New" or "Known (<ID>)". List earlier conclusions (Fixed, Done, Decided, or a response's verdict) you disagree with, and why; check in the current files that changes recorded as made were really made. Do not delete Step 1 findings that turn out to be known.

## Report

Write the report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/311122471523/scratchpad/agn/updatedSimple/review.md (that file only). Start with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and your method. Then:
1. Verdict: is this design ready to order as prototypes, and what must be done first.
2. Findings table, then one paragraph or more per finding. Number them U-1, U-2, ... (they will be given AG numbers when filed). For each: short title, severity (Critical / High / Medium / Low / Info), proven or suspected, board(s), evidence, recommendation, and New or Known.
3. Earlier conclusions you disagree with.
4. What to measure on the first boards, in priority order.
5. What you found sound, and what you could not check.
Use heading levels ### and below. Also print a one-paragraph summary as your final answer.
````
