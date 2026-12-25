# d18650 simulations

ngspice transients run through KiCad 10's bundled `ngspice.dll` (`common/sim/ngs.py`), with Python 3, numpy and matplotlib (`requirements.txt` at the top of the repository). Run them from this folder; `python` below stands for `../../../.venv/Scripts/python.exe -I`.

| Script | What it checks | Run |
|---|---|---|
| `ringing.py` | Switch-node ringing of U3/U4 at switch turn-off with the routed boost output-loop inductance (2026-12-09 routing), with and without the RC snubbers R34/C25 and R35/C26, ideal and as routed | `python ringing.py` (writes `results_ringing.json`); results in `../review/routing_2026-12-09.md` |
| `emi.py` | Radio noise of both drivers over whole switching cycles, with and without the snubbers: spectrum, radiated power and field at 2 and 3 m (2026-12-11 layout; loop corners are typed into the script) | `python emi.py` (about 20 s; writes `results_emi.json`); results in `../review/radio_noise_2026-12-11.md` |
| `paths_dump.py`, `paths.py` | DC analysis of the routed supply path (cell -> Q2 -> Q6 -> drivers, GND pours, BAT_N) and driver-to-LED paths: network-solved drops, loss, segment heating, via currents, inductance; GND return on a 0.2 mm copper grid | `"C:/Program Files/KiCad/10.0/bin/python.exe" paths_dump.py` (board -> `paths_copper.json`), then `python paths.py` (writes `results_paths.json`); results in `../review/power_paths_2026-12-09.md`. **Lever switch (2026-12-17):** the VBAT copper now ends at SW3 and a second path, VSW, runs from SW3 to Q6; SW3's contact itself (about 20 mΩ, about 15 mV at the nav current) is not in the model |
| `drivers.py` | Both TPS61165 drivers (U3 red; U4 green in nav, white in stern) against cell voltage, with the supply path (cell, holder, XB5352A, copper, Q2, Q6) and the switch-node snubbers: LED current per string, duty, inductor peak, cell current. **Lever switch (2026-12-17):** the supply path has no SW3 contact yet (about 20 mΩ more before Q6) | `python drivers.py cases_drv.json results_drivers.json` (about 3 minutes for the 20 cases, which run side by side) |
| `drivers.py` with `cases_drv_umw_pfet.json` | The same with the cheaper UMW AO3401A for Q2 and Q6 (120 mΩ maximum at 2.5 V against 85 mΩ), modelled by scaling `kp_fet` | Nav draws about 1 % more at 3.7 V; worst-case red falls below full at 3.2 V and is 5–7 % lower at 3.0–3.2 V. Not used (DA-23) |
| `swap.py` | Mode change while on, on the shared green/white driver U4: the output capacitor discharging into the green string when Q4 turns on, the FB pin voltage, and the effect of gate resistors on Q4/Q5 | `python swap.py cases_swap.json` (writes `results_cases_swap.json`); `python swap.py cases_swap_c22.json` for the 2.2 uF C8 as fitted; `python swap.py cases_swap_8h.json` for the 8 hour jumper (R16 alone); `python swap.py cases_swap_ao3400a.json` for the rejected AO3400A. All four were last run on 2026-12-10 with R17 7.5 Ω (105 mA stern) |
| `thermal_dump.py`, `thermal.py` | Temperatures of the board, LEDs and cell in the closed tube in nav and stern, and while charging with the enclosure open; 0–43 °C (110 °F) outside, still air and wind, with hot and cool cases | `"C:/Program Files/KiCad/10.0/bin/python.exe" thermal_dump.py` (board -> `thermal_board.npz`), then `python thermal.py` (about 2 minutes; writes `results_thermal.json`; `--map out.png` draws the board, `--check` tests the grid); results in `../review/heat_and_brightness_2026-12-10.md` |
| `brightness.py` | Sidelight brightness of the laid-out board through 24 tube walls at the temperatures from `thermal.py`, with part-to-part variation | `python brightness.py` (about 10 s; writes `results_brightness.json`; `--reuse` keeps the traced light, `--plot out.png`); same note |
| `range_levels.py` | Red and green brightness, chip and cell temperature and runtime at full brightness, with the 8 hour jumper and at the solder-bridge settings studied, and whether the two sides look equally bright | `python range_levels.py` (about 40 s; needs the two results above; writes `results_range_levels.json`); same note |
| `match_ntc.py` | Green over red from 30 to 110 °F with a thermistor in the green driver's feedback (a study) | `python match_ntc.py` (about 40 s; needs the results above; writes `results_match_ntc.json`); same note |
| `tape.py` | Opaque tape on a perfectly clear tube (translucence ignored): the tape width and length that cover only the parts of the tube whose light goes outside the sector, what is left inside the sector against no tape, and how far off the edges may be | `python tape.py` (about 3 s; writes `results_tape.json`); results in `../review/iso_19009_2026-12-10.md` |
| `screens.py` | Black tape and fins outside the tube: how well they cut the stern light and sidelights off at the edge of their sectors, for four kinds of tube wall | `python screens.py` (about 5 s; writes `results_screens.json`); results in `../review/iso_19009_2026-12-10.md` |
| `revpol.py` | Reverse-polarity switch Q2/Q3 with U2 and USB charging: each order of connecting the cell (right way, reversed, tripped) and USB, with Q3's source at GND and at WRONG_POL_A, without and with R41 5.1 kΩ and the Schottky D36 from BAT_N to GND (on the board), with a plain 100 kΩ there instead (rejected), with R24 at BAT_RAW (until 2026-12-11) and at VBAT (on the board, DA-28), and without the chips' own clamp diodes | `python revpol.py` (prints only, writes nothing). U2's off-state resistance is an assumption (300 kΩ or 10 MΩ), and so is the Schottky's leakage (1 µA) |
| `lever.py` | The lever power switch SW3, the cut-off latch (U5, U9) and the bow/stern flip-flop U6 that replace the push-button power-on: closing and re-closing the lever, a low or cut-off cell, resetting the latch, inserting the cell, contact gaps, the mode button, USB, standby current and the current into every logic pin. Groups: `final` (the chosen circuit), the plan's circuit as first drawn, and the rejected NC option; see "Lever switch" below | `python lever.py` (about 20 s with 12 workers for 786 cases; writes `results_lever.json`; `--only final` for one group) |
| `hotplug.py` | Charger input voltage (U1 VIN) when a live USB cable is plugged in, for a range of cable inductance and resistance, supply voltage and capacitor derating | `python hotplug.py` (prints only); result in `../review/REVIEWS.md` DO-18 |

