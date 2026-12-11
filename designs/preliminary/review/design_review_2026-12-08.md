# Boatlight pre-fabrication design review

**Date:** 2026-12-08
**Paths:** relative to `designs/preliminary/`, where this review now lives, unless they start with `common/` or `report/`. The repository was rearranged after the review; only the paths in this file were changed.
**Design reviewed:** `combined/kicad/boatlight.kicad_sch` and `boatlight.kicad_pcb` as saved (board file 2026-12-08 00:26, commit `27d98aa`; working tree clean).
**Fab files reviewed:** `combined/fab/jlcpcb/` and `combined/fab/pcbway/`.
**Scope:** the review itself was read-only. Afterwards, at the user's request, the nine sidelight LEDs were moved and re-routed on 2026-12-08 (see M3, "Change made").
**Status updated:** 2026-12-08, after the fixes. The board, the fab files and the notes were checked again as of commit `e89aa12`. `combined/fab/` has been re-exported and matches the board.

## Status after the fixes (2026-12-08)

The board was changed after this review (commits `7f9afa8` and `961c439`), and the simulations and documents were brought up to date (`6bce517` to `e89aa12`, plus a final cleanup on the same day). This section records a second full check of that state. The sections below it are the original review, with each item marked fixed or open.

### Checks repeated on the final board

| Check | Tool | Result |
| --- | --- | --- |
| ERC | Konnect `run_erc`, severity info | 0 errors, 0 warnings |
| DRC | Konnect `run_drc`, severity info, with and without a zone refill | 0 violations, 0 unconnected, 0 schematic-parity items |
| Netlist | Konnect `generate_netlist`, parsed per net | 98 symbols: 88 parts, 4 test pads, 6 fiducials. 56 nets, 3 of them single no-connect pins (U6.1, U7.1, U8.5). R25, R26, C23 and Q3 are wired as intended |
| Design audits | Konnect `run_design_review`, `audit_manufacturing` (both fabs), `check_bom_health` | Same false positives as before, plus FID3/FID6, which are on opposite sides. No missing value, footprint, LCSC number or MPN |
| JLCPCB gerbers and drill files | Fresh Konnect export | Identical |
| PCBWay gerbers, drill files, BOM, positions, IPC-356 netlist | Fresh run of `common/fab/export_pcbway.py` | Identical. The zip has no comments layer |
| `combined/fab/jlcpcb/cpl.csv`, `combined/fab/pcbway/positions.csv` | Fresh Konnect position export | 88 parts each, positions match. No fiducial or test-pad rows |
| Both BOMs and `combined/fab/parts.csv` | Netlist fields | 88 parts on 34 lines. Values, footprints, LCSC numbers and MPNs match |

JLCPCB's placement file still has KiCad's rotations with only the bottom-side mirror (M1). Its position offsets are unchanged: J1 and J3 +2.69 mm, J2 +1.0 mm.

### Item status

| # | Item | Status | What was done, or what is left |
| --- | --- | --- | --- |
| M1 | JLCPCB rotations uncorrected | **Open** | Check every IC, diode and LED in JLCPCB's placement preview and ask for placement confirmation. `combined/fab/README.md` now says so |
| M2 | Tripped pack cannot recharge | Fixed | R25 47 kΩ from `/VBAT` to `/BAT_RAW`. `sim/revpol.py` shows it starts a pack of 0 V behind 25 kΩ or more, and reverse protection holds |
| M3 | Sidelights dead ahead | **Open** | LEDs moved and fab files re-exported. Left: mount the LED edge forward, mark the enclosure, measure the real cylinder |
| S1 | R21 drain on an empty cell | Fixed | R21 is 1 MΩ (C17514). The drain through it is now 2.9 µA |
| S2 | Red LEDs above their derating curve when warm | Fixed | Two LEDs added (D32, D33), eight at 40 mA: R2 and R4 are both 10 Ω (C17415). 40 mA is within the derating curve up to about 48 °C in the air around the LED (was 40 °C), which the closed tube reaches at about 41 °C outside ([heat study](heat_and_battery_2026-12-10.md)), and red output rises about 15%. See "S2 fix" below |
| S3 | Power-on inrush dip | Fixed | R26 47 kΩ and C23 100 nF on Q3's gate. Simulated `/VBAT` minimum at turn-on is 2.93 V at 3.0 V (was 1.96 V). Measure it on the first board at TP1 |
| S4 | Standby drain and supervisor in the notes | Fixed | `sim/README.md` now gives about 20 µA typical and names the TPV803S |
| S5 | U9 hysteresis in the notes | Fixed | `sim/README.md` now gives about 2.94 V and 6 mV |
| S6 | USB-C sockets 12.3 mm apart | Fixed | J1 moved to x = 45.5 mm. Pitch is 13.2 mm, same edge alignment |
| S7 | Charging needs close to 5.0 V | Open, no action needed | There are no user notes yet to mention it in |
| S8 | 1 nm option runs green below its minimum current | Open if that option is built | The cost report now says to use PWM dimming |
| S9 | Red LED polarity mark is on the anode side | **Open** | Send the assembly note with the order. It is now in `combined/fab/README.md` |
| S10 | No fiducials, mounting holes or test points | Fixed | FID1–FID3 front, FID4–FID6 back, TP1 `/VBAT`, TP2 `/VLED`, TP3 `/VBUS`, TP4 GND. No mounting holes, because the enclosure is not defined |
| S11 | Notes and title block out of date | Fixed | R3 5.1 Ω in the simulations, title block comments and `BOARD_DIM` rewritten. The title block date and revision are still 2026-12-03 and 2.0 (see below) |
| N6 | Stray "REF**" on bottom silkscreen | Fixed | Removed |
| N7 | MPN field includes the maker | Fixed | L1–L3 MPN is "SWPA4020S220MT" |
| N8 | Comments layer in PCBWay zip | Fixed | Left out by `common/fab/export_pcbway.py` |
| N9 | No "+" mark at J2 | Fixed | "+" on the front silkscreen beside J2 pin 2 |
| N1–N5, N10–N15 | Other nice-to-have items | Open | No change. None blocks an order |

### S2 fix (later on 2026-12-08)

