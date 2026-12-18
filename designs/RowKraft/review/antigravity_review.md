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
| 2026-12-14 | [RowKraft second independent review](#2026-12-14-rowkraft-second-independent-review) | AG-142 to AG-154 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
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
