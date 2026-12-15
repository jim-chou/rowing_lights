# Enclosure and optics studies

Studies that are not tied to one design: what the enclosure and LEDs need for COLREGs sidelights, and the RowKraft KraftLight Beacon we compare against. The per-design optics model used by the report and renders is `common/optics/sidelight_cylinder_model.py`.

| File | Holds |
| --- | --- |
| [enclosure_optics_2026-12-09.md](enclosure_optics_2026-12-09.md) | What the enclosure and LEDs need for 1 nm sidelights in nav mode (6 straw-hat LEDs per side): COLREGs requirements, LED choice, light budget, a white translucent cylinder with resistor drive, and a model of the RowKraft beacon's enclosure (§R1–R6) |
| [rowkraft_nav_board_2026-12-09.md](rowkraft_nav_board_2026-12-09.md) | The RowKraft beacon's board reverse-engineered from photos on rowkraft.com: LEDs, resistor drive, 1000 mAh LiPo, USB-B charging, lid switch, best-guess schematic, ideas to borrow and weaknesses |
| [enclosure_test_plan.md](enclosure_test_plan.md) | Measurements to make on a real RowKraft beacon (tube, wall, board, intensity, runtime, charging), what each feeds in the models, and a record sheet |
| [tube_measurements_2026-12-12.md](tube_measurements_2026-12-12.md) | The RowKraft tube measured (59.4 / 56.3 mm, 113.5 mm long, cap overlap 15.9 mm) and photos of its board in the tube with locked exposure (`photos_2026-12-12/`): hot spots about 2 : 1, red and green split cleanly by the board |
| [luxeon_iii_star_2026-12-13.md](luxeon_iii_star_2026-12-13.md) | A Lumileds Luxeon III Star (LXHL-LW3C, white, Lambertian, c.2005) on hand: identification from its markings, DS46 datasheet figures (65 lm typ at 700 mA, 1 A max, 17 °C/W) and photos (`photos_2026-12-13/`) |
| [switch_lever_height_2026-12-12.md](switch_lever_height_2026-12-12.md) | How far the lid-switch lever reaches above the top edge of the two old boards (Water Buffalo and RowKraft): free, operating and fully pressed heights, from photos and Omron's lever data |
| [cap_spring_pins_2026-12-15.md](cap_spring_pins_2026-12-15.md) | Powering a certified 12 V bow light on the RowKraft cap from a battery in the tube: spring pins, cycle life, reliability and manufacture, one-piece cap against a two-piece keyed lid (Gemini Carbon, with Claude's corrections; paper study, untested) |
| `calc/` | The scripts behind the enclosure report (pure Python, no packages, except `photo_uniformity.py` and `photo_brightness.py`, which need numpy and Pillow) |

## Scripts

Run from the repo root with `.venv/Scripts/python.exe -I common/enclosure/calc/<script>.py`. Each prints its tables.

| Script | Feeds |
| --- | --- |
| `budget.py` | §3–4: power budget, string currents and intensity at the COLREGs check points, with and without a vertical lens |
| `plaus.py` | §2: LED flux and the wall-plug efficiency each datasheet figure implies |
| `chroma.py` | §2: dominant wavelength against the Annex I red and green chromaticity boxes |
| `resistor.py` | §A2: resistor drive over an 8 h discharge, resistor choice for equal end-of-run flux |
| `diffuser.py` | §A4–A7: wall materials, transmission against thickness, light budget at hour 8 |
| `rowkraft.py` | §R3: the RowKraft half-tube model (wall irradiance, Lambertian re-emission, recycling via the board) |
| `rowkraft_cases.py` | §R3 tables: intensity factors and cases, for the first estimate, the photo-only correction, the shared 57 mm tube used until 2026-12-12, and the measured 56.3 mm tube used since |
| `rowkraft_drive.py` | Design report (preliminary), "Brightness compared with the RowKraft beacon": RowKraft resistor drive over a discharge on its 1000 mAh cell, against this project's boards. `--check` reproduces the earlier 1200 mAh version |
| `photo_uniformity.py` | `tube_measurements_2026-12-12.md`: hot-spot and boundary ratios from the 2026-12-12 photos (needs numpy and Pillow) |
| `tube_expansion.py` | `tube_measurements_2026-12-12.md`: thermal expansion of the tube (HDPE, a guess) and the board's fit over the operating and storage temperatures |
| `photo_brightness.py` | `tube_measurements_2026-12-12.md`: RowKraft's LED positions from the photos, the model's pattern on the tube against them, and the light's brightness and range with the phone as a luminance meter (needs numpy and Pillow) |
