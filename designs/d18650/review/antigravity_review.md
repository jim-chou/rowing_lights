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
| 2026-12-14 | [d18650 second independent review](archive/antigravity_review_2026-12-14-d18650-second-independent-review.md#2026-12-14-d18650-second-independent-review) | AG-130 to AG-141 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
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
