# Simulation models: where each came from

None is a maker's model: all are generated from datasheet or listing figures and are approximations.

| File | Parts | Source |
| --- | --- | --- |
| `spice/TPS55340_generated.lib` | U4 | Generated 2026-12-15 from the Texas Instruments TPS55340 datasheet SLVSBD4E (revised September 2021). Switching model with the error amplifier, slope compensation, soft-start, current limit and undervoltage lockout; no frequency foldback, so not valid for a shorted output. `Sim.Params` RF must equal R11. Run by `designs/powerOnly/sim/boost.py`. |
| `spice/powerOnly_parts_generated.lib`: `IP2312U_GEN` | U1 | Generated 2026-12-15 from the IP2312U datasheet V1.0 figures recorded in `designs/d18650/design.json`. Averaged: no switching, no timers. |
| the same file: `XB5352A_GEN` | U2, U3 | Generated 2026-12-15 from the XB5352A datasheet REV0.1 figures recorded in `designs/d18650/design.json`. Not valid for a reversed cell. |
| the same file: `PTC_2A_GEN` | F1, F2 | Generated 2026-12-15 from JLCPCB's listing of the 1812L200/16GR (C18198340). |
| the same file: `NTC100K_3950_GEN` | TH1 | Generated 2026-12-15 from the part's R25 and B value. |
| the same file: `LED_YELLOW_0805_GEN` | D13 | Generated 2026-12-15 from JLCPCB's listing of the KT-0805Y (C2296), 1.8 to 2.4 V. |
| the same file: `KSC641J_GEN` | SW1 | Generated 2026-12-15 from DigiKey's listing of the C&K KSC641J LFS (50 mA, 32 V DC); contact and insulation resistance assumed, because C&K's datasheet would not load. |
| the same file: `MAX16054_GEN` | U5 | Generated 2026-12-15 from the [MAX16054 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX16054.pdf), 19-4128 Rev 0 (5/08). The debounce is an RC delay, so it says nothing about bouncing contacts. |
| the same file: `DMP2035U_GEN` | Q1 | Generated 2026-12-15 from the [DMP2035U datasheet](https://www.diodes.com/assets/Datasheets/DMP2035U.pdf), DS31830 Rev. 11 (June 2025), typical figures. |
| the same file: `CELLS_2X18650_GEN` | BT1 | Two voltage sources with 45 mohm each (assumed). |
| `common/models/spice/SS54_generated.lib`, `SMAJ5.0A_generated.lib` | D1, D26, D53; D55 | See `common/models/SOURCES.md`. |

`designs/powerOnly/sim/models.py` checks every model in `powerOnly_parts_generated.lib` against its figures.
Resistors, capacitors and inductors use KiCad's built-in models. J2 and J4 (connectors) have none.
The 3D models are listed in `../3dmodels/SOURCES.md`.
