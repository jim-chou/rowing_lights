# Boatlight

Navigation and stern lights for rowing shells: design files, simulations, fab outputs and the production cost report.

| Path | Holds |
| --- | --- |
| `designs/` | One folder per alternative design. See `designs/README.md` |
| `common/` | Code shared by every design: `sim/` (ngspice loader, TPS61165 driver model), `optics/` (light output inside the enclosure cylinder), `fab/` (PCBWay export, parts list) |
| `report/` | The cost report's source, its cost model and build script, and `report.json`, which lists the designs the report covers |
| `Boat Light Production Cost Report.pdf` | The built report |
| `requirements.txt` | Python packages for the simulations (numpy, matplotlib) |

## Python

The scripts use a local environment in `.venv/`, which git ignores. To create it:

    python -m venv .venv
    .venv/Scripts/python -m pip install -r requirements.txt

Run scripts with `.venv/Scripts/python.exe -I`. The report scripts need no packages.

## Building the report

    .venv/Scripts/python.exe -I report/cost_model.py --write
    .venv/Scripts/python.exe -I report/build.py

`report/report.json` selects what the report covers:

- `alternatives`: folders under `designs/`, in order.
- `options`: `combined` (two combined boards per boat), `split` (one nav and one stern board per boat), or both.
- `references`: bought lights to compare with, priced per pair.

`cost_model.py` regenerates the cost tables and the chart from the selected designs' `design.json` and `board.json` files. `build.py` leaves out the sections marked for a design, option or reference that is not selected. The sentences that compare options are written by hand for one alternative with both options and RowKraft; edit them when the selection changes.

## KiCad

Open a board from its own folder, for example `designs/preliminary/combined/kicad/boatlight.kicad_pro`. Each project carries its own symbol and footprint libraries, found through `${KIPRJMOD}`.
