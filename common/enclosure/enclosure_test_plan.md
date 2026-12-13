# Enclosure and RowKraft beacon test plan

Measurements on a real RowKraft KraftLight Beacon. Our boards are drop-in replacements for its board, so its tube is our enclosure. Each test below replaces an assumption in one of the models:
- `common/optics/sidelight_cylinder_model.py`: our boards' optics, design report (preliminary), "Runtime and visibility" and "The light in its enclosure";
- `common/enclosure/calc/rowkraft.py` and `rowkraft_cases.py`: the RowKraft light (enclosure report §R3);
- `common/enclosure/calc/rowkraft_drive.py`: RowKraft resistor drive (design report, preliminary, "Brightness compared with the RowKraft beacon").

This plan replaces the lists in `enclosure_optics_2026-12-09.md` §R6 and `rowkraft_nav_board_2026-12-09.md` §11, adding the tube measurements. Every light reading uses an **Opple Light Master III or 4** ("the Opple") instead of a phone, with the Light Master app. Record results in the sheet at the end and date each entry.

## Using the Opple with red and green light

The Opple is a multi-channel colour sensor tuned for white LED lighting. It works out lux from a reconstructed spectrum, and the seller listings warn that narrowband (single-colour) light gives wrong readings. That matters here, because the sidelights are red (about 625 nm) and green (about 525 nm). How to work with it:
- **Ratios are safe.** A ratio of two readings of the same light (with and without the wall, one angle against another, start against end of run) cancels the Opple's colour error. Most of this plan is ratios: B2–B4, C6, and the shape of D over angle and time.
- **White is safe.** Readings of the white stern LEDs or a white torch can be taken at face value, to within the Opple's roughly ±5–10% (forum comparisons with lab meters).
- **Absolute red and green candela need a correction factor.** Get it once for your Opple (D0): read the bare red and green LEDs with the Opple and with a V(λ)-corrected photodiode lux meter (a class B or C meter; borrow or rent one). Multiply every red or green reading by its factor. Without D0, treat absolute red and green candela as uncertain by about ±30%, and say so with the results.
- **Ignore CCT, CRI and Duv** for red and green; they mean nothing for a single colour. The Opple's spectrum view gives only a rough peak wavelength for them, so C5 still uses a spectrometer or grating.
- **Low light:** the D readings are around 2–20 lx. That is well within the Opple's range, but take each reading as the average of 3 and record the dark reading (light off) to subtract.

Already measured: the board outline, 55 × 109 mm (each rounded down to the whole mm); the tube's diameters and lengths on 2026-12-12 (`tube_measurements_2026-12-12.md`).

## Priorities

1. **Tube geometry (A) and wall transmission (B).** They set every model's output. The diameters were measured on 2026-12-12 and the models use them; the inside length and the wall's transmission have not been measured. Wall transmission is the largest single unknown: the end-of-run result moves by about 9% for every 0.1 change in transmission, and from 0.83 cd to 0.90 cd between T = 0.6 and 0.7.
2. **Intensity (D).** It checks all the models at once.
3. **Electrical (C) and runtime (E).** They pin down the resistor-drive guesses in the report's RowKraft brightness comparison.
4. **Charging (F).** This is reference only.

## Equipment

| Item | Used in | Notes |
|---|---|---|
| Digital calipers, 0.01 mm | A, B, C | |
| Steel rule or tape | A, D | |
| Opple Light Master III or 4, with the Light Master app | B, C6, D | All light readings. The sensor window is on the end of the unit; measure distances to the window, and point it straight at the light. A small tripod or clamp holds it still. |
| V(λ)-corrected photodiode lux meter (borrowed or rented) | D0 | Only to find the Opple's correction factors for red and green. Optional, but without it absolute red and green candela are uncertain by about ±30%. |
| Multimeter, two if possible | C, E, F | mA range for the cell current, mV for the voltage across the resistors |
| USB power meter (inline) | F | Charge current and mAh |
| Phone spectrometer app or a diffraction grating card | C5 | Green dominant wavelength |
| Small white LED torch | B | Light source for the wall test |
| White printer paper | B4, C6 | Reflectance reference, about 0.85–0.9 |
| Thermocouple thermometer, two channels if possible, and Kapton tape | G | |
| Dark room at least 2 m long, a matt black backdrop, a protractor or printed angle sheet | D | |
| Spare enclosure base (sold as a RowKraft replacement part) | B3, optional | Only if you want an offcut for a flat-sample measurement |

