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
  report/           the alternative's section of the design report
    section.md          its text (Markdown, see report/mdconv.py)
    build_section.py    builds the section and supplies its row of the report's overview
    build/              built section, summary.json and renders (not in git)
```

Each board folder holds:

| Path | Holds |
| --- | --- |
| `board.json` | Title, status, boards per boat, cost data for the report, and for a laid-out board the paths to its files and the `optics` block (LED positions, flux, battery) for the optics model and the renders |
| `kicad/` | The KiCad project with its own libraries and renders. Only once the board has a schematic or layout |
| `fab/` | Fab outputs per vendor, the parts list and vendor quotes. Only once the board is laid out |

A board can start as a `board.json` alone, with a cost estimate and no layout.

| Alternative | Description | Boards |
| --- | --- | --- |
| `preliminary/` | TPS61165 boost drivers on an 1800 mAh LiPo cell. 8 red and 3 green LEDs for nav, 6 white for stern | `combined` is laid out with fab files. `nav` and `stern` are cost estimates |
| `d18650/` | One Panasonic NCR18650GA cell (unprotected, fitted after delivery) in a holder instead of the LiPo pouch, IP2312U charger, two TPS61165 drivers. Same board size, edges and enclosure as `preliminary` | `combined` is laid out, routed and quoted, with fab files. `nav` and `stern` are cost estimates |

## Adding an alternative

1. Copy an existing alternative's folder, or create `design.json` and a `board.json` for each board.
2. To start a KiCad project from an existing one, copy its `kicad/` folder. The library tables use `${KIPRJMOD}`, so they follow the copy.
3. Put the simulation cases and results in `sim/`. `common/sim/drivers.py` reads the LED strings from the `drivers` block of `design.json`.
4. Add the folder's name to `designs` in `report/report.json` to include it in the report.
5. Give it a `report/section.md` (start from another design's) and a `report/build_section.py` with a `summary()` for the overview, then run `python report/build.py --design <alternative>`. The cost tables need a `quote` and `battery` price in `design.json` and a `cost` block in each `board.json`; the renders need an `optics` block in the combined board's `board.json`.
