---
doc: design-reviews-summary
project: boatlight
updated: 2026-12-09
human_version: "Boatlight Design Review Summary.pdf"
generator: "python report/review_summary.py"
---

# Boatlight design reviews and optimizations

<!-- agent-only -->
## How to use and edit this file

This file is the single index of every design review, study and optimization done so far, with the status of each finding. It is written to be read and edited by AI agents. The human-readable version, `Boatlight Design Review Summary.pdf`, is generated from it. Never edit the PDF by hand.

- **Rows are records.** Every finding, decision or optimization is one table row: `| ID | Status | Date | Item | Outcome | Source |`. Keep one row per item, and keep all six columns in that order.
- **IDs are stable.** Never renumber or reuse an ID. Add new rows with the next free number in that table's prefix:
  - `PR-` preliminary pre-fab review (keep the review's own M/S/N/F numbers);
  - `PX-` other preliminary work;
  - `DA-` d18650 architecture decisions;
  - `DL-` d18650 layout and routing;
  - `DF-` d18650 fab and assembly;
  - `DO-` d18650 open questions;
  - `CS-` shared studies;
  - `CM-` cost model.
- **Status** is one of:
  - `Open`: still to do or decide;
  - `Fixed`: a review finding that has been corrected;
  - `Done`: an optimization or task that is complete;
  - `Decided`: a choice made (by the user unless the row says otherwise);
  - `Optional`: recommended but not required;
  - `Superseded`: replaced by a later row (name it in Outcome).
- **Date** is ISO (`2026-12-09`): when the status last changed.
- **Source** gives repo paths (relative to the repo root, in backticks) and/or commit hashes. The facts live in those files. Update the source document first, then this row.
- **After any edit**, regenerate the human version with `python report/review_summary.py` and commit both files.
- Rows inside `<!-- agent-only -->` blocks are left out of the human version.
- **Project rules that apply to any follow-up work:**
  - Never text-edit KiCad files (`.kicad_sch`, `.kicad_pcb`, `.kicad_pro`, libraries, lib tables). Change designs through the Konnect MCP tools or the KiCad GUI.
  - The JLCPCB `cpl.csv` rotations are hand-corrected (see DF-1, DF-2). Re-exporting the CPL from KiCad undoes them.
  - Build the BOM from the schematic. Konnect does not copy LCSC/MPN fields to the board.
<!-- /agent-only -->

## Project context

- **Product:** navigation lights for rowing shells. A nav light (red port and green starboard sidelights) mounts at the bow and a white stern light at the stern, each a board in a white translucent tube.
- **Constraint:** every design is a drop-in replacement for the RowKraft KraftLight Beacon board (55 × 109 mm) in RowKraft's enclosure. The one deliberate change is a sealed manual switch in place of RowKraft's lid-pressed lever microswitch. RowKraft sells the board alone for $35.
- **Board conventions:** the front edge (x = 0) is the LED edge and faces the bow; the rear edge is x = 55; the top edge (y = 0) is the USB-C/SW1 end. F.Cu is the green, starboard face and B.Cu the red, port face; white LEDs are on both faces.
- **Build options priced for each design:** Option A is two combined boards per boat, each set to nav or stern. Option B is one dedicated nav board and one dedicated stern board per boat.
- **Report:** `Boat Light Design Report.pdf`, built by `python report/build.py`. Each design's section is in `designs/<design>/report/section.md`.

| Design | Folder | Summary | State on 2026-12-09 |
| --- | --- | --- | --- |
| Preliminary | `designs/preliminary/` | TPS61165 boost drivers, 1800 mAh LiPo pouch, TP4056 charger. Nav: 8 red at 40 mA, 3 green at 62.5 mA. Stern: 6 white at 39.2 mA | Combined board laid out, reviewed and fixed; fab files for JLCPCB and PCBWay; PCBWay order W1279800AS1V1 submitted 2026-12-08 (white mask, turnkey). Nav and stern boards are cost estimates only |
| d18650 | `designs/d18650/` | One 18650 cell in a holder, IP2312U 1.5 A charger, XB5352A protector. 12 red at 111 mA and 3 green at 78 mA (2 nm sidelights), 8 white at 129 mA. Green and white share one driver | Combined board placed, routed, reviewed, quoted at JLCPCB; CPL rotations verified. Nav and stern boards are priced as the combined board with parts removed |

## Preliminary design: pre-fabrication review (2026-12-08)

Full review: `designs/preliminary/review/design_review_2026-12-08.md`. Final checks on the fixed board: ERC 0, DRC 0, fab files re-exported and identical to fresh exports.

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| PR-M1 | Open | 2026-12-08 | JLCPCB placement rotations uncorrected | Check every IC, diode and LED in JLCPCB's placement preview before ordering. The same check on d18650 found 18 parts wrong (DF-1, DF-2), so expect the same here | `designs/preliminary/combined/fab/README.md` |
| PR-M2 | Fixed | 2026-12-08 | A pack whose protector has tripped could not be recharged | R25 47 kΩ from VBAT to BAT_RAW lets USB restart a 0 V pack; reverse protection still holds | `designs/preliminary/sim/revpol.py`, commit f5460bb |
| PR-M3 | Open | 2026-12-08 | Sidelights weak dead ahead | LEDs moved toward the LED edge and fab files re-exported. Left: mount the LED edge forward, mark the enclosure, measure the real cylinder | commit dcccfe2 |
| PR-S1 | Fixed | 2026-12-08 | R21 drained an empty cell | R21 raised to 1 MΩ; drain now 2.9 µA | commit f5460bb |
| PR-S2 | Fixed | 2026-12-08 | Red LEDs above their derating curve when warm | Two red LEDs added (D32, D33), eight at 40 mA; safe to about 48 °C ambient (was 40 °C); red output +15 %; nav runtime 5.5 → 5.1 h | commit 8fbccd1 |
| PR-S3 | Fixed | 2026-12-08 | VBAT dipped to 1.96 V at power-on | R26 47 kΩ and C23 100 nF on Q3's gate; simulated minimum now 2.93 V. Measure on the first board at TP1 | `designs/preliminary/sim/logic.py` |
| PR-S4 | Fixed | 2026-12-08 | Standby drain and supervisor misstated in notes | Notes now give about 20 µA and name the TPV803S | `designs/preliminary/sim/README.md` |
| PR-S5 | Fixed | 2026-12-08 | U9 hysteresis misstated | Notes now give about 2.94 V and 6 mV | `designs/preliminary/sim/README.md` |
| PR-S6 | Fixed | 2026-12-08 | USB-C sockets only 12.3 mm apart | J1 moved; pitch now 13.2 mm | commit f5460bb |
| PR-S7 | Open | 2026-12-08 | Full charge needs close to 5.0 V at the socket | No action needed; mention in user notes when written | review file |
| PR-S8 | Open | 2026-12-08 | The 1 nm option would run green below its minimum current | Use PWM dimming if that option is built | review file |
| PR-S9 | Open | 2026-12-08 | Red LED polarity mark is on the anode side | Send the assembly note with the order | `designs/preliminary/combined/fab/README.md` |
| PR-S10 | Fixed | 2026-12-08 | No fiducials or test points | FID1–FID6 (three per face), TP1 VBAT, TP2 VLED, TP3 VBUS, TP4 GND. No mounting holes: enclosure not defined | commit f5460bb |
| PR-S11 | Fixed | 2026-12-08 | Notes and title block out of date | Updated (title-block date and revision still open: PR-F8) | commit 160c4a6 |
| PR-N6–N9 | Fixed | 2026-12-08 | Stray REF** silk, MPN with maker name, comments layer in PCBWay zip, no "+" at J2 | All corrected | commit 160c4a6 |
| PR-N1–N5, N10–N15 | Open | 2026-12-08 | Nice-to-have items | None blocks an order | review file |
| PR-F1 | Fixed | 2026-12-08 | Quotes predate R25, R26, C23, D32, D33 | Cost report now adds them at catalogue prices; re-quote before ordering | review file |
| PR-F2 | Fixed | 2026-12-08 | `logic.py` drew 3 % over its stated loads | Fixed and rerun | commit 3337808 |
| PR-F3 | Fixed | 2026-12-08 | Notes wrongly said the turn-on dip trips U9 | Corrected | `designs/preliminary/sim/README.md` |
| PR-F4–F6 | Fixed | 2026-12-08 | Stale renders, a loose cost-table row, PCBWay export script not reproducing committed files | Re-rendered, corrected, script fixed | review file |
| PR-F7 | Superseded | 2026-12-09 | JLCPCB charged 16 "Extended part-sides" where the files give 15 | Explained by CM-2: the fee is $1.55 per part number loaded on a feeder (32 × $1.55 = $49.60), not per Extended part | CM-2 |
| PR-F8 | Open | 2026-12-08 | Title-block date and revision unchanged since 2026-12-03 / 2.0 | Needs a revision-number decision | review file |
| PR-F9 | Open | 2026-12-08 | Cosmetic silkscreen crowding (club name under SW2, D25/D9 and D26/D11 labels) | DRC clean; nothing on a pad | review file |
| PR-F10 | Open | 2026-12-08 | No record of how the JLCPCB BOM/CPL were exported | Files match the board; stale plugin output removed | review file |

## Preliminary design: other work

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| PX-1 | Done | 2026-12-03 | Stern light added | White stern LEDs and a NAV/STERN mode switch | commit b2f052e |
| PX-2 | Decided | 2026-12-05 | Switch scheme | Tried a slide switch, an IP67 pushbutton with a toggle flip-flop, and one-button control; settled on two sealed tact switches: SW1 power (soft latch), SW2 mode | commits 6936dac, 23afb5e, 9f0593b, 5e31d82 |
| PX-3 | Done | 2026-12-05 | Red sidelights for 2 nm | OSLON red replaced by S2-2835SRTA LEDs; a trial of OSRAM DURIS E red was reverted | commits 4fa3e82, 628aef1, f361a00 |
| PX-4 | Done | 2026-12-05 | Battery reverse-polarity protection | P-FET protection plus a red wrong-polarity warning LED | commit b2f459f |
| PX-5 | Done | 2026-12-05 | Cost: Extended to Basic parts | Four Extended parts swapped for JLCPCB Basic equivalents (fewer loading fees) | commit 8bc3900 |
| PX-6 | Done | 2026-12-06 | USB-C input protection | Input diodes and a TVS on the USB-C inputs | commit 0464c63 |
| PX-7 | Done | 2026-12-06 | Low-battery cutoff | 3.0 V supervisor U9 on the power flip-flop's /CLR (later TPV803S, 2.93 V) | commits 0b50fcf, 20877d8 |
| PX-8 | Done | 2026-12-06 | Mode memory | Nav/stern mode kept across power-off | commit 6cc7135 |
| PX-9 | Done | 2026-12-06 | Edge keepouts | Parts at least 4 mm from the long edges and 6 mm from SW1 and the USB-C sockets; third USB-C socket J4 removed | commits 1326f1d, 763b663, cd04db1 |
| PX-10 | Done | 2026-12-07 | Stern runtime | R3 set to 5.1 Ω (a Basic part) for about 8 h stern runtime | commits 4fdeeb6, f235aba |
| PX-11 | Done | 2026-12-07 | Flip-flop part | U5 and U8 swapped to I-core AiP74LVC1G74 | commit 8545725 |
| PX-12 | Decided | 2026-12-09 | Solder mask colour | Keep white mask with black silk: about 5–15 % more light out of the tube (estimate), same price; green would not rescue the VSSOP-8 mask bridges | `designs/preliminary/review/mask_color_2026-12-09.md` |
| PX-13 | Done | 2026-12-09 | PCBWay mask-bridge query on the submitted order | Analysed: only U5/U8 (VSSOP-8, 0.05 mm bridge) truly need a gang mask opening, which is standard with stencil and reflow; USB-C and LM301H bridges (0.20 mm) are low risk | `designs/preliminary/review/pcbway_mask_bridge_2026-12-09.md` |

## d18650 design: architecture decisions

Basis: `designs/d18650/design.json` (`power`, `drivers`, `studies`, `cost_review`, `protection_single_chip`, `buttons`).

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DA-1 | Decided | 2026-12-08 | Cell | One 18650 in a MYOUNG BH-18650-B1BA002 holder (BT1) on the green face; reference cell NCR18650GA (3300 mAh rated). Fits the 55 mm bore with 1.2–1.5 mm clearance | `design.json` `studies.cell_position` |
| DA-2 | Decided | 2026-12-08 | Charger | IP2312U synchronous buck at 1.5 A replaces the TP4056 at 580 mA: 2.2–2.6 h to full; NTC on the holder stops charging below 0 °C and above about 45 °C | `design.json` `power.charger`, commit 790cf00 |
| DA-3 | Decided | 2026-12-08 | Cell protection | XB5352A single chip replaces DW01A + S8205A + resistor: same thresholds and about 3 A overcurrent, fewer parts | `design.json` `protection_single_chip`, commit 8753103 |
| DA-4 | Decided | 2026-12-08 | Recharging a tripped pack | R26 47 kΩ VBAT–BAT_RAW kept (from PR-M2). Accepted that a newly inserted cell may need one charger connection before the light works | `design.json` `protection_jump_start` |
| DA-5 | Decided | 2026-12-08 | Sidelights sized for 2 nm (eights are 12–20 m) | 12 red S2-2835SRTA-150mA in two strings at 111 mA total; 3 green OSRAM LV CRBP.01 at 78 mA. Worst case about 4.4 cd red and 4.7 cd green dead ahead (minimum 4.3 cd) | `design.json` `studies.sidelight_2nm`, `drivers` |
| DA-6 | Decided | 2026-12-08 | Drivers | One TPS61165 per colour kept over multichannel drivers (shared-boost losses, 30 mA sink limits, cost). Then green and white share U4, since nav and stern are never on together | `design.json` `studies.multichannel_drivers`, `studies.shared_white_driver` |
| DA-7 | Done | 2026-12-08 | Stern runtime and intensity | White raised to 129 mA (R9 + Q1 in stern) for about 6 h on the reference cell, about 18 cd dead astern worst case | commit b6b957c |
| DA-8 | Done | 2026-12-08 | Mode change while on (shared driver) | Simulated stern-to-nav swap: green peak 0.76 A typical, 0.94 A worst for about 20 µs; FB pin 2.27 V max. Inside ratings, so no gate resistors added. C5/C8 raised to 2.2 µF | `designs/d18650/sim/README.md`, commit 04134be |
| DA-9 | Done | 2026-12-08 | Cost review | R14/R15 to Basic 5.1 Ω; two logic chips merged into one 74HC14; D36/D37, C16/C17 and a decoupling cap removed | `design.json` `cost_review` |
| DA-10 | Decided | 2026-12-08 | Cost cuts rejected | Kept sealed IP67 switches (tube not sealed), both USB-C ports, and two single flip-flops (a dual 74HC74 saves only about $0.34 a board) | `design.json` `cost_review`, `buttons` |
| DA-11 | Done | 2026-12-08 | Indicators | Charge LEDs D31 (red, charging) and D32 (green, full) as 3528 parts, stacked between SW1 and J2; red wrong-polarity LED D33 | commits 0fdced1, c111607 |

## d18650 design: layout, routing and power-path reviews

Reviews: `designs/d18650/review/routing_2026-12-09.md`, `designs/d18650/review/power_paths_2026-12-09.md`. Final state: ERC 0, DRC 0 errors, 0 unconnected, schematic parity clean; 130 vias, about 3.0 m of track.

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DL-1 | Done | 2026-12-09 | Placement optimization | Each functional group re-placed around its hub IC by simulated annealing (switch nodes weighted ×30). In-group ratsnest 798 → 601 mm; switch-node pad spacing 2.2–3.8 mm | `design.json` `manufacturing.placement`, commit c9f509c |
| DL-2 | Done | 2026-12-09 | Routing | Freerouting group by group, then between groups; widths: power 0.8 mm, LED and GND 0.6 mm, signal 0.3 mm; GND pours on both layers with solid pad connections | `routing_2026-12-09.md`, commit 354d404 |
| DL-3 | Done | 2026-12-09 | Boost output loops (EMI) | C5 and C8 moved beside the boost diodes before routing: red loop 21.4 → 8.9 mm, green/white 19.6 → 10.0 mm, no vias. Simulated switch-node ringing moved from 210–215 MHz to 250–330 MHz, clear of marine VHF (156–162 MHz); overshoot down 4–7 V | `routing_2026-12-09.md`, `designs/d18650/sim/ringing.py` |
| DL-4 | Optional | 2026-12-09 | RC snubber footprints | Add a footprint for about 10 Ω + 220 pF on each switch node in case a radio still hears the boost | `routing_2026-12-09.md` |
| DL-5 | Fixed | 2026-12-09 | Single vias on power layer changes | Vias added in two rounds to at most 0.25 A per via in nav and 0.5 A while charging | `power_paths_2026-12-09.md` |
| DL-6 | Fixed | 2026-12-09 | BAT_N via group at U2 overloaded (0.92 A per via charging) | BAT_N re-routed on F.Cu under U2, with no vias on its current path | `power_paths_2026-12-09.md` |
| DL-7 | Fixed | 2026-12-09 | VLED necked to 0.3 mm by the router | Widened to 0.5/0.8 mm; heating +6.1 → +1.2 °C | `power_paths_2026-12-09.md` |
| DL-8 | Fixed | 2026-12-09 | Vias inside SMD pads (solder wicking) | 35 of 45 moved beside their pads, 1 removed; 4 kept on purpose in BT1's large pad | `power_paths_2026-12-09.md` |
| DL-9 | Open | 2026-12-09 | 4 vias still in pads with no room to move (U4.4, R20.1, J2.B5, R25.1) | Ask the fab to tent or plug them, or reroute their neighbours by hand | `power_paths_2026-12-09.md` |
| DL-10 | Done | 2026-12-09 | Red string balance | RED1_K re-routed 103 → 43 mm (6 → 4 vias), RED2_K 44 → 39 mm; both strings now 0.12 Ω of copper | commit 017a587 |
| DL-11 | Done | 2026-12-09 | Router leftovers | Duplicate and overshooting segments removed (34 out, 23 in, 28 mm less track) | commit beeac7d |
| DL-12 | Done | 2026-12-09 | Track corners and joints | 51 corners on ≥0.6 mm tracks rounded (2.5 mm radius); 317 teardrops on pads and vias | commits 0f58679, b36b0af |
| DL-13 | Done | 2026-12-09 | Fiducials and test pads | FID1–FID3 on F.Cu, FID4–FID6 on B.Cu; TP1 VBAT, TP2 VLED, TP3 VBUS, TP4 GND on B.Cu | commit 0f58679 |
| DL-14 | Done | 2026-12-09 | IR drop, heating and GND return | All copper drops small against the cell; GND return within 3 mV; LED current error from GND offset under 0.5 % | `power_paths_2026-12-09.md` |
| DL-15 | Open | 2026-12-09 | Driver input below rated range at cutoff | With the cell at 3.0 V the TPS61165s see about 2.76 V (mostly the two P-FETs), under their 3.0 V rated minimum but above UVLO. Either raise the cutoff to about 3.25 V (2–4 % less runtime) or confirm regulation on the bench | `power_paths_2026-12-09.md` |

## d18650 design: fabrication and assembly

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DF-1 | Fixed | 2026-12-09 | BT1 rotation in JLCPCB's CPL | JLCPCB's holder model is 90° off KiCad's footprint; BT1 set to 0° | commit 37d784a |
| DF-2 | Fixed | 2026-12-09 | 17 more parts wrong in JLCPCB's placement preview | Turned 180°: D20–D23, U2 (top); Q1–Q4, Q6, U9, U6, D28, D31, D32, D35 (bottom). U1 and U5 set to 0°. White-LED polarity confirmed from the OSRAM datasheet (large pad = cathode). A re-upload showed every pin-1 or "+" mark on the right pad | `designs/d18650/combined/fab/jlcpcb/quote.md`, commit 01f7778 |
| DF-3 | Done | 2026-12-09 | JLCPCB quote | 10 combined boards, white mask, black silk, lead-free HASL, assembly on both sides: $278.52 before shipping | `designs/d18650/combined/fab/jlcpcb/quote.md` |
| DF-4 | Open | 2026-12-09 | Fine-pitch mask bridges with white mask | U6/U8 (VSSOP-8) bridges 0.05 mm and J1/J2 0.20 mm are below white-mask minimums; expect the fab to ask for a gang opening, as PCBWay did on the preliminary board (PX-13) | `designs/preliminary/review/pcbway_mask_bridge_2026-12-09.md` |
| DF-5 | Decided | 2026-12-08 | BOM source | BOM built from the schematic; footprint fields synced once with KiCad's Update PCB from Schematic (fields only) | `design.json` `manufacturing.bom_source` |

## d18650 design: open questions

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DO-1 | Open | 2026-12-09 | Nav runtime misses the 6 h target | About 4.5 h (4.2–4.6) on the reference cell at 2 nm; 6 h needs about 3500 mAh. Stern mode about 6 h | `design.json` `key_figures`, `open_decisions` |
| DO-2 | Open | 2026-12-09 | Cell choice, holder fit, and whether cells ship installed | 65 mm unprotected cells fit the 68.9 mm holder; 69–70 mm protected cells are tight. Confirm the holder's cell height with a sample | `design.json` `open_decisions` |
| DO-3 | Open | 2026-12-09 | Tube wall transmission | Decides whether 2 nm is met dead ahead; 1 nm has 4× margin either way. Measure a real tube | `common/enclosure/enclosure_test_plan.md` |
| DO-4 | Open | 2026-12-09 | White LED chromaticity through the tube | 4000 K bin has little margin to the COLREG green-side line; JLCPCB cannot select the bin | `design.json` `studies.stern_white_leds` |
| DO-5 | Open | 2026-12-09 | Bench checks on the first boards | Mode-change transient, cell insertion without USB, driver regulation at low cell voltage (DL-15), sense-resistor trim after measuring light output | `design.json` `open_decisions` |

## Shared studies (all designs)

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| CS-1 | Done | 2026-12-09 | Sidelight optics and enclosure for 1 nm | Green is easy; red is marginal at equal current. Shift current to red, add a weak vertical lens and a long centreline septum for the bow cut-off. Blocking issues are mechanical, not photometric | `common/enclosure/enclosure_optics_2026-12-09.md` |
| CS-2 | Done | 2026-12-09 | RowKraft beacon reverse-engineered from public photos | Resistor-driven LEDs from a 1000 mAh LiPo, USB-B charging, lid switch. Weaknesses: brightness falls through the run, no low-voltage cutoff or input protection, unsealed USB-B, green likely outside COLREG chromaticity. Commonest field failures: charge socket, then lid switch | `common/enclosure/rowkraft_nav_board_2026-12-09.md` |
| CS-3 | Open | 2026-12-09 | Measurements on a real RowKraft beacon | Tube, wall, board, intensity, runtime and charging, with a record sheet; uses an Opple Light Master III/4 | `common/enclosure/enclosure_test_plan.md` |
| CS-4 | Done | 2026-12-08 | Cylinder optics model and renders | `common/optics/sidelight_cylinder_model.py` gives per-design intensities; `common/render/` draws the light in its tube and on an eight | `common/optics/`, `common/render/` |

## Cost model

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| CM-1 | Done | 2026-12-09 | Landed-cost model with split boards | `report/cost_model.py` prices Option A and Option B per boat, including shipping, tariff and tax, against RowKraft. Nav and stern boards are derived from the combined board by removing parts (`cost.derived_from` in each `board.json`) | commit 5aa031f |
| CM-2 | Fixed | 2026-12-09 | Feeder-loading fee misread | The fee is $1.55 per part number loaded on a feeder, Basic or Extended. Preliminary feeder counts: 31 combined, 28 nav, 26 stern | commit 2d97034 |
| CM-3 | Done | 2026-12-09 | 18650 cell price | NCR18650GA at $3.94 from Li-ion Wholesale (shipping about $9 + $0.035 a cell); 18650 Battery Store as fallback at $4.50–5.99 | commit 55db102 |
| CM-4 | Done | 2026-12-09 | Results, delivered cost per boat at 10 boats | Preliminary: A $87.16, B $91.37. d18650: A $79.96, B $87.41. RowKraft pair about $76.86 | `report/cost_model.py`, design sections |
| CM-5 | Done | 2026-12-09 | Results, crossovers | Preliminary: B beats A from about 13 boats and RowKraft from about 15. d18650: A beats RowKraft from about 12 boats, B from about 13; B beats A from about 17 | design sections |
| CM-6 | Open | 2026-12-09 | Tariff rate | 37.5 % assumed (HTS 8531.90.30.00); the largest cost uncertainty | `designs/preliminary/report/section.md` |

## Before ordering

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| BO-1 | Open | 2026-12-09 | Preliminary board | Re-quote with current files (PR-F1), check JLCPCB rotations (PR-M1), send the red-LED assembly note (PR-S9), decide the revision (PR-F8), give JLCPCB a customs description | `designs/preliminary/review/design_review_2026-12-08.md` |
| BO-2 | Open | 2026-12-09 | d18650 board | Settle the cell (DO-1, DO-2), answer the mask-bridge question (DF-4), ask for the four in-pad vias to be tented or plugged (DL-9), re-check rotations if the CPL is re-exported | this file |
| BO-3 | Open | 2026-12-09 | First boards, either design | Measure the turn-on dip at TP1, light output in the real tube, and runtime | PR-S3, PR-M3, DO-3 |
