# Antigravity reviews of preliminary

Reviews of the preliminary design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-14 | [preliminary independent review](#2026-12-14-preliminary-independent-review) | AG-87 to AG-100 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-60, AG-66, AG-67 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-10 | [Both designs](#2026-12-10-both-designs) | AG-1 to AG-30; here: AG-14 to AG-30 | Gemini 4 Hydrogen (XHigh), in the Antigravity app | `4bc199d` plus uncommitted changes |

---

<a id="2026-12-14-preliminary-independent-review"></a>

## 2026-12-14: preliminary independent review (AG-87 to AG-100)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `d2acfd9` plus uncommitted changes that only moved review documents, at the user's request ("start independent ag-n reviews of each design"). The four designs were reviewed at the same time, each by its own run, in 6 to 8 minutes. It had no shell: it was given today's ERC and DRC reports, the design's git log and its file list, and used its file tools only. It changed no file in the repository. It numbered its findings P-1 to P-14, so that the four runs could not collide; they became AG-87 to AG-100 when the review was filed, and nothing else in its text was changed. The prompt it was given follows it; "P-1" there is the number AG-87 here.

### Review metadata

- **Model:** Gemini 4 Neon (Medium reasoning effort)
- **Repository commit:** `d2acfd9` on `main` (plus uncommitted review-document moves)
- **Design reviewed:** `designs/preliminary` (`combined/` laid out; `nav/` and `stern/` cost estimates only)
- **Method:** Independent static review of `netlist.md`, KiCad 10 ERC/DRC reports (`combined_erc.rpt`, `combined_drc.rpt`), `boatlight.kicad_pcb` (header, stackup, sample footprints), custom `.kicad_mod` footprints, 3D board renders (`boatlight_starboard.png`, `boatlight_port.png`), JLCPCB and PCBWay fab files (`bom.csv`, `cpl.csv`, `positions.csv`, `parts.csv`, `quote.md`, `fab/README.md`), `design.json`, `board.json`, `References.md`, `report/section.md`, and `sim/` (`README.md`, `logic.py`, `cases_*.json`, `results_*.json`). Completed and saved before reading any prior review documents (Step 1), then cross-checked against `designs/preliminary/review/` (`REVIEWS.md`, `design_review_2026-12-08.md`, `antigravity_review.md`, `antigravity_review_response.md`) and `common/SharedReviewSummary.md` (Step 2).

### 1. Verdict

**Not ready to order as prototypes.** Two critical/high blockers must be fixed before fabrication, plus several electrical and assembly issues:

1. **Red and green LEDs are on the wrong faces (AG-87 / Known `PX-20`):** With the LED edge (`x = 0.8 mm`) facing the bow and the top (`y = 0`) up, `F.Cu` (green LEDs) faces port and `B.Cu` (red LEDs) faces starboard — reversed from COLREGs. The board cannot be turned 180° without putting the LEDs on the stern edge behind the battery.
2. **JLCPCB placement file (`fab/jlcpcb/cpl.csv`) has unverified rotations (AG-88 / Known `PR-M1`, `PR-S9`):** As `fab/README.md` notes, rotations are raw KiCad exports without JLCPCB orientation corrections, and the red LEDs (`C2827311`) have a non-standard reversed pinout. Ordering as-is risks misoriented ICs, diodes, and LEDs.
3. **Charging safety and reliability (AG-89 / New, AG-90 / Known `PX-14`, `PX-15`, `AG-15`):** `TP4056` has no load sharing (leaving the light on while charging draws 161–287 mA, exceeding the ~58–60 mA C/10 termination threshold and floating the LiPo at 4.20 V indefinitely) and no temperature sensing (`TEMP` tied to GND on an uncharacterized YDL 113442 cell with no datasheet).
4. **Fab quotes are stale (AG-98 / Known `PR-F1`, `BO-1`):** Both JLCPCB and PCBWay quotes predate the addition of `R25`, `R26`, `C23`, `D32`, `D33` and the `R2`/`R4` value change; PCBWay's order was cancelled.

---

### 2. Findings

| ID | Short title | Severity | Status | Board(s) | Earlier review |
| --- | --- | --- | --- | --- | --- |
| AG-87 | Red and green LEDs are on the wrong faces (port/starboard swapped) | Critical | Proven | `combined` | Known (`PX-20`, `FR-1`) |
| AG-88 | `fab/jlcpcb/cpl.csv` has unverified rotations for polarized parts and reversed-pinout red LEDs | High | Proven | `combined` | Known (`PR-M1`, `PR-S9`, `BO-1`) |
| AG-89 | No load sharing on TP4056: light ON while charging prevents termination (continuous 4.2 V float) | High | Proven | `combined`, `nav`, `stern` | **New** |
| AG-90 | No battery temperature protection (`U1.TEMP` grounded) and no YDL 113442 datasheet | High | Proven | `combined`, `nav`, `stern` | Known (`PX-14`, `PX-15`, `AG-15`) |
| AG-91 | `U5` CMOS outputs directly drive 100 nF capacitors (`C12`, `C13`) without series resistors | Medium | Proven | `combined` | Known (`PR-N5`, `PX-18`, `AG-17`) |
| AG-92 | Non-Schmitt `~CLR` inputs (`U5.6`, `U8.6`) driven by 10–100 ms RC ramps violate 74LVC1G74 transition-rate limits | Medium | Suspected | `combined`, `nav`, `stern` | Known (`PR-N4`, `PX-18`, `AG-17`) |
| AG-93 | Button debounce (`R20`/`C18`, `R8`/`C16`, τ = 4.7 ms) is shorter than KSC641JLFS max 10 ms bounce and shorts caps directly | Medium | Suspected | `combined`, `nav`, `stern` | **New** |
| AG-94 | VBUS Schottky OR-ing (`D28`/`D30`) reduces TP4056 dropout headroom on low-voltage USB sources | Medium | Proven | `combined`, `nav`, `stern` | Known (`PR-S7`, `AG-15`) |
| AG-95 | No optical sector cut-off screens and red 2 nm margin lost when warm or with non-ideal tube wall | Medium | Proven | `combined`, `nav`, `stern` | Known (`PR-M3`, `PX-16`, `PX-17`, `AG-16`) |
| AG-96 | `J2` battery connector polarity unverified against YDL 113442 and ambiguous `+` silkscreen | Medium | Suspected | `combined`, `nav`, `stern` | Known (`PX-19`, `AG-20`); silkscreen ambiguity **New** |
| AG-97 | `TPS61165` `CTRL` held at `VBAT` while `VIN` (`VLED`) is 0 V in OFF state (parasitic drain, undocumented back-power risk) | Low | Suspected | `combined` | Partly Known (`PR-S4`); back-power check **New** |
| AG-98 | Both vendor quotes are stale (predate 5 added parts) and `boatlight.kicad_pcb` title block is stale ("6x red") | Low | Proven | `combined` | Known (`PR-F1`, `PR-S11`, `AG-14`, `AG-67`, `BO-1`) |
| AG-99 | Silkscreen overlaps, upside-down designators, and hidden `L3` reference | Low | Proven | `combined` | Partly Known (`PR-F9`); `R24C22`, `Q3`, hidden `L3`, inverted refs **New** |
| AG-100 | Fiducials (`FID1`–`FID6`) placed 2.7 mm from board long edges | Info | Proven | `combined` | **New** |

#### AG-87: Red and green LEDs are on the wrong faces (port/starboard swapped)
- **Severity:** Critical | **Status:** Proven | **Board(s):** `combined` | **Earlier review:** Known (`PX-20`, `FR-1`)
- **Evidence:** In `combined/fab/jlcpcb/cpl.csv`, `combined/board.json`, and `boatlight_starboard.png` / `boatlight_port.png`, the three green LEDs (`D1, D3, D5`) are on `F.Cu` (top) at `x = 12.5 mm`, and the eight red LEDs (`D7, D9, D11, D25–D27, D32, D33`) are on `B.Cu` (bottom) at `x = 8.0 mm`. The board outline spans `x = 0.8` to `55.8 mm`, `y = 0` (top/cap) to `109 mm` (bottom). When standing vertically in the tube with `y = 0` up and the LED edge (`x = 0.8 mm`) facing the bow, `F.Cu` faces **port** and `B.Cu` faces **starboard** — putting green on port and red on starboard, opposite to COLREG Rule 21. Rotating the board 180° in the tube puts red on port and green on starboard, but moves the LEDs to the stern edge behind the battery keepout (`x = 5.9–49.9, y = 72–106`), breaking forward visibility. The silkscreen labels `"STARBOARD GREEN"` on `F.Cu` and `"PORT RED"` on `B.Cu` are correspondingly inverted.
- **Recommendation:** Mirror the LED/edge layout (place LEDs near `x = 55.8 mm` so `x = 55.8` faces the bow, making `F.Cu` starboard and `B.Cu` port, or swap red and green faces), and update silkscreen labels and `board.json` optics coordinates accordingly.

#### AG-88: `fab/jlcpcb/cpl.csv` has unverified rotations for polarized parts and reversed-pinout red LEDs
- **Severity:** High | **Status:** Proven | **Board(s):** `combined` | **Earlier review:** Known (`PR-M1`, `PR-S9`, `BO-1`)
- **Evidence:** `combined/fab/README.md` (line 23) states that `fab/jlcpcb/cpl.csv` has KiCad's rotations (mirrored for bottom) and position offsets for `J1`, `J2`, `J3`, *"but no rotation corrections"*. Comparing `jlcpcb/cpl.csv` and `pcbway/positions.csv` shows raw 180° bottom-side inversions across polarized parts (`U1–U3, U5, U6, U8, U9, Q1, Q2, D7–D33, J1, J3`). In addition, `D7, D9, D11, D25–D27, D32, D33` (`S2-2835SRTA-60MA`, `C2827311`) use a reversed-polarity 2835 package where the large pad and corner chamfer are the **anode**, requiring a manual assembly note (`fab/README.md` line 25).
- **Recommendation:** Before ordering, upload `gerbers.zip`, `bom.csv`, and `cpl.csv` to JLCPCB, inspect every polarized IC, MOSFET, diode, connector, and LED in the 2D/3D placement preview, record the verified rotations in `cpl.csv`, and include the red-LED polarity assembly note.

#### AG-89: No load sharing on TP4056: light ON while charging prevents termination (continuous 4.2 V float)
- **Severity:** High | **Status:** Proven | **Board(s):** `combined`, `nav`, `stern` | **Earlier review:** **New**
- **Evidence:** In `netlist.md`, `U1.5 (BAT)` connects directly to `VBAT`, which also supplies `Q3.2 (S)` → `VLED` → LED drivers (`U2–U4`). With `R15 = 2 kΩ` on `U1.2 (PROG)`, `TP4056` charge current is ~580–600 mA and its C/10 termination threshold is ~58–60 mA. From `sim/results_drivers.json`, at `4.2 V` the light draws `287 mA` in nav mode and `161 mA` in stern mode. Because both exceed 60 mA, if the user plugs in USB while the light is on (or turns it on while charging), `U1` will never terminate and will hold the LiPo cell at 4.20 V indefinitely, causing lithium plating and cell degradation/swelling.
- **Recommendation:** Either add a power-path / load-sharing PFET + Schottky diode (or switch to a charger with power-path management), or pull `U8.~CLR` low when `VBUS` is present so the light automatically turns off whenever USB power is connected.

#### AG-90: No battery temperature protection (`U1.TEMP` grounded) and no YDL 113442 datasheet
- **Severity:** High | **Status:** Proven | **Board(s):** `combined`, `nav`, `stern` | **Earlier review:** Known (`PX-14`, `PX-15`, `AG-15`)
- **Evidence:** In `netlist.md`, `U1.1 (TEMP)` is tied directly to `GND`, disabling `TP4056`'s NTC temperature window. `design.json` (line 78–79) and `References.md` (line 61) confirm that the YDL 113442 pouch has no internal thermistor and no available manufacturer datasheet (empty download link on YDL's product page). Without temperature sensing, charging in a cold boathouse (< 0–10 °C) risks lithium plating and internal shorts, and charging in a hot environment (> 35–41 °C ambient per `results_thermal.json`) exceeds the assumed 45 °C LiPo charge limit.
- **Recommendation:** Obtain the YDL 113442 datasheet (or switch to a cell with published thermal/safety specs) and add an NTC thermistor thermally coupled to the cell (or board under the cell) wired to `U1.TEMP` to enforce a 0–45 °C (or 10–45 °C) charge window.

