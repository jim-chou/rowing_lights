# Antigravity reviews of RowKraft

Reviews of the RowKraft design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-14 | [RowKraft second independent review](#2026-12-14-rowkraft-second-independent-review) | AG-142 to AG-154 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [RowKraft independent review](#2026-12-14-rowkraft-independent-review) | AG-101 to AG-115 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |

---

<a id="2026-12-14-rowkraft-second-independent-review"></a>

## 2026-12-14: RowKraft second independent review (AG-142 to AG-154)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `b0237db` (branch `netlabel-versions`) plus one uncommitted change to `common/ai_human_review.md`, which is not part of any design, at the user's request ("Run separate agn reviews for each design"). It is the second Neon review of this design on 2026-12-14; the first was on `d2acfd9`. d18650, RowKraft and updatedSimple were reviewed at the same time, each by its own run, in about 7 minutes (14:58 to 15:04); preliminary was left out because it is archived. It had no shell: it was given today's ERC and DRC reports for each board, the design's git log and its file list, and used its file tools only. It changed no file in the repository. It numbered its findings R-1 to R-13; they became AG-142 to AG-154 when the review was filed, and nothing else in its text was changed. The prompt it was given follows it; "R-1" there is the number AG-142 here.

- **Model:** Gemini 4 Neon (Medium reasoning effort)
- **Commit:** `b0237db` on branch `netlabel-versions` (plus one uncommitted change to `common/ai_human_review.md`, outside this design)
- **Design reviewed:** `designs/RowKraft` (`combined/` and `combined_usbc/`, all builds: `bow`, `stern`, `jlcpcb`, `usbb`, `sealed`)
- **Method:** Independent two-step read-only review with no shell commands executed and no repository files modified. In Step 1 (before opening any review file or PDF), I read `README.md`, `designs/README.md`, `designs/RowKraft/README.md`, `design.json`, both `board.json` files, both `kicad/netlist.md` files, `combined_usbc/kicad/RowKraft.kicad_pcb`, the custom `.kicad_mod` footprints, `make_models.py`, all `fab/` BOMs, CPLs, quotes, and parts/LED/stern studies, `sim/runtime_model.py`, `common/fab/variant_check.py`, `common/enclosure/rowkraft_nav_board_2026-12-09.md`, the schematic and 3D render PNGs, and the fresh KiCad 10 ERC/DRC reports in `evidence/`. Step 1 findings were saved to this file before opening `designs/RowKraft/review/` (`REVIEWS.md`, `review_2026-12-12.md`, `antigravity_review.md`, `antigravity_review_response.md`) and `common/SharedReviewSummary.md` in Step 2 to classify each finding as New or Known and verify prior fixes and conclusions.

### 1. Verdict

**`combined_usbc` is NOT ready to order as prototypes.** The per-socket Schottky diode change (`6e05e8f`, `RX-18`) introduced a **proven physical/electrical collision**: `D14` (`Diode_SMD:D_SMA`, placed at `(140.0, 67.6)`) sits directly in the footprint of `SW1`'s right M3 hex nut on `F.Cu` (`(138.203, 63.361)`, corner radius `3.175 mm`), interfering with `D14`'s plastic body by `0.44 mm` and coming within `0.16 mm` of `D14`'s exposed `/VBUS` pad (an M3 washer would short `/VBUS` to the screw). Because `SW_Vsize_Flat_Bottom` has no `F.CrtYd` for the top-face nuts and the 3D renders in `combined_usbc/fab/` were not regenerated after `f4f0f85` and `6e05e8f`, neither DRC nor visual inspection caught it.

Before ordering `combined_usbc` prototypes:
1. **Move `D14` clear of `SW1`'s right M3 nut and wrench swing (AG-142)** (at least ~3 mm clear of the nut corners, i.e., center `y ≥ 70 mm` or shifted in `x`, and add an `F.CrtYd` keep-out circle around both M3 nuts on `SW_Vsize_Flat_Bottom` so DRC guards them), then regenerate `gerbers.zip`, `cpl.csv` (for `D14`), and **all** `combined_usbc/fab/render_*.png` renders and inspect them visually (AG-144).
2. **Fix `combined_usbc/board.json` `builds.usbb.differs` (AG-143)** to list `D14`, `D16`, and `R9` (and fix the `RX-18` schematic note overlap over `C2`/`D16` in `RowKraft.kicad_sch`, AG-154).
3. **Follow the mandatory manual assembly steps** on any JLCPCB-assembled `combined_usbc` board: flush-cut `D13`'s leads (and `J1`'s if fitted) on `B.Cu` and apply polyimide tape before bolting `SW1` (AG-150).

`combined/` (the reverse-engineered reference of the original c.2012 board) has no nut collision and matches the decade-old production layout, though if prototypes of either board are built, the thermal, cell-fit, switch-wetting, and stern-current-sharing items below should be measured on the first units.

### 2. Findings

| ID | Short title | Severity | Proven / Suspected | Board(s) | New / Known |
| --- | --- | --- | --- | --- | --- |
| AG-142 | SW1 right M3 nut collides with D14 body and comes within 0.16 mm of `/VBUS` pad | High | Proven | `combined_usbc` | New |
| AG-143 | `combined_usbc/board.json` `builds.usbb.differs` omits `D14`, `D16`, `R9` (`variant_check.py` ignores `Qty`); `jlcpcb` build omitted; stale `status` | Medium | Proven | `combined_usbc` | New (`usbb.differs`, `Qty` gap, `status`) / Known (`AG-114`, `RR-12` for `jlcpcb`) |
| AG-144 | Stale 3D renders in `combined_usbc/fab/` omit `f4f0f85` keep-out reroute and `6e05e8f` diodes/resistors | Medium | Proven | `combined_usbc` | New |
| AG-145 | Stern build (`8.25 Ω` shared across 6 white LEDs) can exceed 25 mA abs max under $V_F$ mismatch; 7.3 h runtime and all-round/off-axis shortfalls | Medium | Suspected (current hogging) / Proven (runtime, optics) | `combined`, `combined_usbc` (stern) | Known (`RX-10`, `AG-103`, `AG-107`, `RR-10`) |
| AG-146 | `U1` (MCP73831 SOT-23-5) enters thermal foldback at 500 mA with minimal copper next to 85 °C `C1` | Medium | Suspected (calculated) | `combined`, `combined_usbc` | Known (`AG-102`, `RR-10`) |
| AG-147 | No reverse-battery protection, fuse, or USB ESD/overvoltage clamp | Medium | Proven | `combined`, `combined_usbc` | Known (`CS-2`, `AG-106`, `RR-10`) |
| AG-148 | Bow builds run `SW1` silver contacts at 87–93 mA (falling to ~30 mA), below Omron's 160 mA minimum load | Medium | Proven | `combined`, `combined_usbc` (bow) | Known (`RX-12`, `AG-104`) |
| AG-149 | Jauch `LP523450JU` cell has ~0.20 mm/side clearance to `D1–D6` bodies and 0.15 mm to bottom board edge | Medium | Proven | `combined`, `combined_usbc` | Known (`RX-9`, `AG-110`, `RR-10`) |
| AG-150 | `D13` through-hole leads sit under `SW1` base (2 DRC errors; JLCPCB leaves 1–2 mm tails) | Medium | Proven | `combined_usbc` | Known (`RX-15`, `AG-105`, `RR-11`) |
| AG-151 | JLCPCB bow build mixes 110° round green on `47 Ω` (~3.6 cd) with 100°×45° oval red (~5.3 cd); green chromaticity | Low | Proven | `combined`, `combined_usbc` (jlcpcb) | Known (`RX-7`, `AG-107`, `AG-111`) |
| AG-152 | `SS54` diode reduces `U1` headroom on sagging USB supplies; `5.1 kΩ` bleeders (`R9`/`R10`) marginal vs hot `SS54` reverse leakage | Low | Suspected (calculated) | `combined_usbc` | New |
| AG-153 | Aluminium electrolytic `C1`/`C2` (85 °C, high cold ESR) instead of low-ESR ceramics recommended by MCP73831 datasheet | Low | Suspected | `combined`, `combined_usbc` | New |
| AG-154 | Schematic text overlap (`RX-18` note over `C2`/`D16`), stale schematic notes/values, `R1`/`Green` silk overlap, and 88 ERC / DRC warnings | Low | Proven | `combined`, `combined_usbc` | New (`schematic.png` overlap & net list) / Known (`RR-7`, `RR-12`, `AG-109`, `AG-112`–`AG-115`) |

#### AG-142 — SW1 right M3 nut collides with D14 body and comes within 0.16 mm of `/VBUS` pad
- **Severity:** High | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** New
- **Evidence:** In `designs/RowKraft/combined_usbc/kicad/RowKraft.kicad_pcb` and `evidence/combined_usbc_drc.rpt` (line 9), `SW1` sits at `(126.625, 59.400)`. Per `SW_Vsize_Flat_Bottom.kicad_mod` (line 8), its right 3.2 mm NPTH M3 mounting hole is at `(+11.578, +3.961)` relative, placing the M3 hex nut on `F.Cu` centered at `(138.203, 63.361)`. A standard DIN 934 M3 hex nut (modeled in `make_models.py` line 186 as a 6-sided prism of corner radius `3.175 mm`, 5.5 mm across flats) extends to `y = 63.361 + 3.175 = 66.536 mm` (flat radius `2.75 mm` reaches `y = 66.111 mm`). `D14` (`Diode_SMD:D_SMA`, added in `6e05e8f`, `RowKraft.kicad_pcb` lines 138–465) is placed on `F.Cu` at `(140.0, 67.6)` rotation `0`:
  - `D14` `F.Fab` body (`±2.3 × ±1.5 mm`, MDD SS54 max width 2.90 mm) extends to `y = 66.10 mm` across `x = 137.70–142.30 mm` -> **0.44 mm physical interference** with the nut corner (and 0.01 mm even if a nut flat faces south, making it impossible to turn with a wrench or nut driver).
  - `D14` `F.CrtYd` (`±3.5 × ±1.75 mm`) extends to `y = 65.85 mm` -> **0.69 mm overlap**.
  - `D14` pad 1 (`/VBUS`, at `(138.0, 67.6)`, size `2.5 × 1.8 mm`) extends to `y = 66.70 mm` across `x = 136.75–139.25 mm` -> only **0.16 mm** from the rotating metal M3 nut corner. Using an M3 washer (7.0 mm OD, radius `3.50 mm` -> `y = 66.86 mm`) directly shorts `/VBUS` to the screw.
  - DRC did not flag this because `SW_Vsize_Flat_Bottom.kicad_mod` defines a courtyard only on `B.CrtYd`, not around the two top-face nuts on `F.CrtYd`.
