---
doc: design-reviews-summary
scope: d18650
updated: 2026-12-10
human_version: "d18650 Design Review Summary.pdf"
generator: "python report/review_summary.py"
---

# d18650 design: reviews and optimizations

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../../../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`.
<!-- /agent-only -->

## Design

| Design | Folder | Summary | State on 2026-12-10 |
| --- | --- | --- | --- |
| d18650 | `designs/d18650/` | One 18650 cell in a holder, IP2312U 1.5 A charger, XB5352A protector. 12 red at 111 mA and 3 green at 66 mA (2 nm sidelights), 8 white at 105 mA. Green and white share one driver. A jumper sets nav or stern; an 8 hour jumper dims the light for boats under 12 m | Combined board placed, routed, reviewed, quoted at JLCPCB; CPL rotations verified. Nav and stern boards are priced as the combined board with parts removed |

## Architecture decisions

Basis: `designs/d18650/design.json` (`power`, `drivers`, `studies`, `cost_review`, `protection_single_chip`, `buttons`).

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DA-1 | Decided | 2026-12-08 | Cell | One 18650 in a MYOUNG BH-18650-B1BA002 holder (BT1) on the green face; reference cell NCR18650GA (3300 mAh rated). Fits the 55 mm bore with 1.2–1.5 mm clearance | `design.json` `studies.cell_position` |
| DA-2 | Decided | 2026-12-08 | Charger | IP2312U synchronous buck at 1.5 A replaces the TP4056 at 580 mA: 2.2–2.6 h to full; NTC on the holder stops charging below 0 °C and above about 45 °C (about 11 and 48 °C since DA-19) | `design.json` `power.charger`, commit 97bdca8 |
| DA-3 | Decided | 2026-12-08 | Cell protection | XB5352A single chip replaces DW01A + S8205A + resistor: same thresholds and about 3 A overcurrent, fewer parts | `design.json` `protection_single_chip`, commit 029b238 |
| DA-4 | Decided | 2026-12-08 | Recharging a tripped pack | R26 VBAT–BAT_RAW kept (from PR-M2); 100 kΩ since 2026-12-09 (DA-14), 47 kΩ before. Accepted that a newly inserted cell may need one charger connection before the light works | `design.json` `protection_jump_start` |
| DA-5 | Decided | 2026-12-08 | Sidelights sized for 2 nm (eights are 12–20 m) | 12 red S2-2835SRTA-150mA in two strings at 111 mA total; 3 green OSRAM LV CRBP.01 at 78 mA (66 mA since DA-21). Worst case then about 4.4 cd red and 4.7 cd green dead ahead (minimum 4.3 cd); remodelled warm, DO-3 | `design.json` `studies.sidelight_2nm`, `drivers` |
| DA-6 | Decided | 2026-12-08 | Drivers | One TPS61165 per colour kept over multichannel drivers (shared-boost losses, 30 mA sink limits, cost). Then green and white share U4, since nav and stern are never on together | `design.json` `studies.multichannel_drivers`, `studies.shared_white_driver` |
| DA-7 | Done | 2026-12-08 | Stern runtime and intensity | White raised to 129 mA (R9 + Q1 in stern) for about 6 h on the reference cell, about 18 cd dead astern worst case. Lowered to 117 mA on 2026-12-09 (DA-14) and 105 mA on 2026-12-10 (DA-21) | commit 7cbaa66 |
| DA-8 | Done | 2026-12-08 | Mode change while on (shared driver) | Simulated stern-to-nav swap: green peak 0.76 A typical, 0.94 A worst for about 20 µs; FB pin 2.26 V max. Inside ratings, so no gate resistors added. C5/C8 raised to 2.2 µF | `designs/d18650/sim/README.md`, commit 7121b63 |
| DA-9 | Done | 2026-12-08 | Cost review | R14/R15 to Basic 5.1 Ω (2.2 and 10 Ω since the red LED change); two logic chips merged into one 74HC14; D36/D37, C16/C17 and a decoupling cap removed | `design.json` `cost_review` |
| DA-10 | Decided | 2026-12-08 | Cost cuts rejected | Kept sealed IP67 switches (tube not sealed), both USB-C ports, and two single flip-flops (a dual 74HC74 saves only about $0.34 a board) | `design.json` `cost_review`, `buttons` |
| DA-11 | Done | 2026-12-08 | Indicators | Charge LEDs D31 (red, charging) and D32 (green, full) as 3528 parts, stacked between SW1 and J2; red wrong-polarity LED D33 | commits 46f7e34, dce7215 |
| DA-12 | Done | 2026-12-09 | Part numbers merged | Three JLCPCB part numbers gone, $4.65 of feeder fees per order: C4/C7 4.7 µF → 10 µF (C1/C2/C23 line), C14 1 µF → 2.2 µF 50 V (C5/C8 line), R6/R7 100 Ω → 470 Ω (R8's line). D32 (full) keeps about 85 % of its brightness, about 16 mA, from R7 with R36–R38 in parallel (4 × 470 Ω); D31 is still set by the IP2312U pin limit. 41 part numbers on the combined board; re-quoted 2026-12-09 4:30 pm at $276.53 (DF-3) | `design.json` `changed_after_quote`, `power.indicators` |
| DA-14 | Done | 2026-12-09 | Low-risk cost changes (10-board cost review) | R9 3.9 → 5.1 Ω (R16/R17 line): stern 129 → 117 mA, about 6.7 h, about 15 cd dead astern worst case (4.3 cd needed); worst-case parts now hold full white current to a 3.1 V cell. R20, R21, R25, R26 47 → 100 kΩ (R5 line): button debounce and Q6 soft start about 4.7 → 10 ms; R26 still recovers a tripped pack above about 53 kΩ (`designs/preliminary/sim/revpol.py`). C5, C8, C14 X7R Extended → X5R Basic (C377773), same 2.2 µF 50 V 0805. 41 → 39 part numbers, about $5 less per 10-board order. Snubber caps C25/C26 kept. `sim/drivers.py`, `sim/swap.py` and `sim/paths.py` rerun | `sim/README.md`, `design.json` changed_after_quote |
| DA-13 | Decided | 2026-12-09 | Q4/Q5 to AO3400A rejected | Would drop the AO3422 line, but the stern-to-nav swap then puts up to 3.2 V on FB (3.0 V maximum) unless 100 kΩ gate resistors are added to both; with them, green peak 0.69 A and FB 1.76 V worst case. Kept the AO3422 (user decision) | `sim/swap.py`, `cases_swap_ao3400a.json` |
| DA-15 | Fixed | 2026-12-09 | Raw cell voltage on about 100 mm of signal track (schematic review) | The protector U2 sits on the low side, so a fault between BAT_RAW and BAT_N bypasses it. R8 (470 Ω, U2 supply) moved to the cell + end and R11 (1 kΩ, wrong-polarity LED) to the cell − end, so the long runs are limited to about 9 mA and 4 mA. No fuse (user decision); a short at the cell or holder contacts stays unprotected | `design.json` `power.cell_protection`, `power.indicators` |
| DA-16 | Fixed | 2026-12-09 | Unused USB port's VBUS floats up through D28/D29 leakage (schematic review) | R39 and R40, 5.1 kΩ from VBUS_J1 and VBUS_J2 to GND, on the R1–R4 line | `design.json` `power.usb_inputs` |
| DA-17 | Fixed | 2026-12-09 | Weak and slow resets (schematic review) | R23 1 MΩ → 100 kΩ, so about 1 µA of leakage no longer matters; costs about 30 µA below a 3.0 V cell. PWR_CLR and NCLR now reach U6 and U8 through the four spare gates of U5, since the 74LVC1G74 wants edges faster than 10 ns/V. The preliminary design still has the 1 MΩ and the slow edges | `design.json` `drivers.control` |
| DA-18 | Fixed | 2026-12-09 | Reversed cell with USB connected (design review) | With USB in, VBAT held Q3 and Q2 on whatever the cell's polarity, and U2's VM pin saw about −8.4 V (rated −6 V) straight from the charger. Q3's source moved from GND to WRONG_POL_A, so a reversed cell always turns Q2 off. R41 (5.1 kΩ) in series with D36 (DSK16 Schottky), from BAT_N to GND, then holds VM near −0.5 V; without them it would read −6.3 to −8.4 V through R26 and, for about a second, C14 through R24. D36 blocks the other way, so U2's cutoff still holds (4 µA from the cell, assuming 1 µA of diode leakage: check on the first board). A 100 kΩ from BAT_N to GND was simulated and rejected: VM stays below −6 V for 0.6–0.9 s, and the cell loses 16 µA instead of 3 µA after the protector cuts off. A cell below Q3's threshold (0.65–1.45 V) no longer recharges; one tripped at 2.4 V still does | `sim/revpol.py`, `design.json` `power.reverse_polarity` |
| DA-19 | Fixed | 2026-12-09 | Charging allowed down to 0 °C (design review) | The NCR18650GA is rated for charging at 10–45 °C. R31 82 → 100 kΩ: no charge below about 11 °C, half current from 45 °C, stop at 48 °C, at the thermistor (calculated). TH1 may read warmer than the cell; measure on the first board | `design.json` `power.charger` |
| DA-20 | Fixed | 2026-12-09 | A knock that breaks the cell contact for 1–2 ms switched the light off (design review) | R24 1 → 5.1 kΩ and C14 2.2 → 22 µF at U9's input: rides through about 20 ms at a 3.2 V cell and 80 ms at 4.1 V (calculated, less with C14's derating). The light also ignores SW1 for a few tenths of a second after a cell is fitted | `design.json` `drivers.control` |
| DA-21 | Done | 2026-12-10 | Red and green look equally bright at full brightness | R17 5.1 → 7.5 Ω: green 78 → 66 mA, so green is 1.26 times red in candela at 25 °C (was 1.51; 1.1–1.35 looks equal). Stern 117 → 105 mA, about 13 cd dead astern worst case (4.3 cd needed). Nav about 4.7 h, stern 7.5 h (user decision) | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DA-22 | Done | 2026-12-10 | 8 hour jumper | 3-pin header J3 (C5160786 right of SW2 at first; C917590 since DA-25), with a push-on cap: FULL (also its storage place) or 8 HR. Q9 and Q10 switch sense resistors R42, R43 (red) and R17 (green) from one net, R44 holds it at full with no cap; R14 5.1 Ω, R15 7.5 Ω. 8 HR: red / green / white 66 / 39 / 78 mA, nav about 8.4 h (7.8–8.6), 12–23 % dimmer to the eye, at least 1.1 cd: boats under 12 m only. FB pin 2.51 V worst on a mode change (3.0 V limit). Two new part numbers; about $0.60 a board delivered. Chosen over solder bridges; no IP68 latching switch for the board was found | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DA-23 | Done | 2026-12-10 | Cheaper transistors and capacitors | Q1, Q3, Q7–Q10 to the UMW AO3400A (C347475): at 2.5 V on the gate 48 mΩ maximum, the same as the AOS part. C14, C21, C22, C24 to the 16 V CL21A226MOQNNNE (C98190): keeps about 13 µF at 3 V, 10 µF at 4.2 V and 8 µF at 5 V, about 20 % less than the 25 V part; a broken cell contact is still ridden through for about 10 ms at a 3.2 V cell (calculated; 1–2 ms needed). Samsung lists both as not for new designs. About $0.62 a board delivered. No part moved. Q2 and Q6 stay AOS AO3401A: the UMW one is 120 mΩ against 85 mΩ, which costs about 1 % of nav runtime and 5–7 % of the red light at a 3.0–3.2 V cell in the worst case, to save $0.17 | `bom.csv`, `sim/results_drivers_umw_pfet.json`, cost review 2026-12-10 |
| DA-24 | Done | 2026-12-10 | D31 and D33 use the sidelight red LED | TOGIALED 3528 (C440441) to C2827313 on the 2835 footprint, one part number fewer (39). Same 5 V reverse rating and 10 µA leakage limit; light about the same at 2–5 mA (estimate, check on the first boards). Places, resistors and tracks unchanged; pin 1 is still the cathode. About $0.32 a board delivered at 10 boards, $0.12 at 100 | `bom.csv`, `cpl.csv`, DO-13 |
| DA-25 | Done | 2026-12-10 | Mode jumper instead of the mode switch | J4, a 3-pin 2.0 mm right-angle header (XKB X4611WRS-03I-C40D28, C917590) where SW2 was, replaces SW2, the flip-flop U8, C12, C20 and R22. Cap on STERN = stern; on NAV (storage) or no cap = nav. U5B and U5C make STERN_EN and NAV_EN, U5D is spare. J3 changed to the same header, to its right. Pin 1 of J4 is on VBAT and of J3 on VLED, so the cap holds each setting (DO-14). The board in stern draws 0.04 mA more (R21). Combined boards are prototypes that stay at one end of the boat, so the mode is set once (user decision). 124 parts, 39 part numbers; about $1.07 a board delivered. Mode changes while on stay within the ratings with U5's weaker drive | `design.json` `drivers.mode_jumper`, `sim/README.md` |

## Layout, routing and power-path reviews

Reviews: `designs/d18650/review/routing_2026-12-09.md`, `designs/d18650/review/power_paths_2026-12-09.md`. Final state: ERC 0, DRC 0 errors, 0 unconnected, schematic parity clean; 195 vias since the mode jumper (DA-25, DO-14).

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DL-1 | Done | 2026-12-09 | Placement optimization | Each functional group re-placed around its hub IC by simulated annealing (switch nodes weighted ×30). In-group ratsnest 798 → 601 mm; switch-node pad spacing 2.2–3.8 mm | `design.json` `manufacturing.placement`, commit f9d1f47 |
| DL-2 | Done | 2026-12-09 | Routing | Freerouting group by group, then between groups; widths: power 0.8 mm, LED and GND 0.6 mm, signal 0.3 mm; GND pours on both layers with solid pad connections | `routing_2026-12-09.md`, commit f50c0e4 |
| DL-3 | Done | 2026-12-09 | Boost output loops (EMI) | C5 and C8 moved beside the boost diodes before routing: red loop 21.4 → 8.9 mm, green/white 19.6 → 10.0 mm, no vias. Simulated switch-node ringing moved from 210–215 MHz to 250–330 MHz, clear of marine VHF (156–162 MHz); overshoot down 4–7 V | `routing_2026-12-09.md`, `designs/d18650/sim/ringing.py` |
| DL-4 | Done | 2026-12-09 | RC snubbers | Fitted 10 Ω + 220 pF on each switch node: R34/C25 on U3 (B.Cu below L1), R35/C26 on U4 (F.Cu). As routed they damp the ringing tail (3.6 → 0.9–1.1 V) but not the first spike; about 45 mW each. Mark them do-not-populate to leave them out | `routing_2026-12-09.md`, `sim/ringing.py` |
| DL-5 | Fixed | 2026-12-09 | Single vias on power layer changes | Vias added in two rounds to at most 0.25 A per via in nav and 0.5 A while charging | `power_paths_2026-12-09.md` |
| DL-6 | Fixed | 2026-12-09 | BAT_N via group at U2 overloaded (0.92 A per via charging) | BAT_N re-routed on F.Cu under U2, with no vias on its current path | `power_paths_2026-12-09.md` |
| DL-7 | Fixed | 2026-12-09 | VLED necked to 0.3 mm by the router | Widened to 0.5/0.8 mm; heating +6.1 → +1.2 °C | `power_paths_2026-12-09.md` |
| DL-8 | Fixed | 2026-12-09 | Vias inside SMD pads (solder wicking) | 35 of 45 moved beside their pads, 1 removed; 4 kept on purpose in BT1's large pad | `power_paths_2026-12-09.md` |
| DL-9 | Fixed | 2026-12-09 | Vias in pads | U4.4, R20.1, J2.B5 and R25.1 vias moved off their pads, and the R8.1 via (hole 0.08 mm into the mask opening) moved 0.23 mm. COMP_GW rerouted round the new U4.4 via; PWR_BTN dropped 0.9 mm below the new R20.1 via. 41 duplicate or redundant track segments removed. DRC 0 errors, 0 unconnected. Vias left on purpose in BT1.1 (holder pad, soldered) and TP2 | `designs/d18650/review/power_paths_2026-12-09.md` |
| DL-10 | Done | 2026-12-09 | Red string balance | RED1_K re-routed 103 → 43 mm (6 → 4 vias), RED2_K 44 → 39 mm; both strings now 0.12 Ω of copper | commit 39a0718 |
| DL-11 | Done | 2026-12-09 | Router leftovers | Duplicate and overshooting segments removed (34 out, 23 in, 28 mm less track) | commit 4a989a4 |
| DL-12 | Done | 2026-12-09 | Track corners and joints | 51 corners on ≥0.6 mm tracks rounded (2.5 mm radius); 317 teardrops on pads and vias | commits c464448, 012ceb2 |
| DL-13 | Done | 2026-12-09 | Fiducials and test pads | FID1–FID3 on F.Cu, FID4–FID6 on B.Cu; TP1 VBAT, TP2 VLED, TP3 VBUS, TP4 GND on B.Cu | commit c464448 |
| DL-14 | Done | 2026-12-09 | IR drop, heating and GND return | All copper drops small against the cell; GND return within 3 mV; LED current error from GND offset under 0.6 % | `power_paths_2026-12-09.md` |
| DL-15 | Decided | 2026-12-09 | Driver input below rated range at cutoff | Keep the 3.0 V cutoff (SSP61CN3002MR). Typical parts hold full LED current to the cutoff (simulated, `sim/drivers.py`); with every limit stacked, red dims below a 3.2 V cell, to 78 % at 3.0 V (about the last 12 min of nav), and white below 3.1 V, to 90 % at 117 mA, with the snubbers fitted. Raising the cutoff would cost about 4.5 % (3.2 V) or 8 % (3.3 V) of runtime. Check regulation at 3.0-3.3 V on the first boards (DO-5) | `designs/d18650/review/power_paths_2026-12-09.md`, `designs/d18650/sim/README.md` |
| DL-16 | Done | 2026-12-10 | Heat around the LEDs | LED tracks ringed the area, so the GND pour was dropped there. 40 GND vias added and part of `DW_VCC` (B.Cu) moved 0.8 mm; the pour now fills on both faces. Red chips 80 → 71 °C at 25 °C in still air, about 8 % more light. DRC clean | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DL-17 | Done | 2026-12-10 | 8 hour jumper: edge zone and tube wall | First placement put J3, R44 and Q10 up to 3.3 mm into the 4 mm zone at the front and rear edges (courtyards must stay in x 4.8–51.8). SW2 moved 0.9 mm toward the front, J3 to (48.33, 15.4), Q10 to x 6.55, R44 to (33.6, 52.5); all now clear. J3 with a 6.0 mm open cap stands 9.2 mm high and clears a 55 mm bore by about 4.0 mm (calculated; bore not measured). Since DA-25 J3 and J4 lie flat (about 2 mm high) at (46, 18) and (32.3, 18), courtyards x 29.0–49.3, so the wall and SW2 no longer matter. R36 and R39 (1.0 and 0.7 mm) were already inside the zone. DRC does not check this zone | `designs/d18650/design.json`, subagent check |

## Fabrication and assembly

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DF-1 | Fixed | 2026-12-09 | BT1 rotation in JLCPCB's CPL | JLCPCB's holder model is 90° off KiCad's footprint; BT1 set to 0° | commit b339a66 |
| DF-2 | Fixed | 2026-12-09 | 17 more parts wrong in JLCPCB's placement preview | Turned 180°: D20–D23, U2 (top); Q1–Q4, Q6, U9, U6, D28, D31, D32, D35 (bottom). U1 and U5 set to 0°. White-LED polarity confirmed from the OSRAM datasheet (large pad = cathode). A re-upload showed every pin-1 or "+" mark on the right pad | `designs/d18650/combined/fab/jlcpcb/quote.md`, commit ff08b43 |
| DF-3 | Done | 2026-12-09 | JLCPCB quote | 10 combined boards, white mask, black silk, lead-free HASL, assembly on both sides: $278.52 before shipping; re-quoted after the DL-9/DF-4/DO-4 changes at $278.79 ($27.88 a board, +$0.27 for the 3000 K LEDs), and at 4:30 pm after the snubbers and the part-number merge at $276.53 ($27.65 a board). Re-quoted on 2026-12-10 with everything since (122 parts, 38 part numbers) at $269.93 ($26.99 a board); R39–R41, D36, R8, R11 and R7/R36–R38 checked in the placement preview, all right | `designs/d18650/combined/fab/jlcpcb/quote.md` |
| DF-4 | Fixed | 2026-12-09 | Fine-pitch mask bridges with white mask | U6/U8 (VSSOP-8) solder-mask expansion set to 0 on the footprints, giving 0.15 mm dams (JLCPCB white-mask minimum 0.13 mm). The committed gerbers already plotted these openings at pad size, so the mask layer is unchanged; the setting makes it explicit. J1/J2 dams are 0.20 mm. PCBWay still asked for a gang opening on the preliminary board (PX-13), so expect the question there | `designs/preliminary/review/pcbway_mask_bridge_2026-12-09.md` |
| DF-5 | Decided | 2026-12-08 | BOM source | BOM built from the schematic; footprint fields synced once with KiCad's Update PCB from Schematic (fields only) | `design.json` `manufacturing.bom_source` |

## Open questions

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| DO-1 | Open | 2026-12-10 | Nav runtime misses the 6 h target at full brightness | About 4.7 h (4.4–4.9) on the chosen NCR18650GA (DO-2) at 2 nm; 6 h needs about 14.8 Wh at 2.5 W; the cell gives about 11.6 Wh and no 18650 reaches it. Boats under 12 m get about 8.4 h with the jumper (DA-22); longer boats need a bigger cell format. Stern mode about 7.5 h | `design.json` `key_figures`, `open_decisions` |
| DO-2 | Decided | 2026-12-09 | Cell choice, holder fit, and whether cells ship installed | Panasonic/Sanyo NCR18650GA, unprotected flat top, 65 mm: fits the 68.9 mm holder (69–70 mm protected cells would be tight). The boards ship without cells; the cells are fitted after delivery. Confirm the holder's inside length with a sample cell on the bench | `design.json` `open_decisions` |
| DO-3 | Open | 2026-12-10 | Tube wall transmission | Decides whether 2 nm is met dead ahead. Red, dimmest grade, 25 °C: 3.61 cd at the reference wall (75 %, forward scattering), 1.85 cd at the clearest, 4.4–7.1 cd if fully diffusing (35–75 %). 1 nm is met at every 75 % wall, also at 43 °C (110 °F) and with the 8 hour jumper. Measure a real tube | `common/enclosure/enclosure_test_plan.md`, `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DO-4 | Decided | 2026-12-09 | White LED chromaticity through the tube | D20–D27 changed from 4000 K (C5220767, margin 0.0012 to the COLREG green-side line) to 3000 K C5220765 (margin 0.0074; same series, footprint and 150 mA rating; may reach about 2870 K). Its lowest brightness group is 64 lm at 150 mA against 68 lm (datasheet v1.8; typical unchanged), so the worst case dead astern falls from about 18 cd to about 17 cd, still about 4 times the 4.3 cd needed. The 3500 K C5210949 was rejected: JTLMS1 series rated 60 mA, below the 65 mA per string. Colour through the tube still to check on the first boards | `design.json` `studies.stern_white_leds` |
| DO-5 | Open | 2026-12-10 | Bench checks on the first boards | Mode-change transient (moving the J4 cap with the light on, J3 in both positions), current and run time with the 8 hour jumper, cell insertion without USB, driver regulation at low cell voltage (DL-15), sense-resistor trim after measuring light output, cell, TH1 and red LED temperatures in the closed tube | `design.json` `open_decisions` |
| DO-6 | Superseded | 2026-12-10 | Solder bridges for 1 nm and 1.5 nm nav | Two copper bridges a colour and five more resistors, shipped at 2 nm: red / green 118 / 70, 79 / 50 and 40 / 30 mA. Green stays at about 1.2–1.3 times red in candela at 25 °C, so both sides look equally bright at every setting (estimate; the first study's three bridges gave 1.47, 0.96 and 1.71). Runtime about 4.4, 6.7 and 13 h; stern 109 mA at every setting. Lower settings are for boats under 12 m only; 1 nm falls short at the clearest wall. A first version was put on the board and taken off again on 2026-12-10 (user decision). Replaced by the 8 hour jumper (DA-22) | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DO-7 | Done | 2026-12-10 | Charging in warm weather | The USB-C sockets are inside the tube, so charging needs the enclosure open (user). In open air: full rate up to about 33 °C (91 °F), none above about 43 °C (109 °F); at 25 °C the cell stays at about 33 °C. No board change needed. Heat while charging is not a concern, because the enclosure is open (user decision) | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DO-8 | Decided | 2026-12-10 | Cell temperature on a 43 °C (110 °F) night | Hottest night lowered from 120 to 110 °F and the target set to the cell's own limit, 60 °C in use, instead of 50 °C (user decisions). Cell about 56 °C in nav (54–61), 51 °C in stern and with the 8 hour jumper; nav passes 60 °C above about 47 °C (117 °F) outside. No board change. Similar cells started to heat themselves only at 132 °C (Sandia). Store the light cool and half charged; measure the cell on the first board (DO-5) | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DO-9 | Decided | 2026-12-10 | Thermistor to keep red and green matched over temperature | One more of the charger's thermistor (C49247664) in the green driver's feedback holds green at 1.24–1.27 times red from 30 to 110 °F, at all three range settings; fixed currents drift from about 1.06 to 1.5. Dims green on hot nights (below 4.3 cd at the reference wall above about 90 °F). Not used: the drift left after DA-21 is only about ±8 % to the eye (user decision) | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DO-10 | Decided | 2026-12-10 | One trimmer to dim both sides | Pulses both drivers' CTRL pins through a solder bridge; needs the DO-9 thermistor. About $13–17 for 10 boards. Not used (user decision): no marked settings, and a fault could turn both sidelights off. The 8 hour jumper does the job (DA-22) |
| DO-11 | Open | 2026-12-10 | Certification at temperature | US rules give no air temperature for the brightness test. ISO 19009:2015, and reportedly ABYC C-5 (accepted by the USCG in June 2025, not read), ask for full brightness from −25 to +30 °C, after 1 and 120 minutes, and may count light in use as 80 % of the lab figure (1.1 cd for 1 nm, 5.4 cd for 2 nm). Ask a lab for its temperatures, run times and battery voltages | `designs/d18650/review/heat_and_brightness_2026-12-10.md` | `designs/d18650/review/heat_and_brightness_2026-12-10.md` |
| DO-12 | Open | 2026-12-10 | Shorter sealed switch for SW1, Alps SKRAAME010 (C139788) | Fits the present pads: same pin spacing and circuit, pads within 0.05 mm. IP67, rated down to 10 µA, where the KSC641's minimum is 1 mA and the board passes about 40 µA. 5.1 mm tall against 7.7 mm, 2.0 N against 3.4 N, 100,000 presses against 300,000. About $0.46 a board now that SW2 is gone (DA-25). The 7.5 mm TS017A (C22381760) is cheaper but needs longer pads, and its drawing gives no life or temperature range | cost review 2026-12-10 |
| DO-13 | Done | 2026-12-10 | D31 and D33 as the sidelight red (C2827313) | Adopted: DA-24 | cost review 2026-12-10 |
| DO-14 | Fixed | 2026-12-10 | Water across the jumper pins | Pin 1 of J4 connected to VBAT and of J3 to VLED, so the cap holds the signal (user decision). As first drawn, pin 1 was unconnected and only R21 and R44 (100 kΩ) held the NAV and FULL settings. Salt water bridging pins 2 and 3 (about 1 kΩ for a 0.1 mm film, estimate) could then turn a nav light into a stern light, or dim it to the 8 hour level; lake water (about 75 kΩ) is borderline. With no cap fitted that still applies, so keep the caps on. Four more vias | DA-25, `design.json` `drivers.mode_jumper` |

## Before ordering

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| BO-2 | Open | 2026-12-10 | d18650 board | Get a new JLCPCB quote for the changes since the last one (DA-22 to DA-25) and check J3 and J4 (pins toward the top edge), Q9, Q10, D31 and D33 in the placement preview; buy jumper caps (2.0 mm, such as C5664, two per board) and fit them by hand; accept or resolve the nav runtime (DO-1); buy the NCR18650GA cells separately (DO-2); re-check rotations if the CPL is re-exported. Re-quoted 2026-12-09 4:30 pm with the added and merged parts (DL-4, DA-12) | this file |

## Appendix: work done on this design

<!-- agent-only -->
A record of what has been done, not a list of findings: add a line when a simulation is run or rerun, a study is made, or the design changes. Findings and decisions still go in the record tables above, and a line here may name their ID.
<!-- /agent-only -->

### Simulations

ngspice transients through KiCad 10's `ngspice.dll`, and DC network solves in Python, run from `designs/d18650/sim/` (see its README for commands and model limits).

| Script and cases | What it checks | Main result | Last run |
| --- | --- | --- | --- |
| `drivers.py`, `cases_drv.json` → `results_drivers.json` | Both TPS61165 drivers against cell voltage with the real supply path, typical and stacked worst-case parts | Typical: every string at full current down to a 2.8 V cell. Worst case: red at full current to 3.2 V and 79 % at the 3.0 V cutoff; white 99 % there, green unaffected (DL-15) | 2026-12-10, at 111 / 66 / 105 mA and with the 8 hour jumper |
| `swap.py`, `cases_swap.json`, `cases_swap_c22.json`, `cases_swap_8h.json` | Changing mode while on, on the shared green/white driver U4: output-capacitor discharge into the green string, FB pin voltage, gate resistors on Q4/Q5 | Green peak 0.67 A typical, 0.82 A worst for about 25 µs; FB at most 2.33 V, or 2.51 V with the 8 hour jumper. Inside the ratings, so no gate resistors (DA-8, DA-22) | 2026-12-10, with R17 7.5 Ω (105 mA stern) and the 8 hour jumper |
| `swap.py`, `cases_swap_ao3400a.json` | The same mode change with AO3400A for Q4/Q5, with and without gate resistors | Worst case 1.33 A green and 3.2 V on FB (over the 3.0 V maximum) without gate resistors; 0.69 A and 1.76 V with 100 kΩ on both. AO3422 kept (DA-13) | 2026-12-09, as above |
| `ringing.py` → `results_ringing.json` | Switch-node ringing of U3/U4 at turn-off with the routed boost output-loop inductance | 250–330 MHz, clear of marine VHF; peaks 13.8–19.4 V against the 40 V switch rating (DL-3) | 2026-12-09 (f50c0e4) |
| `paths_dump.py` (KiCad Python, reads the board) and `paths.py` → `results_paths.json` | DC network solve of the routed copper: drops, heating, via currents, inductance, GND return on a 0.2 mm grid | Driver input 2.77 V (nav) and 2.84 V (stern) at a 3.0 V cell; every power via at most 0.25 A in nav and 0.5 A charging; LED current error from GND offset under 0.6 % (DL-5 to DL-8, DL-14, DL-15) | 2026-12-10, with the 8 hour jumper's copper and 111 / 66 / 105 mA |
| `revpol.py` | Reverse-polarity switch, protector and USB in either order of connection, with Q3's source at GND and at WRONG_POL_A, and with and without R41 and D36 | Reversed cell with USB: Q2 on and VM −8.4 V before; Q2 off now, and R41 with D36 holds VM near −0.5 V after a spike under 0.1 ms (DA-18). 100 kΩ from BAT_N to GND rejected. Normal use and a tripped 2.3 V cell are unchanged | 2026-12-09 |
| `thermal_dump.py` (KiCad Python, reads the board) and `thermal.py` → `results_thermal.json` | Board, LED and cell temperatures in the closed tube in nav and stern, 0–43 °C outside, and while charging in open air; still air, wind, hot and cool cases | Nav at 25 / 43 °C: red chips 69 / 85 °C, cell 39 / 56 °C; charging in open air at the full rate up to about 33 °C, none above about 43 °C (DO-7, DO-8) | 2026-12-10 |
| `brightness.py` → `results_brightness.json` | Sidelight brightness of the laid-out board through 24 tube walls at the calculated chip temperature, with part-to-part variation | Red dead ahead 1.8–7.0 cd at 25 °C for 75 % walls, depending on how the wall scatters (DO-3) | 2026-12-10 |
| `range_levels.py` → `results_range_levels.json` | Red and green brightness, chip temperature and runtime at full brightness, with the 8 hour jumper and at the solder-bridge settings studied | Green over red dead ahead at 25 °C: 1.26 at full, 1.08 with the jumper (DA-21, DA-22) | 2026-12-10 |
| `match_ntc.py` → `results_match_ntc.json` | Green over red from 30 to 110 °F with a thermistor in the green driver's feedback | 1.24–1.27 at every range setting, against 1.06–1.50 with fixed currents (DO-9) | 2026-12-10 |

### Studies and analyses

Most of these are notes in `designs/d18650/design.json` (key in brackets).

| Study | Where | Result |
| --- | --- | --- |
| Cell position and holder fit in a 55 mm bore | `studies.cell_position` | BT1 at (41.22, 64): holder clears the wall by 1.48 mm, cell by about 1.0–1.5 mm |
| Sidelight LEDs for 1 nm, then 2 nm | `studies.sidelight_leds`, `studies.sidelight_2nm` | Sized for 2 nm with 10 % margin in the worst wall considered (DA-5) |
| Stern white LEDs: part, placement, runtime, intensity, chromaticity | `studies.stern_white_leds` | DURIS E 2835 (4000 K, then 3000 K from 2026-12-09, DO-4), about 15 cd dead astern worst case at 3000 K and 117 mA (17 cd at 129 mA, 18 cd at 4000 K); colour margin per bin (DO-4) |
| Multichannel driver against one TPS61165 per colour | `studies.multichannel_drivers` | Rejected: a shared boost wastes the voltage difference in the current sinks, about 25 % nav runtime (DA-6) |
| Green and white sharing one driver | `studies.shared_white_driver` | Adopted: green and white on U4, switched by Q4/Q5 (DA-6) |
| Charger for a 3000–3500 mAh cell | `studies.charger_18650`, `power.charger` | IP2312U buck at 1.5 A instead of the TP4056 at 580 mA (DA-2) |
| Runtime on the NCR18650GA | `studies.runtime_ncr18650ga`, `key_figures` | Nav 4.7 h (4.4–4.9), stern 7.5 h (7.1–7.9) at 105 mA; with the 8 hour jumper 8.4 h and about 10 h. Before DA-21 4.5 and 6.7 h, at a 3.0 V cutoff (DO-1) |
| Cutoff voltage against runtime | NCR18650GA energy curves traced from lygte-info.dk (2026-12-09) | Usable energy at nav current: 11.7 Wh to 3.0 V, 11.15 Wh to 3.2 V, 10.95 Wh to 3.25 V, 10.75 Wh to 3.3 V. A 3.3 V cutoff costs about 8 % (5–10 % with ±2 % tolerance): nav 4.15 h, stern about 6.2 h at 117 mA (DL-15) |
| Single-chip cell protector | `protection_single_chip` | XB5352A replaces DW01A + S8205A (DA-3) |
| Cost review of the schematic | `cost_review` | Basic-part swaps and removals done; three cuts rejected (DA-9, DA-10) |
| Early 18650 options with resistor drive | `studies.resistor_drive_runtime_h`, `studies.cost_vs_preliminary` | Superseded by the TPS61165 design |
| Production cost from the JLCPCB quote of 2026-12-10; cell price from two retailers | `combined/fab/jlcpcb/quote.md`, `report/cost_model.py` | At 10 boats A $75.98, B $85.44 per boat delivered, with the changes since the quote (DA-22 to DA-25) at estimated part prices (CM-3, CM-4) |
| JLCPCB placement-preview check of every polarised part | `combined/fab/jlcpcb/quote.md` | 18 rotations corrected in `cpl.csv` (DF-1, DF-2) |
| Heat, sidelight brightness, 8 hour jumper, solder-bridge levels, lab test temperatures | `designs/d18650/review/heat_and_brightness_2026-12-10.md` | DL-16, DA-21, DA-22, DO-3, DO-6 to DO-11 |
| Renders: light in its tube, on a racing eight | `report/section.md` "The light in its enclosure", "On a racing eight at night", `common/render/` | Built from the routed board |

### Design changes, in order

| Date | Change | Commits |
| --- | --- | --- |
| 2026-12-08 | Started from the preliminary combined board: 18650 holder, switches and USB-C sockets placed | 506c031, b65c6fa |
| 2026-12-08 | Sidelight LEDs added and spaced; red re-laid out to match the green height | 8e1ed99, 128aad6, 9095257, 9b15cb5 |
| 2026-12-08 | Protection, drivers and cutoff reworked (XB5352A, shared green/white driver, SSP61CN3002MR at the cell) | 029b238 |
| 2026-12-08 | Charger changed to IP2312U at 1.5 A | 97bdca8 |
| 2026-12-08 | Indicators changed to 3528 LEDs; charge and wrong-polarity indicators placed and stacked | 46f7e34, f4824c9, dce7215 |
| 2026-12-08 | Stern white raised to 129 mA; C5/C8 raised to 2.2 µF | 7cbaa66, 7121b63 |
| 2026-12-08 | Board fields synced from the schematic; fiducials and test pads excluded from the BOM; wavelength side labels | 8dea2ba, ae48098 |
| 2026-12-09 | Charger, mode and driver parts placed in groups, then optimised within groups by simulated annealing | cbcee99, f9d1f47, 4810faa |
| 2026-12-09 | Routed with Freerouting, power vias reworked, GND pours on both layers | f50c0e4 |
| 2026-12-09 | RED1_K and RED2_K rerouted | 39a0718 |
| 2026-12-09 | Teardrops; router leftovers tidied | 012ceb2, 4a989a4 |
| 2026-12-09 | Wide-track corners rounded; fiducials and test pads placed | c464448 |
| 2026-12-09 | JLCPCB quote; cost model; cell priced from two retailers | 04e9b9b, 65bc758 |
| 2026-12-09 | JLCPCB placement rotations corrected (BT1, then 17 more) | b339a66, ff08b43 |
| 2026-12-09 | Cutoff kept at 3.0 V (DL-15); in-pad vias moved and duplicate tracks removed (DL-9); U6/U8 mask expansion 0 (DF-4); white LEDs changed to 3000 K C5220765 (DO-4) | 7b8dc2d |
| 2026-12-09 | Re-quoted at $278.79; part values and BOM comments made descriptive; renders at 3000 K; 3000 K flux range recorded (DO-4) | dcd0146, 485e543 |
| 2026-12-09 | Cell chosen: NCR18650GA, unprotected, fitted after delivery (DO-2) | `designs/d18650/design.json` `battery` |
| 2026-12-09 | RC snubbers R34/C25 (U3) and R35/C26 (U4) added (DL-4) | |
| 2026-12-09 | Part numbers merged: C4/C7 10 µF, C14 2.2 µF, R6/R7 470 Ω with R36–R38 added beside R7 in a row between D32 and Q8; 'Port' silk label moved right (DA-12) | |
| 2026-12-09 | Re-quoted at $276.53 (118 parts, 41 part numbers, every line cost read); cost model updated: A $79.83, B $87.13 per boat at 10 boats | `combined/fab/jlcpcb/quote.md` |
| 2026-12-09 | R7 and R36–R38 moved as a row toward the board edge (x 44.75–53.75); R38's reference placed like the others; 'Port' silk label centred; gerbers and the four cpl.csv rows updated; DRC clean | |
| 2026-12-09 | R9 5.1 Ω, R20/R21/R25/R26 100 kΩ, C5/C8/C14 X5R Basic (DA-14); TP1–TP4 labels turned upright on the port face; sims rerun | |
| 2026-12-09 | Schematic review fixes (DA-15 to DA-17): R8, R11 moved to the cell contacts, R39/R40 added, R23 100 kΩ, resets through U5C–U5F; those nets rerouted; gerbers, BOM and CPL updated; `sim/paths.py` rerun; ERC and DRC clean | |
| 2026-12-09 | Design review fixes (DA-18 to DA-20): Q3 source to WRONG_POL_A, R31 100 kΩ, R24 5.1 kΩ, C14 22 µF; Q3 rerouted (3 more vias); gerbers and BOM updated; `sim/paths.py` rerun, `sim/revpol.py` added; ERC and DRC clean | |
| 2026-12-09 | R41 and D36 added, BAT_N to GND (DA-18 closed); placed by R11 on the back, no new vias; gerbers, BOM and CPL updated; `sim/paths.py` and `sim/revpol.py` rerun; ERC and DRC clean | |
| 2026-12-10 | GND vias and pour around the LEDs, `DW_VCC` moved (DL-16); gerbers regenerated; `sim/paths.py` rerun | |
| 2026-12-10 | Re-quoted at $269.93; new and moved parts checked in JLCPCB's placement preview; cost model updated: A $78.59, B $85.56 per boat at 10 boats | `combined/fab/jlcpcb/quote.md` |
| 2026-12-10 | R17 7.5 Ω for equal-looking sides (DA-21); 8 hour jumper J3 with Q9, Q10, R42–R44, R14 5.1 Ω, R15 7.5 Ω (DA-22); schematic, pictures, BOM and CPL updated; J3, R44 and Q10 moved out of the edge zone and SW2 0.9 mm left (DL-17); gerbers regenerated; ERC and DRC clean; heat, brightness, driver, mode-change and copper simulations rerun | |
| 2026-12-10 | Part numbers of Q1, Q3, Q7–Q10 and C14, C21, C22, C24 (DA-23); schematic, board fields, BOM and gerbers updated, costs recalculated; ERC and DRC clean | |
| 2026-12-10 | D31 and D33 to the 2835 sidelight red LED (DA-24); schematic, board, BOM, placement file, gerbers and costs updated; ERC and DRC clean | |
| 2026-12-10 | Mode switch replaced by jumper J4, J3 changed to the same 2.0 mm right-angle header (DA-25), pin 1 of both connected to the supply (DO-14); schematic, pictures, board, BOM, placement file, gerbers and costs updated; `sim/paths.py` rerun (no change that matters); ERC and DRC clean | |
