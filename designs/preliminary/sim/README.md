# Boatlight circuit simulations: preliminary design

ngspice transients of the boatlight, run through KiCad 10's bundled `ngspice.dll` (`common/sim/ngs.py` loads it from `C:\Program Files\KiCad\10.0\bin`). They need Python 3 with numpy and matplotlib (`requirements.txt` at the top of the repository). Run them from this folder; `python` in the table stands for `../../../.venv/Scripts/python.exe -I`.

`ngs.py` and `drivers.py` are shared by all designs and live in `common/sim/`. `drivers.py` reads this design's LED strings from `../design.json`. The other scripts model this design's circuit and stay here.

| Script | What it checks | Run |
|---|---|---|
| `drivers.py` | The three TPS61165 boost drivers (red, green, white) from 2.5 to 4.2 V, with high- and low-Vf LEDs: LED current, efficiency, ripple, battery current | `python ../../../common/sim/drivers.py cases_drv.json results_drivers.json` |
| `logic.py` | Power and mode logic: Q1/Q2 reverse polarity, power toggle U7/U8, mode toggle U6/U5, Q3 switch, behavioural driver loads, button bounce | `python logic.py cases_logic.json` |
| `lg_an.py` | Prints the logic state at given times for one `logic.py` run | `python lg_an.py new_3V7 0.3,0.7,1.2,1.9 vbat` |
| `dip.py` | Checks that the stored mode survives the VBAT dip at each turn-on, and the standby current | `python dip.py new_3V7 new_3V0_stress` |
| `plot_logic.py` | Plots the `new_3V7` run to `boatlight_logic_remember_mode.png` | `python plot_logic.py` |
| `revpol.py` | DC operating points of the reverse-polarity circuit, the D24 indicator and the charge path | `python revpol.py` |
| `sup_an.py` | Battery cutoff (U9 TPV803S, 2.93 V, on U8 /CLR): prints the light on/off and /CLR transitions for each case | `python logic.py cases_cutoff.json` then `python sup_an.py sup_ramp_nav sup_ramp_stern sup_dip_3V1 sup_dip_nofilt sup_recover sup_3V7_seq` |
| `thermal.py` | Battery, LED and tube-air temperatures: nav and stern in the closed tube, charging with the enclosure open (not ngspice). Reads `thermal_board.npz`, writes `results_thermal.json` | `python thermal.py` (about 5 minutes); `python thermal.py --check` for the energy balance |

`logic.py` writes one `lg_<label>.npz` waveform file per case (3–10 MB each). They are git-ignored; `lg_an.py`, `dip.py`, `sup_an.py` and `plot_logic.py` read them.

## Results (2026-12-08, board as built)

- **Drivers:** red 40 mA (eight LEDs, R2 and R4 10 Ω each), green 62.5 mA and white 39.2 mA (R3 5.1 Ω), held from 4.2 V down to UVLO. Efficiency is 88–95%. Battery current is 258–509 mA in nav mode and 152–280 mA in stern mode. The red boost needs 88.7% duty in the worst case (2.6 V, high-Vf LEDs; limit 90%). Full numbers are in `results_drivers.json`, regenerated with the eight-LED red string on 2026-12-08.
- **Mode memory:** U5, U6, R8, R9, C14 and C15 are on VBAT, so the mode is kept while the light is off. Across the 2.7, 3.0, 3.7 and 4.2 V cases, with up to 3 ms of contact bounce, stern and nav each survive a power-off/on cycle.
  - Connecting a battery always starts in nav, because the R9/C17 power-on reset clears U5.
  - At re-power, VBAT sags by about 0.1 V at most (to 2.60 V in the 2.7 V case, 3.64 V at 3.7 V) with no fast spike. /CLR stays high and the EN lines never flip.
- **Inrush:** with R26/C23 there is no spike at power-on. The battery current rises to the running draw, peaking at 0.33–0.47 A (before R26/C23: a 3.4–8 A spike for about 12 µs, with VBAT down to 1.85–2.4 V).
  - Changing from nav to stern while on overlaps the two loads for about 2.5 ms (the TPS61165 shutdown delay). The battery current peaks at 0.35–0.56 A and VBAT sags by 0.11 V at most. The mode still changes cleanly.
  - Connecting the battery charges the input capacitors with a 2.3–3.2 A pulse that lasts 14–17 µs of the model's 20 µs battery ramp. VBAT follows the ramp and does not dip afterwards.
- **Standby:** with the light off, the simulated draw is about 3.7 µA (R5 only).
  - The model's logic outputs are ideal sources, so it leaves out two currents: the high EN line driving its TPS61165 CTRL pull-down (400 kΩ–1.6 MΩ, about 2–9 µA) and the logic chips' own supply current.
  - Estimated real draw is about 20 µA typical with nav stored, up to about 80 µA worst case (design review S4).