Keep the board out of water and avoid shorting the LiPo leads. Nothing here needs the cell disconnected except C4.

## A. Tube geometry

Model inputs: the tube radius (28.15 mm, measured 2026-12-12; 28.5 mm assumed before), the inner length (115 mm), the board-to-wall gap and the end-cap reflectance.

| # | Measure | How | Expected / model value |
|---|---|---|---|
| A1 | Inside diameter | Calipers' inside jaws at the open rim. Measure at 3 angles 60° apart and average. Note any ovality. | ≥ 55–56 mm (the board fits); model 57 mm until 2026-12-12, then the measured 56.3 mm |
| A2 | Inside diameter deeper in | If the calipers reach, at about 40 mm and 80 mm deep. Otherwise slide in a card cut to width until it binds. | Taper of moulded jars is usually under 1 mm |
| A3 | Outside diameter | Calipers on the cylinder body, 3 angles | Gives the wall thickness with A1 (cross-check B1) |
| A4 | Inside length | Depth rod of the calipers from the rim to the closed end, then add the lid's thread engagement (A6) | Model 115 mm |
| A5 | Board position | With the board in and the lid on: gap from each long board edge to the wall (feeler strips or calipers at the rim), and the gap from the board's far end to the closed end | Gap about 0.5 mm per side if the ID is 57 mm |
| A6 | Lid | Inside depth of the lid, the thread engagement length, and the colour of the liner disc (white, clear, black) | Model treats the caps as about 60% reflective |
| A7 | Closed end | Colour and translucency of the closed end and the clip fin. Does light leak out of the end? | |
| A8 | Lit length | With the light on in a dim room, the length of the glowing section on the outside, from rim to closed end | Model lights the whole inner length |
| A9 | LED positions | On the board: the distance of each LED column centre from the board's long edge, and the row positions from the USB end | Model ±21 mm from the axis (about 6.5 mm in from each edge), 25 mm row pitch |

## B. Wall

Model inputs: total diffuse transmission T (model sweeps 0.35–0.65; most plausible 0.55–0.65), wall reflectance (about 1 − T − 0.03), diffusion and thickness.

| # | Measure | How | Expected |
|---|---|---|---|
| B1 | Wall thickness | Calipers at the open rim, at 4 points. Also A3 minus A1, divided by 2. | 1.0–1.5 mm |
| B2 | Transmission, intact tube (non-destructive) | Put the empty tube on its side in a dark room. Shine the white torch into the open end, pointing at the inside wall about halfway along. Hold the Opple's window flat against the outside wall directly over the bright spot and read E_through. Remove the tube, keep the torch and the Opple at the same distance and angle, and read E_open. T ≈ E_through / E_open. Repeat at 3 spots. Then repeat with a red and a green LED of the board as the source (lit on the bench, aimed the same way): the ratio is valid for any colour, and it shows whether the wall passes red and green differently from white. | 0.5–0.8 (it includes some light bounced around inside) |
| B3 | Transmission, flat sample (optional, destructive) | Cut a 20 × 20 mm piece from a spare base. Under a steady lamp, read the Opple with and without the piece flat over its window. T = E_with / E_without. | 0.5–0.75 for natural PP or HDPE |
| B4 | Wall reflectance | Under a lamp at an angle, hold the Opple's window 20 mm from a sheet of white paper, facing it, and read. Replace the paper with the wall offcut (or the tube wall, backed with black) and read again. Ratio × 0.88 is the wall's reflectance. Keep your hand and the Opple from shading the spot. | About 1 − T |
| B5 | Diffusion | Look at a bright point source (a phone torch) through the wall from 0.5 m. Note whether the source shows as a distinct spot (weak diffuser) or the wall glows evenly (strong diffuser). A photo is enough. | Strong: hot spots blurred but visible |
| B6 | Material | Look for a recycling mark or moulding text on the base or lid. Try a fingernail scratch and see whether it whitens (PP and PE whiten; polyurethane does not). | RowKraft says "polyurethane"; it looks like PP or HDPE |

