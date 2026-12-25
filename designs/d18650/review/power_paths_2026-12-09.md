# Power-path analysis: battery to drivers, drivers to LEDs (2026-12-09)

Scripts: `sim/paths_dump.py` reads the routed board (KiCad python, read-only) and `sim/paths.py` (repo venv) solves it. Results are in `sim/results_paths.json`.

**Update 2026-12-24 (long and wide tracks rounded, DL-34), from `sim/results_paths.json`:** the copper drops 54.6 mV in nav and 43.4 mV in stern (55.9 and 44.3 before), with VBAT to the switch 38.6 mm and VSW 57.1 mm long. The driver input voltages, the hottest charging track and the via current of the next paragraph still hold to the digits given.

**Update 2026-12-17 (lever switch, DA-30, DL-31), from `sim/results_paths.json`:** the supply now goes from Q2 to the lever switch SW3 on VBAT (40 mm) and from SW3 to Q6 on VSW (60 mm), in place of 6 mm from Q2 to Q6. At a 3.0 V cell the drivers see 2.76 V in nav and 2.84 V in stern; the copper drops 56 mV in nav and 44 mV in stern. SW3's contact, about 20 mΩ (15 mV in nav), is not modelled. While charging, the hottest track rises 4.1 °C and no via carries more than 0.57 A. The tables below are from older layouts.

**Update 2026-12-11, later (port side tidied, DL-24), from `sim/results_paths.json`:** at a 3.0 V cell the drivers see 2.79 V in nav and 2.85 V in stern. The copper drops 28 mV in nav and 26 mV in stern. The narrowest supply track to a driver is 0.8 mm (0.3 mm before). While charging, the hottest track rises 5.0 °C and no via carries more than 0.50 A. The LED current error from the GND offset is at most 0.2 %.

**Update 2026-12-11 (layout turned round, DA-27):** at a 3.0 V cell the drivers see 2.79 V in nav and 2.84 V in stern. The copper drops 35 mV in nav and 39 mV in stern, and cell + to Q2 only 2.7 mV, because Q2 is now next to the cell's contact. While charging, the hottest track rises 8.0 °C (a 0.6 mm piece of BAT_N) and no via carries more than 0.51 A. The two red strings differ by 0.4 %, and the LED current error from the GND offset is at most 0.74 %. Positions and lengths below are from the older layouts.

**Update 2026-12-10 (8 hour jumper, DA-22, and R17 7.5 Ω, DA-21), from `sim/results_paths.json`:** at a 3.0 V cell nav draws 0.77 A and stern 0.50 A; the drivers see 2.77 V and 2.84 V; the GND return is at most 2.9 mV; LED current error from GND offset is at most 0.6 %. Green now runs at 66 mA and stern at 105 mA. The new tracks to Q9 and Q10 drop under 0.2 mV. The text and tables below are the run before that.

All current figures below are for the board as it stood on 2026-12-09 (144 vias; DRC 0 errors, 0 warnings, 0 unconnected, parity 0) and were regenerated on 2026-12-09 after the last rerouting (DA-18, after DA-15 to DA-17) and with the 117 mA stern current (R9 5.1 ohm). Arcs are modelled as short chords. The findings keep the figures from the time of each fix.

## Method

- **Traces:** each net is solved as a resistor network of its own tracks, vias and pads, with every load current applied at once. Shared trunks and branches are therefore handled exactly.
- **Copper:** 1 oz (35 um), 0.491 mohm per square at 25 °C. Resistance rises about 0.4 % per °C.
- **Vias:** all 144 are 0.3 mm drill / 0.6 mm pad. Assuming 20 um barrel plating on a 1.6 mm board:
  - 1.56 mohm and 1.3 nH each;
  - 1.45 A for a 10 °C rise (IPC-2221 external fit), or 0.73 A using the conservative internal-layer constant.
- **GND return:** solved on a 0.2 mm grid of the real copper, covering both pours, tracks and pads joined by the GND vias. The return currents go in at the driver and sense-resistor pads and come out at U2's VM pins, where GND meets the cell's protection switch. A 0.4 mm grid gives 7 % less, so the true values are a few percent higher.
- **Heating:** IPC-2221 external-layer chart fit, applied to each segment at its solved current.
- **Inductance:** microstrip over the other layer's pour (1.53 mm FR-4, εr 4.5), summed along the main current path, plus 1.3 nH per via. This is rough, because the opposite pour is broken up in places.
- **Worst-case currents:** cell at the 3.0 V cut-off, 85 % boost efficiency.

