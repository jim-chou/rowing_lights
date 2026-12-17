# Shared models: where each came from

| File | Parts | Source |
| --- | --- | --- |
| `spice/SS54_generated.lib` | SS54 Schottky: RowKraft `combined_usbc` D14-D16; updatedSimple D52-D54 (D26, the same part, keeps KiCad's default diode) | Generated 2026-12-14 from the SS54 datasheet figures listed in the file's header (MDD SS54, LCSC C22452). Not the maker's model. |
| `spice/SMAJ5.0A_generated.lib` | SMAJ5.0A TVS: updatedSimple D55 | Generated 2026-12-14 from the SMAJ5.0A row of the SMAJ series table (LCSC C19077523). Not the maker's model. |
| `spice/Chanzon_3W_white_generated.lib` | Chanzon 10DGL-DZ-3W-WH 3 W white LED: RowKraft `combined_usbc` D17 (not fitted) | Generated 2026-12-16 from the shop listings' voltage and current figures given in the file's header. No datasheet was found, so it is rougher than the two above. Not the maker's model. |

Checked with `common/sim/diode_models.py`. The schematics reference them as `${KIPRJMOD}/../../../../common/models/spice/<file>`. The parts' 3D models are KiCad's own (`D_SMA`, `R_0805_2012Metric`), except D17's: `designs/RowKraft/combined_usbc/kicad/3dmodels/LED_3W_Emitter_generated.wrl`, drawn by `make_led3w_model.py` beside it with typical dimensions of this kind of LED, not the maker's.
