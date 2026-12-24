# Simulations of the powerOnly board

All three scripts use KiCad's `ngspice.dll` through `common/sim/ngs.py` and generated models (`../board/kicad/models/SOURCES.md`). Nothing has been measured on a board.

| Script | Does | Time | Results |
| --- | --- | --- | --- |
| `power_path.py` | Button to 12 V at J4 and off again for eight cases of light, cell voltage and tolerance; charging from USB; run time | about 20 s | `results_power_path.json` |
| `inductor.py` | Peak and RMS current in L1, switching simulated, at twelve loads and cell voltages, an overload and while charging, each with typical and worst-case figures | about 10 s | `results_inductor.json` |
| `models.py` | Checks each part's model against its datasheet figures, and the current between two unequal cells | seconds | `results_models.json` |

    .venv/Scripts/python.exe designs/powerOnly/sim/power_path.py
    .venv/Scripts/python.exe designs/powerOnly/sim/inductor.py
    .venv/Scripts/python.exe designs/powerOnly/sim/models.py

Run all three again after a change to the circuit, the models or the cells. Each exits 1 if a check fails.

## What is not simulated

**The USB PD messages.** The IP5356M model gives 5 V and then 12 V to any load it sees on CC1, after assumed delays. So these runs show that the circuit round the chips behaves, not that the two chips agree on 12 V. Only `inductor.py` simulates the switching (280 to 380 kHz as a boost converter, 330 typical). The chip's own start-up, its wake-up from lock and its heat are left out.

**Fast changes in L1's current.** `inductor.py` looks at steady states. The overshoot of the chip's control loop is left out, and the datasheet gives no cycle-by-cycle current limit for the inductor, so a peak during a sudden load step or a short circuit is not known.

## Results, 2026-12-16 (switch-on, surge and switch-off run again 2026-12-24 with R18)

- **Switch-on.** With 3 W converter lights, a 3 W plain light and a 10 W converter light, J4 stays at 0 V while the supply is at 5 V, comes on once as it passes about 11.1 V (10.9 to 11.4 V with tolerances; the threshold is 10.6 V, the rest is delay), and settles at 11.9 to 12.0 V. Cells at 4.2, 3.7 and 3.1 V give the same.
- **Surge.** 0.59 A at most from the supply with 22 uF in a 3 W light, 1.42 A with a 10 W light, against a limit of at least 1.7 A. The supply dips no lower than 11.2 V, so the switch does not chatter.
- **R18 (POX-15).** U7's model leaves out the current a real part draws just below its threshold. In a scratch netlist with up to 50 uA of such current added, J4 stays at 0 V with 9 V on VBUS now that R18 is there; without R18, 20 uA was enough to turn Q1 partly on. That run is not in the scripts.
- **Switch-off.** A second press takes J4 under 0.4 V.
- **Light load.** A 0.5 W light goes out when the chip's light-load timer ends. The timer is 0.5 s in the run and 16 s in the chip.
- **Charging at 3.7 V.** From 5.1 V through 0.1 to 0.3 ohm of cable: 0.7 to 0.9 A from USB, 0.8 to 1.0 A into the cells. From 5.25 V: up to 1.25 A and 1.45 A. From 4.75 V: only 0.4 A. The chip's input regulation sets this, not U6, except when U6 is at its lowest limit. The regulation curve (full current at 4.75 V, none at 4.55 V) is assumed, so charging time is the least certain figure here.
- **Heat while charging.** U6 at most 0.22 W (about 45 C rise), R2 at most 0.52 W of its 1 W.
- **Inductor current (2026-12-21).** See the table below.
- **Unequal cells.** Cells 0.1 V apart exchange about 0.4 A when fitted, 0.3 V about 1.1 A, 0.5 V about 1.8 A. At 0.9 V apart a protector trips at 3.2 A.
- **Run time** is in `../README.md`. It is a loss sum, not ngspice: 0.3 W at any load (assumed) and 45 mohm, chosen to match the datasheet's 92 % at 12 V, 1.5 A. It gives 88 % at 3 W.

## Peak current in L1, 2026-12-21