| Mode | Red input | Green/white input | From the cell |
|---|---|---|---|
| Nav | 0.557 A (111 mA at 12.8 V) | 0.245 A (78 mA at 8.0 V) | 0.80 A |
| Stern | off | 0.564 A (117 mA at 12.3 V) | 0.57 A |
| Charging | | | 1.5 A into the cell |

## Battery to drivers

| Path (nav, 0.80 A) | Main path | Width | Vias in series | Drop | Loss | Hottest segment | L |
|---|---|---|---|---|---|---|---|
| Cell + (BT1) -> Q2, BAT_RAW | 19.9 mm | 0.8 mm | 1 group | 10.2 mV | 8 mW | +1.2 °C | 11 nH |
| Q2 -> Q6, VBAT | 6.6 mm | 0.8 mm | 2 groups | 4.4 mV | 4 mW | +1.2 °C | 4 nH |
| Q6 -> L1 (red), VLED | 37.7 mm | 0.8 / 0.6 mm | 2 groups | 23.0 mV | 20 mW | +1.9 °C (0.6 mm piece) | 22 nH |
| Q6 -> L2 (green/white), VLED | | | | 29.8 mV | | | |
| U2 -> cell - (BAT_N) | 10.3 mm | 0.7 / 0.8 / 1.0 mm | 0 | 5.1 mV | 4 mW | +1.5 °C | 6 nH |
| GND return, drivers -> U2 (pours) | | | | 3.3 mV | | | |

In stern (0.57 A, red off), the VLED run to L2 is 83 mm long: Q6 is near the top and L2 near the bottom. It drops 32 mV and has about 47 nH.

### Voltage at the drivers, cell at 3.0 V

| | Nav | Stern |
|---|---|---|
| Copper (tracks, vias, GND pours) | 53 mV | 48 mV |
| Q2 + Q6 (AO3401A, 85 mohm max each at about -2.5 V gate drive), U2 (45 mohm), holder contacts (20 mohm, estimate) | 189 mV | 133 mV |
| **Driver VIN** | **2.76 V** | **2.82 V** |

- The copper accounts for about a fifth of the drop. The two P-FETs, which get only about 3 V of gate drive at the cut-off, account for most of it.
- At a 3.0 V cell the TPS61165 sees about 2.75 V. That is below its 3.0 V rated input range but above its UVLO (2.2 V typical, 2.5 V max), so it keeps running, just outside the guaranteed specs.
- Input current also rises as VIN falls. This is already counted above.
- To keep the drivers inside 3.0 V, either:
  - stop at a 3.25-3.3 V cell (about 6-8 % less runtime on an NCR18650GA, from its discharge-energy curves traced on 2026-12-09; first estimated here as 2-4 %), or
  - accept it: the regulation loop does not depend on VIN, and the switch current limit (1.2 A typ) still covers about 0.85 A peaks.
- With typical FET values (about 55 mohm) the drivers see about 2.85 V.

### Findings

