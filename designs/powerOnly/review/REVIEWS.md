---
doc: design-reviews-summary
scope: powerOnly
updated: 2026-12-15
human_version: "powerOnly Design Review Summary.pdf"
generator: "python report/review_summary.py"
---

# powerOnly: reviews and optimizations

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../../../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`. This design's prefixes are `POR-` (review findings) and `POX-` (other work and open items).
<!-- /agent-only -->

## Design

| Design | Folder | Summary | State on 2026-12-15 |
| --- | --- | --- | --- |
| powerOnly | `designs/powerOnly/` | No LEDs: two unprotected 18650 cells in parallel in a Keystone 1049 holder, per-cell 2 A resettable fuse and XB5352A protector, IP2312U 1.48 A USB-C charger, sealed IP67 push button (KSC641J) with MAX16054 latch and DMP2035U soft-start MOSFET, and TPS55340 12.13 V boost converter feeding a JST PH 2-pin socket for a certified bow light on the screw cap | `board` laid out 2026-12-15 with fab files, renders and report section. ERC 0, DRC 0, parity 0. Not quoted, not built, no outside review yet |

## Work and open items

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| POX-1 | Done | 2026-12-15 | Initial 12 V supply board drawn from `updatedSimple/bowstern_smt` | User request. Keeps the 55 × 109 mm outline and USB-C socket J2; adds dual-18650 Keystone 1049 holder (BT1), per-cell fuses/protectors (F1/F2, U2/U3), IP2312U charger (U1), TPS55340 12.13 V boost converter (U4) and JST PH output socket (J4). Power-bank chips (IP5356M, IP5328P, IP5306) ruled out because 12 V requires USB PD/QC negotiation or light-load shutoff applies | `designs/powerOnly/README.md`, 381f1fc, 9373f04, c399507 |
| POX-2 | Done | 2026-12-15 | Converter compensation tuned from simulation | Initial 2 kΩ / 100 nF left 18° worst-case phase margin; changed R12 to 1 kΩ and C13 to 220 nF (43° worst-case, 53° typical). Start-up 4.5 ms, peak inductor current 5.0 A (inside 5.5 A rating) | `designs/powerOnly/sim/README.md`, `designs/powerOnly/sim/boost.py`, 381f1fc |
| POX-3 | Done | 2026-12-15 | Sealed push button with latch and soft-start MOSFET; USB-B removed | User request: first replaced the lever switch with a sealed toggle and removed USB-B, moving J4 to the top centre (2d615c3); then replaced the toggle with an IP67 C&K KSC641J push button (SW1), MAX16054 latch (U5) and DMP2035U MOSFET (Q1) with R17/C19 soft start (2.2 A surge vs ~40 A plain switch; 7 µA off draw; starts off when cells are fitted). Gerbers, renders and report rebuilt | `designs/powerOnly/README.md`, 2d615c3, 668aad8, b0cea47 |
| POX-4 | Open | 2026-12-15 | Reversed cell beside a good cell | Keystone 1049 is not keyed; one reversed cell beside a good one puts about −8 V across its XB5352A protector (rated −6 V), with F1/F2 limiting follow-on current. Bench test before anyone else fits cells | `designs/powerOnly/README.md` |
| POX-5 | Open | 2026-12-15 | Protector wake-up, nearly empty pulsing, shorted cable, unequal cells | Protectors may stay off after cell insertion until USB is plugged in once; converter stops around 2.5 V with no clean cut-off (light may pulse); boost topology cannot disconnect a shorted cable; cells 0.3 V apart exchange ~1.1 A (fit matched pair within 0.1 V). Verify on bench | `designs/powerOnly/README.md`, `designs/powerOnly/sim/models.py` |
| POX-6 | Open | 2026-12-15 | Certified light, cap seal, cable life, alignment and tube fit | No 12 V light chosen yet (current, surge, 12.1 V tolerance unknown); cap cable pass-through seal, twist slack (~2 turns) and forward alignment on a screw cap are open; tube fit (~23.3 mm cell reach vs 28.15 mm bore radius) is calculated only | `designs/powerOnly/README.md`, `common/enclosure/cap_spring_pins_2026-12-15.md` |
| POX-7 | Open | 2026-12-15 | Moisture around SW1/U5 and no on-board power indicator | U5's 63 kΩ pull-up means a ~10 kΩ wet path from SW1's pad to ground acts as a press: conformally coat around SW1 and U5. Nothing on the board indicates power-on (only the light itself) | `designs/powerOnly/README.md` |
| POX-8 | Open | 2026-12-15 | JLCPCB quote, `cpl.csv` preview check and radio noise | Not yet quoted at JLCPCB; U1, U4, U5 and J4 rotations in `cpl.csv` have not been verified in JLCPCB's 2D preview (check U5 pin 1 first). Radio noise from the 600 kHz converter along the cap cable not yet studied | `designs/powerOnly/README.md`, `designs/powerOnly/board/fab/jlcpcb/cpl.csv` |
| POX-9 | Done | 2026-12-15 | 5.1 kohm resistor out of stock in the US | User request, after the same find on `updatedSimple/bowstern_smt` (UR-20, AG-187). R5, R6, R15 in `fab/bom.csv`: YAGEO RC0805FR-075K1L, none in cut tape at DigiKey, replaced by Stackpole RMCF0805FT5K10 (98,698 in stock), with Vishay CRCW08055K10FKEA as the alternate. Same value, tolerance, size and power rating; the JLCPCB list is unchanged | `designs/powerOnly/board/fab/bom.csv` |

## Appendix: work done on this design

### Simulations

| Script | What it checks | Main result | Last run |
| --- | --- | --- | --- |
| `designs/powerOnly/sim/boost.py` | TPS55340 loop stability, start-up, load step, ripple and run time (`results_boost.json`) | 43° worst-case / 53° typical phase margin; 4.5 ms start-up, 5.0 A max inductor peak; 11.8–12.5 V on 0.2–0.4 A step; 8.5 h at 2.5 W on two cells (4.2 h on one) | 2026-12-15 |
| `designs/powerOnly/sim/models.py` | Part models, KSC641J + MAX16054 + DMP2035U soft-start circuit, unequal-cell equalization (`results_models.json`) | 2.2 A max turn-on surge into C9–C11; starts off on cell insert; 0.4 A at 0.1 V delta, 1.1 A at 0.3 V, trips protector at 0.9 V | 2026-12-15 |

### Design changes

| Date | Change | Commits |
| --- | --- | --- |
| 2026-12-15 | Initial 12 V supply board drawn from `updatedSimple/bowstern_smt`, simulations, gerbers, renders and report section; battery pour at switch widened from 0.8 to 2 mm; cell warning moved clear of switch tab | 381f1fc, 9373f04, 284d2eb, 3105b50, c399507, 8f5e745 |
| 2026-12-15 | USB-B removed, 12 V socket J4 moved to top centre, lever switch replaced by sealed toggle; gerbers, renders and report rebuilt | 2d615c3, 9ddc2dd |
| 2026-12-15 | Sealed toggle replaced by IP67 C&K KSC641J push button with MAX16054 latch and DMP2035U soft-start MOSFET; gerbers, renders and report rebuilt | 668aad8, b0cea47 |
| 2026-12-15 | Parts list: 5.1 kohm resistors R5, R6, R15 to Stackpole RMCF0805FT5K10 (POX-9) | branch `poweronly-resistor` |