`drivers.py` here is this design's own driver model; `common/sim/drivers.py` reads the preliminary design's single-string layout.

## Lever switch (`lever.py`, 2026-12-17)

The lever power switch replaces the push-button power-on: SW3's COM on VBAT and NO on VSW (NC unused, the footprint has no NC pad), VSW feeding Q6 AO3401A, Q6's gate held off by the latch U5 when U9 SSP61C (3.0 V) sees a low cell. `paths.py` has the copper of the lever path since 2026-12-17 but not SW3's contact; `drivers.py` has neither.

**Chosen circuit (group `final`, the script's defaults):** the plan's circuit plus two changes: 1 kΩ in series with C13, and VLOGIC (an SD103AWS Schottky from VBAT and 1 µF) feeding U5, U6, C11 and R20. Bleeder R45 100 kΩ stays. 268 cases; every expected outcome holds:

- **Closing the lever:** on in every case (4.2/3.7/3.2 V, all threshold corners, clean, bouncing and long bounce), stern. Lever peak 0.47 A, VBAT at least 3.10 V from a 3.2 V cell.
- **Low cell:** no start at 2.9 V, nor at 2.95 and 3.0 V when VDET is 3.0 or 3.06 V. With VDET at its 2.94 V minimum a 2.95–3.0 V cell gives a burst of short starts, then the latch holds it off. U9's sink at 400 Ω (its datasheet minimum) changes nothing.
- **Re-closing after the lever was open:** on in every case. After 1–10 ms open, 11.5–13.6 A for microseconds (Q6 is still on and the driver capacitors still charged, as in every group). After 30 ms 3.8–6.9 A, after 100–300 ms 0.37 A with the drivers drawing 1 mA below UVLO but 3.3–5.2 A when they draw only 30 µA: without the NC contact nothing but the drivers and R45 empties VLED, so Q6's gate (C15) has not recovered. The NC option gave 0.37 A from 30 ms; this is the one place `final` is worse than it.
- **Resetting a cut-off latch** (lever open, then closed): 30 ms open resets it (100 ms with the high thresholds); 10 ms does not. The NC option needed 10 ms.
- **Cut-off cell rebounding** (3.1/3.3/3.6 V rest, hysteresis 2/5/10 %): stays off. Cycling the lever turns a 3.6 V cell back on; a 3.3 V cell goes off again as soon as it is loaded.
- **Inserting the cell:** lever open, off in every corner; lever held closed while inserting, about 10 short starts then off (as with the NC option); lever closed 50 or 150 ms after inserting, off (U9 still holding); 400 ms after, on.
- **Contact gaps while on** (1–100 ms, 4.2/3.7/3.3 V): the mode never changes. The light stays on through 50 ms gaps at 3.7–4.2 V (100 ms at 4.2 V with the drivers at 30 µA) and 20 ms gaps at 3.3 V, then goes off.
- **Mode button:** one change per press in every case, including chatter; two presses give two.
- **USB:** as in the plan groups; with the lever open the light stays off; with no cell, USB and the lever closed later, on in bow.
- **Standby:** 8.6 µA with the lever open; 41 µA latched off at 3.3 V (33 µA in R45), 38 µA at 2.98 V.
- **Logic pin peaks:** U5.11 3.6 mA, U5.1 4.8 mA, U9 3.9 mA, U5.10/13 1.3 mA, the rest 1 mA or less (inside the ±20 mA clamp rating). The plan's circuit put 288 mA into U5.11 and 23 mA into U9.
- **Q6 in a latched cut-off:** with U5 on VLOGIC, Q6's gate sits a Schottky drop below its source (−0.09 V at 25 °C in the model, −0.16 V with a Schottky of 10 times less IS). With an added subthreshold current from the minimum Vth (0.5 V and 90 mV/decade at 25 °C; 0.36–0.38 V and 100–115 mV/decade at 60 °C), Q6 leaks 7–38 nA at 25 °C and 0.05–0.5 µA at 60 °C, which is less than the TPS61165s draw below UVLO in any assumed case: VLED stays under 35 mV and the drivers cannot start. An estimate: neither the subthreshold slope nor the Schottky's forward drop at microamps comes from a datasheet.

**Why not the plan as drawn** (groups `close` … `standby`, `gapfix`, `c13r`): a 4.2 V cell with low thresholds turned stern into bow after a 5 ms gap; re-closing put up to 288 mA into U5.11 and 23 mA into U9. `gapfix` (VLOGIC only) kept the mode; `c13r` showed the 1 kΩ takes U5.11 down to milliamps. **Why not the NC option** (group `nc`, NC to GND through 100 Ω, no bleeder): it re-closes more gently and resets faster (10 ms), but the footprint has no NC pad.

Assumptions: the drivers' current below UVLO (30 µA–1 mA) and the U9 response (0.1 ms; its datasheet gives none) are guesses; the gates are behavioural (74HC14 thresholds from the Nexperia datasheet, the LVC1G74 switching at VCC/2); the lever's bounce patterns are invented. Datasheet figures used, and which were checked, are in the script's docstring.

**Bench tests on the first boards:** re-close after 30–300 ms open, scope on VBAT and VLED, to measure the inrush spike; open the lever for 10, 30 and 100 ms with the latch set (cell below 3.0 V on a bench supply) and see which reset it; standby current latched and open; VLED and Q6's leakage in a latched cut-off when warm (60 °C); the drivers' current with VLED below 2.2 V; hold the lever closed while inserting the cell.

## Update 2026-12-13, last: the tube's cap in the light model

The RowKraft tube's screw cap is opaque and covers its top 15.9 ± 0.75 mm (`common/enclosure/tube_measurements_2026-12-12.md`), and it is on whenever the light is used. The light model now includes it in every trace (`CAP_Y` and `cap_y` in `common/optics/sidelight_cylinder_model.py`; `cap_y=None` leaves it out): the side wall above board y 15.9 mm and the top end absorb what reaches them. Before, the model's tube glowed over its whole length. `brightness.py`, `range_levels.py`, `match_ntc.py` and `screens.py` were run again:
- **Sidelights:** about 4 % less light dead ahead and abeam at the 75 % walls, 7–9 % at a 35 % wall and up to 20 % at a 20 % one (a darker wall sends more of the light back round the tube, and more of it reaches the cap). Red dead ahead at 25 °C, reference wall: 3.44 cd (3.58). Green over red is unchanged to within 0.01.
- **Up and down:** the cap is above the LEDs only, so the light above level drops; with a fully diffusing 75 % wall the least within ±25° is 76 % of the level value (83 %), and 84 % within ±5° (89 %). The forward-scattering walls are still within 3 %.
- **Stern light:** 7–11 % less in its arc (least in the arc at the reference wall 11.8 cd, 13.2 before) and 18–20 % less dead ahead.
- The figures in `../review/iso_19009_2026-12-10.md`, `../review/REVIEWS.md` and the report section were updated; `../review/heat_and_brightness_2026-12-10.md` keeps its tables and gives the new figures in a note at the top. `../review/led_requirements_2026-12-13.md` had already counted the cap in its own run.

## Update 2026-12-13, later: faster runs

The slow scripts were sped up; the models did not change.

- **`thermal.py`:** the solver now also solves the board in blocks of 14 x 14 cells at every step (`Board.coarse`), which cuts one solve from about 18 s to about 4 s. A full run takes about 2 minutes.
- **`range_levels.py`, `match_ntc.py`:** their heat solves run side by side, about 40 s each (were 8 and 7 minutes).
- **`drivers.py`:** the cases run side by side, each in its own process, and ngspice keeps only the signals that are measured (every node of one case was over 1 GB). About 3 minutes for 20 cases (was 11).
- **Results:** `results_drivers.json` is identical. In the three heat files 86 of 2,503 figures moved, each by one step in its last digit (0.1 °C, 0.1 mA or 0.01 in a ratio), because the solver now stops a little closer to the exact answer: heat out matches heat in to 0.002 mW in nav at 25 °C (0.13 mW before).
- numpy is held to one thread in these scripts (`OPENBLAS_NUM_THREADS`), or 12 workers with 24 threads each stall.
- **The light model** (`common/optics/sidelight_cylinder_model.py`): at each wall hit the light sent toward the viewing directions is worked out in blocks of 512 rays (`CHUNK`), so that the rays-by-directions arrays stay in the processor's cache; the lobe's table is built once per width, not once per trace. With whole arrays the batches were limited by memory speed and gained nothing past 6 processes.
- **`brightness.py`, `screens.py`:** every batch of rays is traced side by side, 12 at a time (`brightness.py` had 6 at a time; `screens.py` ran one after another). With the numpy loop `brightness.py` took about 30 s (1 min 52 s before) and `screens.py` about 8 s (49 s), with results identical to the old code's.
- **Compiled ray loop (numba).** The light model's ray loop is now compiled with numba (`common/optics/sidelight_kernel.py`): one ray at a time, the same physics, about 5 to 7 times faster per core than the numpy loop. `brightness.py` takes about 9 s and `screens.py` about 3 s. Its random numbers are not numpy's, so the figures moved within their noise, and all four light results files were run again (`brightness`, `screens`, `range_levels`, `match_ntc`; `thermal` does not use it):
  - **Check:** against the numpy loop with 64 batches each, every direction agreed within 1.5 standard errors, with and without the cell holder, the forward lobe and the tape and fins.
  - **`results_brightness.json`:** candela per lumen at level moved by 0.14 % (median) and 2.5 % at most, never more than 1.3 times the noise the script reports. Dead ahead, the red figures moved by 0.8 % or less.
  - **`results_range_levels.json`, `results_match_ntc.json`:** 1.5 % or less.
  - **`results_screens.json`:** 0.5 % (median); a few stern figures by up to 12 % (dead ahead through the nearly clear tube with no tape, 3.14 to 2.75 cd). With only three batches its figures vary by 2 to 4 % from one set of seeds to the next, and the 12 % is a high old value meeting a low new one: both loops average about 3.0 cd there. The tables in `../review/iso_19009_2026-12-10.md` were updated after the 12-batch run below.
  - `ENGINE = "numpy"` in the model gives the old loop and, with the same seeds, the old figures exactly.
- **`screens.py` with 12 batches** of rays per face instead of 3, which halves its noise to about 1 to 2 % per figure (about 5 s). Against the 3-batch numba run the figures moved by 0.6 % (median) and 8 % at most; against the old numpy run by 0.4 % and 5.4 % at most. The figure that swung most settled between the two: dead ahead through the nearly clear tube with no tape, 2.97 cd (3.14 old, 2.75 with 3 numba batches). The nearly clear tube with a ±45° window gives 1.53 cd at 90° (1.61 old). The cut-off and tape-and-fin tables in `../review/iso_19009_2026-12-10.md` now carry these figures: they moved by 0.2 cd or less, and no conclusion changed.

## Update 2026-12-24: long and wide tracks rounded (DL-34)

203 corners of the wide and the long tracks became arcs. `paths.py`, `thermal.py`, `brightness.py`, `range_levels.py` and `match_ntc.py` were run again. Nothing of note moved:
- **Paths:** the tracks are a little shorter (VBAT to the lever switch 39.6 → 38.6 mm, VSW back from it 60.2 → 57.1 mm), so the copper from the cell to the drivers drops 54.6 mV in nav (55.9 before) and 43.4 mV in stern (44.3), and loses 38.0 mW in nav (39.0). Driver input at a 3.0 V cell is up by 1 mV (2.765 and 2.838 V). The hottest charging track (4.1 °C) and the most loaded via (0.57 A) are the same.
- **Heat:** every temperature within 0.2 °C; red chips 72.2 °C at 25 °C outside (72.1 before, mean of the string).
- **Light:** candela and green over red within 0.01.

`paths.py` 0.2.1 also corrects how it picks the "main path" (length, widths, vias, inductance): it takes the tracks with at least half the current, and each red string carries exactly half, so a rounding error decided whether a string counted. The limit now has a small margin. With it the old board's red output path reads 61.3 mm and 2 vias, not 36.2 mm and none, and a few other entries of that kind move a little; no drop, loss or temperature changes. The "before" figures above are the old board with the corrected script.

The circuit and the places of the parts did not change, so `drivers.py`, `swap.py`, `ringing.py`, `emi.py`, `revpol.py`, `hotplug.py`, `lever.py`, `screens.py` and `tape.py` were not rerun. `emi.py` has the corners of its current loops typed in from the layout of 2026-12-11.

## Update 2026-12-17: lever switch and three sockets (DA-30, DL-31)

`paths.py` (0.2.0) now follows the lever path: VBAT from Q2 to SW3 pin 2, then VSW from SW3 pin 1 to Q6; SW3's contact (about 20 mΩ) is left out. `paths.py`, `thermal.py`, `brightness.py`, `range_levels.py` and `match_ntc.py` were run again on the new board.
- **Paths:** the supply now runs about 100 mm of copper up to the lever switch and back (6 mm from Q2 to Q6 before). Copper from the cell to the drivers drops 56 mV in nav (28 before) and 44 mV in stern (26), so at a 3.0 V cell the drivers see 2.76 V in nav (2.79) and 2.84 V in stern (2.86), about 15 mV less again with SW3's contact. VBAT 9.9 mW and VSW 15.2 mW of loss in nav, hottest supply track 0.9 °C. While charging, the hottest track rises 4.1 °C and one VBAT via carries 0.57 A (0.43 before; the 0.3/0.6 mm via takes 1.45 A for a 10 °C rise). The driver-to-LED paths and the red string balance are unchanged apart from the rerouted white strings near D20 and D24, which moved by 2 mV or less.
- **Heat:** the red chips are about 1.5 °C warmer in nav (71 → 72 °C at 25 °C outside, 86 → 88 °C at 43 °C, mean of the string), green and U3 up to 0.9 °C; the cell, white and the charger within 0.5 °C.
- **Light:** about 1 % less red and green from the warmer chips; green over red within 0.02 (with the board's thermistor 1.30–1.33 from 30 to 110 °F, 1.29–1.31 before).

The drivers did not change, so `drivers.py`, `swap.py`, `ringing.py`, `emi.py` and `screens.py` were not rerun; `lever.py` covers the new circuit ("Lever switch" above).

## Update 2026-12-13: measured tube, 56.3 mm inside

The RowKraft tube measured 56.3 ± 0.25 mm inside (`common/enclosure/tube_measurements_2026-12-12.md`), so the tube radius went from 28.5 to 28.15 mm in the light model (`common/optics/sidelight_cylinder_model.py`, `design.json`) and in `thermal.py`. `thermal.py`, `brightness.py`, `range_levels.py`, `match_ntc.py` and `screens.py` were run again; the board did not change, so `thermal_dump.py` was not. Nothing of note moved:
- **Heat:** temperatures rise by 0.2 °C or less in the closed tube (red chips 70.8 / 86.3 °C at 25 / 43 °C outside, 0.1 °C up).
- **Light:** candela by 2.2 % or less, green over red by 0.01 or less, the NTC match by under 1 %.
- **Screens:** the tables in `review/iso_19009_2026-12-10.md` move by 0.1 cd or less (for example, tape with a ±45° window, least inside the arc 8.4 → 8.5 cd; a 40 mm bow fin, red at −20° 0.45 → 0.43 cd); they were left as computed for 28.5 mm until the 12-batch run (see "faster runs" above). Two stern figures near the cut-off move by more in proportion but stay small: the nearly clear tube with a ±45° window gives 1.61 cd at 90° (1.44 before).
- **White LEDs, 2026-12-21 (DO-24):** `screens.py` and `tape.py` were run again with D20 and D24 at y 21.8 mm, where they have been since 2026-12-17 (`board.json` still had 19.3). Their stern figures rise by 2 to 4 %; the red and green ones are identical. `brightness.py` traces only red and green, so it was not run.

## Update 2026-12-12: rounded corners and moved fiducials (DL-26, DL-27)

`paths.py`, `thermal.py`, `brightness.py`, `range_levels.py` and `match_ntc.py` were run again on the board with 3.7 mm corners and the fiducials moved. Nothing of note moved: copper drops by 0.01 mV or less, temperatures by 0.8 °C or less (U3 about 0.6 °C cooler), light and green-over-red by 0.01 or less. `revpol.py` and `hotplug.py` print the same results as before. The circuit did not change, so `drivers.py`, `swap.py`, `ringing.py`, `emi.py` and `screens.py` were not rerun.

## Update 2026-12-11, later: port side tidied (DL-24)

`paths.py`, `thermal.py`, `brightness.py`, `range_levels.py` and `match_ntc.py` were run again on the new copper, and the results files are from that run. Copper from the cell to the drivers drops 28 mV in nav (35 mV before) and 26 mV in stern (39 mV). While charging, the hottest track rises 5 °C and no via carries more than 0.50 A. Temperatures of the LEDs and the cell moved by about 1 °C or less and the light by about 1 % or less. The circuit and the LED positions did not change, so the other scripts were not rerun.

## Update 2026-12-11: layout turned round (DA-27)

The LEDs moved to the other long edge and the cell with them, so everything that reads the board was run again: `paths.py`, `thermal.py`, `brightness.py`, `range_levels.py`, `match_ntc.py` and `screens.py`. `revpol.py` was run with R24 at VBAT. The circuit of the drivers did not change, so `drivers.py`, `swap.py` and `ringing.py` were not rerun.

- **Light model:** it was a mirror image of the board (FR-14). `board.json` now names the edge that faces the bow (`bow_edge`), and the model uses it. The candela figures were right before and did not move.
- **Heat model, three corrections:** the snubbers lose C V² f, twice what was entered (AG-42); D32's resistor R36 is off while charging, and D31 with R6 is on (AG-42); the cell holder's place was fixed in the code and is now read from the board.
- **Copper:** 35 mV from the cell to the drivers in nav (49 mV before), driver input 2.79 V at a 3.0 V cell (2.77 V before). While charging, the hottest track rises 8 °C and no via carries more than 0.51 A.
- **Reversed cell:** U9's input stays at −0.28 V or higher, −0.40 V before. The limit is −0.3 V.

## Update 2026-12-10: R17 7.5 ohm and the 8 hour jumper

Sense resistors now: red R14 5.1 || R15 7.5, plus R42 7.5 || R43 10 through Q9; green R16 5.1, plus R17 7.5 through Q10; stern adds R9 5.1 through Q1. The jumper turns Q9 and Q10 off. The older sections below are for 78 mA green and 117 mA stern.

**Drivers against cell voltage** (`results_drivers.json`):

| Case | Cell | LED current | Driver input | Cell current |
|---|---|---|---|---|
| Nav | 4.2 V | red 2 x 56.0, green 65.7 mA | 4.05 V | 527 mA |
| Nav | 3.7 V | red 2 x 56.0, green 65.7 mA | 3.51 V | 616 mA |
| Nav | 3.3 V | red 2 x 56.0, green 65.7 mA | 3.09 V | 723 mA |
| Nav | 3.0 V | red 2 x 56.0, green 65.7 mA | 2.73 V | 849 mA |
| Nav, stacked worst-case parts | 3.2 V | red 2 x 55.8, green 65.7 mA | 2.70 V | 1145 mA |
| Nav, stacked worst-case parts | 3.1 V | red 2 x 50.2, green 65.7 mA | 2.58 V | 1176 mA |
| Nav, stacked worst-case parts | 3.0 V | red 2 x 44.1, green 65.7 mA | 2.46 V | 1184 mA |
| Nav, 8 hour jumper | 3.7 V | red 2 x 32.9, green 39.2 mA | 3.60 V | 335 mA |
| Nav, 8 hour jumper | 3.0 V | red 2 x 32.9, green 39.2 mA | 2.87 V | 434 mA |
| Stern | 4.2 V | white 2 x 52.3 mA | 4.10 V | 342 mA |
| Stern | 3.7 V | white 2 x 52.3 mA | 3.58 V | 397 mA |
| Stern | 3.0 V | white 2 x 52.3 mA | 2.83 V | 536 mA |
| Stern, stacked worst-case parts | 3.0 V | white 2 x 52.0 mA | 2.62 V | 854 mA |

With typical parts every string holds its full current down to a 2.8 V cell. With every limit stacked, red still has its full current at a 3.3 V cell, where VBAT is already 2.97 V, so U9 (3.0 V, on VBAT) switches the board off about there. The dimming the model gives further down (red 79 %, white 99 % at a 3.0 V cell) is not reached.

**Mode change, stern to nav, C8 2.2 µF, 4.2 V cell** (`results_cases_swap_c22.json`, `results_cases_swap_8h.json`):

| Case | Full: green peak, FB peak | 8 hour jumper: green peak, FB peak |
|---|---|---|
| Green VF 2.30 / 2.85 / 3.05 V | 0.67 / 0.67 / 0.63 A, 1.91 / 1.92 / 1.85 V | 0.46 / 0.46 / 0.44 A, 2.07 / 2.07 / 2.05 V |
| Worst case (VF 2.30 V, white 3.2 V, Q4 Vth 1.0 V) | 0.82 A, 2.33 V | 0.57 A, 2.51 V |
| Worst case with 47k on both gates | – | 0.47 A, 2.41 V |

A larger sense resistor lowers the peak current but raises the FB peak. It stays 0.49 V under the pin's 3.0 V maximum, and gate resistors would help little, so none were added. FB stays above 1 V for up to 47 µs with the jumper.

## Driver results against cell voltage (2026-12-09, rerun with the snubbers and Cin 10 uF)

Question: the drivers see about 2.76 V at a 3.0 V cell, below the TPS61165's 3.0 V rated input (`../review/power_paths_2026-12-09.md`). Do the LEDs dim before the cutoff?

TPS61165 data used (SLVS790E, 7.4): switch on-resistance 0.3 typ / 0.6 max at VIN 3.6 V and 0.7 max at 3.0 V (nothing given below 3.0 V); current limit 0.96 / 1.2 / 1.44 A; maximum duty 90 % min, 93 % typ; UVLO 2.2 / 2.5 V. The model uses Dmax 90 % throughout.

- **Typical cases:** switch 0.3 Ω above 3.7 V, 0.4–0.5 Ω below; 1.2 A limit; typical LED Vf; cell 60 mΩ; holder, XB5352A and copper 0.135 Ω; AO3401A about 55 mΩ.
- **Worst cases:** switch 0.7 Ω at a 3.3 V cell rising to 1.0 Ω at 3.0 V (extrapolated); 0.96 A limit; high Vf (red 2.3 V at 55 mA, green 3.05 V at 350 mA, white 3.3 V at 150 mA); cell 0.1 Ω; path 0.16 Ω; AO3401A at its maximum. Every limit at once, so this is a bound, not an expected part.

| Cell | Driver VIN, nav | Red per string | Green | White per string (R9 5.1 Ω, 2026-12-09) | Red duty | Red IL peak | Cell current, nav / stern |
|---|---|---|---|---|---|---|---|
| 4.2 V | 4.04 V | 55.4 mA | 78.4 mA | 58.6 mA | 70 % | 0.44 A | 0.55 / 0.39 A |
| 3.7 V | 3.50 V | 55.4 | 78.4 | 58.6 | 75 % | 0.50 A | 0.65 / 0.46 A |
| 3.3 V | 3.08 V | 55.4 | 78.4 | 58.6 | 79 % | 0.58 A | 0.76 / 0.54 A |
| 3.0 V (cutoff) | 2.72 V | 55.4 | 78.4 | 58.6 | 82 % | 0.67 A | 0.89 / 0.63 A |
| 2.8 V | 2.45 V | 55.4 | 78.4 | 58.6 | 85 % | 0.79 A | 1.04 / 0.72 A |
| 3.3 V, worst | 2.87 V | 55.4 | 78.4 | 58.6 | 85 % | 0.79 A | 1.01 / 0.66 A |
| 3.2 V, worst | 2.67 V | 55.2 | 78.3 | 58.6 | 88 % | 0.95 A | 1.21 / 0.74 A |
| 3.1 V, worst | 2.54 V | 49.3 (89 %) | 78.4 | 58.4 (100 %) | 89 % | 0.96 A (limit) | 1.24 / 0.90 A |
| 3.0 V, worst | 2.43 V | 43.1 (78 %) | 78.4 | 52.5 (90 %) | 90 % (limit) | 0.93 A | 1.23 / 0.92 A |

The table includes the switch-node snubbers (about 45 mW each), which add a few percent to each driver's input current, so the worst cases fall a little further than in the first run without them (red 81 %, white 84 % at 3.0 V). Cin at 10 uF instead of 4.7 uF changes the results by under 0.5 %.

- **Typical parts hold full current to the 3.0 V cutoff and beyond,** even 0.25 V under the rated input: duty and inductor peak stay well inside the limits.
- **Correction, 2026-12-21 (DO-24):** U9 measures VBAT, not the cell. In the stacked worst case VBAT is 2.97 V at a 3.3 V cell (`results_drivers.json`), so the board switches off about there, with red still at full current, and the dimmed rows (3.1 and 3.0 V cell, VBAT 2.69 and 2.58 V) do not happen. Such a board loses about 0.2 V of cell voltage, about 4.5 h of nav instead of 4.7 h, rather than red below the 2 nm minimum. The next two points are the 2026-12-09 reading, kept for the numbers.
- **In the stacked worst case,** red holds to a 3.2 V cell and then falls to 89 % at 3.1 V and 78 % at 3.0 V (current limit, then duty limit); white (117 mA total since R9 became 5.1 Ω on 2026-12-09) holds to 3.1 V and falls to 90 % at 3.0 V (current limit; with the 129 mA of R9 3.9 Ω it fell to 91 % and 82 %). Green is unaffected. On the NCR18650GA the last 0.2 V before cutoff is about 4.5 % of the run, about 12 min in nav. At 78 %, red's worst-case 4.43 cd dead ahead becomes about 3.5 cd: under the 2 nm minimum (4.3 cd), far above 1 nm (0.9 cd).
- **Raising the cutoff to 3.2 V** would remove even the worst-case dimming; 3.3 V (the next SSP61CN part) costs about 8 % runtime (`../review/REVIEWS.md`, appendix).
- Cell current near cutoff reaches 0.89 A typical and 1.24 A worst case, inside the XB5352A's 2.3 A minimum overcurrent trip.

Model limits: as below for the TPS61165 (behavioural, from the datasheet), plus the switch resistance below 3.0 V is extrapolated, the LEDs are fitted to one datasheet point each, and Q4/Q5 are fixed resistors (0.25 / 0.2 Ω). Runs are 20 ms; the 9 ms used at first ended before the loop settled after soft start and read 1–3 % low.

## Mode-change results (2026-12-08)

U4 regulates 78 mA in both modes: white at VOUT 11.8 V (12.6 V with high-Vf white LEDs), green at 6.4-8.6 V depending on the green VF bin (2.30-3.05 V at 350 mA). Cell 4.2 V unless noted.

**Stern to nav** (the 1 uF output capacitor, charged for white, discharges into the green string when Q4 turns on):

| Case | Peak green current | Peak FB voltage | FB above 1 V for |
|---|---|---|---|
| No gate resistors, green VF 2.30 / 2.85 / 3.05 V | 0.76 / 0.74 / 0.65 A | 1.85 / 1.82 / 1.64 V | 3-6 us |
| Worst case: VF 2.30 V, white 3.2 V, Q4 Vth 1.0 V, full 1 uF | 0.93 A | 2.26 V | 8 us |
| Cell at 3.0 V (weaker gate drive), VF 2.30 V | 0.37 A | 0.92 V | - |
| 47k on Q4 only (typical / worst) | 0.49 / 0.68 A | 1.25 / 1.73 V | 17-19 us |
| 47k on Q4 and Q5 (typical / worst) | 0.44 / 0.66 A | 1.12 / 1.68 V | 16-19 us |

- Without any change the peak stays inside the green LED's ratings (1.2 A continuous, 2 A surge for 10 us) and the FB pin stays below its 3.0 V absolute maximum (2.26 V worst case). Q4's on-resistance limits the current more than the hand estimate (about 1 A, FB up to 3.1 V) assumed.
- A gate resistor on Q4 alone lets Q5 turn off before Q4 is on, so for a few microseconds no string conducts and U4 pumps VOUT up (to 12.6 V with 47k, 13.5 V with 100k), which eats part of the benefit. Resistors on both gates avoid that.
- The green current settles to 81 mA within the 0.8 ms run.

**Nav to stern:** the white strings start from the green voltage and ramp up; the white peak is 155 mA total (about 78 mA per string, LEDs rated 150 mA) without resistors, 76 mA with 47k on both gates. FB stays below 0.6 V.

**Conclusion:** no gate resistor is needed. 47k on both Q4 and Q5 would add margin (worst FB 1.68 V instead of 2.26 V) at the cost of two Basic resistors; decided 2026-12-08 to leave Q4/Q5 as drawn.

## Model limits

- The TPS61165 is the behavioural model from `common/sim/drivers.py` (SLVS790 datasheet: peak-current mode, soft start, current limit, UVLO), not a vendor model. The FB pin is an ideal input with no internal clamp.
- Q4/Q5 are level-1 MOSFETs fitted to the AO3422 (Vth 1.5 V, about 0.16 ohm at 4.5 V, Ciss 300 pF, Crss 12.6 pF). The gate drive is an ideal 3 ns step through 30 ohm, as for U8, which made these signals until 2026-12-10. U5 (74HC14) drives the gates now and is weaker: with 100-200 ohm the green peak is 0.77-0.78 A (0.50-0.51 A in 8 hour mode) and FB at most 2.52 V, so the results here still hold.
- The LED models are fitted to one datasheet point (green 2.85 V at 350 mA, white 3.0 V at 150 mA) with a series resistance; the VF cases shift that point.
- The red driver U3, which NAV_EN also switches, is not modelled; VLED is the cell behind 0.15 ohm.

## Update 2026-12-08: C8 2.2 uF and stern at 129 mA

`swap.py` now models R9 (3.9 ohm) through Q1 (AO3400A, gate STERN_EN) from FB to GND, so stern runs about 127-129 mA, and takes the output capacitor as a case parameter. C8 changed from 1 uF to 2.2 uF 50 V 0805 X7R (about 1.2-1.5 uF at 12 V bias; cases at 1.4 uF and the full 2.2 uF). The table below is that 129 mA run; `results_cases_swap_c22.json` now holds the 2026-12-10 rerun at about 104 mA (see "Mode change" near the top). The earlier table above used the old 1 uF and 78 mA white.

| Case (cell 4.2 V unless noted) | Peak green | Peak FB | FB above 1 V for |
|---|---|---|---|
| Stern to nav, green VF 2.30 / 2.85 / 3.05 V, 2.2 uF | 0.76 / 0.77 / 0.72 A | 1.85 / 1.86 / 1.80 V | 21 / 13 / 11 us |
| Same with 1.4 uF | 0.76 / 0.77 / 0.72 A | 1.85 / 1.86 / 1.80 V | 13 / 9 / 7 us |
| Worst case (VF 2.30 V, white 3.2 V, Q4 Vth 1.0 V, 2.2 uF) | 0.94 A | 2.27 V | 22 us |
| Cell 3.0 V, VF 2.30 V, 2.2 uF | 0.38 A | 0.92 V | - |
| Nav to stern, 2.2 uF (white total peak) | 0.16 A (about 80 mA per string) | 0.30 V | - |

- The bigger capacitor does not raise the peak (Q4's on-resistance sets it); it only stretches the pulse, about 2x. The worst case, 0.94 A for about 20 us, is inside the green LED's 1.2 A continuous rating, though longer than the 10 us of the 2 A surge figure; the FB pin stays below its 3.0 V absolute maximum.
- The higher stern current does not raise the green peak either: VOUT before the swap rises only from about 11.8 to 12.3 V.
- Nav to stern: the white strings ramp up without overshoot beyond about 80 mA per string (LEDs rated 150 mA).

## Rerun 2026-12-09: the first sweep with the current script

`results_cases_swap.json` was regenerated with the current `swap.py`, so the first sweep (`cases_swap.json`) now includes R9 5.1 ohm through Q1 and runs stern at about 116 mA, with 2 x 10 uF on VLED and the DSK16 diode. The output capacitor is still that sweep's old one: 0.8 uF effective (1 uF in the worst cases). The table at the top of this file is the earlier run, at 78 mA white; the file no longer matches it.

**Superseded 2026-12-10:** the file now holds a rerun at about 104 mA stern, so the table below no longer matches it either. The peaks are lower in green (worst case 0.82 A, was 0.94 A) and slightly higher on FB (2.33 V, was 2.26 V), still under the 3.0 V maximum, so the conclusion is the same.

| Case (cell 4.2 V unless noted) | Peak green | Peak FB | FB above 1 V for | Peak VOUT |
|---|---|---|---|---|
| Stern to nav, no gate resistors, green VF 2.30 / 2.85 / 3.05 V | 0.76 / 0.77 / 0.71 A | 1.85 / 1.86 / 1.77 V | 7 / 5 / 4 us | 12.2 V |
| Worst case (VF 2.30 V, white 3.2 V, Q4 Vth 1.0 V, 1 uF) | 0.94 A | 2.26 V | 9 us | 13.0 V |
| Cell 3.0 V, VF 2.30 V | 0.38 A | 0.92 V | - | 12.2 V |
| 47k on Q4 only (VF 2.85 V / worst) | 0.54 / 0.71 A | 1.37 / 1.82 V | 20 / 22 us | 13.4 / 13.7 V |
| 47k on Q4 and Q5 (VF 2.85 V / worst) | 0.48 / 0.69 A | 1.24 / 1.75 V | 19 / 21 us | 12.3 / 13.1 V |
| 100k on Q4 only (VF 2.30 V) | 0.50 A | 1.27 V | 40 us | 14.6 V |
| Nav to stern, no resistors / 47k on both (white total peak) | 0.17 / 0.10 A | 0.33 / 0.21 V | - | 12.0 V |

- The unresisted peaks barely move: the worst case is still 0.94 A green and 2.26 V on FB, under the pin's 3.0 V maximum.
- With gate resistors the peaks are still a little higher than at 78 mA, because more charge sits on the output capacitor at the higher stern voltage, and FB stays above 1 V longer.
- A resistor on Q4 alone now lets VOUT rise to 13.4 V with 47k and 14.6 V with 100k while neither string conducts (was 12.6 V and 13.5 V). That is still well within C8's 50 V rating.
- The conclusion stands: no gate resistor is needed.

## AO3400A for Q4/Q5 (2026-12-09, rejected)

Question: could Q4/Q5 (AO3422) become AO3400A, the part Q1 already uses, to drop a JLCPCB part number? `python swap.py cases_swap_ao3400a.json` (writes `results_cases_swap_ao3400a.json`): the stern-to-nav and nav-to-stern swaps with the AO3400A's lower threshold and higher gain and capacitance, C8 2.2 uF. The figures are from the 2026-12-10 rerun at about 104 mA stern; the 2026-12-09 run behind the decision gave 1.33 A and 3.20 V in the worst case.

| Case (stern to nav) | Green peak | FB peak | FB above 1 V |
|---|---|---|---|
| Typical Vf 2.85 V, no gate resistor | 0.83 A | 2.41 V | 14 us |
| Low Vf 2.3 V, no gate resistor | 0.97 A | 2.75 V | 21 us |
| Worst, no gate resistor | 1.15 A | 3.23 V | 23 us |
| Worst, 47k on both gates | 0.78 A | 2.36 V | 39 us |
| Worst, 100k on both gates | 0.63 A | 1.92 V | 56 us |

- Without gate resistors the AO3400A turns on much faster than the AO3422, and the worst case puts 3.2 V on FB, over the pin's 3.0 V maximum (the AO3422: 0.82 A, 2.33 V).
- 100 kOhm on both gates brings it back under the AO3422's figures but adds two resistors and slows each swap. Nav-to-stern is harmless either way (green under 0.1 A).
- Decision: keep the AO3422 (DA-13 in `../review/REVIEWS.md`).

## Update 2026-12-09: R9 5.1 ohm, stern at 117 mA

R9 changed from 3.9 Ω (C137529) to 5.1 Ω on the R16/R17 line (C17724) to drop a JLCPCB part number. `drivers.py` and `swap.py` now default to 5.1 Ω, and `paths.py` takes 117 mA white. Reruns: `python drivers.py cases_drv.json results_drivers.json`, `python swap.py` with all three case files, `python paths.py`. The last `swap.py` rerun also put the fitted parts in the model (C4 and C7, 2 x 10 µF on VLED, and the DSK16 diode instead of 4.7 µF and a B5819W), which moved no peak by more than 1 mA or 10 mV in the as-fitted cases.

- **Stern:** 58.6 mA per white string, 117 mA total (was 64.5 and 129), FB sense 1.70 Ω. Cell draw 0.39–0.63 A from 4.2 V to the 3.0 V cutoff (1.64–1.88 W), about 10 % less than before. U4 inductor peak 0.67 A at a 3.0 V cell (was 0.76 A). The worst-case parts hold full white current to a 3.1 V cell (90 % at 3.0 V).
- **Mode change:** stern to nav still peaks at 0.76 A green typical and 0.94 A worst case, FB 2.26 V worst, above 1 V for up to 21 µs; nav to stern peaks at 0.16 A white total. Within the same ratings as before.
- **Paths:** with the lower stern current the supply-path drop through the parts in stern falls from 148 to 133 mV, and the drivers see 2.82 V at a 3.0 V cell; nav is unchanged.
- C5/C8/C14 moved the same day from X7R (CL21B225KBYNNNE) to X5R (CL21A225KBQNNNE, Basic), same 2.2 µF 50 V 0805. The swap cases at 1.4 µF and 2.2 µF already bracket the bias-derated capacitance.
