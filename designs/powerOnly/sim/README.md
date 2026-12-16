# Simulations of the powerOnly board

Both scripts use KiCad's `ngspice.dll` through `common/sim/ngs.py` and generated models (`../board/kicad/models/SOURCES.md`). Nothing has been measured on a board.

| Script | Does | Time | Results |
| --- | --- | --- | --- |
| `power_path.py` | Button to 12 V at J4 and off again for eight cases of light, cell voltage and tolerance; charging from USB; run time | about 20 s | `results_power_path.json` |
| `models.py` | Checks each part's model against its datasheet figures, and the current between two unequal cells | seconds | `results_models.json` |

    .venv/Scripts/python.exe designs/powerOnly/sim/power_path.py
    .venv/Scripts/python.exe designs/powerOnly/sim/models.py

Run both again after a change to the circuit, the models or the cells. Both exit 1 if a check fails.

## What is not simulated

**The USB PD messages.** The IP5356M model gives 5 V and then 12 V to any load it sees on CC1, after assumed delays. So these runs show that the circuit round the chips behaves, not that the two chips agree on 12 V. The 350 kHz switching, the chip's own start-up, its wake-up from lock and its heat are left out too.

## Results, 2026-12-16

- **Switch-on.** With 3 W converter lights, a 3 W plain light and a 10 W converter light, J4 stays at 0 V while the supply is at 5 V, comes on once as it passes about 11.1 V (10.9 to 11.3 V with tolerances; the threshold is 10.6 V, the rest is delay), and settles at 11.9 to 12.0 V. Cells at 4.2, 3.7 and 3.1 V give the same.
- **Surge.** 0.58 A at most from the supply with 22 uF in a 3 W light, 1.42 A with a 10 W light, against a limit of at least 1.7 A. The supply dips no lower than 11.2 V, so the switch does not chatter.
- **Switch-off.** A second press takes J4 under 0.4 V.
- **Light load.** A 0.5 W light goes out when the chip's light-load timer ends. The timer is 0.5 s in the run and 16 s in the chip.
- **Charging at 3.7 V.** From 5.1 V through 0.1 to 0.3 ohm of cable: 0.7 to 0.9 A from USB, 0.8 to 1.0 A into the cells. From 5.25 V: up to 1.25 A and 1.45 A. From 4.75 V: only 0.4 A. The chip's input regulation sets this, not U6, except when U6 is at its lowest limit. The regulation curve (full current at 4.75 V, none at 4.55 V) is assumed, so charging time is the least certain figure here.
- **Heat while charging.** U6 at most 0.22 W (about 45 C rise), R2 at most 0.52 W of its 1 W.
- **Unequal cells.** Cells 0.1 V apart exchange about 0.4 A when fitted, 0.3 V about 1.1 A, 0.5 V about 1.8 A. At 0.9 V apart a protector trips at 3.2 A.
- **Run time** is in `../README.md`. It is a loss sum, not ngspice: 0.3 W at any load (assumed) and 45 mohm, chosen to match the datasheet's 92 % at 12 V, 1.5 A. It gives 88 % at 3 W.
