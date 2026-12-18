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
| 2026-12-18 | [bowstern_smt final design review](#2026-12-18-bowstern-final-review) | AG-196 to AG-205 | Gemini 4 Carbon (medium), through `agy` | `63db76d` |
| 2026-12-15 | [bowstern_smt production review](archive/antigravity_review_2026-12-15-bowstern-production-review.md#2026-12-15-bowstern-production-review) | AG-183 to AG-195 | Gemini 4 Carbon (medium), in the Antigravity app | `63a10ba` |
| 2026-12-14 | [bowstern_smt white LEDs](archive/antigravity_review_2026-12-14-bowstern-white-leds.md#2026-12-14-bowstern-white-leds) | AG-176 to AG-182 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `6e783c5` |
| 2026-12-14 | [bowstern_smt red/green LED balance](archive/antigravity_review_2026-12-14-bowstern-red-green-balance.md#2026-12-14-bowstern-red-green-balance) | AG-169 to AG-175 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `253f42f` |
| 2026-12-14 | [updatedSimple second independent review](archive/antigravity_review_2026-12-14-updatedsimple-second-independent-review.md#2026-12-14-updatedsimple-second-independent-review) | AG-155 to AG-168 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [updatedSimple independent review](archive/antigravity_review_2026-12-14-updatedsimple-independent-review.md#2026-12-14-updatedsimple-independent-review) | AG-116 to AG-129 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-13 | [updatedSimple battery and LED placement](archive/antigravity_review_2026-12-13-updatedsimple-battery-and-led-placement.md#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `a9b8e08` |

---

<a id="2026-12-18-bowstern-final-review"></a>

## 2026-12-18: bowstern_smt final design review (AG-196 to AG-205)

**Reviewer model:** Gemini 4 Carbon (medium), through `agy`  
**Repository commit:** `63db76d` on `main`  
**Design reviewed:** `designs/updatedSimple` (board bowstern_smt)  
**Method:** read-only, through `agy_run.py` with a brief from `common/review_brief.py` (focus: final design review)

Method: Read-only audit of [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/netlist.md), [updatedSimple.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/updatedSimple.kicad_pcb) footprints/zones/tracks, custom `.kicad_mod` and SPICE files, [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/bom.csv), JLCPCB [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/jlcpcb/bom.csv)/[cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/jlcpcb/cpl.csv)/[quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/quote.md), ERC/DRC/`fab_check` outputs, and [runtime_model.py](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/sim/runtime_model.py), followed by cross-check against open UR/UX rows and [antigravity_findings_index.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/review/antigravity_findings_index.md).

### 1. Verdict

**Ready to order as prototypes**, with no PCB re-spin required before ordering the `46f01f6` Gerbers/PCBA at JLCPCB (or a US hand/prototype build), **provided three steps are followed at order and hand-assembly time**:
1. **At JLCPCB checkout:** Select **"Confirm Parts Placement"** so JLCPCB's DFM screenshot confirms the polarity of the 12 white LEDs `D28..D50` (`C17215415`, whose body is missing in the web 2D viewer).
2. **Before bolting `SW1` (`AG-196`):** Test-fit `J1` (`TE 292304-1`) in its `0.85 mm` signal holes, pre-trim `J1`'s 6 pins/boardlocks before soldering low-profile fillets on `B.Cu`, and install **`1.0–1.5 mm` insulating M3 washers/shim** under `SW1`'s two mounting bosses so `SW1` does not rock on `J1`'s solder joints.
3. **When wiring `SW1` and `BT1` (`AG-198`, `AG-199`):** Wire `SW1` `COM` to Pad 1 (`VSW`) and `NO` to Pad 2 (`VBAT`) while clipping/insulating the unused `NC` lug (keeping `NC` at `0 V` when off), and mark cell polarity boldly inside `BT1`.

### 2. Findings

| ID | Title | Severity | Proven or Suspected | Board | New or Known |
| --- | --- | --- | --- | --- | --- |
| AG-196 | Hand-fitted `J1` solder joints under bolted flat-mount `SW1` tilt switch and bow PCB | High | Proven | `bowstern_smt` | New |
| AG-197 | `D55` (`SMAJ5.0A`) `9.2 V` clamp exceeds `TP4056` `8.0 V` maximum, and `VBUS` is unfused | Medium | Proven | `bowstern_smt`, `bow_smt`, `bow` | New |
| AG-198 | Settling `UX-7`: `D26` survives `15–25 A` reverse-cell faults, but overheats at `4.0–5.5 A` | Medium | Proven | `bowstern_smt`, `bow_smt`, `bow` | Known (UX-7, UR-9) |
| AG-199 | Wiring `SW1` `COM` to `VBAT` leaves bare `NC` blade live at `+4.2 V` near top edge when off | Medium | Proven | `bowstern_smt`, `bow_smt`, `bow` | New |
| AG-200 | 42 of 49 PCBA parts lack schematic `LCSC`/`MPN` fields, leaving `fab_check.py` blind on 86% | Low | Proven | `bowstern_smt`, `bow_smt`, `bow` | Known (UR-14) |
| AG-201 | Unbled `VBUS_J1` floats exposed USB-B pin 1 to `~4.5 V` via `D52` leakage during `J2` charge | Low | Proven | `bowstern_smt` | New |
| AG-202 | `D26` Schottky leakage drains `~660 mAh` over warm storage (`20–100x` `design.json`'s `2 µA`) | Low | Proven | `bowstern_smt`, `bow_smt`, `bow` | New |
| AG-203 | `J1` vanishes from 3D renders because `.kicad_pcb` enables gitignored STEP and hides `.wrl` | Low | Proven | `bowstern_smt` | New |
| AG-204 | New stale text in `README.md`, `build_section.py`, and `board.json` after `UX-17..UX-24` | Low | Proven | `bowstern_smt` | New |
| AG-205 | Stern `/VWHT` `464–514 mA` load uses a single `0.6/0.3 mm` via; two unused `1.0 mm` PTHs in `SW1` | Info | Proven | `bowstern_smt` | New |

**AG-196 — Hand-fitted `J1` solder joints under bolted flat-mount `SW1` tilt switch and bow PCB**
- Evidence: In [updatedSimple.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/updatedSimple.kicad_pcb#L1900-L1961) and lines 7064–7166, `SW1` (`SW_Vsize_Flat_Bottom` at `(126.625, 59.4)` on `B.Cu`, M3 holes at `(115.05, 55.44)` and `(138.20, 63.36)`) bolts flat over `x = 111.97..141.28, y = 50.04..68.76 mm`. All 6 through-hole pads of `J1` (`TE 292304-1` at `(126.65, 64.28, 90°)` on `F.Cu`) exit `B.Cu` directly between those bolts (`x = 121.88..133.92, y = 59.57..64.28 mm`), protruding `1.63 mm` (signal tails, `0.65 x 0.30 mm` = `0.716 mm` diagonal in `0.85 mm` holes vs TE's `0.92 ± 0.08 mm` spec) and `2.30 mm` (`2.3 mm` kinked boardlocks). Even pre-trimmed ([README.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/README.md#L79)), `0.5–1.0 mm` solder fillets create a fulcrum under `SW1` that tilts the switch lever (`y = 45.55`), bows the PCB, and presses `V-154-1C25`'s unsealed case seam against `VBUS_J1`.
- Recommendation: Test-fit `292304-1` in the `0.85 mm` drills, trim leads before soldering flat fillets, and add `1.0–1.5 mm` insulating M3 washers/shim under `SW1` (`22.7 mm` bore height is available at `x = 111.97` vs `10.3 mm` switch thickness).

**AG-197 — `D55` (`SMAJ5.0A`) `9.2 V` clamp exceeds `TP4056` `8.0 V` maximum, and `VBUS` is unfused**
- Evidence: In [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/netlist.md#L166-L229), `D55` (`SMAJ5.0A`, `C19077523`) has `V_BR = 6.40..7.00 V` at `10 mA` and max clamping `V_C = 9.2 V` at `43.5 A`, whereas JLCPCB's `U1` (`TOPPOWER TP4056`, `C16581`) has an Absolute Maximum `V_CC` of `8.0 V` and no internal OVP shutdown (unlike US [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/bom.csv#L20) `3PEAK TPB4056B2X-ES1R`, rated to `9.8 V` operating). Surges `>15 A` exceed `8.0 V` on `VBUS`, and because `F1` is on `VBAT` rather than `VBUS`, a faulty/non-compliant `>7 V` adapter on passive USB-B `J1` (or `J2`) drives continuous current through `D52`/`D53` and `D55` without overcurrent interruption.
- Recommendation: Charge prototypes only from verified `5 V` USB adapters; in rev B replace `C16581` with an OVP-rated `4056` IC or add a `1.5 A` SMD PTC fuse upstream of `VBUS`.

**AG-198 — Settling `UX-7`: `D26` survives `15–25 A` reverse-cell faults, but overheats at `4.0–5.5 A`**
- Evidence: Settling [README.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/README.md#L272): on a full reversed cell (`4.2 V`, cold `R_loop ≈ 0.14–0.24 Ω` across cell+BMS+`BT1`+`F1`), initial fault current is `14.5–25 A`; either the cell's `10–15 A` BMS opens in `<10 ms` or `F1` (`1812L200/16GR` / `0ZCG0200AF2B`) trips in `0.15–0.45 s` (`P_D26 ≈ 10.5 W`, `Z_thJA(0.45 s) ≈ 10 °C/W` -> `ΔT_J ≈ 105 °C`, `D26` survives). However, a depleted/cold cell or resistive contact yielding `4.0–5.5 A` (below BMS trip, `1–1.5x` `F1`'s `3.5–4.0 A` trip) takes `F1` `15–60 s` to open while `D26` (`SS54`/`CDBA540-HF`) dissipates `2.1–2.9 W` on minimal copper (`1.0 mm` `/VBAT` trace and four `0.6 mm` thermal spokes in [updatedSimple.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/updatedSimple.kicad_pcb#L2625-L2890); `R_thJA ≈ 75–90 °C/W`, `Z_thJA(30 s) ≈ 55 °C/W` -> `T_J ≈ 155–185 °C > 125/150 °C` `T_J,max`).
- Recommendation: Label `BT1` polarity prominently on prototypes; in rev B use solid copper pours on `D26` (`R_thJA < 45 °C/W`) and step `F1` down to `1.25–1.5 A` hold on `bowstern_smt` (`1.0 A` max normal current).

**AG-199 — Wiring `SW1` `COM` to `VBAT` leaves bare `NC` blade live at `+4.2 V` near top edge when off**
- Evidence: [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/bom.csv#L19) and [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/netlist.md#L226) wire `SW1` (`D2VW-5L3-1HS` / `V-154-1C25`, SPDT) with `COM` to Pad 2 (`VBAT`, fused at `3.5–4.0 A` trip) and `NO` to Pad 1 (`VSW`), instructing *"leave NC open"*. Whenever `SW1` is OFF (storage, transport, and cap-off charging), `COM` connects internally to the uninsulated `NC` blade protruding at `x ≈ 102..111, y ≈ 53..56 mm` (`3–6 mm` inside the `y = 50 mm` top edge, `~4–5 mm` above `J3`'s grounded `B.Cu` shield pads at `(101.98/110.62, 53.35..56.35)`).
- Recommendation: Swap `SW1`'s hand-wired leads so `COM` goes to Pad 1 (`VSW`) and `NO` goes to Pad 2 (`VBAT`) — keeping `NC` at `0 V` when OFF and isolated when ON — and clip/heat-shrink the unused `NC` lug.

**AG-200 — 42 of 49 PCBA parts lack schematic `LCSC`/`MPN` fields, leaving `fab_check.py` blind on 86%**
- Evidence: `fab_check.txt` reports `bowstern_smt: ok (7 known, 42 not compared)` (`bow_smt`: `8/41`, `bow`: `8/37`), and [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/netlist.md#L11-L229) shows `C1, C2, D7..D19, D26, D27, D28..D50(even), F1, J4, R1..R4, R7..R12, U1` lack `LCSC` and `MPN` fields in `.kicad_sch` (`UR-14` counted only 3 fields). Manual verification here confirms all 42 parts in JLCPCB [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/jlcpcb/bom.csv) and US [bom.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/bom.csv) currently match `.kicad_sch`; `bow_smt/fab/bom.csv` remains absent.
- Recommendation: Backfill `LCSC` and `MPN` fields on all 42 symbols in `.kicad_sch` so `fab_check.py` enforces schematic-to-BOM parity automatically.

**AG-201 — Unbled `VBUS_J1` floats exposed USB-B pin 1 to `~4.5 V` via `D52` leakage during `J2` charge**
- Evidence: [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/netlist.md#L249-L251) places `5.1 kΩ` bleeder `R15` on `VBUS_J2` (and `R16` on `VBUS_J3`), but `VBUS_J1` connects only `J1.1` and `D52.2` (`SS54`/`CDBA540-HF` 5 A Schottky). During `1 A` USB-C charging on `J2`, board heat from `U1` (`1.2–2.0 W`) raises `D52` reverse leakage to `~50 µA–1 mA`, pulling the unloaded open-mouth USB-B `VBUS` pin `J1.1` (`y = 49.29 mm`) to `~4.5–4.9 V` `2.0–2.5 mm` from grounded/data pins if wet.
- Recommendation: Dry `J1` (or insert a silicone USB-B dust cap) before USB-C charging; add a `5.1–10 kΩ` bleeder on `VBUS_J1` in rev B.

**AG-202 — `D26` Schottky leakage drains `~660 mAh` over warm storage (`20–100x` `design.json`'s `2 µA`)**
- Evidence: [design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/design.json#L71) states `"standby_uA": 2` (`"TP4056 BAT standby <= 2 uA"`), omitting `D26` (`SS54`/`CDBA540-HF` 5 A 40 V Schottky) permanently connected across `VBAT` ahead of `SW1`. At `4.2 V`, a 5 A low-barrier `SS54` leaks `~10–30 µA` at `25 °C` and `~80–250 µA` at `45–50 °C` (summer boathouse), draining `~660 mAh` (`~20%` of `3,350 mAh`) over 6 months at `150 µA`.
- Recommendation: Update `design.json` `"standby_uA"`, recharge or pull cells after warm seasonal storage, and consider a low-leakage trench Schottky (`PMEG4050EP`, `~3 µA` at `25 °C`) for `D26` in rev B.

**AG-203 — `J1` vanishes from 3D renders because `.kicad_pcb` enables gitignored STEP and hides `.wrl`**
- Evidence: [updatedSimple.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/updatedSimple.kicad_pcb#L1962-L1984) leaves `${KIPRJMOD}/3dmodels/lcsc/USB-B-TH_897-43-004-90-000000.step` active (in gitignored `3dmodels/lcsc/`) while marking `${KIPRJMOD}/3dmodels/USB_B_MillMax_897-43-004.wrl` `(hide yes)`. This causes the empty-holes render noted in [section.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/report/section.md#L35) and contradicts [SOURCES.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/3dmodels/SOURCES.md#L11) (which also still models Mill-Max rather than `TE 292304-1`).
- Recommendation: Remove the gitignored `lcsc/*.step` entry on `J1`, unhide a committed generated model matching `TE 292304-1`, and update `3dmodels/SOURCES.md`.

**AG-204 — New stale text in `README.md`, `build_section.py`, and `board.json` after `UX-17..UX-24`**
- Evidence: Beyond `UR-15`: [README.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/README.md#L148) still reports `J4` at `(129, 104)` and `$158.17` (now `(127.00, -94.50)` in [cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/jlcpcb/cpl.csv#L33) and `$154.88` in [quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/quote.md#L17)); line 156 cites deleted `LED_red_2835_TUOZHAN_generated.lib` instead of `LED_red_2835_OSRAM_generated.lib` (and omits `LED_green_2835_OSRAM_generated.lib`); line 275 still says *"No TVS diode on VBUS"*; [build_section.py](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/report/build_section.py#L164) hardcodes quote date `2026-12-14` vs `2026-12-16`; and [board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/board.json#L5) still says `D52` was *"not seen in JLCPCB's preview"* after `UX-24` previewed all 49 SMD rows.
- Recommendation: Update those five files and regenerate the report section.

**AG-205 — Stern `/VWHT` `464–514 mA` load uses a single `0.6/0.3 mm` via; two unused `1.0 mm` PTHs in `SW1`**
- Evidence: In [updatedSimple.kicad_pcb](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/updatedSimple.kicad_pcb#L20056-L20086), `J4.1` (`/VWHT`, `(129.54, 94.5)`, carrying `464–514 mA` for all four stern white banks) exits on a `0.6 mm` trace into a single `0.6/0.3 mm` via at `(129.54, 100.0)` (`<1 mV` drop, `~1.2 A` rating, vs `0.8/0.4 mm` on `/VSW`); lines 7137–7152 also retain two unused RowKraft `1.0 mm` PTH wire-tie holes at `(102.75, 59.29)` and `(111.95, 72.76)`.
- Recommendation: Fine for prototypes; in rev B upsize the `(129.54, 100.0)` and `(119.55, 129.5)` `/VWHT` vias to `0.8/0.4 mm` (`0.8 mm` trace) and remove the unused `SW1` PTH holes.

### 3. Earlier conclusions you disagree with

- **Excusing `J1`'s 6 DRC errors under `SW1` on `bowstern_smt` via `RR-4` / `AG-195` ([design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/design.json#L31), [board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/board.json#L5)):** `RR-4` and `AG-195` held when `J1` was unfitted (empty holes), but populating `J1` (`UX-22`) puts 6 soldered leads/boardlocks directly beneath `SW1`'s flat base (`AG-196`).
- **`UR-8` still flagging `bowstern_smt` red LED overcurrent (`158–170 mA` vs `150 mA` rating):** That applied to the dropped `150 mA` TUOZHAN LED; the `200 mA` ams OSRAM `GR JTLPS1.23` (`UX-17`) reaches only `113.8 mA` at `0.10 V` mismatch (`151 mA` at `0.20 V`), well inside its `200 mA` rating.
- **`UR-14` counting only "Three missing part fields":** In reality 42 of 49 placed PCBA parts on `bowstern_smt` (`41/49` on `bow_smt`, `37/45` on `bow`) lack schematic `LCSC`/`MPN` fields, leaving `fab_check.py` unable to verify 86% of the BOM (`AG-200`).
- **[design.json](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/design.json#L71) reporting `2 µA` standby battery drain:** `D26` (`SS54`) across `VBAT` leaks `~10–30 µA` at `25 °C` and `~80–250 µA` at `45–50 °C`, dominating off-state self-discharge (`AG-202`).
- **[board.json](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/board.json#L5) stating `D52` was "not seen in JLCPCB's preview":** `UX-24` ([quote.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/quote.md#L21)) subsequently uploaded and previewed all 49 SMD rows at `46f01f6`, and `D52` (`Top, 90`, `C22452`) matches preview-verified `D27` (`Top, 90`, `C22452`).

### 4. What to measure on the first boards

1. **Mechanical fit & switch actuation in the RowKraft tube:** Check `J1` pin fit in `0.85 mm` holes, `SW1` lever actuation against the screw cap with `1.0–1.5 mm` M3 shims over `J1`'s fillets, `BT1` corner clearance in the `56.3 mm` bore, and protected-cell insertion length.
2. **Closed-tube charging thermals (`1 A` via `J2` and `J1`):** Measure steady-state `U1`, `BT1`/cell, and `F1` temperatures inside the closed tube at `25–35 °C` ambient (`1.2–2.0 W` in `U1` with `TEMP` grounded), plus `U1` `VCC` (`>= 4.55 V` on `TPB4056B2X`) under a `1 A` cable drop + `D52`/`D53`.
3. **`U1` exposed-pad solder joint (`1.6 mm` hole):** Inspect X-ray/backside fillet on JLCPCB boards for paste loss into the `1.6 mm` hole (`UX-7`) and verify thermal resistance before hand-topping solder if needed.
4. **In-tube horizontal intensity, sector cutoff, and chromaticity:** Measure port red, starboard green, and 2-face stern white candela and sector falloff through the RowKraft tube/label/holder shadow against COLREG `>= 1.0 cd` (0.9 nm) and perceived red/green balance.
5. **Bank current sharing and runtime to BMS cutoff:** Measure per-LED `V_F`/current spread across the 3-parallel banks (`R2`/`R7` reds at `~79 mA`, `R1`/`R8` greens below `10 mA` after `~2.5 h`, `R9..R12` whites) and timed discharge to `3.0 V` / BMS trip on an aged or cold (`5 °C`) cell.
6. **Off-state leakage & wet/damp port behavior:** Measure total battery standby current (`D26` + `U1`) at `25 °C` and `50 °C`, and verify `VBUS_J1` open-pin voltage while charging from `J2`.

### 5. Found sound, and could not check

- **Schematic, netlist, and 42-part BOM parity:** ERC has 0 errors; manual check of all 49 JLCPCB parts and all 21 US BOM lines against [netlist.md](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/kicad/netlist.md) confirmed values, packages, voltage/power ratings (`R2`/`R7` peak `0.48 W` vs `0.75 W` 2010), and `J2` `5.1 kΩ` CC1/CC2 + bleeder wiring (`R5, R6, R15`).
- **Layout, COLREG sides, `J4` labels, and DRC:** With bow edge `x = 100 mm` forward and `y = 50 mm` up, `F.Cu` (`D7..D12` red, `PORT`) faces port and `B.Cu` (`D14..D19` green, `BT1`, `SW1`, `STARBOARD`) faces starboard; `J4` left (`124.46–127.0`, `/VBOW`–`/VSW`) matches `BOW` and right (`127.0–129.54`, `/VSW`–`/VWHT`) matches `STERN`; `B.Cu` keepout clears copper under `SW1`; DRC has 0 unconnected nets and 0 track/clearance errors.
- **CPL coordinates, rotations, and stamp:** All 49 [cpl.csv](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/bowstern_smt/fab/jlcpcb/cpl.csv) rows (including staggered `R1, R2, R7..R12` and `D52`) match `.kicad_pcb` positions, diode cathode orientations (`D26, D27, D52, D53, D55`), and `LED_PLCC_2835` / `LED_PLCC_2835_REV` anode/cathode pads; `board_commit.txt` matches `46f01f6`.
- **Runtime and electrical calculations:** Independent check of [runtime_model.py](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/sim/runtime_model.py) and [results_runtime.json](file:///C:/Users/Jim/repos/rowing_lights/designs/updatedSimple/sim/results_runtime.json) confirms bow (`549 mA` start, `7.8 h` nominal / `6.6 h` aged) and stern (`464 mA` start, `10.7 h` nominal / `9.1 h` aged) math, and `SW1` load (`242–549 mA`) stays well above Omron's `160 mA` minimum wetting current.
- **Could not check:** Visual appearance of PNG/PDF renders (per brief), JLCPCB's internal EasyEDA library zero-angle orientation for bodyless `C17215415` white LEDs, physical RowKraft cap/tube mechanical tolerances and optical transmission/scattering, and live DigiKey/JLCPCB stock levels.

### Prompt

```
common/review_brief.py updatedSimple --focus "final design review"
```
