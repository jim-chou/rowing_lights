# Response to Antigravity's review

Claude's check of the 30 findings (AG-1 to AG-30) in [antigravity_review.md](antigravity_review.md), made on 2026-12-10 against commit 04a7c3e. Antigravity reviewed an earlier state (commit 4bc199d with changes on top), so a few details have moved on: the USB-C sockets are new and the JLCPCB quote is now $279.61.

The checks used the repository's files and simulation results, and the datasheets of U1, U2 and D30 read online. Nothing was measured on hardware, and the long simulations were not run again.

## Summary

- **d18650: nothing found that stops an order of prototypes.** The one possible fault that could have stopped the charge lights working, reversed LED pins on the charger (AG-3), is not there: the datasheet shows them wired as they are on the board.
- **Preliminary board: do not pay for the PCBWay order as it stands** (AG-14, W1279800AS1V1). Its files are from before the fixes made later that day. Cancel it or upload the current files. The order's present state at PCBWay was not checked.
- **The lights still do not meet the COLREG cut-off across the bow** (AG-2, AG-16). This was known for d18650 and missing from the preliminary design's records. The tube decides it, not the board.
- **New and useful:** the charger's input margin at plug-in (AG-5), the driver's low-voltage stop (AG-9), current into U2 from a reversed cell (AG-10), the green limit (AG-28), the old battery temperatures (AG-24) and the PCBWay order.
- **No schematic, board or fab file was changed.** The actions were records, report text, one small calculation and extra tests for the first boards.

## What to do next

1. Cancel or replace the PCBWay order (AG-14).
2. On the first d18650 boards, add these to the bench checks (DO-5): 4.20 V at the end of charge and both charge LEDs, VBUS when a live USB cable is plugged in, charging from weak supplies, red light near a 3.0 V cell, the green LEDs' colour, and one board with its cell put in backwards.
3. Measure a real tube before changing LEDs or currents (DO-3, CS-3).

## d18650

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-1 Nav runtime 4.7 h, not 6 h | Right, known | DO-1. No 18650 cell reaches 6 h at full brightness; the 8 hour jumper is for boats under 12 m | None |
| AG-2 No sector cut-off; the report overstates the fin | Right, mostly known | DO-16 is open, not decided as the review says. The wording was too kind: with the fin, 0.5 cd of red and 0.6 cd of green are left at 20°, and about 2 cd at 10°. The suggested septum on the centreline would not help by itself: the board already closes the centreline, and the stray light is the frosted wall's own glow. It takes a screen outside, and a clearer tube | Corrected the report, DO-16 and the ISO 19009 note |
| AG-3 Charger LED pins possibly reversed | **Wrong** | The IP2312U datasheet (V1.0, page 9, Fig. 5) draws each LED from pin to ground: the pins source current, as D31 and Q8 need. It also shows the charge-voltage resistor sharing pin D1 with the LED, and no resistor means 4.20 V | Recorded as DO-20; both are checked on the first board |
| AG-4 2 nm not reached through some walls | Right, known | DO-3. The 4.4 cd in DA-5 is the figure at the time of that decision, and the row points to the newer one | None |
| AG-5 Surge diode D30 clamps above U1's limit | Partly right | D30 starts to conduct at 6.4–7.0 V and holds 9.2 V at 21.7 A; U1 allows 6.5 V, or 9 V for under 10 µs. The board does have the damper U1's datasheet recommends against plug-in spikes (R28, C23). Calculated: with ordinary cables on a 5.0–5.25 V supply the input passes 6.5 V for at most 3 µs; with a very low resistance cable for 16–27 µs, below 9 V. The diode would not save U1 from an adapter that holds too high a voltage | Added `designs/d18650/sim/hotplug.py` and DO-18: measure it; add an over-voltage cut-off on the next version if needed |
| AG-6 Cell 60.8 °C in the hot case; thermistor reads warmer than the cell | Figures right, not new | DO-8 gives 54–61 °C, and you accepted it. The thermistor does slow charging early in warm weather, on the safe side, and the limits in DO-7 already include it | None |
| AG-7 No conformal coating | Right, known | DO-15, optional, priced | None: your decision |
| AG-8 USB-C asks for the default current, charger draws about 1.25 A | Right, known | The charger lowers its current when the supply sags. A supply of 1.5 A or more charges at full speed | Added weak supplies to DO-5 |
| AG-9 Driver could stop before the cell cut-off | Right, small | TI allows the drivers' low-voltage stop to be as high as 2.5 V; the simulation uses the typical 2.2 V. With every limit stacked, U3 would stop at about a 3.04 V cell, against a cut-off at 2.94–3.06 V, so red could blink in the last minutes | Noted in DL-15 and DO-5 |
| AG-10 Reversed cell drives U2's supply pin | Right, small | About 7 mA flows through R8 into a pin rated for -0.3 V; `revpol.py` leaves it out. U2's datasheet lists reversed-battery protection as a feature, but gives no current for this pin. The brief -8.4 V on its VM pin was known (DA-18) | Noted in DA-18; one board to be tested with the cell reversed |
| AG-11 Stern brightness scaled, not modelled | Mostly answered already | `screens.py` traced the present white LEDs: at least 13.2 cd over the stern sector at the reference wall, matching the report's 13 cd. The jumper dimming the stern light too is known | None |
| AG-12 R36 and R39 in the edge zone; tight cell clearance | Right, known | DL-17. The tube's bore is still to be measured (CS-3) | None |
| AG-13 Mismatches in the report text | Partly right | The fin and green limit were wrong. 3.15 against 3.16 cd is the difference between two runs of a random-ray model. The text check is off for d18650 on purpose, and its cost figures are checked by hand (`AGENTS.md`) | Fixed the first two |

