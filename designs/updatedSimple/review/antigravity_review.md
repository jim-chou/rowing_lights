# Antigravity reviews of updatedSimple

Reviews of the updatedSimple design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-14 | [updatedSimple second independent review](#2026-12-14-updatedsimple-second-independent-review) | AG-155 to AG-168 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [updatedSimple independent review](#2026-12-14-updatedsimple-independent-review) | AG-116 to AG-129 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-13 | [updatedSimple battery and LED placement](#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `a9b8e08` |

---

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

---

<a id="2026-12-14-updatedsimple-independent-review"></a>

## 2026-12-14: updatedSimple independent review (AG-116 to AG-129)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `d2acfd9` plus uncommitted changes that only moved review documents, at the user's request ("start independent ag-n reviews of each design"). The four designs were reviewed at the same time, each by its own run, in 6 to 8 minutes. It had no shell: it was given today's ERC and DRC reports, the design's git log and its file list, and used its file tools only. It changed no file in the repository. It numbered its findings U-1 to U-14, so that the four runs could not collide; they became AG-116 to AG-129 when the review was filed, and nothing else in its text was changed. The prompt it was given follows it; "U-1" there is the number AG-116 here.

### Review metadata

- **Model:** Gemini 4 Neon (Medium reasoning effort)
- **Repository commit:** `d2acfd9` on `main` (read-only; no files in the repository were modified)
- **Design reviewed:** `designs/updatedSimple` — boards `bow/`, `bow_smt/`, and `bowstern_smt/`
- **Method:** Independent review of `README.md`, `designs/README.md`, `designs/updatedSimple/README.md`, `design.json`, all three `board.json` files, all three `kicad/netlist.md` files, custom footprints in `RowKraft.pretty/`, copper segments/vias/zones in `.kicad_pcb`, 3D board renders (`render_usb_face.png`, `render_battery_face.png`), all `fab/` BOM, CPL, quote, and commit-stamp files, `sim/runtime_model.py`, `sim/results_runtime.json`, `sim/smt_variant.json`, and the provided KiCad 10 ERC/DRC reports (`evidence/*_erc.rpt`, `evidence/*_drc.rpt`). Step 1 was completed and saved here before reading `designs/updatedSimple/review/REVIEWS.md`, `antigravity_review.md`, `antigravity_review_response.md`, and `common/SharedReviewSummary.md` in Step 2.

### 1. Verdict

**Not ready to order as-is for production; `bowstern_smt` is closest to a prototype order, while `bow` and `bow_smt` need targeted fixes before ordering.**

Before ordering prototypes:
1. **All boards:** Verify in JLCPCB's 2D/3D placement preview any unchecked polarized parts — especially `D13` (`C2296` 0805 LED on `bow_smt` and `bowstern_smt`, never checked in preview) and `bow_smt`'s inner red column `D20–D25`, `J4`, `J5`, `R9`, `R10`. Confirm MPD `BH-18650-PC` physical fit with the reference protected 18650 cell (`69.1 x 18.6 mm`) and the 56.3 mm ID tube.
2. **`bow_smt` and `bowstern_smt`:** Replace the 1.6 mm open through-hole in `U1`'s exposed-pad footprint with tented thermal vias (0.3 mm drill) for JLCPCB reflow, or confirm with JLCPCB that solder paste over the 1.6 mm hole will not wick away and starve the TP4056 thermal pad.
3. **`bow_smt`:** Add silkscreen mode labels (`4h` / `8h`, `RED` / `GRN`) for `J4` and `J5`, re-verify `bow_smt` 4-hour mode green LED peak current with realistic low source resistance and parallel $V_F$ mismatch, and re-quote at JLCPCB.
4. **`bow`:** Check `F1` (`MF-R185`, 10.2 x 15.7 mm radial body) physical clearance against `D26` (~0.05 mm gap on paper) and the 56.3 mm tube wall before ordering.
5. **All boards (usage/documentation):** Document clearly that the light must be switched **OFF** while charging (TP4056 has no power-path management and will never terminate charge if the LEDs are on), and update stale counts/notes in `bowstern_smt/board.json` and `bowstern_smt/fab/quote.md`.

### 2. Findings

| ID | Short title | Severity | Proven / Suspected | Board(s) | New / Known |
| --- | --- | --- | --- | --- | --- |
| AG-116 | No power-path: charging with SW1 ON prevents charge termination and can stall trickle charge | High | Proven | All | New |
| AG-117 | Parallel LEDs on shared ballast: model misses single-LED current hogging and uses high source R | High | Proven | All (worst on `bow_smt` 4h, `bowstern_smt` red) | New |
| AG-118 | Reversed-cell clamp D26 pulls TP4056 BAT pin below -0.3 V abs max | High | Proven | All | New (related to UX-7) |
| AG-119 | Open 1.6 mm plated hole with full paste aperture under U1 EPAD risks reflow solder starvation | High | Suspected | All (especially `bow_smt`, `bowstern_smt`) | Known (UX-11) |
| AG-120 | `bow_smt` mode jumpers J4 and J5 have no silkscreen labels (4h/8h or Red/Green) | Medium | Proven | `bow_smt` | New |
| AG-121 | `bow` F1 (MF-R185) radial body ~0.05 mm from D26 and marginal against tube wall | Medium | Proven | `bow` | Known (UX-7, AG-70) |
| AG-122 | `D13` (0805 charge LED) and `bow_smt` inner red LEDs/jumpers unchecked in JLCPCB placement preview | Medium | Proven | `bow_smt`, `bowstern_smt` | Known (UX-6, UX-9, UX-10, AG-52) |
| AG-123 | TP4056 linear heat (1.8–2.0 W) coupled into 18650 cell, C1/C2 (85 °C), and F1; no cold-charge cutoff | Medium | Suspected | All | Known (UX-7, UX-11) |
| AG-124 | No optics/tube simulation for `updatedSimple`; dead-ahead intensity, sector cut-offs, and green wavelength unverified/out-of-spec | Medium | Proven | All | Known (UR-2/AG-46, UX-10, CS-2) |
| AG-125 | Unconditional 1 A USB draw without CC current sensing; no VBUS ESD/TVS protection | Low | Proven | All | Known (UX-7) |
| AG-126 | No on-board low-voltage cutoff (LVC): unprotected cell will be over-discharged to ~1.8 V | Low | Proven | All | Known (CS-2, UX-1) |
| AG-127 | Stale documentation/metadata in `bowstern_smt/board.json`, `bowstern_smt/fab/quote.md`, and `bow_smt/fab/quote.md` | Low | Proven | `bow_smt`, `bowstern_smt` | New (`bowstern_smt`); Known (AG-57 for `bow_smt`) |
| AG-128 | `bow` JLCPCB build uses 0.25 W 12 ohm ballasts running up to ~80% rated power; D13 THT leads under SW1 | Low | Proven | `bow` | New (resistor rating); Known (AG-59 for D13 DRC) |
| AG-129 | Minor cosmetic/variant items: `bow_smt` silkscreen overlaps, missing schematic LCSC/MPN fields, J4 orientation not ported to `bow_smt` | Info | Proven | All | New |

#### AG-116: No power-path — charging with SW1 ON prevents charge termination and can stall trickle charge
- **Severity:** High · **Proven** · **Board(s):** `bow`, `bow_smt`, `bowstern_smt` · **New**
- **Evidence:** In all three `kicad/netlist.md` files, `U1.5 (BAT)` connects directly to `VBAT`, which also feeds `SW1.2 (B) -> VSW -> LEDs`. There is no load-sharing FET or power-path controller. The TP4056 terminates charging when `I_BAT` falls to `I_CHG / 10` = 100 mA (`R4 = 1.2 kohm`). Every board's LED load is 359–963 mA at 4.0–4.2 V (`sim/results_runtime.json`), well above 100 mA. If `SW1` is left ON while plugged into USB, `I_BAT` never falls below 100 mA and `U1` remains permanently in 4.2 V CV float (a known Li-ion overcharge/degradation hazard) while dissipating continuous heat. Furthermore, if the cell is flat or its protection circuit has tripped (0 V), TP4056 enters 100 mA trickle charge below 2.9 V; with `SW1` ON, the red LEDs (`V_F ≈ 1.85 V` + `D27 ≈ 0.7 V` = `2.55 V`) begin conducting below 2.9 V and shunt the trickle current, potentially preventing the cell from ever reaching 2.9 V to enter CC charging.
- **Recommendation:** Add a clear user warning (and ideally silkscreen text near `SW1` or `J2`: "Turn OFF to charge"), or add a P-MOSFET + Schottky power-path circuit in a future revision if charging while ON must be safe.

#### AG-117: Parallel LEDs on shared ballast — model misses single-LED current hogging and uses high source resistance
- **Severity:** High · **Proven** · **Board(s):** All (most acute on `bow_smt` 4-hour mode and `bowstern_smt` red) · **New**
- **Evidence:** In `sim/runtime_model.py` (lines 192–194), the "worst single LED" check calls `operating_point(..., dvf_red=-0.25)` and `dvf_green=-0.35`, which shifts the entire bank of 6 (or 3) parallel LEDs down together and assumes identical current sharing. It does not model a single low-$V_F$ LED in parallel with nominal LEDs sharing one resistor:
  - On `bow_smt` 4-hour mode (`R1, R8 = 1.5 ohm` for 6 parallel green LEDs, `C440448`, 60 mA abs max), nominal current is 34.9 mA/LED (`results_runtime.json`). With dynamic resistance $r_d \approx 4\text{–}5\text{ }\Omega$, a single LED with $V_F$ just 0.15 V lower than its 5 bank-mates (well within typical bin spread + self-heating) draws +25–35 mA extra, pushing it to **60–70 mA (at or above its 60 mA abs max)**.
  - On `bowstern_smt` (`R2, R7 = 6.8 ohm` for 3 parallel TUOZHAN red LEDs, `C2827313`, 150 mA max), nominal current is 60.3 mA/LED and `tuozhan_red` curve `(1.729, 0.0515, 0.24)` gives $r_d \approx 1.1\text{ }\Omega$ at 60 mA. The differential impedance seen by one mismatched LED is $r_d + (r_d/2 \parallel 6.8) \approx 1.6\text{ }\Omega$; a 0.15 V $V_F$ mismatch (datasheet table spans 1.8–2.4 V at 150 mA) shifts that LED by ~+90 mA to **~150 mA**, while dimming its two bank-mates to ~15–20 mA.
  - Additionally, `runtime_model.py` uses `R_CELL = 0.15` + `R_FUSE = 0.20` + `R_SWITCH = 0.03` = `0.38 ohm` for the peak-current check. A fresh NCR18650GA + protection PCB (~0.07 ohm) and cold 2 A 1812 PTC (~0.04 ohm) total ~0.14 ohm. At 0.963 A (`bow_smt` 4-hour mode), the 0.24 ohm difference raises `VSW` by **+0.23 V**, pushing even nominal green current from 34.9 mA toward ~50 mA and a low-$V_F$ batch above 60 mA.
- **Recommendation:** Update `runtime_model.py` to (a) evaluate peak LED currents at minimum realistic source resistance (`r = 0.10–0.15 ohm`) separately from the runtime calculation, and (b) model single-LED $V_F$ mismatch inside a parallel bank. For `bow_smt` 4-hour mode, consider increasing `R1, R8` from 1.5 ohm to 2.2 ohm (or verifying individual LED currents on the first board).

#### AG-118: Reversed-cell clamp D26 pulls TP4056 BAT pin below -0.3 V absolute maximum
- **Severity:** High · **Proven** · **Board(s):** `bow`, `bow_smt`, `bowstern_smt` · **New (related to UX-7)**
- **Evidence:** In all three `netlist.md` files, `D26` (`SS54`, 5 A 40 V Schottky, SMA) clamps `VBAT` to `GND`, and `U1.5 (BAT)` connects directly to `VBAT`. The NanJing Top Power TP4056 datasheet specifies Absolute Maximum Rating for `BAT` as **-0.3 V to 7 V**. Under a reversed-cell fault (4–10 A before `F1` or the cell's protection trips), an `SS54` Schottky drops $V_F \approx 0.45\text{–}0.65\text{ V}$, driving `U1.5 (BAT)` to **-0.45 to -0.65 V**, exceeding the -0.3 V absolute maximum rating (and also reverse-biasing the polarized aluminum electrolytic `C2` on `bow`). While the TP4056 may survive brief clamping if `F1` or the cell's 10 A protection trips quickly, it is operated outside datasheet limits.
- **Recommendation:** Test reverse-cell insertion on a sacrificial prototype (measure `VBAT` voltage, `F1` trip time vs cell protection trip time, `D26` temperature, and verify `U1` still charges properly afterward). For a guaranteed datasheet-compliant design, use a P-MOSFET high-side reverse-polarity switch in series with `BT1` instead of a crowbar clamp.

#### AG-119: Open 1.6 mm plated hole with full paste aperture under U1 EPAD risks reflow solder starvation
- **Severity:** High · **Suspected** · **Board(s):** All (especially JLCPCB-assembled `bow_smt`, `bowstern_smt`) · **Known (UX-11)**
- **Evidence:** `RowKraft.pretty/ESOP-8_3.9x4.9mm_P1.27mm_EP2.3x3.1mm_SolderHole1.6mm.kicad_mod` (lines 15–16) places `(pad "9" smd rect (at 0 0) (size 2.3 3.1) (layers "F.Cu" "F.Mask" "F.Paste") (zone_connect 2))` directly over `(pad "9" thru_hole circle (at 0 0) (size 2.3 2.3) (drill 1.6) (layers "*.Cu" "*.Mask") (zone_connect 2))`. During JLCPCB SMT reflow, molten solder paste over an unmasked 1.6 mm through-hole tends to wick down the barrel, leaving voids or solder starvation under the TP4056 exposed thermal pad (and potentially a solder bead on the battery side). Because `U1` dissipates 1.3–2.0 W at 1 A, a poorly wetted EPAD will push `U1` into severe thermal throttling (doubling charge time to ~9–10 h). On `bow_smt` and `bowstern_smt`, which are intended for JLCPCB SMT assembly rather than hand soldering, the 1.6 mm hand-solder hole is unnecessary.
- **Recommendation:** On `bow_smt` and `bowstern_smt`, replace the 1.6 mm hole with an array of 4–6 small tented thermal vias (0.3 mm drill, 0.6 mm pad) and a segmented/window-pane paste mask (60–70% coverage). On `bow`, if JLCPCB assembles `U1`, either make the same change or plan to inspect and hand-fill the 1.6 mm hole from the battery face after delivery.

#### AG-120: `bow_smt` mode jumpers J4 and J5 have no silkscreen labels
- **Severity:** Medium · **Proven** · **Board(s):** `bow_smt` · **New**
- **Evidence:** In `bow_smt/fab/render_usb_face.png`, `J4` (`126.2, 102.0`) and `J5` (`126.2, 93.0`) have only their reference designators (`J4`, `J5`) on `F.SilkS`. There is no silkscreen indicating which jumper is Red vs Green, nor which pin pair is 4-hour mode (pins 1–2, bottom pair) vs 8-hour mode (pins 2–3, top pair). By contrast, `bowstern_smt` clearly labels `STERN` and `BOW` under `J4`. Without labels, a user or assembler can easily mis-set one or both jumpers (mismatching red/green brightness or accidentally running in 4-hour mode).
- **Recommendation:** Add clear `4H` / `8H` and `RED` / `GRN` silkscreen labels next to `J4` and `J5` on `bow_smt` (and consider rotating `J4`/`J5` so pins point toward the top edge, matching `bowstern_smt`).

#### AG-121: `bow` F1 (MF-R185) radial body ~0.05 mm from D26 and marginal against tube wall
- **Severity:** Medium · **Proven** · **Board(s):** `bow` · **Known (UX-7, AG-70)** (clearance to `D26` newly quantified here; note `AG-45..51` checked height using 15.2 mm vs 15.7 mm datasheet max height)
- **Evidence:** `bow/fab/bom.csv` and `bow/fab/jlcpcb/bom.csv` specify Bourns `MF-R185` (`C208484`) on KiCad's `Fuse_Bourns_MF-RG300` footprint at `(147.0, 78.95)` rotation 270 (`bow/fab/jlcpcb/cpl.csv`). The Bourns `MF-R185` radial disc is 10.2 mm wide x 15.7 mm tall x 3.0 mm thick. Oriented along Y at `y = 78.95`, its bottom edge reaches `y = 84.05 mm`, while `D26` (SMA, ~5.0 mm length) is centered at `(145.6, 86.5)` with its top edge at `y = 84.0 mm` — leaving **~0.05 mm nominal clearance** (effectively touching). In height, at `x = 148.5 mm` (`dx = 21.0 mm` from board centerline, `21.65 mm` with 0.65 mm board play inside the 56.3 mm ID tube), the available height above the USB face is $\sqrt{28.15^2 - 21.65^2} - 0.8 = 17.2\text{ mm}$; a 15.7 mm tall disc plus 1.5–2.0 mm lead kink/standoff reaches **17.2–17.7 mm**, risking interference with the curved tube wall.
- **Recommendation:** Shift `F1` ~2 mm toward the top edge (or use a lower-profile/SMD 1812 PTC like `bow_smt`), and verify physical clearance against `D26` and the tube before ordering `bow`.

#### AG-122: `D13` (0805 charge LED) and `bow_smt` inner red LEDs/jumpers unchecked in JLCPCB placement preview
- **Severity:** Medium · **Proven** · **Board(s):** `bow_smt`, `bowstern_smt` · **Known (UX-6, UX-9, UX-10, AG-52)**
- **Evidence:** `README.md` (lines 127, 135) and `bowstern_smt/fab/quote.md` (line 58) confirm that `D13` (`C2296`, 0805 yellow LED, `cpl.csv` rotation 90) has never been verified for polarity in JLCPCB's 2D placement preview on either SMT board. On `bow_smt`, the inner red column (`D20–D25`, rotation 0), `J4`, `J5`, `R9`, `R10`, and the newly rotated green LEDs (`D1–D6`, `D14–D19`) have never been uploaded to JLCPCB's preview at all. Earlier uploads of `bowstern_smt` caught two reversed LED groups (`D28–D39` whites and `D1–D19` greens), demonstrating that unverified `cpl.csv` LED rotations are high risk.
- **Recommendation:** Before placing any prototype order, inspect `D13`'s polarity mark in JLCPCB's 2D preview on `bowstern_smt` (anode toward top edge), and upload `bow_smt` to inspect all LEDs, `J4`, `J5`, `R9`, `R10`, and `D13`.

#### AG-123: TP4056 linear heat (1.8–2.0 W) coupled into 18650 cell, C1/C2 (85 °C), and F1; no cold-charge cutoff
- **Severity:** Medium · **Suspected** · **Board(s):** `bow`, `bow_smt`, `bowstern_smt` · **Known (UX-7, UX-11)** (PTC thermal derating near 1 A and `C1`/`C2` 85 °C proximity are new details)
- **Evidence:** `U1` (TP4056) is set to 1.0 A (`R4 = 1.2 kohm`), dissipating $(5.0 - 3.2) \times 1.0 = 1.8\text{ W}$ (up to 2.0 W) during early CC charging. `U1` sits at `(149.0, 103.2)` in a 10 mm strip next to `BT1`, with its EPAD connected solidly to the `B.Cu` ground plane running under `BT1`. On `bow`, `C1` and `C2` (85 °C-rated aluminum electrolytics) sit ~6 mm from `U1`. `F1` (PTC fuse) sits ~24 mm away on the same strip; at 60 °C ambient/board temperature, a 2 A 1812 PTC's hold current derates to ~1.0–1.2 A, uncomfortably close to the 1.0 A charge current (and 0.96 A 4-hour discharge current on `bow_smt`). Additionally, `U1.1 (TEMP)` is tied to `GND`, disabling temperature-qualified charging; the NCR18650GA datasheet halves max charge current to 0.84 A between 0–10 °C and forbids charging below 0 °C.
- **Recommendation:** Measure `U1`, `BT1`/cell, `C1`/`C2`, and `F1` temperatures during a 1 A charge from 3.0 V on the first prototype (both bare and inside the uncapped tube). If `U1` throttles heavily or heats the cell above 45 °C, increase `R4` to 1.5–1.6 kohm (~0.75–0.8 A). Document "charge indoors above 10 °C" clearly for club users.

#### AG-124: No optics/tube simulation for `updatedSimple`; dead-ahead intensity, sector cut-offs, and green wavelength unverified/out-of-spec
- **Severity:** Medium · **Proven** · **Board(s):** `bow`, `bow_smt`, `bowstern_smt` · **Known (UR-2/AG-46, UX-10, CS-2)**
- **Evidence:** All intensity claims in `README.md` and `sim/results_runtime.json` are bare, on-axis (abeam, 90°) sums. Unlike `d18650`, `updatedSimple` has no `optics` block in `board.json` and no `common/optics` simulation. On `bowstern_smt`, the 24 white LEDs sit in the inner column (`x = 112.47`, 12.5 mm back from the bow/stern edge) and the 6 red LEDs sit 14.2 mm apart (`x = 107.4`, 7.4 mm from the edge); dead-ahead (0°) and dead-astern (180°) intensity in the translucent tube is estimated only by analogy to `d18650` (~1/3 of one face's on-axis sum). Without an internal baffle to the tube wall, translucent-tube light piping across the bow edge degrades COLREG 1°–3° sector cut-offs. Furthermore, the green LEDs on all three boards (Cree `C5SMF-GJE` 520–530 nm, TOGIALED `C440448` 515–530 nm, peak ~525 nm) lie outside COLREG's green chromaticity region (~494–508 nm), as acknowledged in `README.md` line 63.
- **Recommendation:** Add an `optics` block and run `common/optics` (or measure on-axis, dead-ahead, dead-astern, and cross-bow cut-off intensities in the actual RowKraft tube on the first prototype) to verify 1 nm (0.9 cd) bow and 2 nm (4.3 cd) stern compliance.

#### AG-125: Unconditional 1 A USB draw without CC current sensing; no VBUS ESD/TVS protection
- **Severity:** Low · **Proven** · **Board(s):** `bow`, `bow_smt`, `bowstern_smt` · **Known (UX-7)**
- **Evidence:** `J2` (USB-C) has 5.1 kohm pull-downs (`R5, R6`) on `CC1`/`CC2`, which requests 5 V VBUS from a USB-C source, but nothing senses CC voltage to distinguish 500 mA vs 1.5 A/3 A sources. `U1` always attempts to draw 1.0 A (`R4 = 1.2 kohm`), which overloads 500 mA USB ports (non-compliant with USB 2.0/USB-C specs; noted in `README.md` line 28). There is also no ESD/TVS diode on `VBUS` (`U1` VCC abs max is 8 V), leaving `U1` exposed to hot-plug inductive ringing or ESD on the exposed USB-C port.
- **Recommendation:** Acceptable for a simple prototype if charged from 1 A+ wall adapters; consider adding a 5 V TVS diode (e.g., SMBJ5.0A or USBLC6-2 / SMF5.0A) on `VBUS` in the next revision.

#### AG-126: No on-board low-voltage cutoff (LVC) — unprotected cell will be over-discharged
- **Severity:** Low · **Proven** · **Board(s):** `bow`, `bow_smt`, `bowstern_smt` · **Known (CS-2, UX-1)**
- **Evidence:** The circuit connects `BT1` through `F1` and `SW1` directly to the LEDs with no under-voltage lockout. Although the battery face silkscreen prominently states `** Protected Battery Only **` on both sides of `BT1`, an unprotected 18650 (which fits loosely or with a spacer in a 69 mm holder) would be discharged by the red LEDs down to ~1.7–1.8 V if left ON, permanently damaging the cell and creating a recharge hazard.
- **Recommendation:** Inherent to the "no controller" design goal; enforce protected-cell-only sourcing at the club level and keep the bold silkscreen warnings.

#### AG-127: Stale documentation/metadata in `bowstern_smt/board.json`, `bowstern_smt/fab/quote.md`, and `bow_smt/fab/quote.md`
- **Severity:** Low · **Proven** · **Board(s):** `bow_smt`, `bowstern_smt` · **New (`bowstern_smt`); Known (AG-57 for `bow_smt`)**
- **Evidence:**
  - `bowstern_smt/board.json` line 96 states `"69 placed parts, 14 part numbers"`, whereas `bowstern_smt/fab/jlcpcb/bom.csv` and `cpl.csv` have **63 placed parts and 15 part numbers** (after D20–D25 became DNP and 6.8 ohm `C3013311` was added).
  - `bowstern_smt/board.json` line 15 states the silkscreen reads `"12 red, 12 green, 24 white; 18650"`, whereas `bowstern_smt/fab/render_usb_face.png` shows it was updated to `"6 red, 12 green, 24 white; 18650"`.
  - `bowstern_smt/board.json` line 5 states `"the schematic's title block still reads as bow_smt's"`, which was fixed in commit `cfb0582` (`bowstern_smt/kicad/netlist.md` line 1 now reads `updatedSimple bow/stern light - surface-mount (rev A)`).
  - `bowstern_smt/fab/quote.md` line 25 still contains an orphaned `"**Since these quotes (2026-12-14):** R3 ... 14 BOM lines ... about $156.60"` paragraph directly under the newer 00:56 quote ($136.94, 15 BOM lines) which already incorporates the R3 change.
  - `bow_smt/fab/quote.md` has not been re-quoted since the IP2312U charger ($144.93, 2026-12-13 14:15).
- **Recommendation:** Clean up the stale lines in `bowstern_smt/board.json` and `bowstern_smt/fab/quote.md`, and re-quote `bow_smt` before ordering it.

#### AG-128: `bow` JLCPCB build uses 0.25 W 12 ohm ballasts (up to ~80% rated power); D13 THT leads under SW1
- **Severity:** Low · **Proven** · **Board(s):** `bow` · **New (resistor rating); Known (AG-59 for D13 DRC)**
- **Evidence:** `bow/fab/jlcpcb/bom.csv` line 8 specifies `C119283` (12 ohm 0.25 W axial) for `R1, R2, R7, R8` on DIN0207 footprints. In `main_jlcpcb`, nominal dissipation is 0.13 W (`results_runtime.json`), rising to ~0.17–0.20 W (68–80% of 0.25 W rating) on a low-$V_F$ batch with low source resistance inside a closed tube. Additionally, `D13` (`C85160`, 3 mm THT LED) has both through-hole pads inside `SW1`'s courtyard (`bow_drc.rpt` lines 30–37, accepted); protruding leads on the battery face will interfere with bolting `SW1` flat.
- **Recommendation:** Use 0.5 W or 0.6 W 12 ohm resistors for `R1, R2, R7, R8` on `bow/fab/jlcpcb/bom.csv`, and add an assembly note to trim `D13`'s leads completely flush on the battery face before mounting `SW1`.

#### AG-129: Minor cosmetic, schematic-metadata, and variant-parity items
- **Severity:** Info · **Proven** · **Board(s):** All · **New**
- **Evidence:**
  - On `bow_smt/fab/render_usb_face.png`, silkscreen `R10` overlaps a via, and the final `t` of `"Based on RowKraft Beacon/Water Buffalo light"` touches a via/pad near `D26` (also visible on `bowstern_smt`).
  - On `bow_smt`, `J4` and `J5` pins point sideways (+X), whereas `bowstern_smt` rotated `J4` so its pins point toward the top lid (-Y) for easier jumper access.
  - Most schematic symbols in all three boards omit `LCSC` and `MPN` fields (only `J1–J3`, `R5–R6`, `SW1` carry them from RowKraft), so BOMs are maintained manually rather than exported from the schematic.
  - ERC reports 94 warnings on `bow`/`bow_smt` and 118 on `bowstern_smt` (all `endpoint_off_grid` and `lib_symbol_mismatch` inherited from RowKraft; 0 errors). `J1` and `J3` are not flagged DNP in the schematic/PCB (only Qty 0 in BOM), causing `J3` (and `J1` on `bow`/`bow_smt`) to appear populated in the 3D renders.
- **Recommendation:** Optional cleanup in a future pass; none blocks prototype fabrication.

### 3. Earlier conclusions I disagree with

1. **`REVIEWS.md` (`UX-10`, `UX-14` marked `Done` with "every LED inside its rating for a low-voltage batch"):** Disagree that LED current ratings are verified. `sim/runtime_model.py` shifts all parallel LEDs in a bank together (missing single-LED current hogging, AG-117) and uses a high `r = 0.38 ohm` source resistance for peak current rather than a realistic minimum (`0.12–0.15 ohm`). On `bow_smt` 4-hour mode, green LEDs can exceed their 60 mA absolute maximum; on `bowstern_smt`, a 0.15 V $V_F$ spread among 3 parallel TUOZHAN reds on 6.8 ohm causes severe current imbalance (~150 mA on the low-$V_F$ LED). `UX-10` also left `J4`/`J5` unlabeled on `bow_smt` (AG-120).
2. **`REVIEWS.md` (`UX-11` marked `Done` with the 1.6 mm open solder hole under `U1` on both boards):** Disagree with using the 1.6 mm open hand-solder hole on the JLCPCB-assembled SMT boards (`bow_smt`, `bowstern_smt`). Those boards are not hand-soldered, so pasting over a 1.6 mm open hole introduces reflow solder-starvation risk (AG-119) for no assembly benefit; tented 0.3 mm thermal vias should be used instead.
3. **`REVIEWS.md` line 19 and `designs/README.md` line 34 (State on 2026-12-14):** Both still quote `bowstern_smt` at `$158.17`, contradicting `UX-14` (`REVIEWS.md` line 50) and `bowstern_smt/fab/quote.md` (00:56 quote: **`$136.94`** with the six TUOZHAN reds).
4. **`antigravity_review_response.md` (`AG-47`, "No clip or strap overstates it: the cell is held by the holder's contact springs"):** Partially disagree for a rowing shell environment. Open-top 18650 plastic cradles like `BH-18650-PC` do rely on spring tension and friction, but 48 g cells routinely pop out or bounce during dockside handling or rough water; verifying retention on a sample (and adding a simple strap/band if loose) remains good practice.

### 4. What to measure on the first boards (priority order)

1. **Mechanical fit (before soldering BT1/SW1):** Test the reference protected 18650 (`69.1 x 18.6 mm`) in the MPD `BH-18650-PC` holder, then test the assembled board + cell + `SW1` (and `F1`/`C1`/`C2` on `bow`) inside the actual 56.3 mm ID RowKraft tube with the screw cap on.
2. **Polarity and basic smoke test (current-limited bench supply at 3.8 V, 100 mA limit):** Verify `D13` lights when USB-C is plugged in, verify all red/green/white LEDs light with the correct jumper setting and face orientation (PORT = red, STARBOARD = green with BOW edge forward).
3. **Individual LED currents and parallel sharing (especially `bow_smt` 4-hour green and `bowstern_smt` 6-red banks):** At 4.20 V (full cell) on a bench supply, measure total bank current and thermal-camera / IR-thermometer temperature of each LED in a bank to catch current hogging or over-current (>60 mA on green, >150 mA on red).
4. **Charging thermal test & EPAD solder check:** Charge a depleted cell (3.0 V) at 1 A from a 5 V / 2 A USB-C supply (both bare and in the uncapped tube). Measure `I_BUS`, `I_BAT`, `U1` case temp, cell temp, `F1` temp, and `C1`/`C2` temp; verify `U1` does not prematurely throttle due to EPAD solder voiding, and confirm charge terminates at ~100 mA / 4.20 V with `SW1` OFF.
5. **Run time and thermal steady-state in closed tube:** Run a full-to-3.0 V discharge in the closed tube (for `bowstern_smt` bow & stern, and `bow_smt` 4h & 8h), logging cell voltage, current, and cell temperature (especially `bow_smt` 4-hour mode at ~3.7 W).
6. **Optical intensity and sector cut-offs in the tube:** Measure on-axis, dead-ahead (0°), dead-astern (180°), and cross-bow leakage (±3°) intensities in the translucent tube at start and at 8 hours against 1 nm (0.9 cd) and 2 nm (4.3 cd) targets.
7. **Reverse-cell fault test (on a sacrificial board):** Insert a protected 18650 backwards and capture `VBAT` voltage, `F1` vs cell-protection trip time, `D26` temperature, and verify `U1` survives and charges normally afterward.

### 5. What I found sound, and what I could not check

- **Sound:**
  - **TP4056 pinout and passive values:** All 9 pins of `U1` (`TEMP`, `PROG`, `GND`, `VCC`, `BAT`, `~STDBY`, `~CHRG`, `CE`, `EPAD`) are wired per datasheet; `R4 = 1.2 kohm` correctly sets 1.0 A; `C1`/`C2 = 10 uF 25 V` are appropriate; `R3 = 1.2 kohm` on SMT boards (~2.3 mA through `D13`) is clean and consolidates a feeder.
  - **LED side orientation and `bowstern_smt` jumper labeling:** Verified via right-hand rule and footprint pin coordinates that PORT = red = USB face, STARBOARD = green = battery face with BOW arrow at x = 100 mm; and on `bowstern_smt`, `J4` at rotation 180 puts Pin 1 (`VBOW`) on the right above `BOW` and Pin 3 (`VWHT`) on the left above `STERN`.
  - **Copper sizing and DRC cleanliness:** 0 unconnected pads; power tracks (`BAT_RAW`, `VBAT`, `VBUS`, `VSW`, `VBOW`, `VWHT`, `VRED`) are 0.6–1.0 mm on 1 oz copper with 0.3–0.4 mm vias (doubled on `VBAT` and `D26` `GND`); 8 GND stitching vias along the LED column; top LEDs sit 26.8 mm from the top edge (10.9 mm clear of the 15.9 mm opaque cap).
  - **BOM/CPL/variant/commit-stamp parity:** All three `fab/jlcpcb/bom.csv` and `cpl.csv` files match 1-to-1 in designators and part counts; `variant_of` diff lists match the netlists; `board_commit.txt` stamps are all up to date at commit `d2acfd9`.
- **Could not check:**
  - Contents of `gerbers.zip` (binary zip; cannot run shell tools to inspect/diff gerber layers or drill files).
  - Live JLCPCB/LCSC component stock, pricing, or JLCPCB's internal library rotation offsets for unchecked parts (`D13` `C2296`, `bow_smt` `D20–D25`, `J4`, `J5`, `R9`, `R10`).
  - Manufacturer datasheets not stored in the repo (e.g., exact MPD `BH-18650-PC` internal cavity length, exact TOGIALED `C440448` $V_F$ bin spread and dynamic resistance).
  - Physical optical transmission/scattering in the RowKraft tube and thermal resistance inside the closed tube.

### Prompt

````text
You are doing an independent design review of ONE hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit d2acfd9 on main, plus uncommitted changes that only move review documents). Do not modify, create or delete any file inside that repository.

The repository holds designs for rowing-shell navigation lights: a nav light (red to port, green to starboard) at the bow and a white stern light, each a 55 x 109 mm board standing in a translucent tube (56.3 mm inside, opaque screw cap over the top 15.9 mm), a drop-in replacement for the RowKraft light's board. Start with README.md, AGENTS.md ("Words the user uses" explains the board edges and coordinates) and designs/README.md.

## Design to review

designs/updatedSimple: the RowKraft circuit on a protected 18650 in a holder, resistor-driven LEDs, TP4056 charger, fuse and diode against a reversed cell, no controller. Boards bow/ (through-hole) and its variants bow_smt/ (surface mount) and bowstern_smt/ (bow or stern by a jumper). Review the variants as part of this design.

Review only this design, including its variants. Other designs may be read for comparison, but report findings on this one only.

## Rules

- IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools, and your file write tool for the one report file named below.
- What a shell would have given you is in C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/updatedSimple/evidence/: git_log.txt (last 40 commits touching the design, with files), files.txt (git ls-files of the design), and for each board <board>_erc.rpt and <board>_drc.rpt (kicad-cli 10, all severities, with schematic parity, run today on copies).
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

Now read designs/updatedSimple/review/ (REVIEWS.md, the dated reviews, antigravity_review.md, fable_review.md and the response files, where they exist) and common/SharedReviewSummary.md. For each of your findings add "New" or "Known (<ID>)". List earlier conclusions (Fixed, Done, Decided, or a response's verdict) you disagree with, and why. Do not delete Step 1 findings that turn out to be known.

## Report

Write the report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/updatedSimple/review.md (that file only). Start with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and your method. Then:
1. Verdict: is this design ready to order as prototypes, and what must be done first.
2. Findings table, then one paragraph or more per finding. Number them U-1, U-2, ... (they will be given AG numbers when filed). For each: short title, severity (Critical / High / Medium / Low / Info), proven or suspected, board(s), evidence, recommendation, and New or Known.
3. Earlier conclusions you disagree with.
4. What to measure on the first boards, in priority order.
5. What you found sound, and what you could not check.
Use heading levels ### and below. Also print a one-paragraph summary as your final answer.
````

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on updatedSimple: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../d18650/review/antigravity_review.md#2026-12-14-repository-consistency-check), [preliminary](../../preliminary/review/antigravity_review.md#2026-12-14-repository-consistency-check), [RowKraft](../../RowKraft/review/antigravity_review.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

> **Note (added by Claude):** run from the command line with `agy -p` and no `--model` flag (Antigravity's default model, which `agy` does not name; the report gives its effort as medium), at the user's request ("have ag run consistency check on repo"). It ran on commit `06723eb` plus three uncommitted files, with no shell: a first run ended after 10 s when it tried a command that print mode cannot approve, so the second was given the git log, the uncommitted diff, the file list and every script's `--help` output in files instead, and told to use its file tools only. It took 12 minutes and changed no file. While it ran, other sessions merged the bow/stern board and renamed updatedSimple's `combined` and `combined_smt` to `bow` and `bow_smt`, so its paths and line numbers are from before that. The text below is Antigravity's own, as it saved it; only the heading levels were lowered to fit this file. The prompt it was given follows it.

- **Reviewer:** Antigravity (Google DeepMind; exact underlying model identifier not exposed to the agent)
- **Reasoning effort level:** 0.50 (medium)
- **Repository state:** `C:\Users\Jim\repos\rowing_lights`, commit `06723eb` on `main`, plus the uncommitted working-tree edits recorded in `uncommitted.diff` (`README.md`, `designs/updatedSimple/README.md`, `designs/updatedSimple/combined/fab/quote.md`)
- **Date:** 2026-12-14
- **Method:** Read-only file inspection (no shell commands executed, no repository files modified). Cross-checked `files.txt`, `git_log.txt`, `uncommitted.diff`, and `help.txt` against all four designs (`d18650`, `preliminary`, `RowKraft`, `updatedSimple`), their `design.json` / `board.json` metadata, `netlist.md`, `.kicad_pcb` headers, BOMs, CPLs, `board_commit.txt`, vendor quotes, `quote_lines.json`, `report/cost_model.py`, `report/build_section.py`, `report/section.md`, chart JSONs, simulation `results_*.json`, `common/` review files and responses, `common/enclosure/` studies, and top-level/design `README.md` and `REVIEWS.md` files. Pure wording/style issues and generated files (unless containing a concrete mismatch) were excluded.

---

### Summary Table

| ID | Severity | Short title |
| --- | --- | --- |
| AG-52 | High | OSRAM red LED `C17189008` footprint / polarity directly contradicts between `updatedSimple` and `d18650` |
| AG-54 | High | `designs/README.md` misattributes `updatedSimple` IP2312U quotes (`$169.40`, `$144.93`) to the TP4056 charger |
| AG-55 | High | `designs/updatedSimple/review/REVIEWS.md` contradicts the current design on charger, review state, `F1`, and change log |
| AG-57 | Medium | `updatedSimple` `combined_smt` re-quote estimate (`~$130`, "$20 cheaper") and brightness ratio contradict `UX-10` (`+$34`, 17 lines / 44 parts) |
| AG-58 | Medium | `updatedSimple` TP4056 quote (`$150.84` / `$34.40`) and checked `U1` preview are contradicted by four stale locations (plus `20.8` vs `21.1 cd` green) |
| AG-59 | Medium | `updatedSimple` `combined` DRC error count disagrees (`6` vs `8`) and `combined/board.json` still lists `MF-R250` for `fab/jlcpcb/` |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-69 | Low | Minor `updatedSimple` runtime / candela rounding mismatches against `sim/results_runtime.json` (and `rowkraft_original` `7.3` vs `7.4 h`) |
| AG-70 | Low | `updatedSimple` `F1` clearance note cites stale neighbors (`"against D7 and D27"`) after LEDs moved to the bow edge |
| AG-71 | Low | `updatedSimple/sim/runtime_model.py` `--help` docstring and fuse comment contradict `design.json` and current BOMs |

---

### Findings

#### AG-52 — OSRAM red LED `C17189008` footprint / polarity directly contradicts between `updatedSimple` and `d18650`
- **Severity:** High
- **Side A (`updatedSimple`):**
  - `designs/updatedSimple/combined_smt/fab/jlcpcb/bom.csv:4` — `D7..D12, D20..D25` (`C17189008`, OSRAM DURIS E 2835 red `GR JTLPS1.23-G7H4-45-1-150-R33`) assigned footprint `LED_PLCC_2835_REV`.
  - `designs/updatedSimple/combined_smt/kicad/netlist.md:29-40, 61-78` — places all 12 red LEDs on `RowKraft:LED_PLCC_2835_REV` (`pad 1` small = cathode, `pad 2` large = anode).
  - `designs/updatedSimple/README.md:55` & `designs/updatedSimple/review/REVIEWS.md:46` (`UX-10`) — `"Its large pad is the anode, as on the TUOZHAN part it replaces, so it keeps the LED_PLCC_2835_REV footprint"`.
- **Side B (`d18650`):**
  - `designs/d18650/review/led_requirements_2026-12-13.md:159` — for the exact same part `GR JTLPS1.23-G7H4-45-1-150-R33 (C17189008)`, states: `"The footprint changes from LED_PLCC_2835_REV to the plain one on 12 parts (polarity)"` (and notes at `:186`, `"its datasheet was not read"`).
- **Which side is right and why:** `updatedSimple` (`README.md:55`) explicitly checked OSRAM's `GR JTLPS1.23` polarity (AlInGaP red DURIS E 2835 puts the anode on the large thermal pad, unlike OSRAM's InGaN white DURIS E 2835 `GW JTLPS1.EM` where the large pad is the cathode), whereas `led_requirements_2026-12-13.md:186` admits its datasheet was not read. However, because `combined_smt` has not yet been through JLCPCB's placement preview after `UX-10`, a polarity mistake would assemble all 12 red LEDs backwards.
- **Recommendation:** Correct `designs/d18650/review/led_requirements_2026-12-13.md:159` to match the verified datasheet polarity, and confirm `GR JTLPS1.23` cathode/anode orientation against both the OSRAM datasheet and JLCPCB's 2D/3D placement preview before ordering `combined_smt`.

---

#### AG-54 — `designs/README.md` misattributes `updatedSimple` IP2312U quotes (`$169.40`, `$144.93`) to the TP4056 charger
- **Severity:** High
- **Side A (`designs/README.md`):**
  - `designs/README.md:34` — `"charger changed to a TP4056 at 1 A the same day; both quoted at JLCPCB with the new charger ($169.40 and $144.93 for 10 assembled)"`.
- **Side B (`quote.md` files):**
  - `designs/updatedSimple/combined/fab/quote.md:3-22` (uncommitted edit) — with the **TP4056**, `combined` quoted at **`$150.84`** for 10 boards (2026-12-13 22:55). `$169.40` (`:32-51`) is the earlier 14:10 quote for the **IP2312U** switching charger.
  - `designs/updatedSimple/combined_smt/fab/quote.md:3-21` — `$144.93` is the 14:25 quote for the **IP2312U** charger; `combined_smt` has not yet been re-quoted with the TP4056 (or after `UX-10`).
- **Which side is right and why:** The `quote.md` files are the primary quote records; `$169.40` and `$144.93` are unmistakably IP2312U quotes (`L1`, `C3-C6`, `R9-R12`, `TH1` listed in their component lines).
- **Recommendation:** Update `designs/README.md:34` to state that `combined` quoted at `$150.84` with the TP4056 (down from `$169.40` with the IP2312U), while `combined_smt` was last quoted at `$144.93` with the IP2312U and has not been re-quoted since the TP4056 and `UX-10` LED/mode-jumper changes.

---

#### AG-55 — `designs/updatedSimple/review/REVIEWS.md` contradicts the current design on charger, review state, `F1`, and change log
- **Severity:** High
- **Side A (`designs/updatedSimple/review/REVIEWS.md`):**
  - `:12` — `"This design's prefixes are UR- (review findings; none yet)"`.
  - `:19` (Design table) — `"the d18650 board's switching charger at 1.35 A ... Not reviewed, not built"`.
  - `:43` (`UX-7`) — `"no heat estimate for U1 at 1.35 A ... and the JLCPCB build's MF-R250"`.
  - `:60-66` (`Design changes` appendix) — stops at commit `bec306d` (early 2026-12-13 IP2312U change).
- **Side B (same file, BOMs, and git history):**
  - `designs/updatedSimple/review/REVIEWS.md:25-31` — directly below `:12` and `:19`, lists five review findings `UR-1` through `UR-5` from `AG-45` to `AG-51`.
  - `designs/updatedSimple/combined/fab/bom.csv:9, 19` and `designs/updatedSimple/combined/fab/jlcpcb/bom.csv:7, 13` — `U1` is **TP4056 linear charger at 1 A** (`C16581`) and `F1` is **Bourns MF-R185** (`C208484`), not IP2312U at 1.35 A or MF-R250.
  - `git_log.txt` — commits `f1f59a1` through `06723eb` (TP4056 switch, D13 move, LED move to bow edge, AG-45..51 fixes, UX-10, QR codes/labels, stern build add/remove) all occurred after `bec306d`.
- **Which side is right and why:** The BOMs, `UR-1..UR-5` table, and git history reflect the actual design; the header/summary rows and `UX-7` text were missed during later edits.
- **Recommendation:** Update `designs/updatedSimple/review/REVIEWS.md` lines 12, 19, 43 (`UX-7` to note TP4056 at 1 A and `MF-R185`), and append the post-`bec306d` commits to the Design changes table, then run `python report/review_summary.py`.

---

#### AG-57 — `updatedSimple` `combined_smt` re-quote estimate (`~$130`, "$20 cheaper") and brightness ratio contradict `UX-10` (`+$34`, 17 lines / 44 parts)
- **Severity:** Medium
- **Side A (stale pre-`UX-10` estimates):**
  - `designs/updatedSimple/README.md:78` — `"with the TP4056 on both, expect it about $20 cheaper per 10"`.
  - `designs/updatedSimple/README.md:79` — `"about half the through-hole build JLCPCB can fit, and about 40 % of the through-hole board with the Cree ovals"`.
  - `designs/updatedSimple/README.md:80` — `"with the TP4056 (six fewer part numbers) expect about $130 for 10"`.
  - `designs/updatedSimple/combined_smt/fab/quote.md:3` — `"The parts and part-number counts are back to those of the 01:00 quote below [14 lines, 40 parts] ... expect about $130 for 10"` and `"no L1, C3 to C6, R9 to R12 or TH1"`.
  - `designs/updatedSimple/design.json:6` — `"expect about $150 and $130"`.
- **Side B (post-`UX-10` BOM, notes, and simulation):**
  - `designs/updatedSimple/combined_smt/fab/jlcpcb/bom.csv` — now has **17 BOM lines and 44 parts**, including reused `R9` (2.7 Ω) and `R10` (3.9 Ω), added headers `J4`/`J5`, and OSRAM reds `C17189008`.
  - `designs/updatedSimple/README.md:61` and `designs/updatedSimple/review/REVIEWS.md:46` (`UX-10`) — state `UX-10` adds about **`$2.75` a board in parts plus 4 feeder fees (~`$34` for 10 boards)**. Starting from ~$130, that puts `combined_smt` around **`~$164` for 10** — roughly **$13 more** than `combined`'s `$150.84`, not $20 cheaper.
  - `designs/updatedSimple/sim/results_runtime.json:379-380, 443-444` (vs `:67-68, 147-148`) — at 8 h in 8-hour mode, `combined_smt` gives **`9.3 cd` red / `9.6 cd` green**, which is **73%** of `main_jlcpcb` (`12.8 cd`) and **58%** of `main` (`16.1 cd`) — not "about half" and "40%" (those were the pre-`UX-10` 6.8 cd ratios). In 4-hour mode it gives `17.6 cd` at 4 h.
- **Which side is right and why:** `combined_smt/fab/jlcpcb/bom.csv`, `results_runtime.json`, and the `UX-10` notes are current (commit `531e7d1`); the summary paragraphs and `combined_smt/fab/quote.md:3` were not updated after `UX-10`.
- **Recommendation:** Update `designs/updatedSimple/README.md:78-80`, `designs/updatedSimple/combined_smt/fab/quote.md:3`, and `designs/updatedSimple/design.json:6` to reflect the post-`UX-10` part/line count (17 lines, 44 parts), expected cost (~$164 for 10, slightly more than `combined`), and updated brightness percentages.

---

#### AG-58 — `updatedSimple` TP4056 quote (`$150.84` / `$34.40`) and checked `U1` preview are contradicted by four stale locations (plus `20.8` vs `21.1 cd` green)
- **Severity:** Medium
- **Side A (new TP4056 quote, in `uncommitted.diff`):**
  - `designs/updatedSimple/combined/fab/quote.md:3-30` — records the 2026-12-13 22:55 JLCPCB quote for the TP4056 build (`$150.84` for 10 boards; **`$34.40` a board** all-in with SW1 and BT1), and `:26` explicitly states `U1` (`cpl.csv` rotation `0`) was verified in JLCPCB's 2D preview.
  - `designs/updatedSimple/sim/results_runtime.json:99-100` & `designs/updatedSimple/README.md:38` — `main_jlcpcb` starts at `20.8 cd` **red** and **`21.1 cd` green**.
- **Side B (stale notes):**
  - `designs/updatedSimple/design.json:6` — `"the TP4056 build is not quoted, expect about $150 ... U1's rotation in cpl.csv has not been through JLCPCB's preview"`.
  - `designs/updatedSimple/combined/board.json:5` — `"JLCPCB files in fab/jlcpcb/ (current, not uploaded); the quotes in fab/quote.md are for the two earlier chargers"`.
  - `designs/updatedSimple/README.md:96` — `"The TP4056 (U1) is in a new place and has not been through the preview... unchecked"` (still present alongside the uncommitted quote update at `:67`).
  - `designs/updatedSimple/combined/fab/quote.md:124` — bottom summary table still says `"JLCPCB assembled (quote above) | 10 | ... | about $35.00"` (left over from the 01:05 MCP73831 quote) instead of `$34.40`.
  - `designs/updatedSimple/combined/fab/quote.md:128` — says `"20.8 against 34.7 cd green at the start"`, substituting `main_jlcpcb`'s red figure (`20.8 cd`) for its green figure (`21.1 cd`).
- **Which side is right and why:** The new 2026-12-13 22:55 quote at the top of `combined/fab/quote.md` and `results_runtime.json` are authoritative.
- **Recommendation:** Update `design.json:6`, `combined/board.json:5`, `README.md:96`, and `combined/fab/quote.md:124, 128` before committing the uncommitted diff.

---

#### AG-59 — `updatedSimple` `combined` DRC error count disagrees (`6` vs `8`) and `combined/board.json` still lists `MF-R250` for `fab/jlcpcb/`
- **Severity:** Medium
- **Side A (current board & BOM):**
  - `designs/updatedSimple/combined/board.json:5` & `designs/updatedSimple/README.md:26` — `combined` has **8** `pth_inside_courtyard` DRC errors (6 from J1 + 2 from D13's through-hole leads under SW1; `combined_smt` has 6 because its D13 is 0805 SMD).
  - `designs/updatedSimple/combined/fab/jlcpcb/bom.csv:7`, `combined/fab/bom.csv:9`, and `combined/fab/quote.md:24` — `F1` is **Bourns MF-R185** (`C208484`).
- **Side B (stale metadata):**
  - `designs/updatedSimple/design.json:6` — `"DRC as the RowKraft boards: 6 errors (J1 pins under SW1) ... DRC unchanged"`.
  - `designs/updatedSimple/README.md:99` — `"DRC shows the same 6 errors as the RowKraft boards (J1's pads under SW1)"`.
  - `designs/updatedSimple/combined/board.json:13` — `"fab/jlcpcb/ is the board as JLCPCB can fit it (straw-hat green C331033, four 12 ohm ballasts, MF-R250 fuse)"`.
- **Which side is right and why:** `combined` has 8 DRC errors since commit `a168608` / `0768ea4` moved through-hole D13 between J1 and J2 under SW1's base, and `F1` was changed from MF-R250 to MF-R185 with the TP4056 1 A charger (`f1f59a1`).
- **Recommendation:** Update `design.json:6` and `README.md:99` to state 8 errors on `combined` (6 on `combined_smt`), and change `MF-R250` to `MF-R185` in `combined/board.json:13`.

---

#### AG-66 — Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents
- **Severity:** Medium
- **Side A (`README.md`):**
  - `README.md:32` — `"There are two so far: d18650/ runs from a replaceable 18650 cell, and preliminary/ from an 1800 mAh LiPo pouch."`
  - `README.md:49` — `"These are the only boards with a schematic and layout so far."`
  - `README.md:22` — `"common/ai_human_review.md — how the work was split between human and AI (Dec 5 to 11, 2026)"`.
  - `README.md:27` — `"requirements.txt — Python packages for the scripts (numpy, matplotlib)"`.
- **Side B (actual repository):**
  - `designs/README.md:29-35` — lists **four** designs (`d18650/`, `preliminary/`, `RowKraft/`, `updatedSimple/`) and **six** laid-out KiCad boards (`d18650/combined`, `preliminary/combined`, `RowKraft/combined`, `RowKraft/combined_usbc`, `updatedSimple/combined`, `updatedSimple/combined_smt`).
  - `common/ai_human_review.md:11` — covers **Dec 5, 11:11 am to Dec 13, 9:01 am, 2026**.
  - `requirements.txt:1-6` — lists six packages: `numpy`, `matplotlib`, `numba`, `pillow`, `pymupdf`, `pypdf`.
- **Which side is right and why:** Side B reflects the tracked repository contents.
- **Recommendation:** Update `README.md` lines 22, 27, 32, and 49 to match `designs/README.md`, `ai_human_review.md`, and `requirements.txt`.

---

#### AG-69 — Minor `updatedSimple` runtime / candela rounding mismatches against `sim/results_runtime.json` (and `rowkraft_original` `7.3` vs `7.4 h`)
- **Severity:** Low
- **Side A:**
  - `designs/updatedSimple/combined_smt/board.json:4` — gives `5.3 h` (4-hr mode) and `10.8 h` (8-hr mode).
  - `designs/updatedSimple/README.md:57` — gives `17.5 cd` at 4 h in 4-hour mode.
  - `designs/updatedSimple/README.md:43` & `designs/updatedSimple/sim/results_runtime.json:253` — give **`7.3 h`** for `rowkraft_original`.
- **Side B:**
  - `designs/updatedSimple/sim/results_runtime.json:325, 405` (and `updatedSimple/design.json:6`, `README.md:39-40`, `REVIEWS.md:46, 58`) — give **`5.4 h`** and **`10.9 h`**.
  - `designs/updatedSimple/sim/results_runtime.json:443` & `designs/updatedSimple/README.md:40` — give **`17.6 cd`** red at 4 h (`17.7 cd` green).
  - `designs/RowKraft/README.md:127` & `designs/RowKraft/review/REVIEWS.md:27, 68` — give **`7.4 h`** for `rowkraft_original` (because `RowKraft/sim/runtime_model.py` steps at `dt=30 s` whereas `updatedSimple/sim/runtime_model.py` steps at `dt=60 s`).
- **Which side is right and why:** `results_runtime.json` (`5.4 h`, `10.9 h`, `17.6 cd`) is the script output; the `7.3` vs `7.4 h` difference is a 0.1 h discretization artefact between the two runtime scripts.
- **Recommendation:** Update `combined_smt/board.json:4` (`5.4 h`, `10.9 h`) and `updatedSimple/README.md:57` (`17.6 cd`); optionally align `dt` in `updatedSimple/sim/runtime_model.py` with `RowKraft/sim/runtime_model.py` so both print the same `rowkraft_original` runtime.

---

#### AG-70 — `updatedSimple` `F1` clearance note cites stale neighbors (`"against D7 and D27"`) after LEDs moved to the bow edge
- **Severity:** Low
- **Side A (stale clearance note):**
  - `designs/updatedSimple/README.md:88` and `designs/updatedSimple/combined/fab/bom.csv:9` (`Alternate`) — `"body not checked against D7 and D27"`.
- **Side B (current placement):**
  - `designs/updatedSimple/combined/fab/jlcpcb/cpl.csv` — `F1` is at `(147.00, -78.95)` beside `D26`, `BT1`, and `J2`, whereas after commit `5291665` moved the LEDs to the bow edge, `D7` is at `(107.40, -83.94)` (~40 mm away) and `D27` is at `(117.50, -106.58)` (~40 mm away).
- **Which side is right and why:** `cpl.csv` reflects the current board layout.
- **Recommendation:** Update the `F1` clearance note in `designs/updatedSimple/README.md:88` and `designs/updatedSimple/combined/fab/bom.csv:9` to reference its actual neighbors (`D26`, `BT1`, `J2`) or remove the obsolete warning if already verified.

---

#### AG-71 — `updatedSimple/sim/runtime_model.py` `--help` docstring and fuse comment contradict `design.json` and current BOMs
- **Severity:** Low
- **Side A (`runtime_model.py`):**
  - `designs/updatedSimple/sim/runtime_model.py:21` (`help.txt:1707`) — `"The variants are the builds in ../design.json (\"builds\")"`.
  - `designs/updatedSimple/sim/runtime_model.py:70` — `R_FUSE = 0.20  # PTC fuse F1, Bourns MF-R110: 0.10-0.31 ohm`.
- **Side B (`design.json` & BOMs):**
  - `designs/updatedSimple/design.json` — has no `"builds"` key (the script hardcodes its variants in `VARIANTS` and reads `smt_variant.json`).
  - `designs/updatedSimple/combined/fab/bom.csv:9` uses **Bourns MF-R185** (`C208484`), and `designs/updatedSimple/combined_smt/fab/jlcpcb/bom.csv` uses **Littelfuse 1812L200/16GR** (`C3755779`), not `MF-R110`.
- **Which side is right and why:** `design.json` and the BOMs reflect the actual design; the docstring and comment were never updated after `F1` was upsized and `design.json` was structured.
- **Recommendation:** Update the docstring at `runtime_model.py:21` to name `VARIANTS` / `smt_variant.json`, and update the comment at `:70` (clarifying whether `0.20 Ω` is kept as a conservative post-trip/aged allowance for `MF-R185` / `1812L200`).

---

### Checked and Found Consistent

The following areas were systematically cross-checked and found consistent at commit `06723eb` (plus `uncommitted.diff`):

1. **`board_commit.txt` stamps against git history:** All three stamped boards match `common/fab/fab_outputs.py`'s `design_files()` rules against `git_log.txt` — `designs/d18650/combined/fab/jlcpcb/board_commit.txt` (`59848f5`), `designs/updatedSimple/combined/fab/jlcpcb/board_commit.txt` (`4d55efb`), and `designs/updatedSimple/combined_smt/fab/jlcpcb/board_commit.txt` (`4d55efb`, unaffected by `e7d6906` deleting `fab/stern/bom.csv` because `fab_outputs.py` globs existing files).
2. **BOM vs `netlist.md` parity across all six laid-out boards:** Part counts, designators, values, footprints, LCSC numbers, and MPNs match their schematics across `d18650/combined` (126 BOM/CPL parts + 10 FID/TP = 136 netlist parts; 42 BOM lines, 40 unique LCSC numbers), `preliminary/combined` (90 BOM/CPL + 10 FID/TP = 100 netlist; 33 lines, 32 unique LCSC), `RowKraft/combined` and `RowKraft/combined_usbc` (including `variant_of.differs` refs/nets), `updatedSimple/combined` (40 JLCPCB + 4 hand/unfitted = 44 netlist), and `updatedSimple/combined_smt` (44 JLCPCB + 4 hand/unfitted = 48 netlist).
3. **`cpl.csv` designators and positions:** Checked against board coordinate frames and documented exceptions (`d18650` J1/J2 `Y -6.33` / `180°` offsets, hand-corrected rotations, and `updatedSimple` D13 pad-midpoint Y `-55.00 mm`). No orphaned or missing designators.
4. **`d18650` `quote_lines.json` and split-board (`nav`, `stern`) `board.json`:** `quote_lines.json` totals (124 parts, 39 part numbers, 354 joints, `$130.10` parts) plus `added_after_quote` (`R45`, `R46`, +1 part number, +4 joints) match `d18650/report/section.md:164-166` (`126 / 40 / 358`, `107 / 38 / 315`, `83 / 36 / 257`), and `nav/board.json` properly retains `R46` (on J3) while excluding `R45` (on J4).
5. **Simulation JSONs vs documentation (`d18650` and `preliminary`):** `d18650/sim/results_{drivers,drivers_umw_pfet,ringing,emi,thermal,paths,screens,match_ntc,cases_swap*}.json` match the values reported in `d18650/sim/README.md`, `radio_noise_2026-12-11.md`, `iso_19009_2026-12-10.md`, `power_paths_2026-12-09.md`, and `heat_and_brightness_2026-12-10.md`; `preliminary/sim/results_{drivers,thermal}.json` match `preliminary/sim/README.md` and `heat_and_battery_2026-12-10.md`.
6. **AI review scorecard and cross-references:** All counts in `common/SharedReviewSummary.md:44-47` (`30`, `14`, `16`, `7` and breakdowns) match the individual verdicts in `common/antigravity_review_response.md` (`AG-1` to `AG-51`) and `common/fable_review_response.md` (`FR-1` to `FR-14`). `d18650/References.md` and `preliminary/References.md` LCSC/MPN listings match their BOMs and netlists.
7. **Documented CLI commands and flags vs `help.txt`:** Script paths, positional arguments, and flags quoted in `README.md`, `AGENTS.md`, `designs/d18650/sim/README.md`, `designs/preliminary/sim/README.md`, `common/enclosure/README.md`, and `common/enclosure/enclosure_test_plan.md` exist and match the scripts' `--help` output (aside from the stale docstring in `updatedSimple/sim/runtime_model.py`, `AG-71`).

### Prompt

````text
You are checking the git repository at C:\Users\Jim\repos\rowing_lights (commit 06723eb on main, plus small uncommitted edits to README.md, designs/updatedSimple/README.md and designs/updatedSimple/combined/fab/quote.md) for CONSISTENCY. Do not modify, create or delete any file inside that repository, and do not run git commands that change it.

The repository holds hardware designs for rowing-shell navigation lights (designs/d18650, designs/updatedSimple, designs/preliminary, RowKraft), their fab files, simulations, reviews and a PDF report. Start with README.md, AGENTS.md, designs/README.md and REVIEWS.md.

Find places where two parts of the repository disagree, for example:
1. Figures that appear in more than one place: part counts, joint counts, quote totals and dates, costs, currents, brightness, battery life, board dimensions, LED counts and positions (design.json, board.json, quote.md, quote_lines.json, report/section.md, review summaries, common/SharedReviewSummary.md, READMEs, AGENTS.md).
2. Fab files against the design: bom.csv (LCSC and MPN) against netlist.md / the schematic; cpl.csv designators and positions against the board (allowing for the hand-corrected rotations and the J1/J2 offsets AGENTS.md describes); board_commit.txt against git history; variants against their base (designs/README.md "Variants").
3. Review records: finding IDs, statuses and verdicts that disagree between review files, responses and summaries; findings marked fixed that the files contradict; broken cross-references, anchors and links between Markdown files; file names mentioned in docs that do not exist.
4. Documentation against code: script names, options and commands quoted in README.md, AGENTS.md and sim/README.md files against the scripts' actual --help (you may run them with --help only); stated results against the sim/results_*.json files.
5. Anything else that is stale or contradictory.

Ignore pure wording and style. Do not report generated files (netlist.md, PNG pictures, PDFs) as merely out of date unless you can show a real mismatch. IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools. What you would need a shell for is already in the scratchpad folder: git_log.txt (last 60 commits with changed files), uncommitted.diff, files.txt (git ls-files), and help.txt (the --help output of every Python script; an import error there such as "No module named" is an artefact of how it was collected, not a finding). Work space if you need it: C:/Users/Jim/AppData/Local/Temp/claude/s/143522686599/scratchpad/ag/work.

Output: write your report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/143522686599/scratchpad/ag/review.md. Start it with the model name and reasoning effort level you ran at (as far as you know them), the commit and your method. Number findings AG-52, AG-53, ... For each: a short title, severity (High / Medium / Low / Info), the files and lines on each side of the disagreement with the exact values, which side you think is right and why, and a recommendation. Say plainly what you checked and found consistent. Also print a one-paragraph summary to stdout.
````

---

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
