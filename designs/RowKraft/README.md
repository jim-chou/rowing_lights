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
| Charger IC = MCP73831T-2ACI/OT | Good | Marked "KD" plus a two-character lot code (`reference/charger_closeup.jpg`, the RowKraft board, 2026-12-12). KD is Microchip's marking code for MCP73831-2ACI (4.20 V, charge LED output), in the datasheet's package-marking table as given by a mirror; the current Microchip datasheet was not opened |
| Which of 3.3 k / 2.0 k sets the charge current | Probable | Traced on the Water Buffalo board (RR-2): the 2.0 k resistor (red, black, red) goes to a pin on the chip's two-pin side, which is PROG on an MCP73831, so the charge current is about 500 mA. The 3.3 k resistor (orange, orange, red) runs up the right-hand edge towards the yellow LED. As drawn. The RowKraft close-up shows the same two values beside the chip. Only "probable" because the battery-face copper by the resistors is not clear |
| Switch throw used | Probable | Only COM and one end terminal are soldered; the moulded legend nearest it reads NO |
| Two spare holes near the switch | Unknown | Copied as unconnected plated holes |
| Trace routing and copper pours | Not recovered | Copper is hidden under white mask. Tracks here are autorouted to the same netlist, with no pours |
| LED polarity orientation | Probable | The silk outlines show the LED's flat (cathode) side (`reference/led_outline_closeup.jpg`, USB face, the column at x = 0 under "RowKraft"): the flat faces the middle of the board. As drawn, that column has its cathodes toward the edge (pad 1 at x 6.1, anode at 8.7), while the other column has them toward the middle; the back face is drawn the same way. Electrically either way works, since each footprint carries its own flat mark. To match the original, turn D7-D9 (and the matching back-face LEDs D1-D3, after checking a photo) through 180 degrees at the next change. The back-face outlines have not been seen |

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

## BOM (checked 2026-12-12)
`combined/fab/bom.csv` now names a real part for every line. Sources, all read on 2026-12-12:
- **Mouser listings**, read in the browser: stock was seen for every Mouser number in the file. Digi-Key's site showed a bot check, so Digi-Key numbers were not checked, except the ones already in the file for J1 and SW1.
- **LCSC numbers** come from the local JLCPCB database (copy dated 2026-12-08). C5123508 (SW1) and C3197714 (J1) were opened on lcsc.com and are out of stock.
- **BT1** (Jauch LP523450JU+PCM+2 WIRES 70MM, Digi-Key 1908-LP523450JU+PCM+2WIRES70MM-ND) comes from search results only: about 1,000 in stock, rated 950 mAh, 52.5 x 34.8 x 5.8 mm. **Unverified.** Distributors carry no 603450-size 1000 mAh cell with wire leads, so this is the nearest size. Check its stock, drawing and lead length before ordering.

Choices and things to check:
- **R2 (15 ohm, red bank)** dissipates about 0.28 W on a full cell (137 mA). A 1/8 W 0204 part is too small for it, so all four resistors are Vishay MBA 0204, rated 0.4 W in the same 3.6 x 1.6 mm body. Vishay SFR16S (0.5 W) is end of life. LCSC has no 15 ohm part of that rating in this size.
- **Red LEDs:** Kingbright WP9294SEC/J3 is a 4.8 mm straw-hat-style lens, water clear, 130 deg. It is the closest stocked part found.
- **Green LEDs:** no distributor stocks a wide-angle round InGaN green. Cree C5SMF-GJF (oval, about 110 x 40 deg, the same part as assemblyRequired) is the substitute; fit it with the wide axis horizontal. The like-for-like straw-hats are the TOGIALED parts listed in Alternate (LCSC only).
- **LED maximum currents were not checked:** red runs at about 23 mA, green about 7 mA. No datasheet was opened.
- **C1, C2:** ECA-1EM100I has 2.5 mm formed leads to match the footprint. The LCSC number is the 2.0 mm straight-lead version.
- **SW1:** Mouser now lists the V-154-1C25 under the brand Aratas (89 in stock). It is not marked obsolete.
- `gen/build.py` writes its own `bom.csv`. Running it again would overwrite these part numbers unless the script is updated to match.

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
