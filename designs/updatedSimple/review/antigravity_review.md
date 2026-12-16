# Antigravity reviews of updatedSimple

Reviews of the updatedSimple design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-15 | [bowstern_smt production review](#2026-12-15-bowstern-production-review) | AG-183 to AG-195 | Gemini 4 Carbon (medium), in the Antigravity app | `63a10ba` |
| 2026-12-14 | [bowstern_smt white LEDs](archive/antigravity_review_2026-12-14-bowstern-white-leds.md#2026-12-14-bowstern-white-leds) | AG-176 to AG-182 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `6e783c5` |
| 2026-12-14 | [bowstern_smt red/green LED balance](archive/antigravity_review_2026-12-14-bowstern-red-green-balance.md#2026-12-14-bowstern-red-green-balance) | AG-169 to AG-175 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `253f42f` |
| 2026-12-14 | [updatedSimple second independent review](archive/antigravity_review_2026-12-14-updatedsimple-second-independent-review.md#2026-12-14-updatedsimple-second-independent-review) | AG-155 to AG-168 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [updatedSimple independent review](archive/antigravity_review_2026-12-14-updatedsimple-independent-review.md#2026-12-14-updatedsimple-independent-review) | AG-116 to AG-129 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-13 | [updatedSimple battery and LED placement](archive/antigravity_review_2026-12-13-updatedsimple-battery-and-led-placement.md#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `a9b8e08` |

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
