# d18650: heat in the tube, sidelight brightness and lower power levels (2026-12-10)

**Rerun 2026-12-11** on the turned layout (DA-27), with the heat model's snubber loss, charge LED and cell holder place corrected. The tables and pictures up to "8 hour jumper" are from that run, and so is the table "How much dimmer it looks". Red runs about 1.5 °C warmer than in the first run and gives about 1 % less light; the conclusions are the same. The studies at the end keep their first figures.

**Rerun again 2026-12-11** after the port side was tidied (DL-24). Red, green, cell and TH1 stay within about 1 °C and the light within about 1 %, so the tables below keep the figures of the first rerun. The green/white driver U4 is about 3 °C warmer in nav, and the white chips about 1 °C warmer in stern. The picture is of the new layout.

**Rerun 2026-12-12 and 2026-12-13** (rounded corners and moved fiducials; then the measured 56.3 mm tube, radius 28.15 mm in place of 28.5): the same holds, so the tables still keep the figures of the first rerun. Against the latest results (`sim/README.md`) they are within about 1 °C and 1 % (for example red at 43 °C, 86.3 °C against 87 °C here; red dead ahead at the reference wall, 3.58 cd against 3.56 cd).

**Rerun 2026-12-13, with the cap.** The light model now includes the tube's opaque screw cap over the top 15.9 mm (measured), which absorbs the light that reaches it. That takes about 4 % of the sidelights' light dead ahead at the 75 % walls and about 9 % at a fully diffusing 35 % wall, so the tables below read a little high. Red dead ahead at 25 / 43 °C is now 3.44 / 3.01 cd at the reference wall, 1.75 / 1.53 cd at the clearest, 6.83 / 5.97 cd fully diffusing at 75 %, 5.22 / 4.56 cd at 50 % and 4.00 / 3.50 cd at 35 %; the share of boards reaching 2 nm at the reference wall is 69 % / 38 %. Two readings change: a fully diffusing 35 % wall no longer reaches 4.3 cd at 25 °C, and with the thermistor green falls below 4.3 cd at the reference wall above about 85 °F, not 90 °F. Green over red is unchanged to within 0.01. 1 nm is still met at every 75 % wall, hot or cold, with or without the jumper (1.06 cd at the clearest wall, 43 °C, jumper on). Temperatures do not depend on the light model and did not change.

Calculated, not measured. Scripts: `designs/d18650/sim/thermal_dump.py`, `thermal.py` and `brightness.py`. They use the combined board's real copper, with the ground pour and vias around the LEDs and the 8 hour jumper (both below). The hottest night considered is 43 °C (110 °F), a user decision; 49 °C (120 °F) was used before.

## Main results

1. **Red dims as it warms.** In still air at 25 °C (77 °F) the red chips run at about 71 °C and give 67 % of their cold light. At 43 °C (110 °F) they run at about 87 °C and give 59 %.
2. **2 nm red dead ahead depends on the tube wall.** It passes if the wall diffuses fully and fails if a 75 % wall scatters mostly forward. 1 nm passes at every 75 % wall studied, hot or cold.
3. **At 43 °C (110 °F) outside the cell reaches about 56 °C in nav mode, inside Panasonic's 60 °C limit for use.** It passes 60 °C when the air outside is above about 47 °C (117 °F). With all the pessimistic assumptions at once it reaches 61 °C.
4. **Heat while charging is not a concern:** the enclosure is open then (user decision).
5. **The 8 hour jumper gives about 8.4 hours of nav** and looks about 12–23 % dimmer. Boats under 12 m only.

## Heat

### Method

- The board is a 0.25 mm grid of both copper layers, with FR-4 between, the vias and each part's heat. Heat leaves by natural convection and radiation to the tube wall, then to the outside air. The cell is a separate lump.
- Weather: still air, and a 3 m/s wind. "Hot case" adds 15 % heat and takes 20 % off every heat transfer, and gives the cell more heat of its own; "cool case" is 10 % less heat and 25 % more transfer.
- The red chip-to-board resistance (30 K/W) is an assumption: the TUOZHAN datasheet gives none. The green LED's is from OSRAM.
- Checks: halving the grid step moved the red temperature by 0.3 °C, heat in and out balance to 0.01 %, and no heat gives no rise.

### Results, still air

