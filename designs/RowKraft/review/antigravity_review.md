# Antigravity reviews of RowKraft

Reviews of the RowKraft design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-18 | [RowKraft USB-C final design review](#2026-12-18-rowkraft-usbc-final-review) | AG-214 to AG-223 | Gemini 4 Carbon (medium), through `agy` | `93bc6ae` |
| 2026-12-14 | [RowKraft second independent review](archive/antigravity_review_2026-12-14-rowkraft-second-independent-review.md#2026-12-14-rowkraft-second-independent-review) | AG-142 to AG-154 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [RowKraft independent review](archive/antigravity_review_2026-12-14-rowkraft-independent-review.md#2026-12-14-rowkraft-independent-review) | AG-101 to AG-115 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |

---

<a id="2026-12-18-rowkraft-usbc-final-review"></a>

## 2026-12-18: RowKraft USB-C final design review (AG-214 to AG-223)

**Reviewer model:** Gemini 4 Carbon (medium), through `agy`  
**Repository commit:** `93bc6ae` on `main`  
**Design reviewed:** `designs/RowKraft` (board combined_usbc)  
**Method:** read-only, through `agy_run.py` with a brief from `common/review_brief.py` (focus: final design review of the combined_usbc board)

**Model:** Gemini 4 Carbon (Medium reasoning) · **Commit:** `93bc6ae` (`combined_usbc` fab stamp `f7dfa8c`)  
**Method:** Audited `combined_usbc` schematic nets ([netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/kicad/netlist.md)), PCB footprints/tracks/zones/outline ([RowKraft.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/kicad/RowKraft.kicad_pcb)), custom `.kicad_mod` files, KiCad 10 ERC/DRC reports, BOMs, [cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/jlcpcb/cpl.csv), [quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/jlcpcb/quote.md), [runtime_model.py](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/sim/runtime_model.py), and enclosure/LED studies ([enclosure_optics_2026-12-09.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/enclosure_optics_2026-12-09.md), [tube_measurements_2026-12-12.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/tube_measurements_2026-12-12.md)). Cross-checked variant parity against `combined` and then compared all candidates against `open_rows.md` and [antigravity_findings_index.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/review/antigravity_findings_index.md).

---

#### 1. Verdict

**Not ready to order as USB-C prototypes (`bow`, `sealed`, `stern`, or `jlcpcb`) until two pre-order blockers are cleared:**
1. **Clear known mechanical collision `RR-13` (`AG-142`):** Move `D14` (currently at `(140.0, 67.6)`, body edge `2.74 mm` from `SW1`'s right M3 hole `(138.203, 63.361)`) to `≥ 4.3 mm` from the hole center so an M3 hex nut (`3.18 mm` corner radius) and nut driver fit, then update `D14` in [cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/jlcpcb/cpl.csv) and regenerate `gerbers.zip` and `fab/` renders (`RX-19`). Explicitly select **LeadFree HASL** when ordering (JLCONE now defaults to OSP).
2. **Verify the 2026-12-16 battery change (`AG-214`):** Confirm `YDL603450` (`BT1`) PCM trip thresholds (`V_UVP ≥ 2.5 V`, `I_OCP ≥ 1.2 A`) with YDL or on sample cells before committing a build—the board has no UVLO or fuse of its own, and YDL's listing prints 300 mAh (`602030`) PCM specs.
3. **Recommended in the same spin as `RR-13`:** Disconnect or clear dropped `SW2` Pad 2 (`/VBAT`) out of the `F.Cu` `/GND` pour (`AG-217`), and for the JLCPCB bow build upgrade `R1` from `47 Ω 1/8 W` (`C119150`) to `68–82 Ω ≥ 0.25 W` to balance in-tube green/red flux and survive a shorted LED (`AG-215`, `AG-218`).

---

#### 2. Findings

| ID | Title | Severity | Status | Board | History |
| --- | --- | --- | --- | --- | --- |
| AG-214 | New `YDL603450` cell (`BT1`) has unverified/300 mAh-listed PCM specs and dual-polarity cut leads on an unprotected board | High | Proven | `combined_usbc`, `combined` | New (post-`9960036`; extends AG-147) |
| AG-215 | Beam solid-angle omission makes JLCPCB green 40–65% *brighter* than red in-tube and halves assumed Cree-oval flux | Medium | Proven | `combined_usbc`, `combined` | New (disputes AG-151) |
| AG-216 | `stern` build has no JLCPCB part numbers/BOM (breaking the 2-order cost model) and reaches ~3.1 cd vs 4.3 cd in-tube | Medium | Proven | `combined_usbc`, `combined` | New (extends AG-145) |
| AG-217 | Dropped `SW2` Pad 2 exposes unmasked live `/VBAT` `0.50 mm` inside the `F.Cu` `/GND` pour on an uncoated board | Medium | Proven | `combined_usbc` | New |
| AG-218 | JLCPCB bow build `R1` (`C119150`, `0.125 W`) is overloaded 3.0× (`0.37 W`) if one green LED shorts | Low | Proven | `combined_usbc`, `combined` | New |
| AG-219 | Spare USB-C `J3` sits 2.2 mm closer to the edge than `J2`, causing standard USB-C plug boots to bind on the tube rim | Low | Proven | `combined_usbc` | New |
| AG-220 | `sealed` bow build specifies 5 A silver `D2VW-5L3-1HS` (`160 mA` min) instead of drop-in gold `D2VW-01L3-1HS` (`100 mA` max, `1 mA` min) | Low | Proven | `combined_usbc` | New (advances AG-148) |
| AG-221 | 2026-12-16 change to 1200 mAh `YDL603450` left `design.json` `key_figures`, `combined/board.json`, and `runtime_model.py` at 1000 mAh | Low | Proven | `combined_usbc`, `combined` | New |
| AG-222 | Hand-build BOMs omit Mouser numbers in `US distributor` on 11 rows (`C1/C2` missing entirely); `section.md` omits `bow` build | Low | Proven | `combined_usbc` | New |
| AG-223 | Lack of bow/port/starboard silkscreen mark invites 180° reversed re-insertion into the tube after dock charging | Info | Proven | `combined_usbc`, `combined` | New |

##### AG-214 · New `YDL603450` cell (`BT1`) has unverified/300 mAh-listed PCM specs and dual-polarity cut leads on an unprotected board
- **Evidence:** Commit `9960036` changed `BT1` in [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/bom.csv) and [README.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/README.md#L92) to `YDL603450` (1200 mAh), noting its product page prints trip values for a 300 mAh `602030` cell and ships PH 2.0 leads in *either* polarity to be cut off and soldered. The circuit ([netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/kicad/netlist.md)) has no UVLO, fuse, or reverse-battery protection: missing/low UVLO lets `D7–D12` drain the cell to `~1.55 V` if left capped; a genuine 300 mAh PCM (`~0.5–0.6 A` OCP) can nuisance-trip on `U1`'s `500 mA ± 10%` charge current (`R4 = 2.0 kΩ`); and reversed leads apply `−4.2 V` to `U1.3 (VBAT)` (abs max `−0.3 V`), shorting the cell through `U1`'s substrate diode.
- **Recommendation:** Obtain YDL's actual PCM datasheet (`V_UVP ≥ 2.5 V`, `I_OCP ≥ 1.2 A`) and bench-test UVLO cutoff and 500 mA charging on 2 sample cells before batch ordering; require a multimeter polarity check in assembly instructions after cutting the PH 2.0 plug.

##### AG-215 · Beam solid-angle omission makes JLCPCB green 40–65% *brighter* than red in-tube and halves assumed Cree-oval flux
- **Evidence:** [led_match_fable.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined/fab/led_match_fable.md#L47) and [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/bom.csv#L13) matched LEDs by bare on-axis `6 × I0`, ignoring solid angle `Ω = Φ / I0`. Integrating `I0 cos^m θ` gives `Ω_round = 2.80 sr` for `110°` round straw-hats (`TOGIALED C331033`) vs `Ω_oval = 1.36 sr` (`0.49×`) for `100° × 45°` Cree ovals (`C5SMF-RJE`/`-GJE`). Because the diffusing tube wall ([enclosure_optics_2026-12-09.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/enclosure_optics_2026-12-09.md#L424) §R3: `0.21 cd/lm` abeam, `T = 0.60, ρ_b = 0.65`) scrambles vertical collimation, JLCPCB bow green at 3.7 V (`3.6 cd × 2.80 sr = 10.1 lm` → `1.56 cd` abeam) is **40–65% brighter** than Cree red (`5.3 cd × 1.36 sr = 7.2 lm` cold / `6.1 lm` warm → `0.95 cd` abeam), while US Cree-oval bow (`7.1 lm`) gives `~0.93–1.09 cd` abeam (`~0.76 cd` at 3.4 V) and `~0.48–0.56 cd` dead ahead (`< 0.9 cd` COLREG 1 nm).
- **Recommendation:** Increase `R1` to `68–82 Ω` in [jlcpcb/bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/jlcpcb/bom.csv#L5) if green/red parity in the tube is desired, and measure in-tube abeam and dead-ahead candela on prototype #1 before lowering US `bow` resistors `R1`/`R2`.

##### AG-216 · `stern` build has no JLCPCB part numbers/BOM (breaking the 2-order cost model) and reaches ~3.1 cd vs 4.3 cd in-tube
- **Evidence:** [design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/design.json#L42) and [README.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/README.md#L140) price a boat (`$65.47` at 10 boats) as two JLCPCB PCBA orders (`bow` + `stern`), but [stern/bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/stern/bom.csv) leaves `JLCPCB Part #` blank for `D1–D12` (`Cree C535A-WJN`, not carried by JLCPCB), `R1`, and `R2` (`8.25 Ω`), with no JLCPCB stern BOM. Furthermore, [stern_white.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined/fab/stern_white.md#L40) reported bare-LED intensity (`6.4 cd` astern, `2.4 cd` at `62.5°`) without §R3's diffusing-tube loss: at 3.7 V (`12.9 mA/LED`, `I0 = 1.23 cd`), §R3 (`2.54 × I0` at `T = 0.60`) gives only `~3.12 cd` astern and `~2.0 cd` at `62.5°` (below COLREG 2 nm `4.3 cd`).
- **Recommendation:** Either add a `fab/stern/jlcpcb/bom.csv` (`TOGIALED C331025` + `10 Ω` `C18724275`/`C513700`) or add US parts + hand-assembly cost for `D1–D12, R1, R2` to the cost model, and document that the stern build does not reach 2 nm (`4.3 cd`) inside the translucent tube.

##### AG-217 · Dropped `SW2` Pad 2 exposes unmasked live `/VBAT` `0.50 mm` inside the `F.Cu` `/GND` pour on an uncoated board
- **Evidence:** In [RowKraft.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/kicad/RowKraft.kicad_pcb#L9414), `SW2` (`(121.5, 78.0, 180)`, dropped from every build per [board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/board.json#L82)) wires Pad 2 `(121.50, 78.00)` (`2.60 mm` unmasked HASL ring, `1.85 mm` drill) permanently to unfused `/VBAT`, completely surrounded by the `F.Cu` `/GND` pour (`x = 111..143.6, y = 73.3..79.6`, lines 12598, 12650–12686) across a `0.50 mm` gap (`2.10 mm` from `/VSW` Pad 3). With conformal coating dropped (`85806ff`, `UR-21`), brackish condensation across `0.50 mm` causes continuous off-state leakage and electrolytic corrosion.
- **Recommendation:** During the `board_apply.py` edit for `RR-13`, remove `SW2` (or disconnect Pads 2–3 from `/VBAT` and `/VSW`, or expand the `F.Cu` `/GND` zone clearance around `SW2` Pad 2 to `≥ 1.5 mm`).

##### AG-218 · JLCPCB bow build `R1` (`C119150`, `0.125 W`) is overloaded 3.0× (`0.37 W`) if one green LED shorts
- **Evidence:** [fab/bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/bom.csv#L13) specifies a `0.40 W` `0204` resistor for `R1` (`Vishay MBA02040C4709FCT00`), which survives a shorted green LED on a full 4.18 V cell (`I = 4.18 / 47.2 = 88.6 mA` — below PCM trip — `P = 0.369 W < 0.40 W`), whereas [jlcpcb/bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/jlcpcb/bom.csv#L5) substitutes `CCO MF1/8W-47R` (`C119150`, rated **`0.125 W`**), overloading `R1` by **`2.95×`** continuously under the same single-LED or salt-bridge fault.
- **Recommendation:** Replace `C119150` in both boards' `fab/jlcpcb/bom.csv` with a `≥ 0.25–0.4 W` axial part in the `0204` footprint (e.g., `UNI-ROYAL MF0S4` `0.25 W` series already used on `R3`/`R4`, or `68–82 Ω 0.25 W` per `AG-215`).

##### AG-219 · Spare USB-C `J3` sits 2.2 mm closer to the edge than `J2`, causing standard USB-C plug boots to bind on the tube rim
- **Evidence:** In [RowKraft.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/kicad/RowKraft.kicad_pcb#L481), `J2` is at `x = 146.50` (`+19.00 mm` from centerline `127.50`), but spare `J3` is at `x = 106.30` (`−21.20 mm`, `6.30 mm` from `x = 100.0`). Because the `109.0 mm` board sits `~2.5–3.5 mm` below the open rim of the `113.5 mm` tube (`ID = 56.3 ± 0.25 mm`, `R_min = 28.03 mm`, [tube_measurements_2026-12-12.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/tube_measurements_2026-12-12.md#L12)), a max-spec `12.35 × 6.50 mm` USB-C plug overmold (`z_top = 0.80 + 1.58 + 3.25 = 5.63 mm`) reaches `r = sqrt(25.18^2 + 5.63^2) = 25.80 mm` on `J2` (clears), but **`r = sqrt(27.38^2 + 5.63^2) = 27.95 mm` centered and `28.5–28.6 mm` shifted** on `J3` (interferes with the tube wall).
- **Recommendation:** Note in [README.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/README.md#L81) and [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/bom.csv#L12) that charging via spare `J3` with thick USB-C plug overmolds requires sliding the board `~3 mm` up out of the tube.

##### AG-220 · `sealed` bow build specifies 5 A silver `D2VW-5L3-1HS` (`160 mA` min) instead of drop-in gold `D2VW-01L3-1HS` (`100 mA` max, `1 mA` min)
- **Evidence:** [sealed/bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/sealed/bom.csv#L21) is a bow-only build (`87 mA` peak at 4.18 V, falling to `< 40 mA`, with zero capacitive inrush because `C2` sits on `VBAT` upstream of `SW1`), yet specifies Omron's 5 A silver-alloy `D2VW-5L3-1HS` (`160 mA @ 5 V DC` min wetting load). Omron's `D2VW` series includes **`D2VW-01L3-1HS`**—identical IP67 case, M3 holes, and stainless `-L3` simulated-roller lever, with gold-crossbar contacts rated `100 mA @ 30 V DC` max and **`1 mA @ 5 V DC` minimum load**.
- **Recommendation:** Specify `Omron D2VW-01L3-1HS` for the `sealed` bow build (keeping `D2VW-5L3-1HS` only if combined with the `232 mA` stern LED set), and check distributor stock/pricing.

##### AG-221 · 2026-12-16 change to 1200 mAh `YDL603450` left `design.json` `key_figures`, `combined/board.json`, and `runtime_model.py` at 1000 mAh
- **Evidence:** Commits `9960036` and `f7dfa8c` switched `BT1` to the 1200 mAh `YDL603450` across all BOMs, schematics, and `design.json` `battery` (line 44), but [design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/design.json#L10) `key_figures.cell.reference` still reads `"1000 mAh"`, [combined/board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined/board.json#L4) still reads `"1000 mAh pouch cell"`, and [runtime_model.py](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/sim/runtime_model.py#L117) hardcodes `run(1000, ...)` (at 1200 mAh, modelled runtimes scale `1.2×` to `~18.7 h` bow and `~8.8 h` stern, lifting `stern` over the 8 h requirement).
- **Recommendation:** Add `--capacity-mah` (or report both 1000 mAh original and 1200 mAh `YDL603450`) in `runtime_model.py` and reconcile `design.json` `key_figures.cell` with `design.json` `battery`.

##### AG-222 · Hand-build BOMs omit Mouser numbers in `US distributor` on 11 rows (`C1/C2` missing entirely); `section.md` omits `bow` build
- **Evidence:** [jlcpcb/quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/jlcpcb/quote.md#L47) states that Mouser numbers for `D13, D14–D16, J2, J3, R5–R10` are in the four `combined_usbc/fab/**/bom.csv` files, but `US distributor` is blank on 11 rows (`C1/C2, D13, D14–D16, R3, R4, R5–R10`), hiding alternates in `Alternate` and omitting `C1/C2`'s quoted Rubycon Mouser number `232-25TWL10MEFC5X11` altogether. Separately, [report/section.md](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/report/section.md#L13) lists `combined_usbc`'s builds without naming its primary USB-C `bow` build.
- **Recommendation:** Populate `US distributor` directly for all stocked Mouser parts (including `Mouser 232-25TWL10MEFC5X11` on `C1 C2`) across the four `combined_usbc` BOMs, and add the USB-C `bow` build to `section.md` line 13.

##### AG-223 · Lack of bow/port/starboard silkscreen mark invites 180° reversed re-insertion into the tube after dock charging
- **Evidence:** Fleet dock charging removes the bare PCB from the tube ([rowkraft_nav_board_2026-12-09.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/rowkraft_nav_board_2026-12-09.md#L27) S12). All 12 LEDs have water-clear lenses when off, and both `"Green"` and `"Red"` labels sit on `F.SilkS` ([RowKraft.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/kicad/RowKraft.kicad_pcb#L10633)); sliding the board back in with the `J2` (`x = 155`) edge forward instead of the `J3` (`x = 100`) edge forward swaps Red (`F.Cu`) to starboard and Green (`B.Cu`) to port.
- **Recommendation:** Add `"<-- BOW (RED = PORT)"` on `F.SilkS` and `"BOW --> (GREEN = STBD)"` on `B.SilkS` when next editing the board for `RR-13`.

---

#### 3. Earlier conclusions you disagree with

- **`AG-151` / `AG-111` ("JLCPCB bow build: green dimmer than red — Right, known"):** Reversed inside the diffusing RowKraft tube—comparing bare on-axis `3.6 cd` (`110°` round, `Ω = 2.80 sr` → `10.1 lm`) against `5.3 cd` (`100°×45°` oval, `Ω = 1.36 sr` → `7.2 lm` cold / `6.1 lm` warm) omits solid angle, so JLCPCB green delivers ~40–65% *more* lumens to the diffusing wall than red (`AG-215`).
- **`AG-148` / `AG-104` response ("Action: None" on bow switch current below 160 mA minimum):** For `combined_usbc`'s `sealed` bow build (`87 mA` peak, zero capacitive inrush), Omron's drop-in gold-crossbar `D2VW-01L3-1HS` (`100 mA` max, `1 mA` min load) eliminates the silver-tarnish risk with no PCB change (`AG-220`).

---

#### 4. What to measure on the first boards

1. **`YDL603450` (`BT1`) PCM & fit:** Verify lead polarity, actual UVLO trip voltage (`≥ 2.5 V`), overcurrent trip (`≥ 1.2 A`), 500 mA charge acceptance without tripping, and `52 × 34 × 6 mm` mechanical fit between `D2/D3` and `D5/D6` (`35.0 mm` flange span) and `0.65 mm` from the bottom edge.
2. **Switch hardware & leads (`SW1`, `D14`, `D13`):** Confirm right M3 nut + nut-driver clearance to `D14` after fixing `RR-13`, and verify flush-trimmed `D13` leads + polyimide tape under `SW1`'s base prevent mask wear.
3. **In-tube photometry & sector spill:** Measure red, green, and white candela through a real RowKraft tube abeam (`90°`), at `45°`, and dead ahead (`0°`) at `4.18 V` and `3.4 V` to resolve the 6–10× model-vs-photo gap ([tube_measurements_2026-12-12.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/tube_measurements_2026-12-12.md#L118)) and trim `R1`/`R2`.
4. **Charging headroom, temperature & time (`U1`, `D14`):** Time a full `3.0 V → 4.20 V` charge from a 4.75 V USB-C source/cable (`V_DD ≈ 4.39 V` after `D14`) to verify clean `38 mA` termination and `U1` thermal-regulation temperature beside `85 °C` electrolytic `C1`.
5. **Parallel LED current sharing:** Measure per-LED current distribution across the 6 parallel LEDs on `stern` (`19–24 mA/LED` vs `25 mA` max) and `bow` green (`2.4–4.4 mA/LED`).
6. **In-tube USB-C cable mating & switch wetting:** Test thick USB-C plug boots in `J2` (and spare `J3` if fitted) with the board seated inside the `56.3 mm` tube rim, and monitor `SW1` contact resistance after humid exposure.

---

#### 5. Found sound, and could not check

- **Charger & USB-C circuit:** `U1` (`MCP73831T-2ACI/OT`) pinout, `2.0 kΩ` `PROG` (`500 mA`), tri-state `STAT` sink, 50 mA preconditioning (`< 2.8 V` / PCM wake-up), `5.1 kΩ` `Rd` per CC pin (`R5–R8`), per-socket `SS54` isolation (`D14–D16`), and `5.1 kΩ` `vSafe0V` bleeders (`R9–R10`) are electrically sound.
- **Capacitor damping & ratings:** `10 µF 25 V` aluminum electrolytics `C1`/`C2` (`ESR ≈ 2–5 Ω > 2√(L/C) ≈ 0.45 Ω`) satisfy `MCP73831` stability while critically damping USB hot-plug ringing without a ceramic MLCC voltage spike.
- **PCB layout, CPL & tube fit:** All polarized footprints and [cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/RowKraft/combined_usbc/fab/jlcpcb/cpl.csv) rotations (`C1, C2, D1–D14, J2, U1`), Cree oval horizontal lead orientation, `RR-9` `B.Cu` switch keep-out, IPC-2152 trace widths (`0.5–1.0 mm` power), cap overlap (`15.9 mm` vs top LEDs at `26.4 mm`), and `J2`/LED/cell radial clearances inside `R = 28.15 mm` check out.
- **Inherent RowKraft limitations (known):** Translucent tube lacks COLREG 1–3° forward / 112.5–117.5° aft cut-offs, and `515–530 nm` green LEDs lie yellow-ward of the Annex I green chromaticity box (`AG-107`).
- **Could not check (per brief/sandbox limits):** Did not open PNG/SVG/PDF renders (could not visually inspect schematic text overlap or 3D nut clearances), unpack binary `gerbers.zip` layers, query live distributor stock/datasheets online, or physically measure `YDL603450`, the tube's inner bottom thickness, or wall transmission `T`.

### Prompt

```
common/review_brief.py RowKraft --focus "final design review of the combined_usbc board"
```