## C. Board and electrical

Model inputs: LED current per bank, resistor values, LED type, board reflectance (model 0.65–0.75).

| # | Measure | How | Expected |
|---|---|---|---|
| C1 | Resistor values | Read the colour bands on "Red", "Green", and the charger's two resistors (PROG and STAT). If the bands are unclear, measure in circuit with the cell disconnected (C4) or note the value as unread. | The report's RowKraft comparison guesses 25 Ω (red) and 27 Ω (green) per bank |
| C2 | Bank current | With the light on, measure the voltage across the "Red" and "Green" resistors. I = V / R. Do it at full charge and again after about 6 h. | Red about 12 mA per LED (73 mA per bank) at 3.7 V |
| C3 | Cell voltage | Across the "RED"/"BLACK" pads, at the same times as C2 | 4.1–4.2 V full; about 3.6 V at 7 h |
| C4 | Cell current | Unsolder one cell lead (or use a series pad, if fitted) and put the multimeter's mA range in series. Read at full charge and at about 3.6 V. | About 150 mA full, about 120 mA average, about 100 mA late |
| C5 | Green wavelength | Point the phone spectrometer at a green LED through the bare board (no tube). Record the dominant wavelength. | 520–525 nm expected; COLREG green needs about 508 nm or below |
| C6 | Board reflectance | As B4: the Opple's window 20 mm from white paper, then from a clear patch of the board at least 30 mm across (away from LEDs and parts), under the same lamp. Ratio × 0.88 is the board's reflectance. | 0.6–0.8 for white mask |
| C7 | LED forward voltage | Voltage across one LED in each bank while on | Red about 1.9 V, green about 2.7 V at the running current |
| C8 | Charger chip | Read the marking code on the 5-pin chip | "KDxx" would mean an MCP73831 |
| C9 | Switch wiring | Continuity across the switch with the lever pressed and released | Closed when pressed (COM–NO) |
| C10 | LED dome | Calipers on the dome diameter and height | 4.8–5 mm straw hat |
| C11 | Cell protection | Peel back the Kapton tape on the pouch and look for a small protection board | Expected present |

## D. Intensity

This checks the models end to end. Candela = lux × distance². COLREG limits at the arc edge: 0.9 cd for 1 nm, 4.3 cd for 2 nm, and 0.63 cd for a statute mile.

**D0. Colour correction factors (once per Opple).** With the board out of the tube and the light on, put the V(λ) meter at 0.3 m straight in front of one bank (red, then green) and read it. Put the Opple's window at exactly the same spot and read it. Correction factor = V(λ) reading ÷ Opple reading, one for red and one for green. Do the same with the stern board's white LEDs as a check: that factor should be within about 0.9–1.1. Before each later session, read a fixed white source (a bare LED bulb at a marked distance) to confirm the Opple hasn't drifted.

**Setup:**
- A dark room. Stand the light upright with the lid on, with its middle at the height of the Opple's window.
- Use **d = 0.5 m** from the tube axis to the Opple's window. That is at least 4× the tube length; 1 m is better if the readings stay above about 1 lx.
- Turn the light, not the Opple, between angles: mark the angles on a sheet under the base.
- Average 3 readings at each angle, subtract the dark reading (light off), then apply the D0 factor for red and green.
- Thresholds at 0.5 m: 0.9 cd = 3.6 lx, 4.3 cd = 17.2 lx, 0.63 cd = 2.5 lx. At 1 m they are 0.9, 4.3 and 0.63 lx.

