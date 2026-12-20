# Shared models: where each came from

| File | Parts | Source |
| --- | --- | --- |
| `spice/SS54_generated.lib` | SS54 Schottky: RowKraft `combined_usbc` D14-D16; updatedSimple D52-D54 (D26, the same part, keeps KiCad's default diode) | Generated 2026-12-14 from the SS54 datasheet figures listed in the file's header (MDD SS54, LCSC C22452). Not the maker's model. |
| `spice/SB140_generated.lib` | SB140 Schottky, DO-41: RowKraft `combined_usbc` D114-D116 (the through-hole alternates of D14-D16) | Generated 2026-12-19 from the figures listed in the file's header (Vishay sheet 88715, revision 05-May-17, https://www.vishay.com/docs/88715/sb110.pdf). Not the maker's model. |
| `spice/SMAJ5.0A_generated.lib` | SMAJ5.0A TVS: updatedSimple D55 | Generated 2026-12-14 from the SMAJ5.0A row of the SMAJ series table (LCSC C19077523). Not the maker's model. |

Checked with `common/sim/diode_models.py`. The schematics reference them as `${KIPRJMOD}/../../../../common/models/spice/<file>`. The parts' 3D models are KiCad's own (`D_SMA`, `R_0805_2012Metric`, `D_DO-41_SOD81_P7.62mm_Horizontal`). The resistors and capacitors added to RowKraft `combined_usbc` on 2026-12-19 (C101, C102, R101-R110) use KiCad's built-in ideal R and C models and KiCad's own 3D models (`C_0805_2012Metric`, `R_1206_3216Metric`, `R_0805_2012Metric`, `R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`).
