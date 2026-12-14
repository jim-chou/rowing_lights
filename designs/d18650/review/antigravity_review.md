# Antigravity reviews of d18650

Reviews of the d18650 design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-14 | [d18650 second independent review](#2026-12-14-d18650-second-independent-review) | AG-130 to AG-141 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [d18650 independent review](#2026-12-14-d18650-independent-review) | AG-74 to AG-86 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-10 | [d18650 final review before the prototype order](#2026-12-10-d18650-final-review-before-the-prototype-order) | AG-31 to AG-44 | Neon, in the Antigravity app (named by the user; not disclosed to the agent) | `99999e4` plus uncommitted changes |
| 2026-12-10 | [Both designs](#2026-12-10-both-designs) | AG-1 to AG-30; here: AG-1 to AG-13, AG-26 to AG-30 | Gemini 4 Hydrogen (XHigh), in the Antigravity app | `4bc199d` plus uncommitted changes |

---

<a id="2026-12-14-d18650-second-independent-review"></a>

## 2026-12-14: d18650 second independent review (AG-130 to AG-141)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `b0237db` (branch `netlabel-versions`) plus one uncommitted change to `common/ai_human_review.md`, which is not part of any design, at the user's request ("Run separate agn reviews for each design"). It is the second Neon review of this design on 2026-12-14; the first was on `d2acfd9`. d18650, RowKraft and updatedSimple were reviewed at the same time, each by its own run, in about 7 minutes (14:58 to 15:05); preliminary was left out because it is archived. It had no shell: it was given today's ERC and DRC reports for each board, the design's git log and its file list, and used its file tools only. It changed no file in the repository. It numbered its findings D-1 to D-12; they became AG-130 to AG-141 when the review was filed, and nothing else in its text was changed. The prompt it was given follows it; "D-1" there is the number AG-130 here.

### Review Metadata

- **Model & Reasoning Effort:** Gemini 4 Neon (Medium)
- **Repository & Commit:** `C:\Users\Jim\repos\rowing_lights`, commit `b0237db` on branch `netlabel-versions` (plus one uncommitted change to `common/ai_human_review.md`, outside any design)
- **Design Reviewed:** `designs/d18650` (`combined/` laid-out board; `nav/` and `stern/` cost-estimate variants)
- **Method:** Independent read-only review using file-read tools only (no shell commands executed, no repository files modified). In Step 1, reviewed `README.md`, `designs/README.md`, `design.json`, `combined/board.json`, `nav/board.json`, `stern/board.json`, `References.md`, `report/section.md`, `report/build_section.py`, `combined/kicad/netlist.md`, custom footprints in `bow_light_fp.pretty/`, `bow_light_symbols.kicad_sym`, `boatlight.kicad_pcb` header, 3D/board renders (`boatlight_starboard.png`, `boatlight_port.png`, `boardview.png`), fab files (`bom.csv`, `cpl.csv`, `quote.md`, `quote_lines.json`, `board_commit.txt`), simulation scripts and results (`sim/README.md`, `sim/RUNNING.md`, `sim/paths.py`, `sim/revpol.py`, `sim/hotplug.py`, `sim/emi.py`, `results_drivers.json`, `results_paths.json`, `results_thermal.json`, `results_range_levels.json`, `results_screens.json`, `results_ringing.json`, `results_emi.json`, `results_cases_swap_c22.json`, `results_cases_swap_8h.json`), and today's KiCad 10 ERC/DRC reports (`evidence/combined_erc.rpt`, `evidence/combined_drc.rpt`). Step 1 findings were saved to this file before opening any file in `designs/d18650/review/` or `common/SharedReviewSummary.md`. In Step 2, all findings were cross-checked against `designs/d18650/review/REVIEWS.md`, `antigravity_review.md`, `antigravity_review_response.md`, `fable_review.md`, `fable_review_response.md`, and `common/SharedReviewSummary.md`; no Step 1 findings were deleted.

### 1. Verdict

**Not ready to order as-is, but very close — ready for a prototype order once JLCPCB fab verification is completed.** No board-killing electrical, pinout, polarity, or DRC/ERC faults were found in the current `b0237db` files (ERC 0, DRC 0, schematic parity 0). Before ordering prototypes:
1. **Re-upload and verify at JLCPCB (`AG-130`):** Upload the current `gerbers.zip` (stamped `f4f0f85`), `bom.csv`, and `cpl.csv` to JLCPCB, obtain a fresh quote, and visually verify every polarized component in JLCPCB's 2D/3D placement preview (not checked since the Dec 10 quote, before `DA-27`, `DA-29`, and `DL-24`). Ensure all three `C2827313` BOM lines are ticked (`AG-139`).
2. **Confirm the three JLCPCB assembly notes (`AG-130`):** Get written confirmation and pricing on `DF-6` (hand-soldering `J1`/`J2`'s 8 shell legs from `F.Cu`), `DF-7` (red LED anode corner mark vs cathode dot), and `DF-11` (two-sided reflow sequence with `J1`/`J2`'s 2.10 mm legs protruding 0.5 mm onto `BT1`'s side).
3. **Recommended low-cost pre-order tweak (`AG-135`):** Consider changing `C23` from 10 µF (`C15850`) to 22 µF (`C98190`, already on the BOM, same 0805 pads) before re-quoting, to damp USB hot-plug `VBUS` overshoot below `IP2312U`'s 6.5 V DC limit with zero layout change or feeder fee.

Known system-level gaps (4.7 h nav runtime vs 6 h target, 2 nm red intensity dependent on the unmeasured tube wall, green LED low-current wavelength shift, and lack of optical sector screens) are documented honestly and are appropriate to evaluate on a first prototype batch.

### 2. Findings

| ID | Short Title | Severity | Status | Board(s) | New / Known |
|---|---|---|---|---|---|
| AG-130 | Stale JLCPCB quote and unverified placement preview after Dec 11 layout turn and edits | High | Proven | `combined` | Known (`BO-2`, `DF-6`, `DF-7`, `DF-11`, `AG-75`, `AG-76`, `DL-24`) |
| AG-131 | Optical and COLREG/ISO 19009 gaps (2 nm red margin, sector cut-off, green wavelength bin) | High | Proven | `combined` | Known (`DO-3`, `DO-11`, `DO-16`, `DO-19`, `AG-2`, `AG-4`, `AG-28`, `AG-80`, `FR-3`, `FR-5`) |
| AG-132 | Nav-mode runtime (4.7 h) misses the 6-hour target at full brightness | Medium | Proven | `combined`, `nav` | Known (`DO-1`, `AG-1`, `AG-80`, `FR-5`) |
| AG-133 | `Q4`/`Q5` (`AO3422`) uncharacterized $R_{DS(on)}$ at 2.74–2.80 V $V_{GS}$ near 3.0 V cutoff | Medium | Suspected | `combined` | **New** |
| AG-134 | Power-on reset race window (~9–20 ms) between `R24`/`C14` and `R23`/`C13` on cell insertion | Medium | Suspected | `combined` | Known (`DO-23`, `AG-82`) |
| AG-135 | `VBUS` hot-plug ringing above `IP2312U` 6.5 V DC limit and narrow UVLO headroom through `SS54` | Medium | Suspected | `combined` | Known (`DO-18`, `AG-5`, `AG-38`, `AG-74`, `FR-6`, `FR-10`) |
| AG-136 | `sim/paths.py` omits `VBUS_J1`, `VBUS_J2`, `VBUS`, and `CHG_SW`; `results_paths.json` predates `f4f0f85` | Medium | Proven | `combined` | Known (`DL-29`, `AG-84`) |
| AG-137 | Silkscreen crowding at `C3` and tented vias puncturing silkscreen text | Low | Proven | `combined` | Partly known (`AG-83` for `C3`); **New** (vias under silkscreen text) |
| AG-138 | Tight 0.63 mm Y-clearance between `J2` hand-soldered rear shell legs and `J4` jumper pin tips | Low | Proven | `combined` | **New** (parallels pre-flip `AG-35` on `J3`/`J1`, which still persists at `J4`/`J2`) |
| AG-139 | `bom.csv` splits `C2827313` across three lines, causing JLCPCB to untick them by default | Low | Proven | `combined` | Known (`AG-44`) |
| AG-140 | `D36` (`DSK16`) high-temperature leakage bypasses `U2` cutoff; `SW1` directly shorts `C10` | Low | Suspected | `combined` | Partly known (`DA-18`, `DO-5`, `AG-37`, `AG-77`, `FR-8` for `D36`); **New** (`SW1`/`C10`) |
| AG-141 | Minor documentation and metadata staleness (`board.json`, `REVIEWS.md`, `section.md`, stackup finish, `boardview.png`) | Info | Proven | `combined`, `stern` | **New** |

#### AG-130: Stale JLCPCB quote and unverified placement preview after Dec 11 layout turn and edits
- **Severity:** High | **Status:** Proven | **Board(s):** `combined` | **New/Known:** Known (`BO-2`, `DF-6`, `DF-7`, `DF-11`, `AG-75`, `AG-76`, `DL-24`)
- **Evidence:** `designs/d18650/combined/fab/jlcpcb/quote.md` records the latest JLCPCB online quote on 2026-12-10 (124 parts, 39 part numbers, $279.61). Since then, `DA-27` turned the layout round (78 rows of `cpl.csv` changed, `R35`/`C26` moved to bottom), `DA-29` added `R45`/`R46` (now 126 parts, 40 part numbers), `DL-24` moved 51 bottom-side parts (49 `cpl.csv` rows changed, `D30`/`Q8`/`U6` rotated), and `f4f0f85` added 4 vias on `J1`'s VBUS hop. While `antigravity_review_response.md` (`AG-75`) confirmed `cpl.csv` itself matches the board coordinates and rotation rules, the updated `gerbers.zip`, `bom.csv`, and `cpl.csv` have not been re-quoted or checked in JLCPCB's placement preview, and the three order notes (`DF-6`, `DF-7`, `DF-11`) remain unconfirmed.
- **Recommendation:** Upload the current `gerbers.zip`, `bom.csv`, and `cpl.csv` to JLCPCB, verify every polarized component (`BT1`, `J1`–`J4`, `U1`–`U6`, `U9`, `D1`–`D36`, `Q1`–`Q10`) in the 2D/3D placement preview, get written confirmation and pricing for `DF-6`/`DF-7`/`DF-11`, and record the new quote.

#### AG-131: Optical and COLREG/ISO 19009 gaps (2 nm red margin, sector cut-off, green wavelength bin)
- **Severity:** High | **Status:** Proven | **Board(s):** `combined` | **New/Known:** Known (`DO-3`, `DO-11`, `DO-16`, `DO-19`, `AG-2`, `AG-4`, `AG-28`, `AG-80`, `FR-3`, `FR-5`)
- **Evidence:** `sim/results_range_levels.json`, `sim/results_screens.json`, `design.json`, `report/section.md`. At 25 °C still air with the opaque cap on the reference forward-scattering tube (`T75 lobe 42`), red dead-ahead intensity is 3.45 cd (3.02 cd at 43 °C), below the 4.3 cd COLREG 2 nm minimum (only 69%/38% of boards pass; 0% on `T75 lobe 18` at 1.75 cd). Without external screens, red and green show 1.7–2.2 cd at 30° across the bow and stern shows 5.11 cd dead ahead (COLREG asks for 1–3° cut-off). OSRAM `LV CRBP.01` green LEDs (`C17387904`, 492–512.5 nm at 350 mA) shift ~3.5–4.5 nm longer at 66 mA (and 39 mA in 8HR mode), pushing typical parts to the ~508 nm COLREG green boundary and longer groups outside it, with no bin selection at JLCPCB.
- **Recommendation:** Measure the actual RowKraft tube wall transmission/diffusion and green chromaticity on the first prototype before committing to production quantities or sense-resistor values, and decide on external tape/fin screening or all-round white operation where permitted.

#### AG-132: Nav-mode runtime (4.7 h) misses the 6-hour target at full brightness
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `nav` | **New/Known:** Known (`DO-1`, `AG-1`, `AG-80`, `FR-5`)
- **Evidence:** `design.json` (`key_figures.nav`: `runtime_h: 4.7`, `runtime_range_h: [4.4, 4.9]`, `runtime_cold_h: 4.2`, `target_h: 6`) and `sim/results_range_levels.json` (`cell_W: 2.47`, `runtime_h: 4.7`). The 8-hour jumper (`J3`) reaches 8.4 h (`1.38 W`) only by dimming to 1 nm levels (<12 m boats).
- **Recommendation:** Measure actual cell current in nav mode on the first board; if the real tube wall is more diffusing than `T75 lobe 42`, trim red/green sense resistors downward to recover runtime toward 6 h.

#### AG-133: `Q4`/`Q5` (`AO3422`) uncharacterized $R_{DS(on)}$ at 2.74–2.80 V $V_{GS}$ near 3.0 V cutoff
- **Severity:** Medium | **Status:** Suspected | **Board(s):** `combined` | **New/Known:** **New**
- **Evidence:** `combined/kicad/netlist.md` (`Q4`, `Q5` = `AO3422`, LCSC `C37130`; sources on `FB_GW` = 0.20 V, gates driven by `U5` from `VBAT`). Near `U9`'s 3.0 V ±2% cutoff (`VBAT` = 2.94–3.00 V), $V_{GS} = 2.74\text{–}2.80\text{ V}$. `AO3422` (55 V, 2.1 A) has $V_{GS(th)} = 1.0\text{–}2.4\text{ V}$ max and is normally only specified for $R_{DS(on)}$ at $V_{GS} = 10\text{ V}$ and $4.5\text{ V}$ (185 mΩ max), not at $2.5\text{ V}$ (note: the earlier `AG-74–86` review asserted `Vgs(th) <= 2.0 V` and `Rds(on) <= 200 mΩ at 2.5 V`, which could not be verified here without the PDF). A high-$V_{th}$ sample would have only 0.34–0.40 V overdrive at 105 mA (stern), raising $R_{DS(on)}$ to several ohms. Because `FB_GW` is below `Q4`/`Q5`, `U4` still regulates current by raising `VOUT_GW`, so this is not a regulation failure, but it increases `Q5` dissipation and `U4` duty cycle.
- **Recommendation:** Verify the exact `AO3422` `Vgs(th)` max and 2.5 V `Rds(on)` table in the AOS datasheet, and measure `V_DS` across `Q4` and `Q5` at `VBAT = 3.0 V` on the first boards.

#### AG-134: Power-on reset race window (~9–20 ms) between `R24`/`C14` and `R23`/`C13` on cell insertion
- **Severity:** Medium | **Status:** Suspected | **Board(s):** `combined` | **New/Known:** Known (`DO-23`, `AG-82`)
- **Evidence:** `combined/kicad/netlist.md`: `R24` (5.1 kΩ) + `C14` (22 µF) feed `U9.3 (VIN)` ($\tau = 112\text{ ms}$ nominal), while `R23` (100 kΩ) + `C13` (100 nF) pull up `U9.1 (~VOUT)` (`PWR_CLR`, $\tau = 10\text{ ms}$). `SSP61CN3002MR` has a minimum operating voltage of 0.7 V. On a 4.2 V cell insertion, `SUPV_VDD` takes ~20 ms nominal (~15 ms with C14 derating; ~24 ms at 3.7 V) to reach 0.7 V, whereas `PWR_CLR` charges past `U5`'s threshold at ~9 ms. Once `SUPV_VDD` crosses 0.7 V, `U9` pulls `PWR_CLR` low and holds `U6` cleared until `SUPV_VDD` reaches 3.0 V (~155–215 ms). As noted in `DO-23`, `U6` is cleared at `t = 0` and only a button press during the gap would cause a brief flash.
- **Recommendation:** Confirm clean OFF-state power-up on cell insertion (`DO-5`, `DO-23`); on a future spin, increasing `C13` to 1 µF closes the gap cleanly.

#### AG-135: `VBUS` hot-plug ringing above `IP2312U` 6.5 V DC limit and narrow UVLO headroom through `SS54`
- **Severity:** Medium | **Status:** Suspected | **Board(s):** `combined` | **New/Known:** Known (`DO-18`, `AG-5`, `AG-38`, `AG-74`, `FR-6`, `FR-10`)
- **Evidence:** `combined/kicad/netlist.md` (`D28`/`D29` `SS54`, `D30` `SMF5.0A`, `R28` 2.2 Ω + `C23` 10 µF, `C1` 10 µF + `C21` 22 µF, `U1` `IP2312U`), `sim/hotplug.py`. (1) `SMF5.0A` breaks down at 6.4–7.0 V ($V_C = 9.2\text{ V}$), above `IP2312U`'s 6.5 V DC abs max (9 V < 10 µs); with MLCC bias derating ($Z_0 \approx 0.34\text{ }\Omega \ll R_{28} = 2.2\text{ }\Omega$) and `D28`/`D29` blocking reverse ring-back, worst-case low-resistance hot-plugs (especially 5.5 V or long inductive cables) can ring above 6.5 V and settle near 6.48–6.71 V until leakage drains `VBUS`. (2) At 1.25 A, `SS54` drops ~0.35–0.45 V; a 4.75–4.85 V USB source (within USB spec) pulls `U1.VIN` below its 4.5 V input-regulation/UVLO threshold, slowing or stalling charging.
- **Recommendation:** Consider swapping `C23` from 10 µF (`C15850`) to 22 µF (`C98190`, already on the BOM) before re-quoting, as `AG-74`'s response showed this lowers settled `VBUS` to 5.3–5.6 V with zero layout change; scope `VBUS` at `TP3` with a ≥10 ms capture during live USB plug-in (`DO-18`) and test charging at 4.75–5.25 V (`DO-5`).

#### AG-136: `sim/paths.py` omits `VBUS_J1`, `VBUS_J2`, `VBUS`, and `CHG_SW`; `results_paths.json` predates `f4f0f85`
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined` | **New/Known:** Known (`DL-29`, `AG-84`)
- **Evidence:** `designs/d18650/sim/paths.py` lines 375–381 only analyze `VBAT`, `BAT_RAW`, and `BAT_N` during charging; `VBUS_J1`, `VBUS_J2`, `VBUS`, and `CHG_SW` (carrying 1.25–1.5 A) are omitted. Commit `f4f0f85` added 4 vias to `J1`'s VBUS hop (`DL-29`), and `paths_copper.json` / `results_paths.json` have not been regenerated since `aec3533`.
- **Recommendation:** Add `VBUS_J1`, `VBUS_J2`, `VBUS`, and `CHG_SW` to `paths.py` and re-run `paths_dump.py` and `paths.py` on the current board (already noted as "Still to do" in `DL-29`).

#### AG-137: Silkscreen crowding at `C3` and tented vias puncturing silkscreen text
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined` | **New/Known:** Partly known (`AG-83` for `C3`); **New** (vias under silkscreen text)
- **Evidence:** In `boatlight_starboard.png`, the `"**"` at the bottom of `"** 18650 flat top, max length 67mm **"` on the right side of `BT1` sits 0.36 mm above `C3`'s reference designator (visually crowded, though not strictly overlapping per `AG-83`'s bounding-box check). Additionally, tented via holes puncture several silkscreen labels on both faces (`On/Off`, `Wrong polarity!`, `Q6`, `Austin Rowing Club`).
- **Recommendation:** Cosmetic only; nudge the right-side battery label 0.5–1 mm upward and shift affected text slightly off via holes on the next layout revision.

#### AG-138: Tight 0.63 mm Y-clearance between `J2` hand-soldered rear shell legs and `J4` jumper pin tips
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined` | **New/Known:** **New**
- **Evidence:** `bow_light_fp.pretty/USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` places `J2`'s rear shell slots at board y = 8.33 mm (pad edge y = 9.08 mm, x = 28.17 and 36.43 mm), with 2.10 mm legs protruding 0.5 mm onto `F.Cu` and requiring top-side hand-solder fillets (`DF-6`). `J4` (`PinHeader_1x03_XKB_P2.00_RightAngle_SMD`) at `(32.3, 18.0)` rot 180° has pin tips at y = 9.71 mm (x = 30.3, 32.3, 34.3 mm) — only 0.63 mm Y-clearance (offset ~2.1 mm in X). Earlier review `AG-35` flagged this exact geometry for `J3`/`J1`, and `DL-23` closed it as "No longer applies" after `J3` moved in `DA-27`, overlooking that `J4` and `J2` stayed in place with the same spacing.
- **Recommendation:** Verify during hand-soldering of `J2`'s rear shell legs that solder fillets stay neatly on the pads and do not interfere with sliding a 2.0 mm jumper cap onto `J4`.

#### AG-139: `bom.csv` splits `C2827313` across three lines, causing JLCPCB to untick them by default
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined` | **New/Known:** Known (`AG-44`)
- **Evidence:** `designs/d18650/combined/fab/jlcpcb/bom.csv` lines 10, 14, and 16 all specify `C2827313` (`D4–D17`, `D31`, `D33`); `quote.md` line 57 notes JLCPCB unticks all three with a duplicate-part warning.
- **Recommendation:** Either merge `D4–D9,D12–D17,D31,D33` into one BOM line for `C2827313`, or keep a strict pre-order checklist confirming all three lines are ticked before checkout.

#### AG-140: `D36` (`DSK16`) high-temperature leakage bypasses `U2` cutoff; `SW1` directly shorts `C10`
- **Severity:** Low | **Status:** Suspected | **Board(s):** `combined` | **New/Known:** Partly known (`DA-18`, `DO-5`, `AG-37`, `AG-77`, `FR-8` for `D36`); **New** (`SW1`/`C10`)
- **Evidence:** `combined/kicad/netlist.md`: `R41` (5.1 kΩ) + `D36` (`DSK16`, 60 V 1 A Schottky, rated 200 µA max at 25 °C / 60 V and 20 mA at 100 °C) sit from `BAT_N` to `GND`. `revpol.py` assumes 1 µA leakage; at 40–50 °C and 2.4 V reverse bias, actual leakage can be 10–50 µA, slowly draining a cell left below `U2`'s 2.4 V cutoff (capped at ~70–95 µA by `VBAT` loads). Separately, `SW1` (`KSC641JLFS`, 50 mA max contact rating) directly shorts `C10` (100 nF charged to 4.2 V) with no series current-limiting resistor.
- **Recommendation:** Measure `D36` reverse leakage / standby current after `U2` cutoff at 25 °C and 50 °C (`DO-5`); on a future spin, consider a low-leakage silicon diode (e.g., 1N4148W) for `D36` and a 100 Ω–1 kΩ resistor in series with `SW1`.

#### AG-141: Minor documentation and metadata staleness (`board.json`, `REVIEWS.md`, `section.md`, stackup finish, `boardview.png`)
- **Severity:** Info | **Status:** Proven | **Board(s):** `combined`, `stern` | **New/Known:** **New**
- **Evidence:**
  - `combined/board.json` line 5 still says `gerbers, renders and cpl.csv not regenerated yet` even though commit `1c0da96` regenerated `gerbers.zip`, `boatlight_port.png`, and `boatlight_starboard.png` (and stamped `board_commit.txt` = `f4f0f85`).
  - `designs/d18650/review/REVIEWS.md` line 160 (Simulations table) still says `J1's path has two single vias at about 1.25–1.5 A (DL-29)` and `common/SharedReviewSummary.md` line 49 says `0 so far (via change proposed, DL-29...)`, even though `DL-29` (line 91) was implemented in `f4f0f85`.
  - `report/section.md` lines 14 and 20 still date the layout/renders as `Dec 11, 2026` (renders show `2026-12-14`), and line 170 omits `R34`/`C25` from the stern-board removal text (correctly removed in `stern/board.json`).
  - `boatlight.kicad_pcb` line 82 stackup lists `ENIG` while `quote.md` quotes `lead-free HASL`; `boardview.png` predates the 4 `DL-29` vias.
- **Recommendation:** Update these stale status strings on the next documentation pass.

### 3. Earlier Conclusions Disagreed With (and Verified Fixes)

1. **`AG-35` response / `DL-23` ("No longer applies: the cap beside the shell leg (AG-35). J3 moved to the other side of the board"):** Disagree. While `J3` moved away from `J1` in `DA-27`, `J4` stayed at `(32.3, 18.0)` directly below `J2` at `(32.3, 5.23)`, leaving the exact same tight **0.63 mm Y-clearance** (offset ~2.1 mm in X) between `J2`'s protruding hand-soldered rear shell pads and `J4`'s pin tips (`AG-138`). Not a blocker, but it still applies at `J4`/`J2`.
2. **`DO-18` / `AG-74` response leaving `C23` at 10 µF ("Not made"):** Partly disagree for prototype readiness. Changing `C23` from 10 µF (`C15850`) to 22 µF (`C98190`, already on the BOM, same 0805 footprint) requires zero layout changes, zero extra feeder fees, and ~$0.015/board while cutting worst-case settled `VBUS` from 6.48–6.71 V down to 5.3–5.6 V (per Claude's own rerun in `antigravity_review_response.md`). Making this BOM/schematic change before re-quoting is cheap insurance against hot-plug stress on `U1`.
3. **`AG-74–86` "Sound" bullet asserting `AO3422` has `Vgs(th) <= 2.0 V` and `Rds(on) <= 200 mΩ at Vgs = 2.5 V`:** Worth double-checking against the AOS `AO3422` datasheet (`AG-133`), as `AO3422` typically lists $V_{GS(th),max} = 2.4\text{ V}$ and specifies $R_{DS(on)}$ down to 4.5 V only.
4. **Stale records after `f4f0f85` / `1c0da96`:** `combined/board.json` line 5, `REVIEWS.md` line 160, and `SharedReviewSummary.md` line 49 have not been updated to reflect that `DL-29` was implemented in `f4f0f85` and `gerbers.zip` + renders were regenerated in `1c0da96` (`AG-141`).
5. **Earlier fixes verified present in `b0237db`:** `DA-27`/`DL-23` (turned layout with LEDs at `x = 55.8`, green on `F.Cu` starboard, red on `B.Cu` port, `BOW` arrows), `DA-28` (`R24` on `VBAT`), `DA-29` (`R45`/`R46` 220 Ω on `J4.1`/`J3.1`), `DF-9` (`J1`/`J2` `solder_mask_margin 0`, round 0.80 mm peg hole, 1.5 mm rear shell pads), `DF-10` (`U1` EP shrunk to 2.1 × 2.1 mm), `DL-24`/`DL-26`/`DL-27`/`DL-28`/`DL-29` (0 ERC, 0 DRC, `board_commit.txt = f4f0f85`).

### 4. What to Measure on the First Boards (Priority Order)

1. **Pre-power continuity & visual inspection:** Check `VBUS_J1`, `VBUS_J2`, `VBUS`, `VBAT`, `VLED`, and `BAT_RAW` to `GND` for shorts (especially hidden `J1`/`J2` Row B pins and `U6` VSSOP-8); verify polarity of `D1`–`D36`, `Q1`–`Q10`, `U1`–`U6`, `U9`, `BT1`, `J1`–`J4`; check `J2` rear shell leg solder fillets clear `J4`'s jumper cap (`AG-138`).
2. **USB hot-plug `VBUS` transient (no cell, then with cell):** Scope `TP3` (`VBUS`) with a short ground spring and ≥10 ms capture while plugging in 5.0–5.25 V USB chargers/cables; verify peak and settled plateau decay time above 6.5 V (`AG-135`, `DO-18`).
3. **Charge termination voltage, `D1`/`VSET`, and full charge cycle:** With a lab supply or monitored cell on `BT1`, verify `U1` regulates CV at **4.20 V ± 1%** (abort at 4.25 V if it climbs, `DO-20`), completes a full 1.5 A charge from empty without `U2` tripping (`FR-12`), lights `D31` (charging) and `D32` (full), charges cleanly at 4.75 / 5.0 / 5.25 V (`AG-135`, `FR-6`), and log `TH1` vs cell temperature at 1.5 A.
4. **Reversed cell test (without USB, then with USB plugged in):** Apply a current-limited supply (then a cell) backwards; confirm `D33` lights, `Q2` stays OFF, `U2` survives with `VM` safely above -6 V, and `U9` `VIN` stays above -0.3 V (`DA-28`).
5. **First cell insertion, reset gap, and `U2`/`U9` cutoff:** Verify whether `U2` needs a brief USB plug-in to wake up, scope `PWR_CLR` and `VLED` at cell insertion to confirm no flash (`AG-134`, `DO-23`), verify `U9` cuts off cleanly near 3.07–3.15 V cell voltage, and measure `D36` reverse leakage / standby current after `U2` cutoff at 25 °C and 50 °C (`AG-140`).
6. **LED currents, `Q4`/`Q5` drop, TPS61165 low-voltage regulation, and runtime:** Measure red, green, and white currents in 4HR and 8HR modes and cell current from 4.2 V down to cutoff; verify `U3`/`U4` hold regulation down to cutoff (`DL-15`) and measure `V_DS` across `Q4`/`Q5` at `VBAT = 3.0 V` (`AG-133`).
7. **Mode swap transient while ON:** Scope `FB_GW` (`U4` pin 6) and green LED current during a stern-to-nav `J4` jumper swap at 4.2 V in both `J3` positions (confirm `FB_GW` < 3.0 V abs max, `DA-8`).
8. **Optics, thermals, and moisture in the RowKraft tube:** Measure real tube wall transmission/diffusion (`DO-3`), dead-ahead red/green candela and green dominant wavelength at 66 mA and 39 mA (`AG-131`), steady-state cell/LED/`U9` temperatures in the closed tube, and moisture behavior on `SW1`/`R20`/`R23`/`R25` before and after hand conformal coating (`DO-21`).

### 5. What Was Found Sound, and What Could Not Be Checked

- **Sound:**
  - **IC pinouts and logic:** `U1` (`IP2312U_VSET`), `U2` (`XB5352A`), `U3`/`U4` (`TPS61165DBVR`), `U5` (`74HC14D`, unused gate 4 grounded, gates 5–6 chained as a non-inverting Schmitt buffer), `U6` (`AiP74LVC1G74YA8`), and `U9` (`SSP61CN3002MR`) pinouts and connections in `netlist.md` are sound.
  - **LED faces, orientation, and cap clearance:** With USB-C up and `BOW` (`x = 55.8`) forward, green (`F.Cu`) faces starboard and red (`B.Cu`) faces port; top white LEDs (`D20`/`D24` at `y = 19.3 mm`) and sidelights (`D1`/`D4` at `y = 29.325 mm`) clear the 15.9 ± 0.75 mm opaque screw cap; `J3` (`8HR`/`4HR`) and `J4` (`STERN`/`BOW`) silkscreen labels match their pin nets.
  - **Sense resistors, power ratings, and reverse polarity:** All sense-resistor combinations (`1.78 Ω` / `3.04 Ω` red, `3.04 Ω` / `5.1 Ω` green, `1.91 Ω` / `2.56 Ω` white) match simulated currents; `DSK16` (60 V) and `FNR5040S220MT` (1.6 A sat) provide good margin for `TPS61165`; the reverse-polarity architecture (`Q2`, `Q3` source on `WRONG_POL_A`, `R41` + `D36`, `R24` on `VBAT`) cleanly protects `Q2`, `U2`, and `U9`.
  - **BOM, ERC, DRC, and variants:** All 126 BOM parts (42 lines, 40 unique LCSC numbers) match `netlist.md` in value, LCSC, MPN, and footprint, and `cpl.csv` has all 126 rows; ERC and DRC report 0 errors, 0 warnings, 0 unconnected, and 0 parity issues; `nav/board.json` and `stern/board.json` removal lists and `added_after_quote` entries are electrically consistent with `combined/`.
- **Could not check:**
  - Row-by-row coordinate and rotation verification of all 126 `cpl.csv` rows against the 65,405-line `boatlight.kicad_pcb` (no shell/script execution allowed; relied on `AG-75`'s `pcbnew` check for unchanged rows).
  - Contents of `gerbers.zip` binary archive or JLCPCB's live 2D/3D placement preview.
  - Manufacturer PDF datasheets directly (notably `AO3422` 2.5 V `Rds(on)`, `Amphenol 12401598E4#2A` B-row pad stagger, `IP2312U_VSET` `D1`/`VSET` probing mechanism, and `DSK16` 2.4 V reverse leakage curve).
  - Physical hardware, RowKraft tube optical properties, NCR18650GA fit in `BH-18650-B1BA002`, and unmodeled IC behaviors (`XB5352A` wake-up and charge overcurrent limit).

### Prompt

````text
You are doing an independent design review of ONE hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit b0237db on branch netlabel-versions, plus one uncommitted change to common/ai_human_review.md, which is not part of any design). Do not modify, create or delete any file inside that repository.

The repository holds designs for rowing-shell navigation lights: a nav light (red to port, green to starboard) at the bow and a white stern light, each a 55 x 109 mm board standing in a translucent tube (56.3 mm inside, opaque screw cap over the top 15.9 mm), a drop-in replacement for the RowKraft light's board. Start with README.md, AGENTS.md ("Words the user uses" explains the board edges and coordinates) and designs/README.md.

## Design to review

designs/d18650: one board, combined/ (nav or stern light by jumper), laid out, routed and quoted at JLCPCB; nav/ and stern/ are cost estimates only. One unprotected NCR18650GA cell in a holder, IP2312U charger, TPS61165 boost LED drivers, cell protection, soft power latch.

Review only this design, including its variants. Other designs may be read for comparison, but report findings on this one only. Never open designs/preliminary (archived).

## Rules

- IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools, and your file write tool for the one report file named below.
- What a shell would have given you is in C:/Users/Jim/AppData/Local/Temp/claude/s/311122471523/scratchpad/agn/d18650/evidence/: git_log.txt (last 40 commits touching the design, with files), files.txt (git ls-files of the design), and for each board <board>_erc.rpt and <board>_drc.rpt (kicad-cli 10, all severities, with schematic parity, run today on copies of the current files).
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

Now read designs/d18650/review/ (REVIEWS.md, the dated reviews, antigravity_review.md, fable_review.md and the response files, where they exist) and common/SharedReviewSummary.md. The design was last reviewed earlier today on commit d2acfd9 and has changed since (git_log.txt). For each of your findings add "New" or "Known (<ID>)". List earlier conclusions (Fixed, Done, Decided, or a response's verdict) you disagree with, and why; check in the current files that changes recorded as made were really made. Do not delete Step 1 findings that turn out to be known.

## Report

Write the report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/311122471523/scratchpad/agn/d18650/review.md (that file only). Start with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and your method. Then:
1. Verdict: is this design ready to order as prototypes, and what must be done first.
2. Findings table, then one paragraph or more per finding. Number them D-1, D-2, ... (they will be given AG numbers when filed). For each: short title, severity (Critical / High / Medium / Low / Info), proven or suspected, board(s), evidence, recommendation, and New or Known.
3. Earlier conclusions you disagree with.
4. What to measure on the first boards, in priority order.
5. What you found sound, and what you could not check.
Use heading levels ### and below. Also print a one-paragraph summary as your final answer.
````

---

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

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on d18650: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [preliminary](../../preliminary/review/antigravity_review.md#2026-12-14-repository-consistency-check), [RowKraft](../../RowKraft/review/antigravity_review.md#2026-12-14-repository-consistency-check), [updatedSimple](../../updatedSimple/review/antigravity_review.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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
| AG-53 | High | `d18650/report/chart_landed_cost.json` title and crossover markers contradict its own data rows and `section.md` |
| AG-60 | Medium | Stale cost and crossover figures in `d18650` and `preliminary` prose, charts, and `SharedReviewSummary.md` |
| AG-61 | Medium | `d18650/report/build_section.py` contradicts `design.json` and `section.md` on stern white intensity basis ("scaled, not modelled, typical white") |
| AG-62 | Medium | `d18650/report/section.md` Summary states fully diffusing walls give `4.3–7.0 cd` and "just passes", contradicting its own Visibility table (`4.00 cd` at 35%) |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-68 | Low | `d18650/design.json` contradicts itself on BT1's 3D model and states tube length is unmeasured |
| AG-72 | Low | Broken file path in `RowKraft/review/review_2026-12-12.md`, omitted documents in index READMEs, and minor internal count mismatch |
| AG-73 | Low | Stale `updated:` front matter, simulation last-run dates, and `1.09` vs `1.08` ratio in review summaries |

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

#### AG-53 — `d18650/report/chart_landed_cost.json` title and crossover markers contradict its own data rows and `section.md`
- **Severity:** High
- **Side A (`chart_landed_cost.json` title & markers):**
  - `designs/d18650/report/chart_landed_cost.json:2` — `"title": "Option A beats RowKraft from about 11 boats; Option B is cheapest from about 17"`
  - `designs/d18650/report/chart_landed_cost.json:93-109` — markers placed at `x: 11` (`"A beats RowKraft from ≈ 11 boats"`), `x: 13` (`"B beats RowKraft from ≈ 13 boats"`), and `x: 17` (`"B beats A from ≈ 17 boats"`).
- **Side B (`chart_landed_cost.json` rows & `section.md`):**
  - `designs/d18650/report/chart_landed_cost.json:57-61` — at `boats: 20`, `"A: Combined": 66.08` is still cheaper than `"B: Split": 66.2` (so Option B has not yet beaten Option A at 20 boats, let alone 17).
  - `designs/d18650/report/section.md:176` — `"Option A beats RowKraft from about 12 boats ($75.70 against $76.68 per boat) and Option B from about 14 ($76.42 against $76.55). Option B overtakes Option A at about 21 boats ($65.32 against $65.49)"`.
- **Which side is right and why:** `rows` and `section.md:176` are right. `report/cost_model.py --write` updates `rows` from the current Dec 10 Amphenol USB-C quote + R45/R46 + 35% duty, leaving `title` and `markers` stale from an earlier pre-Amphenol quote.
- **Recommendation:** Update `title` and `markers` in `designs/d18650/report/chart_landed_cost.json` to `12`, `14`, and `21` boats, and rebuild the report.

---

#### AG-60 — Stale cost and crossover figures in `d18650` and `preliminary` prose, charts, and `SharedReviewSummary.md`
- **Severity:** Medium
- **Side A (stale prose / markers):**
  - **d18650:** `designs/d18650/report/section.md:30` (Summary) — `"about $81 per boat delivered at 10 boats with two combined boards (Option A), $91 with a nav and a stern board (Option B); at 50 boats $58 and $53 ... Option B from about 15"`.
  - `designs/d18650/review/REVIEWS.md:182` — `"At 10 boats A $81.18, B $90.64 per boat delivered"`.
  - `common/SharedReviewSummary.md:34` (`CM-5`) — `"preliminary ... B beats A from about 13; d18650 ... B from about 15"`.
  - **preliminary:** `designs/preliminary/report/section.md:36` (`"From about 13 boats up, Option B is cheapest"`), `:157` (`"From about 13 boats, Option B is the cheapest of the three"`), `:183` (`"From about 13 boats up, Option B is cheaper"`), and `designs/preliminary/report/chart_landed_cost.json:2, 97` (`"Option B from there up"` / `"A and B both beat RowKraft, and B beats A, from ≈ 13 boats"`).
- **Side B (current `cost_model.py` tables & crossover prose):**
  - **d18650:** `designs/d18650/report/section.md:174, 176, 241, 246` — at 10 boats **`$80.43`** (`$80`) and **`$89.76`** (`$90`); at 50 boats **`$57.37`** (`$57`) and **`$51.84`** (`$52`); Option B beats RowKraft from **14** boats (`$76.42` against `$76.55`).
  - **preliminary:** `designs/preliminary/report/section.md:30` (`"Option A costs less below about 14 boats ... From about 14 boats up, Option B costs less"`) and `:156` (`"Below about 14 boats, Option A is cheaper than Option B"`). Since Option A also beats RowKraft at 13 boats (`:36, 158, 184`) while staying cheaper than Option B below 14 boats, Option A is cheapest at 13 boats and Option B becomes cheapest at **14**, not 13.
- **Which side is right and why:** The `cost_model.py` tables (`section.md:174-176` for d18650; `:30, 156` for preliminary) reflect the current 35% duty rate (`CM-6`) and R45/R46 additions. The d18650 Summary (`:30`) and `REVIEWS.md:182` still show pre-35%-duty figures (`d18650/design.json:239` sets `"cost_text_checked": false`).
- **Recommendation:** Update `d18650/report/section.md:30` (`$80` / `$90`, `$57` / `$52`, `14`), `d18650/review/REVIEWS.md:182` (`$80.43` / `$89.76`), `common/SharedReviewSummary.md:34` (`14` for both), and reconcile preliminary's 13 vs 14 crossover wording across `preliminary/report/section.md:36, 157` and `preliminary/report/chart_landed_cost.json:2, 97`.

---

#### AG-61 — `d18650/report/build_section.py` contradicts `design.json` and `section.md` on stern white intensity basis
- **Severity:** Medium
- **Side A (`build_section.py`):**
  - `designs/d18650/report/build_section.py:85-86` — generates the report Overview table row: `"white roughly {w['dead_astern_cd']} cd (scaled, not modelled). Dimmest grade red, typical white"`.
- **Side B (`design.json` & `section.md`):**
  - `designs/d18650/design.json:86` — `"white_cd_basis": "modelled with sim/screens.py (2026-12-13, with the opaque cap), least over the 135 deg stern arc, lowest brightness group (90 lm per face)"`.
  - `designs/d18650/report/section.md:87` — `"The same model (sim/screens.py), least over the 135° arc, the lowest brightness group"`.
- **Which side is right and why:** `design.json:86` and `section.md:87` are right; stern white was modelled in `sim/screens.py` with the opaque cap using the lowest brightness group (90 lm/face), replacing the earlier scaled typical-white estimate.
- **Recommendation:** Update `designs/d18650/report/build_section.py:85-86` to state that stern white is modelled with the opaque cap on the lowest brightness group, and rebuild the report.

---

#### AG-62 — `d18650/report/section.md` Summary states fully diffusing walls give `4.3–7.0 cd` and "just passes", contradicting its own Visibility table (`4.00 cd` at 35%)
- **Severity:** Medium
- **Side A (`section.md` Summary):**
  - `designs/d18650/report/section.md:25` — `"with a fully diffusing tube wall it gives 4.3–7.0 cd and just passes."`
- **Side B (`section.md` Visibility table & review docs):**
  - `designs/d18650/report/section.md:103-105` (updated 2026-12-13 for the opaque cap) — fully diffusing walls give `6.83 cd` (75%), `5.22 cd` (50%), and **`4.00 cd` (35%)** at 25 °C.
  - `designs/d18650/review/REVIEWS.md:114` (`DO-3`) & `designs/d18650/review/heat_and_brightness_2026-12-10.md:9` — explicitly state `"a fully diffusing 35 % wall no longer reaches 4.3 cd at 25 °C"`.
- **Which side is right and why:** The Visibility table (`:103-105`) and `DO-3` reflect the 2026-12-13 opaque-cap simulation (`results_brightness.json`); `:25` still quotes the pre-cap `4.3–7.0 cd` range.
- **Recommendation:** Update `designs/d18650/report/section.md:25` to `4.0–6.8 cd` (passing on 50% and 75% fully diffusing walls, falling just below 4.3 cd on the 35% wall).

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

#### AG-68 — `d18650/design.json` contradicts itself on BT1's 3D model and states tube length is unmeasured
- **Severity:** Low
- **Side A (`design.json`):**
  - `designs/d18650/design.json:129` (`battery.holder_placement`) — `"3D model: the KiCad Keystone 1042 STEP, rotated 180 degrees, used as a stand-in (MYOUNG supplies none; same body and pad spacing)."`.
  - `designs/d18650/design.json:120` (`enclosure.cylinder.source`) — `"length 115 an estimate, not yet measured"`.
- **Side B (same file & enclosure measurements):**
  - `designs/d18650/design.json:199` (`manufacturing.placement`) — `"BT1's 3D model replaced the same day [2026-12-09] with a project VRML model of the MYOUNG holder (3dmodels/BatteryHolder_MYOUNG_BH-18650-B1BA002.wrl, built from the drawing), so renders no longer show the Keystone 1042 stand-in's two extra posts"` (confirmed present in `files.txt`).
  - `common/enclosure/tube_measurements_2026-12-12.md:14-16` — measured tube outside length `113.5 ± 0.25 mm` cap off (`117.6 ± 0.25 mm` cap on), while noting inside length (`A4`) is still unmeasured.
- **Which side is right and why:** `design.json:199` and `tube_measurements_2026-12-12.md` are current.
- **Recommendation:** Update `design.json:129` to reference `3dmodels/BatteryHolder_MYOUNG_BH-18650-B1BA002.wrl`, and clarify `:120` as `"inside length 115 an estimate (outside measured 113.5 mm cap off, 117.6 mm cap on)"`.

---

#### AG-72 — Broken file path in `RowKraft/review/review_2026-12-12.md`, omitted documents in index READMEs, and minor internal count mismatch
- **Severity:** Low
- **Locations:**
  1. `designs/RowKraft/review/review_2026-12-12.md:22` references deleted path `designs/assemblyRequired/sim/runtime_model.py` (moved to `designs/RowKraft/sim/runtime_model.py`; `designs/RowKraft/review/REVIEWS.md:27, 68` already note the move).
  2. `designs/d18650/review/README.md:1-11` omits `radio_noise_2026-12-11.md`, which is tracked in the same folder (`files.txt`).
  3. `common/enclosure/README.md:5-12` omits `switch_lever_height_2026-12-12.md` (tracked in the same folder), and `:12` states `"(pure Python, no packages, except photo_uniformity.py)"` while `:30` states `photo_brightness.py` also `"(needs numpy and Pillow)"`.
  4. `designs/d18650/sim/README.md:42` says `"all five light results files were run again (brightness, screens, range_levels, match_ntc; thermal does not use it)"` — states five, lists four.
- **Which side is right and why:** The tracked filesystem (`files.txt`) and the specific per-script note at `common/enclosure/README.md:30` are right.
- **Recommendation:** Add a parenthetical note on the moved path in `review_2026-12-12.md:22`, add the two omitted files to their index READMEs, fix `common/enclosure/README.md:12` to include `photo_brightness.py`, and change `"five"` to `"four"` in `designs/d18650/sim/README.md:42`.

---

#### AG-73 — Stale `updated:` front matter, simulation last-run dates, and `1.09` vs `1.08` ratio in review summaries
- **Severity:** Low
- **Side A (stale dates & figure):**
  - `common/SharedReviewSummary.md:4` — `updated: 2026-12-11`, despite 2026-12-12 (`CS-3`, `CM-6`) and 2026-12-13 (`AG-45` to `AG-51`) entries in `:35, 44-47`.
  - `designs/d18650/review/REVIEWS.md:4` (`updated: 2026-12-11`), `:17` (`State on 2026-12-10`), and Appendix Simulations table `:157, 160, 162, 163` (`Last run: 2026-12-11` for `paths.py`, `thermal.py`, `range_levels.py`, `match_ntc.py`), plus `:162` (`"1.09 with the jumper"`).
- **Side B (actual commit dates & current JSON):**
  - `git_log.txt` — `aec3533`, `147b109`, `0d5a0d4` reran `paths.py`, `thermal.py`, `range_levels.py`, and `match_ntc.py` on **2026-12-13** (after the measured tube diameter, opaque cap, and `DL-28` QR-code via removals).
  - `designs/d18650/sim/results_range_levels.json:332` and `designs/d18650/report/section.md:148` — green-over-red dead ahead at 25 °C with the 8-hour jumper is **`1.08`** (not `1.09`).
- **Which side is right and why:** The git log, `results_range_levels.json:332`, and `section.md:148` are right.
- **Recommendation:** Update the `updated:` dates, `State on` heading, `Last run` dates, and `1.09` → `1.08` in `common/SharedReviewSummary.md` and `designs/d18650/review/REVIEWS.md`, then regenerate the PDFs with `python report/review_summary.py`.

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

<a id="2026-12-10-d18650-final-review-before-the-prototype-order"></a>

## 2026-12-10: d18650 final review before the prototype order (AG-31 to AG-44)

**Reviewed working tree:** `C:\Users\Jim\repos\rowing_lights`
- **Commit (`HEAD`):** `99999e4d6d6f78f51241290e42c85685068abe90` (`99999e4`, `main`)
- **Working tree (`git status --short`) before this edit:**
  - `M README.md`
  - `M common/antigravity_review.md`
  - `M common/antigravity_review_response.md`
  - `M designs/d18650/combined/kicad/boatlight.kicad_pro` (diff checked: only `last_paths.netlist` changed)
- **Method:** Independent Step 1 audit (`kicad-cli` ERC/DRC/Gerber export, KiCad Python PCB/BOM/CPL/clearance scripts, direct Gerber/Excellon inspection, and ngspice simulations run on a copy in a temp folder) completed and saved before opening any `REVIEWS.md`, `review/` folder, or `antigravity_review*.md`. Step 2 then cross-checked every finding, every `Fixed`/`Done` claim, and every open item against all prior review documents.

---

### 1. Verdict

**Verdict: Order after listed fixes** (the files in `designs/d18650/combined/fab/jlcpcb` are **not** ready to order as they are).

**Main reasons:**
1. **The late USB-C socket change (`DA-26` / `DL-21`, Amphenol `12401598E4#2A`, `C3197666`) was never pre-fab reviewed and introduced three manufacturing blockers plus a jumper clash.** Both `prefab_review_2026-12-10.md` and `AG-1`–`AG-30` reviewed the earlier SHOU HAN socket. The new Amphenol footprint leaves **`0.100 mm` white solder-mask dams** on 0.5 mm hidden Row B pads (`< 0.130 mm` JLCPCB white-mask minimum, contradicting `DF-4` marked `Fixed`), puts a **`0.65 × 0.95 mm` NPTH locating slot** (`< 1.0 mm` JLCPCB minimum NPTH slot width) and a `0.15 mm` rear shell annular ring in the drill files, creates an **unconfirmed two-sided reflow/stencil conflict** between `J1`/`J2`'s `0.50 mm` protruding shell legs on B.Cu and the `14.9 mm` `BT1` cell holder on F.Cu (with `DF-6` unpriced and `DF-7` unwritten), and leaves only **`0.18 mm` lateral clearance** between a `J3` `4HR` jumper cap and `J1`'s hand-soldered rear shell pad.
2. **Two circuit/safety flaws from late changes (`DA-18`, `DO-14`) should be fixed while regenerating the Gerbers.** Adding `R41 + D36` (`DA-18`) broke the reverse-polarity isolation protecting `U9` (`SSP61CN3002MR`), driving `U9.VIN` to `-4.01 V` (`-0.56 V` @ `0.34 mA` clamped while `VOUT = +4.20 V` with USB — latch-up risk), and `DO-14` wired un-resisted live `VBAT` (`J4.1`) and `VLED` (`J3.1`) `2.0 mm` from `GND` on open header pins inside an unsealed marine tube.
3. **The rest of the electrical and layout core is sound for a prototype.** ERC, DRC, schematic parity, Gerber-to-PCB parity, BOM-to-board parity, and CPL rotation families are all clean. The known requirement shortfalls (4.7 h nav runtime, unmeasured tube wall / `2 nm` red intensity, unscreened sector cut-offs, unselected green wavelength bin, `43 °C` hot-case thermal margin, `3.0 V` driver floor) are appropriate to settle by building and measuring these prototype boards once the blockers above are fixed.

---

### 2. Must do before ordering

#### Board, Gerber, and BOM fixes (before uploading to JLCPCB)

1. **Restore `J1`/`J2` white solder-mask dams (`AG-31`, Blocker):**
   - Set `solder_mask_margin = 0` on the `J1` and `J2` footprints (matching `U6`), increasing their white solder-mask dams from `0.100 mm` to `0.200 mm` (above JLCPCB's `0.130 mm` minimum).
   - Strongly consider changing the JLCPCB surface finish from **LeadFree HASL** to **ENIG** for coplanarity on the hidden 0.5 mm Row B USB-C pads and `U6` (VSSOP-8).
2. **Fix `J1`/`J2` NPTH locating slots and rear shell annular ring (`AG-32`, Blocker):**
   - Replace the `0.65 × 0.95 mm` oval NPTH slot in `USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` (lines 236–242) with a round NPTH drill sized to clear the Amphenol locating peg per drawing `C12401598` rev 4 (typically `0.70–0.80 mm` round drill), **or** obtain explicit JLCPCB CAM confirmation that a `0.65 × 0.95 mm` NPTH `G85` slot will be milled unplated without an engineering hold.
   - Increase `J1`/`J2` rear PTH shell pad Y size from `1.40 mm` to `1.50 mm` (giving a `0.20 mm` annular ring instead of `0.15 mm`, verifying clearance to Row B pads at `y = -3.32 mm`), or confirm `0.15 mm` ring acceptability with JLCPCB.
3. **Relocate `J3` clear of `J1`'s rear shell leg and NPTH peg (`AG-35`, Major):**
   - Shift `J3` left by `1.5–2.0 mm` (or move `J3` and `J4` clear of `J1`/`J2`'s rear shell legs) so a `4.0 × 3.5 mm` 2.0 mm jumper cap installed on `4HR` (pins 1–2) clears `J1`'s hand-soldered rear shell pad and locating peg by `>= 1.5 mm` (currently `0.18 mm` lateral to the solder pad and `0.00 mm` over the NPTH slot).
4. **Fix `U9` reverse-polarity negative bias (`AG-34`, Major) and add jumper series resistors (`AG-36`, Major) while spinning the board:**
   - **Move `R24.1` from `BAT_RAW` to `VBAT`** (one net change; adds only `~40–50 mV` `Q2` drop at `0.7 A`, inside `U9`'s `±60 mV` tolerance, and eliminates negative voltage on `U9.VIN` in every reversed-cell state).
   - **Add two `470 Ω` 0805 resistors (`C17710`, already on the BOM — zero new feeders)** in series with `J4.1` (`VBAT -> 470 Ω -> J4.1`) and `J3.1` (`VLED -> 470 Ω -> J3.1`). This caps dead shorts and saltwater faults to `< 9 mA` while still pulling `MODE_SEL`/`BRIGHT_EN` decisively HIGH against a `1 kΩ` saltwater film.
   - *(Recommended low-effort cleanups in the same spin: merge the 3 `C2827313` rows in `bom.csv` into 1 row [`AG-44`], pull `FID2`/`FID4` inward from `y = 1.5 mm` to `>= 3.85 mm` from the top edge and `FID2` inside `x <= 51.8 mm` [`AG-43`], and if adding one Basic part is acceptable, change `D36` from `DSK16` to a low-leakage silicon diode such as `1N4148W` / `BAV199` [`AG-37`].)*
5. **Regenerate and re-verify order files:**
   - Refill zones, run `kicad-cli` ERC (`0` errors) and DRC with `--schematic-parity` (`0` errors, `0` warnings, `0` unconnected, `0` parity), regenerate `gerbers.zip` (using `--use-drill-file-origin` and `--drill-origin plot`), `netlist.md`, `schematic.png`, `netlabels.png`, and board renders.
   - Update only the moved rows in `cpl.csv` (never re-export the whole file from KiCad) and re-verify `J1`/`J2` (`180°`, `Y -6.33`) and any moved parts in JLCPCB's 2D/3D placement preview.

#### Mandatory JLCPCB questions, order notes, and separate purchases

6. **Confirm two-sided assembly sequence, `BT1` handling, and `DF-6` pricing with JLCPCB (`AG-33`, Blocker):**
   - Ask JLCPCB engineering before placing the order:
     > *"This 2-sided PCBA has `J1`/`J2` (`C3197666`, 24-pin 0.5 mm SMD with four 2.10 mm THT shell legs) on the Bottom side and `BT1` (`C2988620`, 14.9 mm SMD 18650 cell holder) on the Top side. Please confirm: (1) your reflow order so `J1`/`J2`'s protruding 0.5 mm legs do not interfere with Top-side stencil printing and `BT1` does not detach during Bottom-side reflow; (2) whether `BT1` requires glue, a carrier, or hand soldering and any added fee; and (3) the confirmed fee to hand-solder all 8 protruding `J1`/`J2` shell legs from the Top side (`F.Cu`) to fill the PTH slots."*
7. **Attach the red-LED polarity note (`DF-7`, Blocker if omitted):**
   - Include this exact assembly note on the order:
     > *"For `D4`–`D17`, `D31`, and `D33` (`C2827313`, 2835 red LED), the package chamfer/corner mark is the **ANODE** (opposite standard 2835). The PCB silkscreen dot marks the **CATHODE**. Our CPL rotations have been verified against the JLCPCB preview — do NOT rotate these parts."*
8. **Verify every BOM row is ticked during upload (`AG-44`):**
   - Ensure all **124 parts** are enabled before checkout. (If `C2827313` stays split into 3 BOM rows, 5 rows default to unticked / qty 0: `BT1`, `J1`/`J2`, and all three `C2827313` rows.)
9. **Check the real tube bore (`CS-3`) and order accessories (`BO-2`):**
   - Measure the real RowKraft tube inner diameter before ordering if you want mechanical certainty (`>= 53.6 mm` for the cell, `55.0 mm` assumed).
   - Order **2.0 mm open jumper caps** (e.g., `C5664`, at least 2 per board plus spares) and **unprotected flat-top Panasonic/Sanyo NCR18650GA cells** separately so the boards can be configured and tested on arrival.

---

### 3. All findings (AG-31 to AG-44)

*(Severity: **Blocker** = unsafe, won't work, or will be built wrong; **Major** = misses a requirement or likely to fail in use; **Minor** = worth fixing, doesn't hold the order. All 14 Step 1 findings are preserved in order of severity; the Step 1 `U1` `D1`/`D2` polarity half of `AG-40` is explicitly marked **Withdrawn** after Step 2 verification.)*

#### Blockers

##### AG-31 — `J1`/`J2` white solder-mask dam is `0.100 mm` (`< 0.130 mm` JLCPCB white-mask minimum), risking un-reworkable bridges on hidden Row B pads
- **Severity:** Blocker | **Status:** Confirmed | **Prior review:** `new; contradicts DF-4 (marked Fixed)`
- **Finding:** `J1` and `J2` (`Amphenol 12401598E4#2A`, `C3197666`) have `0.100 mm` white solder-mask dams between all 12 pads in Row A and hidden Row B, violating JLCPCB's `0.130 mm` white solder-mask dam minimum.
- **Evidence:**
  - `designs/d18650/combined/kicad/bow_light_fp.pretty/USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` defines signal pads `0.30 mm` wide on `0.50 mm` pitch (`0.200 mm` copper gap) with no local `solder_mask_margin`, inheriting the board default `pad_to_mask_clearance = 0.050 mm` per side.
  - Verified directly in `designs/d18650/combined/fab/jlcpcb/gerbers.zip` (`boatlight-B_Mask.gbr`): macro `%ADD14` (`J1`/`J2` signal pads) is a rounded rectangle with corner radius `0.125 mm` and box `[-0.075..+0.075] mm` = **`0.400 mm` total mask opening width** (`0.500 - 0.400 = 0.100 mm` mask dam). By contrast, `U6` (`%ADD31`, `solder_mask_margin = 0`) plots `0.350 mm` wide on `0.500 mm` pitch = `0.150 mm` dam.
  - JLCPCB strips white solder-mask dams `< 0.130 mm` to a gang opening across the whole row. With lead-free HASL and Row B hidden underneath the metal USB-C body (`VBUS`, `CC1`/`CC2`, `GND`, `D+`/`D-` adjacent), solder bridges on Row B cannot be visually inspected or touched with an iron.
  - Conditions under which it fails: standard JLCPCB white-mask CAM processing + lead-free HASL + SMD reflow of `J1`/`J2`.
- **Suggested fix:** Set `solder_mask_margin = 0` on `J1` and `J2` footprints (`0.200 mm` dam) and regenerate `gerbers.zip`. Consider upgrading finish from LeadFree HASL to ENIG.

##### AG-32 — `J1`/`J2` non-plated locating slot (`0.65 × 0.95 mm`) is below JLCPCB's `1.0 mm` minimum NPTH slot width, and rear PTH shell slot annular ring is `0.15 mm`
- **Severity:** Blocker | **Status:** Confirmed | **Prior review:** `new`
- **Finding:** `J1` and `J2` each use a `0.65 × 0.95 mm` milled non-plated slot (`G85`) that violates JLCPCB's `1.0 mm` minimum NPTH slot width, and their rear PTH shell slots have only a `0.15 mm` annular ring in Y (below the `0.18 mm` JLCPCB limit cited in `prefab_review_2026-12-10.md`).
- **Evidence:**
  - `designs/d18650/combined/fab/jlcpcb/gerbers.zip` (`boatlight-NPTH.drl`, lines 22–25): `T1C0.650`, `X35.75Y-9.59G85X36.05Y-9.59` (`J2`) and `X48.95Y-9.59G85X49.25Y-9.59` (`J1`), matching `USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` lines 236–242 (`size 0.95 0.65`, `drill oval 0.95 0.65`). JLCPCB's published capability lists `1.0 mm` minimum NPTH slot width (`0.5 mm` is for PTH slots).
  - `USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` lines 420–437: rear shield PTH pads `S1` are `0.90 × 1.40 mm` copper over `0.50 × 1.10 mm` oval drill = `(1.40 - 1.10) / 2 = 0.150 mm` annular ring in Y (vs `0.18 mm` JLCPCB limit quoted in `prefab_review_2026-12-10.md` line 131; front shield pads are `1.10 × 2.15 mm` over `0.60 × 1.70 mm` = `0.225 mm` Y ring).
  - Conditions under which it fails: JLCPCB CAM review (EQ hold, unintended plating of the NPTH slot, oversized milling into adjacent copper, or drill breakout on the rear shell slot).
- **Suggested fix:** Change the oval NPTH pad to a round NPTH hole sized to clear the Amphenol locating peg (verify peg diameter on Amphenol drawing `C12401598` rev 4, typically `0.70–0.80 mm` round drill). Increase rear shell pad Y from `1.40` to `1.50 mm` (`0.20 mm` ring, verifying clearance to Row B pads at `y = -3.32 mm`), or obtain explicit JLCPCB CAM sign-off.

##### AG-33 — Two-sided reflow and stencil conflict between `J1`/`J2` (`2.10 mm` protruding shell legs on B.Cu) and `BT1` (`14.9 mm` SMD holder on F.Cu), plus unfinished order notes (`DF-6`, `DF-7`)
- **Severity:** Blocker | **Status:** Confirmed | **Prior review:** `new (reflow/stencil conflict); known (DF-6, DF-7)`
- **Finding:** Reflowing either side first creates a stencil/fixturing conflict that is not resolved or priced in the current quote, and both mandatory factory notes (`DF-6` top-side shell-leg soldering and `DF-7` red-LED polarity) remain unconfirmed/unwritten.
- **Evidence:**
  - `designs/d18650/combined/fab/jlcpcb/quote.md` (lines 3–9, 13, 34): `$279.61` Standard 2-sided PCBA quote includes `BT1` (`C2988620`, `14.9 mm` tall SMD 18650 holder on F.Cu, flagged "difficult") and `J1`/`J2` (`C3197666`, 24 hidden-row 0.5 mm SMD pads + four `2.10 mm` THT shell legs on B.Cu), with `$0` fixture/glue/hand-soldering line item.
  - If B.Cu is reflowed first, `J1`/`J2`'s `2.10 mm` legs protrude `0.50 mm` above `F.Cu` (`2.10 - 1.60 = 0.50 mm`), preventing the F.Cu solder stencil from sitting flat on the board. If F.Cu is reflowed first, `BT1` hangs upside down during B.Cu printing and reflow (risking detachment/skew on its two SMD pads unless glued, palletized, or hand-soldered later).
  - `quote.md` lines 31–34 explicitly state `DF-6` hand soldering of the 8 shell legs is *"not confirmed"* and `DF-7` (red LED anode corner mark) is still open.
  - Conditions under which it fails: submitting the current cart/files without resolving the two-sided sequence, `BT1` retention, `DF-6` soldering, and `DF-7` polarity warning.
- **Suggested fix:** Confirm reflow order, `BT1` handling, and `DF-6` hand-soldering price with JLCPCB engineering before ordering, and attach the written `DF-7` polarity note.

---

#### Majors

##### AG-34 — Reversed cell drives `U9` (`SSP61CN3002MR`) `VIN` (`SUPV_VDD`) to `-4.01 V` (unclamped) or `-0.56 V` @ `0.34 mA` (clamped), violating `-0.3 V` abs max and risking CMOS latch-up with USB
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new; contradicts DA-18 & design.json L187`
- **Finding:** Adding `R41 (5.1 kΩ) + D36 (DSK16)` from `BAT_N` to `GND` in `DA-18` broke the reverse-polarity isolation that `design.json` L187 relied on to protect `U9`. A reversed 18650 cell pulls `SUPV_VDD` (`U9.2 VIN`) below `GND` to `-4.01 V` (if unclamped) or `-0.56 V` at `~0.34 mA` continuous substrate injection (if `U9` has an input ESD clamp) while USB simultaneously pulls `U9.1 VOUT` to `+4.20 V` via `R23 (100 kΩ)`.
- **Evidence:**
  - `designs/d18650/combined/kicad/netlist.md` (lines 173–175, 303–305, 354–356, 402–404): `BAT_RAW -> R24 (5.1 kΩ) -> SUPV_VDD (U9.2, C14 22 µF)`; `BAT_N -> R41 (5.1 kΩ) -> D36 (DSK16) -> GND`; `U9.1 (VOUT) -> R23 (100 kΩ) -> VBAT`.
  - `designs/d18650/design.json` line 187 still assumes *"with cell reversed, BAT_N is isolated from GND by U2's open FETs so no current returns to GND"*. `sim/revpol.py` (lines 61–62) modelled `R24` and `C14` on node `supv` but omitted `U9` and never checked `v(supv)`.
  - Verified by running a modified copy of `sim/revpol.py` in ngspice (scratch run, `4.2 V` reversed cell):
    - **No USB, unclamped `U9`:** `SUPV_VDD = -4.01 V`, `VBAT = -1.83 V` (`R26` pulls `VBAT` negative via `BAT_RAW`, ~`35 µA` clamped).
    - **With USB (`4.20 V` on `VBAT`), unclamped `U9`:** `SUPV_VDD = -3.69 V` steady (`-3.88 V` min).
    - **With `U9` input ESD clamp diode to `GND`:** `SUPV_VDD = -0.56 V` at `~0.34 mA` continuous into `U9`'s substrate while `U9.VOUT = +4.20 V` (USB connected). `SSP61CN3002MR` absolute maximum rating is `VIN >= -0.3 V`.
  - Conditions under which it fails: user inserts an 18650 cell backwards (especially while USB is plugged in, or while leaving it reversed). Because `U9` controls `PWR_CLR`, a latched or damaged `U9` can either permanently disable the board or silently defeat the `3.0 V` low-battery cutoff.
- **Suggested fix:** Move `R24.1` from `BAT_RAW` to `VBAT`. In normal operation `Q2` drops only `~40–50 mV` at `0.7 A` (inside `U9`'s `±60 mV` tolerance, shifting cutoff slightly upward from `3.00` to `~3.05 V`), and with a reversed cell `Q2` is OFF so `U9.VIN` never goes negative.

##### AG-35 — `J3` (`4HR` jumper cap) has only `0.18 mm` lateral clearance to `J1`'s hand-soldered rear shell pad (`GND`) and `0.00 mm` clearance across `J1`'s NPTH peg location
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new`
- **Finding:** Placing a standard 2.0 mm jumper cap on `J3` pins 1–2 (`4HR` — the default full-brightness and storage position) brings the cap body within `0.18 mm` of `J1`'s right rear PTH shell pad (`GND`), where a `0.50 mm` leg protrudes onto `F.Cu` and is meant to be hand-soldered (`DF-6`), and directly across the XY footprint of `J1`'s right NPTH locating slot.
- **Evidence:**
  - Verified via KiCad Python geometry audit of `designs/d18650/combined/kicad/boatlight.kicad_pcb` (in origin coordinates):
    - `J3` (`PinHeader_1x03_XKB_P2.00_RightAngle_SMD`, `F.Cu`) pins sit at `x = 44.00, 46.00, 48.00 mm` with pin tips at `y = 9.71 mm` (pointing toward the top edge, toward `J1`).
    - A typical `4.0 × 3.5 mm` 2.0 mm jumper cap seated on pins 1–2 (`x = 46, 48 mm`, `4HR`) occupies `x = 45.00..49.00 mm`, sliding in across `y = 6.21..9.71 mm`.
    - `J1` (`B.Cu`, `(45.50, 5.23)`) right rear PTH shell pad (`S1`, `0.90 × 1.40 mm`, `GND`) is centred at `(49.63, 8.33)`, with inner edges at **`x = 49.18 mm`** and `y = 7.63..9.03 mm` -> **`0.18 mm` lateral gap** to a hand-soldered fillet on a `0.50 mm` protruding leg.
    - `J1`'s right NPTH locating slot (`0.95 × 0.65 mm`) occupies **`x = 48.62..49.57 mm, y = 9.27..9.91 mm`** -> overlaps the cap slide-on zone (`0.00 mm` XY clearance; only clears if the plastic peg ends well below `F.Cu` inside the `1.6 mm` board).
    - For comparison, `J4` (`x = 30.3..34.3 mm`) has `0.68 mm` lateral clearance to `J2`'s rear shell pads (tight against a hand-soldered dome, though better than `J3`).
  - Conditions under which it fails: installing or removing the `4HR` jumper cap after `J1`'s shell legs are hand-soldered (`DF-6`); solder meniscus or a slightly wider (`4.2 mm`) cap blocks insertion or shorts exposed metal inside an open-top cap (`C5664`) to `GND`.
- **Suggested fix:** Shift `J3` left by `1.5–2.0 mm` (or relocate `J3`/`J4` further from `J1`/`J2`'s rear shell legs) before ordering.

##### AG-36 — Exposed un-resisted live `VBAT` on `J4.1` and `VLED` on `J3.1` (`2.0 mm` from `GND`) create a dead-short and 24/7 saltwater electrolysis hazard inside an unsealed tube
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new; contradicts DO-14 (marked Fixed)`
- **Finding:** `DO-14` wired `J4.1` straight to `VBAT` (always live 24/7 whenever a cell is installed) and `J3.1` straight to `VLED` with zero series resistance, `2.0 mm` away from pins pulled to `GND` in `STERN` (`J4.2`) and `8HR` (`J3.2`) modes.
- **Evidence:**
  - `designs/d18650/combined/kicad/netlist.md` lines 192–197, 448, 452: `J4.1 = VBAT`, `J4.2 = MODE_SEL`, `J4.3 = GND`; `J3.1 = VLED`, `J3.2 = BRIGHT_EN`, `J3.3 = GND`.
  - When a board is configured as `STERN` (`J4` cap on pins 2–3), `J4.1` (`VBAT`, `3.0–4.2 V` always-on, capable of `> 3 A` until `U2` overcurrent trips) stands exposed `2.0 mm` from the grounded metal spring inside the open-top `C5664` jumper cap on `J4.2`–`J4.3`.
  - In an unsealed marine tube after spray or capsize, saltwater across `2.0 mm` at `3.7–4.2 V` drives continuous electrochemical corrosion (`24/7` even while the light is OFF), rapidly eating the `J4.1` tin/gold pin and forming conductive dendrites. A metal tool, loose cap, or probe slipping across `J4.1`–`J4.2` (in STERN) or `J3.1`–`J3.2` (in 8HR while ON) dead-shorts the cell or `Q6`.
  - Conditions under which it fails: water ingress / condensation in the unsealed tube, or accidental bridging during bench testing or jumper swaps.
- **Suggested fix:** Insert a `470 Ω` 0805 resistor (`C17710`, existing BOM Basic part — no new feeder) in series with `J4.1` and another in series with `J3.1`. Short-circuit current drops from `> 3 A` to `< 9 mA`, while `470 Ω` against a `1 kΩ` saltwater film still holds `MODE_SEL` / `BRIGHT_EN` at `~68%` of rail (safely above `74HC14` `VT+` / `AO3400A` `Vgs(th)`). Apply conformal coating (`DO-15`) after bring-up.

##### AG-37 — `D36` (`DSK16`, 60 V 1 A Schottky) reverse leakage bypasses `U2` over-discharge cutoff and leaks forward around `U2` overcharge cutoff
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new; contradicts DA-18 1 µA assumption`
- **Finding:** `D36` (`DSK16`, `C8678`, 1 A 60 V Schottky) sits in series with `R41 (5.1 kΩ)` directly across `U2`'s protection MOSFETs (`BAT_N` to `GND`). Its warm reverse leakage is orders of magnitude larger than the `1 µA` assumed in `DA-18` and `sim/revpol.py`, defeating `U2`'s `1.5 µA` over-discharge power-down protection, and it conducts forward around `U2` during an overcharge cutoff.
- **Evidence:**
  - `designs/d18650/combined/kicad/netlist.md` lines 173–175, 354–356: `BAT_N -> R41 (5.1 kΩ) -> D36.1 (K) -> D36.2 (A) -> GND`.
  - `designs/d18650/sim/revpol.py` lines 17, 65 and `REVIEWS.md` `DA-18` assume `D36` reverse leakage is `1 µA` (`4 µA` total post-cutoff drain).
  - Standard `DSK16` (`SK16` / `SS16` SOD-123FL 60 V 1 A Schottky) datasheets specify **`IR max = 200 µA` at `25 °C` (`60 V`) and `20 mA` at `100 °C`** (rising roughly `2×` every `10 °C`). At `2.4 V` reverse bias after `U2` trips over-discharge, a `DSK16` leaks tens to hundreds of `µA` at `43–60 °C` (stored in a hot boathouse or car), draining an already-depleted cell toward `0 V` (copper dissolution / internal short hazard on recharge) far faster than `U2`'s `1.5 µA` spec.
  - Conversely, if `U2` opens its charge FET on an overcharge fault (`V_cell > 4.30 V`, charger still trying to push current), `BAT_N` falls below `GND` and forward-biases `D36` through `R41`, allowing `~40–90 µA` trickle current around `U2`. (Low enough not to cause immediate thermal runaway, but it defeats clean zero-current cutoff.)
  - Conditions under which it fails: a deeply discharged cell left installed in warm storage after `U2` trips (`2.4 V`).
- **Suggested fix:** Replace `D36` with a low-leakage silicon switching diode (`1N4148W` or `BAV199`, `IR < 25 nA` at `25 °C`, `< 5 µA` hot) on the next revision (note: slightly higher `Vf ≈ 0.7 V` still keeps `U2.VM` around `-0.8 V`, far inside `-6 V`). On the prototype, measure actual `D36` leakage at `2.4 V` (room temp and `50 °C`) and do not leave discharged cells stored in the holder.

##### AG-38 — USB hot-plug ringing exceeds `U1` `6.5 V / 10 µs` limit, and `D28`/`D29` (`SS54`) forward drop pushes `U1.VIN` to its `4.5 V` UVLO floor on weak USB ports
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `known (AG-5, DO-18) + new (SS54 UVLO margin)`
- **Finding:** `D30` (`SMF5.0A`, `VBR = 6.4–7.0 V`, `VC = 9.2 V`) clamps above `U1` (`IP2312U`) `6.5 V` absolute maximum `VIN`, allowing low-resistance USB cables to violate `U1`'s `10 µs` transient limit; simultaneously, `D28`/`D29` (`SS54`) drop `0.30–0.40 V` at `1.5 A`, leaving `U1.VIN` at `4.35–4.50 V` on `4.75–4.85 V` USB ports.
- **Evidence:**
  - Verified by running `designs/d18650/sim/hotplug.py` on the scratch copy: **7 of 36 cases exceed `6.5 V` for `> 10 µs`**, peaking at `6.96–7.46 V` for **`16–191 µs`** (including `5.00 V, 1.5 µH, 0.05 Ω`: `7.22 V` for `18 µs`, and `5.25 V, 2.0 µH, 0.05 Ω`: `7.36 V` for `27 µs`). A faulty `> 6.5 V` USB adapter destroys `U1` continuously.
  - **New finding (`SS54` UVLO margin):** `netlist.md` lines 149–157 routes `VBUS_J1`/`VBUS_J2` through `D28`/`D29` (`SS54`, `Vf ≈ 0.35–0.40 V` at `1.5 A`, plus `~35 mV` trace drop from `routing_2026-12-09.md` L113–116). On a compliant low-end `4.75 V` USB port (or `5.0 V` through a `0.15 Ω` cable under load = `4.78 V`), `U1.VIN` falls to `4.35–4.45 V`, right at `IP2312U`'s `4.5 V` minimum operating / input-voltage-loop floor, throttling charge current or causing hiccuping.
  - Conditions under which it fails: plugging a low-resistance cable/bank into `J1`/`J2`, using a `> 6.5 V` defective charger, or charging from a long cable / `4.75 V` USB port.
- **Suggested fix:** Acceptable to defer hardware change to Rev 2 if prototypes are tested with controlled supplies first, as decided in `DO-18`. On the bench, scope `TP3` (`VBUS`) on hot-plug and test charging at `4.75 V`, `5.00 V`, and `5.25 V`. For Rev 2, replace `D28`/`D29` + `D30` with a `>= 20 V`-rated OVP load switch or ideal-diode ORing controller.

##### AG-39 — Unmet or borderline system requirements (acceptable for prototype testing, not production)
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `known (AG-1, AG-2, AG-4, AG-6, AG-9, DO-1, DO-3, DO-7, DO-8, DO-11, DO-16, DL-15) + new (U9 +80 °C max rating)`
- **Finding:** Several top-level requirements are missed or borderline on paper, including one newly identified IC temperature limit (`U9` rated `+80 °C` max):
  1. **Nav runtime (`4.7 h` vs `6 h` target):** `design.json` / `results_range_levels.json` give `4.7 h` (`4.4–4.9 h`, `4.2 h` cold) at `2 nm` full brightness; `8.4 h` is only available via `J3` `8HR` (`1 nm`, boats `< 12 m`).
  2. **`2 nm` red intensity, sector cut-offs, and green wavelength bin:** Dead-ahead red (`3.61 cd` @ `25 °C`, `3.15 cd` @ `43 °C` on reference `T75 lobe 42` wall) misses `4.3 cd` (`5.4 cd` ISO 19009 lab); unscreened tube fails COLREG `1–3°` cut-offs (`1.74/2.31 cd` wrong-side at `-30°`, stern shines `6.3 cd` ahead; even a `40 mm` fin leaks `1.71/2.23 cd` at `-10°`); green `C17387904` spans `492–512.5 nm` unselected (failing `33 CFR 84.13` above `508–509 nm`).
  3. **Thermal limits on a `43 °C` night (including new `U9` `+80 °C` limit):** `results_thermal.json` shows the `43 °C` hot-case cell reaches **`60.8 °C`** (`> 60 °C` Panasonic discharge limit) and the hot-case board mean reaches **`71.4 °C`** (`94.7 °C` red LEDs). **`U9` (`SSP61CN3002MR`, `C2885732`) is rated `-40 °C` to `+80 °C` operating temperature** — leaving only `~8.6 °C` margin above board average (less when accounting for `AG-42`'s understated snubber heat). Charging throttles above `32.7 °C` in open air (`24.6 °C` in closed tube).
  4. **Driver `VIN` below rated `3.0 V` minimum (`DL-15`, `AG-9`):** At a `3.0 V` cell, `results_drivers.json` shows `VLED = 2.73 V` typical (`2.46 V` stacked worst case), below `TPS61165` `3.0 V` minimum operating spec and touching its `2.5 V` max UVLO (risking red blinking in the last ~12 minutes).
- **Suggested fix:** Do **not** hold the prototype order for these (building and measuring the real RowKraft tube and thermal rise is how to settle them), except note `U9`'s `+80 °C` rating during thermal testing and switch to a `+85 °C` / `+125 °C` supervisor on Rev 2 if board temperature near `U9` exceeds `70 °C` at `43 °C` ambient.

---

#### Minors

##### AG-40 — `U1` (`IP2312U_VSET`) `D1`/`D2` polarity (WITHDRAWN) and `D31` (`C2827313`) `VSET` interaction residual
- **Severity:** Minor | **Status:** Suspected (polarity half **Withdrawn**) | **Prior review:** `partially withdrawn (AG-3, DO-20); new residual (DA-24)`
- **Finding:**
  - **Withdrawn part (Step 1 Finding #7, polarity):** Step 1 flagged a suspected reversed-polarity risk on `D31` and `Q8`/`D32` because online `IP2312` schematics conflict on whether `D1`/`D2` source or sink current. **Withdrawn in Step 2:** `common/antigravity_review_response.md` (`AG-3`) and `REVIEWS.md` (`DO-20`) verified directly from the `IP2312U` V1.0 datasheet (Fig. 5) that `D1` and `D2` source current to LEDs grounded through resistors, matching the schematic.
  - **Retained residual (Suspected Minor):** `DA-24` subsequently changed `D31` from a small `3528` indicator LED (`C440441`) to the `150 mA` power red LED `C2827313`. A larger-area AlGaInP die has a lower microamp-level forward voltage (`~1.4–1.5 V` at tens of `µA`, dropping further warm). Because `U1` Pin 1 (`D1/VSET`) probes the pin at startup to select charge termination (`NC = 4.20 V`, `43 kΩ = 4.30 V`, `75/100 kΩ = 4.35/4.40 V`), `D31` conducting during the `VSET` probe could theoretically shift termination above `4.20 V`.
  - **What settles it:** Reading the `VSET` probe voltage/current spec in the `C605432` PDF (not downloaded here) and measuring `VBAT` at end-of-charge on the first board (`4.20 V ± 1%`).
- **Suggested fix:** Keep as-is for the prototype, but **must** verify `4.20 V` CV termination on a bench supply / monitored cell before any unattended charging (Step 6 of test plan).

##### AG-41 — Four open vias inside `BT1.1` SMD pad, and zero thermal vias under `U1` exposed ground pad (`pad 9`)
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (DL-8, DL-9, O6) + new (U1 thermal vias)`
- **Finding:** `BT1.1` (the mechanically stressed positive cell-holder pad) has four open `0.3/0.6 mm` vias directly inside its solder pad, while `U1` (`IP2312U`, ESOP-8, `~0.6–0.9 W` at `1.5 A` charging) has zero thermal vias under its `2.4 × 3.2 mm` exposed ground pad (`pad 9`) and no `GND` via within `1.5 mm`.
- **Evidence:**
  - Verified via KiCad Python audit of `boatlight.kicad_pcb`:
    - `BT1.1` contains 4 vias on `BAT_RAW`: `(40.35, 27.35)`, `(41.95, 28.15)`, `(41.72, 26.73)`, `(41.22, 27.60)` (intentional per `DL-8`/`DL-9`, but open vias in SMD pads wick solder and risk voiding under a cantilevered holder tab).
    - `U1` pad 9 (`B.Cu`, `2.4 × 3.2 mm`) has `0` vias inside it; the nearest `GND` via is `> 1.5 mm` away, limiting heat spreading from `U1` to `F.Cu` during `1.5 A` charging (making `U1` and nearby `TH1` run warmer on `B.Cu`).
- **Suggested fix:** Acceptable for the prototype (standard JLCPCB tenting partially mitigates `BT1.1` wicking, and `U1` still ties to `B.Cu` ground pour). On Rev 2, move the `BT1.1` vias just outside the pad (or specify resin-plugged vias) and add 4–6 thermal vias on `U1` pad 9 (or a ring immediately adjacent if avoiding via-in-pad).

##### AG-42 — Simulation discrepancies (`thermal.py` 2× snubber-loss bug and `R36` charging bug), snubber first-spike increase, and `R12`/`R13` single-string-open overload
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (DL-4 snubber peak) + new (thermal.py bugs, R12/R13 fault power)`
- **Finding:** Three small calculation/fault-mode gaps in the simulation and ballast sizing:
  1. **`thermal.py` understates snubber power by 2× and mis-assigns `R36`:** `designs/d18650/sim/thermal.py` lines 56–57 compute snubber dissipation as `0.5 * 220e-12 * V^2 * 1.2e6` (`23 mW` + `21 mW` = `44 mW`), missing the factor of `2` for charge + discharge per switching cycle (`C V^2 f = 46 + 43 = 89 mW`, which `routing_2026-12-09.md` line 93 calculated correctly). Also `thermal.py` line 67 adds `R36 = 0.04 W` during **charging**, when `D32` ("charge complete") is OFF (`D31` + `R6` is what dissipates `~10 mW` during charging).
  2. **Routed snubbers worsen initial SW peak (already documented in `routing_2026-12-09.md` L104):** `results_ringing.json` shows `R34/C25` (`23 nH` loop) raises U3's initial SW peak from `13.8 V` to `16.4 V` (pessimistic `16.6 -> 17.8 V`) and `R35/C26` (`18 nH` loop) raises U4's from `16.2 V` to `16.5 V`, while burning `~89 mW` (~`3.5%` of nav runtime), in exchange for damping the `20 ns` tail (`3.6 -> 0.9 V`).
  3. **`R12`/`R13` (`10 Ω` 0805) exceed derated power if one red string opens:** `netlist.md` lines 270–275 place `R12` and `R13` (`0805`, `125 mW` rated at `70 °C`, derated to `~103 mW` at `85 °C`) as string ballasts. If one red string fails open, `U3` pushes all `111–112 mA` through the surviving string, dissipating `0.112^2 × 10 = 125.4 mW` in its ballast resistor (`~122%` of `85 °C` derated rating).
- **Suggested fix:** Fix the two lines in `thermal.py` when rerunning thermal models; test marine VHF Ch 16 with and without `R34/C25/R35/C26` populated (DNP them if not needed to recover `~3.5%` runtime); optionally upgrade `R12`/`R13` to `1/4 W` 0805 on Rev 2.

##### AG-43 — `B.Silkscreen` text overlaps, `FID2`/`FID4` only `1.50 mm` from top board edge, and `R36` edge-keepout violation from `4×470 Ω` `D32` ballast overkill
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (DL-17, AG-12) + new (B.Silkscreen overlaps, FID2/FID4 edge clearance)`
- **Finding:**
  1. **`B.Silkscreen` overlaps:** Verified in `boatlight.kicad_pcb` and `boatlight_port.png`: `J2`, `R3`, and `R4` overlap the `'Port 625-632 nm'` board label on `B.Silkscreen`, and reference designators `R7`, `R36`, `R37`, `R38`, and `R40` sit over copper pads (so JLCPCB will clip them in silkscreen cleanup).
  2. **Fiducials near board edge:** `FID2` `(52.3, 1.5)` (`F.Cu`) and `FID4` `(6.1, 1.5)` (`B.Cu`) have centres `1.50 mm` from the `y = 0` top board edge (`2.0 mm` mask opening -> `0.50 mm` mask-to-edge clearance, well below JLCPCB's recommended `>= 3.85 mm` fiducial-to-edge clearance for conveyor rails). `FID2` at `x = 52.3 mm` also sits outside the `x <= 51.8 mm` rear edge zone (`DL-22`).
  3. **`R36` edge-keepout violation (`x = 3.77 mm`):** `R36`–`R38` were added in parallel with `R7` (`4 × 470 Ω = 117.5 Ω`, `DA-12`) solely to drive indicator LED `D32` (`C440440`) at `~16 mA`, pushing `R36` `1.03 mm` into the `4 mm` front edge zone. A single `470 Ω` resistor drives `D32` at `~4.3 mA` (`~300 mcd`), which is already brighter than `D31` and removes three resistors plus the keepout violation.
- **Suggested fix:** Move `FID2`/`FID4` inward (e.g. `y >= 4.0 mm`, `FID2 x <= 51.0 mm`) if convenient during the `AG-31`/`AG-32`/`AG-35` board update; tidy `B.Silkscreen` and drop `R36`–`R38` on Rev 2.

##### AG-44 — `bom.csv` splits `C2827313` across three rows (5 rows unticked by default on upload) and omits 2.0 mm jumper caps
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (quote.md, BO-2)`
- **Finding:** `designs/d18650/combined/fab/jlcpcb/bom.csv` lists `C2827313` on three separate lines (`D4–D17`, `D31`, `D33` at lines 10, 14, 16), causing JLCPCB's BOM parser to flag duplicate LCSC numbers and leave all three rows unticked (`qty 0`) alongside `BT1` and `J1`/`J2` (5 unticked rows total — easy to miss on upload). Also, the required 2.0 mm open jumper caps (`C5664`, two per board) are not supplied by JLCPCB (`quote.md`) and must be bought separately before bring-up.
- **Suggested fix:** Merge `D4–D17, D31, D33` onto one `C2827313` row in `bom.csv` (leaving only `BT1` and `J1`/`J2` to manually tick) and order `C5664` caps + `NCR18650GA` cells ahead of board delivery.

---

### 4. Earlier conclusions disagreed with

#### Key disagreements with earlier reviews

1. **`DF-4` (`designs/d18650/review/REVIEWS.md`, line 90, marked `Fixed`) — FALSE after `DA-26`:**
   `DF-4` still claims *"J1/J2 dams are 0.20 mm."* That held for the old SHOU HAN socket, **not** for the Amphenol `12401598E4#2A` swapped in under `DA-26` / `DL-21`. Direct inspection of `boatlight-B_Mask.gbr` (`%ADD14`) confirms `0.400 mm` openings on `0.500 mm` pitch = **`0.100 mm` white solder-mask dams** (`AG-31`).
2. **`prefab_review_2026-12-10.md` and `common/antigravity_review_response.md` ("No fault that stops an order") — STALE after `DA-26` / `DL-21`:**
   Both reviews predated the 2026-12-10 evening Amphenol USB-C change and therefore missed all four defects it introduced: `AG-31` (`0.100 mm` white mask dam), `AG-32` (`0.65 × 0.95 mm` NPTH slot `< 1.0 mm` and `0.15 mm` rear shell ring), `AG-33` (two-sided stencil/reflow conflict between `0.50 mm` protruding shell legs on B.Cu and `BT1` on F.Cu), and `AG-35` (`0.18 mm` clearance between `J3` `4HR` cap and `J1` rear shell pad).
3. **`DA-18` (`REVIEWS.md`, line 44, marked `Fixed`) and `design.json` line 187 — INCOMPLETE:**
   `DA-18` correctly protected `U2.VM`, but adding `R41 + D36` from `BAT_N` to `GND` invalidated `design.json` L187's assumption that `U9` stays isolated when a cell is reversed (`AG-34`: `SUPV_VDD = -4.01 V` unclamped / `-0.56 V` @ `0.34 mA` clamped while `U9.VOUT = +4.20 V` with USB). Additionally, `DA-18`'s `1 µA` leakage assumption for `D36` (`DSK16` 60 V 1 A Schottky) is unrealistic when warm (`AG-37`).
4. **`DO-14` (`REVIEWS.md`, line 113, marked `Fixed`) — TRADES A LOGIC GLITCH FOR A SHORT-CIRCUIT / CORROSION HAZARD:**
   Tying `J4.1` straight to `VBAT` and `J3.1` straight to `VLED` prevents saltwater from flipping `BOW` to `STERN` when the cap is on pins 1–2, but leaves an un-resisted `> 3 A` live `VBAT` pin exposed `2.0 mm` from `GND` 24/7 whenever the board is set to `STERN` (`AG-36`). Adding `470 Ω` series resistors on `J4.1` and `J3.1` gets the water immunity without the short-circuit or 24/7 electrolysis hazard.
5. **`DO-8` (`REVIEWS.md`, line 107, `Decided`) and `thermal.py` — SLIGHTLY OPTIMISTIC ON HOT-CASE LIMITS:**
   `thermal.py` omits `~44 mW` of boost snubber dissipation (`0.5 C V^2 f` instead of `C V^2 f`, `AG-42`), the `43 °C` hot-case cell already reaches `60.8 °C` (`> 60 °C`), and `DO-8` did not check `U9`'s `+80 °C` max operating temperature against the `71.4 °C` hot-case board mean (`AG-39`).
6. **`BO-2` / `DF-3` (`REVIEWS.md`, lines 89, 125) — UNDERSTATES TWO-SIDED PCBA PROCESS RISK:**
   Treating `DF-6` as a simple `$5` hand-solder note misses the stencil interference on `F.Cu` if `B.Cu` is reflowed first, and the `BT1` gravity/reflow retention issue if `F.Cu` is reflowed first (`AG-33`).
7. **`DA-12` (`R7` + `R36`–`R38` = 4× `470 Ω` for `D32`) — UNNECESSARY:**
   Four parallel resistors to keep `D32` at `~16 mA` forced `R36` into the `4 mm` edge keepout (`x = 3.77 mm`, `AG-43`); one `470 Ω` (`4.3 mA`, `~300 mcd`) is plenty for an indoor charge-complete LED.

#### Audit of `Fixed` / `Done` items in `designs/d18650/review/REVIEWS.md`

| ID(s) | Marked | Verified in current files? | Notes |
| --- | --- | --- | --- |
| `DF-4` | Fixed | **NO — Broken by `DA-26`** | `U6` is `0.150 mm` (OK), but `J1`/`J2` are now **`0.100 mm`** (`boatlight-B_Mask.gbr` `%ADD14`, `AG-31`). |
| `DA-18` | Fixed | **Partially — Side effects missed** | `Q3` source on `WRONG_POL_A` and `R41+D36` are present and protect `U2.VM`, but break `U9` reverse-bias protection (`AG-34`) and add warm Schottky leakage (`AG-37`). |
| `DO-14` | Fixed | **Partially — Unsafe as wired** | `J4.1=VBAT`, `J3.1=VLED` are present, but un-resisted (`AG-36`). |
| `DL-21`, `DL-22` | Done | **Present, but introduced defects** | Amphenol sockets and renamed labels (`BOW`, `4HR`) are in PCB/Gerbers, but caused `AG-31`, `AG-32`, `AG-33`, `AG-35`, and put `FID2` at `(52.3, 1.5)` (`AG-43`). |
| `DA-12`..`DA-17`, `DA-19`..`DA-25` | Done / Fixed | **Yes** | Verified in `netlist.md`, `bom.csv`, and PCB (`R17=7.5 Ω`, `J3`/`J4` headers, `Q9`/`Q10`, `U5` Schmitt buffers, `R39`/`R40`, `R8`/`R11` moved, `C2827313` on `D31`/`D33`, `C98190`, `C347475`). |
| `DL-1`..`DL-20` | Done / Fixed | **Yes** | Verified: `0` ERC, `0` DRC, `0` parity, `200` vias, only `BT1.1` (and `TP2`) have in-pad vias (`DL-9`), `C21` turned `180°` (`DL-18`), `C8` GND via added (`DL-19`), `J3`/`J4` labels resized (`DL-20`). |
| `DF-1`, `DF-2`, `DF-3`, `DF-8` | Fixed / Done | **Yes** | `cpl.csv` matches PCB positions & consistent rotation families; `J1`/`J2` at `180°`, `Y -6.33`; all 12 files in `gerbers.zip` match current PCB. |
| `DO-7`, `DO-13`, `DO-20` | Done | **Yes** | `DO-20` confirmed `D1`/`D2` sourcing in `IP2312U` V1.0 Fig. 5 (test `DA-24` `D31`/`VSET` residual on bench, `AG-40`). |

#### Triage of all Open / Optional items (`designs/d18650/review/REVIEWS.md` & `common/REVIEWS.md`)

| ID | Item | Triage | Reason |
| --- | --- | --- | --- |
| `DF-6` | Hand-solder `J1`/`J2` shell legs from `F.Cu` | **Must settle before ordering** | Coupled with `AG-33` two-sided reflow/stencil sequence and unconfirmed cost. |
| `DF-7` | Red LED (`C2827313`) anode corner-mark note | **Must settle before ordering** | Without it, JLCPCB may rotate 14 red LEDs `180°` on assembly. |
| `BO-2` | Prototype order checklist (`DF-6`, `DF-7`, jumper caps, cells, bore check) | **Must settle before ordering** | Add `AG-31`, `AG-32`, `AG-33`, `AG-34`, `AG-35`, `AG-36` fixes; order `C5664` caps and `NCR18650GA` cells separately. |
| `CS-3` | Measure real RowKraft beacon (bore first; optics/wall on bench) | **Bore before ordering (recommended); optics can wait** | Confirming bore `>= 55 mm` (or `>= 53.6 mm` min) takes 2 minutes and avoids mechanical scrap; optical wall tests require or pair with the prototype. |
| `DO-1` | Nav runtime `4.7 h` vs `6 h` | **Can wait for prototype** | No 18650 reaches `14.8 Wh`; measure real current and decide if `4.7 h` (`2 nm`) / `8.4 h` (`1 nm`) is acceptable or if a larger cell is needed for Rev 2. |
| `DO-3` | Tube wall transmission / `2 nm` red | **Can wait for prototype** | Needs real tube + lit board (`enclosure_test_plan.md`). |
| `DO-5`, `BO-3` | First-board bench checks | **Can wait for prototype** | Executed via Section 5 test plan below. |
| `DO-11`, `DO-16` | ISO 19009 / ABYC C-5 & sector cut-offs | **Can wait for prototype** | Enclosure/screen problem; test tape + fin on the real tube with prototype boards. |
| `DO-12` | Shorter sealed switch (`SKRAAME010`, `C139788`) | **Can wait for prototype** | Same pads (`<= 0.05 mm`); evaluate `KSC641` dry-switching (`40 µA` vs `1 mA` min) and height on prototype first. |
| `DO-15` | Conformal coating (`Optional`) | **Can wait until after bring-up** | Hand-coat after bench testing (masking `J1`/`J2`/`J3`/`J4`/`SW1`/`BT1`/`TP1`–`TP4`) rather than paying `$38.07` + `17 mm` JLCPCB keepouts on untested prototypes. |
| `DO-18` | USB hot-plug ringing (`TP3`) | **Can wait for prototype** | Measure `TP3` on bench first (Step 5) before redesigning front-end OVP for Rev 2. |
| `DO-19` | Green LED chromaticity bin (`492–512.5 nm`) | **Can wait for prototype** | Measure delivered lot with Opple Light Master; specify tight bin outside JLCPCB for production if needed. |
| `CM-6` | Tariff rate (`37.5%` assumed) | **Can wait for prototype** | Commercial cost item; verify actual duty paid on this prototype shipment. |

---

### 5. First power-up and test plan

Follow these steps **in order** on **Board #1** before fitting a real 18650 cell or leaving any board unattended. Use a current-limited bench power supply (PSU), a DMM, a `>= 100 MHz` oscilloscope with a short ground spring, an IR camera or thermocouple, and an Opple Light Master (for Step 9). Keep **Board #10** (or a single designated board) for Step 10's destructive/stress reverse-polarity check.

| Step | Test & setup | Expected value | Pass limit |
| --- | --- | --- | --- |
| **0. Cold visual & continuity check (NO POWER)** | Inspect `J1`/`J2` Row A pads, rear shell legs (`F.Cu` solder fill), `D4`–`D17`/`D31`/`D33` chamfered corner = anode (opposite silk dot), `U1`–`U9` pin-1 dots, `BT1` solder joints. Test fitting a `C5664` cap on `J3` (`4HR`, `8HR`) and `J4` (`BOW`, `STERN`) checking `J1`/`J2` clearance. Dry-fit board + uncharged cell in RowKraft tube. DMM ohms/diode check on `TP1` (`VBAT`), `TP2` (`VLED`), `TP3` (`VBUS`), `VOUT_RED`, `VOUT_GW` to `TP4` (`GND`). | No bridges, no lifted pads, `J3`/`J4` caps seat smoothly, clean tube fit. High-Z / diode drop (`> 1 kΩ` after cap charge) on all rails to `GND`. | Zero dead shorts (`< 100 Ω` on any rail = **STOP**). Correct polarity on all 16 red LEDs, 3 green, 8 white, `D28`–`D36`, and all ICs. |
| **1. Initial power-up & standby (bench PSU on `BT1`)** | Fit `J4` = `BOW` (pins 1–2), `J3` = `4HR` (pins 1–2). Connect bench PSU to `BT1.1 (+)` / `BT1.2 (-)` set to **`3.70 V`, `50 mA` current limit**. Note: `U2` (`XB5352A`) may start tripped until USB is briefly touched or `BAT_N` briefly bridged to `GND` (check `R26` recovery behavior). Measure `TP1` (`VBAT`), `TP2` (`VLED`), `U9.1` (`VOUT`), and PSU current. | Light stays **OFF** on power-up. `TP1 ≈ 3.70 V`, `TP2 < 0.05 V`, `U9.1 ≈ 3.70 V`, `I_PSU ≈ 15–30 µA` (`BOW`) or `50–70 µA` (`STERN`). | `I_PSU < 200 µA` (`BOW` & `STERN`), `TP2 < 0.1 V`, zero warm components. (If PSU hits `50 mA` limit, **STOP**.) |
| **2. `SW1` toggle & `TP1` turn-on dip** | Raise PSU current limit to **`1.20 A`**. Probe `TP1` (`VBAT`) and `TP2` (`VLED`) on scope (`TP4` ground). Press `SW1` to toggle ON, wait `2 s`, press `SW1` to toggle OFF. Repeat 5×. | Clean single-press toggle ON/OFF (`10 ms` debounce). `TP2` ramps cleanly (`Q6` soft-start) to `~3.55–3.65 V`. `TP1` dip `< 200 mV` (confirm with real cell later). | Reliable toggle every press; `TP1 - TP2 < 200 mV` steady; no brownout reset (`U9.1` stays `> 3.0 V`). |
| **3. Mode (`J4`) and brightness (`J3`) currents** | With PSU at **`3.70 V`**, turn OFF between moves and test all 4 combinations: (a) `BOW + 4HR`, (b) `BOW + 8HR`, (c) `STERN + 4HR`, (d) `STERN + 8HR`. Measure `I_PSU`, `VOUT_RED`, `VOUT_GW`, and string currents via DMM voltage across `R12`/`R13` (`10 Ω`, red strings), `R18`/`R19` (`10 Ω`, white strings), and sense resistors (`R14`/`R15`/`R17`/`R9`). | (a) `BOW+4HR`: `I_PSU ≈ 610–640 mA`, red `55.5 mA`/str (`555 mV` across `R12`/`R13`), green `66 mA`, `VOUT_RED ≈ 12.8 V`, `VOUT_GW ≈ 8.0 V`. (b) `BOW+8HR`: `I_PSU ≈ 350–380 mA`, red `33 mA`/str, green `39 mA`. (c) `STERN+4HR`: `I_PSU ≈ 390–430 mA`, white `52.5 mA`/str (`525 mV` across `R18`/`R19`), `VOUT_GW ≈ 12.3 V`. (d) `STERN+8HR`: `I_PSU ≈ 290–320 mA`, white `39 mA`/str. | Every string current within **±10%** of nominal; red strings balanced within **±5%**; white strings balanced within **±5%**; no wrong-color LEDs dimly lit (`< 0.1 mA` leakage). |
| **4. Low-voltage regulation & `U9` cutoff** | In `BOW+4HR`, step PSU down from `3.70 V` to `3.20 V`, `3.10 V`, `3.05 V`, then in `20 mV` steps to `2.80 V`. Measure `TP2` (`VLED`), red/green string currents, and exact cutoff voltage. Repeat in `STERN+4HR`. Also test `BT1` at `2.30 V` (after `U2` trips) to measure total post-cutoff drain (`U2` + `D36` leakage). | Red/green hold `>= 95%` current down to `3.10 V` and `>= 80%` at `3.05 V` (`TP2 ≈ 2.75–2.85 V`, no blinking). Clean latch-OFF at `3.00 V ± 60 mV` (`2.94–3.06 V`; `~3.05 V` if `AG-34` fix applied). Below cutoff, `I_PSU < 50 µA`. | Cutoff within `2.94–3.12 V`; no driver UVLO blinking before cutoff; light stays OFF when PSU rebounds `100 mV` after trip; `D36` reverse leakage at `2.4 V` `< 50 µA` room temp. |
| **5. USB-C hot-plug transient (`J1` and `J2`)** | Disconnect PSU (or leave at `3.7 V`). Put scope with short ground spring on `TP3` (`VBUS`) / `TP4` (`GND`), single-shot rising trigger `5.6 V`. Plug a live `5.0 V` / `5.25 V` USB-C supply (try a short low-R cable and a power bank) into `J1`, then `J2` (5× each). Check unused port's `VBUS` pin stays `< 0.5 V` (`R39`/`R40`). | Peak `< 6.5 V` on standard cables; `< 7.5 V` on low-R cables. Unused port `VBUS < 0.2 V`. | **Hard limit:** peak `< 9.0 V` and time above `6.5 V` **`< 10 µs`** (per `IP2312U` spec). If `> 10 µs` or `> 7.5 V`, log for Rev 2 OVP (`DO-18`). |
| **6. Charger `U1`, `4.20 V` termination (`AG-40`), `D31`/`D32`, weak-port UVLO, & `TH1`** | Fit a known-good partially discharged `NCR18650GA` (`~3.6 V`) or 4-quadrant battery simulator. Plug `5.00 V` USB into `J1`, then `J2` (test `500 mA`, `1 A`, `2 A` sources and a `4.75 V` bench supply on `VBUS`). Monitor `I_charge`, `VBAT` at `BT1`, `D31` (red charging), `D32` (green full), and `U1` temperature. **Watch `VBAT` continuously through CV taper — ABORT immediately if `VBAT > 4.25 V` (`AG-40`).** Warm `TH1` gently with hot air (`45–50 °C`) to verify NTC throttle & stop. | CC charge `1.50 A ± 10%` on `2 A` supply; `D31` ON while charging, `D32` ON and `D31` OFF when full; CV terminates at **`4.20 V ± 42 mV`** (`4.16–4.24 V`). `U1` charges smoothly at `4.75 V` input (check if `SS54` drop triggers throttle). `TH1` cuts current near `45 °C` and stops near `48 °C`. | Termination **`4.16–4.24 V`** (strict); `I_charge <= 1.65 A`; `D31`/`D32` states unambiguous; `U1` case `< 85 °C` open air; NTC stops charge cleanly when warmed. |
| **7. Live stern-to-nav hot swap (`J4`)** | PSU at `4.20 V`, light ON in `STERN` (`J3 = 4HR`, then `J3 = 8HR`). Probe `U4.FB` (`TP4` ground), single-shot trigger `1.0 V`. Move `J4` cap live from `STERN` to `BOW`. | `U4.FB` peak `<= 2.33 V` (`4HR`) / `<= 2.51 V` (`8HR`); green LEDs light immediately with no visible flash-damage. | `U4.FB < 2.80 V` (`3.0 V` abs max); green string `Vf` and brightness unchanged afterwards. |
| **8. Switch-node ringing & VHF radio check (optional)** | Light ON (`BOW+4HR`). Scope `U3.SW` and `U4.SW` with short ground spring, and hold a marine VHF radio on Ch 16 (`156.8 MHz`) `0.3–1.0 m` away (squelch open and closed). | SW peaks `< 20 V` (`40 V` max); no VHF squelch break. | Peaks `< 25 V`; no VHF interference. (If clean, optionally remove `R34`/`R35`/`C25`/`C26` on one board to measure `~3.5%` runtime gain.) |
| **9. Closed-tube thermal, runtime, and optics** | Assemble full board + charged `NCR18650GA` inside real RowKraft tube (`BOW+4HR`, then `BOW+8HR`, then `STERN+4HR`). Run `60 min` in still room air (`~25 °C`) with thermocouples on cell can, red LED pad, `TH1`, and `U9`. Measure cold vs 60-min intensity, chromaticity (`33 CFR 84.13`), and horizontal cut-off (bare and with tape + `40 mm` fin) using Opple Light Master. Run one full discharge to `U9` cutoff. | At `25 °C` ambient (`BOW+4HR`): cell `~39 °C` (`+14 °C` rise -> `<= 57 °C` projected at `43 °C`), red pad `~60–69 °C`, `U9 < 60 °C` (`< 78 °C` projected at `43 °C`), nav runtime `4.4–4.9 h` (`4HR`) / `7.8–8.6 h` (`8HR`), stern `7.1–7.9 h`. | Projected `43 °C` cell **`<= 60 °C`** and `U9 <= 80 °C`; green dominant wavelength **`<= 508 nm`** (or note bin drift); runtime within simulation range. |
| **10. Sacrificial reversed-cell test (LAST, 1 board only)** | On **one designated board** (after Steps 0–9 pass), connect bench PSU reversed (`-4.20 V`, **`50 mA` limit** first; then real cell) to `BT1`: (a) without USB, (b) with `5.0 V` USB plugged into `J1` (5 s each). Measure `D33` (red reverse-polarity LED), `TP1` (`VBAT`), `U9.2` (`SUPV_VDD`), `U2.VM`, and `U2.VDD`. Remove reversed source, restore normal cell, and re-verify Steps 1, 3, 4 (`U9` `3.00 V` cutoff) and `U2` protection. | `D33` lights (`~3–4 mA`); `Q2` stays OFF; `U2.VM ≈ -0.5 V`. *(If `AG-34` fix is NOT applied, expect `U9.2 ≈ -0.56 V` to `-4.0 V` — verify whether `U9` survives!)* | No smoke/heating; after restoring normal polarity, standby current, `SW1`, `U9` `3.00 V` cutoff, `U2` protection, and `4.20 V` charging all pass unchanged. |

---

### 6. What was found sound, and what could not be checked

#### Found sound (verified)
- **KiCad rule & parity checks (on scratch copy):** `kicad-cli sch erc --severity-all` = `0` non-library findings; `kicad-cli pcb drc --schematic-parity --severity-all` = `0` non-library findings, `0` unconnected, `0` schematic parity mismatches; `common/fab/netlist_md.py --check` passed (`0`).
- **Order-file parity:** Freshly exported Gerbers and Excellon drill files match all 12 files inside `designs/d18650/combined/fab/jlcpcb/gerbers.zip` (identical modulo timestamps). All 134 PCB footprints account cleanly for `124` BOM/CPL parts + `10` excluded (`FID1`–`FID6`, `TP1`–`TP4`). Zero LCSC, MPN, or footprint mismatches between schematic, PCB, and `bom.csv`.
- **CPL rotation algebra:** Every part family in `cpl.csv` follows consistent JLCPCB mirrored-bottom (`(base - brot) % 360`) and top (`(base + brot) % 360`) offsets, and `J1`/`J2` (`180°`, `Y -6.33`) match the documented preview check (`DF-8`).
- **`U6` white solder-mask dam:** Directly verified in `boatlight-B_Mask.gbr` (`%ADD31`) as `0.350 mm` opening on `0.500 mm` pitch = `0.150 mm` dam (passes JLCPCB's `0.130 mm` white-mask minimum).
- **Power-button, logic, and reset architecture:** `SW1 -> R20/C13 -> U5A (74HC14)` Schmitt debounce, `U5E/U5F` buffered `PWR_CLR` (`< 10 ns/V` edge into `U6`), and power-up race (`U9` stays LOW during `~23.5 ms` startup while `C13` charges in `~9 ms`) reliably hold the light OFF on cell insertion. `J3`/`J4` silkscreen labels (`BOW`/`STERN`, `4HR`/`8HR`) match the schematic logic polarity (`U5B`/`U5C`, `Q9`/`Q10`).
- **Boost driver passive sizing & switching loops:** `L1`/`L2` (`FNR5040S220MT`, `Isat >= 1.5 A`) clear `TPS61165` `1.2–1.44 A` current limit; `D34`/`D35` (`DSK16`, `60 V`) clear `38 V` OVP; `TPS61165` `CTRL` pull-down (`400 kΩ` min) vs `R27 (100 kΩ)` gives `>= 2.16 V > 1.2 V` HIGH threshold; `Q4`/`Q5` (`AO3422`, `Rds(on) < 200 mΩ @ 2.5 V`) handle stern-to-nav hot swap safely (`FB <= 2.51 V`); power via current targets (`<= 0.25 A` nav, `<= 0.50 A` charging) and `<= 3 mV` GND return hold across all 200 vias.
- **Cell & holder radial fit (assuming `55.0 mm` bore):** `BT1`'s chamfered body clears a `55.0 mm` bore by `+2.42 mm` and a centred `18.6 mm` 18650 cell clears by `+1.46 mm`.

#### Could not be checked
- **Live JLCPCB stock, pricing, and component availability:** Local JLCPCB database (`%APPDATA%/konnect/jlcpcb.db`) is not downloaded in this environment (and rule prohibits downloading without asking); stock relies on `prefab_review_2026-12-10.md` and the 2026-12-10 10:30 pm quote in `quote.md`.
- **Manufacturer mechanical/electrical PDFs not in repo:** Could not download or directly inspect the full Amphenol `12401598E4#2A` drawing `C12401598` rev 4 (exact NPTH locating peg diameter & height below `B.Cu`), the `IP2312U_VSET` (`C605432`) datasheet PDF (exact `VSET` startup probe current/voltage window), `XB5352A` internal `VDD` reverse-polarity clamping structure (`AG-10`), or `SSP61CN3002MR` internal `VIN` ESD clamp topology (`AG-34`).
- **Physical enclosure & hardware:** Real RowKraft tube inner diameter (`CS-3`), actual plastic wall transmission and scattering lobe (`DO-3`), real-board thermal rise and EMC/VHF emissions, and paid standards (`ABYC C-5` and non-sample clauses of `ISO 19009:2015`).

---

### Prompt for this review

````markdown
Do the final design review of the d18650 combined board in this repository (C:\Users\Jim\repos\rowing_lights) before I order the first prototype: 10 assembled boards from JLCPCB. Decide whether the files in designs/d18650/combined/fab/jlcpcb are ready to order as they are. Nothing has been built or tested.

The board is a navigation light for rowing shells. A boat carries two identical boards, one set as the red and green bow light and one as the white stern light. Start with README.md, AGENTS.md, designs/d18650/design.json and designs/d18650/combined/kicad/netlist.md.

Requirements:
- Drop-in replacement for the RowKraft Beacon board (55 x 109 mm) in its enclosure, an unsealed white translucent tube
- Runs from one replaceable 18650 cell, charges over USB-C
- Sidelight range 2 nm for boats of 12 m and over, 1 nm below 12 m
- Nav runtime 6 h
- Works on a 43 °C (110 °F) night
- Cost target $35, board alone

A prototype may miss a requirement if building it is how we find out. It must be safe, work well enough to test, and be assembled correctly.

## Rules

- Follow the "Ground rules" in AGENTS.md. Never edit KiCad files.
- Review only: don't change, commit or push anything. The only file you may change in the repository is common/antigravity_review.md, as described under Report.
- Review the working tree. Record the commit hash and `git status`.
- Run kicad-cli, simulations and other scripts only on a copy in a temp folder, because many overwrite their results. Leave out .venv and .venv-cad; call the original .venv Python by full path.
- No orders, uploads or quote requests. Ask before downloading a file; reading datasheets online is fine.

## Step 1: your own review

Don't open any REVIEWS.md, review/ folder, review summary PDF or common/antigravity_review*.md yet. Treat the report, design.json, READMEs, simulation results and comments as claims to check, not facts.

Review the whole design as a senior engineer signing it off would. You choose the method and where to dig, but cover at least:
- Circuit: every part against its manufacturer's datasheet, in every operating, charging and fault state
- Safety: battery, charging, heat, water, single failures and user mistakes
- Board: layout, footprints, polarity, rule checks, mechanical fit
- Order files: gerbers, drills, BOM and placement against the current schematic and board, part choice and stock, and whether the factory can build it without guessing
- Performance: light output, colour and sector, runtime and temperature, including whether the simulations match the circuit and support their conclusions
- Testing: whether the first boards can be powered up safely, measured, programmed or set, and reworked

Then look for what that list misses. Save your findings to a file in your temp folder as you go, and finish them before step 2.

## Step 2: compare with earlier reviews

Read designs/d18650/review/, common/REVIEWS.md, common/antigravity_review.md and common/antigravity_review_response.md. Then:
- Mark each finding as new, known (give the ID) or contradicting an earlier conclusion.
- Check that items marked Fixed or Done really are in the current files.
- Decide whether each open item must be settled before ordering or can wait for the prototype.
- Challenge earlier conclusions and decisions you think are wrong, with reasons.
- Don't delete step 1 findings; if you change your mind, mark them withdrawn and say why.

## Evidence

- Each finding needs the file, the part, net or line, the calculation or datasheet section, and the conditions under which it fails.
- Label it Confirmed (you verified it) or Suspected (say what would settle it). Try to disprove serious findings first.
- If you can't find a datasheet or run a check, say so; never guess.
- Don't pad. If an area is sound, say what you checked and move on.

## Report (common/antigravity_review.md)

This file holds all your reviews, newest first. Don't open it until step 2. Insert your new section with a script or an exact edit, never by rewriting the file, and leave the text of earlier reviews unchanged.

- Add a row for this review at the top of the Contents table, in the same form: date, linked title, finding numbers, model, commit.
- Put your section above the previous review, starting with an anchor and a heading in the same form: "## <date>: d18650 final review before the prototype order (AG-31 to AG-n)". Use ### and #### for headings inside it, and a --- line between reviews.
- End your section with "### Prompt for this review", followed by this whole prompt, copied exactly from its file into a ````markdown block.
- Copy the file to your temp folder before inserting. Afterwards, compare with that copy to check that only your additions differ and the Contents links work. (The file already has uncommitted changes, so `git diff` shows more than yours.)

Your section has these parts:

1. Verdict: order as is, order after listed fixes, or don't order. Give the main reasons.
2. Must do before ordering: each fix, or question for JLCPCB, with the exact change.
3. All findings, most serious first: ID (AG-31 on, continuing the earlier review), severity, Confirmed/Suspected, finding, evidence, suggested fix, new/known. Severity: Blocker = unsafe, won't work, or will be built wrong; Major = misses a requirement or likely to fail in use; Minor = worth fixing, doesn't hold the order.
4. Earlier conclusions you disagree with.
5. First power-up and test plan, in order, with the expected value and pass limit for each measurement.
6. What you found sound, and what you could not check.

Finish by replying with the verdict, the must-do list and the five most important findings.
````

---

<a id="2026-12-10-both-designs"></a>

## 2026-12-10: Both designs (AG-1 to AG-30)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on d18650: AG-1 to AG-13, AG-26 to AG-30. The shared findings (AG-26 to AG-30) and the sections that cover both designs are in both designs' copies. The other parts: [preliminary](../../preliminary/review/antigravity_review.md#2026-12-10-both-designs). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

**Reviewed working tree:** `C:\Users\Jim\repos\rowing_lights`
- **Commit (`HEAD`):** `4bc199d70eb87b7aafac226421ee56c16628544e` (`main`)
- **Uncommitted changes present in working tree at completion (`git status`):**
  - Modified (`common/`, `report/`, `designs/preliminary/review/`): `AGENTS.md`, `Boat Light Design Report.pdf`, `common/Shared Review Summary.pdf`, `common/optics/sidelight_cylinder_model.py`, `designs/preliminary/review/Preliminary Design Review Summary.pdf`, `report/front.md`
  - Modified (`designs/d18650/`): `combined/fab/jlcpcb/{cpl.csv, gerbers.zip, quote.md}`, `combined/kicad/{boatlight.kicad_pcb, boatlight.kicad_pro, boatlight_port.png, boatlight_starboard.png}`, `combined/kicad/bow_light_fp.pretty/USB_C_Receptacle_SHOUHAN_TYPE-C-6PFS-4J-H7.5-IPX8.kicad_mod`, `design.json`, `report/section.md`, `review/{README.md, REVIEWS.md, d18650 Design Review Summary.pdf, heat_and_brightness_2026-12-10.md, routing_2026-12-09.md}`, `sim/{README.md, paths_copper.json, results_brightness.json, results_match_ntc.json, results_paths.json, results_range_levels.json, results_thermal.json, thermal_board.npz}`
  - Untracked (aside from this review): `designs/d18650/review/{iso_19009_2026-12-10.md, prefab_review_2026-12-10.md}`, `designs/d18650/sim/{screens.py, results_screens.json}`
  - Unchanged relative to `HEAD`: all `designs/preliminary/` KiCad/fab/sim files and `designs/d18650` `.kicad_sch` / `bom.csv`. *(Note: `2026-12-10 evening` updates implementing `DL-18`..`DL-20` and `DF-6` landed on `d18650` PCB/gerbers/cpl/sim during Step 2 and were re-verified before closing.)*
- **Review phase:** Step 1 independent review (`AG-1`..`AG-30`) completed prior to opening any `REVIEWS.md`, `review/` directory, `common/Shared Review Summary.pdf`, or `*Design Review Summary.pdf`; **Step 2 comparison and post-evening verification completed** against all prior review docs, summary PDFs, git history (`14c8fd9`..`4bc199d`), and updated working-tree KiCad/Gerber/sim files.

---

### 1. Verdict per design

#### `designs/d18650` — **Not ready for full production / compliant `2 nm` service; Ready for prototype bring-up AFTER listed fixes (`AG-2`, `AG-3`, `AG-5`, `AG-6`)**
- **Strengths:** Clean `74HC14` Schmitt buffering ahead of `U6` (`AiP74LVC1G74`), `FNR5040S` boost inductors (`22 µH`), `DSK16` (`60 V`) boost diodes with `10 Ω + 220 pF` SW snubbers, `XB5352A` cell protection + `Q2/Q3` reverse-polarity switch + `D36/R41`, thermal NTC charging monitor (`TH1`), and `100%` parity between KiCad `gerbers`/`bom`/`cpl` (`0` ERC, `0` DRC errors/unconnected).
- **Blocking / major gaps:**
  1. **Verify `U1` (`IP2312U_VSET`, `C605432`) `D1/D2` polarity (`AG-3`, Suspected Critical):** `D31` and `Q8`/`D32` are wired assuming active-HIGH sourcing, whereas Injoinic `IP2312` docs disagree (many schematics sink active-LOW on `D1`/`D2`) and `D1` is multiplexed with `VSET`.
  2. **Misses `6 h` nav runtime (`4.7 h` typical, `4.2 h` cold, `AG-1`)** and **misses `2 nm` (`4.3 cd`) dead-ahead intensity** on forward-scattering walls (`3.61 / 3.16 cd` on `T75 lobe 42`, `1.85 / 1.61 cd` on `lobe 18`, `AG-4`), with an unselected `492–512.5 nm` green bin exceeding the `~508–509 nm` `33 CFR 84.13` boundary (`AG-28`).
  3. **Fails COLREG Annex I / `33 CFR 84.15` horizontal sector cut-offs (`1–3°`) & all-round white spill (`AG-2`):** Unbaffled translucent cylinder shines across the bow (`1.74 / 2.31 cd` at `-30°`) and ahead from the stern; even external tape + a `40 mm` fin (`results_screens.json`) leaks `1.71 / 2.23 cd` at `-10°` and `0.45–1.36 cd` at `-20°`.
  4. **Overvoltage & thermal margins (`AG-5`, `AG-6`, `AG-7`):** `SMF5.0A` clamps at `6.4–9.2 V` vs `IP2312U` `6.5 V` max `VIN`; `43 °C` `hot case` cell reaches `60.8 °C` (`> 60 °C` spec); board-mounted `TH1` hits `47.2 °C` in `35 °C` open air (`cell = 42.7 °C`), prematurely throttling charging; unsealed board needs conformal coating (`$3.81/bd`, unquoted in base cost).

---

### 2. Findings tables

*(Severity: **Critical** = safety hazard or board won't work / fails legal light rules where claimed; **Major** = misses a requirement or likely to fail in use; **Minor** = worth fixing, doesn't block a prototype build. Every Step 1 finding is preserved intact and tagged in `Prior review` against earlier conclusions.)*

#### A. `designs/d18650`

| ID | Sev | Status | Finding | Evidence | Suggested fix | Prior review |
| --- | --- | --- | --- | --- | --- | --- |
| **AG-1** | Major | Confirmed | **Misses 6 h nav runtime (`4.7 h` typ, `4.2 h` at `0–5 °C`)** | `designs/d18650/design.json` (`key_figures.nav.runtime_h: 4.7`, `runtime_range_h: [4.4, 4.9]`, `cell_power_W: 2.5`), `sim/results_range_levels.json` (`full brightness`: `cell_W=2.47`, `runtime_h=4.7`), `sim/results_drivers.json` (`nav_3V7`: `I_cell_mA=616`, `nav_3V3=723`, `nav_3V0=849`), `report/section.md` L27, L70–76. `J3` `8 h` jumper achieves `8.4 h` (`1.38 W`) only by dropping sidelights below `2 nm` (`66/39 mA`). Fails whenever >=12 m boats need `2 nm` for >4.7 h. | Either formally scope `2 nm` mode to `~4.5 h` (`8 h` jumper for `<12 m` `1 nm` only), add cell capacity, or use directional optics so `2 nm` needs `<1.7 W`. | `known` (`heat_and_brightness_2026-12-10.md`, `iso_19009_2026-12-10.md`) |
| **AG-2** | Critical | Confirmed | **Unscreened tube fails COLREG Annex I / `33 CFR 84.15` sector cut-offs (`1–3°`) & all-round white spills forward; `section.md` overstates `40 mm` fin cutoff** | `designs/d18650/sim/results_screens.json`, `sim/screens.py`, `report/section.md` L95–96. Unscreened (`fin=0`, `75 %, forward`, `30 °C`): red bleeds `1.74 cd` and green `2.31 cd` at `-30°` across bow (`-10°`: `2.81 / 3.72 cd`); stern shines all-round (`6.25–16.49 cd`, `~4.1–4.5 cd` forward on holder side). Even with `90°` tape + `40 mm` bow fin (`results_screens.json`), `75 %, forward` leaks `1.71 cd` red / `2.23 cd` green at `-10°` and `0.45 / 0.60 cd` at `-20°` (`full diffuser`: `4.20 / 5.43 cd` at `-10°`, `1.07 / 1.36 cd` at `-20°`), contradicting `section.md` L95 ("ends the wrong colour by about 20°"). Clearer tubes (`85 %`, `90 %`) fail `2 nm` dead ahead (`1.25`, `0.85 cd`). | Fit an internal opaque septum/screen on the bow/stern board centerline or directional optics in a clearer tube/window; verify horizontally with a goniometer. (Or use single all-round white under Rule 25(d)(ii) if sidelights are omitted.) | `known (CS-1, DO-16) / contradicts DO-16 & section.md` |
| **AG-3** | Critical | Suspected | **Possible reversed `U1` (`IP2312U_VSET`) `D1`/`D2` LED pin polarity (`D31`, `Q8`/`D32`) and `VSET` startup conflict** | `designs/d18650/combined/kicad/netlist.md` (`U1.1 D1 -> CHG_D1 -> R6 470 Ω -> D31.2 A -> D31.1 K -> GND`; `U1.3 D2 -> CHG_D2 -> Q8.1 G`, `R33 100k -> GND`). Several Injoinic `IP2312` app schematics drive `D1`/`D2` as current-sinking/open-drain pins (LED cathodes to `D1`/`D2`), while others tie LEDs to `GND`; additionally `U1.1 (D1)` doubles as `VSET` (`NC=4.20 V`, `43k=4.30 V`, `75k/100k=4.35/4.40 V`). If active-LOW, `D31` and `D32` never light; if `VSET` sources probe current above `D31` `V_f` (`~1.8 V`), `R6+D31` could corrupt charge voltage selection. **Settles by:** reading official `C605432` (`IP2312U_VSET`) datasheet schematic/truth table directly and bench-verifying D1/D2 behavior. | Confirm `C605432` datasheet diagram before fab (no download attempted without approval). On first board, measure `CHG_D1`, `CHG_D2`, and full-charge voltage (`4.20 V`). | `new` (pins checked in `DA-11`/`DA-12`/`DA-24` & `prefab_review`, but `D1`/`D2` sink-vs-source & `VSET` probe missed) |
| **AG-4** | Major | Confirmed | **Dead-ahead `2 nm` (`>= 4.3 cd`) fails on forward-scattering tubes or warm low-bin LEDs; unselected green bin (`492–512.5 nm`) risks `33 CFR 84.13` failure** | `designs/d18650/sim/results_range_levels.json` (`full brightness`, `111/66 mA`), `fab/jlcpcb/bom.csv` (`D1–D3` `C17387904`, `D4–D17` `C2827313`), `common/enclosure/calc/chroma.py` (`chroma.txt`). At `T75 lobe 42`: red `= 3.61 cd` (`25 °C`, `79%` pass rate) / `3.16 cd` (`43 °C`, `49%` pass — note `section.md` L101 writes `3.15 cd`). At `T75 lobe 30`: `2.78 / 2.43 cd`; `T75 lobe 18`: `1.85 / 1.61 cd` (`0%` pass). Green `C17387904` spans `492–512.5 nm` unselected; `chroma.py` shows `>=510 nm` (`FWHM <=30 nm`) fails `33 CFR 84.13` (`508 nm -> y=0.6637 True`, `510 nm -> y=0.6849 False`; boundary `508–509 nm`). | Measure real RowKraft tube optics first; specify `<=508 nm` wavelength bin or test lot color; increase red/green current or directional optics if tube scatters forward. | `known (DO-16) / contradicts DA-5` (`4.4 cd`) |
| **AG-5** | Major | Confirmed | **TVS `D30` (`SMF5.0A`) clamping (`6.4–9.2 V`) exceeds `U1` (`IP2312U`) `6.5 V` `VIN` abs max** | `designs/d18650/combined/kicad/netlist.md` (`D30`, `U1.8`, `C1`, `C21`, `R28 2.2 Ω`, `C23 10 µF`), `SMF5.0A` spec (`V_BR = 6.40–7.00 V @ 10 mA`, `V_C = 9.2 V @ 21.7 A`), `IP2312U` `VIN` abs max `-0.3..6.5 V`. USB hot-plug inductive overshoot or a `>6.5 V` faulty adapter / surge sees `U1.VIN` exceed `6.5 V` before `SMF5.0A` clamps. | Use an input OVP IC / load switch (`>=16–28 V` rated front end) or lower-`Vc` TVS moved ahead of `D28/D29` (`SS54` drop subtracts `~0.4 V`). | `new` (`prefab_review S1` / `DL-18` fixed `C21` `180°` -> `5.2 mm` return, still missed `D30` `6.4–9.2 V` clamp > `6.5 V`) |
| **AG-6** | Major | Confirmed | **Closed-tube `43 °C` hot case exceeds `NCR18650GA` `60 °C` spec (`60.8 °C`), while PCB-mounted `TH1` prematurely throttles `35 °C` open-air charging (`TH1 = 47.2 °C` vs cell `42.7 °C`)** | `designs/d18650/sim/results_thermal.json` L96–110, L175–224; `NCR18650GA` spec (`60 °C` discharge, `45 °C` charge). In `nav still air` @ `43 °C`: cell `= 55.9 °C` (`red_Tj_max = 88.7 °C`), `hot case` cell **`= 60.8 °C`** (`red_Tj_max = 99.8 °C`, `cell 60 °C` crossed at `42.1 °C` ambient). During charging in `room air @ 35 °C`: cell is `42.7 °C` (`<45 °C` safe), yet board-heated `TH1` (`U1`, `D28`/`D29` copper) reads **`47.2 °C`**, forcing half-rate above `32.7 °C` (`27.7 °C` hot case) and cutoff above `42.7 °C` (`40.4 °C` hot case). (Also closed-tube charging @ `25 °C` hits `TH1 = 45.3 °C`, halving current.) | Isolate `TH1` thermally from `U1`/`D28`/`D29` (slot or lead-free thermal gap) or place NTC against the cell body; limit hot-night continuous run or lower thermal impedance. | `contradicts DO-7, DO-8` (`Decided`) |
| **AG-7** | Major | Confirmed | **Unsealed enclosure exposes bare `0.5 mm` pitch logic (`U6`), boost nodes (`12–14.6 V`), and open headers (`J3`/`J4`) to water; conformal coating (`$3.81/bd`) omitted from baseline** | `designs/d18650/combined/kicad/netlist.md` (`J3`, `J4`, `U6`), `report/section.md` L43, L62, `quote.md` L3118. Tube is unsealed; `SW1` is IP67, but `J3/J4`, `TP1–TP4`, and all SMD pins have no coating in the `$261.90` quote. If a jumper cap falls off or is omitted, `100 kΩ` pull-ups (`R21`, `R44`) can be overridden by `~1 kΩ` salt-water films; moisture across `U6` (`0.15 mm` pad gap) or boost pins risks corrosion/shorts. | Apply acrylic conformal coating (`$38.07` / 10 boards per JLCPCB quote, masking `J1–J4`, `SW1`, `BT1` springs) and ensure positive cap retention on `J3`/`J4`. | `known` (`iso_19009_2026-12-10.md`, `prefab_review_2026-12-10.md`) |
| **AG-8** | Minor | Confirmed | **USB-C `5.1 kΩ` `Rd` (`R1–R4`) requests default `500/900 mA` while `U1` attempts `~1.25 A` (`1.49 A` charge)** | `designs/d18650/combined/kicad/netlist.md` (`R1–R4 5.1 kΩ`; `R5 100k || R30 1M = 90.9 kΩ` -> `~1.485 A` chg), `design.json` (`1.25 A` USB). Weak `500 mA–1 A` USB ports may droop to `U1` VIN-DPM (`~4.5 V`) or trip host OCP / cycle. | Document `>=1.5 A` USB adapter requirement or adjust `ICHG` (`R5`) to `~1.0 A` if compatibility with standard USB ports is desired. | `known` (`prefab_review_2026-12-10.md`) |
| **AG-9** | Minor | Confirmed | **`TPS61165` `U3` worst-case `UVLO` (`2.5 V` max) lies above `nav_3V0_worst` simulated `VIN_driver` (`2.456 V`)** | `designs/d18650/sim/results_drivers.json` (`nav_3V0_worst`: `VBAT=2.578 V`, `VIN_driver=2.456 V`, `r.I_in=911 mA`), TI SLVS790 (`V_UVLO` `2.2 V` typ / `2.5 V` max). `drivers.py` uses `2.20/2.27 V`, so a high-UVLO `TPS61165` can drop out/chatter just before `U9` (`3.0 V ±2%`) cuts off. | Bench-verify `U3` regulation stability down to `U9` cutoff (`2.94–3.06 V` cell) under worst-case load. | `new / contradicts DL-15` (`power_paths` L49 knew `2.5 V` UVLO, `drivers.py` used `2.20/2.27 V`) |
| **AG-10** | Minor | Confirmed | **Reversed `4.2 V` cell forward-biases `U2` (`XB5352A`) `VDD` (`-4.2 V` via `R8 470 Ω`); live-USB -> reversed cell transiently spikes `VM` to `-8.4 V`; `1.0 V` tripped cell stays locked off (`30 µA`)** | `designs/d18650/combined/kicad/netlist.md` (`U2`, `R8`, `R26`, `R41`, `D36`), `designs/d18650/sim/revpol.py` output. `revpol.py` omits `U2.VDD` pin (`R8 470 Ω`): reversed `4.2 V` drives `~7.4 mA` into `U2`'s `GND->VDD` ESD diode (`VDD >= -0.3 V` abs min). `USB, then reversed 4.2 V` spikes `VM` to `-8.40 V` (`<0.5 ms`, vs `-6 V` abs rating) as `C14` discharges. `tripped cell 1.0 V` (`Q3 Vth=1.45 V`) leaves `Q2` off (`0.030 mA` trickle — safe reject for a dead cell). (`VBAT` `-1.83 V` in `revpol.py` clamps to `~-0.5 V` at `35 µA` via IC ESD diodes on hardware.) | Test repeated reversed-cell insertions (`±` USB) on one unit to confirm `U2` (`R8 470 Ω`) survives; make `BT1` `+`/`-` polarity silkscreen unmissable. | `known (DA-20)` + `new` (`U2.VDD` forward-bias omitted in `revpol.py`) |
| **AG-11** | Minor | Confirmed | **Stern `3000 K` white (`C5220765`, `13 mm`, `52.6 mA`) linearly scaled rather than re-ray-traced; `8 HR` jumper (`J3`) also dims stern by `25%`** | `designs/d18650/report/section.md` L87, L93, L135, L137; `board.json` L1978–2005; `netlist.md` (`J3`, `Q10`, `R17`, `U4`). Scaling `1.34x` from `39 mA` ignores minor LED thermal/efficacy droop; `35–40%` holder shadowing estimate is from an earlier current. Also because `U4` shares `FB_GW`, setting `J3` to `8 HR` lowers stern white from `105 mA` to `78.4 mA` (`~10 h`, still `~9.7 cd > 4.3 cd`). | Re-run `sidelight_cylinder_model.py` for the current `4x` `13 mm` `3000 K` layout with realistic droop; note `J3` stern effect clearly on usage instructions. | `known (J3 effect)` + `new` (linear scale vs ray-trace) |
| **AG-12** | Minor | Confirmed | **`R36`, `R39` violate `4 mm` edge keepout (`x_rel = 3.80..5.70`, `50.55..52.45`); `BT1` clearance (`+1.46 mm` cell / `+2.42 mm` chamfer) tight to `55 mm` ID tube** | `audit_pcbs.txt` L319, L326 (`design.json` keepout `4.8..51.8`), `audit_verify_all.txt` (`18650 d=18.6 mm` max `R=26.04 mm` vs `R=27.5 mm`, `+1.46 mm` clear; chamfered `BT1` corner `(49.02, 14.86)` `+2.42 mm` clear, unchamfered nominal box would interfere `-1.38 mm`). | Confirm RowKraft tube ID (`>=55 mm`) with populated board + `18.6 mm` cell; move `R36`/`R39` inside `4.8–51.8 mm` on next board spin if fixtures rub edges. | `known (DL-17)` (`R36`/`R39` accepted exceptions; physical `BT1` fit pending) |
| **AG-13** | Minor | Confirmed | **Editorial/data mismatches in `d18650/report/section.md` (`cost_text_checked: false`, `3.15` vs `3.16 cd`, `508–509 nm` green limit, `fin=40 mm` cutoff prose)** | `designs/d18650/report/section.md` L89, L95, L101, L105, L176 vs `results_range_levels.json` (`3.16 cd`, `6.20 cd`), `chroma.txt` (`508–509 nm`), `results_screens.json` (`-20°: 0.45–1.36 cd`), `cost_model.py` L86–88 (`cost_text_checked: false`). | Sync `section.md` numbers to `results_*.json` and re-enable `cost_text_checked` prose checks. | `new / contradicts section.md` |

---

#### C. Shared (`common/` and `report/`)

| ID | Sev | Status | Finding | Evidence | Suggested fix | Prior review |
| --- | --- | --- | --- | --- | --- | --- |
| **AG-26** | Critical | Confirmed | **Enclosure optical parameters (`T`, `Rw`, `s`, `sigma`, inner diameter) unmeasured; `sidelight_cylinder_model.py` neglects board thickness & LED package sidewalls** | `common/optics/sidelight_cylinder_model.py` L110–140, `d18650/report/section.md` L91, `preliminary/report/section.md` L289. `75%` full diffuser passes `2 nm`, whereas `75%` forward-scattering (`lobe 30/18`) or `85–90%` clearer walls fail `2 nm` (`0.85–3.11 cd`). Model uses `R=28.5 mm` (`57 mm` ID), `0 mm` sheet thickness (`1.6 mm` FR-4 + LED cups shadow shallow grazing rays), and `RB=0.75` cap reflectance (`caps_opaque=True` shifts `escaped` `-5%`, dead-ahead unchanged). | Measure actual RowKraft tube `T`, angular scattering, and bore ID (`>=55 mm`) with a lux meter before revising LED currents/optics. | `known (CS-1, PR-M3, common/REVIEWS.md)` + `new` (board thickness / LED sidewall omission) |
| **AG-27** | Major | Confirmed | **Simulations omit worst-case IC boundary limits (`TPS61165` `2.5 V` max UVLO, `AiP74LVC1G74` `10 ns/V` slope, switching/AC losses, `U2` pin-diode paths)** | `common/sim/drivers.py`, `d18650/sim/drivers.py`, `preliminary/sim/logic.py` L132–140 (`d_dff`), `d18650/sim/revpol.py` L45 (`Ru2` resistor only, no `R8 -> U2.VDD` diode), `preliminary/report/section.md` L332. Ideal behavioral models mask logic slow-edge failures, underestimate driver/FET switching losses (~few % runtime optimism), and hide `U2` negative `VDD` current under reverse polarity. | Parameterize worst-case `2.5 V` UVLO, switching losses, Schmitt slope bounds, and `U2` substrate clamping in sim scripts; validate on hardware. | `new / contradicts PR-N4, DL-15` |
| **AG-28** | Minor | Confirmed | **Green `33 CFR 84.13` / COLREG boundary is `~508–509 nm` (`FWHM <=30 nm`), tighter than `510 nm` stated in reports** | `common/enclosure/calc/chroma.py` (`chroma.txt` L9–37): `dom=508 nm (y=0.6637) True`, `dom=510 nm (y=0.6849) False` for `FWHM 20/25/30 nm` vs `d18650/report/section.md` L89 and `preliminary/report/section.md` L335 (`~510 nm`). | Tighten green LED target spec to `<=508 nm` and update report prose. | `new / contradicts section.md` (`~510 nm` in both designs) |
| **AG-29** | Minor | Confirmed | **Cost model Option B omits spares/MOQ rounding on split BOMs & omits conformal coating (`$3.81/bd`); `d18650` `section.md` prose cost check disabled (`cost_text_checked: false`)** | `report/cost_model.py`, `d18650/report/section.md` L176, L254, `d18650/combined/fab/jlcpcb/quote.md` L3118, `step1_wrap2.txt` L86–88. Splitting 10-board combined line totals understates small-part MOQ/spares cost on Option B; outdoor use requires adding conformal coating (`$38.07 / 10 boards`); `cost_text_checked: false` leaves `d18650` cost text unvalidated against `cost_model.py`. | Quote dedicated `nav`/`stern` BOMs directly before Option B build; include conformal coating option in cost comparison; restore `cost_text_checked`. | `known (coating)` + `new` (`cost_text_checked: false`, split BOM MOQ) |
| **AG-30** | Minor | Confirmed | **Documentation/fab hygiene: `preliminary` working tree lacks generated `netlist.md`; `preliminary/pcbway` `quote.md` counts (`84 SMD`) lag current files (`89 SMD`)** | `designs/preliminary/combined/kicad/` (no `netlist.md`), `designs/preliminary/combined/fab/pcbway/quote.md` L2999 (`33 unique, 89 SMD, 1 TH` current vs `84 SMD` submitted). | Regenerate/commit `preliminary/combined/kicad/netlist.md` if kept active; update `pcbway/quote.md` upon re-submission. | `new` |

---

### 3. Earlier conclusions disagreed with

#### 3.1 Challenged `Decided`, `Acceptable`, and dismissed conclusions

| Prior item | Earlier conclusion | Reason disagreed with | Linked finding |
| --- | --- | --- | --- |
| **`PR-N4` / `PR-N5`** (`preliminary` `design_review_2026-12-08.md` `N4`/`N5`) | Dismissed `~CLR` RC ramps as `"Harmless here (clear only)"` (`misstated as 10 ms`) and `100 nF` capacitive loads (`C12/C13`) on `U5` outputs as non-blocking `Nice to have` | `R21 = 1 MΩ, C19 = 100 nF` on `U8.~CLR` is **`100 ms`** (`~10^7×` slower than `AiP74LVC1G74`'s `10 ns/V` max rate), risking shoot-through/oscillation/mis-latch (masked by ideal `d_dff` in `logic.py`); `C12/C13` subject `U5` outputs to `~150 mA > ±50 mA` peaks on toggle. `d18650` **`DA-17`** later fixed both and noted *"The preliminary design still has the 1 MΩ and the slow edges"*, yet `preliminary/review/REVIEWS.md` never escalated `PR-N4`/`PR-N5`. | **AG-17**, **AG-27** |
| **`PX-15`** (`preliminary/review/REVIEWS.md`) | `Decided`: omit any `TP4056` battery thermistor | `heat_and_battery_2026-12-10.md` and `preliminary/sim/results_thermal.json` show closed-tube low-cell charging at `35 °C` hits **`46.9 °C`** (`43.1 °C` open-air hot case) on an un-rated `YDL 113442` pouch (`zero spec limits`), with zero `<0–10 °C` cold-charge cutoff. `d18650` rightly reversed this choice (`DA-19` NTC `TH1`). | **AG-15** |
| **`PR-N1`** (`preliminary` `design_review_2026-12-08.md`) | Rated `40 V` `B5819W` boost diodes `Acceptable` (with zero SW snubbers and `1.05 A` `SWPA4020S220MT`) | `TPS61165` OVP reaches `38 V` and switch-node ringing exceeds `40 V` under fast transients / open-LED fault, while `ILIM` (`1.2–1.44 A`) exceeds `SWPA4020S220MT` `Isat = 1.05 A`. `d18650` upgraded to `60 V` `DSK16`, `FNR5040S`, and `10 Ω + 220 pF` snubbers (`DL-3`, `DL-4`). | **AG-19** |
| **`DO-7` / `DO-8`** (`d18650/review/REVIEWS.md`) | `Decided` that `d18650` closed-tube discharge and room-air charging are thermally acceptable | `results_thermal.json` shows `hot case @ 43 °C` reaches **`60.8 °C` cell** (`> 60 °C` `NCR18650GA` limit, crossed at `42.1 °C`), while PCB copper from `U1`/`D28`/`D29` heats `TH1` to **`47.2 °C`** during `35 °C` room-air charging (`cell = 42.7 °C`), throttling to half-rate above `32.7 °C` (`27.7 °C` hot case) and stopping above `42.7 °C`. | **AG-6** |
| **`DO-16` & `d18650/report/section.md` L95** | `Decided` / prose claims `"try tape and a fin"` (`40 mm` fin ends wrong colour at `~20°`), walking back `CS-1` | Directly contradicted by `d18650/sim/results_screens.json`: even with `90°` tape + `40 mm` bow fin, `75 %, forward` leaks **`1.71 cd` red / `2.23 cd` green at `-10°`** and **`0.45 / 0.60 cd` at `-20°`** (`full diffuser`: `4.20 / 5.43 cd` at `-10°`, `1.07 / 1.36 cd` at `-20°`), failing COLREG `1–3°` cut-offs. `CS-1` (`enclosure_optics_2026-12-09.md`) remains correct that a translucent diffusing sleeve cannot achieve a `3°` cut-off. | **AG-2**, **AG-13** |
| **`DA-5`** (`d18650/review/REVIEWS.md`) | `Decided` status line still cites `4.4 cd` dead ahead | Current `results_range_levels.json` gives `T75 l42 = 3.61 cd` (`25 °C`, `79%` pass) / `3.16 cd` (`43 °C`, `49%` pass) and `l18 = 1.85 / 1.61 cd` (`0%` pass) after the matched `111/66 mA` changes. | **AG-4** |
| **`DL-15`** (`d18650/review/REVIEWS.md`) | Claims sidelights `"dim to 78%"` down to `3.0 V` cutoff | `power_paths_2026-12-09.md` L49 explicitly flagged `TPS61165` max `UVLO = 2.5 V`, yet `d18650/sim/drivers.py` kept `2.20/2.27 V`, hiding that `nav_3V0_worst` drops `VIN_driver` to **`2.456 V` (`< 2.5 V`)** — risking premature boost dropout instead of smooth dimming. | **AG-9**, **AG-27** |
| **`PR-F1` / `mask_color_2026-12-09.md` / `pcbway_mask_bridge_2026-12-09.md`** | `mask_color` recommends `"don't change the order"`; `pcbway_mask_bridge` cites `14c8fd9`; `preliminary/REVIEWS.md` lists `14c8fd9` chronologically after `752566b` | `git show` proves `14c8fd9` was committed at **`07:59:18` on `2026-12-08`** (`85` parts, `84 SMD + 1 TH`), matching `pcbway/quote.md` L5 (`8:05 am`), *before* `7f9afa8` (`11:06 am`) and `752566b` (`1:40 pm`) added `R25`, `R26/C23`, `D32/D33`, `R2/R4=10 Ω`, fiducials, test pads, and updated `fab/pcbway/` (`quote.md` L3 banner warns to re-upload). Keeping the `8:05 am` order ships an obsolete pre-fix board; additionally `setup.pad_to_mask_clearance=0.05` leaves `0.050 mm` dams on `U5`/`U8` (`B_Mask.gbr` `ADD23`). | **AG-14** |
| **`prefab_review_2026-12-10.md` `S1` & `U1` pinout review** (`DL-18`) | Treated `U1` (`IP2312U_VSET`) pinout as verified and worried about `C21` trace length (`fixed via 180° rotation in DL-18`) vs `6.5 V` max | Checked IC pin assignments without resolving `D1`/`D2` sink-vs-source polarity or `VSET` startup probe interaction with `R6+D31` (`AG-3`), and flagged `C21` return length (`5.2 mm` now) while still overlooking `D30` (`SMF5.0A`) clamping at **`6.4–9.2 V > 6.5 V`** (`AG-5`). | **AG-3**, **AG-5** |

#### 3.2 Verification of `Fixed` / `Done` claims in current files
- **Verified truly fixed on `d18650` (current KiCad netlist, PCB, and JLCPCB Gerbers):**
  - `DA-17` (`74HC14` buffering ahead of `U6.~CLR`, no capacitive output loads), `DL-3` / `DL-4` (`FNR5040S`, `60 V` `DSK16`, `10 Ω + 220 pF` SW snubbers), `DA-19` (`TH1` NTC), `DA-20` (`SSP61C` + `Q6` soft-start + `D36/R41`; `revpol.py` omits `U2.VDD` pin current via `R8` per `AG-10`), `DL-17` (`R7` moved; `R36/R39` remain documented exceptions), and **`2026-12-10 evening` `DL-18`..`DL-20`** (`C21` rotated `180°` -> `cpl.csv` `270°`, 1 via at `C8` -> `196` vias, larger jumper labels, `F.Paste` on `J1`/`J2` shell slots -> `DF-6` still `Open` for manual shell soldering `~$5 / 10 boards` unquoted).
  - **`DF-4` (`U6` `0.5 mm` pitch mask web):** Verified directly in `d18650/combined/fab/jlcpcb/gerbers.zip` (`boatlight-B_Mask.gbr` `%ADD29`, `0.350 mm` pad height -> **`0.150 mm` web** `> 0.130 mm` JLCPCB white-mask minimum), whereas `d18650` board-wide `pad_to_mask_clearance` remains `0.05` and only per-pad overrides protect `U6`.
  - **`DL-9` (`U4.4`, `R20.1`, `J2.B5`, `R25.1` in-pad vias, fixed `7b8dc2d`):** Verified `0` intersecting vias on all four pads in `d18650` PCB.
  - **Nuance on `DL-8` & `prefab_review` `O6`:** `BT1.1` (`7.77 x 7.35 mm` surface-mount spring pad) still has **`4` via centers strictly inside + `1` overlapping the copper boundary** (`5` intersecting vias total), and `TP2.1` (`1.5 x 1.5 mm`, no solder paste) has **`1` via center inside** (`0.1 mm` offset) + `1` on its copper edge; neither poses a normal SMD paste-wicking hazard, though `BT1.1` still contains vias.
- **Verified in `preliminary` repo/fab files (`7f9afa8` / `752566b`) vs submitted order:**
  - `PR-M2` (`R25`), `PR-S1` (`R21=1 MΩ`), `PR-S2` (`D32/D33`, `R2/R4=10 Ω`), `PR-S3` (`R26/C23`), and `PR-S6` (`J1` moved) are verified present in `preliminary` KiCad files and `2026-12-08T13:35:13` `pcbway/gerbers.zip`, **but `quote.md` indicates the `8:05 am` (`14c8fd9`) PCBWay upload preceded those fixes** (`AG-14`).

#### 3.3 Cross-design gaps (`d18650` fixes still open in `preliminary`, and new `d18650` regressions)
- **`preliminary` still lacks six `d18650` improvements:** (1) `DA-17` Schmitt buffering + removing `100 nF` capacitive loads (`AG-17`), (2) `DA-19` battery thermistor `TH1` (`AG-15`), (3) `DL-3`/`DL-4` `FNR5040S` + `60 V` Schottkys + SW snubbers (`AG-19`), (4) `DF-4` per-pad `0` mask clearance on `0.5 mm`-pitch `VSSOP-8` (`U5`/`U8` still have `0.050 mm` dams, `AG-14`), (5) `DF-1`/`DF-2` CPL rotation audit (`PR-M1` `Open`), and (6) `DA-20` `20–80 ms` brownout ride-through + higher-rated (`150 mA`) red LEDs / `8 h` jumper (`AG-18`, `AG-22`, plus `screens.py` sector-cutoff evaluation).
- **`d18650` introduced three issues absent in `preliminary`:** unverified `IP2312U_VSET` `D1`/`D2`/`VSET` pin behavior (`AG-3`; `TP4056` open-drain `CHRG`/`STDBY` is unambiguous), `D30` `SMF5.0A` clamping above `U1` `6.5 V` max (`AG-5`; `TP4056` `8 V` max behind `B5819W`), and hotter `60.8 °C` discharge / board-heated `TH1` throttling (`AG-6`).

---

### 4. Which design to build first, and why

**Build `designs/d18650` first (prototype batch of 5–10 boards at JLCPCB), AFTER resolving `AG-3` (`IP2312U` `D1`/`D2` datasheet check) — and immediately cancel/hold the `2026-12-08` `preliminary` PCBWay order (`AG-14`).**
- `d18650` already solves six serious engineering risks present in `preliminary`:
  1. `74HC14` Schmitt buffering ahead of `AiP74LVC1G74` `~CLR` (`AG-17` fixed) and eliminates `U5` capacitive surge driving `100 nF` caps (`SW2` replaced by clean `J4` jumper).
  2. Proper NTC temperature-monitored `1.5 A` buck charger (`IP2312U` + `TH1` vs `TP4056` `TEMP=GND` + `0.78–1.28 W` linear dissipation on an un-rated LiPo pouch, `AG-15`).
  3. Proper `TPS61165` boost ratings (`FNR5040S` inductors, `DSK16` `60 V` Schottkys, `10 Ω + 220 pF` SW snubbers vs `SWPA4020S` + `B5819W` `40 V` un-snubbed, `AG-19`).
  4. `3300–3450 mAh` unprotected standardized cell (`NCR18650GA`, US-stocked, full specs/Sandia data, `11.6 Wh`) vs un-spec'd `1800 mAh` pouch with uncertain JST-PH wire polarity (`AG-20`).
  5. Higher-current `150 mA`-rated red LEDs (`12x`) + selectable `8 h` jumper (`J3`), avoiding `preliminary`'s `13.3 mA < 30 mA` green under-drive issue (`AG-18`).
  6. `0.150 mm` solder-mask dams on `U6` (`DF-4`, verified in `B_Mask.gbr` `%ADD29`) pass JLCPCB's `0.13 mm` white-mask rule cleanly, unlike `preliminary`'s `U5`/`U8` (`0.050 mm` dams via `pad_to_mask_clearance = 0.05`, `PX-13`, violating PCBWay's `0.22 mm` limit).
- **Exception before ordering `d18650`:** Confirm `IP2312U_VSET` (`C605432`) `D1`/`D2` polarity (`AG-3`) and measure a RowKraft tube's wall scattering & bore ID (`AG-26`, `AG-12`) first if hardware is already in hand — optics and sector screens (`AG-2`, `AG-4`) are the decisive blockers for final legal compliance, and building one `d18650` prototype validates power, thermal, switching, and enclosure illumination simultaneously.

---

### 5. Measurements for the first boards, in priority order

1. **RowKraft enclosure optical & mechanical baseline (before/on Day 1, `AG-2`, `AG-4`, `AG-26`, `AG-12`):** Measure actual tube inner diameter/wall thickness, forward vs diffuse transmittance (`T`, lobe width at `0–90°`), mechanical fit of populated `d18650` + `18.6 mm` NCR18650GA (`+1.46 mm` nominal gap), and check `BT1` `+`/`-` clarity.
2. **Goniometric light intensity & horizontal/vertical sector cut-off sweep (`AG-2`, `AG-4`, `AG-11`):** Measure with a calibrated lux meter at `1 m` (`1 lux = 1 cd`) on `0°` dead ahead, `-30°..-1°` wrong side, `+22.5..112.5°..140°` aft, `±5°`/`±25°` elevation, and stern `0..180°`, both **cold** and **thermally soaked in the closed tube** (`~30–45 min`, `25 °C` & `~43 °C` box) — with and without internal baffles / external black tape & bow fin — plus spectrometer/colorimeter check of green wavelength (`<=508–509 nm`, `AG-28`).
3. **`U1` (`IP2312U_VSET`) charger & `D1`/`D2`/`VSET` check (`AG-3`, `AG-5`, `AG-6`, `AG-8`):** Power `VBUS` via current-limited `5.0 V` bench supply *before* cell insertion; verify charge termination voltage (`4.20 V`, confirming `D1/VSET` is not accidentally latched to `4.30–4.40 V`), `D31`/`D32` LED indicator operation during precharge/CC/CV/full, input VIN-DPM behavior on `500 mA` / `1 A` / `2 A` USB sources, `U1.VIN` hot-plug overshoot (`D30` `SMF5.0A` clamping), and `TH1` temperature cutoffs (`~11 °C` cold ice bath, `~45 °C` half-rate, `~48 °C` hot cutoff) vs cell skin temperature.
4. **Closed-tube thermal & runtime soak test (`AG-1`, `AG-6`):** Log cell surface (`T_cell`), `TH1`, red/green LED pads, `U3`/`U4`, and `U1`/`D28` temperatures plus exact cell current (`nav`, `nav 8h`, `stern`) to `U9` cutoff (`2.94–3.06 V` @ `BAT_RAW`) at `25 °C` and inside a `43 °C` heated chamber. Verify `NCR18650GA` stays `<= 60 °C` and actual runtime vs `4.7 h` / `8.4 h` / `7.5 h`.
5. **Driver `SW` waveforms, `UVLO` cutoff, and stern-to-nav hot swap (`AG-9`, `AG-11`):** Scope `SW_RED`, `SW_GW`, `VOUT_RED`, `VOUT_GW`, `FB_GW`, and `VIN_driver` down to `U9` `3.0 V` trip (`verify U3 doesn't enter UVLO chatter at ~3.05 V`) and while toggling `J4` stern->nav under load (`check FB_GW < 3.0 V` and LED surge `< 1 A`).
6. **Reverse-cell & fault tests (on 1 sacrificial/test board, `AG-10`):** Test reversed `4.2 V` cell without USB (`D33` ON, `VBAT` & `DW_VCC` negative voltage/current in `R8`/`U2`) and USB connected before reversed `4.2 V` cell (`VM` peak on `U2`), plus tripped `2.3 V` cell recovery.
7. **Moisture / splash test (`AG-7`):** Verify jumper cap retention and test conformal-coated vs uncoated response to condensation / spray across `J3`/`J4` and USB-C receptacles.

---

### 6. What is sound, and what could not be checked

#### What was verified sound
- **KiCad netlist/PCB/fab parity (both boards):** `kicad-cli sch erc --severity-error` = `0` errors; `kicad-cli pcb drc --schematic-parity --severity-all` = `0` unconnected pads, `0` footprint errors (`106` / `80` `lib_footprint_issues` warnings only due to external library table path). `d18650/combined/kicad/netlist.md` matches schematic (`netlist_md.py --check` exit `0`).
- **Component footprints & pad geometries:** Verified `bow_light_fp.pretty` and standard KiCad footprints match `LCSC`/`MPN` pinouts and polarities for `LED_PLCC_2835_REV` (`1=K, 2=A`), `LED_PLCC-2_3528_TOGIALED` (`1=K, 2=A`), `LED_OSRAM_OSLON_Signal_CRBP_3x3mm`, `LED_Samsung_LM301H_3030`, `SN74LVC1G14DBVR`, `74HC14D`, `TPS61165DBVR`, `TP4056`, `IP2312U_VSET`, `XB5352A`, `SSP61CN3002MR`, `TPV803S-3STR`, `AiP74LVC1G74YA8`, `AO3400A/3401A/3422`, `BH-18650-B1BA002`, `TYPE-C 6PFS 4J-H7.5 IPX8`, `S2B-PH-K-S`, and `X4611WRS-03I-C40D28`.
- **`d18650` fab & placement files:** Re-verified against the `2026-12-10 20:40` evening export (`DL-18`..`DL-20`, `DF-6`): ERC `0`, DRC `0` unconnected/`0` footprint errors (`106` local `[lib_footprint_issues]`), and all 12 files in `d18650/combined/fab/jlcpcb/gerbers.zip` match fresh `kicad-cli` output byte-for-byte apart from `CreationDate` lines; `B_Mask.gbr` `%ADD29` confirms `0.150 mm` solder-mask dams on `U6` (`DF-4`), and PCB inspection confirms `DL-9` (`U4.4`, `R20.1`, `J2.B5`, `R25.1`) has `0` intersecting vias (`BT1.1` has `4` inside + `1` edge via, `TP2.1` has `1` inside + `1` edge via with no paste per `DL-8`/`O6`). BOM (`124` parts, `39` LCSC numbers, `318` Cu solder joints excluding the `9` paste-only center pads on `D1–D3`; `DF-6` `J1`/`J2` 8 shell slots need top-side manual fill not yet in `$261.90`) matches `quote_lines.json`, and `cpl.csv` reflects `C21` `270°`. *(Note: after `DL-19` via addition, `results_thermal.json` / `results_range_levels.json` keep `3.16 cd` `@43 °C` while `section.md` / `heat_and_brightness_2026-12-10.md` read `3.15 cd`.)*
- **Step 2 comparison sources:** Checked `REVIEWS.md`, `common/REVIEWS.md`, `designs/d18650/review/REVIEWS.md`, `designs/preliminary/review/REVIEWS.md`, all three summary PDFs (`Shared`, `d18650`, `Preliminary`), all linked `review/*.md` notes, `common/enclosure/` notes, and git commits (`14c8fd9`..`4bc199d`).
- **`d18650` power-path & logic core:** `U5` (`74HC14`) cleanly debounces `SW1` and double-inverts `U9` (`PWR_CLR`) before `U6.~CLR`; `Q6` soft-start (`R25 100k, C15 100nF`) limits inrush; `D34–D36` / `R34–R35+C25–C26` snubbers and `22 µH` `FNR5040S` boost stages regulate cleanly across nominal battery voltages (`4.2–3.1 V`).
- **Cost & chromaticity engines:** `report/cost_model.py` (`--design d18650`, `--design preliminary`) exits `0` with consistent arithmetic against `quote.md` and `quote_lines.json`; `common/enclosure/calc/chroma.py` accurately implements CIE 1931 color boundaries for `33 CFR 84.13`.

#### What could not be checked
- **Full `C605432` (`IP2312U_VSET`) PDF datasheet schematic/electrical table:** LCSC PDF was not downloaded (`no download without user approval`); local `%APPDATA%/konnect/jlcpcb.db` was absent (`jlcpcb.db exists: False`), leaving `D1`/`D2` sink-vs-source polarity and `VSET` resistor threshold behavior `Suspected` (`AG-3`).
- **Unverified third-party cell datasheet (`YDL 113442`):** Manufacturer product link has no downloadable cell spec (`no temp/internal-R spec`).
- **Actual RowKraft enclosure optical & mechanical sample:** Neither the plastic wall's true transmittance/lobe width nor the exact internal diameter (`~55–57 mm`) and RowKraft LED spectra/currents (`estimated` in `common/enclosure/`) have been measured physically.
- **Re-running heavy Monte Carlo / SPICE transient suites locally (`drivers.py` ~10 min, `thermal.py`/`brightness.py` ~40 min, `screens.py` ~3 min):** Only `revpol.py` (`d18650` and `preliminary`), `chroma.py`, `cost_model.py`, `netlist_md.py`, `kicad-cli` exports/ERC/DRC, and custom geometry/Gerber/BOM/CPL audit scripts were executed directly; `results_thermal.json`, `results_brightness.json`, `results_range_levels.json`, `results_drivers.json`, and `results_screens.json` were verified by inspecting their simulation scripts and JSON outputs.
- **`Boat Light Design Report.pdf` binary layout & `3D` STEP clearances:** Reviewed all Markdown/Python report sources (`front.md`, `section.md`, `build.py`, `cost_model.py`) and geometric board/cylinder dimensions mathematically rather than inspecting every page raster of the compiled PDF or interactive 3D CAD viewer.
- **Full text of `ABYC C-5` & `ISO 19009`:** Checked `33 CFR 84.13–84.16`, `COLREG Rule 25(d)(ii)`, and `ISO 19009` primary specs (`5.4 cd` `2 nm`, `12.5%` cutoff, `-25..+55 °C`, `IP66`) from references/search rather than the licensed full standards text.

### Prompt for this review

````markdown
Do an independent engineering review of this repository (C:\Users\Jim\repos\rowing_lights): two alternative designs for rowing-shell navigation lights. Find real mistakes before boards are built or ordered. No board has been built or tested.

## Designs

- designs/d18650: one 18650 cell, IP2312U charger, two TPS61165 LED drivers, jumpers for nav/stern and 8-hour mode. Quoted at JLCPCB, not ordered.
- designs/preliminary: 1800 mAh LiPo pouch, TP4056 charger, three TPS61165 drivers, power and mode buttons. PCBWay order submitted 2026-12-08: flag anything that justifies contacting them.

Only combined/ has a schematic and layout; nav/ and stern/ are cost estimates. Review both designs in equal depth, plus common/ (optics, simulation, enclosure, fab) and report/ (cost model, report text).

Requirements:
- Drop-in replacement for the RowKraft Beacon board (55 x 109 mm) in its enclosure, an unsealed white translucent tube
- Red and green sidelights at the bow, white light at the stern
- Sidelight range 2 nm for boats of 12 m and over, 1 nm below 12 m
- Nav runtime 6 h
- Works on a 43 °C (110 °F) night
- Cost target $35, board alone (RowKraft's price)

## Rules

- Follow the "Ground rules" in AGENTS.md. Never edit KiCad files.
- Review only: don't change, commit or push anything. The only file you may create in the repository is common/antigravity_review.md.
- Review the working tree, including uncommitted changes. Record the commit hash and `git status`.
- The board may be open in KiCad, and many scripts overwrite their results, so run kicad-cli, simulations and other scripts only on a copy in a temp folder. Leave out .venv and .venv-cad; call the original .venv Python by full path.
- No orders, uploads or quote requests. Ask before downloading a file; reading datasheets online is fine.

## Step 1: independent review

Don't open any REVIEWS.md, review/ folder or review summary PDF yet. Work from the schematics, boards, fab files, code and manufacturers' datasheets. Treat design.json, the report and READMEs as claims to check.

For the circuits, read d18650's combined/kicad/netlist.md; for preliminary, export a netlist from the copy with `kicad-cli sch export netlist` (C:/Program Files/KiCad/10.0/bin/kicad-cli.exe).

1. Circuit: each IC's pinout, ratings, operating range and external parts against its datasheet; charging, cell protection, reverse polarity, USB-C inputs, power on/off, low-battery cutoff, mode selection, LED drive. Cover every state: dead, tripped or reversed cell, with and without USB, mode change while lit.
2. Safety: short circuits, single-part failures, charging temperature, heat in the closed tube, water on the board.
3. Layout: ERC, DRC with schematic parity, footprints and pin numbers against datasheets, LED and diode polarity, current paths, switching loops, thermal copper, clearances, mechanical fit.
4. Fab files: gerbers, drills, BOM and placement against the current schematic and board. The d18650 cpl.csv rotations are hand-corrected, so differing from a KiCad export is not in itself an error.
5. Optics and rules: light model and assumptions, sector cut-offs, colour and claimed ranges, against the actual text of the COLREGs and US Inland Rules.
6. Simulations, thermal model, runtime: do they match the current circuit, are the assumptions sound, do the conclusions follow? Recalculate the key figures yourself.
7. Cost and report: arithmetic, like-for-like comparison with RowKraft, figures that disagree between the report, design.json, quotes and READMEs.

Save these findings to common/antigravity_review.md before step 2.

## Step 2: compare with earlier reviews

Read REVIEWS.md, the three summaries it links to and their source documents. Then:
- Mark each finding as new, known (give the ID) or contradicting an earlier conclusion.
- Check that items marked Fixed or Done really are in the current files.
- Challenge decisions you think are wrong, with reasons. "Decided" means I chose it, not that it is correct.
- Check whether a problem fixed in one design remains in the other.
- Don't delete step 1 findings; if you change your mind, mark them withdrawn and say why.

## Evidence

- Each finding needs the file, the part, net or line, the calculation or datasheet section, and the conditions under which it fails.
- Label it Confirmed (you verified it) or Suspected (say what would settle it). Try to disprove serious findings first.
- If you can't find a datasheet or run a check, say so; never guess.
- Don't pad. If an area is sound, say what you checked and move on.

## Report (common/antigravity_review.md)

1. Verdict per design, with main reasons: ready to build, ready after listed fixes, or not ready.
2. Findings tables for each design and for shared items, most serious first: ID (AG-1, ...), severity, Confirmed/Suspected, finding, evidence, suggested fix, new/known. Severity: Critical = safety hazard or board won't work; Major = misses a requirement or likely to fail in use; Minor = worth fixing, doesn't block a build.
3. Earlier conclusions you disagree with.
4. Which design to build first, and why.
5. Measurements for the first boards, in priority order.
6. What you found sound, and what you could not check.

Finish by replying with both verdicts and the five most important findings.
````

The review stopped partway at a usage limit and was resumed in the same conversation with this message:

````text
You were stopped by a usage limit; the plan has been raised. Continue the review in C:\Users\Jim\AppData\Local\Temp\claude\s\816277587192\scratchpad\antigravity_prompt.md from where you stopped. Re-read that file first; all of its rules still apply. The working tree has changed since you stopped at 16:06, through other work that is not yours: run git status, refresh your temp copy, and recheck anything that relied on design.json, common/optics, the d18650 simulation results or the report text. The KiCad schematics, boards and fab files have not changed. There are also new documents in designs/d18650/review: do not open them until step 2. Save your step 1 findings to common/antigravity_review.md as you go, so that another stop loses nothing.
````