- **Recommendation:** Relocate `D14` clear of the nut and tool swing (e.g., rotate 90° and place east of the nut around `x = 144.5, y = 65.5` where `VBUS_J2` already runs, or move `R5`/`R6` slightly and place `D14` at `y ≥ 70 mm`). Add `F.CrtYd` circles of radius ≥4.0 mm around both M3 mounting holes in `SW_Vsize_Flat_Bottom.kicad_mod` so DRC catches future collisions. Regenerate `gerbers.zip`, `cpl.csv`, and the 3D renders (`AGENTS.md`, "Render and look, every design change"), and re-check the JLCPCB 2D preview.

#### AG-143 — `combined_usbc/board.json` `builds.usbb.differs` omits `D14`, `D16`, `R9` (`variant_check.py` ignores `Qty`); `jlcpcb` build omitted; stale `status`
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** New (`usbb.differs`, `variant_check.py` `Qty` blind spot, stale `status`) / Known (`AG-114`, `RR-12` for omitted `jlcpcb` build)
- **Evidence:** Comparing `combined_usbc/fab/usbb/bom.csv` against `combined_usbc/fab/bom.csv`: `D14` changes from Qty `1` to `0`, `D16` from `0` to `1`, and `R9` from `1` to `0`. Yet `combined_usbc/board.json` lines 29–35 list only `["J1", "J2", "R5", "R6"]` in `builds.usbb.differs` and describe `usbb` as `"The same with the USB-B socket J1 in place of J2, R5 and R6"`. `common/fab/variant_check.py` (line 151: `keep = [i for i, h in enumerate(head) if h not in ("Designator", "Qty")]`) missed this because it strips `Qty` before comparing build BOMs. Additionally, `combined_usbc/board.json` `builds` still omits `jlcpcb` (unlike `combined/board.json`), and its `status` string (line 5) still contains stale phrases (`"since RX-14 a spare J3, the same GCT socket wired in parallel"` and `"gerbers and renders not regenerated yet"`, even though gerbers were regenerated in `0211fc5`).
- **Recommendation:** Add `"D14"`, `"D16"`, and `"R9"` to `builds.usbb.differs` and update its description; add the `jlcpcb` build entry; clean up the stale sentences in `status`; and consider having `variant_check.py` compare fitted/unfitted state (`Qty == 0` vs `Qty > 0`) per ref so BOM build mismatches cannot slip through.

#### AG-144 — Stale 3D renders in `combined_usbc/fab/` omit `f4f0f85` keep-out reroute and `6e05e8f` diodes/resistors
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** New
- **Evidence:** `evidence/git_log.txt` shows `combined_usbc/fab/render_usb_face.png`, `render_battery_face.png`, `usbb/render_usb_face.png`, and `usbb/render_battery_face.png` were last updated in `f27311c` (2026-12-13). Inspecting `combined_usbc/fab/render_usb_face.png` and `render_battery_face.png` confirms they do not show the `RR-9` B.Cu switch-base reroute (`f4f0f85`) or any of `D14`, `D15`, `D16`, `R7`, `R8`, `R9`, `R10` (`6e05e8f`), and still show `"On: Charging / Off: Complete"` in its old position above `R5`/`R6`. Skipping the render-and-look step after `6e05e8f` directly hid AG-142.
- **Recommendation:** After fixing AG-142, regenerate all four `combined_usbc/fab/` renders from copies of the updated board and visually inspect the M3 nut clearances before committing.

#### AG-145 — Stern build (`8.25 Ω` shared across 6 white LEDs) can exceed 25 mA abs max under $V_F$ mismatch; 7.3 h runtime and all-round/off-axis shortfalls
- **Severity:** Medium | **Status:** Suspected (current hogging) / Proven (runtime, optics) | **Board(s):** `combined`, `combined_usbc` (`stern` builds) | **Classification:** Known (`RX-10`, `AG-103`, `AG-107`, `RR-10`)
- **Evidence:** Both `stern/bom.csv` files fit 12× Cree `C535A-WJN-CU0W0231` white LEDs (`25 mA` max) in two 6-parallel banks with `R1 = R2 = 8.25 Ω` (`0.4 W` / `0.6 W`). `stern_white.md` calculates `19.3 mA/LED` average at `4.18 V` (`24.3 mA/LED` on a low-$V_F$ batch). Using `runtime_model.py`'s InGaN dynamic resistance ($r_d = 0.090 / 0.020 + 13.5 = 18\,\Omega$ at 20 mA), a single LED with $V_F$ just `0.10 V` below its five peers draws ~`5.5 mA` extra — pushing it to ~`24.8 mA` on a typical batch and ~`29–30 mA` on a low-$V_F$ batch (above the 25 mA abs max, worsened by negative $dV_F/dT$). In addition, a single shorted LED puts `4.18² / 8.25 = 2.12 W` into `R1` (`0.4 W`) or `R2` (`0.6 W`) without tripping the cell PCM; runtime is `7.3 h` on 1000 mAh (~`6.9 h` at the Jauch cell's 950 mAh minimum, under RowKraft's 8 h claim); all 12 LEDs produce an all-round white light rather than a 135° stern light; and off-axis bare intensity (`2.4 cd` at 62.5°) falls well below 2 nm (`4.3 cd`) through the tube.
- **Recommendation:** If building a stern prototype, consider `10 Ω` for `R1`/`R2` (keeps low-$V_F$ average at ~20.9 mA and raises runtime to ~8.3 h per `stern_white.md`) and measure individual LED currents on the first unit.

