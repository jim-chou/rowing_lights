# Simulation models: where each came from

None is a maker's model: all are generated from datasheet or listing figures and are approximations.

| File | Parts | Source |
| --- | --- | --- |
| `spice/powerOnly_parts_generated.lib`: `IP5356M_GEN` | U1 | Generated 2026-12-16 from the Injoinic IP5356M datasheet (LCSC C46550232). Averaged: no switching. **The USB PD messages are left out:** it gives 12 V to any load on CC1. Delays and the input regulation curve are assumed. |
| the same file: `CH224A_GEN` | U4 | Generated 2026-12-16 from the WCH CH224 datasheet. Only the 5.1 kohm on CC1; no PD messages. |
| the same file: `SY6280_GEN` | U6 | Generated 2026-12-16 from the Silergy SY6280 datasheet: 6800 / R limit, 80 mohm. No thermal shutdown. |
| the same file: `TLV431_GEN` | U7 | Generated 2026-12-16 from the onsemi TLV431 datasheet: 1.24 V threshold. |
| the same file: `AO3401A_GEN` | Q1 | Generated 2026-12-16 from the AO3401A datasheet's highest on-resistances. |
| the same file: `DMG1012T_GEN` | Q2 | Generated 2026-12-16 from the DMG1012T datasheet, with its highest threshold, 1.0 V. |
| the same file: `XB5352A_GEN` | U2, U3 | Generated 2026-12-15 from the XB5352A datasheet REV0.1 figures recorded in `designs/d18650/design.json`. Not valid for a reversed cell. |
| the same file: `PTC_2A_GEN` | F1, F2 | Generated 2026-12-15 from JLCPCB's listing of the 1812L200/16GR (C18198340). |
| the same file: `NTC10K_3380_GEN` | TH1 | Generated 2026-12-16 from the part's R25 and B value (Murata NCP18XH103F03RB). |
| the same file: `LED_YELLOW_0805_GEN` | D2-D5 | Generated 2026-12-15 from JLCPCB's listing of the KT-0805Y (C2296), 1.8 to 2.4 V. |
| the same file: `KSC641J_GEN` | SW1 | Generated 2026-12-15 from DigiKey's listing of the C&K KSC641J LFS (50 mA, 32 V DC); contact and insulation resistance assumed, because C&K's datasheet would not load. |
| the same file: `MAX16054_GEN` | U5 | Generated 2026-12-15 from the [MAX16054 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX16054.pdf), 19-4128 Rev 0 (5/08). The debounce is an RC delay, so it says nothing about bouncing contacts. |
| the same file: `CELLS_2X18650_GEN` | BT1 | Two voltage sources with 45 mohm each (assumed). |
| `common/models/spice/SS54_generated.lib`, `SMAJ5.0A_generated.lib` | D1, D26; D55 | See `common/models/SOURCES.md`. |

`designs/powerOnly/sim/models.py` checks every model in `powerOnly_parts_generated.lib` against its figures.
Resistors, capacitors and inductors use KiCad's built-in models. J2 and J4 (connectors) have none.
The 3D models are listed in `../3dmodels/SOURCES.md`.