#### AG-91: `U5` CMOS outputs directly drive 100 nF capacitors (`C12`, `C13`) without series resistors
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined` | **Earlier review:** Known (`PR-N5`, `PX-18`, `AG-17`)
- **Evidence:** In `netlist.md`, `C12` (100 nF) is connected directly from `EN_NAV` (`U5.3 ~Q`, `U5.2 D`, `U2.2 CTRL`, `U3.2 CTRL`) to `GND`, and `C13` (100 nF) is connected directly from `EN_STERN` (`U5.5 Q`, `U4.2 CTRL`) to `GND`. `AiP74LVC1G74YA8` (`U5`) has a ±50 mA absolute maximum continuous output current rating and ~15–25 Ω output impedance; charging/discharging 100 nF directly produces ~100–150 mA transient spikes on every mode toggle, stressing `U5`'s output stage and injecting ground/supply bounce onto `VBAT`. `sim/logic.py` models `U5` outputs as ideal voltage sources behind 25 Ω, masking output-stage stress and supply bounce.
- **Recommendation:** Remove `C12` and `C13` (they are unnecessary on logic-driven `CTRL` pins; `TPS61165` already has a 2.5 ms shutdown delay), or place ≥1 kΩ series resistors between `U5` outputs and `C12`/`C13` (keeping `U5.2 D` directly on `U5.3 ~Q` before any RC).

#### AG-92: Non-Schmitt `~CLR` inputs (`U5.6`, `U8.6`) driven by 10–100 ms RC ramps violate 74LVC1G74 transition-rate limits
- **Severity:** Medium | **Status:** Suspected | **Board(s):** `combined`, `nav`, `stern` | **Earlier review:** Known (`PR-N4`, `PX-18`, `AG-17`)
- **Evidence:** In `netlist.md`, `U5.6 (~CLR)` is driven by `R9 = 100 kΩ` / `C17 = 100 nF` ($\tau = 10\text{ ms}$) and `U8.6 (~CLR)` is driven by `R21 = 1 MΩ` / `C19 = 100 nF` ($\tau = 100\text{ ms}$). Standard `74LVC1G74` `~CLR` inputs are non-Schmitt CMOS with a maximum input transition rate spec of $\Delta t/\Delta V \le 10\text{–}20\text{ ns/V}$ at 3.3 V; a 100 ms RC ramp is ~30,000,000 ns/V. While lingering in the switching threshold region for tens of milliseconds, the input stage can draw elevated shoot-through current or glitch/oscillate on noise. `sim/logic.py` models `~CLR` with an ideal `ADCB` comparator that cannot capture input oscillation or shoot-through.
- **Recommendation:** Verify clean power-on and `U9` release behavior on the bench, or buffer `PWR_CLR` / `NCLR` with a Schmitt trigger (or use a supervisor with push-pull output and smaller `C19`, removing `C19` on `U8.~CLR` since `U9` already provides a 200 ms reset pulse).

#### AG-93: Button debounce (`R20`/`C18`, `R8`/`C16`, τ = 4.7 ms) is shorter than KSC641JLFS max 10 ms bounce and shorts caps directly
- **Severity:** Medium | **Status:** Suspected | **Board(s):** `combined`, `nav`, `stern` | **Earlier review:** **New**
- **Evidence:** In `netlist.md`, `SW1` shorts `C18` (100 nF, pulled up by `R20 = 47 kΩ`) directly to `GND`, and `SW2` shorts `C16` (100 nF, pulled up by `R8 = 47 kΩ`) directly to `GND`. The recharge time from 0 V to `SN74LVC1G14` $V_{T+}$ (~0.55 × `VBAT`) is $\approx 0.8 \times 4.7\text{ ms} \approx 3.8\text{ ms}$. `sim/cases_logic.json` only tests 3 ms bounce, whereas the C&K `KSC641JLFS` datasheet allows up to 10 ms contact bounce; a 5–10 ms bounce can double-clock `U8` (turning the light right back off) or `U5`. Direct capacitor discharge through tactile contacts also causes minor contact pitting.
- **Recommendation:** Increase `R20`/`R8` (e.g., to 100–220 kΩ) or `C18`/`C16` (e.g., to 470 nF–1 µF) so recharge time exceeds 15–20 ms, and add a small series resistor (1–4.7 kΩ) between each switch and capacitor.

#### AG-94: VBUS Schottky OR-ing (`D28`/`D30`) reduces TP4056 dropout headroom on low-voltage USB sources
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `nav`, `stern` | **Earlier review:** Known (`PR-S7`, `AG-15`)
- **Evidence:** `VBUS_J1` and `VBUS_J3` feed `VBUS` through `D28` and `D30` (`B5819W`, 40 V 1 A Schottky, $V_F \approx 0.45\text{–}0.55\text{ V}$ at 580–600 mA). On a 5.0 V USB source minus cable drop (4.75–4.85 V at the connector), `VBUS` at `U1.4 (VCC)` drops to ~4.25–4.40 V. Because `TP4056` requires ~150–300 mV of dropout headroom above 4.20 V at full current, charging will drop out of CC mode early (prolonging charge time) or fail to reach full 4.20 V on saggy USB ports/cables. `D28` also runs hot (~55–65 °C board temp in `results_thermal.json` at 25–35 °C ambient).
- **Recommendation:** Use a lower-$V_F$ Schottky (e.g., 20–30 V 2–3 A Schottky with $V_F \le 0.32\text{ V}$ at 0.6 A), or evaluate whether two USB-C ports are necessary if a single port eliminates the OR-ing diode drop.

#### AG-95: No optical sector cut-off screens and red 2 nm margin lost when warm or with non-ideal tube wall
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `nav`, `stern` | **Earlier review:** Known (`PR-M3`, `PX-16`, `PX-17`, `AG-16`)
- **Evidence:** `report/section.md` (lines 281–291, 355–356) shows that: (1) without screens, ~3 cd of red and green leak 30° onto the wrong side of the bow (COLREGs require 1–3° cut-off) and the stern light shines 360° instead of 135°; (2) red dead-ahead intensity drops from 5.7 cd cold to 4.6 cd at 25 °C and **4.0 cd at 43 °C** (below the 4.3 cd 2 nm minimum) even with a 65% fully diffusing wall, and is below 4.3 cd at 25 °C with 50% diffusing or 75% forward-scattering walls (3.1 cd cold); and (3) above ~41 °C ambient, tube air exceeds the red LEDs' (`S2-2835SRTA-60MA`) 40 mA thermal derating limit.
- **Recommendation:** Measure the actual RowKraft tube wall transmission/scattering and warm LED candela on prototypes before claiming 2 nm compliance; add external/internal sector screens if COLREG cut-off is required.

#### AG-96: `J2` battery connector polarity unverified against YDL 113442 and ambiguous `+` silkscreen
- **Severity:** Medium | **Status:** Suspected | **Board(s):** `combined`, `nav`, `stern` | **Earlier review:** Known (`PX-19`, `AG-20`); silkscreen ambiguity **New**
- **Evidence:** In `netlist.md`, `J2.1 → GND` and `J2.2 → BAT_RAW`. JST-PH-2 LiPo packs are sold in both polarities depending on vendor, and YDL's product page has no datasheet (`References.md` line 61). In `boatlight_starboard.png`, the `+` silkscreen mark sits centered between the two pins on the back of `J2` with no `-` mark next to Pin 1, making visual verification error-prone. (While `Q1`/`Q2`/`D24` protect against a reversed pack, a mismatched harness still requires re-pinning every battery).
- **Recommendation:** Physically verify the YDL 113442 plug polarity with a multimeter before finalizing `J2` pinout, and place explicit `+` and `-` silkscreen marks adjacent to Pin 2 and Pin 1 respectively.

#### AG-97: `TPS61165` `CTRL` held at `VBAT` while `VIN` (`VLED`) is 0 V in OFF state
- **Severity:** Low | **Status:** Suspected | **Board(s):** `combined` | **Earlier review:** Partly Known (`PR-S4`); back-power check **New**
- **Evidence:** Because `U5` is powered from `VBAT` (always on, for mode memory) while `U2`–`U4` `VIN` is powered from switched `VLED`, either `EN_NAV` (`U2.2`, `U3.2`) or `EN_STERN` (`U4.2`) is driven to `VBAT` (3.7–4.2 V) whenever the light is OFF (`VLED = 0 V`). While `TPS61165` `CTRL` is rated to 20 V abs max, driving `CTRL` high with `VIN = 0 V` draws continuous standby current through `CTRL`'s internal pull-down (estimated ~2–9 µA in `sim/README.md`) and has unverified back-powering behavior into `VIN` across temperature.
- **Recommendation:** Measure `VLED` voltage and total `VBAT` standby current on the first prototype in both nav-stored and stern-stored OFF states; if back-powering or excess leakage occurs, gate `EN_NAV`/`EN_STERN` with `Q3` or power `CTRL` pull-ups from `VLED`.

#### AG-98: Both vendor quotes are stale (predate 5 added parts) and `boatlight.kicad_pcb` title block is stale
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined` | **Earlier review:** Known (`PR-F1`, `PR-S11`, `AG-14`, `AG-67`, `BO-1`)
- **Evidence:** `fab/jlcpcb/quote.md` (line 3) and `fab/pcbway/quote.md` (line 5) note that `R25`, `R26`, `C23`, `D32`, `D33` and the `R2`/`R4` change were added after the Dec 8 quotes; PCBWay's order was cancelled on Dec 10. `boatlight.kicad_pcb` (line 16) still lists `"B.Cu (PORT): 6x red S2-2835 625nm..."` instead of 8 red LEDs (and `2x TPS61165` instead of 3).
- **Recommendation:** Re-quote with updated files after fixing AG-87 and AG-88, and update the PCB title block.