#### AG-146 — `U1` (MCP73831 SOT-23-5) enters thermal foldback at 500 mA with minimal copper next to 85 °C `C1`
- **Severity:** Medium | **Status:** Suspected (calculated) | **Board(s):** `combined`, `combined_usbc` | **Classification:** Known (`AG-102`, `RR-10`)
- **Evidence:** `R4 = 2.0 kΩ` sets `I_REG = 500 mA`. At `V_BAT = 3.0–3.2 V`, `U1` dissipates `0.90–1.00 W` on `combined` (`V_DD = 5.0 V`) and `0.70–0.83 W` on `combined_usbc` (after `D14`'s ~0.35–0.40 V drop). Per Microchip DS20001984, SOT-23-5 `θ_JA` is `230–256 °C/W`, and `U1` sits on narrow `0.3–0.8 mm` traces with no copper pour. Thermal regulation (~120 °C die) limits sustained dissipation at 25 °C ambient to ~`0.41 W`, throttling charge current to ~200–350 mA during early fast charge and heating adjacent `85 °C`-rated electrolytic `C1` (~5 mm away).
- **Recommendation:** Inherited from the original RowKraft/Water Buffalo layout (`RR-10`). On the first prototype, measure actual charge time, `U1` case temperature, and `C1` body temperature from a depleted cell.

#### AG-147 — No reverse-battery protection, fuse, or USB ESD/overvoltage clamp
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** Known (`CS-2`, `AG-106`, `RR-10`)
- **Evidence:** Both `netlist.md` files wire `BT1` flying leads directly to `/VBAT` and `/GND` with no fuse or reverse-polarity protection, and wire USB `VBUS` to `U1.4` (abs max `7.0 V`) with no TVS/ESD clamp. Reversing `BT1` during hand soldering destroys `U1` and reverse-biases `C2` until the cell PCM trips; there is also no NTC thermistor for cold-temperature charge lockout.
- **Recommendation:** Inherited from the reference board (`RR-10`). Verify `RED`/`BLACK` polarity with a multimeter before soldering `BT1` and never charge below 0 °C.

#### AG-148 — Bow builds run `SW1` silver contacts at 87–93 mA (falling to ~30 mA), below Omron's 160 mA minimum load
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` (`bow`, `usbb`, `sealed`, `jlcpcb`) | **Classification:** Known (`RX-12`, `AG-104`)
- **Evidence:** `sim/runtime_model.py` and `README.md` (line 85) show bow builds start at `87–93 mA` at `4.18 V` and drop as the cell discharges, well below Omron's `160 mA at 5 V DC` minimum load for silver contacts on both `V-154-1C25` and `D2VW-5L3-1HS`. In a wet marine environment, silver sulfiding can cause intermittent switching.
- **Recommendation:** Monitor `SW1` contact voltage drop during field trials on bow builds, and prefer the sealed `D2VW-5L3-1HS` (`sealed` build) for wet use.

#### AG-149 — Jauch `LP523450JU` cell has ~0.20 mm/side clearance to `D1–D6` bodies and 0.15 mm to bottom board edge
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** Known (`RX-9`, `AG-110`, `RR-10`)
- **Evidence:** `LiPo_603450_WirePads.kicad_mod` draws a `34.0 × 51.2 mm` cell outline (`x = 110.5–144.5`, `y = 106.35–157.55`, `1.45 mm` from bottom edge `y = 159.0`). The selected Jauch `LP523450JU+PCM` is `34.8 × 52.5 × 5.4 mm` (`bom.csv` line 2). Battery-face LEDs `D2`/`D3`/`D5`/`D6` sit at `x = 107.40` and `147.60` (5 mm bodies leave `35.20 mm` clear width -> `0.20 mm/side` before pouch tolerance or polyimide wrap), and `52.5 mm` length reaches `y = 158.85 mm` (`0.15 mm` from the bottom edge). Radially in the `56.3 mm` tube, chord half-height at `x = ±17.4 mm` is `22.1 mm` vs `6.2 mm` cell+half-board stack, so radial clearance is ample.
- **Recommendation:** Trial-fit an actual Jauch cell on the first board before ordering volume.

#### AG-150 — `D13` through-hole leads sit under `SW1` base (2 DRC errors; JLCPCB leaves 1–2 mm tails)
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** Known (`RX-15`, `AG-105`, `RR-11`)
- **Evidence:** `evidence/combined_usbc_drc.rpt` (lines 30–37) reports 2 `pth_inside_courtyard` errors for `D13` pads `(138.65, 56.27)` (`/STAT`) and `(138.65, 53.73)` (`/CHG_A`) inside `SW1`'s courtyard, in addition to `J1`'s 6 pads (`combined` and `combined_usbc`). `README.md` (line 38) now documents cutting all leads under `SW1` flush and applying polyimide tape before bolting `SW1`.
- **Recommendation:** Keep this step prominent in assembly instructions for every JLCPCB-assembled `combined_usbc` board; also mention it in `combined_usbc/fab/jlcpcb/quote.md`.

#### AG-151 — JLCPCB bow build mixes 110° round green on `47 Ω` (~3.6 cd) with 100°×45° oval red (~5.3 cd); green chromaticity
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` (`jlcpcb` builds) | **Classification:** Known (`RX-7`, `AG-107`, `AG-111`)
- **Evidence:** Both `jlcpcb/bom.csv` files fit TOGIALED `C331033` (110° round green) with `R1 = 47 Ω` (`C119150`) and Cree `C6138614` (100°×45° oval red) with `R2 = 33 Ω`. Per `parts_search.md` line 77, `47 Ω` drops the TOGIALED green to ~`3.6 cd` vs `5.3 cd` red at 3.7 V (~32% dimmer than the `5.2 cd` match `27 Ω` gave), and the different vertical beam widths (110° vs 45°) cause unequal vertical falloff. Additionally, both green LEDs (`515–530 nm` / `520–530 nm`) sit on the yellow side of COLREGs Annex I green.
- **Recommendation:** If ordering JLCPCB-assembled bow boards with `C331033`, restore `R1 = 27 Ω` (`C119144`) in `jlcpcb/bom.csv` if balanced red/green brightness is desired.

#### AG-152 — `SS54` diode reduces `U1` headroom on sagging USB supplies; `5.1 kΩ` bleeders (`R9`/`R10`) marginal vs hot `SS54` reverse leakage
- **Severity:** Low | **Status:** Suspected (calculated) | **Board(s):** `combined_usbc` | **Classification:** New
- **Evidence:** In `6e05e8f` (`RX-18`), `D14`/`D15`/`D16` (MDD `SS54`, 5 A 40 V Schottky) were inserted in series with each socket's `VBUS`, dropping ~`0.30–0.40 V` at 500 mA (`~0.20–0.25 V` near termination). On a minimum-spec `4.75 V` USB port with `0.10 V` cable drop (`4.65 V` at `J2`), `V_DD ≈ 4.30 V` at 500 mA, causing `U1` to enter pass-FET dropout earlier (~3.8–3.9 V cell) and lengthen CV taper; on a sagging `4.50 V` multi-port hub, `V_DD ≈ 4.25 V` may fail MCP73831's `150 mV` max `V_DD - V_BAT` start threshold on a nearly full cell (`>4.10 V`). Separately, MDD `SS54` max reverse leakage is `0.5 mA` at 40 V (25 °C) and rises steeply with temperature; if reverse leakage on an idle port's diode exceeds `0.8 V / 5.1 kΩ = 157 µA` when warm, `R9`/`R10` (`5.1 kΩ`) will allow the idle USB-C port's `VBUS` to float above USB-C's `0.8 V` `vSafe0V` threshold. (`J1` has no bleeder, which is benign for USB-B.)
- **Recommendation:** Verify full-charge termination on a `4.75 V` bench supply and measure idle-port `VBUS` voltage while charging on the other port when warm. If idle `VBUS` exceeds `0.8 V`, lower `R9`/`R10` to `2.2 kΩ` (~2.3 mA draw when active).

#### AG-153 — Aluminium electrolytic `C1`/`C2` (85 °C, high cold ESR) instead of low-ESR ceramics recommended by MCP73831 datasheet
- **Severity:** Low | **Status:** Suspected | **Board(s):** `combined`, `combined_usbc` | **Classification:** New
- **Evidence:** `bom.csv` specifies Rubycon `25TWL10MEFC5X11` (`10 µF 25 V`, 85 °C 2000 h radial aluminium electrolytic, 2.0 mm leads bent to 2.5 mm pads) for `C1` and `C2`. Microchip DS20001984 recommends ≥`4.7 µF` ceramic (X7R/X5R) or tantalum capacitors for LDO loop stability. Small aluminium electrolytics have several ohms of ESR at 25 °C, rising to 10–30 Ω at 0 °C (common in morning rowing). While the LiPo cell stabilizes `VBAT` when connected, `U1` stability without a cell (or when the PCM is open) and hot-plug ringing on `VBUS` are not guaranteed.
- **Recommendation:** Check `VBUS` and `VBAT` with an oscilloscope on the first board (including with the cell disconnected or PCM open, and cold if possible); if unstable, substitute low-ESR 10 µF ceramic or 105 °C low-ESR electrolytics.

#### AG-154 — Schematic text overlap (`RX-18` note over `C2`/`D16`), stale schematic notes/values, `R1`/`Green` silk overlap, and 88 ERC / DRC warnings
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** New (`schematic.png` overlap & stale net list) / Known (`RR-7`, `RR-12`, `AG-109`, `AG-112`–`AG-115`)
- **Evidence:**
  - *New:* In `combined_usbc/kicad/schematic.png`, the blue note added in `6e05e8f` (`"One Schottky per socket into VBUS..."`) directly overlaps `C2`'s value (`10uF 25V`) and `D16`'s `SS54` / `PWR_FLAG` text, and the bottom net-list note still omits `VBUS_J1`, `VBUS_J2`, `VBUS_J3`, `CC1`, `CC2`, `CC1_J3`, and `CC2_J3`.
  - *Known:* Both ERC reports have 88 warnings (off-grid wire ends, symbol mismatches); both DRC reports have `R1` ref overlapping `"Green"` silkscreen (`(114.42, 80.36)`), 2 `J1` silk-to-edge warnings, 19–20 `lib_footprint_mismatch` warnings, and 1 `net_conflict` parity warning (`SW1` pin 3 NC has no pad); `combined_usbc` schematic still names the dropped gold `700CSP7B60M2RE` push button and retains the unused Amphenol `.kicad_mod`; `D1–D6` schematic value still reads `"Green straw-hat"`; `combined` retains `SW1`'s 1.26 mm top-edge overhang (as on the original) and lacks `combined_usbc`'s `RR-9` B.Cu keep-out; `combined/fab/quote.md` was not requoted after `R1` changed to `C119150`.
- **Recommendation:** Move the `RX-18` schematic note clear of `C2`/`D16`, update the bottom net list, clear the `RR-12` leftovers, and nudge `R1`'s reference designator ~1.5 mm left when next editing `combined_usbc`.

### 3. Earlier Conclusions I Disagree With

1. **`RX-18` marked `Done` in `designs/RowKraft/review/REVIEWS.md` (line 68):** The per-socket diode change (`6e05e8f`) introduced a **High-severity physical/electrical collision** between `SW1`'s right M3 hex nut and `D14` (AG-142), left `combined_usbc/board.json` `builds.usbb.differs` out of sync with `usbb/bom.csv` (AG-143), left all `combined_usbc/fab/` 3D renders stale (AG-144), and placed overlapping text over `C2`/`D16` in `RowKraft.kicad_sch` (AG-154). `RX-18` should be reopened until `D14` is relocated, gerbers/CPL/renders are regenerated, and the new renders are checked.
2. **`RR-9` / `combined_usbc/board.json` `status` (line 5) regarding regenerated outputs:** `RR-9` itself was properly fixed on the PCB in `f4f0f85` (verified: B.Cu keep-out extended to `y = 68.82`, and `/CC1`, `/CC2`, `/VBUS`, and `/VSW` B.Cu copper all moved outside it). However, `board.json` still says `"gerbers and renders not regenerated yet"` — gerbers WERE regenerated in `0211fc5`, whereas the `fab/` renders still have not been regenerated (AG-144).
3. **`RR-12` ("For the next change to its KiCad files"):** Commit `6e05e8f` subsequently modified both `combined_usbc/kicad/RowKraft.kicad_sch` and `.kicad_pcb` without clearing `RR-12`'s small leftovers (`700CSP7B60M2RE` note, `D1–D6` value, `jlcpcb` build in `board.json`, orphan Amphenol `.kicad_mod`).
4. **`common/SharedReviewSummary.md` (line 51) count for `AG-101`–`AG-115`:** Still records `"0 so far (keep-out and /CC1 on the USB-C board proposed, RR-9, from AG-101)"`, whereas both `AG-101` (`RR-9`, `f4f0f85`) and `AG-108` (`RX-18`, `6e05e8f`) have now changed the `combined_usbc` board.

### 4. What to Measure on the First Boards (Priority Order)

1. **Mechanical fit of `SW1` M3 hardware, `D14` (after moving it), `D13`/`J1` flush-cut leads, `BT1` cell, and cap actuation (AG-142, AG-149, AG-150):** Confirm `SW1`'s right M3 nut + wrench clear the relocated `D14` and `/VBUS` pad; verify `D13`/`J1` leads cut flush + polyimide tape sit flat under `SW1`; verify the Jauch `LP523450JU` fits between `D2`/`D3`/`D5`/`D6` and inside `y = 159 mm`; and verify the RowKraft lid reliably actuates `SW1` (1.3 mm lower on `combined_usbc`) and clears the 1.5 mm top corners.
2. **USB-C charging, `SS54` dropout, `U1`/`C1` thermals, and dual-port isolation (AG-146, AG-152, AG-153):** Charge a depleted cell (~3.1 V) from both a `5.0 V` USB-C PD charger and a `4.75 V` bench supply; log `V_BUS_J2`, `V_BUS`, `V_BAT`, `I_CHG`, `U1` case temperature, `C1` body temperature, and total charge time. Check idle-port `VBUS` on `J3` (if fitted) when warm to confirm it stays `< 0.8 V`, and scope `VBAT` with the cell disconnected/PCM open to verify `U1` stability with electrolytic `C1`/`C2`.
3. **Per-LED current sharing on bow and stern builds (AG-145):** Measure individual LED currents (or $V_F$ spread) across all 6 parallel LEDs in each bank at `4.18 V`, `3.7 V`, and `3.3 V` — especially on the stern build (verify no LED exceeds `25 mA`) and on the low-current Cree green bank (`~2.4 mA`).
4. **Optical output, beam axis, and colour in the real tube (AG-145, AG-151):** Verify on one Cree `C5SMF` oval LED that the 100° wide axis lies horizontally as placed; measure abeam, dead-ahead, and ±20° vertical intensity (and stern 62.5° off-axis intensity) through the real tube with the Opple Light Master.
5. **`D13` daylight visibility and `SW1` contact resistance over time (AG-148, AG-154):** Check `D13` visibility at ~`0.76–0.88 mA` in bright boathouse light, and track `SW1` voltage drop across wet/dry cycles on bow builds (~65–90 mA, below the 160 mA minimum load).

### 5. What I Found Sound, and What I Could Not Check

#### Sound
- **Per-socket Schottky diode topology (`6e05e8f`, `RX-18`):** Electrically, `D14`/`D15`/`D16` cleanly isolate `VBUS_J1`, `VBUS_J2`, and `VBUS_J3` into common `VBUS`, and `J3` now has its own dedicated `5.1 kΩ` CC pull-downs (`R7`, `R8`) beside it, resolving `AG-108` (`RR-11`).
- **Switch-base `B.Cu` keep-out fix (`f4f0f85`, `RR-9`):** Verified in `combined_usbc/kicad/RowKraft.kicad_pcb`: the keep-out now covers `x = 111.91–141.34, y = 50.00–68.82`, and `/VBUS`, `/CC1`, `/CC2`, and `/VSW` B.Cu tracks and vias all route cleanly outside it.
- **Core charger pinout and LED polarity:** `U1` (`MCP73831T-2ACI/OT`) pins match Microchip's SOT-23-5 datasheet; `BT1` silkscreen polarity (`+`/`-` on `F.SilkS`, `RED`/`BLACK` on `B.SilkS`) matches pad 1 `/VBAT` and pad 2 `/GND`; all 12 LEDs have cathodes inward and anodes outward, `D1–D6` on `B.Cu` and `D7–D12` on `F.Cu`, and the highest nav LEDs (`y = 76.44 mm`) clear the `15.9 mm` opaque cap (`y = 65.9 mm`) by `10.5 mm`.
- **Track widths for normal currents:** `VBUS` / `VBUS_J*` (`0.5–1.0 mm`), `VBAT` (`0.8–1.0 mm`), `VSW` (`0.8 mm`), `RED_A` (`0.75–0.8 mm`), and `GRN_A` (`0.6 mm`) are ample for 500 mA charge and 87–232 mA LED loads.
- **JLCPCB `cpl.csv` and quote alignment:** All 25 rows in `combined_usbc/fab/jlcpcb/cpl.csv` (including `D14` and `R9`) match `combined_usbc/fab/jlcpcb/bom.csv`, `.kicad_pcb` pad centers, and the `$136.96` quote (`board_commit.txt` = `6e05e8f`), with 0 ERC errors and 0 unconnected pads on both boards.

#### Could Not Check
- **Live distributor stock, pricing, and original datasheets** (no shell or live web fetches used): relied on figures recorded in the repository's BOMs and studies (notably Cree `C535A-WJN` datasheet CLD-CT877, Mill-Max `897-43-004-90-000000` pin pattern vs KiCad's `USB_B_OST_USB-B1HSxx_Horizontal`, and MDD `SS54` hot-temperature reverse-leakage curve).
- **Contents of binary `gerbers.zip` archives** (could not be unpacked without a shell).
- **Physical RowKraft enclosure cap geometry** (internal cap depth vs `SW1`'s 1.3 mm lower lever on `combined_usbc`, and internal top-corner chamfer vs `combined_usbc`'s 1.5 mm top corners).
- **OSH Park DRC rules** (only KiCad's board rules were run in `evidence/`).

### Prompt

````text
You are doing an independent design review of ONE hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit b0237db on branch netlabel-versions, plus one uncommitted change to common/ai_human_review.md, which is not part of any design). Do not modify, create or delete any file inside that repository.

