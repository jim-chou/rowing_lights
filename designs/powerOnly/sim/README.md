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

## Results, 2026-12-16

- **Switch-on.** With 3 W converter lights, a 3 W plain light and a 10 W converter light, J4 stays at 0 V while the supply is at 5 V, comes on once as it passes about 11.1 V (10.9 to 11.3 V with tolerances; the threshold is 10.6 V, the rest is delay), and settles at 11.9 to 12.0 V. Cells at 4.2, 3.7 and 3.1 V give the same.
- **Surge.** 0.58 A at most from the supply with 22 uF in a 3 W light, 1.42 A with a 10 W light, against a limit of at least 1.7 A. The supply dips no lower than 11.2 V, so the switch does not chatter.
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