| Mode | Outside | Red chips, average | Cell | TH1 |
| --- | --- | --- | --- | --- |
| Nav | 10 °C (50 °F) | 58 °C | 26 °C | 39 °C |
| Nav | 25 °C (77 °F) | 71 °C | 40 °C (38–45) | 52 °C |
| Nav | 35 °C (95 °F) | 80 °C | 49 °C | 61 °C |
| Nav | 43 °C (110 °F) | 87 °C | 56 °C (54–61) | 68 °C |
| Nav, 8 hour jumper | 25 °C (77 °F) | 53 °C | 34 °C | – |
| Nav, 8 hour jumper | 43 °C (110 °F) | 69 °C | 51 °C | – |
| Stern | 25 °C (77 °F) | white 49 °C | 35 °C | 40 °C |
| Stern | 43 °C (110 °F) | white 66 °C | 52 °C (50–55) | 57 °C |

A 3 m/s wind takes about 4 °C off everything. In the hot case at 43 °C the red chips reach 97 °C on average and 102 °C at the hottest.

![Board temperatures](heat_map_2026-12-10.png)

### Ground pour and vias around the LEDs (done)

The LED tracks ringed the area around the LEDs, so KiCad dropped the ground pour there as islands. Forty GND vias (0.3 mm holes) and a 0.8 mm shift of part of the `DW_VCC` track (B.Cu) let it fill on both faces. At 25 °C in still air the red chips dropped from 80 to 71 °C (69 °C since green went to 66 mA, 71 °C on the turned layout) and give about 8 % more light. DRC: 0 errors, 0 warnings, 0 unconnected, parity clean. The GND-return drop falls from 3.3 to 2.5 mV; LED current error from GND offset is now at most 0.6 %, as before.

### The cell's own limits

The cell is a Panasonic/Sanyo NCR18650GA. Panasonic's specification gives:

| Limit | Value |
| --- | --- |
| Discharging | −20 to 60 °C |
| Charging | 10 to 45 °C in the 2015 issue, 0 to 45 °C in the 2024 issue (half current below 10 °C) |
| Surface temperature, never above | 70 °C |
| Do not use or place it above | 80 °C |
| Storage | up to 50 °C for a month, 40 °C for three months, 20 °C for a year |
| Weight, resistance | under 49.5 g; under 38 mΩ at 1 kHz (2015 issue; the 2024 issue allows 100 mΩ) |

- **Thermal runaway:** Sandia tested fully charged Panasonic 18650 cells of the same NCA chemistry. They began to heat themselves at 132 °C and ran away at about 166 °C. These were not confirmed to be the NCR18650GA, and no test of this exact cell was found.
- **Heat made by the cell:** the model uses about 65 mΩ at DC, which is 0.035 W in nav, or 2 % of the heat in the tube. Batemo measured a 1.6 °C surface rise on this cell at 0.33 A, which suggests more than resistance alone. The hot case therefore adds 0.12 W in nav, worth about 2 °C.
- **Inside the cell:** with 0.43 W/mK across the winding (NASA, measured on a Samsung 18650), the cell's own heat makes its core less than 1 °C warmer than its can. One temperature for the whole cell is enough.

### Cell temperature on a 43 °C (110 °F) night

| Cell reaches 60 °C when the air outside is at | Still air | 3 m/s wind | Hot case |
| --- | --- | --- | --- |
| Nav | 47 °C (117 °F) | 51 °C (125 °F) | 42 °C (107 °F) |
| Stern | 52 °C (125 °F) | 54 °C (130 °F) | 48 °C (119 °F) |

- **The target is 60 °C,** Panasonic's limit for this cell in use (50 °C was used before). Nav adds about 13 °C to the air, so the cell is at about 56 °C: 4 °C inside the limit, or 1 °C over in the hot case, and well under the 70 °C surface limit.
- It is about 70 °C below the point where the tested cells began to heat themselves, so the concern is faster ageing and use outside the specification, not a fire.
- **The 8 hour jumper keeps the cell at about 51 °C.** It is only for boats under 12 m.
- **A thermistor that dims the drivers is possible but not recommended.** TH1 is only powered by the charger when USB is connected, and it reads about 12 °C above the cell in nav, so this needs a second thermistor feeding each driver's FB node. It would dim the navigation lights on exactly the nights it acts, and at 110 °F it is not needed.

### Making the cell last

Heat and a full charge age the cell faster: the protective film on its anode (the SEI layer) keeps growing and uses up lithium and electrolyte. The board cannot change that much, but care does:

