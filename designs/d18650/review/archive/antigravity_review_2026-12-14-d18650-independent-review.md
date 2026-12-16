> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-d18650-independent-review"></a>

## 2026-12-14: d18650 independent review (AG-74 to AG-86)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `d2acfd9` plus uncommitted changes that only moved review documents, at the user's request ("start independent ag-n reviews of each design"). The four designs were reviewed at the same time, each by its own run, in 6 to 8 minutes. It had no shell: it was given today's ERC and DRC reports, the design's git log and its file list, and used its file tools only. It changed no file in the repository. It numbered its findings D-1 to D-13, so that the four runs could not collide; they became AG-74 to AG-86 when the review was filed, and nothing else in its text was changed. The prompt it was given follows it; "D-1" there is the number AG-74 here.

**Reviewer model:** Gemini 4 Neon (Medium reasoning effort)  
**Repository commit:** `d2acfd9` on `main` (plus uncommitted changes moving review documents)  
**Design reviewed:** `designs/d18650` (`combined/` laid-out board; `nav/` and `stern/` cost estimates only)  
**Method:** Independent read-only review of `README.md`, `designs/README.md`, `design.json`, `combined/board.json`, `nav/board.json`, `stern/board.json`, `References.md`, `report/section.md`, `report/build_section.py`, `combined/kicad/netlist.md`, custom footprints in `bow_light_fp.pretty/`, board header in `boatlight.kicad_pcb`, 3D renders (`boatlight_starboard.png`, `boatlight_port.png`, `boardview.png`), fab files (`bom.csv`, `cpl.csv`, `quote.md`, `quote_lines.json`, `board_commit.txt`), simulation scripts and results (`sim/README.md`, `results_drivers.json`, `results_paths.json`, `results_thermal.json`, `results_brightness.json`, `results_range_levels.json`, `results_screens.json`, `results_ringing.json`, `results_emi.json`, `hotplug.py`, `revpol.py`), and today's KiCad 10 ERC/DRC reports (`evidence/combined_erc.rpt`, `evidence/combined_drc.rpt`). Step 1 was completed and saved here before reading any file in `designs/d18650/review/` or `common/SharedReviewSummary.md`. In Step 2, all findings were cross-checked against `designs/d18650/review/REVIEWS.md`, `antigravity_review.md`, `antigravity_review_response.md`, `fable_review.md`, `fable_review_response.md`, and `common/SharedReviewSummary.md`; no Step 1 findings were deleted.

### Verdict

**Not ready to order as-is, but very close to prototype-ready.** No catastrophic schematic pinout, polarity, or copper-clearance faults were found, and ERC/DRC are clean (0 errors, 0 warnings). However, **three pre-order items must be resolved first**:
1. **Re-upload and verify `cpl.csv` in JLCPCB's 2D/3D placement preview (`AG-75`):** The last quote (`2026-12-10`) predates the layout flip (`DA-27`), the addition of `R45`/`R46` (`DA-29`), and the port-side tidy-up (`DL-24`), which moved over 78 parts and rotated polarized parts (`D30`, `Q8`, `U6`). Ordering with an unverified hand-edited `cpl.csv` risks backwards ICs/diodes/FETs.
2. **Confirm JLCPCB assembly process for `J1`/`J2` and `BT1` (`AG-76`):** Confirm two-sided reflow order (since `J1`/`J2`'s 2.10 mm shell legs protrude ~0.5 mm onto `F.Cu` where `BT1` sits, `DF-11`), hand-soldering of the 8 USB-C shell legs (`DF-6`), and attach the red-LED polarity note (`DF-7`). *(Step 2 note: `DF-9` already set `J1`/`J2` solder-mask expansion to 0, restoring 0.20 mm dams above JLCPCB's 0.13 mm white-mask minimum.)*
3. **Address or carefully guard against USB hot-plug `VBUS` overvoltage trapping (`AG-74`):** `D28`/`D29` (SS54) block reverse ring-back and `VBUS` has no bleed resistor after the diodes; a live USB plug-in can trap `VBUS` above `U1` (IP2312U)'s 6.5 V absolute maximum for milliseconds while `U1` is in OVP (> 5.6 V), far exceeding its 10 µs transient rating (and far longer than the 191 µs artifact reported by `hotplug.py`'s 200 µs stop time).

At the system/requirements level, the design is explicitly known to miss the 6 h nav runtime target (4.7 h full brightness), to be borderline/short of 2 nm red intensity unless the unmeasured tube wall is >= 50% diffusing, and to lack COLREG sector cut-offs without external screens; those are acceptable for a first prototype batch meant to measure the tube wall and validate the electronics.

### Findings