The repository holds designs for rowing-shell navigation lights: a nav light (red to port, green to starboard) at the bow and a white stern light, each a 55 x 109 mm board standing in a translucent tube (56.3 mm inside, opaque screw cap over the top 15.9 mm), a drop-in replacement for the RowKraft light's board. Start with README.md, AGENTS.md ("Words the user uses" explains the board edges and coordinates) and designs/README.md.

## Design to review

designs/RowKraft: the c.2012 RowKraft Beacon board reverse engineered from photographs, a reference design with replacement parts. Board combined/ (builds: bow, stern, JLCPCB bow) and its board variant combined_usbc/ (USB-B or USB-C socket, alternative switches). Review the variant as part of this design.

Review only this design, including its variants. Other designs may be read for comparison, but report findings on this one only. Never open designs/preliminary (archived).

## Rules

- IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools, and your file write tool for the one report file named below.
- What a shell would have given you is in C:/Users/Jim/AppData/Local/Temp/claude/s/311122471523/scratchpad/agn/RowKraft/evidence/: git_log.txt (last 40 commits touching the design, with files), files.txt (git ls-files of the design), and for each board <board>_erc.rpt and <board>_drc.rpt (kicad-cli 10, all severities, with schematic parity, run today on copies of the current files).
- For each board read kicad/netlist.md (every part with value, LCSC, MPN, footprint, pins and nets; every net with its pins) where it exists, rather than the .kicad_sch. Read the .kicad_pcb for positions, footprints, tracks and zones. Read fab/ (bom.csv, cpl.csv, quote.md), board.json, design.json, sim/ (scripts, README and results_*.json) and the design's README or report/section.md.
- Give evidence for every finding: file, reference designators, nets, coordinates, datasheet figures, your calculation. Keep proven faults apart from suspected ones, and say what you could not check.

## Step 1: your own review

Do this BEFORE opening anything in designs/RowKraft/review/, any REVIEWS.md, common/SharedReviewSummary.md, any *_review*.md file or any PDF. Check at least:
1. Schematic: every IC's pins against its datasheet figures as you know them, power path, charging and cell protection, reversed cell or reversed plug, USB input, LED currents and resistor or driver settings, on/off circuit, absolute maximum ratings, what happens at a flat cell and at first power-up.
2. Board: placement against the tube and the edges, LED faces and sides (red to port and green to starboard with the LED edge to the bow), parts under the opaque cap, courtyards, track widths against current, thermal, connectors and mechanical fit, silkscreen and polarity marks, the ERC and DRC reports.
3. Fab files: bom.csv against netlist.md (LCSC, MPN, values, footprints), cpl.csv designators, positions and rotations against the board, quote.md against the BOM, stale or missing files.
4. Requirements: brightness and range (1 nm and 2 nm), sector cut-offs, run time, charge time, cost, as the design's own documents state them, and whether the simulations and results files support the claims.
5. Variants (if any): differences from the base board that are not listed in board.json "variant_of" / "builds", and fixes made to one board and not the others.

Save your Step 1 findings in the report file before Step 2.

## Step 2: compare with earlier reviews

Now read designs/RowKraft/review/ (REVIEWS.md, the dated reviews, antigravity_review.md, fable_review.md and the response files, where they exist) and common/SharedReviewSummary.md. The design was last reviewed earlier today on commit d2acfd9 and has changed since (git_log.txt). For each of your findings add "New" or "Known (<ID>)". List earlier conclusions (Fixed, Done, Decided, or a response's verdict) you disagree with, and why; check in the current files that changes recorded as made were really made. Do not delete Step 1 findings that turn out to be known.

## Report

Write the report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/311122471523/scratchpad/agn/RowKraft/review.md (that file only). Start with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and your method. Then:
1. Verdict: is this design ready to order as prototypes, and what must be done first.
2. Findings table, then one paragraph or more per finding. Number them R-1, R-2, ... (they will be given AG numbers when filed). For each: short title, severity (Critical / High / Medium / Low / Info), proven or suspected, board(s), evidence, recommendation, and New or Known.
3. Earlier conclusions you disagree with.
4. What to measure on the first boards, in priority order.
5. What you found sound, and what you could not check.
Use heading levels ### and below. Also print a one-paragraph summary as your final answer.
````

---

<a id="2026-12-14-rowkraft-independent-review"></a>

## 2026-12-14: RowKraft independent review (AG-101 to AG-115)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `d2acfd9` plus uncommitted changes that only moved review documents, at the user's request ("start independent ag-n reviews of each design"). The four designs were reviewed at the same time, each by its own run, in 6 to 8 minutes. It had no shell: it was given today's ERC and DRC reports, the design's git log and its file list, and used its file tools only. It changed no file in the repository. It numbered its findings R-1 to R-15, so that the four runs could not collide; they became AG-101 to AG-115 when the review was filed, and nothing else in its text was changed. The prompt it was given follows it; "R-1" there is the number AG-101 here.

- **Model**: Gemini 4 Neon (Medium reasoning effort)
- **Commit**: `d2acfd9` on `main` (plus uncommitted review-document moves)
- **Design reviewed**: `designs/RowKraft` (`combined/` and `combined_usbc/`, including all builds: `bow`, `stern`, `jlcpcb`, `usbb`, `sealed`)
- **Method**: Two-step independent read-only review (no shell commands executed, no repository files modified). In Step 1, before opening any review file or PDF, I inspected `README.md`, `designs/README.md`, `designs/RowKraft/README.md`, `design.json`, both `board.json` files, both `netlist.md` files, both `.kicad_pcb` files, the custom `.kicad_mod` footprints, all `fab/` BOMs, CPLs, quotes, and LED/sourcing studies, `sim/runtime_model.py`, the board/schematic renders, `common/enclosure/rowkraft_nav_board_2026-12-09.md`, and today's `kicad-cli` 10 ERC/DRC reports in `evidence/`. Step 1 findings were saved to this file before opening `designs/RowKraft/review/` (`REVIEWS.md`, `review_2026-12-12.md`, `antigravity_review.md`, `antigravity_review_response.md`) and `common/SharedReviewSummary.md` in Step 2 to classify each finding as New or Known and check earlier conclusions.

### 1. Verdict

**Not ready to order as field prototypes as-is; `combined_usbc` needs one layout fix before fabrication, and both boards have thermal and fault-mode risks that should be addressed or explicitly accepted for bench prototypes.**

`designs/RowKraft` is a faithful reverse-engineering reference, and its basic schematic connectivity, LED polarity, USB-C `CC1`/`CC2` pull-downs, and JLCPCB `cpl.csv` placements are sound. However, before ordering prototype PCBs or assembled boards:

1. **Fix `combined_usbc` `B.Cu` keepout and reroute `/CC1` (AG-101):** Update the `"switch base (RR-4)"` keepout zone to match `SW1`'s shifted position and move `/CC1` via `(114.36, 68.09)` and its `B.Cu` segment out from underneath `SW1`'s body.
2. **Decide on `U1` (`MCP73831`) charge current vs. thermal throttling (AG-102):** At `R4 = 2.0 kΩ` (500 mA), the SOT-23-5 charger dissipates ~0.90–1.13 W with a 0.3 mm `GND` trace and no thermal pour, forcing thermal regulation (~125 °C die) next to 85 °C-rated electrolytic `C1`. Either raise `R4` (e.g., 3.3–3.9 kΩ for ~250–300 mA) or add copper pour on `GND`/`VBUS`/`VBAT` and accept slower charging.
3. **Address stern-build resistor overload and LED current margin (AG-103):** Before building any stern light with `R1 = R2 = 8.25 Ω`, consider raising `R1`/`R2` to `10 Ω` (which also brings runtime above 8 h and protects low-Vf LEDs from exceeding 25 mA) and note that a single shorted LED will dissipate ~2.1 W in a 0.4 W / 0.6 W resistor unless fused or current-limited.
4. **Clean up `combined_usbc` assembly hazards and stale docs (AG-105, AG-112, AG-114):** Plan to trim `D13` leads flush and tape under `SW1` on JLCPCB-assembled `combined_usbc` boards; remove or disconnect the dropped `SW2` exposed live holes (and fix the schematic note still naming the under-rated gold `700CSP7B60M2RE`); and fix the remaining `designs/README.md` / `board.json` drift.

---

### 2. Findings

| ID | Short title | Severity | Proven / Suspected | Board(s) | New / Known |
|---|---|---|---|---|---|
| AG-101 | Stale `B.Cu` switch keepout lets `/CC1` run under `SW1` | High | Proven | `combined_usbc` | New |
| AG-102 | `U1` (MCP73831) thermal throttling at 500 mA next to 85 °C `C1` | High | Proven | `combined`, `combined_usbc` | New |
| AG-103 | Stern build (`8.25 Ω`) overloads resistors on shorted LED & crowds 25 mA limit | High | Proven | `combined`, `combined_usbc` (stern) | New (short-fault & hogging) / Known (`RX-10`) |
| AG-104 | Bow builds run below `SW1` silver-contact minimum load (160 mA) | Medium | Proven | `combined`, `combined_usbc` (bow) | Known (`RX-12`) |
| AG-105 | `D13` leads under `SW1` base conflict with JLCPCB THT lead trim | Medium | Proven | `combined_usbc` | Known (`RX-15`) / New (JLCPCB trim) |
| AG-106 | No USB ESD/overvoltage, battery reverse-polarity, or cold-charge protection | Medium | Proven | `combined`, `combined_usbc` | Known (`CS-2`) |
| AG-107 | Optical, chromaticity, and stern-runtime shortfalls vs COLREGs / 8 h target | Medium | Proven | `combined`, `combined_usbc` | Known (`CS-2`, `RX-3`, `RX-4`, `RX-10`) |
| AG-108 | Parallel `J2`/`J3` USB-C sockets share `VBUS`/`CC1`/`CC2` without isolation | Medium | Proven | `combined_usbc` | New |
| AG-109 | `SW1` body overhangs top board edge by 1.26 mm on `combined` (unported fix) | Medium | Proven | `combined` | Known (`RX-12`) / New (unported) |
| AG-110 | `BT1` Jauch cell exceeds drawn outline (0.2 mm to LEDs, 0.15 mm to bottom edge) | Medium | Proven | `combined`, `combined_usbc` | Known (`RX-9`) / New (exact clearances) |
| AG-111 | JLCPCB bow builds under-drive TOGIALED green (`R1 = 47 Ω`) & mix beam shapes | Low | Proven | `combined`, `combined_usbc` (jlcpcb) | Known (`RX-7`) |
| AG-112 | Unused `SW2` live holes 0.45 mm from `SW1` pad 2; stale schematic note names gold 700C | Low | Proven | `combined_usbc` | New |
| AG-113 | Dim `D13` (0.91 mA), detached legend on `combined_usbc`, `R1`/`Green` silk overlap | Low | Proven | `combined`, `combined_usbc` | New (current/legend) / Known (`RR-7` silk) |
| AG-114 | Variant/doc drift (`designs/README.md` still says "no gerbers", `board.json`, orphan footprint) | Low | Proven | `combined_usbc`, `combined` | Known (`AG-56`, unfixed) / New |
| AG-115 | Generator ERC/DRC warning debt & JLCPCB landed cost (~$42–$43) over $35 target | Info | Proven | `combined`, `combined_usbc` | Known (`RR-7`, `RX-2`, `RX-16`) |

#### AG-101 — Stale `B.Cu` switch keepout lets `/CC1` run under `SW1`
- **Severity:** High | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** New
- **Evidence:** In `combined/kicad/RowKraft.kicad_pcb`, `SW1` is placed at `(127.125, 58.100)` and the `B.Cu` keepout zone `"switch base (RR-4)"` spans `(111.91, 50.00)` to `(141.34, 67.52)`. In `combined_usbc/kicad/RowKraft.kicad_pcb` (line 6597), `SW1` was shifted 0.5 mm left and 1.3 mm down to `(126.625, 59.400)`, moving its `B.Fab` bottom edge (`SW_Vsize_Flat_Bottom.kicad_mod`: `(-12.992, 9.36)` to `(14.655, 6.453)`) down to `(113.63, 68.76)–(141.28, 65.85)`. However, the keepout zone polygon (line 10930) was never updated and still stops at `y = 67.52`. As a result, DRC reports no keepout violation even though `/CC1` via `(114.36, 68.09)` (line 8995) and the `/CC1` `B.Cu` track `(114.36, 68.09) → (129.12, 68.09)` (lines 9043–9045) run directly underneath `SW1`'s body from `x = 114.36` to `x = 120.00` (where `SW1`'s `B.Fab` edge is at `y = 68.68` down to `68.09`). This is visible under `SW1`'s shadow in `combined_usbc/fab/render_battery_face.png`. Because the original RowKraft board suffered solder-mask abrasion down to bare copper and moisture corrosion under the switch base (`README.md`, `RR-4`), placing a via and 0.3 mm trace under `SW1` directly defeats `RR-4`.
- **Recommendation:** Extend the `"switch base (RR-4)"` `B.Cu` keepout polygon in `combined_usbc` down to `y = 69.0` (and left to `x = 111.4`), then shift the `/CC1` via and `B.Cu` trace ~1.5 mm south (around `y = 69.5`) clear of `SW1`'s base.

