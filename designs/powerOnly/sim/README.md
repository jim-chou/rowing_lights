# Simulations of the powerOnly board

Both scripts use KiCad's `ngspice.dll` through `common/sim/ngs.py` and generated models (`../board/kicad/models/SOURCES.md`). Nothing has been measured on a board.

| Script | Does | Time | Results |
| --- | --- | --- | --- |
| `boost.py` | The 12 V converter: loop stability from the datasheet's equations, start-up and load step in ngspice, run time | about 5 min; `--skip-switching` a second | `results_boost.json` |
| `models.py` | Checks the other parts' models against their figures, the power button circuit, and the current between two unequal cells | seconds | `results_models.json` |

    .venv/Scripts/python.exe designs/powerOnly/sim/boost.py
    .venv/Scripts/python.exe designs/powerOnly/sim/models.py

Run both again after a change to U4's parts (L2, D1, R11-R14, C12-C17), the cells, fuses, protectors or switch.

## Results, 2026-12-15

- **Compensation.** The first choice, 2 kohm and 100 nF, left a phase margin of 18 degrees in the worst case (2.8 V at the converter, 0.5 A, output capacitors down to 20 uF). R12 is now 1 kohm and C13 220 nF: 43 degrees in the worst case, 53 at 3.6 V and 0.2 A, crossover about 4 kHz.
- **Start-up** into 0.2 A takes about 4.5 ms and peaks at 12.2 V. The inductor peaks at 3.5 to 5.0 A, highest from a full cell; L2 is listed at 5.5 A saturation.
- **Load step** of 0.2 to 0.4 A and back: 11.8 V at the lowest, 12.5 V at the highest. From 0.05 to 0.4 A on a full cell: 11.05 and 12.65 V.
- **Ripple** 25 to 40 mV peak to peak, with ideal capacitors of 30 uF in all.
- **Power button.** The first press turns the converter's supply on after the 50 ms debounce, the second turns it off, and it is off after cells are fitted. The surge into C9-C11 peaks at 2.2 A from full cells (2.1 A from one), under the 3.2 A at which a protector trips. The debounce model is an RC delay, and a 10 ohm load stands in for the converter.
- **Unequal cells.** With both protectors on, cells 0.1 V apart exchange about 0.4 A when fitted, 0.3 V about 1.1 A, 0.5 V about 1.8 A. At 0.9 V apart a protector trips at 3.2 A. Hence the note to fit cells within 0.1 V of each other.
- **Run time** is in `../README.md`. It depends on an assumed loss sum for the converter (89 % from the cells to 12 V at 2.5 W) and an assumed constant-power light. It counts down to 2.8 V at the converter, a little below the 2.9 V its datasheet rates it for (it switches off at about 2.5 V); little charge is left there.

The time step in ngspice matters: at 60 ns the ripple came out seven times too large, so `boost.py` uses 15 ns.
