# Fabrication outputs

One design (`kicad_project/`), one folder of outputs per fab. Both vendors build
from the same board commit, so any difference in cost is the vendor's.

| Path | Holds |
| --- | --- |
| `parts.csv` | One row per BOM line, with JLCPCB and PCBWay sourcing side by side |
| `make_parts.py` | Rebuilds `parts.csv` from `jlcpcb/bom.csv` and the JLCPCB parts database |
| `jlcpcb/` | `gerbers.zip`, `bom.csv`, `cpl.csv`, `quote.md` |
| `pcbway/` | `gerbers.zip`, `bom.csv`, `positions.csv`, `netlist.ipc`, `quote.md` |
| `export_pcbway.py` | Exports the PCBWay files headless with the PCBWay plugin's code. It leaves the User.Comments layer out of the zip and the fiducials out of `positions.csv` |
| `archive/<date>/` | Frozen copy of what was sent on that date |

## Rules

- Vendor part numbers and MPNs live in the schematic fields. Export the BOMs; don't edit them by hand.
- Placement files are per vendor. JLCPCB's file has KiCad's rotations (mirrored for the bottom side) and position offsets for J1, J2 and J3, but no rotation corrections. Check every IC, diode and LED in JLCPCB's placement preview and ask for placement confirmation before paying.
- The six fiducials (FID1–FID6) and four test pads (TP1–TP4) are on the board but are not parts: they must not appear in any BOM or placement file. Both vendors' files have 90 parts on 33 BOM lines.
- Send this assembly note with either order: "D7, D9, D11, D25, D26, D27, D32, D33: the package corner mark is the anode; the silkscreen dot is the cathode." (design review S9)
- `quote.md` records the date, quantity, options and every fee. The cost report reads its vendor figures from these files.
- The JLCPCB plugin writes to `kicad_project/jlcpcb/`, which git ignores. Copy a new export into `fab/jlcpcb/`.
- When ordering, copy the vendor folder to `archive/<date>/` and tag the commit, for example `order-jlcpcb-2026-12-03`.

## parts.csv

The JLCPCB type, unit price and stock columns come from the parts database
(data published 2026-12-07 18:20 UTC). Prices are single-unit. The PCBWay and
Notes columns are filled in by hand and survive a rebuild.
