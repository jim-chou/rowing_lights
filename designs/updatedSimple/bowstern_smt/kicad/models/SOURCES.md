# Simulation models: where each came from

| File | Parts | Source |
| --- | --- | --- |
| `spice/LED_white_2835_JTLMS1_generated.lib` | the 12 fitted whites (D28-D38 even, D41-D51 odd) | Generated 2026-12-15 from the ams OSRAM GW JTLMS1.EM datasheet (version 1.11, 2023-03-21), forward-voltage graph read by eye. Not a maker model. Checked in ngspice (KiCad 10's ngspice.dll): 2.633 V at 10 mA, 2.792 V at 30 mA, 3.135 V at 100 mA; not yet assigned to the symbols. It replaces the model of the JTLPS1 fitted until then. |
| `spice/LED_red_2835_OSRAM_generated.lib` | D7-D12 (D20-D25 not fitted) | Generated 2026-12-14 from the ams OSRAM GR JTLPS1.23 datasheet's forward-voltage graph, read by eye. Not a maker model. Checked in ngspice (KiCad 10's ngspice.dll); not yet assigned to the symbols. |
| `spice/LED_green_2835_OSRAM_generated.lib` | D1-D6 (D14-D19 not fitted) | Generated 2026-12-14 from the ams OSRAM GT JTLPS1.13 datasheet (version 1.3, 2020-09-02), forward-voltage graph read by eye. Not a maker model. Checked in ngspice as above; not yet assigned to the symbols. |
| `common/models/spice/SS54_generated.lib` | D26, D27, D52-D54 | See `common/models/SOURCES.md`. |

The 3D models are listed in `../3dmodels/SOURCES.md`.