## Preliminary design

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-14 PCBWay order is out of date | **Right, important** | The order went in at 8:05 am on 2026-12-08. The fixes for flat packs (R25), the turn-on dip (R26, C23) and the overloaded red LEDs (D32, D33, R2, R4) came at 11:06 am and 1:40 pm. The submitted parts list has none of them. The quote file said to upload again but not plainly that the order must not go ahead. The narrow solder mask at U5 and U8 was known (PX-13) and is workable | Warnings in BO-1, the PCBWay quote file and the mask colour note |
| AG-15 No battery temperature check while charging | Right, already decided | PX-15: you decided against a thermistor, with charging at 10–35 °C in the open. The 46.9 °C figure is for a closed tube, where the sockets cannot be reached. Charging below 10 °C still depends on the user | None |
| AG-16 No sector cut-off; 2 nm fails warm | Right | 2 nm when warm was known (PX-16). The cut-off had never been recorded for this design. Calculated now: about 3 cd of each colour 30° onto the wrong side | Added PX-17 and a paragraph in the report |
| AG-17 Slow edges into U5 and U8; capacitors on U5's outputs | Right, overstated | Both are outside the datasheet, and the earlier review gave 10 ms where one is 100 ms. A clear input that chatters only clears again, and the output surge lasts a few µs, so a prototype should work | Corrected the earlier review (N4); PX-18 |
| AG-18 Nav runtime 5.1 h; green too dim for its rating on the 1 nm option | Right, known | PR-S2, PR-S8 | None |
| AG-19 Thin margin on boost diodes and inductors | Right for a next version | The diodes are rated 40 V against an open-LED limit of up to 39 V. Inductor peaks are 0.5 A in simulation against a 1.05 A rating; only a fault reaches the 1.44 A switch limit | PX-18 |
| AG-20 Battery plug may be wired the other way round | Right, small | The board has a "+" at the right pin and survives a reversed pack, but the light stays off until the wires are swapped | Added PX-19 |
| AG-21 No conformal coating | Right, known | As AG-7 | None |
| AG-22 Cut-off with little hysteresis | Right, known | PR-S5. The flip-flop latches, so it does not chatter; d18650 has the better circuit | PX-18 points to it |
| AG-23 No leakage with USB unplugged | Agreed | Not a fault | None |
| AG-24 Old 49 °C temperatures in `design.json` | Right | The report text was already correct | Replaced with the 43 °C results |
| AG-25 Two light models in one report; joint counts | Noted | The report says which model each table uses. The 236 joints are labelled surface-mount only, so leaving out the through-hole pins is correct | None |

## Both designs

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-26 Tube never measured; model leaves out board thickness | Right, mostly known | CS-3, DO-3. The tube's unknowns are far larger than the 1.6 mm board's effect | None |
| AG-27 Simulations leave out some worst-case limits | Right | See AG-9, AG-10 and AG-17. Testing boards tells more than refining the models | Extra bench checks |
| AG-28 Green limit is about 508–509 nm, not 510 | Right | Our own `chroma.py` gives 508 nm inside and 510 nm outside, for LEDs of ordinary spectral width. The green LEDs' groups run to 512.5 nm and JLCPCB cannot choose one | Corrected both reports and the tube test plan; added DO-19 |
| AG-29 Option B costs leave out spares and coating | Right, small | `cost_model.py` says so itself. A quote for the split boards is needed before choosing Option B | None |
| AG-30 Preliminary design lacks `netlist.md`; its quote counts lag | First part right | The quote file already gives the current counts (33 part numbers, 89 surface-mount, 1 through-hole) | Generated `netlist.md` |

## Which board first

I agree with Antigravity: d18650 first. It already has the fixes that PX-18 lists for the preliminary board.
