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
| `sup_an.py` | Battery cutoff (U9 TPV803S, 2.93 V, on U8 /CLR): prints the light on/off and /CLR transitions for each case | `python logic.py cases_cutoff.json` then `python sup_an.py sup_ramp_nav sup_ramp_stern sup_dip_3V1 sup_dip_nofilt sup_recover sup_3V7_seq` |

`logic.py` writes `lg_<label>.txt` and `lg_<label>.npz` waveform files. They are large, so they are git-ignored.

## Results (2026-12-07, after moving U5, U6, R8, R9, C14 and C15 to VBAT)

- **Drivers:** red 46.5 mA, green 62.5 mA and white 42.5 mA, held from 4.2 V down to UVLO. White is now 39.2 mA (R3 5.1 Ω since commit `f235aba`); `drivers.py` uses 5.1 Ω, but `results_drivers.json` is from the 4.7 Ω run and has not been regenerated. Efficiency is 89–95%. Battery current is 241–472 mA in nav mode and 166–309 mA in stern mode. Full numbers are in `results_drivers.json`.
- **Mode memory:** across the 2.7, 3.0, 3.7 and 4.2 V cases, with up to 3 ms of contact bounce, stern and nav each survive a power-off/on cycle.
  - Connecting a battery always starts in nav, because the R9/C17 power-on reset clears U5.
  - At re-power, VBAT dips to 2.4–3.2 V for about 12 µs. /CLR stays high and the EN lines never flip.
- **Inrush:** the first power-on after the battery is connected draws a 3.4–8 A spike for about 12 µs. VBAT dips to 1.85–2.4 V.
- **Standby:** with the light off, the simulated draw is about 3.7 µA (R5 only).
  - The model's logic outputs are ideal sources, so it leaves out two currents: the high EN line driving its TPS61165 CTRL pull-down (400 kΩ–1.6 MΩ, about 2–9 µA) and the logic chips' own supply current.
  - Estimated real draw is about 20 µA typical with nav stored, up to about 80 µA worst case (design review S4).

## Board changes (2026-12-08)

R21 is now 1 MΩ, R26 47 kΩ and C23 100 nF slow Q3's gate, and R25 47 kΩ sits across Q1. `logic.py` and `revpol.py` model these by default, so the dip and inrush figures above are from before the change.

- **Turn-on (R26/C23, τ = 4.7 ms):** the VBAT minimum at turn-on is 3.64 V at 3.7 V (was 2.22 V), 2.92 V at 3.0 V (was 1.96 V) and 4.15 V at 4.2 V (was 2.41 V). The peak battery current falls from 6.4 A to 0.34 A. VLED reaches 90% in 1.6–2.3 ms.
- **Turn-off:** the battery current is under 10 mA after 4–6 ms. The U9 cutoff still trips at 2.93 V at VBAT and the light stays off.
- **Worst case** (Q3 Vth −0.5 V, 0.25 Ω pack, 3.0 V): 2.88 V with R26/C23, 1.36 V without.
- **Jump start (R25):** with USB present, a tripped pack (0 V behind 300 kΩ) now turns Q1 on. Without R25 it never starts. It still starts with a pack as low as 25 kΩ at Q2's maximum threshold.
- **Reversed pack:** Q1 stays off with and without USB. R25 passes 78 µA without USB and 179 µA with USB.
- Setting `q3_rg=1`, `q3_cgs=0` and `r21=100e3` in a case gives the board as it was before.

## Battery cutoff (2026-12-07)

U9 (TPV803S, 2.93 V falling, open-drain) pulls U8 /CLR (PWR_CLR) low when the battery runs down. Its VDD comes from VBAT through R24 1k / C22 1 µF (τ = 1 ms).

- **Cutoff point:** the light turns off at about 3.01 V open-circuit in nav mode and 2.98 V in stern mode, which is 2.93 V at VBAT under load.
- **Stays off:** pressing power does nothing until the cell recovers above about 2.94 V (the TPV803S has about 6 mV of hysteresis). The 200 ms release delay holds /CLR low after that.
- **Filter:** without R24/C22, the turn-on dip at 3.1 V falsely clears U8. With the filter there are no false trips.
- **Normal use:** the 3.7 V on/off/mode sequence is unchanged and the mode is still remembered.
- **Model:** U9 is a behavioural comparator (2.93 V trip, 2.965 V release; the real part releases at about 2.94 V) with a 10 µs glitch filter. Its supply current (about 2–6 µA for the TPV803S) is not modelled. Standby drain with the light off is about 20 µA typical, up to about 80 µA worst case (design review S4).

## Model limits

- The TPS61165 is a behavioural model built from the SLVS790 datasheet (peak-current mode, soft start, UVLO). It is not a vendor model.
- In `logic.py` the drivers are input-power loads, with values taken from the `drivers.py` results.
- The flip-flops are XSPICE `d_dff` models. The Schmitt thresholds are fractions of VCC; the stress cases vary them.
