---
doc: design-reviews-summary
scope: powerOnly
updated: 2026-12-23
human_version: "powerOnly Design Review Summary.pdf"
generator: "python report/review_summary.py"
---

# powerOnly: reviews and optimizations

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../../../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`. This design's prefixes are `POR-` (review findings) and `POX-` (other work and open items).
<!-- /agent-only -->

## Design

| Design | Folder | Summary | State on 2026-12-19 |
| --- | --- | --- | --- |
| powerOnly | `designs/powerOnly/` | No LEDs: two unprotected 18650 cells in parallel in a Keystone 1049 holder, per-cell 2 A resettable fuse and XB5352A protector, IP5356M power-bank chip with a CH224A USB PD trigger for 12 V, output switch that closes above 10.6 V, SY6280 USB input limit, sealed IP67 push button (KSC641J) with MAX16054 latch, JST PH 2-pin socket for a bow light on the screw cap | `board` rev B (power-bank circuit) 2026-12-16 with fab files, renders and report section. ERC 0, DRC 0, parity 0. Green, lead-free HASL; quoted 2026-12-19 ($143.57 for 10 boards, Economic assembly). Not built, no outside review yet |

## Work and open items

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| POX-1 | Done | 2026-12-15 | Initial 12 V supply board drawn from `updatedSimple/bowstern_smt` | User request. Keeps the 55 × 109 mm outline and USB-C socket J2; adds dual-18650 Keystone 1049 holder (BT1), per-cell fuses/protectors (F1/F2, U2/U3), IP2312U charger (U1), TPS55340 12.13 V boost converter (U4) and JST PH output socket (J4). Power-bank chips (IP5356M, IP5328P, IP5306) ruled out because 12 V requires USB PD/QC negotiation or light-load shutoff applies | `designs/powerOnly/README.md`, 381f1fc, 9373f04, c399507 |
| POX-2 | Superseded | 2026-12-16 | Converter compensation tuned from simulation | Initial 2 kΩ / 100 nF left 18° worst-case phase margin; changed R12 to 1 kΩ and C13 to 220 nF (43° worst-case, 53° typical). Start-up 4.5 ms, peak inductor current 5.0 A (inside 5.5 A rating) | `designs/powerOnly/sim/README.md`, `designs/powerOnly/sim/boost.py`, 381f1fc |
| POX-3 | Done | 2026-12-15 | Sealed push button with latch and soft-start MOSFET; USB-B removed | User request: first replaced the lever switch with a sealed toggle and removed USB-B, moving J4 to the top centre (2d615c3); then replaced the toggle with an IP67 C&K KSC641J push button (SW1), MAX16054 latch (U5) and DMP2035U MOSFET (Q1) with R17/C19 soft start (2.2 A surge vs ~40 A plain switch; 7 µA off draw; starts off when cells are fitted). Gerbers, renders and report rebuilt | `designs/powerOnly/README.md`, 2d615c3, 668aad8, b0cea47 |
| POX-4 | Open | 2026-12-15 | Reversed cell beside a good cell | Keystone 1049 is not keyed; one reversed cell beside a good one puts about −8 V across its XB5352A protector (rated −6 V), with F1/F2 limiting follow-on current. Bench test before anyone else fits cells | `designs/powerOnly/README.md` |
| POX-5 | Open | 2026-12-16 | Locked after cells are fitted, light-load shutoff, unequal cells | Rev B: U1 is locked after cells are first fitted and after its 3.0 V shutoff until a charger is connected, and a protector may stay off too. It turns off when a light draws under about 60 mA for 16 s. It now cuts off cleanly when empty and protects against a shorted cable, by its datasheet. Cells 0.3 V apart exchange about 1.1 A (fit a matched pair within 0.1 V). Verify on bench | `designs/powerOnly/README.md`, `designs/powerOnly/sim/models.py` |
| POX-6 | Open | 2026-12-16 | The light on the cap: start-up surge, cap seal, cable life, alignment and tube fit | One light measured (about 3 W, 10-30 V); its start-up surge and its certification are unknown. Cap cable pass-through seal, twist slack (about 2 turns) and forward alignment on a screw cap are open; tube fit (about 23.3 mm cell reach against 28.15 mm bore radius) is calculated only | `designs/powerOnly/README.md`, `common/enclosure/cap_spring_pins_2026-12-15.md` |
| POX-7 | Open | 2026-12-16 | Moisture around SW1/U5 | U5's 63 kΩ pull-up means a wet path of about 10 kΩ from SW1's pad to ground acts as a press: conformally coat around SW1 and U5. The missing on-board power indicator is settled in rev B: the charge gauge D2-D5 is lit while the light is on, by the datasheet | `designs/powerOnly/README.md` |
| POX-8 | Open | 2026-12-19 | JLCPCB quote, `cpl.csv` preview check and radio noise | Quoted 2026-12-19 at $143.57 for 10 boards with Economic assembly, green mask and lead-free HASL, the chosen options ($142.17 on 2026-12-18 in white with leaded HASL; $183.56 on 2026-12-16 in white with Standard assembly and lead-free HASL). `cpl.csv` checked 2026-12-18 against JLCPCB's preview and library footprints: U1, U5, U6 and J4 were turned wrongly and J2 was 1.14 mm off; all five rows corrected and looked at again in the preview. Still open: radio noise from the 350 kHz converter along the cap cable | `designs/powerOnly/README.md`, `designs/powerOnly/board/fab/jlcpcb/cpl.csv` |
| POX-9 | Done | 2026-12-15 | 5.1 kohm resistor out of stock in the US | User request, after the same find on `updatedSimple/bowstern_smt` (UR-20, AG-187). R5, R6, R15 in `fab/bom.csv`: YAGEO RC0805FR-075K1L, none in cut tape at DigiKey, replaced by Stackpole RMCF0805FT5K10 (98,698 in stock), with Vishay CRCW08055K10FKEA as the alternate. Same value, tolerance, size and power rating; the JLCPCB list is unchanged | `designs/powerOnly/board/fab/bom.csv` |
| POX-10 | Done | 2026-12-16 | Charger and boost converter replaced by a power-bank chip with a USB PD trigger (rev B) | User request: work with plain bow lights and ones with their own converter. IP5356M (U1) charges and makes 12 V; a CH224A (U4) on the board asks for it; TLV431 and AO3401A (U7, Q1) pass it to J4 only above 10.6 V; SY6280 (U6) limits USB input to 1.3 A. The latch now switches the CC line through Q2. Replaces IP2312U, TPS55340 and DMP2035U; supersedes the ruling-out in POX-1 and the converter work in POX-2. Simulated without the PD messages; not built | `designs/powerOnly/README.md`, `designs/powerOnly/sim/power_path.py` |
| POX-11 | Open | 2026-12-16 | Bench test of the power-bank circuit | Not shown by simulation: U1 and U4 agreeing on 12 V, staying on for hours at 0.25 A, staying off after the second press, waking after cells are fitted (a charger is needed once), the input limit working with U1's own regulation, and what the suffix of IP5356M_LBZ_CB means | `designs/powerOnly/README.md` |
| POX-12 | Done | 2026-12-16 | Bow light measured (Amazon B07WSBFBH8) | Jim's measurements: 0.34 A at 9 V, 0.25 A at 12 V, 0.17 A at 18 V, 0.10 A at 30 V: about 3 W at any voltage, so it has its own converter; runs down to about 8 V. Calculated run time 6.9 h on two cells, 3.3 h on one. Certification unknown | `designs/powerOnly/README.md`, `designs/powerOnly/design.json` |
| POX-13 | Done | 2026-12-19 | Power button closer to the top edge, label under it | User request. SW1 moved 6.2 mm up, its courtyard now 1.2 mm from the top edge, and "POWER / PRESS: ON / OFF" moved from above it to below it. `/PWR_BTN` rerouted, two ground stitching vias replaced by one; nothing else changed. DRC 0, parity 0, ERC 0. `cpl.csv` row, gerbers, renders and report updated. Not quoted again: same parts and board size | `designs/powerOnly/board/kicad/powerOnly.kicad_pcb`, `designs/powerOnly/board/fab/jlcpcb/cpl.csv` |
| POX-14 | Done | 2026-12-21 | Capacitance of C6, C9 and C10 under DC bias, against U1's needs | Enough with the Samsung part (design, JLCPCB) and with the Murata equivalent (not yet built): 11.5 and 9.9 uF each at 4.2 V, typical. U1's datasheet states no minimum; its reference circuit has the same three 22 uF 16 V 0805. Calculated VBAT ripple at most 0.17 and 0.20 V peak to peak. Not measured | `designs/powerOnly/sim/README.md`, `designs/powerOnly/report/assembly.md` |
| POX-15 | Open | 2026-12-21 | 12 V switch: U7's cathode current is below the datasheet minimum | U7 (TLV431) gets about 54 uA of cathode current through R16 and R17 when it is on; the datasheet asks for up to 80 uA. Just below its threshold a real part also draws some current that the generated model leaves out (its header says so). Simulated on a scratch copy with 20 uA or more of such current assumed, Q1 turns partly on with 9 V on VBUS (J4 at 8.9 to 9.0 V); at 5 V J4 stays at 0 V and at 12 V it is unchanged in every case, so the light never sees the 5 V step. The board makes its own 12 V, so 9 V only arises when the supply sags. Proposed at the next change of the board: 10k (C17414, already in the parts list) from VBUS_PD to U7's cathode, which kept J4 at 0 V at 9 V even with 50 uA. Until then a bench check: sweep VBUS 5, 12, 9 V and read J4 | Full review, 2026-12-21; `designs/powerOnly/board/kicad/models/spice/powerOnly_parts_generated.lib` |
| POX-16 | Done | 2026-12-21 | Silkscreen tidied | User request, 2026-12-21. Printing only, by `board_apply.py` (b6abaec): no silkscreen findings before or after; 31 references and 13 labels moved so that they are off vias, pads and part bodies. Ink still crosses a via hole at 12 places (40 before), on "Austin Rowing Club", the two cell and charge labels on the battery face, C16 and C22, all readable. Parts, nets, copper, mask, `bom.csv` and `cpl.csv` unchanged, checked item by item and layer by layer in the gerbers. Gerbers and renders made again; not quoted again | Commit b6abaec; `common/fab/board_apply.py`; KiCad 10 DRC before and after |
| POX-17 | Fixed | 2026-12-23 | Gauge LEDs' direction in the assembly text | The assembly text said D2 and D4 face one way and D3 and D5 the other. On the board all four sit the same way round, cathode on pad 1 (`cpl.csv`: all four Top, 90); the tracks make the two back-to-back pairs. Text corrected 2026-12-23; a board built from the old sentence would have had two gauge LEDs reversed | `designs/powerOnly/report/assembly.md`, `designs/powerOnly/board/fab/jlcpcb/cpl.csv` |
| POX-18 | Fixed | 2026-12-23 | F1 and F2's maker in `fab/bom.csv` | `fab/bom.csv` named Bel Fuse 0ZCG0200AF2B as the maker's part beside LCSC C18198340, which is LUTE 1812L200/16GR. The row now names LUTE, with the Bel Fuse and Littelfuse parts as the DigiKey equivalents, as the assembly text has them. Corrected 2026-12-23 | `designs/powerOnly/board/fab/bom.csv` |
| POX-19 | Open | 2026-12-23 | Quote again before ordering | The quote of 2026-12-19 ($143.57 for 10 boards, Economic) was made with the gerbers of commit `2482788`. The files in `fab/jlcpcb/` are newer: SW1 moved 6.2 mm up (POX-13) and the silkscreen was tidied (POX-16), and they were stamped again on 2026-12-23 (`b201288`) after a correction to `fab/bom.csv`, with the board unchanged. Upload the present files and quote again before an order. Decide POX-15 first (a 10k from VBUS_PD to U7's cathode), since it adds a part to the board | `designs/powerOnly/board/fab/jlcpcb/quote.md` |

## Appendix: work done on this design

### Simulations

| Script | What it checks | Main result | Last run |
| --- | --- | --- | --- |
| `designs/powerOnly/sim/power_path.py` | Button, 5 V to 12 V hand-over, output switch, loads, charging and run time (`results_power_path.json`); PD messages not simulated | J4 stays at 0 V during the 5 V step, comes on once, 11.9–12.0 V; 0.58 A peak for a 3 W light; 0.8–1.45 A charge from 5.1–5.25 V; 6.9 h at 3 W on two cells (3.3 h on one) | 2026-12-16 |
| `designs/powerOnly/sim/inductor.py` | Peak and RMS current in L1 with the switching simulated (`results_inductor.json`); loop overshoot not simulated | Worst case 3.7 A peak with a 3 W light, 4.2 A at 0.4 A, 9.4 A in a 10 W light's surge, against 10 A saturation; a lasting overload could reach 14 A | 2026-12-21 |
| `designs/powerOnly/sim/models.py` | Part models against datasheet figures, unequal-cell equalization (`results_models.json`) | All 21 checks pass; 0.4 A at 0.1 V delta, 1.1 A at 0.3 V, trips protector at 0.9 V | 2026-12-16 |

### Studies

| Date | Study | Main result |
| --- | --- | --- |
| 2026-12-21 | C6, C9, C10 under DC bias, makers' curves; ripple by hand (`designs/powerOnly/sim/README.md`) | Enough with either part (POX-14) |
| 2026-12-21 | Full review; U7's cathode current simulated in a scratch netlist of the 12 V switch with the models of `designs/powerOnly/sim/models.py` | POX-15 the only new finding; ERC and DRC 0. Quote again with the current gerbers before an order |

### Design changes

| Date | Change | Commits |
| --- | --- | --- |
| 2026-12-15 | Initial 12 V supply board drawn from `updatedSimple/bowstern_smt`, simulations, gerbers, renders and report section; battery pour at switch widened from 0.8 to 2 mm; cell warning moved clear of switch tab | 381f1fc, 9373f04, 284d2eb, 3105b50, c399507, 8f5e745 |
| 2026-12-15 | USB-B removed, 12 V socket J4 moved to top centre, lever switch replaced by sealed toggle; gerbers, renders and report rebuilt | 2d615c3, 9ddc2dd |
| 2026-12-15 | Sealed toggle replaced by IP67 C&K KSC641J push button with MAX16054 latch and DMP2035U soft-start MOSFET; gerbers, renders and report rebuilt | 668aad8, b0cea47 |
| 2026-12-15 | Parts list: 5.1 kohm resistors R5, R6, R15 to Stackpole RMCF0805FT5K10 (POX-9) | branch `poweronly-resistor` |
| 2026-12-16 | Rev B: power-bank chip with PD trigger in place of charger, boost converter and load switch; new placement and routing; measured light added; gerbers, renders, simulations and report rebuilt | branch `powerbank-board` |
| 2026-12-18 | C2, C12, C21, C23, C26 to C377773 and C6, C9, C10 to C45783 (JLCPCB Basic parts); five rows of `cpl.csv` corrected; quoted with Economic assembly (POX-8) | branch `poweronly-economic` |
| 2026-12-19 | Power button SW1 moved 6.2 mm up to the top edge, its label under it; gerbers, renders and report rebuilt (POX-13) | branch `poweronly-switch-up` |
| 2026-12-19 | Green solder mask, white silkscreen, lead-free HASL; QR codes as white blocks, dark on light, 13 mm; quoted again (POX-8) | 4bbf4db |
| 2026-12-21 | Silkscreen tidied: references and labels off vias, pads and part bodies (POX-16); gerbers and renders made again | b6abaec |
| 2026-12-23 | High-level review and one-sided assembly study: already one-sided, nothing to change; gauge LED text and the fuse's maker corrected (POX-17, POX-18); quote again before ordering (POX-19); DigiKey order lists made (CM-11) | branch `one-side-review` |