#### AG-99: Silkscreen overlaps, upside-down designators, and hidden `L3` reference
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined` | **Earlier review:** Partly Known (`PR-F9`); `R24C22`, `Q3`, hidden `L3`, inverted refs **New**
- **Evidence:** Visible in `boatlight_port.png` and `boatlight_starboard.png`: `R24` and `C22` merge (`R24C22`); `D9`/`D25` and `D11`/`D26` overlap/are inverted; `C23`, `U8`, `U9`, `Q2`, `C15` are upside-down; `Q3` overlaps its body; `L3` reference is missing/hidden under its body.
- **Recommendation:** Clean up silkscreen placement and orientation during the AG-87 layout revision.

#### AG-100: Fiducials (`FID1`–`FID6`) placed 2.7 mm from board long edges
- **Severity:** Info | **Status:** Proven | **Board(s):** `combined` | **Earlier review:** **New**
- **Evidence:** In `boatlight.kicad_pcb` (line 314) and renders, `FID1` is at `(3.5, 10.5)`, 2.7 mm from the `x = 0.8 mm` edge (and `FID2`–`FID6` are similarly close to the long edges). JLCPCB's DFM guideline recommends ≥3.8 mm from board edge to fiducial center (though breakaway rails are added on narrow boards).
- **Recommendation:** Move fiducials ≥4 mm from the long edges when revising the board.

---

### 3. Earlier conclusions you disagree with

1. **`design_review_2026-12-08.md` §4 ("What was checked and found correct: SW1 and SW2 logic — Debounce"):** Concluded that `R20`/`C18` and `R8`/`C16` (47 kΩ / 100 nF, τ = 4.7 ms) are sound because *"a bounce must last about 5 ms to double-clock"*, and `sim/cases_logic.json` only tests 3 ms bounce. **Why I disagree:** C&K's `KSC641JLFS` datasheet specifies contact bounce up to **10 ms**, so a 5–10 ms bounce on press can double-clock `U8` or `U5`, and dead-shorting 100 nF across tactile contacts with no series resistor causes unnecessary contact wear (see **AG-93**).
2. **`PX-15` (`designs/preliminary/review/REVIEWS.md`, `Decided` — no battery thermistor on `TP4056`):** Decided to leave `U1.TEMP` grounded because charging happens with the enclosure open and users are told to charge at 10–35 °C. **Why I disagree:** Grounding `TEMP` disables **cold-charge** protection (< 0–10 °C, which causes lithium plating in a cold boathouse) as well as hot-charge protection, on a pouch (`YDL 113442`) with no published datasheet or thermal limits. Relying purely on user notes for LiPo charging safety is inadequate (see **AG-90**).
3. **`PR-N9` (`REVIEWS.md`, `Fixed`) and `antigravity_review_response.md` (`AG-20`: *"The board has a '+' at the right pin"*):** Claimed `J2` polarity marking is fixed and clearly on Pin 2. **Why I disagree:** In `boatlight_starboard.png`, the `+` silkscreen sits centered vertically between Pin 1 (top, square, `GND`) and Pin 2 (bottom, round, `BAT_RAW`) on the back of `J2`, with no `-` mark next to Pin 1 — it does not unambiguously identify Pin 2 (see **AG-96**).
4. **`PX-18` (`REVIEWS.md`, `Optional`) and `antigravity_review_response.md` (`AG-17`: *"overstated"*):** Treated fixing the 10–100 ms RC ramps on `U5`/`U8` non-Schmitt `~CLR` pins and the direct 100 nF loads (`C12`/`C13`) on `U5` outputs as optional for a prototype. **Why I disagree:** Because the board already requires a layout revision for `PX-20` (swapped red/green faces), removing `C12`/`C13` and fixing the `~CLR` edges is trivial and eliminates genuine datasheet violations that `sim/logic.py`'s ideal behavioral models cannot detect (see **AG-91**, **AG-92**).

---

### 4. What to measure on the first boards (priority order)

1. **Polarity & safe bring-up:** Verify YDL 113442 JST-PH plug polarity with a multimeter before connecting; verify `Q1`/`Q2`/`D24` reverse-polarity protection on a current-limited bench supply (both with and without USB connected).
2. **Standby current & `CTRL` back-powering:** Measure `VBAT` quiescent current and `VLED` voltage with the light OFF (both nav and stern modes stored) to confirm `U5` driving `TPS61165` `CTRL` high with `VLED = 0 V` causes no back-powering or excessive drain (expect ~20 µA typ, <80 µA max).
3. **Power-on reset, button debounce & low-battery cutoff:** Scope `VBAT`, `VLED`, `PWR_CLR`, `NCLR`, `BTN`, and `PWR_CLK` during battery insertion, repeated `SW1`/`SW2` presses (checking for bounce double-triggers and `~CLR` glitching), and slow `VBAT` ramp down through 2.93 V (`U9` cutoff and latched-off recovery).
4. **LED driver currents, efficiency & thermal:** Measure `R1||R7` (62.6 mA green), `R2||R4` (40 mA red), and `R3` (39.2 mA white) across `VBAT = 3.0–4.2 V`; run a closed-tube thermal soak at room temperature and log red LED, `U1`, `D28`, and battery temperatures.
5. **Charging with light OFF and ON:** Measure `VBUS` after `D28`/`D30` on 4.75 V and 5.0 V USB sources, charge current (expect ~580–600 mA), full-charge termination at 4.20 V, and confirm non-termination behavior if the light is left ON (AG-89).
6. **Optical intensity & sector cut-off:** Measure candela (lux at 1 m) dead ahead, abeam, and 30° past dead ahead in the actual RowKraft tube, both cold and after 30 minutes of thermal soak.

---

### 5. What I found sound, and what I could not check

**Sound:**
- **Schematic/PCB consistency:** KiCad 10 ERC (0 errors, 0 warnings) and DRC (0 violations, 0 unconnected pads, 0 footprint errors) are clean; `bom.csv`, `pcbway/bom.csv`, `parts.csv`, `cpl.csv`, `positions.csv`, and `netlist.md` all agree on the 90 BOM parts (33 lines) and exclude the 6 fiducials and 4 test pads.
- **Boost driver design:** `TPS61165` feedback resistors (`4.7||10 = 3.20 Ω` → 62.6 mA green; `10||10 = 5.0 Ω` → 40.0 mA red; `5.1 Ω` → 39.2 mA white), 22 µH `SWPA4020S220MT` inductors (peak current ≤0.40 A vs ~0.95–1.05 A $I_{sat}$ in normal operation), 50 V X7R output caps, and compact boost switching loops are well-proportioned.
- **Latched low-voltage cutoff:** Using `U9` (`TPV803S`, 2.93 V) to clear toggle flip-flop `U8` prevents low-battery oscillation when the cell rebounds after load removal.
- **Reverse-polarity protection & soft-start:** `Q1`/`Q2`/`R5`/`R25`/`D24` properly block reversed batteries (including with USB attached) while allowing `R25` to wake a tripped protection board; `R26`/`C23` soft-start eliminates turn-on inrush dips.
- **Tube mechanical clearance:** All tall components (`SW1`, `SW2`, `J1`, `J3`, `J2`, and the `44 × 34 × 11 mm` battery keepout) clear the 56.3 mm ID tube wall with comfortable margin.
- **Thermal modeling & transparency:** `sim/thermal.py` / `results_thermal.json` and `report/section.md` are thorough and candid about warm red dimming, red derating above 41 °C, and missing sector screens.

**Could not check:**
- Exact contents of the binary `gerbers.zip` archives and `thermal_board.npz` (no shell tools allowed).
- Every individual track width and clearance inside the 30,419-line `boatlight.kicad_pcb` (relied on `combined_drc.rpt` and visual inspection of the 3D renders).
- Live LCSC/JLCPCB stock, pricing, and 3D orientation database for `cpl.csv` verification.
- Physical YDL 113442 datasheet (not published by vendor) and physical RowKraft tube optical transmission/scattering.

### Prompt

````text
You are doing an independent design review of ONE hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit d2acfd9 on main, plus uncommitted changes that only move review documents). Do not modify, create or delete any file inside that repository.

The repository holds designs for rowing-shell navigation lights: a nav light (red to port, green to starboard) at the bow and a white stern light, each a 55 x 109 mm board standing in a translucent tube (56.3 mm inside, opaque screw cap over the top 15.9 mm), a drop-in replacement for the RowKraft light's board. Start with README.md, AGENTS.md ("Words the user uses" explains the board edges and coordinates) and designs/README.md.

## Design to review

designs/preliminary: one board, combined/, laid out with fab files (PCBWay and JLCPCB); nav/ and stern/ are cost estimates only. TPS61165 boost drivers on an 1800 mAh LiPo pouch cell, TP4056 charger. Not ordered; d18650 came after it.

Review only this design, including its variants. Other designs may be read for comparison, but report findings on this one only.

## Rules

- IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools, and your file write tool for the one report file named below.
- What a shell would have given you is in C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/preliminary/evidence/: git_log.txt (last 40 commits touching the design, with files), files.txt (git ls-files of the design), and for each board <board>_erc.rpt and <board>_drc.rpt (kicad-cli 10, all severities, with schematic parity, run today on copies).
- For each board read kicad/netlist.md (every part with value, LCSC, MPN, footprint, pins and nets; every net with its pins) where it exists, rather than the .kicad_sch. Read the .kicad_pcb for positions, footprints, tracks and zones. Read fab/ (bom.csv, cpl.csv, quote.md), board.json, design.json, sim/ (scripts, README and results_*.json) and the design's README or report/section.md.
- Give evidence for every finding: file, reference designators, nets, coordinates, datasheet figures, your calculation. Keep proven faults apart from suspected ones, and say what you could not check.

## Step 1: your own review

Do this BEFORE opening anything in designs/preliminary/review/, any REVIEWS.md, common/SharedReviewSummary.md, any *_review*.md file or any PDF. Check at least:
1. Schematic: every IC's pins against its datasheet figures as you know them, power path, charging and cell protection, reversed cell or reversed plug, USB input, LED currents and resistor or driver settings, on/off circuit, absolute maximum ratings, what happens at a flat cell and at first power-up.
2. Board: placement against the tube and the edges, LED faces and sides (red to port and green to starboard with the LED edge to the bow), parts under the opaque cap, courtyards, track widths against current, thermal, connectors and mechanical fit, silkscreen and polarity marks, the ERC and DRC reports.
3. Fab files: bom.csv against netlist.md (LCSC, MPN, values, footprints), cpl.csv designators, positions and rotations against the board, quote.md against the BOM, stale or missing files.
4. Requirements: brightness and range (1 nm and 2 nm), sector cut-offs, run time, charge time, cost, as the design's own documents state them, and whether the simulations and results files support the claims.
5. Variants (if any): differences from the base board that are not listed in board.json "variant_of" / "builds", and fixes made to one board and not the others.

Save your Step 1 findings in the report file before Step 2.

## Step 2: compare with earlier reviews

Now read designs/preliminary/review/ (REVIEWS.md, the dated reviews, antigravity_review.md, fable_review.md and the response files, where they exist) and common/SharedReviewSummary.md. For each of your findings add "New" or "Known (<ID>)". List earlier conclusions (Fixed, Done, Decided, or a response's verdict) you disagree with, and why. Do not delete Step 1 findings that turn out to be known.

## Report

Write the report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/preliminary/review.md (that file only). Start with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and your method. Then:
1. Verdict: is this design ready to order as prototypes, and what must be done first.
2. Findings table, then one paragraph or more per finding. Number them P-1, P-2, ... (they will be given AG numbers when filed). For each: short title, severity (Critical / High / Medium / Low / Info), proven or suspected, board(s), evidence, recommendation, and New or Known.
3. Earlier conclusions you disagree with.
4. What to measure on the first boards, in priority order.
5. What you found sound, and what you could not check.
Use heading levels ### and below. Also print a one-paragraph summary as your final answer.
````

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on preliminary: AG-60, AG-66, AG-67. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../d18650/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), [RowKraft](../../RowKraft/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), [updatedSimple](../../updatedSimple/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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
| AG-60 | Medium | Stale cost and crossover figures in `d18650` and `preliminary` prose, charts, and `SharedReviewSummary.md` |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-67 | Medium | `preliminary/combined/kicad/boatlight.kicad_pcb` title block still states `6x red` and `2x TPS61165`, contradicting the board and `PR-S11` ("Fixed") |

---

### Findings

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

#### AG-67 — `preliminary/combined/kicad/boatlight.kicad_pcb` title block still states `6x red` and `2x TPS61165`, contradicting the board and `PR-S11` ("Fixed")
- **Severity:** Medium
- **Side A (PCB title block & `PR-S11`):**
  - `designs/preliminary/combined/kicad/boatlight.kicad_pcb:16` — `(comment 3 "B.Cu (PORT): 6x red S2-2835 625nm, 3x white LM301H, 2x USB-C IPX8, TP4056, 2x TPS61165")`.
  - `designs/preliminary/review/REVIEWS.md:40` (`PR-S11`, `Fixed`) & `designs/preliminary/review/design_review_2026-12-08.md:46` — mark title-block comments as `Fixed` (leaving only date/revision open under `PR-F8`).
- **Side B (board schematic/netlist & references):**
  - `designs/preliminary/combined/kicad/netlist.md` and `designs/preliminary/References.md:75` — the board has **8x** red S2-2835 LEDs (after `PR-S2` added D32 and D33) and **3x** TPS61165 drivers (`U2`, `U3`, `U4`).
- **Which side is right and why:** The schematic and netlist (`8x red`, `3x TPS61165`) are right; `PR-S11` (commit `961c439`) ran immediately before `PR-S2` (commit `752566b`) added D32 and D33, and the `2x TPS61165` count was missed.
- **Recommendation:** Note the stale title-block comment under `PR-F8` (or reopen `PR-S11`), and update comment 3 through KiCad / `board_apply.py` if `preliminary` is ever revised for fabrication.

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

<a id="2026-12-10-both-designs"></a>

## 2026-12-10: Both designs (AG-1 to AG-30)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on preliminary: AG-14 to AG-30. The shared findings (AG-26 to AG-30) and the sections that cover both designs are in both designs' copies. The other parts: [d18650](../../d18650/review/archive/antigravity_review_2026-12-10-both-designs.md#2026-12-10-both-designs). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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

#### `designs/preliminary` — **Not ready (Do NOT build as submitted; HOLD/CANCEL PCBWay order `2026-12-08` immediately)**
- **Critical PCBWay order issue (`AG-14`):** Submitted at `8:05 am` on `2026-12-08` (`W1279800AS1V1` / `T-1V2W1279800A`, `34` parts / `84 SMD`, commit `14c8fd9` at `07:59:18`) **before** afternoon schematic/layout fixes (`7f9afa8` at `11:06`, `752566b` at `13:40`) adding `R25` (jump-start), `R26/C23` (inrush soft-start), `D32/D33` + `R2/R4 = 10 Ω` (red overcurrent fix), `FID1-6`, and `TP1-4`. Additionally `U5`/`U8` (`VSSOP-8`, `0.5 mm` pitch) have `0.150 mm` copper gaps and—via board-wide `pad_to_mask_clearance = 0.05` verified in Step 2—actual **`0.050 mm`** solder-mask dams (`B_Mask.gbr` `ADD23`), violating PCBWay's `0.22 mm` white-mask minimum (`PX-13`). *(See §3 regarding conflicting `mask_color` / `pcbway_mask_bridge` notes claiming `14c8fd9` vs `"don't change the order"`.)*
- **Electrical, safety, and compliance blockers:**
  1. **Unsafe LiPo charging (`AG-15`):** `TP4056` `TEMP` is grounded (`0–45 °C` cutoff disabled) on an un-rated `YDL 113442` pouch (`46.9 °C` closed-tube low-cell @ `35 °C`; cold-charge `< 10 °C` unprotected).
  2. **Logic reliability defects (`AG-17`):** `AiP74LVC1G74` (`U5`, `U8`) `~CLR` pins see unbuffered `10 ms` / `100 ms` RC ramps (`~10^6x` slower than `10 ns/V` max), and `U5` outputs directly drive `100 nF` capacitors (`C12`, `C13`), hidden by ideal `d_dff` models in `logic.py`.
  3. **Undersized boost passives (`AG-19`):** `SWPA4020S220MT` (`Isat 1.05 A`) vs `TPS61165` `1.2–1.44 A` `ILIM`, `B5819W` (`40 V`) vs `38 V` OVP with no SW snubbers.
  4. **Misses `6 h` nav runtime (`5.1 h`, `AG-18`), fails `2 nm` sidelights warm / forward-scattering (`AG-16`), and fails horizontal sector cut-offs (`AG-16`).**

---

### 2. Findings tables

*(Severity: **Critical** = safety hazard or board won't work / fails legal light rules where claimed; **Major** = misses a requirement or likely to fail in use; **Minor** = worth fixing, doesn't block a prototype build. Every Step 1 finding is preserved intact and tagged in `Prior review` against earlier conclusions.)*

#### B. `designs/preliminary`

| ID | Sev | Status | Finding | Evidence | Suggested fix | Prior review |
| --- | --- | --- | --- | --- | --- | --- |
| **AG-14** | Critical | Confirmed | **Submitted PCBWay order (`2026-12-08 8:05 am`) is STALE (pre-fix BOM/layout) AND `U5`/`U8` violate PCBWay's `0.22 mm` white solder-mask dam** | `designs/preliminary/combined/fab/pcbway/quote.md` L2999–3001 (`W1279800AS1V1` / `T-1V2W1279800A`, `34` parts / `84 SMD` / `1 TH`), `preliminary/References.md` L49 (`0.22 mm` white mask min), `audit_pcbs.txt` (`U5`, `U8` `VSSOP-8_2.3x2mm_P0.5mm`: `cu_gap=mask_web=0.150 mm`, `smm=0`), `audit_step3_4.txt` (`F_Cu`, `B_Cu`, `SilkS` differ from current PCB). Submitted build lacks `R25` (jump-start), `R26/C23` (soft-start vs `6.4 A` inrush dip), `D32/D33` + `R2/R4=10 Ω` (without which red runs `~53 mA` vs `60 mA` rating), `FID1-6`, `TP1-4`, and moved LEDs/`J1`. *(SH slots in `pcbway/gerbers.zip` `PTH.drl` use 2-line `G00/G01` syntax and match current pad centers.)* | **Contact PCBWay immediately to cancel or hold `W1279800AS1V1` / `T-1V2W1279800A`.** Do not fabricate `preliminary` as submitted; if rebuilding `preliminary`, re-upload current files AND address `0.150 mm` dams (change `U5/U8` package or drop white mask). | `known (PX-13)` + `contradicts PR-F1, mask_color, pcbway_mask_bridge` *(Step 2 check confirms board-wide `pad_to_mask_clearance=0.05` shrinks `U5`/`U8` dams to **`0.050 mm`** in `B_Mask.gbr`, and `14c8fd9` is `07:59 am` pre-fix)* |
| **AG-15** | Critical | Confirmed | **No battery temperature protection (`U1` `TP4056` `TEMP` grounded) on un-rated `YDL 113442` pouch (`46.9 °C` closed tube @ `35 °C`, zero cold-charge cutoff) + tight linear dropout** | `preliminary_netlist.md` L266–268 (`U1.1 TEMP -> GND`, `R15=2 kΩ` -> `580 mA`), `designs/preliminary/design.json` L1757 (`no datasheet / limits`), `preliminary/sim/results_thermal.json` L570, L666 (`charge_low_cell @ 35 °C`: `40.7 °C` open air, `43.1 °C` hot case, `46.9 °C` closed tube `>45 °C`), `TP4056` datasheet (`Rds(on) ~0.6 Ω`). Cold (`<10 °C`) charging risks lithium plating; hot (`>45 °C`) charging risks swelling/rupture with zero vendor thermal guarantees. Also `4.75 V` USB minus `B5819W` (`~0.4 V`) leaves `4.35 V` vs `4.2 V + 0.58 A * 0.6 Ω = 4.55 V` (`~1.1–1.3 W` linear heat). | Add NTC sensing on `U1.1` (`TEMP`) thermally coupled to the pouch and obtain YDL's cell specification (or prefer `d18650`'s `NCR18650GA` + switching charger + `TH1`). | `contradicts PX-15` (`Decided` no thermistor; fixed in `d18650` `DA-19`) |
| **AG-16** | Critical | Confirmed | **Unscreened sidelights fail COLREG horizontal sector cut-offs (`1–3°`), and `2 nm` (`>=4.3 cd`) fails dead ahead at `43 °C` (`4.0 cd`) and on forward-scattering tubes (`3.1 / 4.0 cd` cold)** | `designs/preliminary/design.json` L1734–1750, `preliminary/report/section.md` L281–290, L353. Cylinder model (`65 %` full diffuser): `5.7 cd` cold red drops to `~4.6 cd @ 25 °C` and **`4.0 cd @ 43 °C`** (`<4.3 cd`); `75 %, forward` gives `3.1 cd` red / `4.0 cd` green **even cold** (`~2.2 cd` red warm). Zero sector cut-off baffling/analysis is present (`~all-round` bleed across bow & forward stern white). | Measure enclosure optics, add sector baffling, and increase red LED count/power (e.g. `12` higher-rated LEDs as in `d18650`) before claiming `2 nm` compliance. | `known (PR-M3, CS-1)` (`PR-M3` `Open`) |
| **AG-17** | Major | Confirmed | **`U5`, `U8` (`AiP74LVC1G74YA8`) `~CLR` inputs violate `10 ns/V` max edge rate by `~10^6x` (`10 ms` / `100 ms` RC ramps), and `U5` outputs drive `100 nF` caps (`C12`, `C13`) directly** | `preliminary_netlist.md` L278–289 (`U5.6 -> R9 100k + C17 100nF`; `U8.6 -> R21 1M + C19 100nF + U9`; `U5.3 -> EN_NAV + C12 100nF`; `U5.5 -> EN_STERN + C13 100nF`), `AiP74LVC1G74` datasheet (`dt/dv <= 10 ns/V` @ 3.3 V / `<=20 ns/V` @ <=2.7 V; `Iout_max = ±50 mA`), `preliminary/sim/logic.py` L132–140. `logic.py` uses ideal behavioral `d_dff` (`VCC/2`), missing `~CLR` shoot-through/oscillation/mis-latch at startup and `~150 mA` peak pin current (`>50 mA` abs max) charging `C12/C13` on mode toggle. | Buffer both `~CLR` lines with Schmitt triggers (as in `d18650` `U5`), insert `>=100 Ω` series resistors or shrink `C12/C13`, or drop `SW2` for a jumper. | `contradicts PR-N4, PR-N5` (`N4` misstated `100 ms` as `10 ms` & dismissed; both fixed in `d18650` `DA-17`) |
| **AG-18** | Major | Confirmed | **Misses `6 h` nav runtime (`5.1 h` typ, `4.3–5.7 h` range); `1 nm` resistor option under-drives green LEDs (`13.3 mA < 30 mA` min)** | `designs/preliminary/design.json` L1717–1723 (`333 mA`, `5.1 h`), `sim/results_drivers.json` (`nav_3V7: 330 mA`, `nav_3V0_hiVf: 510 mA`), `report/section.md` L291–295, L311–316 (`R1/R7=15 Ω` -> `13.3 mA` vs `OSLON` `30 mA` datasheet min). Fails `6 h` at `2 nm`; `1 nm` fixed resistor option violates green LED minimum current spec. | Use a larger cell (`~2500–3500 mAh`, e.g. `18650`) for `6 h`, or use PWM dimming (`>=30 mA` pulses) if `1 nm` mode is built. | `known (PR-S2, PR-S8)` (`5.1 h`; `PR-S8` `Open`) |
| **AG-19** | Major | Confirmed | **Boost inductors `L1–L3` (`SWPA4020S220MT`, `Isat 1.05 A, Irms 0.62 A`) & diodes `D15–D17` (`B5819W`, `40 V`) lack margin vs `TPS61165` (`1.2–1.44 A` ILIM / `38 V` OVP) with zero SW snubbers** | `preliminary_netlist.md` L104–112 (`D15–D17`), L171–179 (`L1–L3`), `results_drivers.json` (`IL_peak_startup_A` up to `0.502 A`, steady `18.92 V` hiVf `nav_3V0_hiVf`), `SWPA4020S220MT` (`Isat=1.05 A`), `B5819W` (`40 V` Vrrm, high hot `I_R`), `TPS61165` (`1.2 A typ / 1.44 A max` ILIM, `38 V` OVP). Open-LED fault or startup `ILIM` event saturates `L1–L3` and un-snubbed `SW` inductive ringing easily exceeds `40 V`. | Replace `L1–L3` with `FNR5040S220MT` (or higher `Isat`), `D15–D17` with `60 V` Schottkys (`DSK16`), and add `10 Ω + 220 pF` SW snubbers (already done on `d18650`). | `contradicts PR-N1` (`40 V` `B5819W` called `Acceptable`; fixed in `d18650` `DL-3`, `DL-4`) |
| **AG-20** | Major | Confirmed | **`J2` (`S2B-PH-K-S`) JST-PH polarity risk with stock `YDL 113442` pouches** | `preliminary_netlist.md` L166–168 (`J2.1 -> GND, J2.2 -> BAT_RAW`), `step1_wrap2.txt` L589–611 (`Pin 1 = Left` looking into header mouth with PCB below = Adafruit convention). Many generic/YDL `PHR-2` pouches ship with reversed pin polarity (`Pin 1 = +`). Reversed plug safely trips `Q1/Q2` and lights `D24` (`~168 µA` through `R25` if USB connected), **leaving the unit dead until crimps are manually extracted and swapped**. | Add mandatory pre-plug wire polarity check & PCB `F.SilkS` `+`/`-` labels next to `J2`, or require YDL custom harness polarity verification. | `new` (only generic reverse protection verified in `PR-M2`) |
| **AG-21** | Major | Confirmed | **Unsealed electronics (no conformal coating quoted, open `J2` header, unsealed `0.5 mm` pitch ICs & `~20 V` boost outputs) in unsealed tube** | `preliminary_netlist.md` (`J2`, `U5`, `U8`), `report/section.md` L239, L359. Fresh/salt water splashes enter the unsealed enclosure; un-coated `0.15 mm` pad gaps (`U5`, `U8`) and `16–19 V` LED nodes corrode/short rapidly. | Add selective conformal coating on assembly and inspect/pot exposed solder joints if deployed in marine use. | `known` (`design_review_2026-12-08.md`, unsealed tube) |
| **AG-22** | Minor | Confirmed | **`U9` (`TPV803S-3STR`) has only `~5.9 mV` hysteresis behind fast `1 ms` filter (`R24 1k, C22 1 µF`) & senses post-`Q1` `VBAT`** | `preliminary_netlist.md` L243–248, L290–292 (`U9`, `R24`, `C22`), `TPV803S-3STR` spec (`2.93 V` typ `2.85–3.00 V`, `~5.9 mV` hyst, `t_RP=200 ms`). Latching `U8` (`PWR_CLR -> ~CLR`) avoids rebound oscillation, but `Q1` `Rds(on)` drop + brief `>20 ms` cold/transient voltage dips instantly turn the light dark with zero low-battery warning. | Use slower RC filtering (`~100 ms`), sense `BAT_RAW`, or use a higher-hysteresis supervisor (`SSP61C`). | `known (PR-S5)` (note updated only; `d18650` `DA-20` fixed via `SSP61C` + `20–80 ms` RC) |
| **AG-23** | Minor | Confirmed | **`D13/D14` USB-off state & `TP4056` `CE -> VBUS` (`preliminary` sleep leakage sound)** | `preliminary_netlist.md` (`U1.8 CE -> VBUS`, `R16/R17 -> VBUS -> D13/D14`). Verified sound: when USB is unplugged, `D28/D30` block `VBAT` from `VBUS`, so `D13/D14` do not leak (`~1–2 µA` `TP4056` sleep + `<10 µA` CMOS). *(Soundness item, logged here only to confirm no backfeed defect.)* | Verify `<50 µA` standby current on bench. | `known (PR-S4)` (soundness confirmed) |
| **AG-24** | Minor | Confirmed | **`preliminary/design.json` contains stale `49 °C` thermal data (`58 °C` cell / `72 °C` red) contradicting `results_thermal.json` & `section.md` (`43 °C`)** | `designs/preliminary/design.json` L1697–1714 vs `sim/results_thermal.json` L1479–1490, L503–571, `report/section.md` L342–349 (`52.8 / 53 °C` cell, `66.3 / 66 °C` red @ `43 °C`; `charge @ 35 °C = 38.0 / 40.7 °C` vs `39 °C`). | Sync `preliminary/design.json` `key_figures.thermal` with `results_thermal.json`. | `new` (stale after `3606e73`) |
| **AG-25** | Minor | Confirmed | **`preliminary/report/section.md` mixes `56° / 30%` slab model (`1 nm`, RowKraft) with cylinder ray-trace (`2 nm`); `board.json` `smd_joints_at_quote` excludes TH pins** | `preliminary/report/section.md` L311–316, L334, L360, `board.json` L2037–2039 (`236` SMD at quote + `10` added = `246`, vs `246 Cu SMD + 10 TH = 256` total in `audit_verify_all.txt`). | Re-run `1 nm` and RowKraft baselines through `sidelight_cylinder_model.py` and keep joint totals consistent. | `known (models)` + `new` (`246` vs `256` joints) |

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