- **Change:** D32 and D33 (S2-2835SRTA-60MA, C2827311) join the red string after D27, on the back at the front edge, 3.6 mm apart (board y 61.4 and 65.0). R2 and R4 are now both 10 Ω (0805W8F100JT5E, C17415), so 0.2 V ÷ 5 Ω = 40 mA. R4's old part (51 Ω, C17738) is gone; the BOM has 90 parts on 33 lines.
- **Driver (`common/sim/drivers.py`, rerun):** the red string holds 40.0 mA from 4.2 V down to 2.6 V. The boost output is 15.7 V typical and 18.9 V with high-Vf LEDs, well under the 38 V OVP. The worst case, 2.6 V with high-Vf LEDs (a new case), needs 88.7% duty against the 90% maximum; U9 cuts off at 2.93 V, where the duty is about 86%. Nav battery current rises 7–8%, to 330 mA at 3.7 V, so nav runtime on 1800 mAh falls from 5.5 to about 5.1 h.
- **Light:** total red flux rises by 8 × 40 / (6 × 46.5) = 1.15. `common/optics/sidelight_cylinder_model.py` with the new positions gives exactly that ratio in every direction and wall: dead ahead 5.7 cd with the 65% wall and 4.9 cd with the 50% wall. Red now meets 2 nm dead ahead with a fully diffusing wall of about 42% or more (was 52%).
- **Checks:** ERC 0. DRC 0 violations, 0 unconnected. The new footprints have their LCSC, MPN and Sim.Pins fields, their reference texts sit beside the LEDs, and the library's `REF**` text is on B.Fab as on the other red LEDs. Both vendors' files were re-exported; both have 90 parts. `combined/fab/parts.csv`, the cost model and the cost report were updated.
- **Assembly note (S9):** D32 and D33 are the same part and footprint, so the note now lists eight LEDs.

### Found in the final check

