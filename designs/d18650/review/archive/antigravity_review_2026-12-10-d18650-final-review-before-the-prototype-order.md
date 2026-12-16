> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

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
