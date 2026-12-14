---
doc: design-reviews-summary
scope: updatedSimple
updated: 2026-12-14
human_version: "updatedSimple Design Review Summary.pdf"
generator: "python report/review_summary.py"
---

# updatedSimple: reviews and optimizations

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../../../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`. This design's prefixes are `UR-` (review findings; UR-1 to UR-5 so far) and `UX-` (other work).
<!-- /agent-only -->

## Design

| Design | Folder | Summary | State on 2026-12-14 |
| --- | --- | --- | --- |
| updatedSimple | `designs/updatedSimple/` | The RowKraft circuit on a protected 18650 in a holder: 12 red and 12 green LEDs on plain resistors, a diode in the red feed so the colours fade together, a fuse and a diode against a reversed cell, and a TP4056 linear charger at 1 A. No controller and no boost converter. Same 55 × 109 mm outline, lever switch and USB sockets as `RowKraft/combined_usbc` | Three boards laid out: `bow` (through-hole), `bow_smt` (surface-mount variant with 4-hour / 8-hour jumpers) and `bowstern_smt` (bow or stern light by one jumper). JLCPCB, 10 assembled: `bow` $150.84 with the TP4056 (2026-12-13 22:55), `bowstern_smt` $158.17 (2026-12-14); `bow_smt` last quoted $144.93 with the IP2312U and not re-quoted since (about $155 estimated). Reviewed once (Antigravity, AG-45 to AG-51: UR-1 to UR-5). Not built. It is not in the design report |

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
| UX-2 | Done | 2026-12-13 | Charge current raised to 1.35 A | User request: the cell maker's recommended current or 80 % of its limit. The NCR18650GA datasheet gives one figure, 1.675 A; the board is set to 80 % of it. The MCP73831 stops at 0.5 A, so U1 is now the IP2312U with L1, C3 to C6, R9 to R12 and the thermistor TH1, on both boards. A full charge takes about 3 hours instead of 8. F1 went up to carry the charge current. Superseded the same afternoon by the TP4056 at 1 A (UX-11) | `designs/updatedSimple/README.md`, 369dbbe, 1c01563 |
| UX-3 | Done | 2026-12-13 | JLCPCB quotes, 10 boards assembled, with the new charger | Through-hole $169.40 (was $155.08 with the old charger), surface-mount $144.93 (was $133.96). Nearly all of the increase is feeder loading for the new part numbers. Landed about $28.55 and $24.55 a board; with the switch and holder bought in the US about $37.10 and $33.10 a board, no cell. Nothing saved to the cart | `designs/updatedSimple/bow/fab/quote.md`, `designs/updatedSimple/bow_smt/fab/quote.md`, bec306d |
| UX-4 | Fixed | 2026-12-13 | Charger IC a quarter turn off in `cpl.csv` | JLCPCB's placement preview showed U1 with its leads left and right over pads that are above and below. Its row was KiCad's 270; it is 180 in both boards' files, confirmed in the surface-mount board's preview. D26 and D27 are the right way round | `designs/updatedSimple/bow/fab/jlcpcb/cpl.csv`, `designs/updatedSimple/bow_smt/fab/jlcpcb/cpl.csv` |
| UX-5 | Done | 2026-12-13 | Estimate: bare boards and hand soldering | Through-hole board with the Cree ovals, parts bought in the US: about $23 a board on JLCPCB's bare boards and about $29 to $37 on OSH Park's (RX-17). Made with the old charger's parts list; the new charger's parts are not priced | `designs/updatedSimple/bow/fab/quote.md` |
| UX-6 | Open | 2026-12-13 | Placement rotations of the older parts not checked | The through-hole LEDs follow RowKraft's checked file. The surface-mount LEDs' polarity marks and the other rotations have not been compared with JLCPCB's preview: do it before ordering. Since then: U1 (TP4056, row 0) checked in `bow`'s preview (UX-13); the OSRAM red (outer column, 180) and the 2835 green checked in the bow/stern board's preview, and `bow_smt`'s green rows turned to match (UX-12). Still unchecked on `bow_smt`: the inner red column D20-D25 (rotation 0), J4, J5, R9, R10 and D13 | `designs/updatedSimple/README.md` |
| UX-7 | Open | 2026-12-13 | Open items from the design notes | Holder fit with the reference cell; whether D26 survives a reversed cell until the larger fuse opens; no heat estimate for U1 at 1 A; no TVS diode on VBUS; F1 (MF-R185 on the through-hole board, 1812L200 on the surface-mount ones) and its footprint not checked on a part | `designs/updatedSimple/README.md` |
| UX-8 | Done | 2026-12-13 | LEDs moved to one long edge, cell off-centre | User request: LEDs on one edge like d18650. All 24 LEDs along x = 0 (the bow edge) in two staggered columns, 12 rows at 7.1 mm; the holder 6 mm towards the other edge; F1, D26 and the charger in a strip by that edge; resistors and D27 in a column beside the LEDs. Same on both boards. DRC unchanged; `cpl.csv`, gerbers and renders made again. Open: the radial capacitors' height near the tube wall, the moved parts' rotations in JLCPCB's preview | `designs/updatedSimple/README.md` |
| UX-9 | Done | 2026-12-13 | Charge LED D13 between J1 and J2, follow-up | Board change in a168608 (as RowKraft's RX-15). Through-hole parts lists now name the 3 mm Everlight 204-10UYD/S530-A3-L (C85160) in place of C779430; D13's `cpl.csv` rows moved to (138.65, -55.00): 270 on the through-hole board, copied from RowKraft's checked row, and 90 on the surface-mount board, unchecked. Gerbers and renders already showed it (UX-8) | `designs/updatedSimple/bow/fab/bom.csv`, `designs/updatedSimple/README.md` |
| UX-10 | Done | 2026-12-13 | Surface-mount board: brighter LEDs and a 4-hour mode | User request: LEDs as bright that can also run a much brighter 4-hour mode, applied if JLCPCB stock was reasonable (it was: 12,044 red, 4,545 green, 1,045 headers). OSRAM GR JTLPS1.23 red (C17189008, 620 nm, to 200 mA; large pad the anode, footprint kept) and TOGIALED 2835 green (C440448, 60 mA, KiCad's `LED_PLCC_2835`); R2, R7 3.9 ohm and R1, R8 1.5 ohm; mode resistors R9 (2.7 ohm, red feed after D27) and R10 (3.9 ohm, green feed) with jumpers J4 and J5 (XKB C917590, as d18650). Caps on 1-2: 5.4 h, 17.6 cd at 4 h; parked on 2-3: 10.9 h, 9.3 cd at 8 h (was 6.8). D27 moved east of the resistor column; new nets VGRN and VRED_D. ERC 0, DRC unchanged, variant_check passes; `cpl.csv`, BOM, gerbers and renders made again. Through-hole board unchanged: no suitable 5 mm red in stock. Open: the 4-hour mode's heat in the tube (about 3.7 W), the new rows in JLCPCB's preview, the greens' 525 nm outside COLREG (as before); not re-quoted (about $34 more for 10) | `designs/updatedSimple/README.md` (Two modes), `designs/updatedSimple/sim/smt_variant.json` |
| UX-11 | Done | 2026-12-13 | Charger to a TP4056 linear charger at 1 A | Replaces the IP2312U at 1.35 A (UX-2) on both boards, for the short parts list and hand soldering: no inductor, thermistor or the eight other charger parts. R4 1.2 kohm sets 1 A (about 5 hours to full); the ground pad's land has a 1.6 mm plated hole for soldering from the battery face; TEMP grounded, so no temperature cut-off. F1 down to 1.85 A hold (MF-R185, through-hole) and 2 A hold (1812L200, surface mount). Open: U1's heat at 1 A, the solder hole at JLCPCB | `designs/updatedSimple/README.md` (Charger), f1f59a1 |
| UX-12 | Done | 2026-12-14 | Bow/stern board `bowstern_smt`, quoted | User request. A variant of `bow_smt` that is the bow or the stern light by one jumper (J4): the red and green LEDs in the outer column of each face, 24 OSRAM 3000 K whites in the inner one, one 10 ohm 2010 per bank of six, no 4-hour / 8-hour jumpers. Bow 11.5 h, stern 9.9 h to 3.0 V. JLCPCB, 10 assembled: $158.17. The preview showed the USB-face whites and the greens reversed (rows corrected; `bow_smt`'s greens turned the same way), the red's large pad the anode; J4 turned afterwards and its new row checked. Nothing in the cart | `designs/updatedSimple/bowstern_smt/fab/quote.md`, f242c6c, 476396e, 28be9b5, 2da2469, 1a04cf8 |
| UX-13 | Done | 2026-12-13 | JLCPCB quote, through-hole board with the TP4056 | $150.84 for 10 assembled (22:55), $18.56 less than with the IP2312U: four feeders in place of twelve. Landed about $25.86 a board, about $34.40 with the switch and holder bought in the US, no cell. U1's row (0) checked in the 2D preview. Nothing saved to the cart | `designs/updatedSimple/bow/fab/quote.md` |
| UX-14 | Done | 2026-12-14 | Bow/stern board: six of the d18650 board's red LEDs | User request: consider d18650's red and green on `bowstern_smt`, then fewer reds at a higher current. Red changed to 6 x TUOZHAN S2-2835SRTA-150mA (C2827313) at about 60 mA, every other row (D7-D12), D20-D25 DNP; R2, R7 6.8 ohm (C3013311). Same footprint, no copper moved. 6.8 ohm, not the 4.7 ohm first planned: the TUOZHAN datasheet's IF-VF graph sits 0.4 V under the generic red curve at 60 mA, and 4.7 ohm would have missed 8 h on an aged cell. Model: 530 mA, 9.8 h (8.3 h aged), red 0.85-0.91 of green, 7.1 / 7.8 cd at 8 h (9.1 / 9.6 with the twelve OSRAMs). JLCPCB $136.94 for 10 (from $158.17), red rows at 0 checked in the preview. Green kept: d18650's OSLON (C17387904, about $1.17-1.61 each) would cost $3-19 a board and is itself at the COLREG limit at low current (FR-3) | `bowstern_smt/fab/quote.md`, README "Bow or stern by a jumper" |

## Appendix: work done on this design

<!-- agent-only -->
A record of what has been done, not a list of findings: add a line when a simulation is run or rerun, a study is made, or the design changes. Findings and decisions still go in the record tables above, and a line here may name their ID.
<!-- /agent-only -->

### Simulations

| Script | What it checks | Main result | Last run |
| --- | --- | --- | --- |
| `designs/updatedSimple/sim/runtime_model.py` | Run time and on-axis intensity per build as the cell runs down | Through-hole with Cree ovals: 13.7 h to 3.0 V, red 28.4 to 16.6 cd and green 34.7 to 16.1 cd over 8 h; as JLCPCB can fit it 14.6 h; surface-mount 10.9 h and 9.3 cd at 8 h in its 8-hour mode, 5.4 h and 17.6 cd at 4 h in its 4-hour mode; bow/stern board on bow with six TUOZHAN reds on 6.8 ohm (0.7.0, datasheet forward-voltage curve) 9.8 h, 7.1 cd red and 7.8 cd green at 8 h | 2026-12-14 |

### Design changes

| Date | Change | Commits |
| --- | --- | --- |
| 2026-12-13 | Design drawn; both boards laid out by a `pcbnew` script (UX-1) | 9f1ded4, ae6a711 |
| 2026-12-13 | Charger to the IP2312U at 1.35 A on both boards (UX-2) | 369dbbe, 1c01563, 249df76 |
| 2026-12-13 | JLCPCB requotes; U1's `cpl.csv` rotation corrected (UX-3, UX-4) | bec306d |
| 2026-12-13 | Charger to the TP4056 at 1 A on both boards (UX-11) | f1f59a1, a78aa78 |
| 2026-12-13 | Charge LED D13 between J1 and J2 (UX-9) | a168608, 3d19e7b, 0768ea4 |
| 2026-12-13 | LEDs on the bow edge, cell 6 mm off-centre (UX-8); side and bow labels, `cpl.csv` fixes, Neon review recorded (UR-1 to UR-5) | 5291665, 8c7d046, d4cf851, e7c640f |
| 2026-12-13 | Surface-mount board: OSRAM red, 2835 green, 4-hour / 8-hour mode jumpers (UX-10) | 531e7d1 |
| 2026-12-13 | Labels: Austin Rowing Club, QR codes for the repository and the commit, `${BOARD_COMMIT}` filled in by `fab_outputs.py`; LED and fuse 3D models | 0e13a2b, 69dec45, c4036dc, 34b9f83, 2764e72, 4d55efb (and their variant and fab-stamp commits) |
| 2026-12-13 | Stern builds added, then removed in favour of one bow/stern board | 4d328bb, c4a9c5f, e7d6906 |
| 2026-12-14 | Bow/stern board `bowstern_smt`, its JLCPCB quote and placement fixes; `bow_smt`'s green rows turned (UX-12) | f242c6c, 476396e, 28be9b5, 2da2469, 1a04cf8, 5504b6b |
| 2026-12-14 | Boards renamed: `combined` to `bow`, `combined_smt` to `bow_smt` | 8709a4a, 1deb83b |
| 2026-12-14 | Bow/stern board: six TUOZHAN reds (the d18650 red) on 6.8 ohm, D20-D25 not fitted; requoted (UX-14) | ce0fae5, ca3768b |