1. **Power-layer changes were single vias; fixed 2026-12-09.** As first routed, each of these was one 0.3 mm via carrying the full 0.80 A in nav and 1.5 A while charging. Vias were added in two rounds, all 0.3/0.6 mm and joined by 0.6-0.8 mm stubs on both layers:
   - round 1: one or two beside each (11 vias);
   - round 2: more per group, to a target of at most **0.25 A per via in nav and 0.5 A while charging** (12 vias).

   Current does not split evenly: the via where the trace arrives takes the most, so some groups need more vias than the simple ratio suggests.

   | Net | Original via | Vias now | Worst via, nav | Worst via, charging | Meets target |
   |---|---|---|---|---|---|
   | BAT_RAW | (41.22, 27.60) | 5 | 0.21 A | 0.39 A | yes |
   | VBAT | (28.50, 40.45), moved to (28.08, 41.47) | 5 | 0.22 A | 0.42 A | yes |
   | VBAT | (25.79, 38.88), removed | 6 | | | yes |
   | VLED | (32.83, 34.43) | 4 | 0.24 A | | yes |
   | VLED | (35.55, 57.33) | 4 | | | yes |
   | BAT_N | both groups removed; BAT_N now has no vias on its current path | 0 | | | yes |

   The figures in a row with blanks are covered by the worst via on the same net. All vias are within the 1.45 A IPC rating while charging.

   **BAT_N at U2 (reworked 2026-12-09).** After round 2, the U2 pin 2 group still carried 0.49 A per via in nav and 0.92 A while charging. U2's GND pins and the DW_VCC traces boxed it in, and one via sat inside the pin 2 pad. It was reworked so the battery-negative current stays on F.Cu:
   - **BAT_N:** runs from U2 pin 2 east under U2's body, between pins 4 and 5, to the existing F.Cu trace to BT1. It is 0.7 mm wide under U2 and 1.0 mm after that.
   - **Removed:** the B.Cu BAT_N trunk and all six BAT_N vias, both groups, including the via in the pin 2 pad.
   - **DW_VCC:** the loop under U2 is replaced by a 0.3 mm B.Cu run between two new vias, from C3 pin 1 to U2 pin 3.
   - **U2 GND:** the F.Cu link between pins 4 and 5 is removed. Each pin connects to the F.Cu pour, pin 5 keeps its via, and pin 4 gets a new GND via.

   Results:
   - BAT_N drop is 5.1 mV in nav (was 5.4 mV) and 9.5 mV while charging.
   - The 0.7 mm piece under U2 warms 1.5 °C in nav and 6.2 °C at 1.5 A charging.
   - The GND return and sense offsets are unchanged.

   **Vias moved out of SMD pads (2026-12-09).** 45 vias sat inside small same-net SMD pads, where solder can wick down the hole. The clean-up:
   - **Moved (35):** each now sits next to its pad, 0.2 mm or more from any pad. It is joined by a short stub on both layers, as wide as the widest track it served (0.3-0.8 mm).
   - **Removed (1):** the VBAT via in R10 pin 1, the hub of the (25.79, 38.88) group. The VBAT group by C15 got one extra via at (27.00, 42.20) instead. Without it, the via there would reach 0.27 A in nav and 0.50 A while charging.
   - **Kept on purpose (4):** the BAT_RAW vias in BT1's large pad 1.
   - **Left in pad (4), no clear spot within 3 mm even at 0.15 mm clearance:** U4 pin 4 (GND, boxed in by VLED on F.Cu and COMP_GW on B.Cu), R20 pin 1 (VBAT), J2 B5 (J2_CC2, at the USB-C) and R25 pin 1 (PWR_N). Ask the fab to tent or plug these, or reroute their neighbours by hand.

   The via count stays at 132: 36 removed and 36 added. DRC is unchanged.
2. **The VLED piece necked to 0.3 mm is widened; fixed 2026-12-09.** The 5.3 mm F.Cu piece from (32.83, 34.43) to (32.83, 39.74), left by Freerouting's neck-down, was replaced by a jog 0.35 mm to the right: 0.5 mm for the first 0.5 mm (next to a BAT_N track) and 0.8 mm for the rest. Its heating fell from +6.1 °C to about +1.2 °C. The 0.6 mm run that follows, at +1.9 °C, is now the warmest VLED copper.
3. **The GND return is negligible.** (Since the fuller pour of 2026-12-10 the drop is 2.5 mV instead of 3.3 mV; the rest holds.) The pours bring each driver's GND within about 3 mV of U2. The sense resistors' GND pads sit within 1 mV of their IC's GND pin, so the LED current error from GND offset is about 0.6 % or less (rerun 2026-12-09 after the in-pad vias were moved, and again after the snubbers R34/C25 and R35/C26 were added; the second run moved the green/white figures by under 0.1 %):

   | Mode | Red | Green/white |
   |---|---|---|
   | Nav | -0.21 % | +0.42 % |
   | Stern | | -0.52 % |

4. **Supply-path inductance**, about 22 nH (nav, to L1) and 47 nH (stern, to L2) on VLED, is decoupled by C4/C7 (10 uF since the 2026-12-09 part-number merge, was 4.7 uF) at each driver. The trunk carries only the DC input current, and the switching ripple stays in the local loop (see `routing_2026-12-09.md`).
5. **Charging (1.5 A):**

   | Path | Drop | Loss | Heating |
   |---|---|---|---|
   | L3 -> Q2, VBAT | 24 mV | 37 mW | +5 °C on 0.8 mm |
   | Q2 -> cell +, BAT_RAW | 19 mV | 29 mW | +5 °C on 0.8 mm |
   | Cell - -> U2, BAT_N | 9.5 mV | 14 mW | +6.2 °C on the 0.7 mm piece under U2 |

   The charger's BAT sense (R32) is taken at C24/L3, so these drops only lengthen the constant-voltage phase slightly. They do not change the 4.2 V end point at the cell by more than about 50 mV at full current, falling to zero as the current tapers.

