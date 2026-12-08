# Designs

Each folder here is one alternative design of the light set. Every alternative has three boards: a combined board that works as either light, and separate nav and stern boards.

```
designs/<alternative>/
  design.json       name, description, battery, the vendor quote its prices are based on, key figures
  combined/         one board for both lights, two per boat
  nav/              dedicated nav board (red and green), one per boat
  stern/            dedicated stern board (white), one per boat
  sim/              simulations of the alternative's circuit, shared by its three boards
  review/           design reviews
```

Each board folder holds:

| Path | Holds |
| --- | --- |
| `board.json` | Title, status, boards per boat, cost data for the report, and for a laid-out board the paths to its files and the LED positions for the optics model |
| `kicad/` | The KiCad project with its own libraries and renders. Only once the board has a schematic or layout |
| `fab/` | Fab outputs per vendor, the parts list and vendor quotes. Only once the board is laid out |

A board can start as a `board.json` alone, with a cost estimate and no layout.

| Alternative | Description | Boards |
| --- | --- | --- |
| `preliminary/` | TPS61165 boost drivers on an 1800 mAh LiPo cell. 8 red and 3 green LEDs for nav, 6 white for stern | `combined` is laid out with fab files. `nav` and `stern` are cost estimates |
| `d18650/` | One 18650 Li-ion cell in a holder instead of the LiPo pouch. Same board size, edges and enclosure as `preliminary`. LED drive not chosen yet | `combined` has only SW1, SW2, the USB-C sockets J1, J2 and the 18650 holder BT1 placed. `nav` and `stern` not started |

## Adding an alternative

1. Copy an existing alternative's folder, or create `design.json` and a `board.json` for each board.
2. To start a KiCad project from an existing one, copy its `kicad/` folder. The library tables use `${KIPRJMOD}`, so they follow the copy.
3. Put the simulation cases and results in `sim/`. `common/sim/drivers.py` reads the LED strings from the `drivers` block of `design.json`.
4. Add the folder's name to `alternatives` in `report/report.json` to include it in the cost report.