- **Store it cool and about half charged.** Panasonic allows 50 °C for up to a month, 40 °C for three months and 20 °C for a year.
- **Keep the light out of a hot car or boathouse,** and in the shade before use.
- Charge it shortly before it is needed instead of keeping it full. The gentlest charge is at room temperature; below 10 °C the charger waits.

### Charging (enclosure open, no concern)

Accepted as it is: charging happens with the enclosure open (user decision, 2026-12-10). For the record:

The USB-C sockets are inside the tube, so the light has to be opened to charge it. The main case is the board out of the tube in still room air. A board left inside the open tube is somewhere between that and the closed tube.

| Case | Full rate up to | Stops above |
| --- | --- | --- |
| **Board in open air** | **35 °C (95 °F)** | **43 °C (110 °F)** |
| Open air, hot case | 30 °C (86 °F) | 41 °C (107 °F) |
| Closed tube, for comparison | 27 °C (81 °F) | 41 °C (105 °F) |

At 25 °C in open air the cell is at about 31 °C and TH1 at 36 °C, so normal indoor charging runs at the full rate. TH1 reads about 4 °C above the cell at the full rate and 2 °C at half rate. The charger cuts back with the cell at about 41 °C and stops with it at about 46 °C, close to the 45 °C limit. No change to the board is needed.

## Sidelight brightness

### Method

`brightness.py` traces light from the board as laid out (12 red at 55.5 mA per string, 3 green at 66 mA) through 24 possible tube walls: 20–85 % transmission, from fully diffusing to mostly forward scattering ("lobe" 42, 30 and 18: the smaller, the clearer). It then applies the chip temperature above. Red loses light as exp(−(Tj − 25)/115), fitted to the TUOZHAN datasheet curve; green hardly changes. Random error is at most 2.2 %.

The old estimate (4.43 cd dead ahead) allowed 15 % for warmth. The real loss is about 33 % at 25 °C.

### Red dead ahead, dimmest grade, still air (2 nm needs 4.3 cd, 1 nm 0.9 cd)