The fitted FXL0630-2R2-M is rated 10 A saturation and 9.5 A heating (JLCPCB's listing); the Sumida equivalent is guaranteed 10.5 A saturation and rated 9.3 A heating. The checks use the lower of each, 10 A and 9.3 A. The figures are the highest of 3.0, 3.7 and 4.2 V at the chip. "Worst" is L1 20 % low, 280 kHz, the highest switch resistances and 12.4 V out.

| Load at 12 V | Peak, typical | Peak, worst | RMS, worst |
| --- | --- | --- | --- |
| 3 W light, 0.25 A | 2.7 A | 3.7 A | 1.9 A |
| Design limit, 0.4 A | 3.3 A | 4.2 A | 2.3 A |
| Switch-on surge of a 3 W light, 0.59 A | 4.1 A | 5.1 A | 3.0 A |
| Switch-on surge of a 10 W light, 1.42 A | 8.2 A | 9.4 A | 6.8 A |
| Overload just under the chip's own shut-off, 1.9 A (typical) or 2.2 A (highest) | 10.9 A | 14.2 A | 11.2 A |
| Charging at 1.45 A into the cells | 1.8 A | 1.9 A | 1.5 A |

- **With the light on, up to the 0.4 A limit, L1 stays under half its saturation rating;** the switch-on surge of a 3 W light takes it to about half. A 10 W light, which is beyond the board's 0.4 A limit, comes within 7 % of it when switched on from nearly empty cells.
- **A lasting overload can pass the rating.** At 3.0 V the cells would have to give 9 to 11 A for it, against 6.4 A at which their two protectors typically trip, after their delay. With full cells the peak is 8.1 A typical and 10.7 A worst. A molded inductor loses inductance gradually, so the peak grows rather than jumps.
- **Assumed:** the switches always alternate (at light load the chip may skip, which lowers the peak), losses of 0.3 W and 45 mohm as for the run time (91.7 % at 12 V, 1.5 A, against 92 % in the datasheet), and inductance falling with the square of the flux to 70 % at 10 A.
- **Check by hand:** mean current = load x 12 V / cell voltage plus losses; half the ripple = V x D / (2 L f). It agrees within 5 % below 6 A; above that saturation adds to the simulated peak.

## Capacitance on VBAT (C6, C9, C10), 2026-12-21

**Verdict: enough, with either capacitor.** This rests on comparison with the chip maker's reference circuit, because the datasheet states no minimum. Nothing was measured.

| Part | Where used | Verdict |
| --- | --- | --- |
| Samsung CL21A226MAQNNNE, 22 uF 25 V X5R 0805, 20 % (C45783) | design files, JLCPCB quote | Enough |
| Murata GRM219R61C226ME15K, 22 uF 16 V X5R 0805, 20 % | DigiKey hand-assembly list, not yet built | Enough; holds 14 % less than the Samsung at 4.2 V |

### What the chip needs

- **No minimum is stated** for the BAT side. Section 12.3 of the datasheet only asks for the BAT and VCC capacitors to be close to the pins.
- **Reference circuit** (section 13.2): CP11 to CP13, three 22 uF 16 V 0805, 10 %, no part number, on the battery end of L1, and 100 nF at pin 18. The board has the same count, value and size (C6, C9, C10), with C11 and C18 (100 nF each) beside them.

Source: IP5356M datasheet V1.02, pages 29, 31 and 32, read at [LCSC](https://www.lcsc.com/datasheet/C46550232.pdf).

### What is left under DC bias

Each capacitor, typical, at 25 C, in uF (22 nominal):

| VBAT | 3.0 V | 3.7 V | 4.2 V |
| --- | --- | --- | --- |
| Samsung | 14.5 | 12.6 | 11.5 |
| Murata | 13.4 | 11.3 | 9.9 |

- **Samsung:** [Component Library](https://weblib.samsungsem.com/mlcc/mlcc-ec.do?partNumber=CL21A226MAQNNN) curve for this part (120 Hz, 0.5 V rms), values interpolated between its points. It gives 20.2 uF at 0 V.
- **Murata:** the DC bias chart in Murata's data sheet for GRM219R61C226ME15 (dated 10/11/2020, [copy at Farnell](https://www.farnell.com/datasheets/3158772.pdf)), read off the graph, to about 0.5 uF, and applied to the nominal 22 uF (the Samsung curve starts 8 % below nominal, so this may flatter the Murata). It is a typical curve, and the sheet says its charts may show another part number with the same characteristics. Murata's current online tool was not used: it needs its licence accepted.

### The bank on VBAT

Three capacitors plus 0.2 uF (C11, C18), in uF. Nominal is 66.2.

| | Samsung 3.0 V | 3.7 V | 4.2 V | Murata 3.0 V | 3.7 V | 4.2 V |
| --- | --- | --- | --- | --- | --- | --- |
| Typical, DC bias only | 43.8 | 38.1 | 34.6 | 40.3 | 34.1 | 29.8 |
| Bias, tolerance, temperature and ageing together | 25.7 | 22.4 | 20.3 | 23.6 | 20.0 | 17.5 |

Each factor on its own, applied to the typical figure at 4.2 V:

| Factor | Figure used | Samsung | Murata |
| --- | --- | --- | --- |
| Tolerance | -20 % | 27.7 | 23.9 |
| Temperature | -15 % (X5R, -55 to 85 C) | 29.4 | 25.4 |
| Ageing | -14 %: 7 % per tenfold in time, 1,000 h to 10 years | 29.8 | 25.7 |

- **Ageing:** no rate was found for either part. 7 % is the top of the 3 to 7 % reported for X5R ([EDN](https://www.edn.com/class-2-ceramic-capacitors-can-you-trust-them/)). Soldering resets it.
- **Temperature:** the 15 % limit is defined without DC bias, so under bias it could be a little more.
- **Small ripple** lowers it further. At the ripple here (well under 0.1 V rms) both makers' curves give up to about 23 % less than at 0.5 V rms, measured at 0 V bias. The size under bias is not published. It is left out of the tables and included in the worst ripple below.
- **The reference parts** are not named, so their curve is unknown. Parts like them lose capacitance the same way, so the chip maker's circuit does not have 66 uF at 4 V either. Its 10 % tolerance is tighter than ours.

### Ripple on VBAT

A check by hand, taking L1's ripple current from `results_inductor.json`, all of it into these capacitors (the cells take some, so this is high): dV = I / (8 f C), plus ESR (3 to 4 mohm each at 300 kHz). The highest within the 0.4 A limit is 5.7 A peak to peak, at 4.2 V with L1 20 % low and 280 kHz.

| Ripple, peak to peak | Samsung | Murata |
| --- | --- | --- |
| Typical capacitance | 80 mV | 95 mV |
| Every loss above, small ripple included (15.7 and 13.5 uF) | 170 mV | 200 mV |

- The datasheet gives no limit for ripple on VBAT. At 3 to 4.2 V, 0.2 V peak to peak is within 0.1 V either side.
- **Ripple current** is 1.65 A rms in all, 0.55 A each if shared equally. Neither maker gives a single rating; their heating curves show under 2 C at 1 A.
