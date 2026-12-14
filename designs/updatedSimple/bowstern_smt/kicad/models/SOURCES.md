# Simulation models: where each came from

| File | Parts | Source |
| --- | --- | --- |
| `spice/LED_white_2835_3000K_generated.lib` | D28-D51 | Generated 2026-12-13 from the forward-voltage figures of the OSRAM DURIS E 2835 datasheet v1.8 (2021-08-27) as quoted in `designs/d18650/design.json` (`studies.stern_white_leds`), with an assumed slope. Not a maker model. Not yet assigned to the symbols, and not run in ngspice: its curve was checked in Python only. |

The 3D models are listed in `../3dmodels/SOURCES.md`.