| # | Angle (0° = dead ahead, along the board's edge) | When |
|---|---|---|
| D1 | 0° (dead ahead), 45°, 90° (abeam), 112.5° (arc edge), each side | Full charge, within 15 min of switch-on |
| D2 | The same angles | After about 4 h |
| D3 | The same angles | After about 7 h, and again just before the light visibly dims |
| D4 | Stern light, if available: dead astern and at 67.5° either side | Full charge and after about 7 h |
| D5 | Flicker, our own boards only (the Opple's flicker mode, where your model has it) | Each mode, especially if the green LEDs are PWM-dimmed. RowKraft's resistor drive does not flicker. |

Model predictions for the RowKraft bow light, typical LEDs, with the wall at T = 0.6 (enclosure report §R3, `rowkraft_cases.py` geometry d: the measured 56.3 mm tube; the 57 mm tube gave the same to within 0.01 cd):

| | Start of run | 3.7 V | End of run |
|---|---|---|---|
| Red abeam | 1.42 cd | 1.13 cd | 0.82 cd |
| Red dead ahead | 0.73 cd | 0.59 cd | 0.43 cd |
| Green abeam (525 nm) | | 1.76 cd | 0.88 cd |

The simpler basis of the report's RowKraft comparison (56° off the LED axis, 30% enclosure loss) gives red 1.24 → 1.0 cd and green 1.5 → 1.1 cd over the run.

## E. Runtime

| # | Measure | How |
|---|---|---|
| E1 | Run time | Charge fully, close the lid, note the time. Check every 30 min after 6 h. Note when the light visibly dims and when it goes out. |
| E2 | Cell voltage over the run | With the lid off and the switch held closed (tape the lever), log the cell voltage every hour. If the run is too long to watch, log at 0, 4, 7 and 8 h and at the end. |

Expected: about 8–9 h to the cell's cut-off (`rowkraft_drive.py`: 8.8 h to 3.0 V).

## F. Charging (reference)

| # | Measure | How | Expected |
|---|---|---|---|
| F1 | Charge current | Inline USB power meter, at the start of the charge | 250–500 mA |
| F2 | Charge time and energy | From flat (end of E1) until the yellow LED goes out; note the mAh the meter shows | 2.5–4 h; about 1000 mAh in |
| F3 | Socket condition | Look for corrosion on the USB-B socket and the plug, and check whether the plug seats firmly | The commonest field failure |

## G. Temperature (our own boards)

Checks `designs/d18650/sim/thermal.py`. Tape thin thermocouples down with Kapton, close the lid (leave it open for G3), and leave the light in still air for at least an hour, until the readings move by less than 0.5 °C in 10 minutes. Note the air temperature outside.

| # | Measure | How | Expected at 25 °C (77 °F) |
|---|---|---|---|
| G1 | Cell, nav | Thermocouple on the middle of the cell | About 40 °C; about 34 °C with the 8 hour jumper |
| G2 | Board beside the middle red LED, nav | Thermocouple on the copper next to the LED pad | About 65–70 °C |
| G3 | TH1 and cell, charging from a low cell | Enclosure open (the USB sockets are inside), board out in still air. Thermocouple beside TH1 and on the cell | TH1 about 36 °C, cell about 31 °C; note whether the USB current halves |
| G4 | Red light, cold and warm | Opple at a fixed spot, at switch-on and after an hour | Warm about 70–75 % of the first reading |
| G5 | 8 hour jumper (d18650 J3, 2.0 mm cap) | Cell current, light on both sides, and run time, with the cap on 4HR (full) and on 8HR | Cell current about 0.69 and 0.39 A; red about 69 % and green about 59 % of the full light; about 4.7 and 8.4 h |

## Record sheet

Unit: ______ (bow / stern, serial label: ______)   Date: ______   Measured by: ______

**A. Tube**

| # | Reading 1 | Reading 2 | Reading 3 | Mean | Notes |
|---|---|---|---|---|---|
| A1 ID at rim (mm) | 56.3 | | | 56.3 ± 0.25 | 2026-12-12, one reading; `tube_measurements_2026-12-12.md` |
| A2 ID deeper (mm, depth) | | | | | |
| A3 OD (mm) | 59.4 | | | 59.4 ± 0.25 | 2026-12-12, one reading |
| A4 inside length (mm) | | | | | 2026-12-12: outside length 113.5 ± 0.25 with the cap off, 117.6 ± 0.25 with it on |
| A5 edge gaps (mm, each side) / end gap | | | | | |
| A6 lid depth, thread length (mm), liner colour | | | | | 2026-12-12: cap 20 ± 0.25 high, overlaps the tube by 15.9 ± 0.75 |
| A7 closed end colour, light leak | | | | | |
| A8 lit length (mm) | | | | | |
| A9 LED column offset from edge (mm), row positions (mm) | | | | | 2026-12-12 photo 02: columns 19.8 / 21.1 mm from the centre line; rows 18, 47, 83 and 24, 47, 76 mm from one end (±5%) |

**B. Wall**

| # | Reading 1 | Reading 2 | Reading 3 | Result | Notes |
|---|---|---|---|---|---|
| B1 thickness (mm) | | | | 1.55 ± 0.25 | 2026-12-12, from (A3 − A1) / 2 |
| B2 white torch: E_through / E_open (lx) | | | | T = | |
| B2 red LED: E_through / E_open (lx) | | | | T = | |
| B2 green LED: E_through / E_open (lx) | | | | T = | |
| B3 flat sample E_with / E_without (lx) | | | | T = | |
| B4 wall vs paper | | | | ρ = | |
| B5 diffusion (spot / blurred / even) | | | | blurred | 2026-12-12 photos: spots about 2 : 1 over the gaps; `tube_measurements_2026-12-12.md` |
| B6 marking, scratch test | | | | | |

**C. Board and electrical**

| # | Full charge | After about 6 h | Notes |
|---|---|---|---|
| C1 R_RED / R_GRN / PROG / STAT (Ω) | | — | |
| C2 V across R_RED / R_GRN (mV) | | | |
| C2 bank current red / green (mA) | | | |
| C3 cell voltage (V) | | | |
| C4 cell current (mA) | | | |
| C5 green dominant wavelength (nm) | | — | |
| C6 board vs paper | | — | ρ = |
| C7 Vf red / green (V) | | | |
| C8 charger marking | | — | |
| C9 switch: closed when pressed? | | — | |
| C10 dome diameter / height (mm) | | — | |
| C11 protection board on cell? | | — | |

**D. Intensity** (Opple model: III / 4; distance d = ____ m; dark reading ____ lx; correction factors from D0: red ____, green ____, white ____; white-source check ____ lx)

| Angle | Side | Start (lx) | About 4 h (lx) | About 7 h (lx) | Before dimming (lx) | cd = lx × d² |
|---|---|---|---|---|---|---|
| 0° | | | | | | |
| 45° | port | | | | | |
| 45° | stbd | | | | | |
| 90° | port | | | | | |
| 90° | stbd | | | | | |
| 112.5° | port | | | | | |
| 112.5° | stbd | | | | | |

**E. Runtime**

| Time (h) | 0 | 4 | 7 | 8 | Dims | Out |
|---|---|---|---|---|---|---|
| Cell voltage (V) | | | | | | |
| Clock time | | | | | | |

**F. Charging**

| Charge current (mA) | Time to full (h) | mAh in | Socket condition |
|---|---|---|---|
| | | | |

## After testing

Put the measured values into the models and rerun them:
- Tube radius and length (A1, A4): the `R` and `H` defaults of `trace()` in `common/optics/sidelight_cylinder_model.py`, and `constraints.enclosure` in each `design.json`. Then rerun the report renders: `python report/build.py --all --renders`.
- Wall transmission and reflectance (B2–B4) and board reflectance (C6): the wall cases in `sidelight_cylinder_model.py` and the `WALL` constant in `common/render/light.py`.
- RowKraft geometry and currents (A9, C1–C4): `GEOMS` and the cases in `common/enclosure/calc/rowkraft_cases.py`, and `choose()` or fixed resistors in `rowkraft_drive.py`.
- Intensity (D): compare with the predictions above. If the measured red abeam at the end of the run differs from 0.82 cd by more than about 30%, check B2 and C2 first.
