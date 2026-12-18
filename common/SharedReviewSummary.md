---
doc: design-reviews-summary
scope: common
updated: 2026-12-17
human_version: "Shared Review Summary.pdf"
generator: "python report/review_summary.py"
---

# Shared studies and cost model: reviews

Items that apply to every design: the enclosure and optics studies, the cost model, tests on the first boards, and how each AI model did on reviews.

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`.
<!-- /agent-only -->

## Studies

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| CS-1 | Done | 2026-12-09 | Sidelight optics and enclosure for 1 nm | Green is easy; red is marginal at equal current. Shift current to red, add a weak vertical lens and a long centreline septum for the bow cut-off. Blocking issues are mechanical, not photometric | `common/enclosure/enclosure_optics_2026-12-09.md` |
| CS-2 | Done | 2026-12-09 | RowKraft beacon reverse-engineered from public photos | Resistor-driven LEDs from a 1000 mAh LiPo, USB-B charging, lid switch. Weaknesses: brightness falls through the run, no low-voltage cutoff or input protection, unsealed USB-B, green likely outside COLREG chromaticity. Commonest field failures: charge socket, then lid switch | `common/enclosure/rowkraft_nav_board_2026-12-09.md` |
| CS-3 | Open | 2026-12-09 | Measurements on a real RowKraft beacon | Tube, wall, board, intensity, runtime and charging, with a record sheet; uses an Opple Light Master III/4. The studies use two sizes: 55 mm inside for the holder's fit and 57 mm for the light model (FR-15); measure the bore and the wall first, then use one size in both. 2026-12-12: diameters measured (56.3 mm inside, 1.55 mm wall) and the light and heat models use them; the holder's fit keeps 55 mm, the tighter case. Inside length, wall transmission and the rest still to measure | `common/enclosure/enclosure_test_plan.md` |
| CS-4 | Done | 2026-12-08 | Cylinder optics model and renders | `common/optics/sidelight_cylinder_model.py` gives per-design intensities; `common/render/` draws the light in its tube and on an eight | `common/optics/`, `common/render/` |

## Cost model

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| CM-1 | Done | 2026-12-09 | Landed-cost model with split boards | `report/cost_model.py` prices Option A and Option B per boat, including shipping, tariff and tax, against RowKraft. Nav and stern boards are derived from the combined board by removing parts (`cost.derived_from` in each `board.json`) | commit 04e9b9b |
| CM-2 | Fixed | 2026-12-09 | Feeder-loading fee misread | The fee is $1.55 per part number loaded on a feeder, Basic or Extended. Preliminary feeder counts: 31 combined, 28 nav, 26 stern | commit ce04e1e |
| CM-3 | Done | 2026-12-09 | 18650 cell price | NCR18650GA at $3.94 from Li-ion Wholesale (shipping about $9 + $0.035 a cell); 18650 Battery Store as fallback at $4.50–5.99 | commit 65bc758 |
| CM-4 | Done | 2026-12-17 | Results, delivered cost per boat at 10 boats | Preliminary: A $83.15, B $87.36 (with YDL's volume battery prices, CM-7). d18650: A $81.18, B $90.64 (JLCPCB re-quote of 2026-12-10, 10:30 pm, $279.61 for 10 boards, with the new USB-C sockets, DA-26). RowKraft pair about $76.86. Since R45 and R46 were added (DA-29): A $81.45, B $90.88, by the model. With the duty rates of 2026-12-12 (CM-6): preliminary A $82.72, B $86.92; d18650 A $80.43, B $89.76. d18650 re-quoted on 2026-12-17 ($283.00 for 10 boards, DF-3) with the lever switch and the USB-B socket fitted by hand ($5.04 a board before tax): A $91.39, B $98.22 | `report/cost_model.py`, design sections |
| CM-5 | Done | 2026-12-17 | Results, crossovers | Preliminary: A and B both beat RowKraft from about 13 boats, and B beats A from about 14. d18650 since the quote of 2026-12-17: B beats A from about 17 boats, B beats RowKraft from about 19 and A from about 21 (before the lever switch: 21, 14 and 12) | design sections |
| CM-6 | Open | 2026-12-09 | Tariff rate | Checked 2026-12-12 (`designs/RowKraft/combined/fab/quote.md`). The model now uses 35 %, the flat rate JLCPCB collects when it ships duties paid (PCB and SMT; not refunded or topped up), which is what an individual buyer pays. The legal rate is 37.5 % (HTS 8531.90.30.00: free + 25 % List 3 + 12.5 % forced-labour duty), or 41-43.5 % under 8513.90 or 9405.99; bare 2-layer boards 12.5 % until 9 Jan 2027 (exclusion 57). Li-ion cells from China 40.9 % (was 35 %). Stencils 90 % unchanged | `designs/preliminary/report/section.md` |
| CM-7 | Done | 2026-12-09 | Preliminary battery price | YDL's volume prices replace $5.50 at every quantity: $4.68 from 4, $4.13 from 10, $3.85 from 50, $3.30 from 100, on the batteries in the whole order. Takes $4.00 per boat off at 10 boats and $6.43 at 50 and 100 | `designs/preliminary/design.json` `battery` |

## How each AI model did on reviews

Every finding of an outside review is checked by Claude, with the verdict in that reviewer's response file in the design's `review/` folder (`common/antigravity_review_response.md` and `common/fable_review_response.md` list them). This section counts those verdicts. They rest on the files, datasheets and calculations, not on a built board, so a count can still change.

| Review | Model | Findings | Right | Partly right | Not shown | Wrong | Findings that changed the board |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-10, both designs (AG-1 to AG-30) | Gemini 4 Hydrogen (XHigh), in the Antigravity app | 30 | 23 | 6 (AG-5, 11, 13, 17, 25, 30) | 0 | 1 (AG-3) | 0 |
| 2026-12-10, d18650 before the order (AG-31 to AG-44) | Neon, in the Antigravity app (named by the user; not disclosed to the agent) | 14 | 9 | 4 (AG-33, 34, 35, 41) | 1 (AG-40) | 0 | 5 (AG-31, 32, 34, 36, 41) |
| 2026-12-10, d18650 (FR-1 to FR-16) | Fable 5.2 (`claude-fable-5-2`) | 16 | 16 | 0 | 0 | 0 | 5 (FR-1, 2, 7, 9, 11) |
| 2026-12-13, updatedSimple holder and LED placement (AG-45 to AG-51) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 7 | 5 | 1 (AG-47) | 1 (AG-51) | 0 | 0 (AG-48 fixed `cpl.csv`, a fab file) |
| 2026-12-14, repository consistency check (AG-52 to AG-73) | Antigravity's default model through `agy` (not named; effort given as medium) | 22 | 13 | 9 (AG-52, 57, 58, 60, 65, 68, 69, 71, 72) | 0 | 0 | 0 (text and fab notes only; `cost_model.py` now checks chart titles and markers) |
| 2026-12-14, d18650 independent review (AG-74 to AG-86) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 13 | 8 | 4 (AG-74, 75, 78, 83) | 1 (AG-79) | 0 | 1 (DL-29: J1's vias, found while checking AG-84) |
| 2026-12-14, preliminary independent review (AG-87 to AG-100) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 14 | not checked | | | | The design was archived the same day, so the findings were not checked |
| 2026-12-14, RowKraft independent review (AG-101 to AG-115) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 15 | 10 | 5 (AG-102, 103, 109, 112, 113) | 0 | 0 | 2 (RR-9: keep-out and /CC1 on the USB-C board, from AG-101; RX-18: one diode per socket, from AG-108) |
| 2026-12-14, updatedSimple independent review (AG-116 to AG-129) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 14 | 11 | 3 (AG-116, 118, 121) | 0 | 0 | 3 (`bow_smt` green resistors, UR-7, from AG-117; jumper labels, UR-10, from AG-120; `bow` fuse, UR-11, from AG-121) |
| 2026-12-14, d18650 second independent review (AG-130 to AG-141) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 12 | 9 | 2 (AG-138, 140) | 0 | 1 (AG-133) | 0 (silkscreen over vias recorded, DL-30) |
| 2026-12-14, RowKraft second independent review (AG-142 to AG-154) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 13 | 11 | 1 (AG-152) | 0 | 1 (AG-153) | 0 so far (D14 to move clear of SW1's nut on the USB-C board, RR-13, from AG-142) |
| 2026-12-14, updatedSimple second independent review (AG-155 to AG-168) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 14 | 12 | 1 (AG-159) | 0 | 1 (AG-164) | 0 |
| 2026-12-14, bowstern_smt red/green LED balance (AG-169 to AG-175) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 7 | 6 | 1 (AG-169) | 0 | 0 | 1 (AG-169, with other values, UX-17) |
| 2026-12-14, bowstern_smt white LEDs (AG-176 to AG-182) | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | 7 | 6 | 1 (AG-179) | 0 | 0 | 0 (the board got 12 whites of another type the next day, UX-19) |
| 2026-12-15, bowstern_smt production review (AG-183 to AG-195) | Gemini 4 Carbon (medium), in the Antigravity app | 13 | 10 | 3 (AG-183, 185, 190) | 0 | 0 | 0 |
| 2026-12-18, bowstern_smt final review (AG-196 to AG-205) | Gemini 4 Carbon (medium), through `agy` | 10 | 8 (two already known: AG-198, 200) | 2 (AG-196, 197) | 0 | 0 | 0 (an optional VBUS_J1 bleeder and a 3D model, AG-201, 203, for the next revision) |
| 2026-12-18, d18650 final review (AG-206 to AG-213) | Gemini 4 Carbon (medium), through `agy` | 8 | 4 | 3 (AG-206, 207, 209) | 0 | 1 (AG-212: wrong LED part and numbers) | 0 (optional VBUS_J5 bleeder, AG-208; edge-zone note, AG-209) |
| 2026-12-18, RowKraft USB-C final review (AG-214 to AG-223) | Gemini 4 Carbon (medium), through `agy` | 10 | 5 (one already known: AG-214) | 5 (AG-215, 216, 217, 219, 220) | 0 | 0 | 0 so far (its blocker was the open RR-13, D14 near SW1's nut; R1 power rating, AG-218) |

- **Gemini 4 Hydrogen:** the widest review, covering both designs. Most of it was already known. Its most useful finding was that the preliminary board's PCBWay order was out of date (AG-14). Its one wrong finding was the charger's LED pins (AG-3). It missed that red and green were on the wrong sides of the boat.
- **Neon:** strongest on making the board: the mask and peg holes of the new USB-C sockets (AG-31, AG-32). It also found the bare supply pins on the jumpers (AG-36) and two errors in the heat model (AG-42), which Fable did not. It tended to overstate: one voltage was about 10 times too high (AG-34), and a jumper cap it said would hit a socket leg clears it by about 0.9 mm (AG-35). It also missed the wrong sides. On updatedSimple (medium effort, a narrow brief) its figures held up: the holder's clearance (AG-45) and its shadow on the green LEDs (AG-46) checked, and it caught 0.24 mm offsets in the placement file (AG-48), but it missed J2's row, 3.08 mm off in the same file, and its one speculative finding was about where the board rests (AG-51).
- **Neon on the four per-design reviews (2026-12-14, medium effort, file tools only, 6 to 8 minutes each):** of the 42 findings checked, 29 were right, 12 partly right, 1 not shown and none wrong. About half repeated open records, which it labelled as known. The useful new ones: `hotplug.py` stopped at 200 µs, so a recorded "191 µs" was the end of the window (AG-74); a keep-out left behind when a switch moved (AG-101); two USB-C sockets joined with no isolation and described as a second port (AG-108); parallel LEDs sharing a resistor on updatedSimple (AG-117); unlabelled mode jumpers (AG-120). Its habit of overstating held: every "High" on the RowKraft base board described how the real board has been built for ten years, and the hot-plug voltage it gave was the peak, not the level held. Checking its findings turned up three things it had not seen: two single vias carrying the whole charge current from J1 on d18650 (DL-29), the green LED's curve in the updatedSimple model lying above its datasheet range, which puts `bow_smt`'s 4-hour mode over the LED's rating (UR-7), and a fuse drawn on a smaller part's outline (UR-11).
- **Neon's second round (2026-12-14, the same afternoon, medium effort, file tools only, about 7 minutes each, on `b0237db`):** of 39 findings, 32 right, 4 partly right, none not shown and 3 wrong, its first wrong ones: an AO3422 threshold that is not in the datasheet (AG-133), a rule against electrolytics at the MCP73831's output that the datasheet does not make (AG-153), and a TVS symbol it took for bidirectional (AG-164). About two thirds repeated open records. What it found new came from the changes made since its first round: D14, added hours earlier, sits under SW1's nut on the RowKraft USB-C board (AG-142), which no check had seen because the footprint draws no nut; `variant_check.py` ignores the Qty column, so a build's `differs` list can miss parts (AG-143); the per-socket diode on updatedSimple costs the TP4056 more headroom than its record said (AG-159, partly right: it slows the charge on a weak supply, without the UVLO chatter it predicted). It again overstated severities, and its stale-text findings were real but long.
- **Neon on one design question (2026-12-14, `bowstern_smt` LED balance, medium effort, with Python and web search, about 14 minutes):** 6 of 7 findings right, 1 partly right. It chose the same LED pair as Claude's separate search, checked US stock, and warned that red fades more than green when warm, which Claude had missed. Its resistor values were wrong: it could not open the green's datasheet graph, guessed the voltage curve 0.3 V too high at 10 mA, and said so only near the end while calling its ratio well balanced at the top (AG-169).
- **Neon on a second design question (2026-12-14, `bowstern_smt` white LEDs, medium effort, with Python and web search):** 6 of 7 findings right, 1 partly right. It found two faults in the model's white LED and a better LED that really is in stock in the USA, and this time it said at the top that its voltage curve was guessed (the curve proved close). It missed that the present white's successor is in US stock (AG-179), took an effect of resistor steps for the best LED count, and did not set the colour margin against the maker's tolerance.
- **Gemini 4 Carbon (2026-12-15, `bowstern_smt` for production, medium effort, with Konnect, `kicad-cli` and DigiKey's live data):** 10 of 13 findings right, 3 partly right. Its measurements and counts were good: coordinates, paste openings, stock and stacked LED currents all checked, and it found a resistor out of stock that the parts list had as in stock (AG-187). Its judgement was weaker. Its first "Critical, Proven" took the charger's minimum operating voltage for its lockout, with the real threshold in the same datasheet table (AG-183); its fix for a screw clash would have shorted a diode (AG-185); and it missed that the same datasheet removes the reversed-cell worry for that charger (AG-190). About half repeated open records, mostly labelled as known.
- **Gemini 4 Carbon, second round (2026-12-18, final reviews of `bowstern_smt`, d18650 and RowKraft `combined_usbc`, medium effort, read-only with file tools):** of 28 findings, 17 right, 10 partly right, 1 wrong. Its verdicts all held up (ready as prototypes; conditionally ready; not ready because of the open RR-13), and it found real gaps such as R1's 125 mW rating on the RowKraft stern, an unbled VBUS pin and stale 1000 mAh figures. It also quoted from memory: J1's hole size, a D31 part it mixed up with D32 (AG-212), and an air gap that is not in the 3D model. It ran out of the Gemini five-hour quota twice when two reviews ran at once, so run them one at a time.
- **Antigravity's default model (consistency check):** a different kind of job: 22 places where two files disagree, every one real. Most were text left behind by fast changes to updatedSimple and RowKraft; the most useful was the d18650 cost chart, whose title and markers `cost_model.py` never checked (AG-53). Its weak points were figures it worked out itself (about $164 for `bow_smt`, AG-57; a wrong fuse part number, AG-71), the risk in AG-52 stated the wrong way round, and a few dated records it took for stale text. It worked without a shell, from files Claude prepared, after a first run ended on a refused command.
- **Fable 5.2:** found the most serious fault, red and green on the wrong sides of the boat (FR-1), which every earlier review had missed. It was also first to report the green LEDs' colour shift at low current (FR-3) and U1's oversized ground pad (FR-11). It kept proven and suspected findings apart, and said what it had not checked.

**Read the comparison with care:** there are only eighteen reviews, with different scopes and starting points; one was a consistency check, not a design review, and seven of those of 2026-12-14 ran without a shell on files prepared for them. Hydrogen reviewed an earlier state of the files, before the new USB-C sockets. Claude, which gives the verdicts, is made by the same company as Fable. Claude's own earlier reviews of the two designs are not counted, because their model was not recorded; they too missed the wrong sides.

<!-- agent-only -->
**Keep this section current.** After each outside review has been checked: add one row (newest last), and update the notes on that model and the caution above. Update the counts too when a later test or check overturns a verdict. Count every finding once:

- **Right:** the fault or fact is real, even if small, already known or already decided. "Likely right" counts here.
- **Partly right:** part of it is wrong, or its severity or figures are well off.
- **Not shown:** possible, but neither the review nor the check could show it.
- **Wrong:** the files, a datasheet or a test contradict it.

"Changed the board" means the schematic, layout or a footprint was changed because of it; two reviews can share a change. Name the model and effort level as the review gives them, and say so if it was not disclosed. Record important faults a review missed, when another review of the same files found them. If the model is Claude's own, record it the same way.
<!-- /agent-only -->

## First boards

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| BO-3 | Open | 2026-12-09 | First boards, either design | Measure the turn-on dip at TP1, light output in the real tube, and runtime | PR-S3, PR-M3, DO-3 |