| # | Finding | Status |
| --- | --- | --- |
| F1 | Both quotes predate R25, R26 and C23, and the cost report still described the 85-part board | The cost report now has 90 parts (with the S2 fix's D32 and D33) and adds the five parts on top of the JLCPCB quote at catalogue prices, about $0.08 per combined or nav board, in every table. Re-quote before ordering |
| F2 | `sim/logic.py` drew 3% more than its stated driver loads, because the soft-start ramp settled at 1.03 | Fixed and rerun. Nav is now 308 mA at 3.7 V, as in `drivers.py`. The cutoff points moved by 1–2 mV |
| F3 | `sim/README.md` said the 3.1 V turn-on dip falsely trips U9 without R24/C22. With R26/C23 there is no dip and no trip either way | Corrected |
| F4 | The board renders in the cost report showed the board before the LED and J1 moves, without fiducials or test pads | Re-rendered from the final board |
| F5 | Cost report: a table row had come loose, green LED power read 0.53 W against the simulated 0.48 W, and the white flux note quoted an old current | Corrected, PDF rebuilt |
| F6 | `common/fab/export_pcbway.py` did not reproduce the committed PCBWay files: it kept the comments layer and six fiducial rows | Script fixed. Its output now matches the committed files |
| F7 | JLCPCB charged for 16 Extended part-sides. `combined/fab/parts.csv` and the placement file give 15 | Open. Ask JLCPCB which line it counts twice when re-quoting |
| F8 | Title block date (2026-12-03) and revision (2.0) are unchanged since before the Dec 8 changes | Open. Cosmetic. Needs a decision on the revision number |
| F9 | Silkscreen, cosmetic: the "b" of "Austin Rowing Club" on the front runs under SW2, and the reference texts of D25/D9 and D26/D11 on the back sit close together | Open. DRC is clean; nothing is printed on a pad |
| F10 | No file records how `combined/fab/jlcpcb/bom.csv` and `cpl.csv` were exported on Dec 8. The plugin's own output folder held an older export | Open. The files match the board. The stale folder was removed |

### Open before ordering

1. Re-upload the current `combined/fab/` files to both vendors and re-quote (F1, F7). PCBWay's parts price is still "after review".
2. JLCPCB: check rotations in the placement preview and ask for placement confirmation (M1).
3. Send the red LED assembly note with the order (S9).
4. Decide on F8 (revision number). S2 is fixed.
5. JLCPCB asks for a customs product description before the order can go in the cart.
6. On the first boards: measure the turn-on dip at TP1 (S3) and the light output in the real cylinder (M3).

---

## Verdict (original review, before the fixes)

ERC and DRC are clean. The fab files matched the board exactly when reviewed, but are out of date since the LED move of 2026-12-08. The schematic is electrically sound in normal use. Two things should be settled before ordering:

1. **JLCPCB placement rotations are uncorrected** for the ICs. Check them in JLCPCB's placement preview before paying.
2. **A battery whose protection circuit has tripped cannot be recharged through USB.** The light is then dead until the enclosure is opened. One resistor fixes it.

A third item was downgraded on 2026-12-08, once the diffusing enclosure was described:

- **Sidelights dead ahead (M3).** Inside the white cylinder there is no null dead ahead. 1 nm is met in every case modelled. The sidelight LEDs were then moved toward the forward edge, which raises red dead ahead by 31–42% with a fully diffusing wall. 2 nm dead ahead is now met by red with a fully diffusing wall of about 52% transmission or more. Mount the LED edge forward and measure the real cylinder.

There are 12 should-fix items in all, including M3. The first (R21) is a value-only change worth making now.

## How this review was done

| Check | Tool | Result |
| --- | --- | --- |
| ERC | Konnect `run_erc`, severity info | 0 errors, 0 warnings |
| DRC | Konnect `run_drc`, zones refilled, severity info | 0 violations, 0 unconnected, 0 schematic-parity items |
| Design audits | Konnect `run_design_review`, `audit_manufacturing` (JLCPCB and PCBWay), `check_bom_health` | 8 findings, all false positives (see "Tool findings that are not problems") |
| Netlist | Konnect `generate_netlist`, parsed per net | 55 nets, 85 parts |
| Fab files | Fresh Konnect gerber and position exports, compared with `combined/fab/` | Identical (see section 7) |
| Part data | Konnect JLCPCB database lookups | Stock and type as in `combined/fab/parts.csv` |

Datasheets read: TPS61165 (TI SLVS790E), TP4056 (Top Power rev 2.4), TPV803 (3PEAK rev 1.1), AiP74LVC1G74 (i-core 2022-03-A5), S2-2835SRTA-60MA (TUOZHAN), LV CRBP.01 (ams-OSRAM v1.2), LM301H EVO (Samsung rev 2.1), SWPA4020S (Sunlord), TYPE-C 6PFS 4J-H7.5 IPX8 (SHOU HAN drawing 8040466-0014). AO3401A, AO3400A and SN74LVC1G14 figures are from memory of their datasheets and are marked "typical" where used.

**Not covered:** the enclosure (no drawing in the repo), anything measured on hardware, and JLCPCB's own footprint orientations (their API refused automated access, so finding M1 is a check for you to make, not a confirmed error).

---

## Must fix before ordering

### M1. JLCPCB placement file has no rotation corrections for the ICs (open)

**Evidence**

- `combined/fab/jlcpcb/cpl.csv` was compared part by part with a fresh KiCad position export. Top-side rotations are identical to KiCad's. Bottom-side rotations differ only by the standard mirror (180° − angle). The only corrections present are position offsets for J1, J3 (+2.69 mm) and J2 (+1.0 mm).
- The JLCPCB plugin had no corrections database when the file was made: there is no `jlcpcb/project.db` in the project and no `corrections.db` in the plugin folder.
- `combined/fab/README.md` said "JLCPCB's file carries JLCPCB's rotation corrections". For rotations, it does not. (The sentence has since been corrected.)
- JLCPCB measures rotation from its own library footprint, which often differs from KiCad's. The corrections the plugin normally ships are 180° for SOT-23 family parts and 270° for SOP and VSSOP parts.

**Why it matters**

| Parts | Package | If JLCPCB's zero differs |
| --- | --- | --- |
| U2, U3, U4 (TPS61165) | SOT-23-6 | A 180° error still fits the pads. All three drivers dead. |
| U5, U8 (74LVC1G74) | VSSOP-8 | A 180° error still fits the pads. Logic dead. |
| U1 (TP4056) | SOP-8 with pad | A 180° error still fits the pads. |
| D1–D27 LEDs, D15–D17, D28, D30, D31 | 2-pin | A 180° error fits and reverses the part. |
| Q1–Q3, U9, U6, U7 | SOT-23, SOT-23-5 | An error does not fit, so JLCPCB would catch it. |

The three custom LED footprints (OSLON, 2835_REV, LM301H) are the least predictable, because nothing ties their zero orientation to JLCPCB's library.

**Suggested fix**

- In JLCPCB's order page, open the placement preview and check pin 1 or the cathode of every part in the first four rows above, on both sides.
- Select "Confirm Parts Placement" so JLCPCB sends its own placement drawing for approval.
- Record any corrections in the plugin's corrections table, re-export, and fix the sentence in `combined/fab/README.md`.

### M2. A pack with a tripped protection circuit cannot be recharged through USB (fixed: R25)

**Evidence**

- Charge current can only reach the battery through Q1's channel. Q1's body diode points from `/BAT_RAW` to `/VBAT`, so it blocks current from the charger.
- Q1 turns on only when Q2 pulls `/Q1_GATE` low, and Q2's gate is `/BAT_RAW` itself (Q2.1 = `/BAT_RAW`, Q2.2 = GND, Q2.3 = `/Q1_GATE`, R5 1 MΩ from `/VBAT` to `/Q1_GATE`).
- A protected LiPo that has tripped on undervoltage shows about 0 V at its leads until a charger is applied. With `/BAT_RAW` at 0 V, Q2 stays off, Q1 stays off, and the TP4056 sits at 4.2 V on `/VBAT` with no path to the pack.
- `sim/revpol.py` tests the charge path only with a 3.7 V cell, so it does not show this.

**Why it matters**

- The trip is reachable in normal use. After U9 switches the light off, the board keeps drawing about 20 µA, rising to about 50 µA once the cell rests below 2.93 V (see S1). A pack run to cutoff and then left uncharged reaches its protection threshold in roughly a few weeks to a few months. This is an estimate; it depends on the cell and its protection circuit.
- From then on, plugging in USB does nothing. The enclosure has to be opened and the pack jump-started.

**Suggested fix**

- Add a resistor of about 47 kΩ from `/VBAT` to `/BAT_RAW` (across Q1 source to drain). With USB present it feeds a small current into the pack, which raises `/BAT_RAW` above Q2's threshold (0.65–1.45 V typical) and lets Q1 turn on.
- Reverse-battery protection is kept: with a reversed pack `/BAT_RAW` is negative and Q2 stays off. The resistor then passes under 0.2 mA.
- Before committing, add two cases to `revpol.py`: a pack modelled as 0 V behind about 300 kΩ with USB present, and a reversed pack with and without USB.

### M3. Moved to "Should fix"

M3 was "Sidelights have a null dead ahead". It was revised once the diffusing enclosure was described and is now the first should-fix item.

---

## Should fix

### M3. Sidelights dead ahead: 1 nm is met; 2 nm depends on the enclosure wall (open: measure the cylinder)

*History.* The first version treated the LEDs as bare and found a null dead ahead. Once the diffusing cylinder was described, the null went away and the item became a should-fix. The user then asked for the LED positions to be adjusted where it helps, and the nine sidelight LEDs were moved on 2026-12-08 (see "Change made"). The 112.5° arc and the cut-off between the colours are left out at the user's request.

**Enclosure and model**

- White translucent cylinder, wall about 1 mm, just wider than the 55 mm board. The board stands vertically on the fore-aft line, red face to port and green face to starboard.
- Model: Monte Carlo ray trace, `common/optics/sidelight_cylinder_model.py` (numpy only; run with `validate`, `grid`, `sens`, `place` or `compare`).
  - Cylinder 57 mm inside diameter and 115 mm tall. The board reflects 75% diffusely.
  - The wall transmits a fraction T, reflects diffusely and absorbs 3–10%.
  - Transmitted light leaves either fully diffused, or in a forward lobe 42°, 30° or 18° wide about the ray.
- It was written separately from the project session's first model (`cyl.py`). The two agree within the first model's noise (about 0.15 cd) on the cases they share.
- Red flux: 36 lm, the report's basis (six LEDs, dimmest grade).
- Green flux: 56 lm, not the report's 38 lm. The OSRAM flux-against-current curve gives 0.265 of the 350 mA flux at 62.6 mA. The report scaled in proportion to current (0.179). That part of the curve is drawn dashed, so treat it as typical. With 38 lm, every green figure below is two thirds as large.
- White flux: 72 lm per face (three LM301H at 39.2 mA, typical grade, the report's basis).

**Assumptions checked**

| Assumption | Check | Effect dead ahead |
| --- | --- | --- |
| Lambertian LEDs | OSRAM plots a Lambertian pattern. The red datasheet has no plot, only a 120° half-power angle, which is what a Lambertian emitter gives | 1% for a narrower cos^1.3 pattern |
| Gap between board edge and wall | 0.5 to 5 mm | 5% or less |
| Board reflectance | 60% to 85% | 3% |
| Light through the board | 5.0% of the board has no copper on either layer. FR-4 with white mask on both sides passes perhaps 10% there (my estimate; no published figure found) | Under 1%, ignored |
| Battery block on the green face | 44 × 34 × 11 mm, 30% reflective | Green 4% lower (included) |
| Elevation | 5° above and below the horizontal | Under 1% |
| End caps | Opaque or translucent | None |
| LED positions | Board centre is at x = 28.3 mm, not 27.5 mm as in the first model | About 3% |

**Which way round**

- The LED edge of the board must face the bow. That is the long edge at board x = 0.8 mm.
- With green to starboard, this puts the USB end (END A) at the bottom.
- The other way round, dead ahead is 1.3–2.1 cd red and 1.7–3.1 cd green with the old LED positions, and lower still with the new ones.

**Results before the LED move**

Dead ahead with the LED edge forward, in cd, red / green:

| Wall transmits | Light lost (red / green) | Fully diffusing | 42° lobe | 30° lobe | 18° lobe |
| --- | --- | --- | --- | --- | --- |
| 85% | 5% / 9% | 3.9 / 6.0 | 2.6 / 4.0 | 2.1 / 3.3 | 1.4 / 2.3 |
| 75% | 8% / 13% | 3.7 / 5.7 | 2.5 / 3.8 | 2.1 / 3.2 | 1.5 / 2.3 |
| 65% | 11% / 17% | 3.5 / 5.3 | 2.4 / 3.7 | 2.1 / 3.1 | 1.5 / 2.4 |
| 50% | 18% / 25% | 3.1 / 4.6 | 2.2 / 3.3 | 2.0 / 2.9 | 1.6 / 2.4 |
| 35% | 31% / 38% | 2.5 / 3.7 | 1.9 / 2.7 | 1.7 / 2.5 | 1.5 / 2.1 |
| 20% | 49% / 56% | 1.8 / 2.5 | 1.4 / 1.9 | 1.3 / 1.8 | 1.2 / 1.6 |

- Published 1.5 mm opal polycarbonate (Exolon DX data sheet) gives a guide to real walls:
  - "Cool": 65% transmission, nearly full diffusion.
  - "Bright": 74%, roughly the 42° lobe.
  - "High": 84%, roughly the 18° lobe.
- No 1 mm data was found. Dense white acrylic transmits 31–44% at 3 mm (PLEXIGLAS WH72 and WH02).
- High transmission with full diffusion (top left of the table) does not exist as a material.

**LED position options for the sidelights**

Only the position across the board width matters. Position along the length changes nothing, and a top-emitting LED on a flat board cannot be aimed, so "angling the rows" reduces to choosing these positions. Red, in cd, at 0° / 10° / 30° / 90° from the bow:

| Option | 65% fully diffusing wall | 75% wall, 42° lobe |
| --- | --- | --- |
| Before: four LEDs at x = 15, two at x = 28 | 3.5 / 4.2 / 5.5 / 6.7 | 2.5 / 3.1 / 4.3 / 6.6 |
| One column at x = 15 | 4.0 / 4.7 / 6.0 / 6.6 | 2.6 / 3.2 / 4.4 / 6.7 |
| Both columns 8 mm forward (x = 7 and 20) | 4.5 / 5.2 / 6.3 / 6.1 | 2.7 / 3.2 / 4.5 / 6.9 |
| One column at x = 10 | 4.7 / 5.4 / 6.4 / 6.1 | 2.7 / 3.3 / 4.5 / 6.9 |
| **One column at x = 8 (made)** | **5.0 / 5.6 / 6.6 / 5.8** | **2.7 / 3.3 / 4.6 / 7.0** |
| One column at x = 5 | 5.4 / 6.0 / 6.8 / 5.3 | 2.8 / 3.4 / 4.7 / 7.3 |
| Spread evenly across the width | 2.9 / 3.5 / 4.6 / 6.3 | 2.3 / 2.8 / 4.0 / 6.8 |
| Board 5 mm off-centre, red half larger | 3.6 / 4.2 / 5.3 / 6.0 | 2.5 / 3.1 / 4.2 / 6.4 |
| Board 5 mm off-centre, red half smaller | 3.4 / 4.1 / 5.7 / 7.4 | 2.5 / 3.1 / 4.4 / 6.7 |

- Moving the LEDs toward the forward edge is the only option that helps. It helps a great deal with a fully diffusing wall, a little with a medium diffuser, and not at all with a light diffuser.
- Spreading the LEDs and mounting the board off-centre do not help.
- Green behaves the same way in proportion.

**Change made (2026-12-08)**

- Red D7, D25, D9, D26, D11, D27 (B.Cu): now one column at x = 8.0 mm, 7.2 mm from the forward edge. The y positions and rotations are unchanged.
- Green D1, D3, D5 (F.Cu): now one column at x = 12.5 mm. They stop there to stay clear of the "Wrong battery polarity" silkscreen text at x = 8.8 mm.
- The red and green LEDs are therefore no longer back to back.
- The LED string tracks were re-routed on their own layers, 0.4 mm wide as before, with no new vias. Nothing else moved.
- Checked with Konnect after saving: DRC 0 violations, 0 unconnected, 0 schematic-parity items (zones refilled); ERC 0. A comparison with the saved copy from before shows only those nine positions and their tracks differ.
- `combined/fab/` was out of date after this change. It was re-exported in commit `7f9afa8`.

Before and after, in cd, at 0° / 10° / 30° / 90° from the bow:

| Wall | Red before | Red after | Green before | Green after |
| --- | --- | --- | --- | --- |
| 65%, fully diffusing | 3.5 / 4.2 / 5.5 / 6.7 | 5.0 / 5.6 / 6.6 / 5.8 | 5.3 / 6.3 / 8.3 / 10.1 | 6.6 / 7.6 / 9.4 / 9.6 |
| 50%, fully diffusing | 3.1 / 3.7 / 4.8 / 5.9 | 4.2 / 4.8 / 5.7 / 5.3 | 4.6 / 5.5 / 7.1 / 8.8 | 5.6 / 6.5 / 8.0 / 8.4 |
| 35%, fully diffusing | 2.5 / 3.0 / 3.9 / 4.8 | 3.3 / 3.8 / 4.5 / 4.4 | 3.6 / 4.3 / 5.6 / 7.0 | 4.4 / 5.1 / 6.3 / 6.7 |
| 75%, 42° lobe | 2.5 / 3.1 / 4.3 / 6.6 | 2.7 / 3.3 / 4.6 / 7.0 | 3.8 / 4.7 / 6.6 / 10.1 | 4.0 / 4.9 / 6.8 / 10.4 |
| 85%, 18° lobe | 1.4 / 2.4 / 4.8 / 9.3 | 1.4 / 2.3 / 4.8 / 9.4 | 2.2 / 3.7 / 7.5 / 14.5 | 2.2 / 3.6 / 7.5 / 14.6 |

| Wall | Red gain dead ahead | Green gain dead ahead |
| --- | --- | --- |
| 65%, fully diffusing | +42% | +25% |
| 50%, fully diffusing | +36% | +22% |
| 35%, fully diffusing | +31% | +20% |
| 75%, 42° lobe | +8% | +5% |
| 85%, 18° lobe | −5% | −3% |

- Abeam stays at 4.4 cd or more in every case.
- At the aft end of the arc (22.5° abaft the beam) red falls from 5.7 to 4.4 cd with the 65% wall, and from 5.2 to 4.1 cd with the 50% wall. This was accepted because the user set the arc aside.
- Cost: the red LEDs' copper runs about 5 K warmer, because all the LED heat is now in one strip near the board edge (two-dimensional board estimate: 25 K above the air in the tube before, 30 K after). That makes S2 slightly worse and takes about 4% off the red figures above when warm.

**What this means now**

- **1 nm (0.9 cd) dead ahead: met in every case.** The worst case is 1.2 cd red. COLREG Rule 22(c) asks 1 mile of a sidelight on a vessel under 12 m, so the legal minimum is covered.
- **2 nm (4.3 cd) dead ahead, red:** now met with a fully diffusing wall of about 52% transmission or more (about 42% after the S2 fix). Not met with a denser wall or with a forward-scattering one.
- **2 nm dead ahead, green:** met with a fully diffusing wall of about 35% or more. With the 42° lobe it is 4.0 cd, just short.
- **Increase still needed for 2 nm dead ahead:**

| Wall | Red | Green |
| --- | --- | --- |
| 65%, fully diffusing | None | None |
| 50%, fully diffusing | None (4.2 cd, within 2%) | None |
| 35%, fully diffusing | 1.3 times | None |
| 75%, 42° lobe | 1.6 times | 1.1 times |
| 85%, 18° lobe | 3.1 times | 2.0 times |

- **Red cannot be driven harder within its ratings.** The absolute maximum of 60 mA gives about 1.15 times the present output, and the derating curve allows 60 mA only up to 25 °C (see S2). More red needs more LEDs or a different LED.
- **Green can.** 100 mA gives 1.5 times and 150 mA gives 2.0 times, against a 1200 mA rating. That is a resistor change (2.0 Ω or 1.33 Ω in total). 150 mA puts the inductor near its 0.62 A rms rating at low battery and has not been simulated. It also shortens battery life.
- Each colour also shows 2–5 cd on the wrong side of the bow at 5–10° with an opal wall. This was not assessed further.

**Sternlight (white D18–D23)**

- Assumed mounting: the same as nav, board on the fore-aft line. Nothing in the repository says otherwise.
- Both faces are white, so dead astern the two halves add. Both faces together, in cd, at 0° / 10° / 30° / 67.5° / 90° from dead astern, with the x = 55.8 mm edge aft:

| Option | 65% fully diffusing wall | 75% wall, 42° lobe |
| --- | --- | --- |
| **As built (x = 27, 36, 28), unchanged** | **10.9 / 11.0 / 11.6 / 13.5 / 13.9** | **9.5 / 9.6 / 10.4 / 12.5 / 13.0** |
| One column at x = 41 | 15.6 / 15.6 / 15.3 / 14.4 / 13.2 | 10.3 / 10.4 / 11.2 / 13.0 / 13.3 |
| One column at x = 46 | 18.3 / 18.2 / 17.4 / 14.4 / 12.3 | 10.6 / 10.8 / 11.6 / 13.5 / 13.8 |
| One column at x = 50 | 20.7 / 20.5 / 19.2 / 14.3 / 11.2 | 11.0 / 11.1 / 12.0 / 14.2 / 14.3 |
| Half at x = 5, half at x = 51 | 13.2 / 13.2 / 12.7 / 11.2 / 10.8 | 8.8 / 8.9 / 9.8 / 12.9 / 14.6 |

- As built, dead astern is 10.0 cd with a 50% wall, 8.5 cd with a 35% wall and 5.9 cd with the 85% wall and 18° lobe. 2 nm (4.3 cd) is met dead astern in every case modelled.
- **The white LEDs were not moved**, for four reasons:
  - There is already a margin of 1.4 to 2.5 times everywhere.
  - In the middle of the board they work with either edge aft.
  - Moving them aft would lower dead astern by 8% with a light diffuser.
  - It would mean re-routing six LEDs on both faces next to SW2 and the wide battery tracks.
- If more is wanted later, one column at x = 46 gives +68% dead astern with the 65% wall and +12% with the 42° lobe.

**Still to do**

- Mount the light with the LED edge forward, and mark the enclosure so it cannot go in the other way round.
- Measure the real cylinder. The wall's transmission and diffusion change the answer threefold. Put the assembled light 1 m from a lux meter and read at 0°, 10°, 30° and 90°: 1 lux at 1 m is 1 cd.
- Done: `combined/fab/` re-exported.
- Done: Appendix B in `report/cost_report.md` now gives dead-ahead figures from the cylinder model, with the green flux from the datasheet curve. Its 1 nm option and Appendix D still use the earlier basis of 56° off axis, and say so.

*Not covered:* unevenness in the real wall cannot be modelled and is another reason to measure.

### S1. R21 draws 29 µA from an empty battery (fixed: R21 is 1 MΩ)

- **Evidence:** U9 is open-drain and pulls `/PWR_CLR` low whenever `/VBAT` is under its threshold. R21 (100 kΩ to `/VBAT`) then carries 2.9 V ÷ 100 kΩ = 29 µA. That more than doubles the drain at exactly the point the cell is empty, and shortens the time to the M2 failure.
- **Fix:** change R21 to 1 MΩ (the same part as R5, C17514, JLCPCB Basic). The R21·C19 delay becomes 100 ms, which is harmless. This is a BOM change only.

### S2. Red LEDs run above their derating curve when the enclosure is warm (fixed: eight LEDs at 40 mA)

- **Evidence:** D7, D9, D11, D25–D27 run at 46.5 mA (0.2 V ÷ (4.7 Ω ∥ 51 Ω)). The S2-2835SRTA-60MA is rated 60 mA and 120 mW at 25 °C. Its derating curve falls from 60 mA at 25 °C to about 12 mA at 80 °C, which allows 46.5 mA only up to about 40 °C ambient. At Vf max (2.4 V) each LED dissipates 112 mW, 93% of its rating.
- **Why it matters:** the LEDs sit in a sealed enclosure with about 1 W of LED power, in Austin. Inside temperatures above 40 °C are likely in summer.
- **Fix:** accept a shorter LED life, or lower the current to about 38–40 mA and add LEDs, or use a red LED with real headroom. Related: red LED output typically falls about 0.5–1% per °C, and the 2 nm margin in the report is 5% at 25 °C, so warm red output falls below 4.3 cd even at 56°. The LED move of 2026-12-08 (M3) puts all the sidelight LEDs in one strip near the board edge, which raises the red LEDs' copper temperature by about 5 K by my estimate.

### S3. Power-on inrush pulls VBAT down to about 1.85 V (fixed: R26 and C23)

- **Evidence:** Q3 connects 14.1 µF (C3, C5, C9) to a `/VBAT` rail with 10 µF (C2), with its gate driven directly by U8. `sim/README.md` reports a 3.4–8 A spike for 12 µs and `/VBAT` dipping to 1.85–2.4 V. The flip-flops are specified down to 1.65 V.
- **Why it matters:** the margin is 0.2 V and comes from a simulation with assumed battery lead inductance and resistance. If it fails, the stored mode can flip or the light can fail to latch on.
- **Fix:** slow Q3's turn-on: 100 kΩ in series with its gate and 10–100 nF from gate to source. Otherwise, measure the dip on the first board with the real pack before building more.

### S4. Standby drain is about 20 µA, not 6–14 µA, and the supervisor in the notes is the wrong part (fixed in the notes)

| Source | Typical at 3.7 V | Worst case |
| --- | --- | --- |
| R5 (1 MΩ, Q2 on) | 3.7 µA | 4.2 µA |
| TPS61165 CTRL pull-downs, nav stored (U2 and U3 in parallel, 800 kΩ each) | 9.3 µA | 21 µA |
| TPS61165 CTRL pull-down, stern stored (U4 only) | 4.6 µA | 10.5 µA |
| U9 TPV803S supply | about 4.5 µA | about 13 µA |
| U5, U6, U7, U8 supply | under 0.5 µA | 28 µA |
| TP4056 BAT pin, USB unplugged | 1 µA | 2 µA |
| D24 reverse leakage | negligible | 10 µA |
| **Total, nav stored** | **about 19 µA** | **about 78 µA** |

- **Evidence:** `sim/README.md` models U9 as a TLV803EA29 at 0.25 µA. The fitted part is a TPV803S: 2.2 µA typical at 1.8 V and 6 µA at 5 V. The default mode after a battery connect is nav, which enables two pull-downs.
- **Shelf life, light off, from full:** the electronics alone would take about 10 years to drain 1800 mAh at 19 µA, and about 2.5 years at the worst case. Cell self-discharge (roughly 2% a month) dominates, so expect about 2–3 years on the 1800 mAh LiPo and proportionally longer on a 3000 mAh 18650. Shelf life from full is not a concern; shelf life from empty is (M2, S1).
- **Fix:** update the README figures. No hardware change beyond S1.

### S5. U9 cutoff: threshold is fine, hysteresis is 6 mV rather than 35 mV (fixed in the notes)

- **Evidence:** TPV803S threshold is 2.85 / 2.93 / 3.00 V. Hysteresis is given as "2 × VTH" mV, about 6 mV. Reset delay is 20 µs and the release timeout 140–280 ms. R24·C22 gives a 1 ms filter, and U9's supply current through R24 shifts the threshold by under 15 mV.
- **Why it is still acceptable:** U8 latches off when U9 trips, so the light does not restart by itself and cannot chatter. The battery rebounds by far more than 6 mV when the load drops.
- **Notes:** at cutoff `/VLED` is about 2.87 V, just under the TPS61165's 3 V recommended minimum (UVLO is 2.2 V typical). The README statement that the light stays off "until the cell recovers above about 2.97 V" should read about 2.94 V.
- **Fix:** documentation only.

### S6. USB-C sockets are 12.3 mm apart (fixed: 13.2 mm)

- **Evidence:** J1 is at x = 44.6 mm and J3 at x = 32.3 mm. The USB Type-C specification allows plug overmolds up to 12.35 mm wide and recommends at least 12.85 mm between receptacle centres.
- **Why it matters:** two wide plugs may not fit side by side. Both sockets are diode-ORed sinks, so the second socket adds no function unless the enclosure needs it.
- **Fix:** move the sockets to 13 mm pitch or more, or drop one if it is not needed.

### S7. Charging needs close to 5.0 V at the socket for full current (open, no action needed)

- **Evidence:** the path is socket → D28 or D30 (B5819W, about 0.45 V at 0.6 A) → TP4056 (pass FET 650 mΩ, 0.38 V at 580 mA). At the end of constant-current charging this needs about 5.0 V at the socket. R15 = 2 kΩ sets 580 mA per the datasheet table.
- **Effect:** on a weak supply or long cable the current tapers early. The charge still completes (about 4.5 V is enough at the 58 mA termination point) but takes longer.
- **Fix:** none required. Mention it in the user notes.

### S8. The 1 nm option runs the green LEDs below their minimum current (noted in the cost report)

- **Evidence:** Appendix B proposes 13.3 mA for the green string. The LV CRBP.01 datasheet gives a forward current range of 30 mA minimum to 1200 mA maximum. The present 62.6 mA is inside it.
- **Fix:** for 1 nm, use PWM dimming on CTRL at 30 mA or more, or fewer LEDs, not a lower DC current.

### S9. Red LED polarity mark is on the anode side (open: send the assembly note)

- **Evidence:** the S2-2835SRTA datasheet shows the package's corner mark beside terminal 2 (+), with the large pad as anode. The `LED_PLCC_2835_REV` footprint matches this (pad 2 large, anode). Its silkscreen dot is beside pad 1, the cathode.
- **Why it matters:** an assembler who lines the package mark up with the silkscreen dot places the LED reversed. PCBWay places from silkscreen and the BOM.
- **Fix:** send an assembly note with the order: "D7, D9, D11, D25, D26, D27, D32, D33: package corner mark is the anode; silkscreen dot is the cathode." Check one loose LED with a diode tester when the parts arrive.

### S10. No fiducials, mounting holes or test points (fixed, except mounting holes)

- **Evidence:** the board has 85 footprints and none is a fiducial, mounting hole or test point. The only unplated holes are the USB locating pegs.
- **Why it matters:** JLCPCB adds rails with its own fiducials, so assembly will work. Test points on `/VBAT`, `/VLED`, `/VBUS` and GND would make first-article checks of S3 and S4 much easier. How the board is held in the enclosure is not shown anywhere.
- **Fix:** add three fiducials per side and four test pads if the layout is reopened for M2.

### S11. Simulation notes and title block are out of date (fixed)

- R3 is 5.1 Ω (39.2 mA white) since commit `726f8c4`; `common/sim/drivers.py` and `sim/README.md` still use 4.7 Ω (42.5 mA). The cost report already uses 39.2 mA.
- The schematic title block says "3x red OSLON LJ CRBP 625nm" on B.Cu; the board has six S2-2835 red LEDs.
- The `BOARD_DIM` text variable says 55.8 × 109.2 × 1.75 mm; the outline is 55.0 × 109.0 mm, 1.6 mm thick.

---

## Nice to have

N6, N7, N8 and N9 are fixed. The others are unchanged.

| # | Item | Evidence | Suggestion |
| --- | --- | --- | --- |
| N1 | Schottky rating close to open-LED voltage | TPS61165 open-LED protection is 37–39 V; B5819W is rated 40 V | Acceptable. A 60 V part would give margin |
| N2 | Output capacitors derate | C4, C6, C11 are 1 µF 50 V at 8–16 V bias, the bottom of the 1–10 µF range | 2.2 µF 50 V if ripple is seen |
| N3 | USB-C shell legs shorter than the board | Legs are 1.34 mm; the datasheet layout is for a 0.8 mm board; this board is 1.6 mm | Legs will not show through. Ask the assembler to confirm solder fill |
| N4 | Slow edges on flip-flop clear inputs | `/NCLR` rises with a 10 ms RC and `/PWR_CLR` with 100 ms (since R21 became 1 MΩ); the 74LVC1G74 allows 10 ns/V | Outside the datasheet, but a clear only repeats itself, so probably harmless. Fixed on d18650 (DA-17); see PX-18 |
| N5 | 100 nF directly on logic outputs | C12 and C13 on `/EN_NAV` and `/EN_STERN` | 10 nF, or 1 kΩ in series |
| N6 | Stray "REF**" on bottom silkscreen | User text in J1's footprint, near (44.6, 15) | Remove the text |
| N7 | MPN field includes the maker | L1–L3 MPN is "Sunlord SWPA4020S220MT" | Use "SWPA4020S220MT" so PCBWay can match it |
| N8 | Comments layer in PCBWay zip | `boatlight-User_Comments.gbr` holds two notes outside the outline | Leave it out of the zip |
| N9 | No "+" mark at J2 | Only the "Wrong battery polarity" LED label | Add "+" beside J2 pin 2 |
| N10 | Mode button works while the light is off | U5 and U6 are powered from `/VBAT` | Accept, or document |
| N11 | Sternlight also shines forward | Three white LEDs on each face, one series string | Consider shielding the forward face from the crew |
| N12 | USB-C stock | C3020034: 306 at JLCPCB; 2 per board | Enough for 10 boards. Check before a larger run |
| N13 | Green wavelength bin is wide | Ordered group spans 492–512.5 nm at 350 mA; silkscreen says 495–510 nm; green shifts longer at low current | Check colour on the first boards |
| N14 | White LED is the horticulture grade | SPMWHD32AMH0XAR0PR is binned in µmol/s with CRI unspecified | Fine for a sternlight. Flux in the report is an estimate |
| N15 | TP4056 heat near the battery | U1 is 6.5 mm from the battery keepout and dissipates up to about 0.8 W | Calculated 2026-12-10: battery about 30 °C in a 25 °C room with the board out ([heat study](heat_and_battery_2026-12-10.md)). Still check pack temperature during a charge |

---

## What was checked and found correct

### 1. Power path

- **Reverse battery on J2:** protected. With the pack reversed, Q2's gate is negative, Q2 and Q1 stay off, Q1's body diode is reverse-biased, and D24 lights through R6 at about 2 mA. With USB also plugged in, Q1 still stays off. Q1 sees at most 8.4 V against a 30 V rating.
- **Both sockets plugged in:** safe. D28 and D30 OR the two inputs, the higher one supplies the 580 mA, and neither back-feeds the other. Each socket has its own pair of 5.1 kΩ CC resistors (R13, R14 and R18, R19).
- **USB contacts when unplugged:** the socket VBUS pins are isolated from the battery by the TP4056 and the diodes, and CC and shell are at ground. No battery voltage reaches the exposed contacts.
- **Surge:** D31 (SMF5.0A, unidirectional, cathode on `/VBUS`) sits after the diodes. C1 is 10 µF, within the USB attach limit.
- **TP4056 pins:** TEMP grounded (disabled), CE to `/VBUS`, pad grounded with six vias.

### 3. LED drivers

| Channel | Sense resistors | Current | String | Rating check |
| --- | --- | --- | --- | --- |
| Green (U2) | R1 4.7 Ω ∥ R7 10 Ω = 3.20 Ω | 62.6 mA | 3× LV CRBP.01, about 7.9 V | 30–1200 mA allowed. Fine |
| Red (U3) | R2 4.7 Ω ∥ R4 51 Ω = 4.30 Ω (now 10 Ω ∥ 10 Ω = 5 Ω) | 46.5 mA (now 40 mA) | 6× S2-2835, about 12–14.4 V (now 8×, about 15–19 V) | 60 mA at 25 °C. See S2 |
| White (U4) | R3 5.1 Ω | 39.2 mA | 6× LM301H, about 16.3 V | 200 mA allowed. Fine |

- **Tolerance:** ±3% (reference ±2%, resistors ±1%).
- **Inductor:** SWPA4020S220MT, Isat 1.05 A, Irms 0.62 A, DCR 0.455 Ω max. Simulated peaks are 0.35 A running and 0.50 A at start-up, so the margin is 2–3 times. Only a fault at the full 1.44 A current limit would saturate it.
- **Duty cycle:** white at 2.6 V input needs 86%, under the 90% minimum guaranteed.
- **No glow when disabled:** each string's minimum forward voltage exceeds 4.2 V.
- **Pinout:** symbol and footprint match the DBV package (1 VIN, 2 CTRL, 3 SW, 4 GND, 5 COMP, 6 FB). COMP is 220 nF as recommended.
- **Sternlight intensity:** about 6 cd per face at the 67.5° arc edge by my estimate (the report says about 9 cd at 56°). Both are above 4.3 cd.

### 4. SW1 and SW2 logic

- **Power-up:** U9 holds `/PWR_CLR` low until `/VBAT` is valid and for 200 ms after, so U8 starts cleared and Q3 is off. R9 and C17 clear U5, so the mode starts as nav.
- **Debounce:** 47 kΩ and 100 nF (4.7 ms) into a Schmitt inverter on each button. A bounce must last about 5 ms to double-clock.
- **Undefined states:** none. Each flip-flop has its preset tied high and D tied to its inverted output, so it can only toggle. `/EN_NAV` and `/EN_STERN` are always complementary.
- **Pinouts:** AiP74LVC1G74YA8 is the 2.0 × 2.3 mm, 0.5 mm pitch package the footprint expects. U9 is GND, RESET, VCC on pins 1, 2, 3, matching the board.

### 5. Double-sided placement

- **LED polarity against datasheets:** all three custom footprints are correct. LM301H cathode is the pad on the corner-mark side (pad 1). OSLON cathode is on the laser-mark side (pad 1), with the centre pad isolated. The 2835 is covered in S9.
- **Net polarity on the board:** every LED's pad 1 is on its cathode net and pad 2 on its anode net, on both sides.
- **Sides:** red and three white on B.Cu; green and three white on F.Cu. White LEDs sit back to back.

### 6. USB-C footprint

- Pad positions (±0.6, ±1.8, ±3.0 mm), pad size (0.9 × 1.05 mm), peg holes (Ø1.0 at ±3.25 mm) and shell-leg rows match the manufacturer's recommended layout. The board edge is at the connector's front face, as drawn.
- The slots are 0.6 × 1.3 mm against the drawing's 0.4 × 1.2 mm. That is deliberate and within both fabs' limits.
- **Sealing:** the IPX8 rating covers the connector itself. Its flange is 10.54 × 4.76 mm, set 1.2 mm behind the front face. The enclosure has to seal against that flange and leave room for the plug body. Nothing in the repo shows how.

### 7. Fab files against the board

*These comparisons were made before the LED move of 2026-12-08. They were repeated on the final board with the same result for 88 parts; see "Status after the fixes".*

| File | Compared with | Result |
| --- | --- | --- |
| `combined/fab/jlcpcb/gerbers.zip`: copper, mask, silkscreen, outline, both drill files | Fresh Konnect export | Identical |
| `combined/fab/pcbway/gerbers.zip`: copper, mask, paste, outline | JLCPCB set | Identical |
| PCBWay silkscreen | JLCPCB silkscreen | Differs only by silkscreen removed over pads |
| PCBWay drill files | JLCPCB drill files | Same holes; inch units, slots as routed paths |
| `combined/fab/jlcpcb/cpl.csv` | Fresh position export | 85 parts, positions match (see M1 for rotations) |
| `combined/fab/pcbway/positions.csv` | Fresh position export | 85 parts, positions and rotations match KiCad |
| `combined/fab/jlcpcb/bom.csv`, `combined/fab/pcbway/bom.csv` | Schematic fields | 85 parts, values, LCSC numbers and MPNs match |

### 8. Manufacturability

- **Design rules:** 0.15 mm track and gap, vias 0.6/0.3 and 0.8/0.4 mm, 0.3 mm edge clearance. All inside both fabs' standard 2-layer limits.
- **JLCPCB part types:** 11 Extended, 2 Preferred, the rest Basic. All in stock.
- **Edge parts:** SW1, D13 and D14 are within 4 mm of the top edge. JLCPCB's rails are on the long edges, so the USB end is clear.

## Tool findings that are not problems

| Konnect finding | Why it is not a problem |
| --- | --- |
| `VBUS_J1` and `VBUS_J3` have no decoupling (error) | They are the socket side of D28 and D30. C1 is on `/VBUS` after the diodes |
| U9 reset has no pull-up (warning) | R21 is the pull-up |
| D18/D23, D19/D22, D20/D21 are 0.00 mm apart | They are on opposite sides of the board, back to back by design |
| R3/R9 and U7/U8 too close | Each pair is on opposite sides |

## Summary of must-fix items

| # | Item | Action | Status |
| --- | --- | --- | --- |
| M1 | JLCPCB CPL has no rotation corrections for ICs and LEDs | Check every IC, diode and LED in JLCPCB's placement preview; request placement confirmation | Open, at order time |
| M2 | Tripped battery protection cannot be recharged through USB | R25 47 kΩ from `/VBAT` to `/BAT_RAW`, simulated | Fixed |

M3 is no longer a must-fix (see "Should fix"): 1 nm is met dead ahead, and the sidelight LEDs have been moved toward the forward edge. S1, S3, S6 and S10 were made in the same pass as M2, and `combined/fab/` was re-exported afterwards.
