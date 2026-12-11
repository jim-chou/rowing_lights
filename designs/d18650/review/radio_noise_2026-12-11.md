# d18650: radio noise with and without the snubbers (2026-12-11)

How much radio noise the two LED drivers give off, whether it matters more than 2 m away, and what the snubbers (R34/C25, R35/C26; DL-4) do for it. Simulated with `sim/emi.py` (results in `sim/results_emi.json`) on the 2026-12-11 layout. **No board has been built or measured.**

## Result

Low, middle and high of 24 cases (cell 3.0 and 3.9 V, loop inductance, edge speed, stray capacitance). One driver at a time.

| | Red U3, no snubber | Red U3, snubber | White U4, no snubber | White U4, snubber |
|---|---|---|---|---|
| Radiated power, 30-1000 MHz | 7 / 77 / 260 nW | 2 / 31 / 127 nW | 5 / 18 / 179 nW | 2 / 13 / 59 nW |
| Total field at 2 m | 0.8 / 2.1 / 3.9 mV/m | 0.4 / 1.3 / 2.9 mV/m | 0.6 / 1.1 / 3.0 mV/m | 0.4 / 0.9 / 2.0 mV/m |
| Marine VHF, strongest line at 2 m | 21 / 28 / 37 dBµV/m | 23 / 27 / 35 dBµV/m | 21 / 31 / 44 dBµV/m | 20 / 26 / 34 dBµV/m |
| 88-216 MHz at 3 m (FCC class B: 43.5) | 23 / 35 / 47 | 22 / 26 / 33 | 38 / 47 / 58 | 22 / 29 / 37 |
| 216-960 MHz at 3 m (FCC class B: 46) | 45 / 50 / 60 | 32 / 44 / 51 | 35 / 41 / 45 | 35 / 41 / 47 |

- **Power:** well under a microwatt in every case. A Bluetooth earpiece sends about 1 mW, thousands of times more.
- **People:** the field at 2 m is thousands of times below the 28 V/m public exposure guideline for these frequencies (ICNIRP).
- **Radios beyond 2 m:** strong signals are not affected. A weak signal on a marine VHF handheld could be, if one of the driver's harmonics (1.2 MHz apart and drifting) falls on the channel in use, roughly a 1-2 % chance at any moment. A handheld hears down to about 5 dBµV/m, so in the middle case such a line could be heard to about 30 m from the red driver either way, and to about 40 m from the white driver without its snubber or 20 m with it.
- **Snubbers:** they cut the total power by about 30-60 %. Their larger gain is at the ringing frequency: about 18 dB for white (88-216 MHz) and 6 dB for red (216-960 MHz). In the middle case this is the difference between over and under the FCC class B levels. They do little for the red driver in the marine band itself.

## Recommendation

Keep the snubbers fitted (they are in the current parts list). Leaving them out would gain about 2.5 % of runtime and $0.19 a board, but would take the middle estimate over the FCC class B levels.

## Limits of the estimate

- The absolute levels are good to perhaps ±10 dB. The stray capacitance of the switch node and inductor (0.05-0.3 pF) is a guess and sets most of the spread; the comparison between fitted and not fitted is firmer.
- Loop areas are taken between pad centres with no credit for the ground pour, and the two kinds of source are added in the worst phase.
- The charger (U1), and cables while charging, are not included.
- The FCC levels are for scale only. This is not a compliance test.
- Check on the first board: a marine VHF handheld on channel 16 near the light, squelch open, light on and off.