| ID | Short title | Severity | Status | Board(s) | New / Known |
| --- | --- | --- | --- | --- | --- |
| AG-74 | USB hot-plug can trap `VBUS` above `U1` 6.5 V abs max for milliseconds | High | Proven | `combined` | Partly known (`DO-18`, `AG-5`, `AG-38`, `FR-10`); trapped-charge duration & `hotplug.py` 200 µs truncation **New** |
| AG-75 | `cpl.csv` and quote are stale after layout flip and port-side move | High | Proven | `combined` | Known (`BO-2`, `DL-24`, `quote.md`) |
| AG-76 | `J1`/`J2` protruding shell legs and white-mask 0.50 mm pitch assembly risks | High | Suspected | `combined` | Known (`DF-6`, `DF-11`, `AG-33`; mask dam fixed in `DF-9`/`AG-31`/`FR-2`) |
| AG-77 | `D36` Schottky reverse leakage bypasses `U2` over-discharge cutoff in warm storage | Medium | Suspected | `combined` | Known (`DA-18`, `DO-5`, `AG-37`, `FR-8`) |
| AG-78 | `FID2` on `F.Cu` sits within 0.66–0.77 mm of `J1` peg hole and protruding shell leg | Medium | Proven | `combined` | **New** (introduced by `DL-27`) |
| AG-79 | `U1` `D1`/`VSET` pin loaded by `R6` + `D31` could affect 4.20 V charge-voltage detection | Medium | Suspected | `combined` | Known (`DO-5`, `DO-20`, `AG-40`) |
| AG-80 | 2 nm red intensity, green COLREG colour, and 6 h nav runtime targets not met on paper | Medium | Proven | `combined` | Known (`DO-1`, `DO-3`, `DO-16`, `DO-19`, `AG-1`, `AG-2`, `AG-4`, `AG-28`, `FR-3`, `FR-5`) |
| AG-81 | Charging with light ON prevents `U1` charge termination | Low | Proven | `combined` | **New** |
| AG-82 | `U9` power-up race (`R24*C14` > `R23*C13`) causes brief `PWR_CLR` glitch at cell insertion | Low | Proven | `combined` | **New** |
| AG-83 | `F.SilkS` battery length label collides with `C3` reference designator | Low | Proven | `combined` | **New** (introduced by `DL-28`) |
| AG-84 | `results_paths.json` omits the 1.25 A USB input copper path (`J1`/`J2` -> `D28`/`D29` -> `U1`) | Low | Proven | `combined` | **New** |
| AG-85 | `TH1` board heating throttles charging to half-rate above ~30–35 °C ambient | Info | Proven | `combined` | Known (`DO-7`, `AG-6`) |
| AG-86 | `nav/` and `stern/` cost estimates omit `J1`/`J2` hand-soldering and use pre-flip quote | Info | Proven | `nav`, `stern`, `combined` | Known (`CM-4`, `CM-6`, `DF-6`, `DO-15`, `AG-29`, `FR-16`) |

#### AG-74: USB hot-plug can trap `VBUS` above `U1` 6.5 V abs max for milliseconds
- **Severity:** High | **Status:** Proven | **Board:** `combined` | **New/Known:** Partly known (`DO-18`, `AG-5`, `AG-38`, `FR-10`); trapped-charge duration and `hotplug.py` truncation are **New**
- **Evidence:** `combined/kicad/netlist.md` (net `VBUS`: `C1.1, C21.1, D28.1, D29.1, D30.1, R7.1, R28.1, R36.1-R38.1, TP3.1, U1.8`), `sim/hotplug.py` (lines 43, 52–59). `R39` and `R40` (5.1 kΩ) bleed `VBUS_J1` and `VBUS_J2` *before* `D28`/`D29` (SS54), leaving no bleed resistor on `VBUS` itself. With `C1 + C21 = 32 µF` (derated ~12.8 µF at 5–6.5 V) and damper `R28 (2.2 Ω) + C23 (10 µF, ~4 µF derated)`, a 5.25–5.5 V live USB plug-in with 1.5 µH cable inductance has `Z0 ≈ 0.34 Ω` and rings above `U1` (IP2312U)'s 6.5 V absolute maximum (9 V for < 10 µs). `D30` (SMF5.0A) has `V_BR = 6.40–7.00 V` at 10 mA. Once cable current hits zero at the ring peak (~6.8–7.2 V), `D28`/`D29` reverse-biases and traps the charge on `C1 + C21 + C23`; `U1` enters OVP above 5.6 V and stops switching, so only microamps to ~1 mA discharge `VBUS`, keeping it above 6.5 V for milliseconds (500× longer than the 10 µs rating). In `sim/hotplug.py`, `T_END = 200e-6` (200 µs) stops the simulation while `VBUS` is still trapped above 6.5 V—which is why `FR-10`/`DO-18` saw `191 µs` (`200 µs - 9 µs` rise time).
- **Recommendation:** Add a bleed resistor (~1 kΩ–2.2 kΩ) or a lower-clamping TVS / Zener (e.g., 5.6 V Zener) on `VBUS`, or increase `C23` (to >= 22–47 µF with `R28 ≈ 0.5–1.0 Ω` so `R_damp ≈ Z0` and `C_damp >= C_bulk`) so `VBUS` never overshoots 6.5 V on hot-plug. For the first prototype, measure `VBUS` hot-plug overshoot at `TP3` with a short-ground-spring scope probe using a 5.0 V supply first.