## Drivers to LEDs

All of these carry 55-120 mA. Drops are a few millivolts against 8-13 V outputs, and no segment warms by more than 0.03 °C.

| Path | Current | Main path | Width | Vias | Drop |
|---|---|---|---|---|---|
| VOUT_RED: D34 -> both red strings | 111 mA | 80 mm | 0.6 mm | 4 | 6.5 mV |
| Red string 1 LED-to-LED links (D4-D9) | 55.5 mA | 4.2 mm each | 0.6 mm | 0 | 0.2 mV each |
| RED1_K: D9 -> R12 | 55.5 mA | 43 mm | 0.3-0.6 mm | 4 | 2.5 mV |
| Red string 2 links (D12-D17) | 55.5 mA | 4.2-26 mm | 0.6 mm | 0 | 0.2-1.2 mV |
| RED2_K: D17 -> R13 | 55.5 mA | 39 mm | 0.6 mm | 4 | 2.1 mV |
| FB_RED: R12/R13 -> R14/R15 | 111 mA | 5 mm | 0.6 mm | 0 | 0.4 mV |
| VOUT_GW -> green string (nav) | 78 mA | 80 mm | 0.6 mm | 3 | 5.5 mV |
| Green links, GREEN_K -> Q4 | 78 mA | 21-24 mm | 0.6 mm | 0-3 | 1.3-1.9 mV |
| VOUT_GW -> R18/R19 (stern) | 117 mA | 11 mm | 0.6 mm | 0 | 1.3 mV |
| White string 1: WH1_A ... D26 | 58.5 mA | 42-77 mm per link | 0.6 mm | 2-4 per link | 2.2-3.9 mV per link |
| White string 2: WH2_A ... D27 | 58.5 mA | 44-101 mm per link | 0.25-0.6 mm | 1-2 per link | 2.3-6.5 mV per link |
| WHITE_K: D26/D27 -> Q5 | 117 mA | 30 mm | 0.6 mm | 4 | 3.7 mV |

- **String balance:** after RED1_K and RED2_K were rerouted (below), the copper in each red string totals 0.12 ohm, so the strings are balanced. Before, string 1 had 0.23 ohm against 0.13 ohm, about a 1 % imbalance against the 10 ohm ballasts (R12, R13).
- **RED1_K and RED2_K rerouted (2026-12-09):** RED1_K ran 103 mm with 6 vias, round by the USB end of the board; RED2_K ran 44 mm with 4 vias. Both were rerouted with a small grid router on a scratch copy, then applied with Konnect: RED1_K is now 43 mm with 4 vias (0.6 mm wide except 4.4 mm at 0.3 mm, past D9 and between the RED2_K vias), RED2_K 39 mm with 4 vias at 0.6 mm. The two nets cross between the LEDs and R12/R13, so a few vias remain. No via sits in a pad. Board via count 132 -> 130; DRC unchanged. (141 vias after the later reroutes.)
- **White strings:** they are balanced by their own 10 ohm ballasts (R18, R19) in the same way. Their longer copper (up to about 0.3 ohm per string) is still under 1 %.
- **FB tap:** the FB pin taps the sense-resistor node with no current in the tap, so there is no added error there.
- **Vias:** all LED-side vias carry 120 mA or less, under a tenth of their rating.

## Recommended changes

1. Done 2026-12-09: vias added on BAT_RAW, VBAT and VLED, and BAT_N re-routed on F.Cu at U2. Every power via now meets 0.25 A in nav and 0.5 A while charging, and BAT_N needs no vias.
2. Done 2026-12-09: the 0.3 mm VLED piece widened to 0.5/0.8 mm.
3. Optional: raise the low-battery cut-off to about 3.25 V so the drivers stay within their 3.0 V rated input, or confirm on the bench that both drivers hold regulation at a 2.75 V input.