#### AG-102 — `U1` (MCP73831) thermal throttling at 500 mA next to 85 °C `C1`
- **Severity:** High | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** New
- **Evidence:** Both schematics set `U1` (`MCP73831T-2ACI/OT`, SOT-23-5) charge current with `R4 = 2.0 kΩ` (`netlist.md`), giving `I_REG = 1000 V / 2000 Ω = 500 mA`. During fast charge of a depleted cell (`V_BAT = 3.2 V`, `V_DD = 5.0 V`), `U1` dissipates `P_D = (5.0 - 3.2) × 0.50 = 0.90 W` (up to `1.125 W` at `5.25 V` USB max and `3.0 V` cell). Per Microchip DS20001984, SOT-23-5 `θ_JA` is `230–256 °C/W` on a standard 2-layer board; on both `RowKraft.kicad_pcb` layouts, `U1` pin 2 (`GND`) connects via a single `0.3 mm` trace to one via (e.g. `combined_usbc` lines 9618–9625) with no copper pour. At `230 °C/W × 0.90 W = 207 °C` rise, the die immediately hits `MCP73831`'s internal thermal regulation loop (`~125–150 °C`), throttling charge current down to ~200–250 mA while running the SOT-23-5 package scalding hot ~5 mm from `C1` (`Rubycon 25TWL10MEFC5X11`, rated only `85 °C / 2000 h`). This accelerates capacitor drying and extends actual charge time well beyond the ~2.5 h nominal estimate.
- **Recommendation:** Either accept slower charging cleanly by increasing `R4` to `3.3 kΩ` (~300 mA, `P_D ≈ 0.54 W`) or `3.9 kΩ` (~256 mA, `P_D ≈ 0.46 W`), or add local copper pours on `GND`, `VBUS`, and `VBAT` around `U1` (and consider a 105 °C capacitor for `C1`). Measure `U1` case temperature and actual charge current on the first board.

#### AG-103 — Stern build (`8.25 Ω`) overloads resistors on shorted LED & crowds 25 mA limit
- **Severity:** High | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` (`stern` builds) | **Classification:** New (shorted-LED overload & parallel current hogging) / Known (`RX-10` for 24.3 mA low-Vf figure)
- **Evidence:** In `combined/fab/stern/bom.csv` and `combined_usbc/fab/stern/bom.csv`, all 12 positions fit Cree `C535A-WJN-CU0W0231` white LEDs (`25 mA` max) in two 6-parallel banks with `R1 = 8.25 Ω` (`0.4 W` 0204 Vishay) and `R2 = 8.25 Ω` (`0.6 W` 0207 YAGEO). Under a single shorted-LED fault on a full cell (`4.18 V`), `I = 4.18 / 8.25 = 0.507 A` and `P = 4.18² / 8.25 = 2.12 W`—**5.3×** `R1`'s 0.4 W rating and **3.5×** `R2`'s 0.6 W rating. Because the cell's PCM overcurrent threshold is typically 2–4 A, the PCM will not trip and the resistor will smoke or burn open inside the sealed tube. Furthermore, `stern_white.md` calculates `24.3 mA/LED` on a full cell for a low-Vf batch assuming identical sharing across 6 parallel LEDs; with normal Vf spread (~0.1–0.2 V) and negative temperature coefficient in a shared-resistor parallel bank, individual LEDs can easily exceed the 25 mA absolute maximum.
- **Recommendation:** For the stern build, raise `R1` and `R2` to at least `10 Ω` (reducing low-Vf full-cell current to ~20.9 mA/LED and raising runtime from 7.3 h to 8.3 h per `stern_white.md`), or use a 1 W / fusible resistor if `8.25 Ω` is kept.

#### AG-104 — Bow builds run below `SW1` silver-contact minimum load (160 mA)
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` (`bow`, `usbb`, `sealed`, `jlcpcb`) | **Classification:** Known (`RX-12`, `README.md`, `sim/runtime_model.py`)
- **Evidence:** Both `SW1` options (`Omron V-154-1C25` and sealed `D2VW-5L3-1HS`) have silver-alloy contacts with an Omron recommended minimum load of `160 mA at 5 V DC`. Per `sim/runtime_model.py` and `README.md`, the bow builds start at `87–93 mA` at `4.18 V`, dropping to `~60–66 mA` at `3.7 V` and `<40 mA` near cutoff—less than half the minimum wetting current at lower voltage. In a damp rowing environment, silver contacts operated below minimum load develop sulfide/oxide films and become intermittent.
- **Recommendation:** Track `SW1` contact resistance during field trials (especially on bow lights), and use the sealed `D2VW-5L3-1HS` (`sealed` build) where moisture exposure is expected. For a bow-only build that never runs stern current, a gold-contact switch would avoid dry-circuit tarnish.

#### AG-105 — `D13` leads under `SW1` base conflict with JLCPCB THT lead trim
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** Known (`RX-15` accepted 2 `pth_inside_courtyard` errors) / New (JLCPCB THT lead-trim assembly conflict)
- **Evidence:** `combined_usbc_drc.rpt` lines 30–37 report 2 `pth_inside_courtyard` errors for `D13` pads `(138.65, 56.27)` (`/STAT`) and `(138.65, 53.73)` (`/CHG_A`) inside `SW1`'s courtyard. In `combined_usbc/fab/jlcpcb/bom.csv`, JLCPCB wave-/hand-solders `D13`, while `SW1` is bolted on later by hand (`quote.md` line 17). Standard JLCPCB through-hole assembly leaves 1–2 mm lead stubs protruding on `B.Cu`, which will prevent `SW1`'s flat base from seating and press live `/CHG_A` (5 V via 3.3 kΩ) and `/STAT` pins against the switch body where water collects.
- **Recommendation:** Add an explicit post-JLCPCB assembly step in `combined_usbc/fab/jlcpcb/quote.md` and `README.md`: flush-cut `D13`'s leads (and `J1`'s if fitted) on `B.Cu` and apply polyimide tape over the switch footprint before bolting `SW1`.

#### AG-106 — No USB ESD/overvoltage, battery reverse-polarity, or cold-charge protection
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** Known (`CS-2` / `rowkraft_nav_board_2026-12-09.md`)
- **Evidence:** Neither `combined/kicad/netlist.md` nor `combined_usbc/kicad/netlist.md` includes a TVS diode or fuse on `VBUS` (`MCP73831` abs max `V_DD = 7.0 V`), reverse-polarity protection on `BT1`'s wire pads (`RED`/`BLACK`), or an NTC thermistor input (`MCP73831` has none). Reversing `BT1` leads during hand soldering immediately reverse-biases `U1` and `C2`; charging below 0 °C (common in early-morning rowing boathouses) risks lithium plating.
- **Recommendation:** Inherited from the original RowKraft circuit and acceptable for a faithful reference design, but document "never charge below 0 °C" and "verify `RED`/`BLACK` polarity with a meter before soldering `BT1`" in assembly notes. (Other designs in this repo such as `d18650`/`updatedSimple` exist specifically to add these protections.)