#### AG-75: `cpl.csv` and quote are stale after layout flip and port-side move
- **Severity:** High | **Status:** Proven | **Board:** `combined` | **New/Known:** Known (`BO-2`, `DL-24`, `quote.md`)
- **Evidence:** `combined/fab/jlcpcb/quote.md` (lines 17–26, 28–50), `combined/fab/jlcpcb/cpl.csv`, `combined/fab/jlcpcb/bom.csv`. The latest JLCPCB quote (`2026-12-10`, 124 parts, 39 part numbers, $279.61) predates `DA-27` (78 `cpl.csv` rows changed, `R35`/`C26` moved to B.Cu), `DA-29` (`R45`/`R46` added, now 126 parts / 40 part numbers), and `DL-24` (49 more `cpl.csv` rows changed, `D30`, `Q8`, `U6` rotated). Furthermore, `quote.md` line 205 lists rotation offsets for `Q1-Q4, Q6, Q9, Q10` without mentioning `Q5, Q7, Q8` (same SOT-23 package), showing how hand-edited CPL notes can drift.
- **Recommendation:** Before ordering, upload the current `gerbers.zip` (stamped `59848f5`), `bom.csv`, and `cpl.csv` to JLCPCB, get a fresh quote, and visually inspect **every** polarized component (all LEDs, `D28–D36`, `Q1–Q10`, `U1–U6`, `U9`, `BT1`, `J1–J4`) in the 2D and 3D placement previews.