## Heat (2026-12-10)

Nav at 25 / 43 °C (110 °F) outside: battery 36 / 53 °C, red chips 50 / 66 °C. Stern: battery 29 / 47 °C. Charging with the board out of the tube in a 25 / 35 °C room: battery 30 / 39 °C. Assumptions and limits are in [the study](../review/heat_and_battery_2026-12-10.md). Rerun on 2026-12-13 with the measured 56.3 mm tube (radius 28.15 mm, 28.5 before): every temperature rose by 0.1 °C or less, so these figures stand. After a layout change, refresh `thermal_board.npz` with the command in the script's `--help`, on a copy of the board.

## Board changes (2026-12-08)

R21 is now 1 MΩ, R26 47 kΩ and C23 100 nF slow Q3's gate, and R25 47 kΩ sits across Q1. `logic.py` models these by default. `revpol.py` runs the board without R25 and then with R25 at 22k, 47k, 100k and 220k; its 47k block is the board as built, with nav loads of 330 mA at 3.7 V and 422 mA at 3.0 V from `drivers.py`. The figures in this file were rerun on 2026-12-09 with 1.20 W nav and 0.68 W stern driver loads (330 mA and 186 mA at 3.7 V, as in `results_drivers.json`). The "was" and "before" figures are from the earlier runs.

Until 2026-12-09 `logic.py` and `revpol.py` used the nav load from before the S2 fix (eight red LEDs at 40 mA), 1.12 W or 308 mA at 3.7 V. The higher load moved the nav cutoff up by 5 mV and the turn-on minima down by about 10 mV; the stern figures did not change.

- **Turn-on (R26/C23, τ = 4.7 ms):** the VBAT minimum at turn-on is 3.64 V at 3.7 V (was 2.22 V), 2.92 V at 3.0 V (was 1.96 V) and 4.15 V at 4.2 V (was 2.41 V). The peak battery current at 3.7 V falls from 6.4 A to 0.33 A. VLED reaches 90% in 1.5–2.5 ms.
- **Turn-off:** the battery current is under 10 mA after 3.5–7 ms. The U9 cutoff still trips at 2.93 V at VBAT and the light stays off.
- **Worst case** (Q3 Vth −0.5 V, 0.25 Ω pack, 3.0 V): about 2.88 V with R26/C23, 1.36 V without. This case is not in the case files and was not rerun.
- **Jump start (R25):** with USB present, a tripped pack (0 V behind 300 kΩ) now turns Q1 on. Without R25 it never starts. It still starts with a pack as low as 25 kΩ at Q2's maximum threshold.
- **Reversed pack:** Q1 stays off with and without USB. R25 passes 78 µA without USB and 179 µA with USB.
- Setting `q3_rg=1`, `q3_cgs=0` and `r21=100e3` in a case gives the board as it was before.

## Battery cutoff (2026-12-07)

U9 (TPV803S, 2.93 V falling, open-drain) pulls U8 /CLR (PWR_CLR) low when the battery runs down. Its VDD comes from VBAT through R24 1k / C22 1 µF (τ = 1 ms).

- **Cutoff point:** the light turns off at about 3.008 V open-circuit in nav mode and 2.974 V in stern mode (1.20 W and 0.68 W driver loads), which is 2.93 V at VBAT under load.
- **Stays off:** pressing power does nothing until the cell recovers above about 2.94 V (the TPV803S has about 6 mV of hysteresis). The 200 ms release delay holds /CLR low after that.
- **Filter:** before R26/C23, the turn-on dip at 3.1 V falsely cleared U8 unless R24/C22 was fitted. With R26/C23 there is no dip, and the 3.1 V case no longer trips with or without the filter. R24/C22 stay as margin against other fast dips.
- **Normal use:** the 3.7 V on/off/mode sequence is unchanged and the mode is still remembered.
- **Model:** U9 is a behavioural comparator (2.93 V trip, 2.965 V release; the real part releases at about 2.94 V) with a 10 µs glitch filter. Its supply current (about 2–6 µA for the TPV803S) is not modelled. Standby drain with the light off is about 20 µA typical, up to about 80 µA worst case (design review S4).

## Model limits

- The TPS61165 is a behavioural model built from the SLVS790 datasheet (peak-current mode, soft start, UVLO). It is not a vendor model.
- In `logic.py` the drivers are input-power loads, with values taken from the `drivers.py` results.
- The flip-flops are XSPICE `d_dff` models. The Schmitt thresholds are fractions of VCC; the stress cases vary them.
