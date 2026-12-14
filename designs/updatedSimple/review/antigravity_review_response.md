# Responses to Antigravity's reviews of updatedSimple

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-14 | [updatedSimple independent review](#2026-12-14-updatedsimple-independent-review) | AG-116 to AG-129 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |
| 2026-12-13 | [updatedSimple battery and LED placement](#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | `a9b8e08`, then `0768ea4` |

---

<a id="2026-12-14-updatedsimple-independent-review"></a>

## 2026-12-14: updatedSimple independent review (AG-116 to AG-129)

Claude's check of the 14 findings (AG-116 to AG-129) in [Antigravity's review](antigravity_review.md#2026-12-14-updatedsimple-independent-review). A subagent did the checking; the main session then confirmed from other sources the result that matters most: JLCPCB's parts database lists the green LED C440448 as 2.8 to 3.6 V and 60 mA, and `sim/runtime_model.py` gives it the generic green curve of `designs/RowKraft/sim/runtime_model.py` (`togi_green_2835`, `curve=rk.GRN`). Checked on 2026-12-14 against the working tree (`d2acfd9` plus the uncommitted document moves). Nothing in the repository was changed. Circuit from each board's `kicad/netlist.md`; boards read with KiCad's `pcbnew` on the copies in the scratch folder; DRC and ERC run again on those copies with `kicad-cli`; LED currents recomputed with my own solver, which reproduces `sim/runtime_model.py`'s cell currents (409, 359, 468, 963 and 530 mA) before anything is varied. Datasheets read as text through LCSC's viewer: TP4056 (C16581, rev 2.4, and an older Top Power sheet), TOGIALED green (C440448), TUOZHAN red (C2827313), MDD SS54 (C22452), Bourns MF-R (C208484), LUTE 1812L (C18198340, first pages). Nothing was measured on hardware.

### Summary

- **All 14 findings have a real basis: 11 right, 3 partly right, none wrong.** Seven are already recorded (AG-119, 121 to 126). The three "High, new" findings (AG-116, 117, 118) are real, but only AG-117 deserves "High".
- **AG-117 matters most, and for a bigger reason than the review gives.** The model's green curve for the 2835 green (C440448) is the generic 5 mm curve: 3.89 V at 60 mA. The datasheet says 2.8 to 3.6 V at 60 mA. The model's "low-voltage batch" (0.35 V lower) is therefore the datasheet's *maximum*. With mid-range parts (3.2 V) `bow_smt`'s 4-hour mode runs every green LED at 59 to 76 mA against a 60 mA absolute maximum, and at 83 to 105 mA with parts at the datasheet minimum; R1 and R8 (1.5 ohm, 1206, 0.25 W) then dissipate 0.19 to 0.59 W. No mismatch inside a bank is needed for this. "Every LED inside its rating" (UX-10, README) does not hold for that mode.
- **AG-117's second half also holds:** on `bowstern_smt` the three TUOZHAN reds per 6.8 ohm resistor share badly, because the fitted curve is nearly flat (about 1.1 ohm at 60 mA). One LED 0.05 V low takes 94 mA and leaves 45 mA each for the others; 0.10 V gives 129 / 29 mA; 0.15 V gives 158 to 170 mA (rating 150). The spread inside one reel is not known (datasheet: 1.8 to 2.4 V, no bins).
- **AG-116 and AG-118 are true but overstated.** Charging with the switch on never ends (LED load 400 to 1300 mA against a 100 mA end threshold), but the TP4056 only holds 4.2 V: no overcharge, and the RowKraft board behaves the same way (its MCP73831 ends at about 37.5 mA, its LEDs draw 87 to 180 mA). A flat cell with the switch on can fail to start charging on the surface-mount boards. The README does not tell the user to switch off. A reversed cell does take U1's BAT pin to about -0.6 V against a -0.3 V limit, for milliseconds to seconds; harm is not shown, and the README already says "-0.5 V".
- **AG-121 used the wrong part size, and the real one is worse.** The Bourns sheet gives MF-R185 as 12.0 x 18.4 x 3.0 mm maximum (10.2 mm is the MF-R160's width). On `bow` that body overlaps D26's cathode pad by up to 1.35 mm in plan, and its outer top edge has 17.2 to 17.95 mm of room under the tube wall: 0.45 to 1.2 mm too little at maximum size.
- **What the review missed:** the green curve above (it also makes the green 20 to 70 % brighter and the cell current up to 150 mA higher than the tables for `bow_smt` 8-hour and `bowstern_smt`, so run times and the red/green match are unverified there); the MF-R185's real size; that a tripped F1 keeps about 0.25 A flowing through D26 from a reversed cell until the cell is taken out; and that in the 4-hour mode the LEDs draw more than the charger's 1 A, so the cell runs down while plugged in.

### What to do next

1. Do not use `bow_smt`'s 4-hour mode as drawn. Measure the forward voltage of a few C440448 greens at 20, 40 and 60 mA (or get a curve from TOGIALED), put that curve in `sim/runtime_model.py` as its own LED entry, and run the search again. Expect R1 and R8 near 3.3 to 3.9 ohm in a 2010 package (a board change on `bow_smt`), and new run-time figures for `bow_smt` and `bowstern_smt`.
2. Add a single-LED mismatch check and a low-source-resistance check (about 0.15 ohm) to `runtime_model.py`, so "worst LED" means one LED in a bank, on a fresh cell.
3. Decide on `bowstern_smt`'s reds: measure sharing on the first boards (current or temperature of each LED at 4.2 V), or give each red its own resistor (6 x 20 ohm in place of 2 x 6.8 ohm: a board change).
4. `bow`: check an MF-R185 against D26 and in a tube before ordering, or plan to lean it toward the board's middle, or move to the 1812 fuse the other boards use (board change).
5. Add "switch off to charge" to the README and, at the next silkscreen change, by the switch. Add 4H / 8H marks at J4 and J5 on `bow_smt`.
6. Correct the stale lines listed under "Proposed records".
7. On the first boards: reversed-cell test on a sacrificial board (VBAT, time to trip, D26, U1 afterwards); look into U1's solder hole from the battery face and top it up.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-116 Charging with SW1 on never ends; trickle can stall | **Partly right** | Netlists: U1.5 (BAT), SW1.2, C2, D26 and F1.2 are all on VBAT; the LEDs hang on VBAT through SW1, as the review says. TP4056 (C16581 sheet): ends the charge at 1/10 of the set current, 100 mA here; trickle 130 mA (120 to 140) below 2.9 V; no safety timer. LED load at 4.2 V, model curves: `bow` 471 mA (402 as JLCPCB fits it), `bow_smt` 539 mA (8-hour) and 1326 mA (4-hour), `bowstern_smt` 624 mA (bow) and 576 mA (stern). So the charge never ends in any mode, D13 stays lit, and in the 4-hour mode the load is more than the charger gives. Wrong part: this is not an overcharge. U1 holds 4.2 V +/-1 % and the cell's own current falls to zero; a cell held at 4.2 V for weeks ages faster, which is a wear matter. Stall: at 2.9 V the LEDs take 65 mA (`bow`), 102 mA (`bow_smt` 8-hour), 107 to 112 mA (`bowstern` bow), 120 mA (stern), 196 to 221 mA (`bow_smt` 4-hour). With a cell whose protection has cut off, the charger must lift VBAT about 0.5 V above the cell to push current in; the LEDs hold it at 2.8 to 3.15 V, so the surface-mount boards can sit there with the LEDs glowing and no charge. Switching off cures it. Shared with RowKraft (same topology; MCP73831-2AC ends at 7.5 % of 500 mA, from memory, against 87 to 180 mA of LEDs), whose ten years of use say the float is not a practical danger. The README has no "switch off to charge" line (searched). New. Severity low to medium, not high | Doc fix (text below). Optional: "OFF TO CHARGE" on the silkscreen by SW1 at the next board change. Record UR-6 |
| AG-117 Parallel LEDs on one resistor; model's worst case and source resistance | **Right** | Code: lines 192 to 194 shift the whole bank and use r = 0.38 ohm, as the review says. (a) Source resistance: the fuse sheets give 0.02 to 0.10 ohm (1812L200) and 0.04 to 0.11 ohm (MF-R185) against the model's 0.20; about 0.15 ohm in all is a fair minimum. At 0.15 ohm the model's own curves give 43 mA per green in the 4-hour mode (review: about 50), VSW up 0.20 V (review: 0.23). (b) One LED low in a bank: `bowstern` reds 94 / 45 mA at 0.05 V, 129 / 29 at 0.10 V, 158 to 170 / 17 to 19 at 0.15 V (review: about 150; right). `bow_smt` reds (OSRAM, 200 mA rating) 104 to 114 / 35 to 42 mA at 0.15 V: uneven, inside the rating. `bow` through-hole 40 / 20 mA red, 17 to 19 / 11 green: inside 50 and 35 mA. RowKraft by the same sum: 25 / 8 mA red, inside its rating, which fits its field record. (c) Not in the review: C440448's datasheet gives 2.8 to 3.6 V at 60 mA, no typical and no graph; the model's curve gives 3.89 V at 60 mA. Anchoring a curve at the datasheet values (result insensitive to the assumed shape), 4-hour mode, matched LEDs: 36 to 49 mA at 3.6 V, 59 to 76 mA at 3.2 V, 83 to 105 mA at 2.8 V, each for r = 0.38 to 0.15 ohm; R1 / R8 at 0.19 to 0.59 W on a 0.25 W part; cell current 1.2 to 1.8 A. The 8-hour mode and `bowstern_smt` stay inside the rating (12 to 26 mA) but the green is brighter and the cell current 435 to 680 mA instead of 468 and 530. New. "High" is fair for `bow_smt`'s 4-hour mode | Board change, `bow_smt`: R1, R8 to a value set from a measured green curve (about 3.3 to 3.9 ohm keeps a 2.8 V part at 52 to 60 mA) in 2010, not 1206. Model change (two checks, own green curve). `bowstern_smt`: measure sharing, or one resistor per red. Records UR-7, UR-8 |
| AG-118 Reversed cell takes U1's BAT pin below -0.3 V | **Partly right** | Path: BT1+ to F1 to VBAT; D26 (K on VBAT, A on GND) and U1.5 are both after the fuse, so BAT sits at minus D26's forward voltage. The C16581 sheet (rev 2.4) lists BAT -0.3 V minimum (its maximum is printed "0.7V", plainly 7 V); an older Top Power sheet gives no BAT voltage at all. Neither claims reverse-battery protection ("reverse discharge protection" is about current back into VCC). SS54 (MDD): 0.55 V maximum at 5 A, 5 A average, 120 A for 8.3 ms, 125 C. Loop resistance 0.13 to 0.30 ohm gives 12 to 28 A at first, so BAT is at about -0.6 to -0.7 V. The cell's own protection probably opens within milliseconds (not checked for this cell); if not, F1 takes up to 2 s at 8 A (1812L200) or 8.7 s at 9.25 A (MF-R185). After F1 trips it still passes about 0.25 A (1 W at 4 V), which leaves BAT near -0.3 V until the cell is removed. So the rating is exceeded: that part is right, and the README's own "-0.5 V" already shows it. Not shown: damage. The Schottky takes almost all the current and nothing powers a latch-up unless USB is in. "High" is well off. The harder question in the same event is D26 itself on `bow` (about 6 W for seconds at twice its current rating), already open in UX-7 | Record UR-9 (extends UX-7). Reversed-cell test on a sacrificial board before relying on it. No board change now; a series P-MOSFET is the clean fix if the test fails. Doc fix (text below) |
| AG-119 1.6 mm plated hole with paste under U1 | **Right** (known, suspected only) | Board files, all three: pad 9 is a 2.3 mm round through-hole pad, 1.6 mm drill, open in both masks, under a 2.3 x 3.1 mm surface pad with full paste. Paste on that land at 0.12 mm is about 0.86 mm3, about 0.43 mm3 of solder; the barrel (8 mm2 of wall) can take roughly a third of it, which leaves about what a thin joint on the 5.1 mm2 of land needs: marginal, not hopeless. Ground does not depend on it (pins 1 and 3 are also ground); heat does. The hole also lets the joint be seen and topped up from the battery face, which a via array would not. Already open: UX-11 and the README ("the paste on that land may run into the hole; ask them, or top the hole up by hand") | None now. First-board check: look into the hole, top up. If JLCPCB objects, drop the paste over the hole's circle (footprint change) |
| AG-120 `bow_smt`: J4, J5 not labelled | **Right** | Board and render: J4 (126.2, 102.0) and J5 (126.2, 93.0) carry only their references. "Red" and "Green" on that face stand by R7 and R8, 12 and 25 mm lower, and mark the banks. Nothing says which jumper is which colour or which pin pair is 4-hour. `bowstern_smt` has BOW and STERN under its J4. New | Board change (silkscreen only): "4H" and "8H" at each header's pin pairs, "RED" at J4, "GRN" at J5. Record UR-10 |
| AG-121 `bow`: F1 against D26 and the tube | **Partly right** | The conclusion holds; the figures are wrong. Bourns sheet: MF-R185 is 12.0 mm wide, 18.4 mm high, 3.0 mm thick at most (the review's 10.2 mm is the MF-R160's width; 15.7 mm is no row I could find). F1's pads are at (147.6, 76.4) and (146.4, 81.5), centre (147.0, 78.95). Body in plan: y 72.95 to 84.95, x 145.5 to 148.5. D26's cathode pad is y 83.6 to 85.4, x 144.35 to 146.85: overlap up to 1.35 mm, and 0.6 mm over the diode's body end (review: 0.05 mm clear). Whether they touch depends on the PTC's body shape and how high it stands; D26 is about 2.3 mm tall. Height: room above the USB face is 17.95 mm at x 148.5 (17.19 mm with 0.65 mm of side play) and 19.5 / 18.9 mm at x 147.0; an 18.4 mm body fouls the wall at its outer edge by 0.45 to 1.2 mm. The footprint's courtyard is the MF-RG300's (7.7 mm long), so DRC cannot see any of this. Known as "not checked" (UX-7, README Open); the size is new | Board or parts change on `bow`: check a part first; then lean it inward, or move F1 about 2 mm up and inward, or use the 1812 fuse. Doc fix (text below). Record UR-11 |
| AG-122 D13 and `bow_smt`'s inner reds, J4, J5, R9, R10 unseen in a preview | **Right** (known) | The README's Open list and UX-6 say exactly this | None (UX-6 stays open) |
| AG-123 Charger heat near the cell, C1, C2, F1; no cold cut-off | **Right** (mostly known) | U1 at (149, 103.2), C1 and C2 5 mm either side on `bow`, TEMP grounded: as stated, and in UX-7, UX-11 and the README. New detail checked: MF-R185 holds 1.26 A at 60 C, 1.13 A at 70 C, 0.96 A at 85 C (Bourns table), so the review's "1.0 to 1.2 A at 60 C" is a little low; the 1812L200's curve was not read. The margin over the 1 A charge is thin only above about 70 C at the fuse. It matters more for `bow_smt`'s 4-hour mode, whose real current may be 1.2 A or more (AG-117) | None beyond UX-7; add the fuse's hold current when hot to the first-board heat test |
| AG-124 No optics model; green outside COLREG | **Right** (known) | No `optics` block in any `board.json`; README lines 34, 63 and 91 say the intensities are bare on-axis sums and the green is outside. UR-2, UX-10 | None |
| AG-125 1 A from any USB source; no TVS on VBUS | **Right** (known) | R5, R6 5.1 kohm only; R4 1.2 kohm; VCC absolute maximum 8 V (datasheet). README "USB source" and Open list, UX-7 | None |
| AG-126 No low-voltage cut-off on the board | **Right** (known) | As the design intends (protected cell only, printed on the board). The floor with an unprotected cell is nearer 2.2 to 2.4 V than the review's 1.7 to 1.8 V, because D27 sits in the red feed; still damaging. RowKraft is the same and relies on its cell's protection too | None |
| AG-127 Stale lines in `bowstern_smt/board.json` and both quote files | **Right** | Each one confirmed: "69 placed parts, 14 part numbers" against 63 rows in `cpl.csv` and 15 BOM lines; the label text "12 red, 12 green, 24 white" against the board's "6 red, 12 green, 24 white; 18650"; "title block still reads as bow_smt's" although cfb0582 fixed it; the "Since these quotes ... about $156.60" paragraph left under the 00:56 quote. Also right, from the review's section 3: the State line of `REVIEWS.md` and `designs/README.md` line 34 still give $158.17 | Doc fixes (below). Record UR-12 |
| AG-128 `bow` as JLCPCB fits it: 0.25 W ballasts; D13's leads under SW1 | **Right** (minor) | C119283 is 12 ohm, 250 mW (JLCPCB database). Red bank: 0.13 W typical, 0.19 W for a low batch on a low-resistance source, 76 % of the rating; green 0.07 to 0.09 W. Inside the rating, with less margin than the hand build's 0.6 W parts. D13's leads: AG-59, known. Noticed beside it: the straw-hat green (C331033) is entered as 20 mA maximum, and one LED 0.15 V low reaches 20 to 21 mA (its datasheet not read) | Optional parts change: a 0.5 or 0.6 W 12 ohm part at JLCPCB. Note in UR-8 |
| AG-129 Cosmetic and parity items | **Right** (cosmetic) | Render: "R10" and the end of "Based on ... light" touch tented vias; DRC does not flag silkscreen over copper on these boards. J4 and J5 on `bow_smt` are at rotation 90, pins toward +x. Only J1 to J3, R5, R6 and SW1 carry LCSC or MPN in the netlists. ERC run again: 94, 94 and 118 warnings, 0 errors. J1 and J3 are not marked DNP on any board and show in the renders | None now; mark J1, J3 DNP at the next schematic change |

### Not checked

The green led's real curve (its datasheet has no graph and no typical value; my figures anchor a curve at the datasheet's 60 ma limits); the tuozhan red's graph (the repository's fit was used) and its spread inside a reel; the protected cell's trip current and delay; the 1812l200's hold current when hot; the mf-r185's body shape and typical size; the straw-hat green's absolute maximum; the mcp73831's thresholds (from memory); how jlcpcb's reflow treats paste over the hole.

### Request

The user's requests:

```text
start independent ag-n reviews of each design
```

```text
check the findings for the other three designs. Start with the base rowkraft design if an item seems valid check the design board against the actual board, noting the actual RowKraft board is in general production and has been in use for over a decade. When done do the other two in parallel
```

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on updatedSimple: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../d18650/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [preliminary](../../preliminary/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [RowKraft](../../RowKraft/review/antigravity_review_response.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

Claude's check of the 22 findings (AG-52 to AG-73) in [Antigravity's review](antigravity_review.md#2026-12-14-repository-consistency-check), made on 2026-12-14 against `5504b6b`, ten commits after the reviewed `06723eb`. Every cited file was opened and every quoted value read again; the cost crossovers were recomputed with `report/cost_model.py`'s own functions, and DRC was run on copies of both updatedSimple boards. Nothing was measured on hardware.

### Summary

- **No finding was wrong, and none changed a board.** 13 are right and 9 partly right: the mismatch is real in each, but in the partly right ones a figure, a citation or a suggested fix is off, or one of several sub-claims is a dated record that should stay.
- **What they are:** text left behind by later changes. updatedSimple moved fastest (charger, fuse, LED placement, the mode jumper, a new board) and has the most: its `REVIEWS.md` still described the IP2312U charger, and `designs/README.md` labelled the two IP2312U quotes as TP4056 ones. The others: d18650's cost chart and summary still quoted crossovers and per-boat costs from before the 35 % duty; RowKraft's notes still had the 27 ohm R1 and the dropped push-button build; the top-level README still said there were two designs.
- **One root cause found:** `report/cost_model.py` checked and rewrote a chart's rows but not its title or markers, and its preliminary text template called Option B "cheapest" from the boat count where it only beats RowKraft. Both fixed in the script.
- **The red LED polarity (AG-52) is right the way updatedSimple has it;** the d18650 note that disagreed had not read the datasheet. JLCPCB's preview of the bow/stern board showed the anode on the large pad. What is still unchecked is the inner column of reds on `bow_smt` (D20 to D25, rotation 0), which no preview has shown yet.
- **What it missed:** the new bow/stern board (`bowstern_smt`, $158.17) was absent from `designs/README.md`, and updatedSimple's `REVIEWS.md` had no row for the TP4056 change at all. It ran before that board was merged, so only the second counts.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-52 Red LED C17189008: footprint polarity contradicts between updatedSimple and d18650 | **Partly right** | The contradiction is real: `d18650/review/led_requirements_2026-12-13.md` says the footprint would change to the plain one, and says its datasheet was not read. But the risk is the other way round from the review's: updatedSimple's `LED_PLCC_2835_REV` is the one the evidence supports, since JLCPCB's preview of the bow/stern board showed "+" on the large pad. Not previewed: `bow_smt`'s inner reds D20 to D25 at rotation 0 | Dated note in the d18650 file; the D20 to D25 preview check stays open in updatedSimple's README |
| AG-54 `designs/README.md` calls the IP2312U quotes TP4056 quotes | **Right** | $169.40 and $144.93 are the 14:10 and 14:25 quotes with the IP2312U; the TP4056 through-hole board was quoted at $150.84 (22:55) and the surface-mount one not since | Fixed |
| AG-55 updatedSimple `REVIEWS.md` describes the old charger and review state | **Right** | "UR- none yet" above UR-1 to UR-5; the IP2312U at 1.35 A and MF-R250 in the design row and UX-7; the change log stops at `bec306d`. Also missed by the review: no UX row records the TP4056 change, and UX-2 still reads IP2312U, Done | Fixed |
| AG-57 `bow_smt` re-quote estimate and brightness ratios out of date | **Partly right** | The text ("$20 cheaper", "about $130", "about half ... 40 %") is out of date, and 17 lines and 44 parts is right. Its own estimate of about $164 is not: the reds' real price on the bow/stern quote is about $19 a board-set above the old ones, not $27.50, which puts the board at about $155 for 10, a little more than the through-hole board | Fixed, with about $155, not re-quoted |
| AG-58 TP4056 quote contradicted in four places | **Partly right** | `design.json`, `board.json` and the README still said the TP4056 build was unquoted and U1 unpreviewed: out of date. The "about $35.00" is not: it sits in the dated OSH Park estimate built on the MCP73831 list. The 20.8 for 21.1 cd green is a real slip, wrong when written | Fixed, the $35.00 left as it is |
| AG-59 DRC count 6 against 8; MF-R250 in `board.json` | **Right** | DRC on copies: 8 `pth_inside_courtyard` errors on the through-hole board (6 under J1, plus D13's two leads), 6 on the surface-mount one. The BOM has the MF-R185 | Fixed |
| AG-66 Top-level README: two designs, the only laid-out boards, dates, packages | **Right** | Four designs; more laid-out boards (seven with the bow/stern one); `ai_human_review.md` runs to Dec 13; `requirements.txt` has six direct packages | Fixed |
| AG-69 updatedSimple run-time and candela rounding | **Partly right** | 5.3 and 10.8 h against 5.4 and 10.9 h in the results: right. 17.5 cd is the `--search` figure (coarser step), and 7.3 against 7.4 h comes from two models with different steps: not errors | The hours fixed |
| AG-70 Fuse note: "not checked against D7 and D27" | **Right** | Both are about 40 mm away since the LEDs moved. Its neighbours are D26 and the holder; J2, which the review names, is 23 mm away | Fixed |
| AG-71 `runtime_model.py` docstring and fuse comment | **Partly right** | Both out of date. Its surface-mount fuse number is wrong: C18198340, not C3755779 | Fixed |

### Prompt

The user's request:

```text
have ag run consistency check on repo
```

---

<a id="2026-12-13-updatedsimple-battery-and-led-placement"></a>

## 2026-12-13: updatedSimple battery and LED placement (AG-45 to AG-51)

Claude's check of the 7 findings (AG-45 to AG-51) in [Antigravity's review](antigravity_review.md#2026-12-13-updatedsimple-battery-and-led-placement), made on 2026-12-13 against `a9b8e08` and the commits after it (D13's placement rows were fixed in `0768ea4` while the review ran). Nothing was measured on hardware.

### Summary

- **The holder is the tight part, not the cell (AG-45).** With the reference protected cell (18.6 mm) in the holder, the cell itself clears the tube by about 5 to 7 mm; the holder's end walls are what come near the wall. Worked out again below.
- **Right and fixed:** the 12 red LEDs' rows in the surface-mount board's `cpl.csv`, 0.235 mm off (AG-48). The check also found what the review missed: J2's row on both boards was 3.08 mm off its footprint (y 56.43 against 53.35), probably since the design was drawn; RowKraft's checked file has 53.35. Both fixed (UR-4).
- **Right, for the user to decide:** the holder's clearance (AG-45, UR-1) and its shadow on the green LEDs aft (AG-46, UR-2).
- **Right, minor:** screws for the holder (AG-47), trimming LED leads (AG-49); the holder's missing 3D model (AG-50) was already listed.
- **Not shown:** where the board rests in the tube because of the cell's weight (AG-51).

### Clearance with the reference cell in the holder

Cross-section of the tube at the holder, 56.3 mm bore (radius 28.15), board centred on the tube's axis unless said otherwise, 0.65 mm of side play. The holder's height is 21.3 mm on MPD's datasheet; KiCad has no model of the BH-18650-PC, and the model of its sister part BH-18650-PC2 is 19.0 mm tall, with a cradle of radius 9.0 mm whose floor is 0.1 mm above the board, and side walls 14.5 mm high in the middle of its length. For the datasheet case the cell is taken 2.3 mm higher as well. Every part's height on the other face is read from its 3D model (the switch from its profile, band by band), C1 and C2 at 11 mm and F1 at 15.2 mm from their datasheets. Script: `fit.py` in Claude's scratch folder, not kept in the repository.

| What | Clearance to the wall, centred | With 0.65 mm side play | 55.71 mm bore (−0.25 mm, −20 °C), with play |
| --- | --- | --- | --- |
| Cell 18.6 mm, holder as its model | 7.0 mm | 6.7 mm | 6.4 mm |
| Cell 18.6 mm, holder as its datasheet | 5.0 mm | 4.7 mm | 4.4 mm |
| Cell 19.0 mm (a fat protected cell), datasheet holder | 4.6 mm | 4.3 mm | 4.0 mm |
| Holder end walls, 19.0 mm | 2.4 mm | 2.0 mm | 1.7 mm |
| **Holder end walls, 21.3 mm** | **0.60 mm** | **0.21 mm** | **−0.1 mm: touches, unless the board moves 0.1 mm toward the USB face, which it can** |
| Through-hole board, C1 and C2 (other face) | 1.15 mm | 0.56 mm | 0.3 mm |
| Switch lever (battery face) | 2.6 mm | 2.0 mm | 1.7 mm |

- **The cell is never the limit:** its centre is only 6 mm off the axis and about 10 mm above the board, inside the holder's walls.
- **Where the board can sit:** a 55 mm board in this tube is not held on the axis by its width alone; it can move toward either face until a part touches the wall. Toward the battery face it can move 0.74 mm with the datasheet holder (3.0 mm with the model's height) before the holder's ends touch; toward the USB face 2.4 mm on the through-hole board (C1 and C2 touch) and 5.2 mm on the surface-mount board. So the board fits in every case worked, cold and with the tube 0.25 mm small, but with the datasheet holder the end walls may rest on the tube.
- **The README's "about 1 mm at 9.4 mm off-centre in a 55 mm bore" does not hold:** in a 55 mm bore the 21.3 mm holder touches at about 5.9 mm off-centre. The figures above replace it.
- **Measure a holder:** its height and the shape of its end walls' top corners (a chamfer gives room) settle AG-45.

### What to do next

1. Measure an MPD BH-18650-PC (height, end-wall corners, cavity length with the reference cell in it) before ordering boards (UR-1, UR-3).
2. Decide on the green shadow (UR-2): run the light model with the holder as a box, or try a board in a tube.
3. Check the red LEDs and J2 in JLCPCB's placement preview at the next quote.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-45 Holder corner close to the wall; README's figure optimistic | **Right** | The geometry checks: 0.60 mm centred, 0.21 mm with side play, at the datasheet's 21.3 mm. The README's figure does not hold. With the cell in place the cell itself has 5 to 7 mm; only the holder's ends are tight. The board can also move a little toward the USB face, which gives room | Clearance worked out (above); README corrected; measure a holder (UR-1) |
| AG-46 Holder shadows the green LEDs aft | **Right** | The angle checks: from the inner green column (x 112.47) to the holder's wall (x 123.05) and its height, direct light past about 29° aft of abeam is cut on the surface-mount board, about 40° on the through-hole one. Red has no such shadow. How much dimmer green gets at 22.5° abaft the beam, the edge of its sector, is not known: the tube's glow is lit by reflected light too | For the user (UR-2) |
| AG-47 Cell length unverified; no screws for the holder | **Partly right** | The cavity length was already an open item. The holder's two 3.2 mm holes are on the board and no screws are in the parts lists: right. "No clip or strap" overstates it: the cell is held by the holder's contact springs, as in every 18650 holder | Screws noted (UR-3) |
| AG-48 Red LEDs 0.24 mm off in `cpl.csv`; D13 stale | **Right** | The rows used each LED's pad midpoint, but `LED_PLCC_2835_REV`'s pads are off-centre; d18650 uses the footprint origin for the same part. D13's rows were stale at `a9b8e08` and fixed in `0768ea4` while the review ran. Missed: J2 3.08 mm off on both boards | All 12 red rows and both J2 rows set to the footprint position; every other row checked (UR-4) |
| AG-49 LED flanges against the other face's pads; bottom LEDs near the edge | **Right** | 3.80 mm from LED centre to the other face's pad, with a 2.9 mm flange radius and a 0.9 mm pad: they touch. Both pads are ground and the flange is plastic; only a lead left long or a big fillet would tilt the LED. 1.1 mm to the bottom edge is inside the tube's 4.5 mm spare length | Trim leads flush before fitting the other face (UR-5) |
| AG-50 Holder's 3D model missing | **Right** | Already in the README's open list | None |
| AG-51 Cell's weight biases the board toward the tight side | **Not shown** | The masses are guesses and which way the board rests depends on how the light is mounted and held; the board's room to move is worked out above instead | None |

### Request

The user asked: "in subagent add port/starboard labels and the bow pointer labels near the top to all updatedSimple variants. have ag-n review battery and led placement for these boards", and after the review: "yes, do both. Also run clearance calculation with reference protected cell installed."
