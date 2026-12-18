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
| 2026-12-15 | [bowstern_smt production review](#2026-12-15-bowstern-production-review) | AG-183 to AG-195 | Gemini 4 Carbon (medium), in the Antigravity app | `63a10ba` |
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
