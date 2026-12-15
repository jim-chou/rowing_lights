# Simulation models: where each came from

| File | Parts | Source |
| --- | --- | --- |
| `spice/LED_white_2835_3000K_generated.lib` | D28-D51 | Generated 2026-12-13 from the forward-voltage figures of the OSRAM DURIS E 2835 datasheet v1.8 (2021-08-27) as quoted in `designs/d18650/design.json` (`studies.stern_white_leds`), with an assumed slope. Not a maker model. Not yet assigned to the symbols, and not run in ngspice: its curve was checked in Python only. |
| `spice/LED_red_2835_OSRAM_generated.lib` | D7-D12 (D20-D25 not fitted) | Generated 2026-12-14 from the ams OSRAM GR JTLPS1.23 datasheet's forward-voltage graph, read by eye. Not a maker model. Checked in ngspice (KiCad 10's ngspice.dll); not yet assigned to the symbols. |
| `spice/LED_green_2835_OSRAM_generated.lib` | D1-D6 (D14-D19 not fitted) | Generated 2026-12-14 from the ams OSRAM GT JTLPS1.13 datasheet (version 1.3, 2020-09-02), forward-voltage graph read by eye. Not a maker model. Checked in ngspice as above; not yet assigned to the symbols. |
| `common/models/spice/SS54_generated.lib` | D26, D27, D52-D54 | See `common/models/SOURCES.md`. |

The 3D models are listed in `../3dmodels/SOURCES.md`.
