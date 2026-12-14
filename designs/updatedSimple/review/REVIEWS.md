---
doc: design-reviews-summary
scope: updatedSimple
updated: 2026-12-13
human_version: "updatedSimple Design Review Summary.pdf"
generator: "python report/review_summary.py"
---

# updatedSimple: reviews and optimizations

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../../../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`. This design's prefixes are `UR-` (review findings; none yet) and `UX-` (other work).
<!-- /agent-only -->

## Design

| Design | Folder | Summary | State on 2026-12-13 |
| --- | --- | --- | --- |
| updatedSimple | `designs/updatedSimple/` | The RowKraft circuit on a protected 18650 in a holder: 12 red and 12 green LEDs on plain resistors, a diode in the red feed so the colours fade together, a fuse and a diode against a reversed cell, and the d18650 board's switching charger at 1.35 A. No controller and no boost converter. Same 55 × 109 mm outline, lever switch and USB sockets as `RowKraft/combined_usbc` | Two boards laid out and quoted at JLCPCB: `combined` (through-hole) and `combined_smt` (surface-mount variant). Not reviewed, not built. It is not in the design report |

## Review (2026-12-13)

Antigravity (Gemini 4 Neon, medium) reviewed the cell holder and LED placement on both boards: AG-45 to AG-51 in `common/antigravity_review.md`, checked in `common/antigravity_review_response.md`.

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| UR-1 | Open | 2026-12-13 | Holder close to the tube wall (AG-45) | With the reference protected cell in place the cell clears the 56.3 mm tube by 5 to 7 mm; the holder's end walls are the tight part: 0.60 mm (0.21 mm with side play) if the holder is as tall as its datasheet's 21.3 mm, 2.4 mm at its sister part's model height of 19.0 mm. The board can move up to 2.4 mm (through-hole) or 5.2 mm (surface mount) toward the USB face, so it fits in every case worked, but the holder's ends may rest on the tube. Measure a holder's height and end-wall corners before ordering | `common/antigravity_review_response.md`, AG-45 |
| UR-2 | Open | 2026-12-13 | Holder shadows the green LEDs aft (AG-46) | Direct light from the inner green column is cut past about 29° aft of abeam on the surface-mount board (about 40° on the through-hole one); red is not shadowed. How much dimmer green is at 22.5° abaft the beam, the edge of its sector, is not known. User to decide: model it or try it in a tube | `common/antigravity_review_response.md`, AG-46 |
| UR-3 | Open | 2026-12-13 | No screws for the holder in the parts lists (AG-47) | The holder's two 3.2 mm holes are on the board; its weight and the cell's sit on its two pins until screws are added. The cavity length with the reference cell is still to measure (UX-7) | `common/antigravity_review_response.md`, AG-47 |
| UR-4 | Fixed | 2026-12-13 | `cpl.csv` positions: red LEDs and J2 (AG-48) | The 12 red LEDs' rows on the surface-mount board were 0.235 mm off (pad midpoint instead of footprint position); J2's row on both boards was 3.08 mm off (y 56.43 against 53.35), which the review missed. All set to the footprint positions; every other row matches the board. Check them in JLCPCB's preview at the next quote (UX-6) | `common/antigravity_review_response.md`, AG-48 |
| UR-5 | Open | 2026-12-13 | Through-hole LED flanges against the other face's pads (AG-49) | Each 5 mm LED's flange reaches the ground pad of the LED on the other face. Trim the first face's leads flush before fitting the other face | `common/antigravity_review_response.md`, AG-49 |

## Other work

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| UX-1 | Done | 2026-12-13 | Design drawn from `RowKraft/combined_usbc` | User request. Protected 18650 in an MPD BH-18650-PC holder, F1 and D26 against a reversed cell, 24 LEDs in the two edge columns with one resistor per column of six, D27 in the red feed. Resistor values from the run-time model's search: at least 8 hours, red and green within 1.25x of each other | `designs/updatedSimple/README.md`, `designs/updatedSimple/sim/runtime_model.py`, 9f1ded4 |
| UX-2 | Done | 2026-12-13 | Charge current raised to 1.35 A | User request: the cell maker's recommended current or 80 % of its limit. The NCR18650GA datasheet gives one figure, 1.675 A; the board is set to 80 % of it. The MCP73831 stops at 0.5 A, so U1 is now the IP2312U with L1, C3 to C6, R9 to R12 and the thermistor TH1, on both boards. A full charge takes about 3 hours instead of 8. F1 went up to carry the charge current | `designs/updatedSimple/README.md`, 369dbbe, 1c01563 |
| UX-3 | Done | 2026-12-13 | JLCPCB quotes, 10 boards assembled, with the new charger | Through-hole $169.40 (was $155.08 with the old charger), surface-mount $144.93 (was $133.96). Nearly all of the increase is feeder loading for the new part numbers. Landed about $28.55 and $24.55 a board; with the switch and holder bought in the US about $37.10 and $33.10 a board, no cell. Nothing saved to the cart | `designs/updatedSimple/combined/fab/quote.md`, `designs/updatedSimple/combined_smt/fab/quote.md`, bec306d |
| UX-4 | Fixed | 2026-12-13 | Charger IC a quarter turn off in `cpl.csv` | JLCPCB's placement preview showed U1 with its leads left and right over pads that are above and below. Its row was KiCad's 270; it is 180 in both boards' files, confirmed in the surface-mount board's preview. D26 and D27 are the right way round | `designs/updatedSimple/combined/fab/jlcpcb/cpl.csv`, `designs/updatedSimple/combined_smt/fab/jlcpcb/cpl.csv` |
| UX-5 | Done | 2026-12-13 | Estimate: bare boards and hand soldering | Through-hole board with the Cree ovals, parts bought in the US: about $23 a board on JLCPCB's bare boards and about $29 to $37 on OSH Park's (RX-17). Made with the old charger's parts list; the new charger's parts are not priced | `designs/updatedSimple/combined/fab/quote.md` |
| UX-6 | Open | 2026-12-13 | Placement rotations of the older parts not checked | The through-hole LEDs follow RowKraft's checked file. The surface-mount LEDs' polarity marks and the other rotations have not been compared with JLCPCB's preview: do it before ordering | `designs/updatedSimple/README.md` |
| UX-7 | Open | 2026-12-13 | Open items from the design notes | Holder fit with the reference cell; whether D26 survives a reversed cell until the larger fuse opens; no heat estimate for U1 at 1.35 A; no TVS diode on VBUS; F1's footprint and the JLCPCB build's MF-R250 not checked on a part | `designs/updatedSimple/README.md` |
| UX-8 | Done | 2026-12-13 | LEDs moved to one long edge, cell off-centre | User request: LEDs on one edge like d18650. All 24 LEDs along x = 0 (the bow edge) in two staggered columns, 12 rows at 7.1 mm; the holder 6 mm towards the other edge; F1, D26 and the charger in a strip by that edge; resistors and D27 in a column beside the LEDs. Same on both boards. DRC unchanged; `cpl.csv`, gerbers and renders made again. Open: the radial capacitors' height near the tube wall, the moved parts' rotations in JLCPCB's preview | `designs/updatedSimple/README.md` |
| UX-9 | Done | 2026-12-13 | Charge LED D13 between J1 and J2, follow-up | Board change in a168608 (as RowKraft's RX-15). Through-hole parts lists now name the 3 mm Everlight 204-10UYD/S530-A3-L (C85160) in place of C779430; D13's `cpl.csv` rows moved to (138.65, -55.00): 270 on the through-hole board, copied from RowKraft's checked row, and 90 on the surface-mount board, unchecked. Gerbers and renders already showed it (UX-8) | `designs/updatedSimple/combined/fab/bom.csv`, `designs/updatedSimple/README.md` |
| UX-10 | Done | 2026-12-13 | Surface-mount board: brighter LEDs and a 4-hour mode | User request: LEDs as bright that can also run a much brighter 4-hour mode, applied if JLCPCB stock was reasonable (it was: 12,044 red, 4,545 green, 1,045 headers). OSRAM GR JTLPS1.23 red (C17189008, 620 nm, to 200 mA; large pad the anode, footprint kept) and TOGIALED 2835 green (C440448, 60 mA, KiCad's `LED_PLCC_2835`); R2, R7 3.9 ohm and R1, R8 1.5 ohm; mode resistors R9 (2.7 ohm, red feed after D27) and R10 (3.9 ohm, green feed) with jumpers J4 and J5 (XKB C917590, as d18650). Caps on 1-2: 5.4 h, 17.6 cd at 4 h; parked on 2-3: 10.9 h, 9.3 cd at 8 h (was 6.8). D27 moved east of the resistor column; new nets VGRN and VRED_D. ERC 0, DRC unchanged, variant_check passes; `cpl.csv`, BOM, gerbers and renders made again. Through-hole board unchanged: no suitable 5 mm red in stock. Open: the 4-hour mode's heat in the tube (about 3.7 W), the new rows in JLCPCB's preview, the greens' 525 nm outside COLREG (as before); not re-quoted (about $34 more for 10) | `designs/updatedSimple/README.md` (Two modes), `designs/updatedSimple/sim/smt_variant.json` |

## Appendix: work done on this design

<!-- agent-only -->
A record of what has been done, not a list of findings: add a line when a simulation is run or rerun, a study is made, or the design changes. Findings and decisions still go in the record tables above, and a line here may name their ID.
<!-- /agent-only -->

### Simulations

| Script | What it checks | Main result | Last run |
| --- | --- | --- | --- |
| `designs/updatedSimple/sim/runtime_model.py` | Run time and on-axis intensity per build as the cell runs down | Through-hole with Cree ovals: 13.7 h to 3.0 V, red 28.4 to 16.6 cd and green 34.7 to 16.1 cd over 8 h; as JLCPCB can fit it 14.6 h; surface-mount 10.9 h and 9.3 cd at 8 h in its 8-hour mode, 5.4 h and 17.6 cd at 4 h in its 4-hour mode | 2026-12-13 |

### Design changes

| Date | Change | Commits |
| --- | --- | --- |
| 2026-12-13 | Design drawn; both boards laid out by a `pcbnew` script (UX-1) | 9f1ded4, ae6a711 |
| 2026-12-13 | Charger to the IP2312U at 1.35 A on both boards (UX-2) | 369dbbe, 1c01563, 249df76 |
| 2026-12-13 | JLCPCB requotes; U1's `cpl.csv` rotation corrected (UX-3, UX-4) | bec306d |
