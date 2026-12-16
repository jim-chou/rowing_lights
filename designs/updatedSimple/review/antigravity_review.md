# Antigravity reviews of updatedSimple

Reviews of the updatedSimple design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-15 | [bowstern_smt production review](#2026-12-15-bowstern-production-review) | AG-183 to AG-195 | Gemini 4 Carbon (medium), in the Antigravity app | `63a10ba` |
| 2026-12-14 | [bowstern_smt white LEDs](#2026-12-14-bowstern-white-leds) | AG-176 to AG-182 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `6e783c5` |
| 2026-12-14 | [bowstern_smt red/green LED balance](#2026-12-14-bowstern-red-green-balance) | AG-169 to AG-175 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `253f42f` |
| 2026-12-14 | [updatedSimple second independent review](#2026-12-14-updatedsimple-second-independent-review) | AG-155 to AG-168 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [updatedSimple independent review](#2026-12-14-updatedsimple-independent-review) | AG-116 to AG-129 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-13 | [updatedSimple battery and LED placement](#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `a9b8e08` |

---

<a id="2026-12-15-bowstern-production-review"></a>

## 2026-12-15: bowstern_smt production review (AG-183 to AG-195)

**Reviewer model:** Gemini 4 Carbon (medium), in the Antigravity app  
**Repository commit:** `63a10ba` on `main` (board stamp `8bea410` in [`board_commit.txt`](../bowstern_smt/fab/jlcpcb/board_commit.txt))  
**Design reviewed:** `designs/updatedSimple/bowstern_smt`  
**Method:** Read-only pre-production review using Konnect MCP (`find_shorted_nets`, `find_orphan_items`, `find_single_pin_nets`, `run_erc`, `get_drc_violations`, `run_design_review`, `validate_for_manufacturing`, `get_jlcpcb_part`) and KiCad 10 `kicad-cli` DRC on a scratch copy outside the repository; repository consistency checks (`fab_outputs.py --check`, `variant_check.py`, `netlist_md.py --check`, `wired.py --check`, `report_check.py`); direct inspection of `updatedSimple.kicad_pcb` footprint/pad/trace/via/zone geometry, custom `.kicad_mod` footprints in `RowKraft.pretty/`, `gerbers.zip` (`F_Paste`, `B_Paste`, `PTH.drl`, `NPTH.drl`), 3D renders (`render_usb_face.png`, `render_battery_face.png`, `wired.png`, `schematic.png`), [`cpl.csv`](../bowstern_smt/fab/jlcpcb/cpl.csv), both BOMs ([`fab/jlcpcb/bom.csv`](../bowstern_smt/fab/jlcpcb/bom.csv) and [`fab/bom.csv`](../bowstern_smt/fab/bom.csv)), [`quote.md`](../bowstern_smt/fab/quote.md), single-LED current-sharing calculations via [`runtime_model.py`](../sim/runtime_model.py), live DigiKey API lookups on all 20 US BOM lines, and datasheet checks (`3PEAK TPB4056B`, `GCT USB4125-GF-A-0190`).

### 1. Verdict

**NOT READY FOR VOLUME PRODUCTION** *(Prototype-order ready for a 5–10 board JLCPCB pilot batch once `8bea410` is re-uploaded with `"Confirm Parts Placement: Yes"` and an incoming `U1` back-side solder check).*

Three blockers hold a production run:
1. **US BOM charger UVLO conflict (`AG-183`):** `3PEAK TPB4056B2X-ES1R` (`4.55 V` minimum operating `VIN`, ~`200 mV` UVLO hysteresis) placed behind `D53` (`~0.45 V` Schottky drop at `1 A`) drops below `4.55 V` on compliant `4.75–5.00 V` USB ports/cables under `1 A` load, causing UVLO hiccup oscillation or refusal to charge.
2. **Unpreviewed `UX-20` bottom-LED move and blind `C17215415` white-LED orientation at JLCPCB (`AG-184`):** `UX-20` (`8bea410`) moved `12` bottom-side LEDs after the last JLCPCB upload (`e496c75`), and JLCPCB's preview renders no body or polarity mark for `C17215415` (`12` white LEDs).
3. **Zero built prototypes, tight `BT1`/tube clearance, and `BT1` `3.2 mm` mounting holes colliding with `J4`/STERN cap and QR codes for standard M3 / #4-40 hardware (`AG-185`).**

### 2. Checks Passed

- **Parity & repository checks:** `fab_outputs.py --check`, `variant_check.py`, `netlist_md.py --check`, `wired.py --check`, and `report_check.py` all pass (`0` errors).
- **Schematic & PCB connectivity:** `0` ERC errors (`118` benign grid/lib-symbol warnings), `0` shorted nets, `0` orphan items, `0` single-pin nets, `0` unrouted PCB connections.
- **CPL & DFM geometry:** All `48` placed rows in [`cpl.csv`](../bowstern_smt/fab/jlcpcb/cpl.csv) match PCB X, Y, and Layer to `< 0.01 mm`. Minimum trace width is `0.25 mm`, minimum via is `0.60/0.30 mm` (`0.15 mm` annular ring), and `J2` (`USB4125-GF-A-0190`, 6-pin power-only, no locating pegs) has `0.29–0.45 mm` white solder-mask dams (`> 2×` JLCPCB's `0.13 mm` white-mask minimum) and `1.90 mm` PTH stakes protruding `0.30 mm` into bare `B.Cu` (>34 mm from all bottom SMT LEDs).
- **JLCPCB stock:** All `16` lines in [`fab/jlcpcb/bom.csv`](../bowstern_smt/fab/jlcpcb/bom.csv) are in stock (`1,022` pcs minimum on `C5246813` `J2`; `4,795` to `9.3M` pcs on the rest).

### 3. Findings

| ID | Short title | Severity | Status | New / Known |
| --- | --- | --- | --- | --- |
| AG-183 | US BOM charger `TPB4056B2X-ES1R` (`4.55 V` min `VIN`) conflicts with `D53` drop on standard USB ports | Critical | Proven | **New** (`UX-19`) |
| AG-184 | Unpreviewed `UX-20` bottom-LED move and blind `C17215415` white-LED orientation at JLCPCB | Critical | Proven | Known (`quote.md`) |
| AG-185 | Zero prototypes built, tight `BT1`/tube fit, and `BT1` `3.2 mm` holes collide with `J4`/STERN cap & QR codes for M3/#4-40 nuts | Critical | Proven | Partly known (`UR-1`, `UR-3`, `UX-7`); M3/`J4`/QR hardware clash & `J4` courtyard omission **New** |
| AG-186 | Solder-paste Gerbers plot paste apertures on all 30 unpopulated / DNP SMD footprints | Warning | Proven | **New** |
| AG-187 | US DigiKey BOM resistor `311-5.10KCRCT-ND` (`R5, R6, R15`) has `0` Cut Tape / Digi-Reel stock | Warning | Proven | **New** |
| AG-188 | `U1` open `1.6 mm` PTH hole inside SMD thermal pad risks solder wicking and thermal throttling in automated reflow | Warning | Suspected | Partly known (`UX-7`, `AG-158`) |
| AG-189 | Marine ingress exposure: unsealed `IP40` switch `V-154-1C25` in BOM, exposed live `J4`, and no conformal coating | Warning | Proven | **New** production detail |
| AG-190 | Unverified reverse-cell transient (`-0.6 V` on `U1.BAT` vs `-0.3 V` abs max) and disabled charge NTC (`TEMP = GND`) | Warning | Suspected | Known (`UR-9`, `UX-11`) |
| AG-191 | COLREG limits, thermal/bin drift of red/green ratio, and `6.6 h` aged bow runtime | Warning | Proven | Known (`UR-2`, `UX-17`) |
| AG-192 | No local board fiducials on `F.Cu` or `B.Cu` | Suggestion | Proven | **New** |
| AG-193 | Incomplete schematic `LCSC`/`MPN` fields, missing `MPN` column in JLCPCB BOM, and unregistered `fab/bom.csv` in `board.json` | Suggestion | Proven | Known (`UR-16`) + **New** (`UX-19` `board.json`) |
| AG-194 | Unassigned SPICE models and stale `UX-20` text in `3dmodels/SOURCES.md` | Suggestion | Proven | Partly known + **New** stale line |
| AG-195 | Inherited `J1`-under-`SW1` DRC errors (`6`) and Konnect heuristic false positives cause automated DFM gate failure | Suggestion | Proven | Known baseline + **New** Konnect audit check |

#### Critical

##### AG-183 — US BOM charger `TPB4056B2X-ES1R` (`4.55 V` min `VIN`) conflicts with `D53` Schottky drop on standard USB ports
- **Severity:** Critical | **Status:** Proven | **New/Known:** **New** (introduced by `UX-19`)
- **Location:** `U1` (`3PEAK TPB4056B2X-ES1R`, `Digi-Key 5503-TPB4056B2X-ES1RCT-ND`) + `D53` (`Comchip CDBA540-HF`) in [`fab/bom.csv`](../bowstern_smt/fab/bom.csv).
- **Evidence:** Unlike JLCPCB's TOPPOWER `TP4056` (`C16581`, `4.0 V` minimum operating `VCC`), which merely enters resistive pass-FET dropout below `5.2 V` (`UR-14`), [`fab/bom.csv`](../bowstern_smt/fab/bom.csv) line 19 and the 3PEAK `TPB4056B` datasheet specify a **`4.55 V` to `9.8 V` operating input range** with **`200 mV` typical (`120–280 mV`) UVLO hysteresis**, shutting down the charger below UVLO. On a compliant `5.00 V` USB source with `0.15–0.25 Ω` cable drop (`4.75–4.85 V` at `J2` under `1 A` charge), subtracting `D53` (`CDBA540-HF`, `Vf ≈ 0.45 V` at `1 A`, `0.55 V` max at `5 A`) pulls `U1.VCC` to **`4.30–4.40 V`** — tripping UVLO shutdown (`I_charge → 0`), letting `U1.VCC` rebound to `~4.70 V` unloaded (`> 4.55 V`), and causing **continuous UVLO hiccup oscillation** or refusal to charge.
- **Fix:** For US-sourced builds where `J1` and `J3` are unpopulated, either populate `D53` with a `0 Ω` jumper / ultra-low-$V_f$ ideal diode, or select a `4.0 V`-min-`VIN` charger IC.

##### AG-184 — Unpreviewed `UX-20` bottom-LED move and blind `C17215415` white-LED orientation at JLCPCB
- **Severity:** Critical | **Status:** Proven | **New/Known:** Known ([`quote.md`](../bowstern_smt/fab/quote.md))
- **Location:** `D14–D19` (green) and `D28–D50` even (white) in [`cpl.csv`](../bowstern_smt/fab/jlcpcb/cpl.csv) and [`quote.md`](../bowstern_smt/fab/quote.md).
- **Evidence:** [`quote.md`](../bowstern_smt/fab/quote.md) lines 5–23: the `2026-12-15 11:03` JLCPCB upload (`$154.54`) used files stamped `e496c75`, prior to `UX-20` (`8bea410`), which moved `6` green LEDs (`D1–D6` → `D14–D19`) and `6` battery-face white LEDs (`D41–D51` odd → `D40–D50` even). In addition, JLCPCB's 2D/3D placement preview draws **no body or polarity mark** for `C17215415` (`D28–D50` even).
- **Fix:** Re-upload `8bea410`-stamped files to JLCPCB to inspect `B.Cu` placement, select **"Confirm Parts Placement: Yes"** on the order, attach a written polarity note (*"`D28–D50` even (`C17215415`) and `D14–D19` (`C17637249`): large pad = CATHODE (`GND`); `D7–D12` (`C17189008`): large pad = ANODE"*), and validate a `5–10` board pilot batch before ordering production volume.

##### AG-185 — Zero physical prototypes built, tight `BT1`/cell/tube fit, and `BT1`'s `3.2 mm` screw holes cannot fit standard M3 / #4-40 hardware on `F.Cu`
- **Severity:** Critical | **Status:** Proven | **New/Known:** Partly known (`UR-1`, `UR-3`, `UX-7`); M3/`J4`/QR hardware clash and `J4` courtyard omission **New**
- **Location:** `BT1` (`MPD BH-18650-PC` at `(133.5, 78.65)`), `J4` (`(127.0, 94.5)`, rot `180°`), and QR codes on `F.Cu` ([`render_usb_face.png`](../bowstern_smt/fab/render_usb_face.png), [`PinHeader_1x03_XKB_P2.54_RightAngle_SMD.kicad_mod`](../bowstern_smt/kicad/RowKraft.pretty/PinHeader_1x03_XKB_P2.54_RightAngle_SMD.kicad_mod)).
- **Evidence:**
  1. **Unverified tube/cell fit (`UR-1`, `UX-7`):** No board has been built ([`README.md`](../../../README.md)); `BH-18650-PC` cavity length with the `69.1 mm` protected cell is unmeasured, and its `21.31 mm` datasheet height leaves **`0.60 mm` (`0.21 mm` with side play)** to the `56.3 mm` tube bore (KiCad renders use a `19.0 mm` sister-part model, `BatteryHolder_MPD_BH-18650-PC2.step`).
  2. **New — `BT1` mounting hardware clash (`UR-3`):** `BT1`'s top `3.20 mm` NPTH hole (`(133.5, 87.095)` in `updatedSimple-NPTH.drl`) has only **`2.69 mm` center-to-edge clearance** to `J4`'s plastic body (`x = 130.81`, `y = 88.02..90.52`) and to the **STERN jumper cap** (`QPC02SXGN-RC`) seated on pins 1–2 (`x = 130.81`, `y = 82.05..88.02`). Standard M3 hex nuts (`3.18 mm` corner radius), M3 pan heads (`2.8–3.0 mm` radius), M3 washers (`3.5 mm` radius), and #4-40 nuts (`3.67 mm` corner radius) collide with `J4` and block inserting the STERN jumper cap. DRC missed this because [`PinHeader_1x03_XKB_P2.54_RightAngle_SMD.kicad_mod`](../bowstern_smt/kicad/RowKraft.pretty/PinHeader_1x03_XKB_P2.54_RightAngle_SMD.kicad_mod) line 10 defines `F.CrtYd` over the SMD pads only (`±1.83 mm` in Y), omitting the `12.48 mm` body and pins. Similarly, the bottom `3.20 mm` hole `(133.5, 142.705)` sits **`2.60 mm`** from the `"Github Link:"` QR code (`x = 130.9`), so an M3 nut/head overlaps the QR finder modules. Without screws, a `~56 g` cell + holder hangs solely on two `1.57 mm` solder pins `72.9 mm` apart.
- **Fix:** Verify fit on a pilot batch first. On a production PCB spin, shift `J4` `≥ 1.5 mm` toward the LEDs (and expand `J4`'s `F.CrtYd` over its full body and pins) and shift/shrink the QR codes `~1 mm`; on the current board, use foam/adhesive support in the tube or M2.5 screws with `≤ 5.0 mm` OD round/nylon nuts.

#### Warnings

##### AG-186 — Solder-paste Gerbers plot paste apertures on all 30 unpopulated / DNP SMD footprints
- **Severity:** Warning | **Status:** Proven | **New/Known:** **New**
- **Location:** `updatedSimple-F_Paste.gbr` (`132` flashes) and `updatedSimple-B_Paste.gbr` (`48` flashes) in [`gerbers.zip`](../bowstern_smt/fab/jlcpcb/gerbers.zip); [`fab_outputs.py`](../../../common/fab/fab_outputs.py).
- **Evidence:** Direct Gerber inspection shows KiCad 10's `kicad-cli pcb export gerbers` plots full `2.2 × 2.2 mm` and `1.25 × 2.2 mm` paste apertures on all `24` `dnp` LEDs (`D1–D6`, `D20–D25`, `D29–D51` odd), and optional unpopulated parts `J3`, `D52`, `D54`, `R13`, `R14`, `R16` are not marked `dnp`. While JLCPCB's in-house PCBA CAM normally strips unplaced apertures, any stencil ordered directly from `gerbers.zip` (e.g., for US DigiKey builds) will print paste on `30` empty footprints — risking loose solder balls and bridges across `J3`'s bare `0.29 mm`-gap USB-C pads during reflow.
- **Fix:** Mark `J1, J3, D52, D54, R13, R14, R16` `DNP` for the standard `J2`-only build, and clear paste layers on DNP/unplaced footprints on the temporary `pcbnew` copy in [`fab_outputs.py`](../../../common/fab/fab_outputs.py) before plotting.

##### AG-187 — US DigiKey BOM resistor `311-5.10KCRCT-ND` (`R5, R6, R15`) has `0` Cut Tape / Digi-Reel stock
- **Severity:** Warning | **Status:** Proven | **New/Known:** **New**
- **Location:** `R5 R6 R15` (`YAGEO RC0805FR-075K1L`, `Digi-Key 311-5.10KCRCT-ND`) in [`fab/bom.csv`](../bowstern_smt/fab/bom.csv) line 16.
- **Evidence:** Live DigiKey API lookup (2026-12-15) reports **`0` stock** in Cut Tape (`311-5.10KCRCT-ND`), **`0` stock** in Digi-Reel (`311-5.10KCRDKR-ND`), and **`0` stock** in 5,000-pc Tape & Reel (`311-5.10KCRTR-ND`, 24-week lead time); the `1,090,000` aggregate stock belongs solely to a `30,000`-pc MOQ Marketplace reel (`2266-RC0805FR-075K1LTR-ND`). All other `19` lines in `fab/bom.csv` are active and in stock in Cut Tape/Bulk.
- **Fix:** Replace with Stackpole **`RMCF0805FT5K10`** (`Digi-Key RMCF0805FT5K10CT-ND`, **98,698 in stock** Cut Tape, `$0.027` @ 10, AEC-Q200) or Vishay **`CRCW08055K10FKEA`** (`Digi-Key 541-5.10KCCT-ND`, **130,819 in stock**, `$0.044` @ 10).

##### AG-188 — `U1` open `1.6 mm` PTH hole inside SMD thermal pad risks solder wicking and thermal throttling in automated reflow
- **Severity:** Warning | **Status:** Suspected | **New/Known:** Partly known (`UX-7`, `AG-158`)
- **Location:** `U1` pad `9` in [`ESOP-8_3.9x4.9mm_P1.27mm_EP2.3x3.1mm_SolderHole1.6mm.kicad_mod`](../bowstern_smt/kicad/RowKraft.pretty/ESOP-8_3.9x4.9mm_P1.27mm_EP2.3x3.1mm_SolderHole1.6mm.kicad_mod) lines 15–16.
- **Evidence:** An untented `1.60 mm` plated hole (`2.01 mm²` = `28%` of the `2.3 × 3.1 mm` pad area) sits under a solid `2.3 × 3.1 mm` `F.Paste` stencil opening, and the JLCPCB quote includes `$0` hand soldering. Capillary wicking down the `1.6 mm` barrel during reflow can starve the `EPAD` thermal joint (masked electrically because pin `3` is also `GND`), causing `U1` (`1.3–2.0 W` at `1 A`) to overheat and throttle sharply.
- **Fix:** Add a mandatory post-delivery assembly step to inspect and hand-fill `U1`'s back-side hole with solder on JLCPCB builds; for volume SMT production, switch `U1` to a standard `0.30 mm` tented thermal-via `ESOP-8` footprint (such as `SOP-8-1EP_3.9x4.9mm_P1.27mm_EP2.4x3.2mm` in `RowKraft.pretty`).

##### AG-189 — Marine ingress exposure: unsealed `IP40` switch `V-154-1C25` in BOM, exposed live `J4`, and no conformal coating
- **Severity:** Warning | **Status:** Proven | **New/Known:** **New** production detail
- **Location:** `SW1` (`Omron V-154-1C25`, `Z4619-ND`) in [`fab/bom.csv`](../bowstern_smt/fab/bom.csv) line 18; `J4` on `F.Cu`.
- **Evidence:** `V-154-1C25` is **`IP40` unsealed** (`-25 °C` to `+80 °C`) with only **`291` pcs** in DigiKey stock (`26`-week lead time), whereas [`README.md`](../../../README.md) line 8 cites replacing the switch with an IPX-rated part and the schematic notes the drop-in **`IP67` sealed `Omron D2VW-5L3-1HS`** (`Digi-Key SW1058-ND`, **`2,129` in stock**, `$4.96` vs `$4.06` @ 10, identical `18.7 mm` operating position) without listing it in `fab/bom.csv`. In addition, `J4` exposes un-resisted switched battery power (`VSW`) across `2.54 mm` pins with no conformal coating specified. (For US automated builds, also note Harwin `M20-8890345` has shorter tails than XKB `C5242196`, requiring pad-centered placement.)
- **Fix:** Promote **`D2VW-5L3-1HS` (`SW1058-ND`, IP67)** to primary (or listed alternate) in `fab/bom.csv`, and specify selective conformal coating (masking `J2`, `J4`, `BT1`, and LED lenses) plus contact grease on `J4` for production units.

##### AG-190 — Unverified reverse-cell transient (`-0.6 V` on `U1.BAT` vs `-0.3 V` abs max) and disabled charge NTC (`TEMP = GND`)
- **Severity:** Warning | **Status:** Suspected | **New/Known:** Known (`UR-9`, `UX-11`)
- **Location:** `F1` (`2 A` hold, `3.5–4.0 A` trip), `D26` (`SS54`), and `U1` pins `1` (`TEMP`) and `5` (`BAT`) in [`netlist.md`](../bowstern_smt/kicad/netlist.md).
- **Evidence:** A reversed cell clamps `VBAT` to `-0.55` to `-0.75 V` across `U1.BAT` (`-0.3 V` abs max) for milliseconds (if the cell BMS trips) or up to `2–5 s` until `F1` trips (passing `~0.25 A` afterward). Grounding `U1.TEMP` also permits `1 A` charging below `10 °C` (`NCR18650GA` limit `0.84 A` at `0–10 °C`, `0 A` below `0 °C`).
- **Fix:** Run the sacrificial reverse-cell test on a pilot board before production release. For a club-proof production spin, replace `F1 + D26` with a low-$R_{DS(\text{on})}$ P-FET reverse-polarity switch and add a `10 kΩ` NTC network on `U1.TEMP`.

##### AG-191 — COLREG limits, thermal/bin drift of red/green ratio, and `6.6 h` aged bow runtime
- **Severity:** Warning | **Status:** Proven | **New/Known:** Known (`UR-2`, `UX-17`)
- **Location:** `D7–D12` + `R2, R7` (`6.8 Ω`), `D14–D19` + `R1, R8` (`43 Ω`), [`section.md`](../report/section.md) lines 95–116.
- **Evidence:** Green wavelength (`517–537 nm`, operated below its `10 mA` datasheet floor after `~3 h`) is outside COLREG green (`494–508 nm`); the tube has no sector screens and `BT1` shadows green past `~29°` abaft the beam (`22.5°` required); bow runtime on an `85%` aged cell is `6.6 h ± 15%` (`~5.6 h` low end); and back-to-back LED heating (`2.2 W` bow, `1.8 W` stern) is unsimulated — shrinking red/green balance from `1.43×` (`25 °C`) to `~1.06×` (`60 °C`), while `R2, R7` (`0.75 W` 2010) reach `0.58 W` (`77%` before `>70 °C` derating) under a stacked low-$V_f$ batch + `-0.20 V` outlier LED (`169.9 mA` / `200 mA`). (White LED current sharing in `UX-19` is conservative: `38.7 mA` nominal, `73.8 mA` / `150 mA` stacked worst case, `0.20 W` / `0.75 W`.)
- **Fix:** Position strictly as an uncertified club visibility light; measure enclosed tube thermal rise, aged runtime, `22.5°`-aft green intensity, and per-reel R/G balance on the pilot batch.

#### Suggestions

##### AG-192 — No local board fiducials on `F.Cu` or `B.Cu`
- **Severity:** Suggestion | **Status:** Proven | **New/Known:** **New**
- **Evidence:** `updatedSimple.kicad_pcb` contains `0` fiducial footprints. JLCPCB adds panel-rail fiducials when *"edge rails by JLCPCB"* is selected, but US contract manufacturers require `3` local fiducials per SMT side.
- **Fix:** Place three `Fiducial_1mm_Mask2mm` footprints on `F.Cu` and `B.Cu` on the next board revision.

##### AG-193 — Incomplete schematic `LCSC`/`MPN` fields, missing `MPN` column in JLCPCB BOM, and unregistered `fab/bom.csv` in `board.json`
- **Severity:** Suggestion | **Status:** Proven | **New/Known:** Known (`UR-16`) + **New** (`UX-19` `board.json`)
- **Evidence:** Only `14` of `81` schematic symbols carry `LCSC`/`MPN` properties (Konnect `bom_health` flagged `U1` missing `MPN`); [`fab/jlcpcb/bom.csv`](../bowstern_smt/fab/jlcpcb/bom.csv) omits the `MPN` column asked for in [`JLCPCB_QUOTES.md`](../../../common/fab/JLCPCB_QUOTES.md) line 14; and [`board.json`](../bowstern_smt/board.json) lines 123–135 do not register [`fab/bom.csv`](../bowstern_smt/fab/bom.csv).
- **Fix:** Populate missing schematic `LCSC`/`MPN` fields via `sch_apply.py` or Konnect `sch_batch`, sync board fields via netlist import, add `MPN` to `fab/jlcpcb/bom.csv`, and register `fab/bom.csv` in `board.json`.

##### AG-194 — Unassigned SPICE models and stale `UX-20` text in `3dmodels/SOURCES.md`
- **Severity:** Suggestion | **Status:** Proven | **New/Known:** Partly known + **New** stale line
- **Evidence:** Only `4` of `81` schematic symbols (`D52–D55`) have SPICE models assigned in `updatedSimple.kicad_sch` (the three generated LED SPICE models in `kicad/models/spice/` are unassigned), and [`3dmodels/SOURCES.md`](../bowstern_smt/kicad/3dmodels/SOURCES.md) line 6 still states `"D1-D6 (D14-D19 not fitted since 2026-12-14)"` (inverted by `UX-20`, where `D14–D19` are fitted and `D1–D6` are DNP).
- **Fix:** Assign the generated SPICE models to the active symbols and update `3dmodels/SOURCES.md` (plus remaining `UR-15` doc notes).

##### AG-195 — Inherited `J1`-under-`SW1` DRC errors (`6`) and Konnect heuristic false positives cause automated DFM gate failure
- **Severity:** Suggestion | **Status:** Proven | **New/Known:** Known baseline + **New** Konnect audit check
- **Evidence:** Konnect `validate_for_manufacturing` / `run_design_review` report `NOT READY` due to:
  1. **Direct DRC (`6` errors, `4` warnings — known RowKraft baseline):** `6` `pth_inside_courtyard` errors + `2` `silk_edge_clearance` + `1` `lib_footprint_mismatch` on unpopulated `J1` (USB-B) under `SW1`, plus `1` `net_conflict` parity warning on `SW1` pin 3 (`NC`). Harmless when `J1` is unpopulated; removing `J1` on a dedicated production spin clears DRC to `0` errors.
  2. **Konnect heuristic false positives (overridden by direct evidence):** `decoupling` / `power_rails` flag `VBUS_J1..J3` for lacking caps before `D52–D54` (intentional: `10 µF` bulk cap `C1` sits immediately after the ORing diodes on `VBUS`), and `manufacturing` flags `24` `0.00 mm` XY pairs (`D7`/`D14`, `D28`/`D40`, etc.) because it compares 2D XY centers across opposite board faces (`F.Cu` vs `B.Cu`, separated by `1.6 mm` FR-4 by design in `UX-20`).
- **Fix:** Document or remove unpopulated `J1` (and `J3`) on a dedicated production layout spin to achieve a `0`-error automated DRC gate.

### 4. Summary

- **Critical:** 3 (`AG-183` to `AG-185`)
- **Warnings:** 6 (`AG-186` to `AG-191`)
- **Suggestions:** 4 (`AG-192` to `AG-195`)
- **Verdict:** `NOT READY FOR VOLUME PRODUCTION` *(pilot-ready for 5–10 JLCPCB prototype boards after re-uploading `8bea410` with `"Confirm Parts Placement: Yes"` and adding an incoming `U1` back-side solder check)*
- **Coverage status:** `complete` (81 PCB footprints, 197 pads, 29 board nets; 1 schematic sheet, 82 symbol instances, 26 schematic nets; 16/16 JLCPCB BOM lines and 20/20 US DigiKey BOM lines verified)
- **Coverage diagnostics:** `none`

### Prompt

```
review bowstern_smt design for production
```

---

<a id="2026-12-14-bowstern-white-leds"></a>

## 2026-12-14: bowstern_smt white LEDs (AG-176 to AG-182)

> **Note (added by Claude):** run with `agy` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort) on commit `6e783c5`, at the user's request. It had Python, web reading and web search. It changed no file in the repository. It numbered its findings W-1 to W-7; they became AG-176 to AG-182 when the review was filed, and links to its working folder were shortened. Nothing else in its text was changed. **It worked to 6 hours; the user has since asked for 8 hours on an aged cell. Read the [response](antigravity_review_response.md#2026-12-14-bowstern-white-leds) for those values and for a US-stocked LED it missed.**

Waiting for the white LED optimization script (`optimize_white_leds.py`) to finish.
Waiting for `verify_details.py` to finish.
### 1. Verdict

**Recommended option:** **12 × Lumileds LUXEON 2835 HE (`L128-4070HA35000H1`, 4000 K, 70 CRI, 3 V)** — 6 per face, 3 per bank (half the present 24 LEDs) — with **R9–R12 = 7.5 Ω** (1 %, 2010, 0.75 W).

- **Refs fitted (12 LEDs, uniform 14.2 mm pitch, centered on the lit tube window):**
  - Top (USB) face: **D28, D30, D32** (`WHT_A`, R9) and **D34, D36, D38** (`WHT_B`, R10) — **DNP:** D29, D31, D33, D35, D37, D39.
  - Bottom (battery) face: **D40, D42, D44** (`WHT_C`, R11) and **D46, D48, D50** (`WHT_D`, R12) — **DNP:** D41, D43, D45, D47, D49, D51.
- **Gain against present setting (`bowstern_stern`: 24 × OSRAM 3000 K on 4 × 10 Ω):**
  - **Mean on-axis brightness over first 6 h (one face, bare):** **47.0 cd/face** (**295 lm** total both faces) vs. **42.5 cd/face** (267 lm) in the repository's `power=0.85` model (**+10.6 %**), and vs. **35.4 cd/face** (222 lm) when the present OSRAM LED is evaluated on its actual datasheet relative-flux curve (**+32.8 %**).
  - **Start / 6 h brightness:** **64.9 / 32.8 cd/face** (408 / 206 lm total) vs. present **54.1 / 34.7 cd/face** (model) or **46.6 / 27.9 cd/face** (datasheet curve).
  - **Run time to 3.0 V:** **7.08 h** new / **6.02 h** aged (85 % of 3350 mAh), down from 9.93 h new / 8.43 h aged — trading the unused > 8 h reserve for brightness while meeting the 6 h aged floor.
  - **LED count:** **12 vs. 24** (−50 %).
  - **Board work:** Values and DNP only — `L128-4070HA35000H1` is a 3.5 × 2.8 mm 2835 package with the large thermal pad as **cathode (−)**, drop-in on `LED_PLCC_2835`. Zero copper changes, zero effect on the bow setting.
  - **JLCPCB note:** `L128-4070HA35000H1` is **in stock in the USA** (DigiKey ~118k+ pcs) but **not stocked at JLCPCB** (`jlcpcb.db` = 0 stock); it requires US sourcing/consignment or hand assembly. If strict JLCPCB in-house assembly is mandatory, the best zero-new-BOM-line fallback is **12 × present OSRAM 3000 K (`C5220765`) on 4 × 6.8 Ω** (reusing R2/R7's `C3013311`): 44.0 cd/face model (40.2 cd/face datasheet), 8.08 h new / 6.87 h aged.
- **Weakest number it rests on:** The `L128-4070HA35000H1` forward-voltage curve above 65 mA is **guessed/anchored** at the DS216 table typical **2.71 V @ 65 mA** (slope `0.09 V/ln(mA)`, `1.2 Ω` series) rather than digitized from DS216 Fig. 4, and `7.5 Ω` sits right on the 6.02 h aged boundary:
  - **$V_f$ −0.10 V:** **6.43 h** new / **5.47 h** aged, mean-6h **49.6 cd/face** (start 68.8, 6 h 33.2), `R` = 0.23 W, worst shared LED 85.8 mA.
  - **$V_f$ nominal:** **7.08 h** new / **6.02 h** aged, mean-6h **47.0 cd/face** (start 64.9, 6 h 32.8), `R` = 0.21 W, worst shared LED 81.6 mA.
  - **$V_f$ +0.10 V:** **7.87 h** new / **6.68 h** aged, mean-6h **44.2 cd/face** (start 61.1, 6 h 32.3), `R` = 0.18 W, worst shared LED 77.5 mA.
  - If you want margin against a −0.10 V batch before measuring a sample, use **8.2 Ω** (**7.58 h** new / **6.45 h** aged nominal; **5.87 h** aged at −0.10 V; **44.8 cd/face** mean-6h).

---

### 2. Findings

- **AG-176 — `osram_white_3000` low-current flux overstated by `power=0.85`**
  - **Severity:** High | **Status:** Proven
  - **Evidence:** [runtime_model.py](../../../designs/updatedSimple/sim/runtime_model.py) defines `osram_white_3000` with `cd20=(3.68, 4.36, 5.06), power=0.85`, extrapolated down from 76 lm @ 150 mA (`(20/150)**0.85 = 0.1803`, implying 13.7 lm @ 20 mA = **252 lm/W** for a 3000 K 80 CRI LED). The ams OSRAM `GW JTLPS1.EM` datasheet relative-flux graph gives ~0.37 @ 50 mA, ~0.71 @ 100 mA, 1.00 @ 150 mA, ~1.27 @ 200 mA, ~1.50 @ 250 mA (~0.155 @ 20 mA). The `0.85` exponent inflates the 24-LED (20.8 mA/LED) baseline from **35.4 cd/face** (datasheet curve) to **42.5 cd/face** (+20 %), artificially favoring 24 LEDs over 12 LEDs.
  - **Fix:** Replace `cd20`/`power=0.85` on `osram_white_3000` with a `rel_flux` lookup table from the `GW JTLPS1.EM` datasheet graph (as already done for `osram_green_2835` on line 131).

- **AG-177 — `osram_white_3000` `max_mA` set to test current (150 mA) instead of DC rating (250 mA)**
  - **Severity:** Medium | **Status:** Proven
  - **Evidence:** [runtime_model.py](../../../designs/updatedSimple/sim/runtime_model.py) sets `max_mA=150`. The ams OSRAM `GW JTLPS1.EM` datasheet specifies 150 mA as the nominal test current and **250 mA** as the maximum DC forward current ($T_j = 25^\circ\text{C}$).
  - **Fix:** Update `max_mA` to `250` (with a thermal derating note if driven above 150 mA).

- **AG-178 — `RowKraft/sim/runtime_model.py` `i_led()` silently clamps LED current at 200 mA**
  - **Severity:** Medium | **Status:** Proven
  - **Evidence:** [runtime_model.py](../../../designs/RowKraft/sim/runtime_model.py) initializes bisection with `lo, hi = 0.0, 0.2`. Any simulation where a single LED draws > 200 mA (e.g., low LED counts or fault/sharing studies on 240–250 mA LEDs) is silently capped at 200 mA.
  - **Fix:** Raise `hi` to `1.0` (or pass `hi` as a parameter) in `i_led()`.

- **AG-179 — Present `GW JTLPS1.EM` bins are EOL / non-stock in the USA**
  - **Severity:** Medium | **Status:** Proven
  - **Evidence:** DigiKey/Mouser checks show the 4000 K (`GW JTLPS1.EM-KLLL-XX55-1-150-R33`) and 5000 K (`GW JTLPS1.EM-KMLN-XX53-1-150-R33`, `KLLL-XX53-1-150-R33`) variants are obsolete/non-stock in the USA, and the present 3000 K (`GW JTLPS1.EM-KKLL-XX57-1-150-R33`) is approaching EOL on DigiKey.
  - **Fix:** Migrate to an active, deeply US-stocked 2835 LED (`L128-4070HA35000H1`).

- **AG-180 — Four-bank PCB topology restricts equal-bank LED counts to multiples of 4**
  - **Severity:** Low | **Status:** Proven
  - **Evidence:** [netlist.md](../../../designs/updatedSimple/bowstern_smt/kicad/netlist.md) wires 24 white LEDs into four banks of six (`WHT_A` D28–D33 / R9, `WHT_B` D34–D39 / R10 on Top; `WHT_C` D40–D45 / R11, `WHT_D` D46–D51 / R12 on Bottom). A 6-LED (3 per face) build cannot populate all four banks equally; using only two banks leaves the lower half of the tube unlit, while splitting 2+1 per face requires two different resistor values.
  - **Fix:** Restrict drop-in counts to multiples of 4 (12 or 8 LEDs).

- **AG-181 — COLREG Annex I §7 white chromaticity excludes 6500 K; 2700–5700 K full ANSI bins pass**
  - **Severity:** Low | **Status:** Proven
  - **Evidence:** Checking the full ANSI C78.377 quadrangles against the six COLREG Annex I §7 white corners `(0.525, 0.382), (0.525, 0.440), (0.452, 0.440), (0.310, 0.348), (0.310, 0.283), (0.443, 0.382)`:
    - `2700 K`: inside, min margin `+0.0081` at `(0.4813, 0.4319)`
    - `3000 K`: inside, min margin `+0.0077` at `(0.4299, 0.4165)` (matches repo's 0.0074)
    - `4000 K`: inside, min margin `+0.0015` at `(0.3736, 0.3874)` (upper/green boundary; 3-step/5-step ellipses have much larger margin)
    - `5000 K`: inside, min margin `+0.0010` at `(0.3551, 0.3760)`
    - `5700 K`: inside, min margin `+0.0036` at `(0.3376, 0.3616)`
    - `6500 K`: **outside**, margin **`−0.0072`** at `(0.3028, 0.3304)` (crosses `x = 0.310`)
  - **Fix:** Reject all 6500 K LEDs; 4000 K (`L128-4070HA35000H1`, full distribution `H1`) is completely inside the COLREG white region over its entire ANSI bin.

- **AG-182 — `L128-4070HA35000H1` is not stocked in JLCPCB's local parts database**
  - **Severity:** Low | **Status:** Proven
  - **Evidence:** `jlcpcb.db` (2026-12-08) has 0 rows for `L128-4070HA35000H1` (only 2 unrelated `L128-*` parts exist, stock 2 and 0).
  - **Fix:** Order from DigiKey (US) for JLCPCB Global Sourcing/consignment or hand-soldering, or use the JLCPCB-stocked 12 × OSRAM 3000 K fallback if turnkey JLCPCB assembly is required.

---

### 3. Light Against LED Count (≥ 6.0 h on Aged 85 % Cell)

In a resistor-ballasted 18650 circuit, fixing run time to 6.0 h aged fixes the mean cell current (~470 mA), so total light is governed by **lumens per amp (lm/A)** at the operating current, not just lm/W.

**Data provenance (beside the series it feeds):**
- **OSRAM 3000 K (model):** `runtime_model.py` (`curve` fitted to datasheet graph, 3.05 V typ @ 150 mA; flux = 76 lm midpoint of 64–88 lm table bin; `power=0.85` guessed/extrapolated; `max_mA=150`).
- **OSRAM 3000 K (datasheet `rel_flux`):** same `curve` and 76 lm midpoint; `rel_flux` read from `GW JTLPS1.EM` datasheet graph (0.37 @ 50 mA, 0.71 @ 100 mA, 1.00 @ 150 mA, 1.27 @ 200 mA, 1.50 @ 250 mA; 20 mA = 0.155 interpolated); `max_mA=250` (table max).
- **Lumileds LUXEON 2835 HE 4000 K (`L128-4070HA35000H1`):** flux = 39.8 lm table typical (37.0 lm min) @ 65 mA; `rel_flux` from DS216 table (1.00 @ 65 mA, 1.51 @ 100 mA, 2.215 @ 150 mA, 2.885 @ 200 mA, 3.46 @ 240 mA; < 65 mA interpolated); `curve` anchored at 2.71 V table typical @ 65 mA with guessed slope (`0.09 V/ln(mA)`, `1.2 Ω` series — see ±0.10 V sensitivity in Section 1); `max_mA=240` (DS216 continuous DC).

| LED Count (per face) | Banks | Present OSRAM 3000 K (model `p=0.85`): R / Aged h / Mean 6 h cd (lm) | Present OSRAM 3000 K (datasheet `rel_flux`): R / Aged h / Mean 6 h cd (lm) | Best Alt: Lumileds 2835 HE 4000 K: R / Aged h / Mean 6 h cd (lm) |
| --- | --- | --- | --- | --- |
| **24** (12/face) | 4 | 6.8 Ω / 6.27 h / 51.1 cd (321 lm) | 6.8 Ω / 6.27 h / 43.7 cd (275 lm) | 9.1 Ω / 6.48 h / 44.9 cd (282 lm) |
| **20** (10/face) | 4 | 6.8 Ω / 6.42 h / 49.2 cd (309 lm) | 6.8 Ω / 6.42 h / 42.8 cd (269 lm) | 8.2 Ω / 6.07 h / 46.9 cd (295 lm) |
| **16** (8/face) | 4 | 6.2 Ω / 6.17 h / 48.7 cd (306 lm) | 6.2 Ω / 6.17 h / 43.5 cd (273 lm) | 8.2 Ω / 6.23 h / 46.0 cd (289 lm) |
| **12** (6/face) | 4 | 6.2 Ω / 6.42 h / 45.7 cd (287 lm) | 6.2 Ω / 6.42 h / 41.9 cd (264 lm) | **7.5 Ω / 6.02 h / 47.0 cd (295 lm)** |
| **8** (4/face) | 4 | 5.1 Ω / 6.00 h / 44.7 cd (281 lm) | 5.1 Ω / 6.00 h / 42.9 cd (269 lm) | 7.5 Ω / 6.38 h / 44.8 cd (282 lm) |
| **6** (3/face)* | 2* | 3.0 Ω / 7.05 h / 39.4 cd (247 lm) | 2.4 Ω / 6.10 h / 41.8 cd (263 lm) | 3.3 Ω / 6.10 h / 45.7 cd (287 lm) |

*\*6 LEDs (3/face) cannot split equally across the board's 4 banks (AG-180); modeled as 2 banks of 3 (1 per face) for the curve only.*

**Why 12 LEDs on this curve:** Because Lumileds LUXEON 2835 HE has almost no efficiency droop between 25 mA and 100 mA (612 lm/A @ 65 mA, 601 lm/A @ 100 mA) and discrete E24 resistor steps land cleanly at 7.5 Ω for 12 LEDs (6.02 h aged), **12 LEDs is the actual peak of the curve (47.0 cd/face, 295 lm)** — beating 24, 20, 16, 8, and 6 LEDs while cutting LED count in half, keeping uniform 14.2 mm spacing along all four banks, and keeping worst-case −0.10 V shared current at just 81.6 mA (34 % of 240 mA). Going further down to 8 LEDs (7.5 Ω) drops mean-6h light by 4.7 % (to 44.8 cd/face) and increases spacing to 21.3 mm with minimal cost savings (~$0.34/board).

---

### 4. Options Table

All currents are well inside **SW1** (V-154-1C25: 15 A max, ≥ 160 mA min), **F1** (2 A hold PTC), and **J4** (3 A header). All resistors are 2010 1 % 0.75 W.

| Option / LED | Qty | R (Ω) | Start cell mA | Hours new / aged | cd/face: start / mean 6 h / 6 h (mean 6 h lm) | mA/LED (worst −0.10 V / max) | R watts (low-Vf) | Board work | LED cost / board (100-pc) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Baseline (model `p=0.85`):** OSRAM 3000 K | 24 | 10.0 | 499 | 9.93 / 8.43 | 54.1 / 42.5 / 34.7 (267 lm) | 20.8 (40.5 / 150) | 0.16 W (0.25) | None (present) | $0.65 (JLCPCB) |
| **Baseline (datasheet `rel_flux`):** OSRAM 3000 K | 24 | 10.0 | 499 | 9.93 / 8.43 | 46.6 / 35.4 / 27.9 (222 lm) | 20.8 (40.5 / 250) | 0.16 W (0.25) | None (present) | $0.65 (JLCPCB) |
| **Recommended:** Lumileds 2835 HE 4000 K (`L128-4070HA35000H1`) | **12** | **7.5** | 664 | **7.08 / 6.02** | **64.9 / 47.0 / 32.8 (295 lm)** | 55.3 (81.6 / 240) | 0.21 W (0.26) | Values + 12 DNP (drop-in 2835) | **$1.01** (DigiKey) |
| Conservative Vf margin: Lumileds 2835 HE 4000 K | 12 | 8.2 | 620 | 7.58 / 6.45 | 60.8 / 44.8 / 33.1 (282 lm) | 51.7 (77.0 / 240) | 0.20 W (0.25) | Values + 12 DNP (drop-in 2835) | $1.01 (DigiKey) |
| Fewer LEDs: Lumileds 2835 HE 4000 K | 8 | 7.5 | 636 | 7.50 / 6.38 | 61.4 / 44.8 / 32.5 (282 lm) | 79.5 (104.1 / 240) | 0.19 W (0.24) | Values + 16 DNP (drop-in 2835) | $0.67 (DigiKey) |
| **Brightest new-cell-only 6 h:** Lumileds 2835 HE 4000 K | 12 | 6.2 | 764 | **6.12 / 5.20** | **74.4 / 51.1 / 29.4 (321 lm)** | 63.7 (92.1 / 240) | 0.23 W (0.29) | Values + 12 DNP (drop-in 2835) | $1.01 (DigiKey) |
| JLCPCB turnkey fallback (BOM R reuse): OSRAM 3000 K (ds) | 12 | 6.8 | 635 | 8.08 / 6.87 | 56.6 / 40.2 / 29.0 (252 lm) | 52.9 (80.9 / 250) | 0.17 W (0.26) | Values + 12 DNP (reuses R2/R7) | $0.32 (JLCPCB) |
| JLCPCB turnkey max: OSRAM 3000 K (ds) | 12 | 6.2 | 679 | 7.55 / 6.42 | 60.2 / 41.9 / 28.5 (264 lm) | 56.6 (85.8 / 250) | 0.18 W (0.28) | Values + 12 DNP | $0.32 (JLCPCB) |
| Cree US drop-in: `JB2835BWT-G-H40GA0000` | 12 | 8.2 | 625 | 7.50 / 6.37 | 57.9 / 42.7 / 31.5 (268 lm) | 52.1 (77.5 / 200) | 0.20 W (0.25) | Values + 12 DNP (drop-in 2835) | $1.15 (DigiKey) |
| Non-2835 (3030) alt: Samsung LM301H EVO (`SPMWHD32AMH0XAR0PR`) | 12 | 7.5 | 647 | 7.38 / 6.27 | 58.8 / 42.4 / 30.1 (266 lm) | 54.0 (80.0 / 200) | 0.20 W (0.25) | **New 3030 footprint + reroute** | ~$3.60 (DigiKey, EOL) |

---

### 5. LED Survey

| Part Number | Flux & Vf @ Test Current (provenance) | lm/W | lm/A | CCT / CRI | Package | Verdict / Why Rejected |
| --- | --- | --- | --- | --- | --- | --- |
| **Lumileds `L128-4070HA35000H1`** (LUXEON 2835 HE) | 39.8 lm typ (37.0 min), 2.71 V typ @ 65 mA (DS216 table) | **226** | **612** | 4000 K / 70 | 2835 (large pad = K) | **Selected.** Highest lm/A and lm/W of all active US-stocked LEDs; minimal droop up to 240 mA; drop-in 2835; COLREG-legal. |
| ams OSRAM `GW JTLPS1.EM-KKLL-XX57-1` (present, `C5220765`) | 76 lm mid (64–88), 3.05 V typ @ 150 mA (datasheet table) | 166 | 507 | 3000 K / 80 | 2835 (large pad = K) | Lower efficacy (−15 % mean-6h light vs. Lumileds at 12 LEDs); approaching EOL in US. Keep only if JLCPCB turnkey stock is mandatory. |
| ams OSRAM `GW JTLPS1.EM-KMLN-XX53-1-150-R33` (`C17252764`) | 84 lm mid (72–96), 3.05 V typ @ 150 mA (datasheet table) | 184 | 560 | 5000 K / 80 | 2835 (large pad = K) | **Rejected (US rule):** Obsolete / non-stock at DigiKey and Mouser (though 32,419 in JLCPCB stock; gives 46.4 cd/face at 12 LEDs, still below Lumileds' 47.0). |
| ams OSRAM `GW JTLPS1.EM-KLLL-XX55-1` (`C5220767`) | 78 lm mid (68–88), 3.05 V typ @ 150 mA (datasheet table) | 170 | 520 | 4000 K / 80 | 2835 (large pad = K) | **Rejected (US rule):** Obsolete / non-stock at DigiKey. |
| ams OSRAM `GW QTLTS1.EM-H6H8-XX35-1` (OSCONIQ E 2835) | 38.3 lm mid (36–40.5), 2.70 V typ @ 65 mA (datasheet table) | 218 | 588 | 4000 K / 80 | 2835 | **Rejected:** Non-stocked / factory lead time at DigiKey & Mouser, not in `jlcpcb.db`, lower lm/A than `L128-4070HA35000H1`. |
| Cree `JB2835BWT-G-H40GA0000-N0000001` | 32.0 lm typ, 2.67 V typ @ 55 mA (DigiKey/datasheet) | 218 | 582 | 4000 K / 70 | 2835 | **Rejected:** 9 % dimmer than `L128-4070HA35000H1` (42.7 vs. 47.0 cd/face at 12 LEDs) and higher unit price ($0.096 vs. $0.084 @ 100); not in `jlcpcb.db`. |
| Cree `JE2835BWT-P-H40GA0000-N0000001` | 77 lm typ, 3.04 V typ @ 150 mA (DigiKey/datasheet) | 169 | 513 | 4000 K / 70 | 2835 | **Rejected:** Marked Obsolete on DigiKey; lower efficacy (169 lm/W, 513 lm/A). |
| Samsung `SPMWHD32AMH0XAR0PR` (LM301H EVO) | 37 lm typ (34–38), 2.75 V typ @ 65 mA (DigiKey/datasheet) | 207 | 569 | 5000 K / 80 | **3030** (new footprint) | **Rejected:** Obsolete/EOL (Samsung exited LEDs), needs a new 3030 footprint, ~3.5× more expensive, and dimmer (42.4 vs. 47.0 cd/face). |
| Any 6500 K 2835 (`XX51`, etc.) | — | — | — | 6500 K | 2835 | **Rejected (COLREG):** Full ANSI 6500 K bin crosses `x = 0.310` (−0.0072 outside COLREG white, AG-181). |

---

### 6. US Availability (and JLCPCB Status)

| Part | US Distributor & URL | US Stock & Price (seen 2026-12-14) | JLCPCB Status (`jlcpcb.db`, 2026-12-08) |
| --- | --- | --- | --- |
| **Lumileds `L128-4070HA35000H1`** (Recommended LED) | DigiKey: `https://www.digikey.com/en/products/detail/lumileds/L128-4070HA35000H1/10255850` | **In Stock:** ~118,000–119,232 pcs; **$0.18** (1), **$0.121** (10), **$0.0841** (100), **$0.0612** (1,000) | **Not stocked** (0 rows in `jlcpcb.db`) |
| **Vishay `CRCW20107R50FKEF`** (7.5 Ω, 1 %, 2010, 0.75 W) | Mouser & DigiKey (exact URLs not directly returned by search summary; searched by MPN) | **In Stock:** Mouser ~1,800+ pcs @ **$0.36** (1); DigiKey In Stock | **In Stock (FOJAN eq.):** `C3000555` (`FRC2010F7R50TS`), **55,969 pcs @ $0.020** |
| **Vishay `CRCW20108R20FKEF`** (8.2 Ω, 1 %, 2010, 0.75 W — conservative option) | Mouser & DigiKey (searched by MPN) | **In Stock:** Mouser ~2,000+ pcs @ **$0.36** (1); DigiKey In Stock | **In Stock (GiantOhm eq.):** `C49656817` (`GR2010F8R2T4G00`), **7,318 pcs @ $0.027** |
| **Yageo `RC2010FK-076R8L`** (6.8 Ω, 1 %, 2010, 0.75 W — BOM-reuse fallback) | DigiKey: `https://www.digikey.com/en/products/detail/yageo/RC2010FK-076R8L/7311145` | **In Stock:** DigiKey ~3,500 pcs @ **$0.39** (1); Mouser ~2,576 pcs | **In Stock (already on BOM as R2, R7):** `C3013311` (`FRC2010F6R80TS`), **16,004 pcs @ $0.021** |
| **ams OSRAM `GW JTLPS1.EM-KKLL-XX57-1-150-R33`** (Present LED) | DigiKey: `https://www.digikey.com/en/products/detail/ams-osram-usa-inc/GW-JTLPS1-EM-KKLL-XX57-1-150-R33/16833939` | **In Stock (approaching EOL):** several thousand pcs, ~$0.015 (base) | **In Stock:** `C5220765`, **29,397 pcs @ $0.027** |

---

### 7. What Could Not Be Verified

1. **Exact digitized $I_F$–$V_f$ graph (DS216 Fig. 4) for `L128-4070HA35000H1`:** Only the 65 mA typical (2.71 V) and 3 V binning range were retrieved via search; the full curve was modeled with an InGaN slope (`0.09 V/ln(mA)`, `1.2 Ω` series) and bracketed with a ±0.10 V sensitivity check. Measure $V_f$ on sample LEDs at 20, 55, and 100 mA before locking 7.5 Ω vs. 8.2 Ω.
2. **Exact mechanical pad dimensions of `L128-4070HA35000H1` vs. KiCad `LED_PLCC_2835`:** Confirmed 3.5 × 2.8 mm 2835 body and large thermal pad = cathode (−), but did not open the DS216 PDF drawing to check exact anode/cathode pad widths to the tenth of a millimeter against `LED_PLCC_2835`.
3. **Thermal derating and tube heating in stern mode:** All light figures are at $T_j = 25^\circ\text{C}$ (per `runtime_model.py`). At 664 mA full-cell (~2.6 W total into the tube vs. ~2.0 W presently and ~2.2 W in bow mode), LED junction warming will reduce real flux slightly (~5–10 % at 60–70 °C for InGaN white) and slightly lower $V_f$ (increasing current a few percent); not thermally simulated.
4. **Live distributor page URLs for `CRCW20107R50FKEF` and `CRCW20108R20FKEF`:** Web search returned redirect links and stock/price summaries rather than canonical DigiKey/Mouser product URLs; verify live cut-tape stock and exact URLs before ordering.

---

### 8. Scripts Used

- Main optimization, COLREG check, current-sharing solver, and `jlcpcb.db` query: `<working folder>/optimize_white_leds.py`
- Baseline datasheet-curve comparison and ±0.10 V sensitivity verification: `<working folder>/verify_details.py`
- No files in the repository were modified.

### Prompt

# Task: optimize the white (stern) LEDs of one board

Repository: a git worktree of `rowing_lights`, your working folder. Board: `designs/updatedSimple/bowstern_smt`, the **stern setting only** (24 white LEDs, 12 on each face, all white, plain resistors, straight from one protected 18650 cell). It is a rowing-shell navigation light. The bow setting (red and green) was settled today and is out of scope: a change must not affect it. Only one set is ever lit.

## What the user wants

1. **As bright as possible.**
2. **Fewer white LEDs** than the present 24.
3. **Never less than 6 hours** of run time to the 3.0 V cell end. The old 8-hour target for white no longer applies. Work to 6 hours on an aged cell (85 % of 3350 mAh), as was done for the bow setting; show also what a new cell gives, and the brightest option that makes 6 hours only on a new cell.
4. **Review the choice of white LED.** Compare real alternatives, not only the present part (ams OSRAM GW JTLPS1.EM-KKLL-XX57-1, C5220765). More lumens per watt is what buys light here, since the run time fixes the energy.
5. **Only parts available in the USA**: in stock at a US distributor (Digi-Key, Mouser, Arrow, Newark or a US-warehouse seller) under the same full part number. This applies to the LED and to any resistor value you change. Quote the page URL, stock and price you actually saw. "Not checked", "page would not load" and "not found" are acceptable; a guess is not. LCSC/JLCPCB ships from China and does not count. The boards are assembled by JLCPCB, so say also whether JLCPCB stocks the part (LCSC number, stock, price); a part sold in the USA but not at JLCPCB is allowed, but say so plainly.

Goals 1 and 2 pull against each other: for the same energy, fewer LEDs run harder and give less light per watt, and there is less resistor loss to trade. Show that trade-off as a curve of light against LED count (at least 24, 20, 16, 12, 8 and 6, same number on each face) at the resistor value that just makes 6 hours on the aged cell, for the present LED and for the best alternative. Then recommend one point on it and say why there.

## Definitions, so results can be compared

- Brightness: on-axis candela of one face, bare LEDs, as `runtime_model.py` gives it. Report at the start, at 6 h, and the mean over the first 6 h. Rank by the mean over the first 6 h. Give also the total lumens.
- The present setting is `bowstern_stern` in `designs/updatedSimple/sim/runtime_model.py`: 4 banks of six on 10 ohm, 499 mA from a full cell, 9.9 h (8.4 h aged), 54.1 cd per face at the start, 29.0 cd at 8 h. Reproduce it first.

## Read first

- `designs/updatedSimple/README.md`, section "Bow or stern by a jumper"
- `designs/updatedSimple/bowstern_smt/kicad/netlist.md` (read this, not the .kicad_sch), `bowstern_smt/fab/jlcpcb/bom.csv` and `cpl.csv`
- `designs/updatedSimple/sim/runtime_model.py` and `results_runtime.json`; it imports `designs/RowKraft/sim/runtime_model.py`
- `designs/d18650/review/led_requirements_2026-12-13.md` for the COLREG limits: white colour region, 2 nm needs 4.3 cd astern over 135 degrees, which needs both faces.

## Check for yourself

- The model's white LED entry (`osram_white_3000`: voltage curve, cd at 20 mA, exponent 0.85, maximum current) against the maker's datasheet graphs. For every LED you compare, say for each number whether it is read from a graph, a table typical, a minimum, or guessed, **beside the result it feeds, not at the end**. If a voltage curve is guessed, show how far the hours and candela move with it 0.1 V lower and higher.
- Colour: a higher colour temperature gives more lumens per watt, but the chromaticity must lie inside the COLREG Annex I white region, over the whole bin, not just its centre. Give the x, y corners you used and the margin.
- Current sharing: paralleled LEDs on one resistor. Work out the current in one LED 0.10 V below the rest of its bank, against its rating.
- Resistor dissipation from a full cell against 0.75 W (2010), and the switch, fuse (2 A hold) and jumper J4 currents.
- Resistor values: use standard 1 % E24/E96 values that exist in 2010 at 0.75 W or better.
- Which positions to leave empty: the whites are D28-D39 on one face and D40-D51 on the other, four banks (WHT_A to WHT_D, R9-R12). Read from the netlist which LED is on which bank, keep the banks equal, and keep the light even along the tube. Name the refs to fit and not to fit.
- Board work: prefer values and not-fitted parts only, on the present `LED_PLCC_2835` footprint (large pad the cathode). Check pad size and polarity of any other LED from its datasheet. If a much better LED needs a new footprint, list it as a separate option with the gain.
- Compute by importing the repository's own model in a script of yours; do not hand-estimate. Do not extrapolate a brightness figure beyond a datasheet graph without saying so.

## Tools and limits

- Python: `<home>/repos/rowing_lights/.venv/Scripts/python.exe`. Run one plain `python <file>` command at a time; pipelines and compound commands may be refused, and a refused call ends your run. Use your own file-writing tool for scripts, and put every file you make in `<working folder>`.
- JLCPCB's parts list: SQLite, read only, `<home>/AppData/Roaming/konnect/jlcpcb.db`, table `components` (LCSC, MFR_Part, Package, Manufacturer, Library_Type, Description, Datasheet, Price, Stock, Category), dated 2026-12-08.
- Web reading and web search are allowed. Put nothing about the user or the project in a search. Do not log in, order or add to a cart.
- **Change nothing in the repository.** No edits, commits or KiCad changes. Someone else checks this and applies it.

## Answer

Markdown, as your final message, headings starting at `###`:

1. **Verdict**: the one option you recommend (LED, count, resistor, refs fitted), with its gain in light and hours against the present setting, and the weakest number it rests on.
2. **Findings** numbered W-1, W-2 ...: title, severity, proven or suspected, evidence (file and line, or URL), and the fix.
3. **Light against LED count**, the curve described above, as a table.
4. **Options table**: LED, count, resistor, start cell mA, hours new / aged, cd per face at start / mean over 6 h / 6 h, mA per LED and worst LED against its rating, resistor watts, board work, LED cost per board.
5. **LED survey**: the alternatives, with datasheet flux and voltage at a stated current, lumens per watt, CCT, package, and why rejected.
6. **US availability** of each recommended part.
7. **What you could not verify.**
8. The path of the script you used.

---

<a id="2026-12-14-bowstern-red-green-balance"></a>

## 2026-12-14: bowstern_smt red/green LED balance (AG-169 to AG-175)

> **Note (added by Claude):** run with `agy` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort) on commit `253f42f`, at the user's request. It had Python, web reading and web search, but could not open the LED datasheets' graphs. It changed no file in the repository. It numbered its findings L-1 to L-7; they became AG-169 to AG-175 when the review was filed, and links to its working folder were shortened. Nothing else in its text was changed. **Its resistor values rest on a guessed green voltage curve and do not hold: read the [response](antigravity_review_response.md#2026-12-14-bowstern-red-green-balance) before using them.**

Running the optimization and sensitivity script across all candidate LED parts, counts, and E24 resistor values; waiting for the background simulation to finish.
Waiting for the optimization script to finish; the present-design audit and green Vf sensitivity (2.8 V / 3.2 V / 3.6 V) are complete and the search across candidate parts and E24 resistors is underway.
Running the full E24 search across all 11 candidate LED configurations; waiting for the background simulation to finish.
Eight of eleven configurations have finished; waiting a few seconds for the last three (SYNIOS 6R+6C and OSLON Verde) to complete.
Running detailed verification of the shortlisted options and checking 2010 resistor stock in `jlcpcb.db`.
### 1. Verdict

**The present `bowstern_smt` bow design is not acceptable against the requirements.** Red is dimmer than green at every moment of the discharge (0.66× at start, 0.55× at 3.0 V cut-off, and as low as 0.32× if the unmeasured green Vf sits at its 2.8 V minimum); runtime misses 8 h on an aged cell (7.3 h nominal, 6.2 h at 2.8 V green); a single red LED 0.10 V low on a low-Vf batch with a 0.15 Ω source exceeds its 150 mA rating (154.6 mA); and neither the TUOZHAN red (`C2827313`) nor the TOGIALED green (`C440448`) is stocked at any US distributor.

**Recommended option: Option 3 — 6× ams OSRAM DURIS E 2835 Red (`GR JTLPS1.23-G7H4-45-1-150-R33`, `C17189008`) on 2 × 5.6 Ω + 6× ams OSRAM DURIS E 2835 True Green (`GT JTLPS1.13-KKLN-25-1-150-R33`, `C17637249`) on 2 × 39 Ω** (or **47 Ω**, Option 4, for slightly more R/G margin using a 1% FOJAN 2010 resistor in 72k stock). It is a **zero-copper drop-in** on the existing 2835 footprints (D20–D25 and D14–D19 DNP; stern white setting untouched), meets **8 h on both new (9.9 h) and aged (8.4 h) cells**, delivers **+84% brighter red at 8 h** (10.5 cd vs 5.7 cd) with a well-balanced **1.12–1.48×** red/green ratio across the entire discharge, keeps worst-case single-LED sharing far below the 200 mA rating (123 mA red / 26 mA green), is **in stock in the USA at Digi-Key and Mouser under the exact same MPNs**, and adds only **+$1.57/board** in LED+resistor parts cost ($2.71 vs $1.14; reopening UX-14's cost objection because only 6 reds + 6 greens are fitted instead of 12 OSRAM reds). If a COLREG-compliant green wavelength is worth a green-face footprint change, **Option 9** replaces the 6 greens with **6× ams OSRAM SYNIOS P2222 Cyan (`KC DDLN31.13-6H7J-37-8E8G-200-R18`, `C45579806`, 495 nm typ)** on 2 × 18 Ω (+$2.61/board, US-stocked at Mouser/Digi-Key).

---

### 2. Findings

#### AG-169: Red is dimmer than green across the entire discharge
- **Severity:** Critical
- **Status:** Proven
- **Evidence:** [runtime_model.py](../../../designs/updatedSimple/sim/runtime_model.py), [results_runtime.json](../../../designs/updatedSimple/sim/results_runtime.json), and simulation script `optimize_bowstern_leds.py`.
  - Nominal (`togi_green_2835` anchored at 3.2 V @ 60 mA): Red = 15.2 cd vs Green = 23.0 cd at start (**R/G = 0.66**), falling to 8.2 / 13.7 cd at 6 h (**0.60**), 5.7 / 10.0 cd at 8 h (**0.57**), and **0.55** at the 3.0 V cut-off.
  - Green Vf sensitivity (datasheet gives only 2.8–3.6 V @ 60 mA, no typical, no graph):
    - **2.8 V @ 60 mA:** start 638 mA (R 58.5 mA, G 23.9 mA), **7.3 h new / 6.2 h aged**, **R/G = 0.32–0.52** (start 14.9/28.5 cd, 6 h 7.0/18.1 cd, empty before 8 h).
    - **3.2 V @ 60 mA (nominal):** start 580 mA (R 59.5 mA, G 18.6 mA), **8.6 h new / 7.3 h aged**, **R/G = 0.55–0.66**.
    - **3.6 V @ 60 mA:** start 522 mA (R 60.4 mA, G 13.3 mA), **10.2 h new / 8.7 h aged**, **R/G = 0.89–1.73** (still starts dimmer: 15.4/17.3 cd at 0 h).
  - Full part-spread worst case (dimmest red bin + high red Vf `+0.38 V` vs brightest green bin + low green Vf `-0.40 V`): **R/G = 0.06** (and **4.05** at the opposite extreme).
- **Fix:** Replace both colours with the ams OSRAM DURIS E 2835 pair (Option 3: 6R on 5.6 Ω, 6G on 39 Ω; or Option 4: 47 Ω) so red stays 1.12–1.48× (or 1.28–1.71×) brighter than green from 0 h to 3.0 V.

#### AG-170: Neither present LED is available in the USA
- **Severity:** High
- **Status:** Proven
- **Evidence:** [bom.csv](../../../designs/updatedSimple/bowstern_smt/fab/jlcpcb/bom.csv) specifies `TJ-S2835UG2W8TLC2G-A5` (`C440448`, TOGIALED) and `S2-2835SRTA-150mA` (`C2827313`, TUOZHAN). Web searches across Digi-Key, Mouser, Arrow, and Newark show neither MPN is stocked by any US distributor (China-only LCSC/JLCPCB parts).
- **Fix:** Switch to ams OSRAM `GR JTLPS1.23-G7H4-45-1-150-R33` (`C17189008`) and `GT JTLPS1.13-KKLN-25-1-150-R33` (`C17637249`), both stocked at JLCPCB and at Digi-Key & Mouser under the exact same MPNs.

#### AG-171: Aged-cell runtime misses 8 h and depends heavily on unmeasured green Vf
- **Severity:** High
- **Status:** Proven
- **Evidence:** [results_runtime.json](../../../designs/updatedSimple/sim/results_runtime.json) reports **7.3 h** on an 85% aged cell (8.6 h new). If the unmeasured green Vf is 2.8 V @ 60 mA, runtime drops to **7.3 h new / 6.2 h aged** (barely clearing the 6 h hard floor).
- **Fix:** Option 3 (`GR JTLPS1.23` + `GT JTLPS1.13`, 5.6 Ω / 39 Ω) lowers full-cell draw from 580 mA to **495 mA** and uses specified Vf bins (`2.0–2.3 V` red, `2.7–3.1 V` green), giving **9.9 h new / 8.4 h aged**.

#### AG-172: Red current sharing exceeds the 150 mA rating under stacked worst-case conditions
- **Severity:** High
- **Status:** Proven
- **Evidence:** [REVIEWS.md](../../../designs/updatedSimple/review/REVIEWS.md) (UR-8) and `verify_options_detail.py`. On the present 6× TUOZHAN red (`2 × 6.8 Ω`, 3 LEDs/bank), nominal single-LED sharing for one LED 0.10 V below its bankmates is 127.2 mA (margin 0.14 V). With a low-Vf batch (`-0.22 V`, datasheet min 1.8 V) and low source resistance (`R_src = 0.15 Ω` instead of 0.38 Ω), the bank average rises to 74.8 mA and one LED 0.10 V low hits **154.6 mA** (> 150 mA max; sharing margin shrinks to **0.094 V**). Simply changing green resistors to 27 Ω (Option 1) worsens this slightly to **156.2 mA** because lower cell draw raises VBAT.
- **Fix:** Switching to 6× OSRAM `GR JTLPS1.23` (200 mA max, higher dynamic resistance `Rs ≈ 1.36 Ω` vs TUOZHAN's `0.24 Ω`) drops worst-case stacked +0.10 V sharing to **123.3 mA / 200 mA** (62% of rating); fitting 12× OSRAM reds (Option 5) drops it further to **83.4 mA / 200 mA** (42%).

#### AG-173: Stacked full-bin + Vf spread prevents any fixed resistor pair from guaranteeing both balanced nominal R/G and worst-case R/G ≥ 1.0
- **Severity:** Medium
- **Status:** Proven
- **Evidence:** `verify_options_detail.py`. Even with ams OSRAM's tight DURIS E 2835 bins (`G7H4`: 21–34.5 lm = 1.64×, `2.0–2.3 V`; `KKLN`: 64–96 lm = 1.50×, `2.7–3.1 V`), the flux-bin spread alone is `1.64 × 1.50 = 2.46×` and adding Vf spread gives a **~7.3×** total R/G swing between extremes (compared to **67×**, 0.06–4.05, on the present TUOZHAN+TOGIALED pair).
  - For balanced nominal R/G (**1.12–1.48×**, Option 3), worst-case stacked bin+Vf R/G drops to **0.39** (bin-only **0.69**), while the opposite extreme reaches **2.85**.
  - Forcing worst-case stacked R/G ≥ 1.00 (Option 8: `3.9 Ω / 100 Ω`) pushes nominal R/G to **2.89–4.22×** and the bright-red/dim-green extreme to **7.81×**, violating the "red a little brighter, not several times" goal.
- **Fix:** Accept Option 3 (`5.6 Ω / 39 Ω`) or Option 4 (`5.6 Ω / 47 Ω`) for balanced nominal performance, and for production builds either (a) verify one sample from each assembled reel and trim R1/R8 once per batch (all boards in a run share the same reel bin), or (b) order single-bin reels from a US distributor.

#### AG-174: Green dominant wavelength (525 nm) is outside the COLREG green region (494–508 nm)
- **Severity:** Medium
- **Status:** Proven (known)
- **Evidence:** [led_requirements_2026-12-13.md](../../../designs/d18650/review/led_requirements_2026-12-13.md) (R6: COLREG green ~494–508 nm, red ≥ 616 nm). Both the present TOGIALED green (515–530 nm, 525 nm typ) and the drop-in OSRAM `GT JTLPS1.13` (517–537 nm, 525 nm typ) sit outside COLREG green. No 2835/3528 wide-angle (120°) COLREG-green LED was found in stock at JLCPCB.
- **Fix:** If COLREG green is desired on a future PCB revision, use **Option 9**: 6× ams OSRAM SYNIOS P2222 Cyan (`KC DDLN31.13-6H7J-37-8E8G-200-R18`, `C45579806`, 495 nm typ, 490–500 nm, $0.403 at JLCPCB, stocked at Mouser/Digi-Key) on 2 × 18 Ω. Requires a 2.25 × 2.25 mm footprint change on the green face only.

#### AG-175: Minor model discrepancies in `runtime_model.py`
- **Severity:** Low
- **Status:** Proven
- **Evidence:**
  1. [designs/updatedSimple/sim/runtime_model.py](../../../designs/updatedSimple/sim/runtime_model.py) sets `osram_red` `cd20=(0.89, 1.18, 1.46)` using the bin midpoint (27.75 lm), whereas ams OSRAM's datasheet lists typical flux as **24.1 lm** (`1.023 cd` @ 20 mA, 13% lower). Both values are shown in the options table below.
  2. [designs/RowKraft/sim/runtime_model.py](../../../designs/RowKraft/sim/runtime_model.py) hard-codes `lo,hi=0.0,0.2` in `i_led()`, silently clamping any LED current solution above 200 mA.
  3. [designs/updatedSimple/sim/runtime_model.py](../../../designs/updatedSimple/sim/runtime_model.py) still labels `bowstern_bow` as "J4 on pins 1-2 (bow)" and `bowstern_stern` as "J4 on pins 2-3 (stern)", whereas [netlist.md](../../../designs/updatedSimple/bowstern_smt/kicad/netlist.md) and [board.json](../../../designs/updatedSimple/bowstern_smt/board.json) swapped J4 so pins 2-3 are bow and pins 1-2 are stern.
- **Fix:** Raise `hi` in `rk.i_led()` (e.g. to `0.5`), note typical vs midpoint flux for `osram_red`, and update the J4 pin labels in `VARIANTS`.

---

### 3. Options table

All options keep **D27 (M7)** in the red feed and leave the **stern (white) setting untouched**. Brightness uses conservative datasheet typicals for OSRAM (`24.1 lm` red, `67.7 lm` green; bin-midpoint figures for Option 3 are also shown as `3b`). Worst LED current is **stacked**: low-Vf batch + `R_src = 0.15 Ω` + one LED `0.10 V` below its bankmates on a full cell (`4.18 V` OCV). Resistor power is **nominal / worst-case** (low-Vf batch, `R_src = 0.15 Ω`) against the 2010 package's **0.75 W** rating. Parts cost is **bow LEDs + 4 resistors per board** at JLCPCB ~50–100 qty prices (feeder-fee delta noted under board work).

| Opt | Parts (Red + Green) | Counts | R_red / R_grn | Start mA | Hours New / Aged | Red cd (0 / 6 / 8 h) | Grn cd (0 / 6 / 8 h) | Nom R/G (min–max) | Worst R/G (bin / full spread) | Worst LED mA (R / G vs max) | Resistor W (R / G wc vs 0.75 W) | Board work | Parts $/bd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **0** | **Present:** TUOZHAN `C2827313` + TOGI `C440448` (not US) | 6R + 12G | 6.8 / 10 Ω | 580 | 8.6 / **7.3** | 15.2 / 8.2 / 5.7 | 23.0 / 13.7 / 10.0 | **0.55–0.66** | 0.35 / **0.06**–4.05 | **154.6**/150 · 35.4/60 | 0.34 / 0.24 | Baseline | $1.14 |
| **1** | Present LEDs, R-only swap (not US) | 6R + 12G | 6.8 / 27 Ω | 465 | 10.7 / 9.1 | 15.7 / 9.5 / 8.1 | 11.2 / 7.6 / 6.7 | 1.05–1.39 | 0.67 / 0.13–6.39 | **156.2**/150 · 17.4/60 | 0.35 / 0.11 | R1, R8 values only (+1 feeder) | $1.14 |
| **2** | Present LEDs, fit D20–D25 + R swap (not US) | 12R + 12G | 6.8 / 27 Ω | 475 | 10.3 / 8.8 | 16.1 / 9.8 / 8.2 | 11.2 / 7.5 / 6.5 | 1.14–1.44 | 0.73 / 0.16–6.82 | 113.7/150 · 17.4/60 | 0.37 / 0.11 | Fit D20–D25; R1, R8 values (+1 feeder) | $1.48 |
| **3★** | **OSRAM `C17189008` + OSRAM `C17637249` (US, Rec.)** | **6R + 6G** | **5.6 / 39 Ω** | **495** | **9.9 / 8.4** | **21.7 / 13.0 / 10.5** | **14.7 / 9.8 / 8.4** | **1.12–1.48** | **0.69 / 0.39–2.85** | **123.3/200 · 25.6/200** | **0.38 / 0.08** | **Drop-in 2835; D14–D19 DNP; BOM/CPL + R values (+1 feeder)** | **$2.71** |
| *3b* | *Same as 3, evaluated at bin midpoints (27.8 / 80 lm)* | *6R + 6G* | *5.6 / 39 Ω* | *495* | *9.9 / 8.4* | *25.1 / 15.0 / 12.2* | *17.4 / 11.6 / 9.9* | *1.09–1.44* | *0.69 / 0.39–2.84* | *123.3/200 · 25.6/200* | *0.38 / 0.08* | *Same as 3* | *$2.71* |
| **4** | OSRAM `C17189008` + OSRAM `C17637249` (US, higher margin) | 6R + 6G | 5.6 / 47 Ω | 485 | 10.1 / 8.6 | 21.8 / 13.1 / 10.8 | 12.7 / 8.6 / 7.4 | 1.28–1.71 | 0.79 / 0.45–3.24 | 123.4/200 · 21.7/200 | 0.38 / 0.07 | Same as 3 (47 Ω 1% FOJAN in 72k stock) | $2.71 |
| **5** | OSRAM `C17189008` + OSRAM `C17637249` (US, 12R evenness) | 12R + 6G | 5.6 / 47 Ω | 509 | 9.5 / 8.1 | 23.0 / 13.7 / 10.9 | 12.7 / 8.4 / 7.0 | 1.42–1.82 | 0.87 / 0.50–3.44 | 83.4/200 · 21.7/200 | 0.42 / 0.07 | Fit D20–D25; D14–D19 DNP; BOM/CPL + R | $3.97 |
| **6** | OSRAM `C17189008` + OSRAM `C17637249` (US, brighter 8h new) | 6R + 6G | 4.7 / 33 Ω | 565 | 8.7 / **7.4** | 24.8 / 13.7 / 9.8 | 16.5 / 10.4 / 8.1 | 1.14–1.50 | 0.70 / 0.39–2.85 | 138.4/200 · 29.5/200 | 0.42 / 0.09 | Same as 3 (meets 8h new, 6h aged) | $2.71 |
| **7** | OSRAM `C17189008` + OSRAM `C17637249` (US, bin-safe) | 6R + 6G | 5.6 / 68 Ω | 470 | 10.5 / 8.9 | 21.9 / 13.4 / 11.3 | 9.5 / 6.5 / 5.8 | 1.67–2.30 | **1.02** / 0.60–4.23 | 123.5/200 · 15.6/200 | 0.38 / 0.05 | Same as 3 (survives flux bins at nom Vf) | $2.71 |
| **8** | OSRAM `C17189008` + OSRAM `C17637249` (US, full-spread safe) | 6R + 6G | 3.9 / 100 Ω | 592 | 8.3 / **7.1** | 28.8 / 15.4 / 10.1 | 6.8 / 4.4 / 3.3 | **2.89–4.22** | 1.78 / **1.03**–7.81 | 156.9/200 · 10.9/200 | 0.48 / 0.03 | Same as 3 (unbalanced: ~3–4× nominal) | $2.71 |
| **9** | **OSRAM `C17189008` + SYNIOS `C45579806` (US, COLREG 495 nm)** | **6R + 6G** | **6.8 / 18 Ω** | **484** | **10.3 / 8.8** | **18.4 / 11.2 / 9.4** | **13.1 / 8.0 / 6.7** | **1.39–1.48** | **0.91 / 0.36–9.22** | **107.8/200 · 50.3/250** | **0.33 / 0.16** | **New 2.25×2.25 mm footprint + reroute green face** | **$3.75** |
| **10** | OSRAM `C17189008` + OSLON `C17387904` (US, COLREG 503 nm) | 12R + 4G | 5.6 / 68 Ω | 499 | 9.7 / 8.2 | 23.1 / 13.8 / 11.1 | 5.7 / 4.0 / 3.5 | 2.66–4.07 | 1.52 / 0.96–11.89 | 83.4/200 · 22.3/350 | 0.42 / 0.06 | New 1212 footprint + reroute green face | $9.02 |

- **8 h / 6 h summary:**
  - Meets **≥ 8 h on BOTH new and aged cells**: Options **1, 2, 3, 4, 5, 7, 9, 10**.
  - Meets **≥ 8 h new, ≥ 6 h aged**: Options **0** (at 3.2 V), **6**, **8**.
- **2010 1% 0.75 W resistors in `jlcpcb.db`:** `6.8 Ω` (`C3013311`, FOJAN, 16,004 stk, $0.021), `5.6 Ω` (`C2897312`, YAGEO, 6,490 stk, $0.092), `4.7 Ω` (`C3000764`, FOJAN, 12,613 stk, $0.021), `18 Ω` (`C3013302`, FOJAN, 15,280 stk, $0.017), `33 Ω` (`C3000763`, FOJAN, 53,997 stk, $0.017), `47 Ω` (`C5126192`, FOJAN, 72,669 stk, $0.016). For `39 Ω` (`C2934025`, 23,741 stk, $0.018) and `27 Ω` (`C2960829`, 8,927 stk, $0.018) and `68 Ω` (`C2907565`, 102,675 stk, $0.016), the highest-stock FOJAN 2010 parts are ±5% (`J`), which is fine for LED ballasts (or use 47 Ω 1% in Option 4).
- **Diode D27 (M7, 1 A SMA):** Worst-case dissipation in Option 3 is **0.42 W** (nominal 0.34 W) at 0.52 A, well inside its 1 A / ~1.4 W SMA rating.

---

### 4. LED survey at JLCPCB

Database snapshot: `C:/Users/Jim/AppData/Roaming/konnect/jlcpcb.db` (2026-12-08); live LCSC stock verified for recommended parts.

#### Red LEDs

| LCSC | MPN | Pkg | Stock (DB / Live) | Price (DB / 50+) | λ_dom (COLREG ≥ 616 nm) | Flux / Iv @ I_test | Vf range | I_max | Source / Datasheet & Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **C17189008** | **ams OSRAM `GR JTLPS1.23-G7H4-45-1-150-R33`** | 2835 (`LED_PLCC_2835_REV`, large=A) | 12,164 / ~12,040 | $0.267 / $0.209 | 619–626 nm (620 typ) — **COLREG OK** | 21–34.5 lm (24.1 typ) @ 150 mA | 2.00–2.30 V (2.20 typ) | 200 mA | **RECOMMENDED.** ams OSRAM DURIS E 2835 datasheet (`GR-JTLPS1-23`), Digi-Key/Mouser. Tight Vf, high efficiency, drop-in polarity, US-stocked. |
| C2827313 | TUOZHAN `S2-2835SRTA-150mA` | 2835 (large=A) | 9,620 / not indexed | $0.057 | 625–632 nm — COLREG OK | 16–24 lm @ 150 mA | 1.8–2.4 V | 150 mA | **Rejected (present part).** Not stocked in USA; wider Vf spread (`0.6 V`) and lower `Rs` cause poor current sharing at 6× on 6.8 Ω. |
| C2827311 | TUOZHAN `S2-2835SRTA-60MA` | 2835 | 129,764 | $0.020 | 620–625 nm — COLREG OK | 4 cd @ 60 mA | ~2.0 V | 60 mA | **Rejected.** Fails current sharing on shared resistors (UX-16: 0.06 V margin); not stocked in USA. |
| C2843878 | XINGLIGHT `XL-2835SURC-05` | 2835 | 127,902 | $0.061 | 620–630 nm — COLREG OK | 6 cd @ 200 mA | 2.2 V typ | 200 mA | **Rejected.** China-only (not US-stocked); lower efficacy than OSRAM. |
| C19077269 | HONGLITRONIC `HL-A-2835D10FC-S1-08` | 2835 | 24,323 | $0.048 | 617–627 nm — COLREG OK | 4.9–6.4 cd | 1.8–2.6 V | ~150 mA | **Rejected.** China-only (not US-stocked); wide 0.8 V Vf spread. |
| C7500161 | JNJ `JNJ-LTJR0102W60/12mil/620-625NM` | 2835 (60° dome) | 4,482 | $0.056 | 620–625 nm — COLREG OK | 8 cd @ 60 mA | 2.0–2.4 V | 60 mA | **Rejected.** China-only; 60° beam too narrow for 112.5° sidelight sector; 60 mA limit. |
| C2892067 | ams OSRAM `LS T67F-T2V2-1-1-20-R18-Z` | PLCC-2 (3528) | 1,901 | $0.328 | 627–639 nm — COLREG OK | 1.12 cd @ 20 mA | 2.5 V max | 50 mA | **Rejected.** Obsolete/discontinued at Digi-Key; more expensive and dimmer than `GR JTLPS1.23`. |
| C35316592 | ams OSRAM `KR DDLN31.23-8G6J-26-J3T3-200-R18` | SYNIOS P2222 | 1,159 | $0.406 | 621 nm — COLREG OK | High-power @ 200 mA | 2.36 V typ | 250 mA | **Rejected.** Active & US-stocked ($0.46 Digi-Key), but 2× the price of `GR JTLPS1.23` and requires footprint change. |
| C17590353 | ams OSRAM `LJ CRBP.01-JZLX-27-3A4A-350-R18` | 1212 (OSLON) | 1,082 | $1.641 | 624 nm — COLREG OK | 61–130 lm @ 350 mA | 2.15 V typ | 350 mA | **Rejected.** Too expensive ($1.64 ea) and requires footprint change. |

#### Green / Cyan LEDs

| LCSC | MPN | Pkg | Stock (DB / Live) | Price (DB / 50+) | λ_dom (COLREG 494–508 nm) | Flux / Iv @ I_test | Vf range | I_max | Source / Datasheet & Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **C17637249** | **ams OSRAM `GT JTLPS1.13-KKLN-25-1-150-R33`** | 2835 (`LED_PLCC_2835`, large=K) | 10,315 / ~10,165 | $0.285 / $0.230 | 517–537 nm (525 typ) — outside COLREG | 64–96 lm (67.7 typ) @ 150 mA | 2.70–3.10 V (3.00 typ) | 200 mA | **RECOMMENDED (drop-in).** ams OSRAM DURIS E 2835 datasheet (`GT-JTLPS1-13`), Digi-Key/Mouser. Tight 0.4 V Vf span, 200 mA max, only 6 needed, US-stocked. |
| **C45579806** | **ams OSRAM `KC DDLN31.13-6H7J-37-8E8G-200-R18`** | SYNIOS P2222 (2.25×2.25) | 1,498 / ~1,498 | $0.523 / $0.403 (10+) | **490–500 nm (495 typ) — COLREG OK** (lower edge 490–494 nm slightly blue) | 31.5–63.0 lm @ 200 mA | ~2.75–3.50 V (3.26 typ) | 250 mA | **RECOMMENDED COLREG alternative.** ams OSRAM `KC-DDLN31-13` PDF, Mouser/Digi-Key. US-stocked, flat R/G tracking, needs green-face footprint change. |
| C440448 | TOGIALED `TJ-S2835UG2W8TLC2G-A5` | 2835 (large=K) | 4,545 / not indexed | $0.060 | 515–530 nm (525 typ) — outside COLREG | 12–20 lm @ 60 mA | 2.8–3.6 V (no typ/graph) | 60 mA | **Rejected (present part).** Not US-stocked; unmeasured 0.8 V Vf span destroys R/G predictability and aged runtime. |
| C17387904 | ams OSRAM `LV CRBP.01-KXLY-AD-Q525-350-R18` | 1212 (OSLON Signal) | 808 | $1.609 | 492–512.5 nm (502.25 typ) — COLREG OK (long bins marginal) | 59.4–121 lm (25.2 cd typ) @ 350 mA | 2.55–3.25 V (2.85 typ) | 350 mA+ | **Rejected on cost.** US-stocked ($2.02 Digi-Key), but $1.61–$2.02 ea and needs footprint change (4× costs $6.44 vs $2.42 for 6× SYNIOS). |
| C2992651 | Everlight `67-21/GBC-YV2W2N/2T` | PLCC-2 (3528) | 37,158 | $0.102 | 518–528 nm — outside COLREG | 0.9–1.35 cd @ 20 mA | 3.2 V typ (3.5 max) | 30 mA | **Rejected.** Out of stock / non-stock at Digi-Key; 30 mA max gives poor sharing margin on shared resistors. |
| C7471841 | HONGLITRONIC `GT-3528U72GC-T30-2` | 3528 (30° lens) | 2,500 | $0.208 | 500–508 nm — COLREG OK | 5.86 cd @ 20 mA | 2.8–3.4 V | 20 mA | **Rejected.** 30° beam far too narrow; China-only. |
| C2843870 | XINGLIGHT `XL-2835UGC-02` | 2835 | 187,594 | $0.016 | 510–525 nm — outside COLREG | 6 cd @ 60 mA | 3.6 V max | 60 mA | **Rejected.** China-only (not US-stocked). |
| C5478413 | Wurth `150141GS73100` | 3528 | 129 | $0.306 | 515–525 nm — outside COLREG | 1 cd @ 20 mA | 3.1 V typ | 20 mA | **Rejected.** Very low JLCPCB stock (129 pcs); 20 mA rating. |

---

### 5. US availability

Every recommended LED is stocked in the USA under the **exact same full manufacturer part number**:

1. **Red (primary recommendation): ams OSRAM `GR JTLPS1.23-G7H4-45-1-150-R33`** (`C17189008`)
   - **Digi-Key:** `https://www.digikey.com/en/products/detail/ams-osram-ag/GR-JTLPS1-23-G7H4-45-1-150-R33/16839352` — **In Stock** (200,000+ units reported in search results), **$0.33 / 1** (cut tape), **~$0.096 / 10,000+**.
   - **Mouser:** Listed **In Stock** at **~$0.33 / 1**.
   - **LCSC (live check):** ~12,040 in stock, $0.2696 (1+), $0.209 (50+).
2. **Green (primary drop-in recommendation): ams OSRAM `GT JTLPS1.13-KKLN-25-1-150-R33`** (`C17637249`)
   - **Digi-Key:** `https://www.digikey.com/en/products/detail/ams-osram-ag/GT-JTLPS1-13-KKLN-25-1-150-R33/16805139` — **In Stock**, **$0.33 / 1**.
   - **Mouser:** **In Stock** (~29,569 units reported in search results), **~$0.479 / 1**.
   - **LCSC (live check):** ~10,165 in stock, $0.2881 (5+), $0.2296 (50+).
3. **Cyan / COLREG Green (alternative, Option 9): ams OSRAM `KC DDLN31.13-6H7J-37-8E8G-200-R18`** (`C45579806`)
   - **Mouser:** `https://www.mouser.com/ProductDetail/ams-OSRAM/KC-DDLN31.13-6H7J-37-8E8G-200-R18?qs=uQ%2F3V1s09HFXLqVnoTrs1A%3D%3D` — **In Stock** (thousands of units), **~$0.52–$0.75 / 1**.
   - **Digi-Key:** **In Stock**, ~$0.50–$0.60 / 1.
   - **LCSC (live check):** ~1,498 in stock, $0.5065 (1+), $0.4033 (10+).
4. **Present board parts (for reference):** TUOZHAN `S2-2835SRTA-150mA` (`C2827313`) and TOGIALED `TJ-S2835UG2W8TLC2G-A5` (`C440448`) were **not found** at Digi-Key, Mouser, Arrow, or Newark. Their closest US-stocked 2835 equivalents are `GR JTLPS1.23-G7H4-45-1-150-R33` and `GT JTLPS1.13-KKLN-25-1-150-R33` above (same 2835 package and pad polarities, higher 200 mA rating, narrower Vf bins, higher flux).

---

### 6. What I could not verify

1. **Direct PDF download / low-current I–V curves of `GT JTLPS1.13` and `KC DDLN31.13`:** The sandbox has no network access and web-search summaries did not expose the plotted Vf values at 10–20 mA from the PDF graphs. `GT JTLPS1.13`'s curve was anchored at its datasheet typical `3.00 V @ 150 mA` using the `GW JTLPS1.EM` DURIS E 2835 InGaN slope (`0.090 V/ln(mA)`, `1.0 Ω`), and `KC DDLN31.13` at `3.26 V @ 200 mA` with the same slope. Both should be spot-checked against the PDF I–V graphs (and measured at 10–30 mA on sample parts) before locking R1/R8.
2. **Exact `GT JTLPS1.13` JLCPCB placement rotation (`cpl.csv`):** Although `GT JTLPS1.13` is the same DURIS E 2835 InGaN package as `GW JTLPS1.EM` (`C5220765`, large pad = cathode), its tape orientation in JLCPCB's library must be verified in JLCPCB's 2D placement preview before ordering.
3. **Thermal droop of red LEDs in the sealed tube:** `runtime_model.py` evaluates room-temperature (`25 °C`) bare-LED candela. AlInGaP red loses more output with junction temperature than InGaN green (about 15–30% more in a warm tube), which will pull the hot R/G ratio down slightly — another reason to prefer Option 4 (`5.6 Ω / 47 Ω`, cold R/G `1.28–1.71×`) over Option 3 (`5.6 Ω / 39 Ω`, `1.12–1.48×`) if the light is used on warm nights.
4. **Exact live stock integers on Digi-Key / Mouser product pages:** Web search returned live-indexed stock status ("In Stock") and approximate quantities/prices, not a direct real-time API scrape.

---

### 7. Scripts used

- Database survey: `query_leds.py` and `query_leds2.py`
- Full E24 optimization & sensitivity search: `optimize_bowstern_leds.py`
- Shortlisted options verification & 2010 resistor lookup: `verify_options_detail.py`

### Prompt

````
# Task: review and optimize the red/green LED design of one board

Repository: a git worktree of `rowing_lights`, your working folder. Board: `designs/updatedSimple/bowstern_smt`, the **bow setting only** (red on one face, green on the other). It is a rowing-shell navigation light, run straight from one protected 18650 cell through resistors. The stern (white) setting is out of scope, except that a change must not break it.

## What the user wants, in order

1. **Red always brighter than green**: at every moment of the discharge, from a full cell to the 3.0 V end. Compare on-axis candela of one face (photopic). Say how much margin there is, and whether it survives part spread: luminous-intensity bins and forward-voltage spread (a dim red batch with a bright green batch; low- and high-Vf batches of either). Not merely on nominal parts. But the colours should still be balanced: red a little brighter, not several times.
2. **Run time: 8 hours preferred, never less than 6.** Give both a new 3350 mAh cell and an aged one (85 % capacity). State which options meet 6 h and 8 h on each.
3. Within those, as bright as possible, every LED inside its rating, including current sharing between paralleled LEDs on one resistor.
4. **Review the LED options at JLCPCB**, for both red and green, not only the parts already used. Give LCSC number, maker's part number, package, stock, price, wavelength, intensity or flux at its test current, Vf range, maximum current, and the datasheet you read it in.
5. **Every LED you recommend must also be available in the USA**: in stock at a US distributor (Digi-Key, Mouser, Arrow, Newark, or a US-warehouse seller) under the same full part number, or name the closest US-stocked equivalent and say exactly what differs (bin, Vf, wavelength, pad polarity). Quote the page URL, stock and price that you actually saw. "Not checked", "page would not load" and "not found" are acceptable answers; a guess is not. LCSC/JLCPCB itself ships from China and does not count.

## Read first

- `designs/updatedSimple/README.md`, section "Bow or stern by a jumper"
- `designs/updatedSimple/bowstern_smt/kicad/netlist.md` (read this, not the .kicad_sch), `bowstern_smt/board.json`, `bowstern_smt/fab/jlcpcb/bom.csv`
- `designs/updatedSimple/sim/runtime_model.py` and `results_runtime.json`; it imports `designs/RowKraft/sim/runtime_model.py`
- `designs/updatedSimple/review/REVIEWS.md`: UR-7, UR-8, UR-13, UX-14, UX-16 (earlier LED work; a 60 mA red on shared resistors was rejected for current sharing, twelve OSRAM reds were rejected on cost, about $2 a board). Those decisions were made for an 8-hour target and before today's requirement, so you may reopen them, but say so when you do.
- `designs/d18650/review/led_requirements_2026-12-13.md` for the COLREG colour limits. The present green (525 nm) is outside the COLREG green region; this is known. Prefer a legal colour if one costs little, and report dominant wavelength and colour for each option.

## Check for yourself

- Verify the model's LED curves and intensities against the datasheets. Say where the numbers are measured, typical, minimum or guessed. The green's Vf curve is anchored at a guessed typical (3.2 V at 60 mA), nobody has measured it: show how the red/green ratio and the hours change if it is 2.8 V or 3.6 V.
- Compute options by importing the repository's own model in a script of yours; do not hand-estimate. The search should cover resistor values for both colours, LED counts (footprints: 12 red positions D7-D12 and D20-D25, of which D20-D25 are not fitted now; 12 green D1-D6, D14-D19), and alternative parts. Note that a different number of LEDs on a bank changes the sharing.
- Any option must say what it needs on the board: values only, fitting or not fitting LEDs, or new footprint/routing. Pad polarity matters: the red footprint (`LED_PLCC_2835_REV`) has the large pad as anode, the green one (`LED_PLCC_2835`) the large pad as cathode.

## Tools and limits

- Python: `C:/Users/Jim/repos/rowing_lights/.venv/Scripts/python.exe`. Commands run one at a time; plain `python <file>` forms are allowed, pipelines and compound commands may be refused, and a refused call ends your run. Use your own file-writing tool for scripts, and put every file you make in `C:/Users/Jim/AppData/Local/Temp/claude/s/000754013041/scratchpad/agy`.
- JLCPCB's parts list: SQLite, read only, `C:/Users/Jim/AppData/Roaming/konnect/jlcpcb.db`, table `components` (LCSC, MFR_Part, Package, Manufacturer, Library_Type, Description, Datasheet, Price, Stock, Category). It dates from 2026-12-08: confirm the stock of recommended parts on the live jlcpcb.com or lcsc.com page if it loads.
- Web reading and web search are allowed. Put nothing about the user or the project in a search. Do not log in, order or add to a cart.
- **Change nothing in the repository.** No commits, no edits, no KiCad changes. This is a review; someone else checks it and applies it.

## Answer

Markdown, as your final message, headings starting at `###`:

1. **Verdict** in a few sentences: is the present design acceptable against the requirement, and the one option you recommend.
2. **Findings** numbered L-1, L-2 ...: title, severity, proven or suspected, evidence (file and line, or URL), and the fix.
3. **Options table**: parts, counts, resistors, start cell mA, hours new / aged, red cd and green cd at start, 6 h and 8 h, red/green ratio min and max over the discharge, worst-case ratio over part spread, worst LED current against its rating, resistor watts against rating, board work needed, parts cost per board.
4. **LED survey** at JLCPCB, red and green, including the parts you rejected and why.
5. **US availability** of each recommended part, with what you saw and where.
6. **What you could not verify.**
7. The path of the script you used.
````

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
