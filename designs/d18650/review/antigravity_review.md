# Antigravity reviews of d18650

Reviews of the d18650 design and its variants by Antigravity, newest first. Each review is the reviewer's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next across all designs; the next free number is in [`common/antigravity_review.md`](../../../common/antigravity_review.md). Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](../../../common/SharedReviewSummary.md). Reviews from before that date use the old name.
>
> **Note (2026-12-14, added by Claude):** until 2026-12-14 every review was in `common/antigravity_review.md` and its response in `common/antigravity_review_response.md`. Reviews from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-18 | [d18650 final design review](#2026-12-18-d18650-final-review) | AG-206 to AG-213 | Gemini 4 Carbon (medium), through `agy` | `d1ff93b` |
| 2026-12-14 | [d18650 second independent review](#2026-12-14-d18650-second-independent-review) | AG-130 to AG-141 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [d18650 independent review](archive/antigravity_review_2026-12-14-d18650-independent-review.md#2026-12-14-d18650-independent-review) | AG-74 to AG-86 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-10 | [d18650 final review before the prototype order](archive/antigravity_review_2026-12-10-d18650-final-review-before-the-prototype-order.md#2026-12-10-d18650-final-review-before-the-prototype-order) | AG-31 to AG-44 | Neon, in the Antigravity app (named by the user; not disclosed to the agent) | `99999e4` plus uncommitted changes |
| 2026-12-10 | [Both designs](archive/antigravity_review_2026-12-10-both-designs.md#2026-12-10-both-designs) | AG-1 to AG-30; here: AG-1 to AG-13, AG-26 to AG-30 | Gemini 4 Hydrogen (XHigh), in the Antigravity app | `4bc199d` plus uncommitted changes |

---

<a id="2026-12-18-d18650-final-review"></a>

## 2026-12-18: d18650 final design review (AG-206 to AG-213)

**Reviewer model:** Gemini 4 Carbon (medium), through `agy`  
**Repository commit:** `d1ff93b` on `main`  
**Design reviewed:** `designs/d18650` (board combined)  
**Method:** read-only, through `agy_run.py` with a brief from `common/review_brief.py` (focus: final design review before ordering)

**Model:** Gemini 4 Carbon (Medium) | **Commit:** `d1ff93b`
**Method:** Read-only audit of [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/netlist.md), [boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb) footprints/graphics, custom symbols/footprints/3D models, [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/bom.csv)/[cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/cpl.csv)/[quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/quote.md), variant `board.json` files, [section.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/report/section.md), [tube_measurements_2026-12-12.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/tube_measurements_2026-12-12.md), ERC/DRC reports, and `sim/` models/results before consulting [antigravity_findings_index.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/review/antigravity_findings_index.md).

### 1. Verdict

**Conditionally ready to order as a 5-board prototype run (`combined` board) without spinning the PCB first**, provided four pre-order and hand-assembly steps are applied:
1. **Before placing the JLCPCB order (`BO-2`):** Check `D31` (`C440439`, red) and `D32` (`C440443`, green) cathode marks individually in JLCPCB's 3D DFM viewer (`AG-212`), alongside the known `2835` red LED polarity note (`DF-7`) and reflow-side check (`DF-11`).
2. **During `J5` / `SW3` hand assembly (`DF-12`):** Fit two `1.0–1.5 mm` M3 insulating spacer washers between `SW3` and `F.Cu` so `SW3` clears `J5`'s six cut through-hole solder joints (`AG-206`), and install `SW3`'s `B.Cu` M3 hex nuts **without** flat washers so Nut B clears `J1`'s shell (`AG-209`).
3. **During post-reflow hand soldering (`DF-6`, `DF-12`):** Mask `SW1` and solder `J2`'s four `F.Cu` shell legs strictly from the outboard `-x`/`+x` sides (`AG-211`), tack a `5.1 kΩ` 0805 bleeder from `J5.1` (`VBUS_J5`) to `J5.4` (`GND`), and conformal-coat `J5`'s cut `F.Cu` joints (`AG-208`).
4. **Before revision 2 or laying out `nav`/`stern`:** Add the `VBUS_J5` `5.1 kΩ` bleeder (`AG-208`), add `SW3` pad courtyards and pull `SW3` Pad 1 inside `x ≤ 51.80 mm` (`AG-209`), evaluate faster `Q6` gate reset for `SW3` re-close surges (`AG-207`), remove unused `D38`/`C27` and tie unused `U5` inputs on `nav`/`stern` (`AG-210`), and fix `J3` orientation text in [section.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/report/section.md#L45) (`AG-213`).

### 2. Findings

| ID | Title | Severity | Proven or Suspected | Board | New or Known |
| --- | --- | --- | --- | --- | --- |
| AG-206 | `SW3` cannot sit flat on `F.Cu` over `J5`'s six soldered THT joints; `1.60 mm` 3D model gap hid the clash | High | Proven | `combined` | New |
| AG-207 | Brief `SW3` lever re-close (`1–100 ms`) drives a `5.1–13.6 A` MLCC surge across `SW3` and `Q6` | Medium | Proven | `combined`, `nav`, `stern` | New |
| AG-208 | `VBUS_J5` lacks a `5.1 kΩ` Schottky-leakage bleeder, leaving `J5` pin 1 live at `~4.6–5.0 V` during USB-C charge | Medium | Proven | `combined`, `nav`, `stern` | New |
| AG-209 | `SW3` Pad 1 (`/VSW`) breaches the `4 mm` edge keepout (`x = 51.95 mm`) due to missing pad courtyards; Nut B bars M3 washer | Medium | Proven | `combined`, `nav`, `stern` | New |
| AG-210 | `nav` and `stern` variants keep unused `VLOGIC` hold-up parts (`D38`, `C27`) and leave four `U5` CMOS inputs untied | Low | Proven | `nav`, `stern` | New |
| AG-211 | `J2`'s `F.Cu` shell pads sit `0.56–0.87 mm` from `SW1`'s `7.7 mm`-tall body/boot during required hand soldering | Low | Proven | `combined` | New |
| AG-212 | `D31`/`D32` (`TOGIALED 3528`) share one footprint rotation rule despite unresolved red-vs-green cathode datasheet conflict | Low | Suspected | `combined`, `nav`, `stern` | New |
| AG-213 | Post-`1ea9854` report and metadata drift (`J3` pin direction in `section.md`, `'Charging'` note, PCB title/finish) | Low | Proven | `combined` | New |

#### AG-206: `SW3` cannot sit flat on `F.Cu` over `J5`'s six soldered THT joints; `1.60 mm` 3D model gap hid the clash
- **Evidence:** In [boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb#L14313-L14936), `SW3` (`Omron V-154-1C25`, board `(29.175, 9.40)`) bolts its flat `27.8 × 15.9 mm` case against `F.Cu` (`x = 14.52..43.83, y = 0.04..18.76`) via M3 holes at `(17.60, 13.36)` and `(40.75, 5.44)`, directly over all six THT pads of `B.Cu` USB-B `J5` (`VBUS_J5` `(29.15, 14.28)`, `D-` `(26.65, 14.28)`, `D+` `(26.65, 12.28)`, `GND` `(29.15, 12.28)`, and two `2.33 mm`-drill `GND` shell tabs at `(21.88, 9.57)` and `(33.92, 9.57)`).
- Even flush-cut THT pins/kinked tabs and hand-soldered fillets stand `0.4–0.9 mm` proud of `F.Cu`, so tightening `SW3`'s M3 screws clamps `SW3` onto `J5`'s solder crowns—tilting the `32.6 mm` lever (`0.5 mm` tilt shifts `OP` by `~1 mm`) and stressing `J5`'s joints; 3D renders missed this because [SW_V_SimRoller_Bottom.wrl](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/3dmodels/SW_V_SimRoller_Bottom.wrl#L5-L47) floats `SW3`'s body at `z = -1.60..-11.90 mm` (`1.60 mm` off `F.Cu`).
- At `SW3`'s outer corner `(43.83, 2.95)` (`|x - 28.30| = 15.53 mm`), the `R = 27.725 mm` minimum tube inner radius ([tube_measurements_2026-12-12.md](file:///C:/Users/Jim/repos/rowing_lights/common/enclosure/tube_measurements_2026-12-12.md#L39-L55)) permits `z ≤ 22.17 mm` above `F.Cu`, leaving `>10 mm` radial clearance for `1.0–1.5 mm` spacers (`z_top = 11.3–11.8 mm`).
- **Recommendation:** Add two `1.0–1.5 mm` M3 insulating spacer washers between `SW3` and `F.Cu` in `DF-12` / [board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/board.json#L8-L13), calibrate cap engagement with them fitted, and remove the `1.60 mm` Z-offset in [SW_V_SimRoller_Bottom.wrl](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/3dmodels/SW_V_SimRoller_Bottom.wrl#L5).

#### AG-207: Brief `SW3` lever re-close (`1–100 ms`) drives a `5.1–13.6 A` MLCC surge across `SW3` and `Q6`
- **Evidence:** In [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/netlist.md#L335-L485) and [lever.py](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/lever.py#L199-L239), when `SW3` opens under load, `U3`/`U4` discharge `VLED` (`C4 + C7 = 20 µF`) to `~2.0 V` in milliseconds while `C15` (`100 nF` G-S) and `Q6_GATE = 0 V` keep `Q6` (`AO3401A`) fully enhanced (`R_DS(on) ≈ 55 mΩ`).
- Re-closing `SW3` within `1–100 ms` (cap-thread chatter, vibration near the trip point, or manual toggling) dumps `VBAT`'s `32 µF` MLCC bank (`C2 + C22`) directly through `SW3` (`~20 mΩ`) and `Q6` into `C4 + C7`; [results_lever.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_lever.json#L204-L265) (`final.reclose`) records **`13.62 A`** (`3 ms`), **`13.56 A`** (`10 ms`), **`6.89 A`** (`30 ms`), and **`5.14 A`** (`100 ms`) peaks.
- The resulting `<50 µs`, `4.9 A` cell transient (`VBAT` dip to `3.04 V` across `195 mΩ`) will not trip `U2` (`XB5352A`, `~3.2 A` for `10 ms`), but `13.6 A` zero-inductance capacitive make pulses during `SW3` contact bounce approach `V-154-1C25`'s `15 A` resistive rating and accelerate contact pitting.
- **Recommendation:** Check `SW3` contact resistance after rapid cap/lever cycling on prototypes; for rev 2, add a fast gate-reset path when `VSW` falls so re-closing `SW3` always soft-starts `Q6` via `R41·C15` (`~0.14 A` peak instead of `13.6 A`).

#### AG-208: `VBUS_J5` lacks a `5.1 kΩ` Schottky-leakage bleeder, leaving `J5` pin 1 live at `~4.6–5.0 V` during USB-C charge
- **Evidence:** [design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/design.json#L176) added `5.1 kΩ` bleeders `R39` (`VBUS_J1`) and `R40` (`VBUS_J2`) to sink reverse leakage of `5 A` `SS54` OR-ing Schottkys `D28`/`D29`, but [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/netlist.md#L473-L474) leaves `VBUS_J5` connected only to `D37.2` (`SS54`, `C22452`) and `J5.1`.
- During `1.25 A` USB-C charging (`U1` + `D28`/`D29` heating the upper board by `+11–20 °C` in [results_thermal.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_thermal.json#L1268-L1290)), `SS54` reverse leakage (`0.2 mA` rated at `25 °C`, `~1–5 mA` warm) pulls `J5` pin 1 and its unmasked, hand-cut `F.Cu` solder joint at `(29.15, 14.28)` (`2.00 mm` from `J5.4` `GND` under `SW3`) to `~4.6–5.0 V`.
- In damp marine air inside the cap, an energized unmasked THT joint under `SW3` promotes electrochemical migration and contact corrosion.
- **Recommendation:** Tack a `5.1 kΩ` 0805 resistor (`C27834`, already qty 7 on [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/bom.csv#L35), zero added feeder fee) from `VBUS_J5` to `GND` on prototypes (and add to rev-2 schematic), and spot-coat `J5`'s `F.Cu` joints.

#### AG-209: `SW3` Pad 1 (`/VSW`) breaches the `4 mm` edge keepout (`x = 51.95 mm`) due to missing pad courtyards; Nut B bars M3 washer
- **Evidence:** [design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/design.json#L129) restricts all part courtyards except `BT1`, `J1`, and `J2` to `x = 4.80..51.80 mm` (`≥ 4.00 mm` from `x = 0.80` and `55.80 mm`).
- In [boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb#L14584-L14592), `SW3` (`(at 69.175 24.4 180)`) places Pad 1 (`3.2 mm` THT pad, `/VSW`, local `(-21.175, -5.26)`) at board `(50.35, 14.66)`: bare `/VSW` copper reaches **`x = 51.95 mm`** (`3.85 mm` from the `55.80 mm` edge; `52.20 mm` with a `0.25 mm` courtyard), unflagged because [SW_Vsize_Flat_Bottom.kicad_mod](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/bow_light_fp.pretty/SW_Vsize_Flat_Bottom.kicad_mod#L130-L185) omits courtyards around Pads 1 and 2 on both faces.
- `SW3` M3 hole B at `(40.753, 5.439)` also sits `3.76 mm` from `J1`'s front `SH` pad (`x = 44.51 mm`) and `4.15 mm` from `J1`'s shell (`x = 44.90 mm`), so a standard `7.0 mm`-OD DIN 125 M3 washer (`r = 3.50 mm` + hole play) on `B.Cu` touches `J1`.
- **Recommendation:** Specify bare `5.5 mm`-AF M3 hex nuts (no flat washer on `B.Cu`) in `DF-12`; for rev 2, add `F.CrtYd`/`B.CrtYd` around `SW3` Pads 1–2 and shift `SW3` `-0.5 mm` in `x`.

#### AG-210: `nav` and `stern` variants keep unused `VLOGIC` hold-up parts (`D38`, `C27`) and leave four `U5` CMOS inputs untied
- **Evidence:** `D38` (`SD103AWS`, `C7420360`, extended part) and `C27` (`1 µF`, `C28323`) were added on `2026-12-17` ([design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/design.json#L187)) solely to preserve `U6` (`74LVC1G74`) stern-mode state across `5–50 ms` cell-contact bounce.
- Both [board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/nav/board.json#L10-L15) (`nav`) and [board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/stern/board.json#L10-L15) (`stern`) remove `U6`, `SW1`, `R20–R23`, `C10`, `C11`, and `Q7`, yet retain `D38` and `C27`—paying an unnecessary extended-part feeder fee and holding `Q6` at `V_GS = -V_F(D38) ≈ -0.09..-0.16 V` during UVLO latch-off (`8.4 µA` hot leakage in [results_lever.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_lever.json#L285-L310)).
- Removing `R20/C10`, `R21/C11`, and `U6` also leaves four of `U5` (`74HC14D`)'s six CMOS inputs (`pins 1, 3, 5, 9`) without pull-ups/drivers unless tied to `VSW`/`GND`, which neither variant `board.json` specifies.
- **Recommendation:** Add `D38` and `C27` to `parts_vs_combined.remove` in both split-variant `board.json` files (wiring logic directly to `VSW`) and note tying all four unused `U5` inputs to `GND` (or replacing `U5` with a single SOT-23-5 Schmitt inverter).

#### AG-211: `J2`'s `F.Cu` shell pads sit `0.56–0.87 mm` from `SW1`'s `7.7 mm`-tall body/boot during required hand soldering
- **Evidence:** In [boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb#L473-L619) and [boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb#L8037-L8449), `SW1` (`KSC641JLFS` on `F.Cu`, `(9.30, 4.65)`, `6.25 × 6.20 × 7.68 mm` tall) sits directly opposite `J2` (`B.Cu`, `(9.30, 5.23)`).
- `J2`'s four plated THT `GND` shell pads protrude onto `F.Cu` at `(4.81, 2.39)`, `(13.79, 2.39)`, `(5.17, 8.33)`, and `(13.43, 8.33)`, leaving only **`0.72 mm`** (`x`) / **`0.87 mm`** (Euclidean) copper-to-body gap at the front legs and **`0.56 mm`** at the rear legs next to `SW1`'s thermoplastic housing and silicone actuator.
- Because `DF-6` requires manual post-reflow soldering of `J2`'s four `F.Cu` shell legs, an inboard iron angle risks melting `SW1`'s housing or silicone boot.
- **Recommendation:** Note in `DF-6` to shield `SW1` with Kapton tape and solder `J2`'s four `F.Cu` shell pads strictly from the outboard `-x` and `+x` directions (or switch `SW1` to the lower-profile `Alps SKRAAME010` per `DO-12`).

#### AG-212: `D31`/`D32` (`TOGIALED 3528`) share one footprint rotation rule despite unresolved red-vs-green cathode datasheet conflict
- **Evidence:** [LED_PLCC-2_3528_TOGIALED.kicad_mod](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/bow_light_fp.pretty/LED_PLCC-2_3528_TOGIALED.kicad_mod#L5) explicitly states: *"Pad 1 = K (-1.35, 0), Pad 2 = A (+1.35, 0). Datasheets disagree on which end is the cathode for red vs green; check orientation at assembly."*
- [cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/cpl.csv#L35-L36) places `D31` (`C440439`, red `"Charge"`, `270°`) and `D32` (`C440443`, green `"Full"`, `90°`) using the exact same footprint pin-1 convention (`D31.1` `GND` at `(16.15, 0.95)`, `D32.1` `GND` at `(23.50, 3.50)`).
- If TOGIALED's AlGaInP red (`C440439`) and InGaN green (`C440443`) reels orient the PLCC-2 corner notch to opposite polarities, one indicator will assemble reversed and stay dark (`IP2312U` still defaults to `4.20 V` CV when `D1/VSET` is open, masking the fault).
- **Recommendation:** Inspect both `C440439` and `C440443` 3D models/cathode marks individually in JLCPCB's placement preview before ordering (`BO-2`), and diode-check `D31`/`D32` on the first board.

#### AG-213: Post-`1ea9854` report and metadata drift (`J3` pin direction in `section.md`, `'Charging'` note, PCB title/finish)
- **Evidence:** [section.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/report/section.md#L45) states `J3` sits *"below the lever switch, pins toward the top edge"*, whereas commit `1ea9854` placed `J3` at `(34.50, 32.00)` `rot 0°` ([boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb#L4318-L4542)), extending to `y = 40.29 mm` (**pins toward the bottom edge**).
- [design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/design.json#L180) says silkscreen reads `'Charging'` and `'Full'`, while the PCB ([boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb#L39775)) prints `'Charge'` and `'Full'`.
- [boatlight.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/boatlight.kicad_pcb#L15-L82) still references removed jumper `J4` in its title block and `(copper_finish "ENIG")` in stackup metadata, whereas [quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/quote.md#L22) specifies `LeadFree HASL`.
- **Recommendation:** Correct `J3`'s description in [section.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/report/section.md#L45) to `"pins toward the bottom edge"`, change `'Charging'` to `'Charge'` in [design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/design.json#L180), and update `.kicad_pcb` metadata on the next board edit.

### 3. Earlier conclusions you disagree with

- **[design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/design.json#L188) (`J5` under `SW3`):** Claims `J5`'s trimmed and soldered pins let `SW3` *"sit flat over them"*, whereas THT cut-pin solder crowns protrude `0.4–0.9 mm` above `F.Cu` (hidden only by the `1.60 mm` air gap baked into [SW_V_SimRoller_Bottom.wrl](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/3dmodels/SW_V_SimRoller_Bottom.wrl#L5)), requiring `1.0–1.5 mm` spacer washers (`AG-206`).
- **[design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/design.json#L129) (`edge_keepout`):** States every part other than `BT1`, `J1`, and `J2` stays within `x = 4.80..51.80 mm`, whereas `SW3` Pad 1 (`/VSW`) reaches `x = 51.95 mm` copper (`52.20 mm` with courtyard) and escaped detection only because [SW_Vsize_Flat_Bottom.kicad_mod](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/kicad/bow_light_fp.pretty/SW_Vsize_Flat_Bottom.kicad_mod#L130-L185) lacks pad courtyards (`AG-209`).
- **[results_lever.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_lever.json#L204-L265) / [lever.py](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/lever.py#L770-L815) (`final` verdict):** Passes the lever power-path circuit without flagging its own `11.5–13.6 A` `1–10 ms` re-close surge across `SW3` (`15 A` resistive limit) during contact bounce (`AG-207`).

### 4. What to measure on the first boards

1. **Mechanical fit & `SW3` actuation inside the RowKraft tube/cap:** With `1.0–1.5 mm` spacers under `SW3` (`AG-206`) and a `65.0–65.3 mm` `NCR18650GA` in `BT1`, verify tube slide-in clearance (`SW3` Pad 1 at `x = 51.95 mm`, `BT1`/cell near `x = 0.80 mm`) and reliable `SW3` make/break margin across cap thread travel without bottoming past `PT + OT`.
2. **Charger CV termination, `TH1` thresholds, and hot plug-in transient (`DO-5`, `DO-18`):** Verify `U1` (`IP2312U`) terminates at `4.20 V ± 1%` (`1.49 A` CC) across `J1`, `J2`, and `J5` with `D31`/`D32` working (`AG-212`), capture `VBUS` peak (`< 6.5 V` on `U1.1`) on `5 V` hot plug-in with a `1 m` cable, and measure `VBUS_J5` open-circuit leakage voltage (`AG-208`).
3. **Low-voltage latch-off, quiescent drain, and `SW3` rapid re-close surge (`AG-207`):** Confirm `U9` (`TLV809EA29`) latches `Q6` off cleanly at `V_CELL ≈ 3.00 V` without oscillation (`I_CELL < 15 µA` latched off, `< 2 µA` with `SW3` open), and scope peak `SW3`/`Q6` current during rapid lever bounce/re-close.
4. **Stern-mode hold-up across cell-contact bounce (`D38`/`C27`):** Interrupt `BT1` for `5, 15, 30, and 50 ms` in Stern mode and verify `U6` (`74LVC1G74`) retains Stern state rather than resetting to Bow mode, while clean power-on always starts in Bow mode (`SW3` re-opened `> 0.5 s`).
5. **LED string currents, ballast balance, and in-tube thermal steady state:** Verify Red (`111 mA` / `66 mA` on `8HR`), Green (`66 mA` / `39 mA` on `8HR`), and White (`105 mA`, balanced across `R15`/`R16`) currents, and check LED pad, `U1`, `U3`/`U4`, and cell temperatures in the closed tube at `25 °C`.
6. **Optical intensity, chromaticity, and sector cut-off through the actual RowKraft tube (`DO-3`, `DO-16`, `DO-19`):** Measure dead-ahead/sector candela (`≥ 3.4 cd` red, `≥ 4.4 cd` green, `≥ 12 cd` white) and green dominant wavelength (`≤ 508–509 nm` for COLREGs `x, y` boundary) inside the translucent cylinder.

### 5. Found sound, and could not check

- **Found sound — Schematic & IC ratings:** All pinouts, sense networks, and absolute-maximum ratings verified for `U1` (`IP2312U`, `60.4 kΩ` → `1.49 A`, `TH1||R31 = 50 kΩ` at `25 °C`), `U2` (`XB5352A` backup UVP/OVP/OCD), `U3`/`U4` (`TPS61165` `0.2 V` FB, `35.4 V` OVP zeners `D35`/`D36` `< 38 V` `SW` max, `1.2 A` switch limit respected down to `2.9 V`), `U5` (`74HC14D`), `U6` (`74LVC1G74`), `U9` (`TLV809EA29` + `R46 = 1 MΩ` hysteresis), and reverse-cell indicator `D33`/`R35`.
- **Found sound — Layout, Faces & Routing:** [combined_erc.rpt](file:///C:/Users/Jim/AppData/Local/Temp/rv/d18650/evidence/combined_erc.rpt) and [combined_drc.rpt](file:///C:/Users/Jim/AppData/Local/Temp/rv/d18650/evidence/combined_drc.rpt) have `0` errors/warnings/unconnected/parity; Red LEDs sit on `B.Cu` (port), Green and `BT1` on `F.Cu` (starboard), White on both faces toward bow edge `x = 55.8 mm`, `3.7 mm` corner radii match RowKraft, and [results_paths.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_paths.json) confirms low loop resistance (`< 2 °C` trace rise).
- **Found sound — Fab & Cost alignment:** [fab_check.txt](file:///C:/Users/Jim/AppData/Local/Temp/rv/d18650/evidence/fab_check.txt) (`ok, 4 known`), gerber commit `1ea9854` (no PCB edits in `1ea9854..d1ff93b`), [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/bom.csv) ratings (`50 V` `C5`/`C8` boost caps, `25 V` `C1` VBUS cap, `4.9 A`/`1.8 A` shielded inductors), [quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/combined/fab/jlcpcb/quote.md) (`$33.54`/board assembled at 5 pcs, `$21.56` + cell/hand-fit ≈ `$29.10` at 5×3 sets, under the `$35` board target), and all `cpl.csv` IC/diode/transistor/connector/2835-LED rotations match PCB pad-1 geometry.
- **Found sound — Simulations vs Claims:** [results_brightness.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_brightness.json), [results_range_levels.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_range_levels.json), and [results_thermal.json](file:///C:/Users/Jim/repos/rowing_lights/designs/d18650/sim/results_thermal.json) support the stated `4.7 h` (`4HR`) / `8.4 h` (`8HR`) nav and `7.5 h` stern runtimes, `2.2–2.6 h` charge time, and known paper trade-offs (`DO-1`, `DO-3`, `DO-11`, `DO-16`, `DO-19`).
- **Could not check:** Rendered PCB/schematic images and PDFs (excluded by brief rules, so visual silkscreen legibility and copper-pour aesthetics were audited via `.kicad_pcb` coordinates only).
- **Could not check:** JLCPCB's internal pick-and-place zero-degree reel orientation database for `TOGIALED 3528` (`C440439`/`C440443`, `AG-212`) and `TUOZHAN 2835` (`C2827313`, `DF-7`), plus the unmeasured internal axial clearance from board top `y = 0` to the RowKraft screw-cap ceiling (`tube_measurements_2026-12-12.md` open item `A4`).

### Prompt

```
common/review_brief.py d18650 --focus "final design review before ordering"
```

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
