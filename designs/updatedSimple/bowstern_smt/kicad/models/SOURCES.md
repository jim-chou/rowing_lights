# Simulation models: where each came from

| File | Parts | Source |
| --- | --- | --- |
| `spice/LED_white_2835_3000K_generated.lib` | D28-D51 | Generated 2026-12-13 from the forward-voltage figures of the OSRAM DURIS E 2835 datasheet v1.8 (2021-08-27) as quoted in `designs/d18650/design.json` (`studies.stern_white_leds`), with an assumed slope. Not a maker model. Not yet assigned to the symbols, and not run in ngspice: its curve was checked in Python only. |
| `spice/LED_red_2835_TUOZHAN_60mA_generated.lib` | D7-D12, D20-D25 | Generated 2026-12-14 from the TUOZHAN S2-2835SRTA-60MA product specification (S28210148, effective 2021-03-20, LCSC's copy, C2827311): VF 1.8 / 2.0 / 2.4 V at 60 mA, with the 150 mA part's curve shape. Not a maker model. Checked in ngspice (KiCad 10's ngspice.dll); not yet assigned to the symbols. |
| `spice/LED_red_2835_TUOZHAN_generated.lib` | none now (D7-D12 before UX-16) | Generated 2026-12-14 from the TUOZHAN S2-2835SRTA-150mA product specification (P2210002, effective 2021-01-19, LCSC's copy, C2827313): VF 1.8-2.4 V at 150 mA and the typical IF-VF graph read by eye. Not a maker model. Checked in ngspice (KiCad 10's ngspice.dll); not yet assigned to the symbols. |

The 3D models are listed in `../3dmodels/SOURCES.md`.
