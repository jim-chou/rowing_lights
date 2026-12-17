# d18650: top area as on bowstern_smt, plan (2026-12-16)

User request, 2026-12-16: make the top area of the d18650 board look like `updatedSimple/bowstern_smt` in the number and places of the sockets and in the type of switch that turns the light on. Move SW1 down as little as possible and make it choose bow or stern, in place of the jumper.

This is a plan. Nothing in it has been simulated or drawn yet. Where the simulation, DRC or a render disagrees with it, change the plan and say so here.

## What changes

| Item | Now | After |
|---|---|---|
| On/off | SW1, sealed push button, through flip-flop U6 | SW3, lever microswitch Omron V-154-1C25, pressed by the lid, carries the LED current |
| Bow/stern | J4, jumper | SW1, the same push button, through flip-flop U6; J4 removed |
| Sockets | 2 USB-C side by side at the bow end (J1, J2) | USB-C in each top corner (J1 bow, J2 aft), USB-B J5 in the middle |
| 8 hours / 4 hours | J3, jumper | J3 stays, moved out from under the lever switch |
| 3.0 V cut-off | U9 clears U6, light stays off | the same behaviour, held by two gates of U5 |

New references are SW3 and J5, so that SW2 (the old mode button) and J4 keep their meaning in older records.

## Circuit

**Power path.** VBAT → SW3 → VSW (new net) → Q6 source → VLED. Take the contact pair that closes when the lever is pressed (pin 2 COM on VBAT, pin 1 NO on VSW; corrected 2026-12-17, the first version had them swapped; pin 3 NC is not brought to the board, as on bowstern_smt). The contacts are silver and want about 160 mA or more at 5 V, so they carry the load and not a logic signal.

**Q6 gate.** C15 moves from VBAT to VSW (gate to source), so each closing of the lever starts softly whatever the latch holds. R25 goes to the cut-off latch instead of PWR_N.

**Cut-off latch**, from the two gates that already square up PWR_CLR (U5.11→10, U5.13→12):
- R23 (100k) moves from VBAT to U5.12, so the pair holds its own state.
- U9 pulls PWR_CLR low below 3.0 V: U5.10/13 goes high, Q6 off, and it stays off when the cell recovers.
- U5.10/13 (high = off) drives Q6's gate through R25.
- C13 (100nF) moves its other end from GND to VSW: closing the lever sets the latch on.
- A bleeder (100k, reuse R45 with the new value) from VSW to GND lets VSW fall when the lever opens, so the next closing sets the latch again.
- Add about 1k in series with C13 only if the simulation shows more than about 10 mA into U5.11 or U9.

**Bow/stern toggle.** SW1, R20, C10, U5.1→2 and U6's clock stay as they are. U6 keeps D = ~Q; its ~Q net becomes MODE_SEL into U5.3 (high = bow). J4 goes.
- Power-on state is bow: U5.9 gets R21 (100k) to GND and C11 (100nF) to VBAT; U5.8 drives U6 ~CLR.
- The choice is held only while a cell is fitted. After a cell change, or after the cell's protection trips, the light is back on bow.
- **Must hold:** a knock that breaks the cell contact for some tens of ms must not turn a stern light into a bow light. Simulate gaps of 1 to 100 ms in stern with the light on. If the mode is lost in a gap shorter than the one U9 rides through, hold up the supply of U5 and U6 (small Schottky and capacitor) and simulate again.

**USB-B.** J5 pin 1 → VBUS_J5 → its own SS54 (C22452) → VBUS; pin 4 and shell GND; data pins open. No CC resistors. J1 and J2 keep their circuits.

**Simulate** (ngspice, new `sim/lever.py`, in the style of the others): lever closing with bounce; inrush through the lever and dip on VBAT; cut-off latched with the cell rebounding; reset by opening the lever; closing with a cell under 3.0 V; cell fitted with the lever open and pressed; cell-contact gaps; mode button with bounce; pin currents on U5, U6 and U9. Standby current with the lever open, and with the cut-off latched.

**After the first simulation (2026-12-17).** The circuit above turned stern into bow after a cell-contact gap of 5 ms or more, and put up to 288 mA into U5.11. Two changes: a 1k in series with C13, and a supply VLOGIC for U5 and U6 (SD103AWS from VBAT, 1 uF to GND), which also feeds U6 ~PRE, C11 and R20. With the Schottky and the capacitor the mode was kept in every gap from 1 to 100 ms. Not taken: pulling VSW to GND through SW3's NC contact, because the footprint has no pad for it and the 100k bleeder resets the latch within 30 ms.