#### AG-107 — Optical, chromaticity, and stern-runtime shortfalls vs COLREGs / 8 h target
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** Known (`CS-2`, `RX-3`, `RX-4`, `RX-10`, `led_match_fable.md`, `stern_white.md`) / New (950 mAh min-capacity stern runtime)
- **Evidence:**
  - *Bow light:* LEDs face strictly abeam with no dead-ahead LEDs and no sector cutoff (`rowkraft_nav_board_2026-12-09.md` §10); Cree `C5SMF` oval LEDs have a narrow ~45° vertical beam (and the datasheet does not state in words which axis is wide, `led_match_fable.md` line 81); both green options (`520–530 nm` Cree, `515–530 nm` TOGIALED) are on the yellow side of COLREGs Annex I green, worsened slightly by running Cree green at only `~2.4 mA` (`led_alternatives_fable.md` lines 129, 139).
  - *Stern build:* Fitting all 12 white LEDs (`RX-10`) turns it into an all-round white light rather than a 135° stern light; edge-on dead zones drop bare intensity to `2.4 cd` at 62.5° off-axis (`stern_white.md` line 43), well below 2 nm (`4.3 cd`) even before ~40% tube attenuation. Modelled runtime is `7.3 h` on 1000 mAh typical (`stern_white.md` line 5), which falls to `~6.9 h` at the Jauch cell's `950 mAh` minimum rating (`bom.csv` line 2)—under RowKraft's "at least 8 hours" claim.
- **Recommendation:** Treat the RowKraft board as a recreational/reference light rather than COLREGs-compliant; verify one Cree oval LED's beam orientation in the real tube before ordering production quantities.

#### AG-108 — Parallel `J2`/`J3` USB-C sockets share `VBUS`/`CC1`/`CC2` without isolation
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** New
- **Evidence:** In `combined_usbc/kicad/netlist.md` (lines 70–71, 79), `J2` and `J3` are wired directly in parallel on `VBUS`, `GND`, `CC1`, and `CC2` (sharing `R5` and `R6`). Both `README.md` (line 76) and `combined_usbc/fab/bom.csv` (line 9) state: *"Solder it in when J2 fails, or fit it as a second port."* If both sockets are fitted and two cables are ever plugged in simultaneously, two 5 V USB sources are shorted directly together on `VBUS` with no ORing diodes, and their `Rp` pull-ups fight on `CC1`/`CC2`. Additionally, if `J2` fails due to corrosion bridging `VBUS` or `CC` pins to `GND` and is left on the board when `J3` is populated, `J3` will also be shorted out.
- **Recommendation:** Update `README.md` and `bom.csv` to state clearly: fit **only one** USB socket (`J1`, `J2`, or `J3`) at a time, and desolder/remove a failed `J2` (or verify no shorts on `VBUS`/`CC1`/`CC2`) before soldering `J3`.

#### AG-109 — `SW1` body overhangs top board edge by 1.26 mm on `combined` (unported fix)
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined` | **Classification:** Known (`RX-12` noted the overhang) / New (unported to `combined`)
- **Evidence:** On `combined/kicad/RowKraft.kicad_pcb`, `SW1` sits at `(127.125, 58.100)`, placing its top-right `B.Fab` corner `(12.992, -9.36)` at `y = 48.74 mm`—`1.26 mm` past the top board edge (`y = 50.00 mm`), visible in `combined/fab/render_usb_face.png`. `RX-12` fixed this on `combined_usbc` by shifting `SW1` 1.3 mm down to `y = 59.400`, but the fix was never ported back to `combined`.
- **Recommendation:** Either verify on a real RowKraft board and cap whether the original switch body truly overhangs the top edge (and document it as intentional on `combined`), or port the 1.3 mm downward shift (along with the updated keepout zone from AG-101) to `combined`.

#### AG-110 — `BT1` Jauch cell exceeds drawn outline (0.2 mm to LEDs, 0.15 mm to bottom edge)
- **Severity:** Medium | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** Known (`RX-9`) / New (exact clearances)
- **Evidence:** `LiPo_603450_WirePads.kicad_mod` at `(127.5, 100.05)` draws a `34.0 × 51.2 mm` cell outline (`x = 110.5..144.5`, `y = 106.35..157.55`). The chosen Jauch `LP523450JU+PCM` cell is `52.5 × 34.8 × 5.4 mm` (`bom.csv` line 2). Centered at `x = 127.5`, its edges reach `x = 110.1` and `144.9`—only **0.20 mm** from the `D1–D6` 5 mm LED bodies (`x = 109.90` and `145.10`) and overlapping their courtyards by 0.52 mm per side. Vertically, starting at `y = 106.35`, a `52.5 mm` cell reaches `y = 158.85`—only **0.15 mm** from the bottom board edge (`y = 159.0`), leaving virtually no tolerance for pouch seal-tab variance or tube end-cap radius.
- **Recommendation:** Test-fit an actual Jauch `LP523450JU+PCM` pouch on the first board before ordering volume; if it rubs `D1–D6` or protrudes past `y = 159 mm`, nudge the cell up ~1–2 mm toward `y = 105` (watching lead bend radius) or reconsider a true `≤50 mm` cell.

#### AG-111 — JLCPCB bow builds under-drive TOGIALED green (`R1 = 47 Ω`) & mix beam shapes
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` (`jlcpcb` builds) | **Classification:** Known (`RX-7`, `led_alternatives_fable.md`)
- **Evidence:** Both `combined/fab/jlcpcb/bom.csv` and `combined_usbc/fab/jlcpcb/bom.csv` fit TOGIALED `C331033` green (110° round) with `R1 = 47 Ω` (`C119150`) and Cree `C6138614` red (100°×45° oval) with `R2 = 33 Ω`. As `bom.csv` line 8 and `RX-7` note, `47 Ω` under-drives the TOGIALED green to ~3.6 cd vs ~5.3 cd red at 3.7 V (~32% dimmer), whereas `led_alternatives_fable.md` (line 15, 116) showed `27 Ω` (`C119144`) matches them at 5.2 vs 5.3 cd (102%). Additionally, `combined/fab/quote.md` ($123.21) was never requoted after `R1` changed from `C119144` to `C119150`.
- **Recommendation:** For JLCPCB-assembled bow boards using TOGIALED green `C331033`, restore `R1 = 27 Ω` (`C119144`) in `jlcpcb/bom.csv` (and note the intentional build-specific value) to restore red/green brightness balance.