#### AG-76: `J1`/`J2` protruding shell legs and white-mask 0.50 mm pitch assembly risks
- **Severity:** High | **Status:** Suspected | **Board:** `combined` | **New/Known:** Known (`DF-6`, `DF-11`, `AG-33`; mask dam already fixed in `DF-9`/`AG-31`/`FR-2`)
- **Evidence:** `combined/kicad/bow_light_fp.pretty/USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod`, `combined/fab/jlcpcb/quote.md` (Order notes DF-6, DF-11), `combined/kicad/boatlight.kicad_pcb` (line 52 white mask, line 85 `pad_to_mask_clearance 0.05`).
  1. `J1`/`J2` (on B.Cu) have four 2.10 mm thru-hole shell legs that protrude ~0.5 mm through the 1.6 mm PCB onto `F.Cu`, where `BT1` (large SMT holder) sits. If B.Cu is reflowed first, the protruding pins interfere with the `F.Cu` paste stencil; if `F.Cu` is reflowed first, heavy `BT1` hangs upside down during B.Cu reflow.
  2. `J1`/`J2` have 0.30 mm wide pads on 0.50 mm pitch (0.20 mm copper-to-copper gap) with `solder_mask_margin 0`, and the B-row (B1–B12) is hidden underneath the metal shell. *(Step 2 note: `DF-9` confirmed `solder_mask_margin 0` gives 0.20 mm dams, above JLCPCB's 0.13 mm white-mask minimum; however, LeadFree HASL coplanarity on hidden 0.50 mm Row B pads and `U6` VSSOP-8 remains a practical assembly risk.)*
- **Recommendation:** Confirm JLCPCB's reflow sequence, fixture/glue cost for `BT1`, and hand-soldering cost for `J1`/`J2`'s 8 shell legs before placing the order (`DF-6`, `DF-11`), and check `J1`/`J2` pin continuity (`VBUS`, `GND`, `CC1`, `CC2`) on arrival.

#### AG-77: `D36` Schottky reverse leakage bypasses `U2` over-discharge cutoff in warm storage
- **Severity:** Medium | **Status:** Suspected | **Board:** `combined` | **New/Known:** Known (`DA-18`, `DO-5`, `AG-37`, `FR-8`)
- **Evidence:** `combined/kicad/netlist.md` (`BAT_N` -> `R41` 5.1 kΩ -> `D36` DSK16 -> `GND`), `design.json` (`drivers.check`: DSK16 `IR` max 0.2 mA at 60 V / 25 °C and 20 mA at 60 V / 100 °C), `sim/revpol.py` line 20 ("D36's leakage (1 µA) is an assumption"). When `U2` (XB5352A) trips over-discharge at 2.4 V, `GND` rises to ~+2.4 V above `BAT_N`, reverse-biasing `D36`. A 1 A 60 V Schottky diode's reverse leakage increases exponentially with temperature; in a warm 35–45 °C boathouse, `D36` can leak tens of microamps even at 2.4 V—10–30× higher than `U2`'s 1.5 µA power-down current—slowly draining the unprotected NCR18650GA below 2.0 V if stored flat.
- **Recommendation:** Measure `D36` reverse leakage at 2.4 V at room temperature and 45–50 °C on the first board (`DO-5`). On a future spin, replace `D36` with a low-leakage silicon switching diode (e.g., 1N4148W or BAV19W, < 25 nA reverse leakage), which still clamps `VM` to ~-1.0 V (well inside `U2`'s -6 V limit).

#### AG-78: `FID2` on `F.Cu` sits within 0.66–0.77 mm of `J1` peg hole and protruding shell leg
- **Severity:** Medium | **Status:** Proven | **Board:** `combined` | **New/Known:** **New** (introduced by `DL-27`)
- **Evidence:** `combined/kicad/boatlight.kicad_pcb` lines 143–146 (`FID2` at KiCad `(83.8, 24.0)` = board `(43.8, 9.0)` on `F.Cu`, 1 mm copper / 2 mm mask opening), `USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` (`J1` at `(45.5, 5.23)` on `B.Cu`, locating peg at board `(41.9, 9.59)` drill 0.65 mm, rear shell leg at `(41.37, 8.33)` pad 0.9×1.5 mm), and `combined/kicad/boatlight_starboard.png` (top right, below `"BOW ->"`). Edge-to-edge clearance from `FID2`'s 2 mm mask opening is only 0.66 mm to the peg hole and 0.77 mm to the plated shell slot whose pin protrudes 0.5 mm above `F.Cu` and will be hand-soldered from `F.Cu`.
- **Recommendation:** Move `FID2` at least 3–5 mm away from `J1`'s thru-hole legs and peg holes (e.g., to open space near `(50, 15)` or `(39, 15)` on `F.Cu`) on the next layout revision; for this prototype, verify in JLCPCB's DFM check that `FID2` has an acceptable keepout zone (noting JLCPCB primarily aligns on panel edge rails).

#### AG-79: `U1` `D1`/`VSET` pin loaded by `R6` + `D31` could affect 4.20 V charge-voltage detection
- **Severity:** Medium | **Status:** Suspected | **Board:** `combined` | **New/Known:** Known (`DO-5`, `DO-20`, `AG-40`)
- **Evidence:** `combined/kicad/netlist.md` (`U1.1 D1` -> `R6` 470 Ω -> `D31` TUOZHAN S2-2835SRTA-150mA -> `GND`), `design.json` (`power.charger`: "4.2 V (D1 has no RVSET resistor)"). On `IP2312U_VSET`, pin 1 (`D1`) dual-functions as the battery voltage selector (`VSET`) at power-up and the charging LED driver. A high-area 150 mA 2835 red LED (`D31`) has higher low-current leakage/lower knee voltage than a small indicator LED; if `IP2312U_VSET` misreads `VSET`, it could select 4.30 V, 4.35 V, or 4.40 V, overcharging the unprotected 4.20 V NCR18650GA cell (up to `U2`'s 4.30 V cutoff).
- **Recommendation:** On the first board, verify charge termination voltage on a bench power supply / monitored cell (confirm CV regulates at 4.20 V ± 1% and stop at 4.25 V if it climbs, `DO-5`/`DO-20`).

#### AG-80: 2 nm red intensity, green COLREG colour, and 6 h nav runtime targets not met on paper
- **Severity:** Medium | **Status:** Proven | **Board:** `combined` | **New/Known:** Known (`DO-1`, `DO-3`, `DO-16`, `DO-19`, `AG-1`, `AG-2`, `AG-4`, `AG-28`, `FR-3`, `FR-5`)
- **Evidence:** `design.json` (`key_figures`, `open_decisions`), `report/section.md`, `sim/results_range_levels.json`, `sim/results_screens.json`.
  - **2 nm red intensity (4.3 cd min):** `3.44 cd` at 25 °C (`3.01 cd` at 43 °C) on the reference 75% forward-scattering wall (only 69% / 38% of boards pass; 0% on the clearest wall). Only passes if the unmeasured tube wall is >= 50% diffusing. Green is `4.39 cd` on the reference wall (2% margin) and fails on clearer walls (`3.45 cd` / `2.41 cd`).
  - **Green COLREG chromaticity:** `D1–D3` (OSRAM LV CRBP.01, 492–512.5 nm at 350 mA) shift +3.5 to +4.5 nm longer at 66 mA (and 39 mA in 8HR mode), placing typical parts at the ~508 nm COLREG green boundary and longer bins outside it, with no JLCPCB bin selection.
  - **Nav runtime:** `4.7 h` (4.4–4.9 h; 4.2 h cold) at full brightness vs 6 h target. (8HR jumper gives 8.4 h, but for 1 nm / boats < 12 m only.)
  - **Sector cut-offs:** Without external screens, red (1.7 cd) and green (2.2 cd) leak strongly 30° across the bow, and stern leaks 5.1 cd dead ahead.
- **Recommendation:** Treat this prototype batch as a measurement platform: measure the actual RowKraft tube wall transmission/diffusion, measure red/green dead-ahead candela and green dominant wavelength at 66 mA and 39 mA, and decide whether to trim sense resistors or adopt external screens/all-round white mode.

#### AG-81: Charging with light ON prevents `U1` charge termination
- **Severity:** Low | **Status:** Proven | **Board:** `combined` | **New/Known:** **New**
- **Evidence:** `combined/kicad/netlist.md` (`L3.2` -> `VBAT`, `Q6.2` -> `VBAT`). There is no load-sharing power path or USB-detect light inhibit. If the light is turned on while charging, the LED drivers draw 342–527 mA from `VBAT` at 4.2 V (`sim/results_drivers.json`), which exceeds `U1` (IP2312U)'s ~100–150 mA charge-termination threshold. `U1` will remain in CV at 4.20 V until its 4 h CV timeout expires, accelerating cell ageing.
- **Recommendation:** Acceptable for a prototype (the screw cap must be off to charge, so users normally turn the light off), but document "turn light OFF before charging" in usage notes; on a future revision, a small NFET from `VBUS` to `PWR_CLR` could automatically turn the light off when USB is plugged in.

#### AG-82: `U9` power-up race (`R24*C14` > `R23*C13`) causes brief `PWR_CLR` glitch at cell insertion
- **Severity:** Low | **Status:** Proven | **Board:** `combined` | **New/Known:** **New**
- **Evidence:** `combined/kicad/netlist.md` (`R24` 5.1 kΩ + `C14` 22 µF -> `SUPV_VDD`, `tau = 112 ms`; `R23` 100 kΩ + `C13` 100 nF -> `PWR_CLR`, `tau = 10 ms`; `R20` 100 kΩ + `C10` 100 nF -> `PWR_BTN`, `tau = 10 ms`). At cell insertion (`VBAT = 3.7 V`), `SUPV_VDD` takes ~23.5 ms to reach `U9` (SSP61CN3002MR)'s 0.7 V minimum operating voltage, whereas `PWR_CLR` charges past `U5E`'s Schmitt threshold in ~9.2 ms. Thus `PWR_CLR` goes LOW (0–9 ms) -> HIGH (9–24 ms) -> LOW (24–150 ms) -> HIGH (>150 ms). Because `C13` holds `PWR_CLR` LOW at `t = 0` (clearing `U6` immediately) and `U5A` produces only a falling edge on `PWR_CLK` at ~9 ms (ignored by positive-edge-triggered `U6`), this does not cause a false turn-on—unless `VBAT` ramps slowly or `SW1` is pressed during the 9–24 ms window.
- **Recommendation:** Harmless for prototypes; confirm clean OFF-state power-up on the bench. Increasing `C13` to 1 µF in a future revision would eliminate the double-pulse on `PWR_CLR`.

#### AG-83: `F.SilkS` battery length label collides with `C3` reference designator
- **Severity:** Low | **Status:** Proven | **Board:** `combined` | **New/Known:** **New** (introduced by `DL-28`)
- **Evidence:** `combined/kicad/boatlight_starboard.png` (bottom-right of `BT1`, near `C3` at `(28.3, 98.5)`). The vertical silkscreen string `"** 18650 flat top, max length 67mm **"` added in `DL-28` on the right side of `BT1` runs into the `"C3"` reference label.
- **Recommendation:** Cosmetic only; shift `"C3"` to the right of the capacitor (or shorten/shift the battery note slightly upward) on the next board edit.

#### AG-84: `results_paths.json` omits the 1.25 A USB input copper path (`J1`/`J2` -> `D28`/`D29` -> `U1`)
- **Severity:** Low | **Status:** Proven | **Board:** `combined` | **New/Known:** **New**
- **Evidence:** `sim/results_paths.json` lines 1264–1357 (`"charge"` array) analyzes only `L3 -> Q2 (VBAT)`, `Q2 -> BT1.1 (BAT_RAW)`, and `BT1.2 -> U2 (BAT_N)`. It does not analyze `VBUS_J1` / `VBUS_J2` -> `D28`/`D29` -> `VBUS` -> `U1.8` at 1.25 A. Because `U1` (IP2312U) regulates its `VIN` pin to 4.5 V and `D28`/`D29` already drops ~0.35–0.40 V (`FR-6`, `AG-38`), any excessive copper drop on `VBUS_J1`/`VBUS_J2`/`VBUS` directly reduces charging current.
- **Recommendation:** Add the USB input path to `sim/paths.py` and verify `VBUS` at `U1.8` under 1.25 A charging on the first board. (Visually in `boardview.png`, these traces appear wide and short, so this is likely fine, just unverified by the script.)

#### AG-85: `TH1` board heating throttles charging to half-rate above ~30–35 °C ambient
- **Severity:** Info | **Status:** Proven | **Board:** `combined` | **New/Known:** Known (`DO-7`, `AG-6`)
- **Evidence:** `sim/results_thermal.json` lines 904–995 and 1279–1291 (`charge` -> `room air`): at 35 °C ambient (95 °F, typical summer boathouse), `TH1` reaches 45.2 °C (49.5 °C hot case) while the cell is 41.1 °C (46.1 °C hot case), crossing the 45 °C half-rate threshold at 34.8 °C ambient (30.2 °C hot case).
- **Recommendation:** Conservative and protects the 45 °C cell charging limit; measure the actual `TH1`-to-cell temperature delta during 1.5 A charging on the first board and trim `R31` only if charging throttles prematurely at normal room temperature.

#### AG-86: `nav/` and `stern/` cost estimates omit `J1`/`J2` hand-soldering and use pre-flip quote
- **Severity:** Info | **Status:** Proven | **Board:** `nav`, `stern`, `combined` | **New/Known:** Known (`CM-4`, `CM-6`, `DF-6`, `DO-15`, `AG-29`, `FR-16`)
- **Evidence:** `design.json` (`quote`, `added_after_quote`), `combined/fab/jlcpcb/quote.md`, `nav/board.json`, `stern/board.json`, `report/section.md`. The cost tables are based on the 2026-12-10 quote (plus estimated $1.70 for `R45`/`R46`) and exclude the ~$5/order hand-soldering fee for `J1`/`J2`'s 8 shell legs (`DF-6`), any fixture/glue fee for `BT1` (`DF-11`), and conformal coating (~$38/order, `DO-15`).
- **Recommendation:** Update `quote.md`, `quote_lines.json`, `design.json`, and `report/section.md` after obtaining the post-flip JLCPCB quote with the `DF-6`/`DF-11` order notes answered.

### Earlier conclusions disagreed with

1. **`DO-18` and `FR-10` ("over 6.5 V for 16–27 µs" / "up to 191 µs"):** The `191 µs` duration in `DO-18` and `FR-10` is an artifact of `sim/hotplug.py` terminating at `T_END = 200 µs` (`200 - 9 = 191 µs`). Because `D28`/`D29` block reverse current back into the USB cable, `D30` (`SMF5.0A`) stops conducting below its 6.4–7.0 V breakdown knee, `U1` enters OVP above 5.6 V, and `VBUS` has no bleed resistor after `D28`/`D29`, any overshoot into the 6.5–7.0 V window is **trapped for milliseconds**, not 16–191 µs (`AG-74`). `hotplug.py` should be extended past 200 µs with a realistic `U1` OVP standby load (~0.5–1 mA), and this deserves higher priority than a brief transient.
2. **`DL-27` (Done — "`FID2` moved to a clear spot at `(43.8, 9.0)`"):** `DL-27` checked copper/silkscreen/courtyard clearances on `F.Cu` but missed that `FID2`'s 2.0 mm mask opening sits 0.66 mm from `J1`'s 0.65 mm NPTH locating peg hole and 0.77 mm from `J1`'s protruding plated shell leg (`AG-78`), which protrudes 0.5 mm onto `F.Cu` and is meant to be hand-soldered from `F.Cu` (`DF-6`).
3. **`DL-28` (Done — "Labels and QR codes fitted cleanly"):** The right-side `"** 18650 flat top, max length 67mm **"` label collides with the `"C3"` reference designator on `F.SilkS` (`AG-83`).
4. **`designs/d18650/review/REVIEWS.md` line 19 ("State on 2026-12-10: ... CPL rotations verified"):** Still carries a stale `2026-12-10` summary implying CPL rotations are verified, whereas `BO-2` and `DL-24` correctly note that 78+ parts moved in `DA-27` and 49 more in `DL-24` (with `D30`, `Q8`, `U6` rotated) and have not yet been verified in JLCPCB's placement preview (`AG-75`).
5. **Earlier fixes checked and confirmed present:** `DA-27`/`DL-23` (layout turned round so green faces starboard and red faces port with LED edge to the bow), `DA-28` (`R24` moved to `VBAT`), `DA-29` (`R45`/`R46` 220 Ω on jumper pin 1), `DF-9` (`J1`/`J2` mask margin 0 -> 0.20 mm dams, round 0.80 mm peg hole, 1.5 mm rear shell pads), `DF-10` (`U1` exposed pad shrunk to 2.1×2.1 mm), and `DL-24`/`DL-26` (tidied port side, 3.7 mm rounded corners, 0 ERC/DRC).

### What to measure on the first boards (priority order)

1. **Pre-power continuity & visual inspection:** Check `VBUS_J1`, `VBUS_J2`, `VBUS`, `VBAT`, `VLED`, `BAT_RAW` to `GND` for shorts (especially hidden `J1`/`J2` B-row pins and `U6` VSSOP-8); verify polarity of `D1–D36`, `Q1–Q10`, `U1–U6`, `U9`, `BT1`, `J1–J4`.
2. **USB hot-plug `VBUS` transient (no cell, then with cell):** Scope `TP3` (`VBUS`) with a short ground spring while plugging in 5.0–5.25 V USB chargers/cables; verify peak and **full decay time** above 6.5 V (`AG-74`, `DO-18`).
3. **Charge termination voltage, `D1`/`VSET`, and full charge cycle:** With a lab supply or monitored cell on `BT1`, verify `U1` regulates CV at **4.20 V ± 1%** (stop at 4.25 V if it climbs, `AG-79`/`DO-20`), completes a full 1.5 A charge from empty without `U2` tripping (`FR-12`), lights `D31` (red) while charging and `D32` (green) when full, works at 4.75 / 5.0 / 5.25 V (`FR-6`), and check `TH1` vs cell surface temperature at 1.5 A (`AG-85`).
4. **Reversed cell test (without USB, then with USB plugged in):** Insert a current-limited lab supply (then a cell) backwards; verify `D33` lights, `Q2` stays OFF, `U2` survives (`AG-10`) and `VM` stays well within -6 V, and `U9` `VIN` stays above -0.3 V (`DA-28`).
5. **First cell insertion & `U2` / `U9` cutoff:** Verify whether `U2` needs a brief USB plug-in to wake up on first cell insertion, verify light starts OFF cleanly (no flash on insertion, `AG-82`), verify `U9` turns light OFF cleanly near 3.07–3.15 V cell voltage, and measure `D36` reverse leakage / standby current after `U2` over-discharge trip at 25 °C and 50 °C (`AG-77`, `FR-8`).
6. **LED currents, TPS61165 low-voltage regulation, and runtime:** Measure red, green, and white currents in 4HR and 8HR modes and cell current from 4.2 V down to cutoff; verify `U3`/`U4` hold regulation down to cutoff (`DL-15`).
7. **Mode swap transient while ON:** Scope `FB_GW` (`U4` pin 6) and green LED current during stern-to-nav jumper swap at 4.2 V cell in both `J3` positions (confirm `FB_GW` < 3.0 V abs max, `DA-8`).
8. **Optics, thermals, and moisture in the RowKraft tube:** Measure real tube wall transmission/diffusion (`DO-3`), dead-ahead red/green candela and green dominant wavelength at 66 mA and 39 mA (`AG-80`, `FR-3`), steady-state cell/LED/`U9` temperatures in the closed tube (`AG-39`), and moisture sensitivity on `SW1`/`R20`/`R23`/`R25` before and after hand conformal coating (`DO-21`, `FR-4`).

### What was found sound, and what could not be checked

- **Sound:**
  - **IC pinouts:** Verified `U1` (IP2312U_VSET ESOP-8), `U2` (XB5352A SOT-23-5), `U3`/`U4` (TPS61165DBVR SOT-23-6), `U5` (74HC14D SOIC-14, including unused gate 4 input tied to GND and gates 5–6 chained as a non-inverting Schmitt buffer), `U6` (AiP74LVC1G74YA8 VSSOP-8), and `U9` (SSP61CN3002MR SOT-23-3) against datasheets and `netlist.md`.
  - **LED orientation & faces:** With USB-C up and `BOW` edge (`x = 55.8`) forward, green (`F.Cu`) faces starboard and red (`B.Cu`) faces port; all LEDs (`D20`/`D24` at `y = 19.3 mm`, `D1`/`D4` at `y = 29.325 mm`) clear the 15.9 mm opaque screw cap.
  - **Sense resistors & MOSFET ratings:** All sense-resistor combinations (`1.78 Ω` / `3.04 Ω` red, `3.04 Ω` / `5.1 Ω` green, `1.91 Ω` / `2.56 Ω` white) match claimed currents; `AO3422` (`Q4`/`Q5`) is confirmed 55 V with `Vgs(th) <= 2.0 V` and `Rds(on) <= 200 mΩ` at `Vgs = 2.5 V` (safe at `VBAT = 3.0 V`, `Vgs = 2.8 V`); `DSK16` (`D34`/`D35`) 60 V rating provides margin over TPS61165's 38 V OVP; `FNR5040S220MT` (1.6 A sat) covers TPS61165's 1.2 A typ / 1.44 A max switch limit.
  - **BOM / Netlist / ERC / DRC consistency:** All 126 BOM parts (42 lines, 40 unique LCSC numbers) match `netlist.md` in value, LCSC, MPN, and footprint; `board_commit.txt` (`59848f5`) matches the latest PCB commit; ERC and DRC report 0 errors and 0 warnings; `paths.py` copper drops and via currents on discharge and battery-charge paths are well within IPC-2221 limits.
  - **Reverse-polarity architecture:** Moving `Q3` source to `WRONG_POL_A`, `R24` to `VBAT`, and adding `R41` + `D36` cleanly protects `Q2`, `U2`, and `U9` against reversed cells with or without USB connected.
- **Could not check:**
  - Exact per-part X/Y and rotation match between all 126 rows of `cpl.csv` and `boatlight.kicad_pcb` (no shell/script execution permitted; `boatlight.kicad_pcb` is 65k lines).
  - Contents of `gerbers.zip` binary archive or JLCPCB's live 2D/3D placement preview.
  - Exact physical dimensions of `Amphenol 12401598E4#2A` vs the custom footprint (especially the 0.25 mm B-row stagger) and `IP2312U_VSET` ESOP-8 pad geometry against the PDF drawings.
  - Actual RowKraft tube optical properties, physical fit of the 65 mm NCR18650GA in `BH-18650-B1BA002`, and unmodeled parasitic behaviors (`IP2312U` `D1`/`VSET` threshold with `D31`, `XB5352A` wake-up, charge over-current limit, and off-state resistance).

### Prompt

````text
You are doing an independent design review of ONE hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit d2acfd9 on main, plus uncommitted changes that only move review documents). Do not modify, create or delete any file inside that repository.

The repository holds designs for rowing-shell navigation lights: a nav light (red to port, green to starboard) at the bow and a white stern light, each a 55 x 109 mm board standing in a translucent tube (56.3 mm inside, opaque screw cap over the top 15.9 mm), a drop-in replacement for the RowKraft light's board. Start with README.md, AGENTS.md ("Words the user uses" explains the board edges and coordinates) and designs/README.md.

## Design to review

designs/d18650: one board, combined/ (nav or stern light by jumper), laid out, routed and quoted at JLCPCB; nav/ and stern/ are cost estimates only. One unprotected NCR18650GA cell in a holder, IP2312U charger, TPS61165 boost LED drivers, cell protection, soft power latch.

Review only this design, including its variants. Other designs may be read for comparison, but report findings on this one only.

## Rules

- IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools, and your file write tool for the one report file named below.
- What a shell would have given you is in C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/d18650/evidence/: git_log.txt (last 40 commits touching the design, with files), files.txt (git ls-files of the design), and for each board <board>_erc.rpt and <board>_drc.rpt (kicad-cli 10, all severities, with schematic parity, run today on copies).
- For each board read kicad/netlist.md (every part with value, LCSC, MPN, footprint, pins and nets; every net with its pins) where it exists, rather than the .kicad_sch. Read the .kicad_pcb for positions, footprints, tracks and zones. Read fab/ (bom.csv, cpl.csv, quote.md), board.json, design.json, sim/ (scripts, README and results_*.json) and the design's README or report/section.md.
- Give evidence for every finding: file, reference designators, nets, coordinates, datasheet figures, your calculation. Keep proven faults apart from suspected ones, and say what you could not check.

## Step 1: your own review

Do this BEFORE opening anything in designs/d18650/review/, any REVIEWS.md, common/SharedReviewSummary.md, any *_review*.md file or any PDF. Check at least:
1. Schematic: every IC's pins against its datasheet figures as you know them, power path, charging and cell protection, reversed cell or reversed plug, USB input, LED currents and resistor or driver settings, on/off circuit, absolute maximum ratings, what happens at a flat cell and at first power-up.
2. Board: placement against the tube and the edges, LED faces and sides (red to port and green to starboard with the LED edge to the bow), parts under the opaque cap, courtyards, track widths against current, thermal, connectors and mechanical fit, silkscreen and polarity marks, the ERC and DRC reports.
3. Fab files: bom.csv against netlist.md (LCSC, MPN, values, footprints), cpl.csv designators, positions and rotations against the board, quote.md against the BOM, stale or missing files.
4. Requirements: brightness and range (1 nm and 2 nm), sector cut-offs, run time, charge time, cost, as the design's own documents state them, and whether the simulations and results files support the claims.
5. Variants (if any): differences from the base board that are not listed in board.json "variant_of" / "builds", and fixes made to one board and not the others.

Save your Step 1 findings in the report file before Step 2.

## Step 2: compare with earlier reviews

Now read designs/d18650/review/ (REVIEWS.md, the dated reviews, antigravity_review.md, fable_review.md and the response files, where they exist) and common/SharedReviewSummary.md. For each of your findings add "New" or "Known (<ID>)". List earlier conclusions (Fixed, Done, Decided, or a response's verdict) you disagree with, and why. Do not delete Step 1 findings that turn out to be known.

## Report

Write the report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/d18650/review.md (that file only). Start with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and your method. Then:
1. Verdict: is this design ready to order as prototypes, and what must be done first.
2. Findings table, then one paragraph or more per finding. Number them D-1, D-2, ... (they will be given AG numbers when filed). For each: short title, severity (Critical / High / Medium / Low / Info), proven or suspected, board(s), evidence, recommendation, and New or Known.
3. Earlier conclusions you disagree with.
4. What to measure on the first boards, in priority order.
5. What you found sound, and what you could not check.
Use heading levels ### and below. Also print a one-paragraph summary as your final answer.
````
