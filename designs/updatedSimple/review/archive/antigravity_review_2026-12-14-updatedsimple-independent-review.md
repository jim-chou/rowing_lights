> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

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