#### AG-112 — Unused `SW2` live holes 0.45 mm from `SW1` pad 2; stale schematic note names gold 700C
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined_usbc` | **Classification:** New
- **Evidence:** The push-button option (`SW2`) was dropped from all builds on 2026-12-12 (`combined_usbc/board.json` line 82), yet `SW2`'s three `1.85 mm` drill / `2.6 mm` diameter plated holes remain on `combined_usbc/kicad/RowKraft.kicad_pcb` (lines 7650–7675) with `pad 2` on live `/VBAT` and `pad 3` on `/VSW`. `SW2` `pad 1` at `(121.5, 73.3)` has only **0.456 mm** edge-to-edge clearance to `SW1` `pad 2` (`/VBAT`) at `(118.45, 71.90)` (and `SW1`'s COM tab overhangs it in `render_battery_face.png`), creating exposed live copper in a wet tube. Furthermore, the blue note in `combined_usbc/kicad/schematic.png` still reads *"Second build option for the switch: E-Switch 700C latching push button (700CSP7B60M2RE, upright)..."*—both stale (option dropped) and naming the gold-contact `M2RE` (0.4 VA = 96 mA max at 4.18 V), which is over-rated for the stern build (~230 mA).
- **Recommendation:** Update or remove the `SW2` note in `combined_usbc/kicad/RowKraft.kicad_sch` (never recommend `M2RE` for stern), and on the next board spin consider removing `SW2` or leaving its pads unrouted/tented unless a latching button is revived.

#### AG-113 — Dim `D13` (0.91 mA), detached legend on `combined_usbc`, `R1`/`Green` silk overlap
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** New (current & legend placement) / Known (`RR-7` for `R1`/`Green` silk overlap)
- **Evidence:** `R3 = 3.3 kΩ` limits `D13` (yellow charge LED) to `(5.0 - 2.0) / 3300 = 0.91 mA`, which is dim in daylight/boathouse lighting (particularly for the smaller 3 mm diffused `204-10UYD` on `combined_usbc`). On `combined_usbc` (`render_usb_face.png`), `"On: Charging"` / `"Off: Complete"` at `(138, 67.4)` / `(138, 68.8)` sit 11 mm below `D13` (`y = 55`) with the M3 nut between them. Both DRC reports (`combined_drc.rpt` line 98, `combined_usbc_drc.rpt` line 103) also flag `R1`'s reference designator overlapping the `"Green"` silkscreen text on `F.SilkS`.
- **Recommendation:** Verify `D13` visibility in daylight on the first board (lowering `R3` to `1.0–1.5 kΩ` gives 2–3 mA if too dim), and nudge `R1`'s reference designator ~1.5 mm left so it clears `"Green"`.

#### AG-114 — Variant/documentation drift (`designs/README.md`, `board.json`, orphan footprint, schematic values)
- **Severity:** Low | **Status:** Proven | **Board(s):** `combined_usbc`, `combined` | **Classification:** Known (`AG-56` for `designs/README.md:33`, marked Fixed but still unfixed) / New (other items)
- **Evidence:**
  1. `designs/README.md` line 33 still states `combined_usbc` has *"parts lists for four builds (none uses the push-button holes) and no gerbers"*, contradicting `combined_usbc/fab/jlcpcb/gerbers.zip` (committed in `cf4611d`).
  2. `combined_usbc/board.json` omits `jlcpcb` from its `builds` object (unlike `combined/board.json`), and `designs/RowKraft/README.md` "Builds" table lacks a column for it.
  3. `combined_usbc/board.json` line 85 (and `REVIEWS.md` line 51 `RX-12`) states `SW2` holes are at `y = 73.3, 78.0 and 83.0`, whereas the actual PCB `pad 3` is at `y = 82.7` (`78.0 + 4.70`).
  4. `combined_usbc/kicad/RowKraft.pretty/USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` is an unused orphan footprint left over from before `RX-13`.
  5. Both `netlist.md` files still give `D1–D6` the value `"Green straw-hat"` even though the base `bow` BOMs fit Cree `C5SMF-GJE-CW34Q7T2` oval LEDs.
- **Recommendation:** Fix `designs/README.md:33`, add `jlcpcb` to `combined_usbc/board.json` `builds` and `README.md`, correct `83.0 → 82.7`, delete the unused Amphenol `.kicad_mod`, and update `D1–D6` values to `"Green oval"` when next editing the schematics.

#### AG-115 — Generator ERC/DRC warning debt & JLCPCB landed cost (~$42–$43) over $35 target
- **Severity:** Info | **Status:** Proven | **Board(s):** `combined`, `combined_usbc` | **Classification:** Known (`RR-7`, `RX-2`, `RX-16`)
- **Evidence:** Both ERC reports show 88 warnings (off-grid pins/wires and library mismatches from the retired KiCad 7 generator), and both DRC reports show 20 `lib_footprint_mismatch`, 2 `silk_edge_clearance` (`J1` outline), and 1 `net_conflict` (`SW1` pin 3 NC has no pad). On cost, hand-assembled boards (`parts_sourcing.md`, 5 bow + 5 stern, including `BT1`) land at `$29.01` (bow) and `$30.38` (stern)—under the $35 board target excluding labor—but JLCPCB-assembled boards (`$28.80` for `combined`, `$28.16` for `combined_usbc`) plus the ~$14.20 landed Jauch cell total **~$42–$43/board**, above $35.
- **Recommendation:** Acceptable for a reference design; if `combined_usbc` is ever ordered at volume, re-evaluate BOM/assembly cost against `updatedSimple` or `d18650`.

---

### 3. Earlier Conclusions I Disagree With

1. **`AG-56` marked `Fixed` in `designs/RowKraft/review/antigravity_review_response.md` (line 35):** The response marks `AG-56` as Fixed, and `combined_usbc/board.json:5` and `:83-84` were indeed updated, **but `designs/README.md:33` was missed** and still reads *"with parts lists for four builds (none uses the push-button holes) and no gerbers"* at commit `d2acfd9`.
2. **`RR-4` marked `"done; the board has a B.Cu keep-out over the switch base (no tracks, vias or pours)"` in `REVIEWS.md` (line 30) and `RX-12` marked `Done` (line 51):** While true on `combined`, moving `SW1` 0.5 mm left and 1.3 mm down on `combined_usbc` in `RX-12` left the `"switch base (RR-4)"` keepout polygon behind at its old coordinates, allowing `/CC1` via `(114.36, 68.09)` and its `B.Cu` track to run directly under `SW1`'s body (AG-101).
3. **`RX-7` marked `Fixed` in `REVIEWS.md` (line 46):** Changing `R1` in `combined/fab/jlcpcb/bom.csv` (and carrying it into `combined_usbc/fab/jlcpcb/bom.csv`) from `27 Ω` to `47 Ω` resolved a schematic-vs-BOM value discrepancy at the cost of optical performance: with the TOGIALED green `C331033` that JLCPCB fits, `47 Ω` dims the green bank to ~3.6 cd vs ~5.3 cd red (32% dim), contradicting `led_alternatives_fable.md`'s recommendation to keep `27 Ω` (5.2 vs 5.3 cd) for the JLCPCB build (AG-111).
4. **`RX-10` marked `Decided` in `REVIEWS.md` (line 49) without fault-mode analysis:** The stern decision (`R1 = R2 = 8.25 Ω`, 12× Cree white) accepted the 7.3 h runtime and all-round pattern, but missed that a single shorted LED puts `2.12 W` into `0.4 W` (`R1`) / `0.6 W` (`R2`) resistors without tripping the PCM, and that 6-parallel current hogging can push a low-Vf LED past its 25 mA limit (AG-103).

---

### 4. What to Measure on the First Boards (Priority Order)

1. **`U1` (`MCP73831`) temperature, actual charge current, and `C1` temperature during fast charge (AG-102):** Start from a depleted cell (~3.1–3.2 V) on a 5.0–5.25 V USB supply; log `V_BUS`, `V_BAT`, `I_CHG`, `U1` case temperature, and `C1` body temperature over a full charge cycle to see how hard thermal foldback throttles charging and whether `C1` approaches 85 °C.
2. **Mechanical fit in the real RowKraft tube and cap (AG-105, AG-109, AG-110):** Verify `SW1` lever actuation depth with the cap screwed on (`combined_usbc` is 1.3 mm lower than `combined`), check `BT1` (Jauch `LP523450JU+PCM`) clearance to `D1–D6` and the bottom edge, and verify `J1`/`D13` flush-cut leads + polyimide tape sit flat under `SW1`.
3. **Per-LED current sharing and thermal stability on bow and stern builds (AG-103, AG-107):** Measure individual LED currents (or `V_f` and resistor drop) across all 6 parallel LEDs in each bank at `4.18 V`, `3.7 V`, and `3.3 V` to check for current hogging—especially on the stern build (verify no LED exceeds 25 mA) and on the low-current Cree green bank (~2.4 mA).
4. **Optical beam pattern, horizontal/vertical axes, and colour in the real tube (AG-107, AG-111):** Confirm on a sample Cree `C5SMF` LED that the wide 100° axis is indeed horizontal as placed; measure abeam, dead-ahead, and ±20° vertical intensity (and stern 62.5° off-axis intensity) through the real translucent tube with the Opple Light Master.
5. **USB-C charging negotiation and `D13` daylight visibility (AG-113):** Test `combined_usbc` with a USB-C-to-USB-C PD charger (verify 5 V VBUS turns on via `R5`/`R6` 5.1 kΩ) and check whether `D13` at 0.91 mA is clearly visible in bright boathouse lighting.
6. **`SW1` contact resistance over time on bow builds (AG-104):** Measure voltage drop across `SW1` initially and after repeated wet/dry cycles at ~65–90 mA to watch for silver-contact tarnish below the 160 mA minimum load.

---

### 5. What I Found Sound, and What I Could Not Check

#### Sound
- **Core charger schematic (`U1`, `C1`, `C2`, `R3`, `R4`, `D13`):** Pinout of `MCP73831T-2ACI/OT` matches Microchip's SOT-23-5 datasheet (`1 STAT`, `2 VSS`, `3 VBAT`, `4 VDD`, `5 PROG`); `STAT` active-low sink driving `D13` cathode with `R3` to `VBUS` matches the "On: Charging / Off: Complete" behavior; `C1`/`C2` 10 µF exceed the 4.7 µF datasheet minimum; `U1` preconditioning (50 mA) wakes a PCM-cutoff flat cell cleanly.
- **USB-C `CC1`/`CC2` termination (`combined_usbc`):** Dedicated 5.1 kΩ 1% pull-downs (`R5` on `CC1`, `R6` on `CC2`) to `GND` properly advertise a USB-C sink to PD/USB-C hosts.
- **LED polarity, face assignment, and opaque-cap clearance:** All 12 LEDs have cathodes (flats) facing inward and anodes outward, matching the traced RowKraft/Water Buffalo boards; `D7–D12` (red) on `F.Cu` and `D1–D6` (green) on `B.Cu` allow correct port/starboard orientation; highest nav LEDs (`D1`/`D10` at `y = 76.44 mm`) clear the 15.9 mm opaque cap (`y = 65.9 mm`) by 8 mm.
- **Track widths for normal currents:** `VBUS` (0.6–1.0 mm), `VBAT` (0.8–1.0 mm), `VSW` (0.8 mm), `RED_A` (0.75–0.8 mm), and `GRN_A` (0.6 mm) are ample for 500 mA charge and 87–232 mA LED loads.
- **JLCPCB `cpl.csv` parity and `J2`/`J3` clearances:** All 20 (`combined`) and 23 (`combined_usbc`) `cpl.csv` rows match their `jlcpcb/bom.csv` designators and PCB pad midpoints; `J2` and `J3` clear both `SW1`'s body (>1.1 mm) and the 56.3 mm tube wall (>10 mm radial clearance).
- **Zero ERC errors and zero unconnected pads** on both `combined` and `combined_usbc` in today's KiCad 10 checks.

#### Could Not Check
- **Live distributor stock, pricing, and original datasheets** (no web/shell execution used): relied on figures recorded in `bom.csv`, `parts_sourcing.md`, `led_match_fable.md`, `led_alternatives_fable.md`, and `stern_white.md` (notably `Cree C535A-WJN` datasheet CLD-CT877, `Mill-Max 897-43-004-90-000000` pin-to-footprint match against KiCad's generic `USB_B_OST_USB-B1HSxx_Horizontal`, and Digi-Key live prices).
- **Gerber zip file contents:** Binary `.zip` archives (`combined/fab/gerbers.zip`, `combined/fab/jlcpcb/gerbers.zip`, `combined_usbc/fab/jlcpcb/gerbers.zip`) could not be unpacked without a shell, so Gerber-to-PCB parity was not directly inspected.
- **Physical enclosure cap geometry:** Internal cap liner depth vs. `SW1`'s 1.3 mm lower lever position on `combined_usbc` and exact tube end-cap radius at `y = 159 mm` for `BT1` fit.
- **OSH Park DRC compliance:** OSH Park's 6 mil / 10 mil / 15 mil copper-to-edge rules were not checked via DRC (only KiCad's board rules were run in `evidence/`).

### Prompt

````text
You are doing an independent design review of ONE hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit d2acfd9 on main, plus uncommitted changes that only move review documents). Do not modify, create or delete any file inside that repository.

The repository holds designs for rowing-shell navigation lights: a nav light (red to port, green to starboard) at the bow and a white stern light, each a 55 x 109 mm board standing in a translucent tube (56.3 mm inside, opaque screw cap over the top 15.9 mm), a drop-in replacement for the RowKraft light's board. Start with README.md, AGENTS.md ("Words the user uses" explains the board edges and coordinates) and designs/README.md.

## Design to review

designs/RowKraft: the c.2012 RowKraft Beacon board reverse engineered from photographs, a reference design with replacement parts. Board combined/ (builds: bow, stern, JLCPCB bow) and its board variant combined_usbc/ (USB-B or USB-C socket, alternative switches). Review the variant as part of this design.

Review only this design, including its variants. Other designs may be read for comparison, but report findings on this one only.

## Rules

- IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools, and your file write tool for the one report file named below.
- What a shell would have given you is in C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/RowKraft/evidence/: git_log.txt (last 40 commits touching the design, with files), files.txt (git ls-files of the design), and for each board <board>_erc.rpt and <board>_drc.rpt (kicad-cli 10, all severities, with schematic parity, run today on copies).
- For each board read kicad/netlist.md (every part with value, LCSC, MPN, footprint, pins and nets; every net with its pins) where it exists, rather than the .kicad_sch. Read the .kicad_pcb for positions, footprints, tracks and zones. Read fab/ (bom.csv, cpl.csv, quote.md), board.json, design.json, sim/ (scripts, README and results_*.json) and the design's README or report/section.md.
- Give evidence for every finding: file, reference designators, nets, coordinates, datasheet figures, your calculation. Keep proven faults apart from suspected ones, and say what you could not check.

## Step 1: your own review

Do this BEFORE opening anything in designs/RowKraft/review/, any REVIEWS.md, common/SharedReviewSummary.md, any *_review*.md file or any PDF. Check at least:
1. Schematic: every IC's pins against its datasheet figures as you know them, power path, charging and cell protection, reversed cell or reversed plug, USB input, LED currents and resistor or driver settings, on/off circuit, absolute maximum ratings, what happens at a flat cell and at first power-up.
2. Board: placement against the tube and the edges, LED faces and sides (red to port and green to starboard with the LED edge to the bow), parts under the opaque cap, courtyards, track widths against current, thermal, connectors and mechanical fit, silkscreen and polarity marks, the ERC and DRC reports.
3. Fab files: bom.csv against netlist.md (LCSC, MPN, values, footprints), cpl.csv designators, positions and rotations against the board, quote.md against the BOM, stale or missing files.
4. Requirements: brightness and range (1 nm and 2 nm), sector cut-offs, run time, charge time, cost, as the design's own documents state them, and whether the simulations and results files support the claims.
5. Variants (if any): differences from the base board that are not listed in board.json "variant_of" / "builds", and fixes made to one board and not the others.

Save your Step 1 findings in the report file before Step 2.

## Step 2: compare with earlier reviews

Now read designs/RowKraft/review/ (REVIEWS.md, the dated reviews, antigravity_review.md, fable_review.md and the response files, where they exist) and common/SharedReviewSummary.md. For each of your findings add "New" or "Known (<ID>)". List earlier conclusions (Fixed, Done, Decided, or a response's verdict) you disagree with, and why. Do not delete Step 1 findings that turn out to be known.

## Report

Write the report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/782536182889/scratchpad/agn/RowKraft/review.md (that file only). Start with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and your method. Then:
1. Verdict: is this design ready to order as prototypes, and what must be done first.
2. Findings table, then one paragraph or more per finding. Number them R-1, R-2, ... (they will be given AG numbers when filed). For each: short title, severity (Critical / High / Medium / Low / Info), proven or suspected, board(s), evidence, recommendation, and New or Known.
3. Earlier conclusions you disagree with.
4. What to measure on the first boards, in priority order.
5. What you found sound, and what you could not check.
Use heading levels ### and below. Also print a one-paragraph summary as your final answer.
````

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on RowKraft: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../d18650/review/antigravity_review.md#2026-12-14-repository-consistency-check), [preliminary](../../preliminary/review/antigravity_review.md#2026-12-14-repository-consistency-check), [updatedSimple](../../updatedSimple/review/antigravity_review.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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
| AG-56 | High | `designs/README.md` and `RowKraft/combined_usbc/board.json` state `combined_usbc` has no gerbers/CPL/quote and "five builds" |
| AG-63 | Medium | `RowKraft/combined/fab/parts_sourcing.md` states `"R1 and R2 33 ohm"` for a bow light (`R1` is `47 ohm`) |
| AG-64 | Medium | `RowKraft/README.md` and RowKraft BOM `Alternate` notes retain stale `R1 = 27 ohm`, old currents, `gen/build.py`, `runtime_model.py`, and dropped `push` build |
| AG-65 | Medium | `RowKraft/combined/board.json` and `RowKraft/review/REVIEWS.md` Design table contradict committed quotes, KiCad 10 conversion, and routing |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-69 | Low | Minor `updatedSimple` runtime / candela rounding mismatches against `sim/results_runtime.json` (and `rowkraft_original` `7.3` vs `7.4 h`) |
| AG-72 | Low | Broken file path in `RowKraft/review/review_2026-12-12.md`, omitted documents in index READMEs, and minor internal count mismatch |

---

### Findings

#### AG-56 — `designs/README.md` and `RowKraft/combined_usbc/board.json` state `combined_usbc` has no gerbers/CPL/quote and "five builds"
- **Severity:** High
- **Side A (stale metadata):**
  - `designs/README.md:33` — `"with parts lists for four builds (none uses the push-button holes) and no gerbers"`.
  - `designs/RowKraft/combined_usbc/board.json:5` — `"Parts lists for five builds in fab/ (builds); no gerbers, position file or quote yet."`
  - `designs/RowKraft/combined_usbc/board.json:83-84` — under `switch_options.push`, `"manufacturer": "E-Switch"`, `"mpn": "C&K 8161SHCQE2 (silver contacts, in the push build since 2026-12-12...)"`.
- **Side B (committed files & current docs):**
  - `files.txt` (`designs/RowKraft/combined_usbc/fab/jlcpcb/{gerbers.zip,bom.csv,cpl.csv,quote.md}` and `fab/oshpark/quote.md`), `designs/RowKraft/combined_usbc/fab/jlcpcb/quote.md:3-43` (`$134.69` for 10 boards, commit `cf4611d`), `designs/RowKraft/README.md:37, 141`, and `designs/RowKraft/review/REVIEWS.md:55-56` (`RX-16`, `RX-17`) — all confirm `combined_usbc` has committed gerbers, CPL, and both JLCPCB and OSH Park quotes.
  - `designs/RowKraft/combined_usbc/board.json:12-66` — the `builds` object lists **four** builds (`bow`, `usbb`, `sealed`, `stern`), not five (`jlcpcb` is not listed in `builds`, and `:68, 82` explicitly state the `push` build was dropped on 2026-12-12). Also `8161SHCQE2` is a **C&K** part, not E-Switch.
- **Which side is right and why:** The committed fab files, `RowKraft/README.md`, and `REVIEWS.md` are right.
- **Recommendation:** Update `designs/README.md:33` to reflect the committed gerbers and quotes; update `designs/RowKraft/combined_usbc/board.json:5` (and add `jlcpcb` to `builds` if all five builds including JLCPCB should be indexed), and fix `:83-84` (`manufacturer` and dropped `push` build wording).

---

#### AG-63 — `RowKraft/combined/fab/parts_sourcing.md` states `"R1 and R2 33 ohm"` for a bow light (`R1` is `47 ohm`)
- **Severity:** Medium
- **Side A (`parts_sourcing.md` intro):**
  - `designs/RowKraft/combined/fab/parts_sourcing.md:14` — `"A bow light is the common parts plus D1-D12 (green and red), R1 and R2 33 ohm."`
- **Side B (same file tables & BOM):**
  - `designs/RowKraft/combined/fab/parts_sourcing.md:53-54, 111, 147-148` and `designs/RowKraft/combined/fab/bom.csv:8-9` — specify **`R1 = 47 ohm`** (`Vishay MBA02040C4709FCT00`) and **`R2 = 33 ohm`** (`YAGEO MF0207FTE52-33R`).
- **Which side is right and why:** `R1 = 47 ohm` and `R2 = 33 ohm` (confirmed by `RX-6`, `bom.csv`, `netlist.md`, and the line items in `parts_sourcing.md` itself). `:14` is a typo from when `R1` was changed.
- **Recommendation:** Change `designs/RowKraft/combined/fab/parts_sourcing.md:14` to `"R1 47 ohm and R2 33 ohm"` and rebuild `Parts Sourcing.pdf`.

---

#### AG-64 — `RowKraft/README.md` and RowKraft BOM `Alternate` notes retain stale `R1 = 27 ohm`, old currents, `gen/build.py`, `runtime_model.py`, and dropped `push` build
- **Severity:** Medium
- **Side A (stale text):**
  1. `designs/RowKraft/README.md:92` — `"The JLCPCB build keeps the TOGIALED green and 27 ohm (C119144)"`; the same stale `"with R1 27 ohm"` appears in the `Alternate` column of `D1..D6` in `designs/RowKraft/combined/fab/bom.csv:4`, `designs/RowKraft/combined_usbc/fab/bom.csv:4` (and `usbb/bom.csv`, `sealed/bom.csv`).
  2. `designs/RowKraft/README.md:93` — `"red runs at about 23 mA, green about 7 mA"`.
  3. `designs/RowKraft/README.md:96` — `"Running it [gen/build.py] again would overwrite these part numbers"`.
  4. `designs/RowKraft/README.md:127` — `"the script itself [runtime_model.py] still prints the 15 ohm case"`.
  5. `designs/RowKraft/combined_usbc/fab/bom.csv:15` (`SW1` `Alternate`, also in `usbb/` and `stern/` BOMs) — `"latching push button in the SW2 holes (push build)"`.
- **Side B (current design & files):**
  1. `designs/RowKraft/README.md:21`, `designs/RowKraft/combined/fab/jlcpcb/bom.csv:6`, `designs/RowKraft/combined/fab/bom.csv:8`, and `designs/RowKraft/review/REVIEWS.md:46` (`RX-7`) — JLCPCB build uses **`47 ohm` (`C119150`)**.
  2. `designs/RowKraft/README.md:91` (`"about 9-11 mA through R2 = 33 ohm"`) and `:127` (`"red 11.0 mA per LED, green 3.5 mA"`) — `23 mA / 7 mA` were the original `15 Ω / 27 Ω` currents.
  3. `designs/RowKraft/README.md:7, 135` and `REVIEWS.md:32` (`RR-6`) — `gen/build.py` now refuses to run.
  4. `designs/RowKraft/README.md:142` and `help.txt` (`RowKraft/sim/runtime_model.py`) — `--build original|bow|jlcpcb|stern` prints all four builds by default.
  5. `designs/RowKraft/combined_usbc/fab/bom.csv:16` (the very next line) — `"The push-button build was dropped on 2026-12-12"`.
- **Which side is right and why:** Side B is right in all five cases; Side A consists of leftover paragraphs from before `RR-6`, `RX-6`, `RX-7`, and the `push` build removal.
- **Recommendation:** Update `designs/RowKraft/README.md:92-96, 127` and remove the stale `with R1 27 ohm` and `(push build)` notes from the RowKraft BOM CSVs.

---

#### AG-65 — `RowKraft/combined/board.json` and `RowKraft/review/REVIEWS.md` Design table contradict committed quotes, KiCad 10 conversion, and routing
- **Severity:** Medium
- **Side A (stale status):**
  - `designs/RowKraft/combined/board.json:5` — `"Not quoted, not built."`
  - `designs/RowKraft/review/REVIEWS.md:17, 19` — `"State on 2026-12-12"`: `"Generated by script (KiCad 7 files, autorouted); reviewed once. Not built"`.
- **Side B (current records):**
  - `designs/RowKraft/combined/fab/quote.md:3-19` — records three JLCPCB assembly quotes (latest `$123.21` on 2026-12-12 15:00) plus a bare-board quote.
  - `designs/RowKraft/review/REVIEWS.md:32-34` (`RR-6`, `RR-8`) and `:50-56` (`RX-11` to `RX-17`) — record KiCad 10 conversion, retirement of `gen/build.py`, copper hand-traced from Water Buffalo, and the `combined_usbc` variant with JLCPCB (`$134.69`) and OSH Park quotes.
- **Which side is right and why:** Side B is right; the two summary lines were never updated after the initial commit.
- **Recommendation:** Update `designs/RowKraft/combined/board.json:5` and `designs/RowKraft/review/REVIEWS.md:17, 19`, and rebuild the review summary PDF.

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
