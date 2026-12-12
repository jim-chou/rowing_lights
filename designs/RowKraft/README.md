# RowKraft Beacon bow light, reverse engineered

Traced from six photographs of a c.2012 RowKraft Beacon and drawn on the 55 x 109 mm outline measured on a real board (`common/enclosure/rowkraft_nav_board_2026-12-09.md`). It is a reference for the other designs, not a proposal.

The KiCad project in `combined/kicad/` is **generated** by `gen/build.py` and is in KiCad 7 format (KiCad 10 opens it and converts on save). To change the design, change the script and run it again.

## What the photos show
- White two-layer board. It stands upright along a diameter of the tube, USB and switch end under the lid, so the LEDs look abeam.
- 12 clear straw-hat LEDs, about 5 mm: 6 red on the USB face and 6 green on the battery face. On each face they sit in two columns 7.4 mm from the long edges, staggered against the other face's LEDs.
- One shared ballast resistor per colour. The bands read 27 ohm (red, violet, black, gold) beside the silk word "Green" and 15 ohm (brown, green, black, gold) beside "Red". The enclosure note lists these values as unreadable; these photos show them.
- Charger: SOT-23-5 IC with two 10 uF 25 V electrolytics, a 3.3 k and a 2.0 k resistor, and a yellow LED marked "On: Charging / Off: Complete".
- Full-size USB-B socket for 5 V charging, front of the shell about flush with the top edge.
- BAOLIAN V-size snap switch with a simulated-roller lever, bolted flat to the battery face through two holes that straddle the USB socket. The lid presses the lever.
- 603450 3.7 V 1000 mAh pouch cell on the battery face, soldered to pads marked RED/BLACK and held by a wire strap.
- Corrosion: rust on the USB shell and inside its mouth, rust on the switch lever and weeping from its COM terminal, green corrosion on the charger IC pins.

## How sure each part of the design is
| Item | Confidence | Basis |
|---|---|---|
| Board outline | Good | 55 x 109 mm, measured on a real board. Corner radius 2.5 mm is estimated from the photos |
| Part positions | About +/-0.5 mm | Photos rectified to a mm grid and scaled to the measured outline; LED lead, resistor and battery pad pitches agree |
| Switch mounting holes | About +/-0.5 mm | Centres at (15.55, 4.14) and (38.70, 12.06) mm from the top-left corner, seen from the USB face. The standard 22.2 x 10.3 mm pattern, rotated about 6 degrees; the board's silk corner marks show the same tilt |
| Which LEDs are red | Probable | Colour by face is from the enclosure note; which pads belong to which face is from the photos |
| LED circuit | Good | Resistor colour bands and pad pairs are readable |
| Charger IC = MCP73831 | Probable | Package, part count and charge LED behaviour match; marking not readable |
| Which of 3.3 k / 2.0 k sets the charge current | Guess | Drawn as 2.0 k (500 mA) with 3.3 k for the yellow LED. If the 3.3 k resistor has one end on battery minus, swap them (charge current is then about 300 mA) |
| Switch throw used | Probable | Only COM and one end terminal are soldered; the moulded legend nearest it reads NO |
| Two spare holes near the switch | Unknown | Copied as unconnected plated holes |
| Trace routing and copper pours | Not recovered | Copper is hidden under white mask. Tracks here are autorouted to the same netlist, with no pours |
| LED polarity orientation | Guess | Not visible; any consistent choice works |

Rectified photos with a grid are in `reference/`. The grid assumes a 50.8 x 101.6 mm board: multiply x readings by 1.083 and y readings by 1.073. The battery-face photos are mirrored so they overlay the USB face.

`reference/water_buffalo_*.jpg` show the predecessor board, Water Buffalo Equipment "Beacon 2-4-11" (same layout and parts), photographed by the user on 2026-12-12. Its yellow mask shows the copper, so the circuit can be traced (see `review/review_2026-12-12.md`, RR-1). They are not rectified.