## Parts

- **SW3:** Omron V-154-1C25, by hand, two M3 screws, on the battery face. Footprint: a copy of `RowKraft:SW_Vsize_Flat_Bottom` in `bow_light_fp`, without its two spare 1.0 mm holes (unused on RowKraft, and one would hit J1's peg) and with a courtyard circle round each nut on the USB face (AG-142).
- **J5:** TE 292304-1 (C86462), stainless shell, **by hand after assembly**, off the JLCPCB files as on bowstern_smt (UX-24). Pins cut flush before SW3 is fitted.
- **J1, J2:** stay Amphenol 12401598E4#2A. bowstern_smt uses a GCT part with gold-flash contacts; the d18650 sockets were chosen for 30 µin gold and longer legs (DA-26, DO-17), and they fit the same places.
- 3D models from bowstern_smt: copy only the generated ones, with their entries in SOURCES.

## Places

Frame: the drill origin (outline x 0.8 to 55.8, y 0 to 109; KiCad absolute = +40, +15). The USB face of bowstern_smt is F.Cu and here it is B.Cu, so **x is mirrored**: x here = 55.8 − (x from bowstern_smt's left edge), y the same. The bow edge is on the left of bowstern_smt's F.Cu and at x 55.8 here, so both boards look alike in the hand.

| Part | Side | Place |
|---|---|---|
| J1 USB-C, bow | B | centre x 49.5, mouth flush with the top edge as now (y 5.23) |
| J2 USB-C, aft | B | centre x 9.3, y 5.23 |
| J5 USB-B | B | pins 1 (29.15, 14.28), 2 (26.65, 14.28), 3 (26.65, 12.28), 4 (29.15, 12.28); shell (21.88, 9.57) and (33.92, 9.57) |
| SW3 lever | body on F | footprint on B; screws (40.75, 5.44) and (17.6, 13.36); pin 1 NO (50.35, 14.66); pin 2 COM (37.35, 21.9). Body about x 14 to 44, y 0 to 19 |
| SW1 button | F | x about 9.3, **turned 90°**, y about 4.9 (now 9.4, 4) |

**SW1.** Turned 90° it fits between J2's four shell legs, which come through at x ±4.5 and ±4.1 of J2's centre. Then it moves down only about 1 mm. Left as it is, its pads would hit the legs and it would have to go down about 7 mm. Check the pads against the legs, the solder on them (DF-6) and J2's two pegs (y about 9.6).

**Has to move:** J3 (under SW3; put it on F in the free area between BT1 and the LEDs, reachable with the lid off, cap clear of SW3's terminals); D20 and D24 (under the corner of SW3; about 2.5 mm down, back to back still); FID1, FID2, FID4; D31 and D32 (B, between J2 and J5, about x 17.2, clear of the nut at (17.6, 13.36)); R36 to R38, R7; J1's and J2's diodes, CC resistors and bleeders as needed. Other parts stay unless the routing needs them.

**Edge zone.** J1 and J2 in the corners break the 4 mm zone, as on bowstern_smt. That is on purpose: record it beside BT1's exception in `design.json` and `AGENTS.md`. Everything else keeps the zone.

**Labels.** F: "On/Off" goes; SW1 gets "BOW / STERN"; the J4 labels go; J3's move with it; the BOW arrow and the starboard colour label need new places. B: charge labels with D31 and D32, the BOW arrow and the port colour label. Add "OFF TO CHARGE" only if charging with the light on is not allowed here (DO-22).

**Tracks.** VBAT to SW3, VSW and VLED carry the LED current: at least as wide as Q6's present feed, with at least as many vias. Each VBUS path as DL-29.

## Order of work

1. Schematic, then the simulation, then the board: ERC, DRC, `fab_check.py`, renders of both faces.
2. Fab files (`cpl.csv` rows by hand, `bom.csv`, gerbers), notes, records, simulation results.
3. New JLCPCB quote from the committed fab files (user, 2026-12-16; quote only, nothing in the cart), then `quote.md`, `quote_lines.json`, the costs and the report.
4. Review of the whole diff, pull request.

## What the user should know

- The light is on whenever the lid is closed, as on RowKraft, and off with the lid off.
- Bow or stern is chosen with the lid off, while the light is dark: hold the lever down with a finger to see which it is.
- SW3 is not sealed. A lever switch was the second most common failure in the field on the RowKraft lights, and this board had left it for a sealed button (`common/enclosure/`).
- SW3 and J5 are soldered by hand.