| Tube wall | 25 °C (77 °F) | 43 °C (110 °F) | Boards that reach 2 nm, 25 / 43 °C |
| --- | --- | --- | --- |
| 75 %, lobe 42 (the design's reference) | 3.56 cd | 3.11 cd | 76 % / 46 % |
| 75 %, lobe 30 | 2.74 cd | 2.39 cd | 17 % / 2 % |
| 75 %, lobe 18 | 1.82 cd | 1.59 cd | 0 % / 0 % |
| 75 %, fully diffusing | 6.99 cd | 6.11 cd | 100 % / 100 % |
| 65 %, fully diffusing | 6.44 cd | 5.63 cd | 100 % / 100 % |
| 50 %, fully diffusing | 5.51 cd | 4.82 cd | 100 % / 100 % |
| 35 %, fully diffusing | 4.34 cd | 3.79 cd | 98 % / 87 % |

The last column is a Monte Carlo over LED grade, current, driver tolerance, optics and temperature rise. Green dead ahead at the reference wall is about 4.6 cd at any temperature, and 2.5 cd at the clearest.

- **Aft of the beam** both colours are well above dead ahead at the reference wall, so dead ahead is the limit.
- **Heeling:** 5–25° up or down costs at most 16 % (fully diffusing 75 % wall) and nothing at the forward-scattering ones.
- Measuring the real tube (DO-3) settles this; the LEDs and drivers do not need to change first.

![Sidelight brightness around the boat at 25 °C](sidelight_brightness_2026-12-10.png)

## 8 hour jumper (on the board since 2026-12-10)

A 3-pin right-angle header, J3, on the switch side near the top edge takes a small push-on jumper cap. The label reads 4HR (full brightness) at one end and 8HR at the other, with "8 HOUR: Only boats under 12m". The 4HR label was FULL until the evening of 2026-12-10; FULL below means that position.

| Cap position | Red / green / stern white | Runtime, nav / stern |
| --- | --- | --- |
| FULL (pins 1–2): also where the cap is stored | 111 / 66 / 105 mA | 4.7 h / 7.5 h |
| 8 HR (pins 2–3) | 66 / 39 / 78 mA | **8.4 h (7.8–8.6)** / 10 h |
| No cap | same as FULL, through R44 | |

- **Which cap:** an open 2.0 mm cap (such as C5664), not the common 2.54 mm one. The header lies flat, about 2 mm high, so the tube wall is far away.
- **Only for boats under 12 m.** They need 1 nm sidelights (0.9 cd). Boats of 12 m or more, including eights, need 2 nm (4.3 cd) and must use FULL.
- **How it works.** Q9 and Q10 (AO3400A) switch extra sense resistors: R42 and R43 for red, R17 for green. One gate net, BRIGHT_EN, drives both, so the sides always change together.
- **Water on the pins cannot dim the light when the cap is stored,** because the cap ties BRIGHT_EN straight to VLED. With no cap only 100 kΩ holds it, so keep the cap on.
- **Changing mode while on is still safe.** With the jumper the sense resistor is larger, so the driver's FB pin peaks higher: 2.51 V worst case, against its 3.0 V limit (`sim/swap.py`, `cases_swap_8h.json`).

### How much dimmer it looks

| Dead ahead, 75 % wall | Full, 25 °C | 8 hour, 25 °C | Full, 43 °C (110 °F) | 8 hour, 43 °C |
| --- | --- | --- | --- | --- |
| Red, reference wall | 3.57 cd | 2.49 cd | 3.12 cd | 2.16 cd |
| Green, reference wall | 4.57 cd | 2.71 cd | 4.55 cd | 2.70 cd |
| Red, clearest wall | 1.83 cd | 1.27 cd | 1.60 cd | 1.10 cd |
| Green, clearest wall | 2.48 cd | 1.47 cd | 2.47 cd | 1.47 cd |
| Red chips / cell | 71 / 40 °C | 53 / 34 °C | 86 / 56 °C | 69 / 51 °C |

- **About 12–23 % dimmer to the eye.** Red keeps 69 % of its light and looks about 83–88 % as bright; green keeps 59 % and looks about 77–84 % as bright. The eye compresses brightness (Stevens' power law, exponent 0.33–0.5; an estimate).
- **Range falls by about 15–20 %:** red from about 1.9 to 1.6 nm and green from about 2.0 to 1.7 nm at the reference wall, by the COLREG formula.
- **All of these stay above the 0.9 cd minimum,** hot or cold, also at the clearest 75 % wall. The 1.1 cd a lab may ask for (below) is just met by red at the clearest wall on a 43 °C night.
- **Red and green stay balanced.** Green over red in candela is 1.09 at 25 °C (1.27 at full) and 1.25 at 43 °C (1.45). Both sides look about equally bright at 1.1–1.35.

### Matching the two sides at full brightness

R17 went from 5.1 to 7.5 Ω, so green runs at 66 mA instead of 78 and the stern light at 105 mA instead of 117. Green over red is now 1.14 / 1.27 / 1.45 at 10 / 25 / 43 °C; in the first run it was 1.14 / 1.26 / 1.44, against 1.36 / 1.51 / 1.72 before the change. Equal candela do not look equal: a saturated red looks brighter than a green, and the CIE's correction puts matching green at about 1.1 to 1.35 times red for these LEDs (an estimate). A thermistor to correct the rest was considered and dropped: the drift that can be seen is only about ±8 % (user decision).

### Other ways studied, not used

- **Solder bridges for 2, 1.5 and 1 nm** (118 / 70, 79 / 50 and 40 / 30 mA; 4.4, 6.7 and 13 h): replaced by the one jumper, which needs no iron and shows its setting. At 1 nm the clearest wall gave only 0.73–0.84 cd of red.
- **A waterproof switch** instead of the jumper: no IP68 switch that stays in position and mounts on the board was found. The [slide](https://ph.rs-online.com/web/p/slide-switches/7347359) and [toggle](https://www.ckswitches.com/products/slide/ES/) types found are IP67 and IP57. [IP68 board switches](https://www.digikey.co.uk/en/product-highlight/c/ck-components/kmt0-series) only work while pressed, and [IP68 switches that latch](https://www.mouser.in/new/e-switch/e-switch-rp8700-pushbutton-switches) need a panel hole. SW1 is IP67 (so was SW2, until a jumper replaced it later the same day).

**Limits.** Light at 33 mA per red string is a straight line down from the 150 mA datasheet point; check it on the bench. Boats under 12 m are the only legal use of the 8 HR position.

**Sources.** The Lighting Research Center reports that green signals need more luminance than red for the same rated brightness ([search summary of its LED signal report](https://www.lrc.rpi.edu/programs/transportation/pdf/LRCLED01.pdf); the file itself would not open, so its figures are not used). [Helmholtz–Kohlrausch effect](https://en.wikipedia.org/wiki/Helmholtz%E2%80%93Kohlrausch_effect): saturated colours look brighter than their luminance. The correction formula is the CIE's (Kaiser), used from memory and not checked against the publication.

## Do certification labs test at different temperatures?

No published US lab procedure found says that brightness is measured hot or cold. An older rule set leaves it out; the newer standard appears to ask for it.

- **US rules:** [33 CFR 183.810](https://www.law.cornell.edu/cfr/text/33/183.810), [33 CFR 84.14](https://www.law.cornell.edu/cfr/text/33/84.14) and [46 CFR 111.75-17](https://www.law.cornell.edu/cfr/text/46/111.75-17) give no air temperature for the intensity test. [UL 1104 (1981)](https://law.resource.org/pub/us/cfr/ibr/006/ul.1104.1981.pdf) has separate 40 °C and −30 °C tests, without routine brightness measurements in them.
- **ISO 19009:2015** (LED lights, boats to 24 m) asks for its intensity and colour from −25 to +30 °C, 1 minute after switch-on and after 120 minutes (clause 5.10.1, read in the publisher's sample; see [the ISO 19009 check](iso_19009_2026-12-10.md)).
- **ABYC C-5,** accepted by the USCG in June 2025, reportedly follows ISO 19009 ([ABYC](https://abycinc.org/news/navlightstandard/)). It was not read.
- **In-service allowance:** ISO 19009 counts light in use as 80 % of the lab figure, so its lab minimum is 1.1 cd for 1 nm and 5.4 cd for 2 nm (clause 5.1). EN 14744 reportedly does the same.
- **Labs** ([IMANNA](https://www.imanna.com/navigation-light), [Intertek](https://www.intertek.com/lighting/transportation/navigation-and-marine/)) publish no test temperature.
- **For this board:** plan for red to pass warm, at 30 °C after two hours and at the lowest battery voltage. Ask the lab: at what air temperatures, run times and battery voltages do you measure intensity and colour?

## Keeping red and green matched over temperature (study, rejected)

Calculated at the earlier 111 / 78 mA. Not used: the drift it removes is only about ±8 % to the eye (user decision, 2026-12-10).

**One thermistor beside the green driver keeps the ratio at 1.24–1.27 from 30 to 110 °F (-1 to 43 °C).** With fixed currents it drifts from about 1.06 to 1.5. Script: `sim/match_ntc.py`, results in `results_match_ntc.json`. Reference wall, dead ahead, target 1.25:

| Outside | Green current | Red / green | Green over red | Same, fixed green current |
| --- | --- | --- | --- | --- |
| 30 °F (-1 °C) | 80 mA | 4.38 / 5.59 cd | 1.27 | 1.07 |
| 50 °F (10 °C) | 74 mA | 4.04 / 5.11 cd | 1.27 | 1.16 |
| 70 °F (21 °C) | 67 mA | 3.72 / 4.66 cd | 1.25 | 1.25 |
| 90 °F (32 °C) | 62 mA | 3.42 / 4.28 cd | 1.25 | 1.36 |
| 110 °F (43 °C) | 57 mA | 3.15 / 3.95 cd | 1.26 | 1.47 |

**Run again on 2026-12-11** with the new layout and today's currents: 1.29–1.32 with the thermistor and these resistors, 1.11–1.53 without. At the three range settings it still holds 1.24–1.27, and stern goes from 157 mA at 30 °F to 110 mA at 110 °F. The conclusion is the same. The table and the figures below are from the first run.

This is the board's present red current (111 mA). The three range settings hold 1.24–1.26 with the same divider; their green sense resistance would be about 11.7, 16.3 and 30.3 Ω.

**Circuit.** 10 kΩ from U4's FB pin to GND. From the sense resistor to FB, two 100 kΩ in parallel, with a branch of two 10 kΩ in series and the thermistor across them. Green sense 12.2 Ω (10 + 2.2) and stern R9 15.1 Ω (10 + 5.1).

- **Same thermistor type as the charger's TH1** (100 kΩ B3950, C49247664), but a second one: TH1 belongs to the charger's NTC pin, which feeds it a fixed current. A 10 kΩ type cannot replace TH1, because it changes too little in ohms to reach both the cold and hot limits.
- **Parts:** one thermistor, five resistors and the changed sense resistors. 10 kΩ is a new part number.
- **Place:** beside U4, on the back, which keeps the feedback trace short. A spot by the red LEDs tracks no better.
- **Stern** goes from 149 mA at 30 °F to 105 mA at 110 °F, far above its minimum.
- **If the thermistor fails,** green stays lit: 42 mA shorted, 107 mA open. Open in stern gives 193 mA, or 97 mA a string (rated 150 mA).
- **Power:** about 0.04 W more in nav.

**Limits**

- **It dims green on hot nights.** At the reference wall green falls below the 4.3 cd for 2 nm above about 90 °F (32 °C). Red is already below it at 50 °F and above.
- **FB pin current** is taken as 2 µA (it is not clear whether the datasheet means typical or largest). With none, the ratio is 1.17–1.18 at every temperature: an offset that a sense resistor can trim, not a drift.
- **Red's loss with heat** is the main doubt: 95 K or 150 K instead of 115 K for its constant gives 1.21–1.32. Measure it on the first board.
- Not simulated: driver stability with the higher-impedance feedback.

## One knob to dim both sides (study, rejected)

A trimmer, switched in by its own bridge, could dim red and green together. **The fixed jumper is the better choice:** its settings are known, and the trimmer adds a way for both sidelights to go dark. Not used (user decision, 2026-12-10).

**Circuit studied.** A 74LVC1G14 oscillator with a 20 kΩ trimmer drives the CTRL pins of U3 and U4 with the same pulses (about 11–54 kHz). Each driver scales its own reference by the duty cycle, so the trimmer changes brightness, not balance. The bridge ships open, which gives full brightness. One more AO3400A stops the oscillator in stern, so the sternlight stays at full current.

| Trimmer | Red / green | Green over red, 70 °F, thermistor fitted |
| --- | --- | --- |
| Bridge open | 111 / 67 mA | 1.26 |
| Half (interpolated) | about 70 / 47 mA | about 1.21 |
| Lowest stop, 35 % | 39 / 30 mA | 1.23 |

- **It needs the thermistor.** With it the ratio is 1.19–1.29 from 30 to 120 °F; without it, 0.80–1.56. If the FB pin current is near zero, the lowest stop gives about 1.0.
- **Lowest stop:** about 1.3 cd of red at 120 °F, about 1.0 cd in the worst case (0.9 cd needed for 1 nm). The clearest wall falls short.
- **Failures:** an open wiper gives full brightness. An open discharge path or an output stuck low can make both sidelights dark or flicker, only with the bridge closed.
- **Cost:** about $13–17 for 10 boards and four new part numbers; the through-hole charge for the trimmer is not checked.
- **Rejected:** a shared voltage into both FB pins (upsets the thermistor correction) and a dual-gang pot (balance depends on how well the gangs match).
- **Not checked:** driver start-up and mode switching while pulsing, copper clearance for the trimmer. Boats of 12 m or more must leave the bridge open.

## The 6-hour target

Six hours of nav at full brightness needs about 14.8 Wh at today's 2.5 W. The NCR18650GA gives about 11.6 Wh and no 18650 cell reaches 14.8 Wh, so a bigger 18650 is not the answer. Boats under 12 m get 8.4 hours with the jumper; boats of 12 m or more need a bigger cell format.

## Sources for the cell

- Panasonic NCR18650GA specification, [2015 issue (Battery Junction)](https://files.batteryjunction.com/frontend/files/sanyo/datasheet/SANYO-NCR18650GA-3500-Datasheet.pdf) and [2024 issue (Conrad)](https://asset.conrad.com/media10/add/160267/c1/-/gl/003367837DS00/tehnicni-podatki-3367837-panasonic-ncr18650ga-specialni-akumulatorji-18650-flat-top-litij-36-v-3300-mah.pdf)
- [Batemo cell explorer, NCR18650GA](https://www.batemo.com/products/batemo-cell-explorer/sanyo-ncr18650-ga/): measured surface temperature
- [Sandia, SAND2019-7237J](https://www.osti.gov/pages/servlets/purl/1559489): self-heating and runaway temperatures by chemistry and charge
- [NASA TFAWS18-IN-08](https://tfaws.nasa.gov/wp-content/uploads/TFAWS18-IN-08_Paper.pdf): heat conduction inside 18650 cells

## To measure on the first boards

Cell, TH1 and red LED temperatures after an hour in the closed tube in nav, and while charging with the enclosure open; red light cold and after an hour; light and cell current with the 8 hour jumper in each position (`common/enclosure/enclosure_test_plan.md`, section G).