## Replacement parts
| Ref | Part | Why | Where |
|---|---|---|---|
| J1 | Mill-Max 897-43-004-90-000000 | Only full-size USB-B through-hole socket found with a stainless steel shell; 30 uin gold over nickel contacts | Digi-Key ED90064-ND; LCSC C3197714 (no stock when checked) |
| J1 fallback | Samtec USBR-B-S-S-O-TH | 30 uin gold, 15 N high-retention; nickel-plated steel shell | Digi-Key, Arrow |
| SW1 | Omron V-154-1C25 | Unsealed (IP40), stainless simulated-roller lever, silver 15 A contacts, .187 in tabs like the original, same 22.2 x 10.3 mm mounting | Digi-Key Z4619-ND; LCSC C5123508 |
| SW1 fallback | Omron D3V-164-1C25 | Same outline and stainless lever, 16 A silver | TME; Digi-Key number not found |
| SW1 sealed option | Omron D2VW-5L3-1HS | IP67, stainless lever, solder terminals | Digi-Key, Mouser |

Why silver contacts: the LEDs draw 130-600 mA depending on the design. Gold-contact versions (VX-014, D3V-014, Honeywell V7-1S17D8-263) are rated only 0.1 A, and the Honeywell lever is plain steel. Omron's recommended minimum for silver is 160 mA at 5 V, so this board at about 130-180 mA sits right at that limit.

## Estimated cycle life
| Part | Rated | Use assumed | Wear-out estimate | What actually fails first |
|---|---|---|---|---|
| Switch, V-154-1C25 | 50 million mechanical; 300,000 electrical at 15 A | 300-2,000 operations a year | Effectively unlimited. At under 1 A and 4 V there is almost no arcing, so electrical life approaches mechanical life | Corrosion: silver tarnish, salt on the internal spring, green corrosion at the terminals. About 3-8 years if rinsed and the terminals are protected; 1-3 years if left wet with brackish water |
| Switch, D2VW-5L3-1HS (sealed) | 10 million mechanical; 1 million electrical | Same | Effectively unlimited | Terminal joints; likely outlasts the unsealed switch |
| USB-B, Mill-Max 897-43-004-90 | 1,500 mating cycles minimum | 150-600 charges a year | 2.5-10 years | Corrosion of contacts and shell before wear. About 1-3 years uncapped in a wet boat with a plated-steel part; the stainless shell and 30 uin gold should do better, and a cap, rinse and contact grease help further |
| USB-B, Samtec USBR-B | 1,500 (stated as maximum tested) | Same | 2.5-10 years | Nickel-plated steel shell rusts first |
| USB-B, Amphenol 61729, Molex 67068, Kycon | 1,500 | Same | 2.5-10 years | Plating |

- No full-size USB-B through-hole socket with a verified rating above 1,500 cycles was found. Amphenol's "up to 12,000" appears only in family-level marketing text; the individual part listings say 1,500.
- The years figures are engineering estimates, not test data.
- Part data came from distributor listings in search results; datasheets could not be opened. Spring and terminal metals for the Omron switches were not confirmed. Check stock and drawings before ordering.
- The USB footprint is KiCad's generic USB-B through-hole pattern. Check it against the Mill-Max drawing before ordering boards.

## Checks run
- Schematic netlist and board nets match (0 mismatches); 0 unconnected nets.
- DRC (`combined/fab/drc_report.txt`): no copper, clearance or courtyard errors. The items listed are silkscreen overlaps and "library not configured" notices from running KiCad without a user profile.
- No electrical rules check: KiCad 7's command line has none.
- Modelled runtime on the 1000 mAh cell: about 7 h, starting at about 180 mA (`../assemblyRequired/sim/runtime_model.py`).
- Not built.

## Files
| Path | Holds |
|---|---|
| `gen/build.py` | Generates everything under `combined/` (`--help` says how) |
| `combined/kicad/` | KiCad project, `RowKraft.pretty` (switch and cell footprints), `schematic.pdf`, `board_top.svg` (USB face), `board_bottom.svg` (battery face) |
| `combined/fab/` | `gerbers.zip`, `bom.csv`, `drc_report.txt` |
| `reference/` | Rectified photos of the RowKraft board; unrectified photos of the Water Buffalo predecessor board |
