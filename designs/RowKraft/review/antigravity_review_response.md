# Responses to Antigravity's reviews of RowKraft

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

<!-- rotate_reviews -->
> **Older reviews** are in [`archive/`](archive/), one file per review and named by date. Only the newest stays here; the contents table below still lists all of them.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-18 | [RowKraft USB-C final design review](#2026-12-18-rowkraft-usbc-final-review) | AG-214 to AG-223 | `9ff691b` |
| 2026-12-14 | [RowKraft second independent review](archive/antigravity_review_response_2026-12-14-rowkraft-second-independent-review.md#2026-12-14-rowkraft-second-independent-review) | AG-142 to AG-154 | `b0237db` plus an unrelated uncommitted change |
| 2026-12-14 | [RowKraft independent review](archive/antigravity_review_response_2026-12-14-rowkraft-independent-review.md#2026-12-14-rowkraft-independent-review) | AG-101 to AG-115 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |

---

<a id="2026-12-18-rowkraft-usbc-final-review"></a>

## 2026-12-18: RowKraft USB-C final design review (AG-214 to AG-223)

Claude's check of the 10 findings in [Antigravity's review](antigravity_review.md#2026-12-18-rowkraft-usbc-final-review) (Gemini 4 Carbon, medium effort), made on 2026-12-18.

Checked against: `9ff691b` (the review was filed in `93bc6ae`). Nothing in the repository was changed apart from this file.

Method: positions, pads, zones and silkscreen text were read from a copy of `combined_usbc/kicad/RowKraft.kicad_pcb` with KiCad 10's Python (`pcbnew.LoadBoard`). The four build lists (`fab/bom.csv`, `fab/sealed/bom.csv`, `fab/stern/bom.csv`, `fab/usbb/bom.csv`) and `fab/jlcpcb/bom.csv` were read in full. Part ratings come from the local copy of JLCPCB's database. The quoted lines were read in `README.md`, `design.json`, both `board.json` files, `report/section.md`, `sim/runtime_model.py`, `combined/fab/led_match_fable.md`, `combined/fab/stern_white.md`, `fab/jlcpcb/quote.md` and `common/enclosure/enclosure_optics_2026-12-09.md`. Earlier rows were read with `report/records.py`. No datasheet was opened, nothing was looked up on the web, and nothing was measured on hardware.

### Summary

- **4 confirmed, 5 partly confirmed, 0 rejected, 1 already known.**
- **The reviewer's verdict (not ready to order) is justified, by a known open row and not by a new finding.** RR-13 was open at the time of the review (fixed 2026-12-18, after it): D14's body was 2.69 mm from the centre of SW1's right-hand screw hole (measured today; RR-13 has 2.74 mm), and an M3 nut's corner reaches 3.18 mm. Nothing has changed since the response to AG-142. That was the one board change needed before an order.
- **The second "blocker" (AG-214, the cell's protection board) is already written down** as a check before ordering, in README line 92 and in the BOM. It is a check before buying cells, not a fault in the board.
- **The two optics findings (AG-215, AG-216) rest on a tube model that has never been compared with a measurement.** Their arithmetic is right. Their conclusions (green brighter than red in the tube; 3.1 cd astern) are predictions, not proven, so no resistor should change before the first board is measured in its tube.
- **Worth doing at the RR-13 board edit:** the unused SW2 footprint keeps a /VBAT pad inside a /GND pour with 0.5 mm clearance (AG-217), and the board has no mark saying which face is which colour's side (AG-223). The user chose both; done 2026-12-18.
- **What the review missed:** nothing new was noticed in this check.

### What to do next

1. Done 2026-12-18: RR-13 (D14 moved, `cpl.csv` row, gerbers and renders, RX-19).
2. Done 2026-12-18 (the user agreed; a second board edit the same day): in the same board edit: take the nets off SW2's pads or remove the footprint (AG-217); add a port or starboard mark in silkscreen (AG-223).
3. Done 2026-12-18: parts lists only: R1 in `fab/jlcpcb/bom.csv` to a 0.25 W part in the same body (AG-218); fill the `US distributor` column (AG-222).
4. Done 2026-12-18 (except the AG-216 stern-cost line): text and simulation: the 1000 mAh leftovers (AG-221); `section.md` line 13 (AG-222); a line under the stern cost saying its JLCPCB list does not exist yet (AG-216).
5. Before buying cells: the protection board's trip values and the lead polarity (AG-214).
6. On the first board in its tube: red against green abeam, and the stern build astern (AG-215, AG-216).

### Findings

| Finding | Verdict | Why | To do | Status |
| --- | --- | --- | --- | --- |
| AG-214 YDL603450's protection board not confirmed | **Already known** (README line 92, RX-20) | The README says the board has no low-voltage cut-off and the listing's trip values belong to another cell | Ask the seller or test sample cells | Open (before buying cells) |
| AG-215 Solid angle: JLCPCB green brighter than red in the tube | **Partly confirmed** (arithmetic right; the in-tube result is not shown) | 110 degree round: 2.80 sr, checked. The lumen figures follow. The tube model behind "in tube" is unvalidated | Measure on the first board; no change to R1 now | Open (measurement) |
| AG-216 Stern build has no JLCPCB list; 3.1 cd in the tube | **Partly confirmed** (list: right; cost model "broken": overstated; shortfall: known, RX-10) | `stern/bom.csv` has no JLCPCB numbers for D1 to D12, R1, R2. `design.json` says outright that the stern is priced as its bow build | Say so beside the cost; make a stern JLCPCB list when one is to be ordered | Open (text) |
| AG-217 SW2's /VBAT pad inside the /GND pour | **Partly confirmed** (geometry right; risk overstated) | Pad 2 at (121.5, 78.0), 2.6 mm, inside the F.Cu ground zone, 0.5 mm clearance. The pour is under mask. SW2 is fitted in no build | Remove SW2's nets or the footprint at the RR-13 edit | Done 2026-12-18 (user agreed) |
| AG-218 R1 is 1/8 W; a shorted green LED puts 0.37 W in it | **Confirmed**, low (fault case only) | C119150 is 125 mW in JLCPCB's database. 4.18 V squared over 47.2 ohm is 0.37 W | A 0.25 W or larger part in the same body | Done 2026-12-18: C385516 (0.5 W, longer body) |
| AG-219 Spare socket J3 nearer the edge; plug binds on the tube | **Partly confirmed** (positions right; "binds" not shown) | J2 is 19.0 mm from the centre line, J3 21.2 mm. The review's own worst case, 27.95 mm, is inside its 28.03 mm tube radius. J3 is fitted in no build | A note if J3 is ever fitted | Closed (information) |
| AG-220 Sealed build: gold-contact switch instead of silver | **Partly confirmed** (fact right; decided by the user on 2026-12-12) | `sealed/bom.csv` has D2VW-5L3-1HS, silver, 160 mA reference minimum. The suggested part was not verified | None unless the user reopens the choice | Closed (decided) |
| AG-221 1000 mAh left in text and the run-time model | **Confirmed** | `design.json` line 10, `combined/board.json` line 4, `runtime_model.py` lines 8, 117, 118 | Correct; run the model again | Done 2026-12-18 |
| AG-222 `US distributor` column blank; `section.md` omits the USB-C bow build | **Confirmed** | 12 rows are blank in `fab/bom.csv` (the review counts 11); Mouser numbers sit in `Alternate` or nowhere | Fill the column; correct line 13 | Done 2026-12-18 |
| AG-223 No bow, port or starboard mark on the board | **Confirmed**, information | Silkscreen has "Green" and "Red" beside the LED banks only | Optional silkscreen at the RR-13 edit | Done 2026-12-18 (user agreed) |

### AG-214: the YDL603450's protection board

**Already known.** Every build lists BT1 as the YDL603450, 1200 mAh. README line 92 already says, under "Check before ordering", that this board has no low-voltage cut-off of its own, so the cell's protection board must provide it, and that the trip values printed in the listing belong to another cell (the 602030, 300 mAh). The same place tells the builder to check which lead is positive with a meter, because the seller offers both polarities (RX-20). The review adds target values (cut-off at 2.5 V or more, over-current at 1.2 A or more), which are reasonable. It is fair to call this a condition for the order, but it is a check on a bought part, not a design fault.

To do: ask the seller for the protection board's values, or buy sample cells and measure the cut-off and the over-current trip before buying the batch. Open.

### AG-215: solid angle and the green-to-red balance in the tube

**Partly confirmed.** The arithmetic is right. For a beam of the form cos^m with half intensity at 55 degrees off axis, m is 1.25 and the solid angle is 2π/(m + 1) = 2.80 sr, as the review says; a 100 x 45 degree oval is about half that. `led_match_fable.md` (line 47) does compare the banks by six times one LED's on-axis intensity, so 3.6 cd of green from 110 degree round LEDs (C331033 in JLCPCB's database: 110 degrees, 3 cd at 20 mA) carries about 10 lm, and 5.3 cd of red from Cree ovals about 7 lm. If the tube wall diffuses fully, the intensity abeam follows the lumens, and green would then be the brighter colour. AG-151 and AG-111 ("green dimmer than red") were verdicts about bare LEDs on axis and stay true for that.

What is not shown is the result in the tube. It rests on `enclosure_optics_2026-12-09.md`, section R3 (0.21 cd per lumen abeam at T = 0.60), a model that has not been compared with a photometer, and the datasheet ranges of the LEDs (low to high) are wider than the 40 to 65 % the finding claims. It concerns the JLCPCB bow build only: the US builds use ovals for both colours.

To do: measure red and green abeam on the first JLCPCB-built board in its tube, then choose R1. Do not change R1 to 68 to 82 ohm on the model alone. Add one line to `led_match_fable.md` saying its comparison is on-axis and bare. Open, a measurement.

### AG-216: the stern build's JLCPCB list and its intensity in the tube

**Partly confirmed.** `fab/stern/bom.csv` has no JLCPCB part number for D1 to D12 (Cree C535A-WJN-CU0W0231), R1 (Vishay 8.25 ohm) or R2 (Yageo 8.25 ohm); its `Alternate` column names the TOGIALED white (C331025) for a JLCPCB-assembled stern, and there is no stern list under `fab/jlcpcb/`. That is right. But the cost model is not broken by it: `design.json` (`cost_note`) and README line 140 both say that only the bow builds are quoted and the stern "is priced here as its bow build". It is a stated approximation, which is weaker than the review says and still worth one more clause: no JLCPCB stern list exists yet.

The intensity: `stern_white.md` gives its table as bare LEDs and says "before the tube's losses", and already concludes that 4.3 cd is met only within about 40 to 45 degrees of dead astern (RX-10, AG-145: known). The review's 3.1 cd is section R3's factor (2.54 at T = 0.60, read today in the table) times 1.23 cd; the 1.23 cd was not recalculated, and the model is unvalidated, as under AG-215.

To do: add the clause to the cost note; when a stern is to be assembled by JLCPCB, make its list (C331025 and a 10 ohm resistor, as the `Alternate` column says) and quote it; measure the stern build in its tube on the first board. Open, text now.

### AG-217: SW2's /VBAT pad inside the ground pour

**Partly confirmed.** SW2 (`SW_Push_E-Switch_700C_M2_Holes`, value "700C holes (option)") is at (121.5, 78.0). Its pads are 2.6 mm with 1.85 mm holes: pad 1 at (121.5, 73.3) with no net, pad 2 at (121.5, 78.0) on /VBAT, pad 3 at (121.5, 82.7) on /VSW. The F.Cu ground zone covers x 111.0 to 147.4, y 73.3 to 83.9 with 0.5 mm clearance, and pad 2 lies inside it. (The review's y range for the zone, to 79.6, is off.) So a bare, plated ring at cell voltage sits 0.5 mm from ground copper on a board whose push button was dropped on 2026-12-12 (RR-12: "The SW2 holes stay on the board, unused").

The risk is less than stated: the pour is under solder mask and the board is coated or dry in a sealed tube, so it takes a bridge of water or flux across mask to matter. But an unprotected cell is behind that pad, the holes serve no build, and the fix is free while the board is open for RR-13.

Done 2026-12-18 (the user agreed): the holes stay, and pads 2 and 3 are off /VBAT and /VSW. The /VBAT stub to pad 2 and the /VSW stub to pad 3 are gone, and the /VSW track from R1 to R2, which overlapped pad 3, goes round it with 0.67 mm to spare. DRC and parity: 31 findings before and after, none new.

### AG-218: R1's power rating in the JLCPCB build

**Confirmed, low.** JLCPCB's database gives C119150 as a 47 ohm, 125 mW part, 1.8 x 3.2 mm. With one green LED shorted, the resistor sees the full cell: 4.18 V squared over 47.2 ohm is 0.37 W, three times its rating. In normal use it carries far less than its rating, so this matters only after an LED fails short, which is rare for these parts. The US builds use a 0.4 W Vishay MBA0204.

Done 2026-12-18: no 0.25 W part exists in the 1.8 x 3.2 mm body in JLCPCB's database (the smallest are 2.2 x 6.5 mm), so R1 is now C385516, UniOhm RN1/2WS47ΩFT/BA1, 47 ohm 1 %, 500 mW, 2.4 x 6.5 mm, Extended, about $0.005 dearer. It fits the 7.62 mm hole pitch. Both `fab/jlcpcb/bom.csv` files (combined_usbc and combined) and the README changed; the archived combined_shortusbc list was left. Not requoted. Original plan: in `fab/jlcpcb/bom.csv` (and the base board's JLCPCB list), change R1 to a 0.25 W or larger part of the same body, such as the UNI-ROYAL MF0S4 series already used there; keep the value until AG-215 is measured. Parts list only, then a new quote line. Done.

### AG-219: the spare socket J3 and the tube wall

**Partly confirmed.** J2 is at x 146.5 and J3 at x 106.3; the board's centre line is x 127.5, so J2 is 19.0 mm from it and J3 21.2 mm. That much is right. The interference is not shown: the review's own figure for a largest-allowed plug on J3 with the board centred is 27.95 mm from the axis (the square root of 27.38 squared plus 5.63 squared, checked), against a smallest tube radius of 28.03 mm, which clears. It binds only with the board pushed fully to one side and a plug of the largest allowed size with square corners. J3 is "USB-C, spare", quantity 0 in every build.

To do: nothing now. If J3 is ever fitted, try a thick plug in the tube first. Closed as information.

### AG-220: gold or silver contacts in the sealed build

**Partly confirmed.** `fab/sealed/bom.csv` lists the Omron D2VW-5L3-1HS, and `board.json` records its silver contacts and the 160 mA reference minimum load, above the bow build's 87 to 93 mA. That is RX-12, AG-104 and AG-148, to which the answer was "none": the user chose the silver switch for both lights on 2026-12-12 so that one part serves the bow and the 500 mA stern. The review's new content is a named alternative, the D2VW-01L3-1HS. From memory the D2VW-01 micro-load series exists, with gold contacts rated 0.1 A at 30 V DC; the exact part number, its stock and its price were not checked. A 0.1 A switch cannot serve the stern build.

To do: nothing unless the user reopens the choice; if so, check the part on the distributor's page and list it for the sealed bow build only. Closed, decided.

### AG-221: 1000 mAh left behind

**Confirmed.** The cell has been the 1200 mAh YDL603450 since 2026-12-16 (`design.json` line 44, all four lists). Still at 1000 mAh: `design.json` line 10 (`key_figures.cell.reference`), `combined/board.json` line 4, and `sim/runtime_model.py` (the docstring at line 8, `run(1000, ...)` at line 117 and the label "RowKraft 1000 mAh" at line 118), so the run times in the report are those of the old cell.

To do: correct the three places, raise the script's version, run it again, carry the new run times into the README and `section.md`, and rebuild the report. Done 2026-12-18 (1200 mAh: bow 18.7 h to cut-off, JLCPCB build 17.2 h, original and stern 8.8 h).

### AG-222: the `US distributor` column; `section.md` line 13

**Confirmed.** In `fab/bom.csv` the `US distributor` column is blank on the rows for C1 C2, D13, D14, D15, D16, R3, R4, R5 R6, R7 R8, R9 and R10: 12 rows by today's count, 11 by the review's. `fab/jlcpcb/quote.md` line 47 says the Mouser numbers for D13 to D16, J2, J3 and R5 to R10 "are in the BOMs"; for several of these they are in the `Alternate` column, as alternates. C1 C2's Mouser number, 232-25TWL10MEFC5X11, is in `combined/fab/parts_sourcing.md`, `combined/fab/quote.md` and `fab/jlcpcb/quote.md` line 26, but in no parts list. `report/section.md` line 13 gives combined_usbc's builds as "the USB-B bow, the sealed-switch bow, and the stern light" and leaves out the base build, the USB-C bow.

To do: fill the column in the four lists from the sources above, correct line 13, rebuild the report. Done 2026-12-18: all four lists filled (Digi-Key for C1 C2 and D13, Mouser for D14 to D16 and R3 to R10; J1 and SW2 say not fitted, J2 on `usbb` gives the Mouser number), line 13 corrected.

### AG-223: no orientation mark

**Confirmed, information.** The board's silkscreen texts are "VBUS", "GND", "On: Charging", "Off: Complete", "Green" at (115.4, 80.7), "Red" at (139.8, 80.7) and the title line on the front, and "CC1", "CC2" and "ET" on the back. Nothing says which way the board faces in the tube. The tube's fin fixes how the tube sits in its holder, but not how the board is put into the tube, so a board put in back to front shows red to starboard.

Done 2026-12-18 (the user agreed), on `combined_usbc`: the USB face (F.Cu, red LEDs) says "Bow light: this side to PORT" and the battery face (B.Cu, green LEDs) says "Bow light: this side to STARBOARD", above the cell so that it does not cover it. The marks name the bow light because the stern build uses the same board with white LEDs. `combined`, which the finding also names, was left as it is: a copy of the original.

### Could not be checked

- The YDL cell's protection values (AG-214): no datasheet in the repository.
- Anything in the tube (AG-215, AG-216): the model is unvalidated and there is no measurement.
- The D2VW-01L3-1HS part number, stock and ratings (AG-220): from memory only.
- The 12.35 x 6.50 mm plug size and the height of the board's top edge below the tube's rim (AG-219): taken from the review.
- BT1 in `combined/fab/bom.csv` (the base board) was not read separately.

### Prompt

The review was started with:

```text
python common/review_brief.py RowKraft --focus "final design review of the combined_usbc board"
```

This check was asked for with:

```text
have ag-c do final design review of the bowstern_smt, d18650, and rowkraft usb-c designs, have fable review when done
```
