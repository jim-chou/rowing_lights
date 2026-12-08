# Boatlight circuit simulations

ngspice transients of the boatlight, run through KiCad 10's bundled `ngspice.dll` (`ngs.py` loads it from `C:\Program Files\KiCad\10.0\bin`). They need Python 3 with numpy and matplotlib.

| Script | What it checks | Run |
|---|---|---|
| `drivers.py` | The three TPS61165 boost drivers (red, green, white) from 2.5 to 4.2 V, with high- and low-Vf LEDs: LED current, efficiency, ripple, battery current | `python drivers.py cases_drv.json results_drivers.json` |
| `logic.py` | Power and mode logic: Q1/Q2 reverse polarity, power toggle U7/U8, mode toggle U6/U5, Q3 switch, behavioural driver loads, button bounce | `python logic.py cases_logic.json` |
| `lg_an.py` | Prints the logic state at given times for one `logic.py` run | `python lg_an.py new_3V7 0.3,0.7,1.2,1.9 vbat` |
| `dip.py` | Checks that the stored mode survives the VBAT dip at each turn-on, and the standby current | `python dip.py new_3V7 new_3V0_stress` |
| `plot_logic.py` | Plots the `new_3V7` run to `boatlight_logic_remember_mode.png` | `python plot_logic.py` |
| `revpol.py` | DC operating points of the reverse-polarity circuit, the D24 indicator and the charge path | `python revpol.py` |

`logic.py` writes `lg_<label>.txt` and `lg_<label>.npz` waveform files. They are large, so they are git-ignored.

## Results (2026-12-07, after moving U5, U6, R8, R9, C14 and C15 to VBAT)

- **Drivers:** red 46.5 mA, green 62.5 mA and white 42.5 mA, held from 4.2 V down to UVLO. Efficiency is 89–95%. Battery current is 241–472 mA in nav mode and 166–309 mA in stern mode. Full numbers are in `results_drivers.json`.
- **Mode memory:** across the 2.7, 3.0, 3.7 and 4.2 V cases, with up to 3 ms of contact bounce, stern and nav each survive a power-off/on cycle.
  - Connecting a battery always starts in nav, because the R9/C17 power-on reset clears U5.
  - At re-power, VBAT dips to 2.4–3.2 V for about 12 µs. /CLR stays high and the EN lines never flip.
- **Inrush:** the first power-on after the battery is connected draws a 3.4–8 A spike for about 12 µs. VBAT dips to 1.85–2.4 V.
- **Standby:** with the light off, the simulated draw is about 3.7 µA (R5 only).
  - The model's logic outputs are ideal sources, so it leaves out two currents: the high EN line driving its TPS61165 CTRL pull-down (400 kΩ–1.6 MΩ, about 2–9 µA) and the logic chips' own supply current.
  - Estimated real draw is about 6–14 µA typical.

## Model limits

- The TPS61165 is a behavioural model built from the SLVS790 datasheet (peak-current mode, soft start, UVLO). It is not a vendor model.
- In `logic.py` the drivers are input-power loads, with values taken from the `drivers.py` results.
- The flip-flops are XSPICE `d_dff` models. The Schmitt thresholds are fractions of VCC; the stress cases vary them.
