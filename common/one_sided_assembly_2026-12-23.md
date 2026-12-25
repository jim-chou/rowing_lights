# One-sided assembly: which parts could move, and what it would save (2026-12-23)

The question: on each design, can parts be moved so that one side carries almost everything, so that JLCPCB assembles that side with its cheaper Economic service and little is left to solder by hand on the other?

The short answer: no board needs a part moved. On three of the four designs every surface-mount part is already on one face, and what sits on the other face are LEDs that must shine out of it, the cell holder and the lever switch. What those boards need to get the saving is a shorter parts list for JLCPCB (a subset of the present BOM and placement files), not a layout change. On d18650 one side cannot be reached at all.

**Added 2026-12-24:** d18650 with only its port face assembled was quoted on Economic at $143.52 for 10 boards, much less than the estimates below, so the d18650 part of this study is updated.

The archived designs (`designs/preliminary`, `designs/RowKraft/combined_shortusbc`) were left out.

## How the study was made

- Sides, part types and courtyards were read from each board file with `pcbnew` (on copies outside the repository), and from each board's `fab/jlcpcb/bom.csv`.
- Four studies, one per design, were made by Claude Sonnet subagents and checked by the main session: the counts below were counted again from the board and BOM files.
- Money figures marked "quoted" are from the quote records. All others are **estimates built from the lines of the newest quote, not quotes**: 10 boards, JLCPCB's invoice only, without shipping, duty or the parts bought for hand fitting unless it says so.
- JLCPCB's terms, from `common/fab/JLCPCB_QUOTES.md` and the quotes so far (CM-9): Standard assembly charges $25.75 setup and $8.27 stencil for each side and $1.55 a part number; Economic takes one side only, at most 30 boards an order, $8.24 setup, $1.55 stencil and $3.09 for each Extended part number. With white solder mask Economic offered leaded HASL only; on 2026-12-24 it also offered lead-free HASL ($1.40 more for 10 d18650 boards) and ENIG ($18.00 more).
- Not verified at JLCPCB: whether Economic accepts the through-hole LEDs, capacitors and resistors of the RowKraft boards (it did accept through-hole USB sockets, with a hand-soldering line, and on 2026-12-23 the six through-hole red LEDs of `combined_usbc`, with hand-soldering and manual assembly lines). Verified on 2026-12-24: Economic takes the bottom side of a board (d18650, port face).

## Result by board

| Board | On the other face now | Must it be there? | Proposal | JLCPCB for 10 now | One-sided, 10 boards | By hand, each board |
|---|---|---|---|---|---|---|
| `powerOnly/board` | Holder BT1 (through-hole) | Yes: two cells fill that face | Nothing to change: already Economic, one side | $143.57 quoted 2026-12-19 | the same | BT1 (4 joints), cells, cable plug |
| `RowKraft/combined_usbc` | Green LEDs D1–D6 (through-hole) | Yes: green shines to starboard | `greens_by_hand/`, made 2026-12-23: `ledless` plus red D7–D12 and R101, R102 | $141.91 quoted (both sides); $43.71 quoted (`ledless`) | $65.00 quoted 2026-12-23 (estimate: about $66 to $86) | D1–D6, SW1, BT1: 8 parts, about 18 joints |
| `RowKraft/combined` | Green LEDs D1–D6 (through-hole) | Yes | New list: USB face only (U1, C1, C2, D7–D13, R1–R4) | $123.21 quoted 2026-12-12 | about $67 to $90 | D1–D6, J1, SW1, BT1: 9 parts, about 24 joints |
| `updatedSimple/bow_smt` | 12 green 2835 LEDs, BT1 | Yes | `usb_face/`, made 2026-12-23: USB face only (35 parts, 16 part numbers) | $156.99 quoted | $87.02 quoted 2026-12-23 (estimate: about $88) | 12 LEDs (24 joints), BT1, SW1 |
| `updatedSimple/bowstern_smt` | 6 green and 6 white 2835 LEDs, BT1 | Yes | `usb_face/`, made 2026-12-23: USB face only (37 parts, 15 part numbers) | $154.88 quoted | $77.59 quoted 2026-12-23 (estimate: about $78) | the end's 6 LEDs (12 joints), J1, BT1, SW1 |
| `updatedSimple/bow` | 12 green through-hole LEDs, BT1 | Yes | Leave as quoted | $154.01 quoted | not worth it | one-sided would leave 34 parts by hand |
| `d18650/combined` | Cell face: BT1, 3 green and 4 white LEDs, 6 small parts | LEDs and BT1 yes; the 6 small parts no | `port_face/`, made 2026-12-24: port face only (115 parts, 36 part numbers), no layout change | $283.67 quoted 2026-12-24 | $143.52 quoted 2026-12-24 | 14 parts (37 joints), 7 of them LEDs with hot air, SW3, J5 |

## powerOnly

All 68 surface-mount parts and the cable socket J4 are on the USB face; JLCPCB fits 69 parts there in one Economic order. Only the two-cell holder BT1 (Keystone 1049, 4 through-hole joints) is soldered by hand, then the cells and the cable plug. Nothing to move.

## RowKraft

Both boards carry every surface-mount part on the USB face already. The other face holds the six green through-hole LEDs, which have to face starboard. SW1 (lever switch) and BT1 (cell holder) are soldered by hand in every build.

`combined_usbc`, 10 boards:

| List | JLCPCB fits | By hand, each board | JLCPCB |
|---|---|---|---|
| `ledless` (exists) | 16 surface-mount parts, USB face, Economic | D1–D12, two ballasts, SW1, BT1: 16 parts, about 34 joints | $43.71 quoted |
| **`greens_by_hand/`: `ledless` plus red LEDs and ballasts** | adds D7–D12 (through-hole, USB face), R101, R102 | D1–D6, SW1, BT1: 8 parts, about 18 joints | $65.00 quoted 2026-12-23 (estimate: about $66 to $86) |
| full list (exists) | everything, both sides, Standard | SW1, BT1: 2 parts, 6 joints | $141.91 quoted |

**Quoted on 2026-12-23 at $65.00** (`designs/RowKraft/combined_usbc/fab/jlcpcb/quote.md`): two more Extended fees than `ledless`, not three, hand-soldering $3.61, manual assembly $1.98 and no fixture. The estimate had been: $43.71, plus the red LEDs $9.10, the ballasts $0.26, three more Extended fees $9.27 and hand-soldering labour $3.61, which makes $65.95; up to $86 if JLCPCB adds manual assembly and a $16.54 fixture. The list gives up the `ledless` list's advantage of one board for bow or stern, since a stern board needs white LEDs in the red positions. Decide RR-15 (ballast power rating) first, because this list carries R101 and R102.

`combined` (USB-B), 10 boards: the USB face only on Economic (U1, C1, C2, D7–D13, R1–R4), with D1–D6, J1, SW1 and BT1 by hand: about $67 to $90 against $123.21 as quoted. That quote is of 2026-12-12 and older than the present files.

## updatedSimple

Nothing needs to move. On the two surface-mount boards the battery face holds only the 2835 LEDs that shine to starboard and the holder.

- **`bow_smt`:** the USB face on Economic carries 35 parts of 16 part numbers (8 Extended, 2 Preferred). The 12 green LEDs of the battery face are then soldered by hand. Quoted on 2026-12-23 at $87.02 (`fab/jlcpcb/usb_face/`), against $156.99; the estimate was about $88.
- **`bowstern_smt`:** the USB face carries 37 parts of 15 part numbers (8 Extended, 2 Preferred). Of the battery face's LEDs only the end's six are needed: green at the bow, white at the stern. Quoted on 2026-12-23 at $77.59 (`fab/jlcpcb/usb_face/`), against $154.88; the estimate was about $78.
- **`bow`** (through-hole): one-sided assembly would leave 34 parts by hand. Leave it as quoted.

One catch on `bow_smt`: the green ballasts R1, R8 (5.6 Ω) and R10 (4.7 Ω) suit JLCPCB's green LED, TOGIALED C440448. The US parts list uses an OSRAM green with 24 and 12 Ω (UR-23). So hand-fitted greens on a JLCPCB-assembled `bow_smt` must be C440448, bought from LCSC, or the three resistors must change with them.

Hand-fitted LEDs bring back the polarity risk that the placement files had before (rows half a turn out, 2026-12-14): the large pad is the cathode on the green and the white parts.

## d18650

Fourteen surface-mount parts are on the cell face (F.Cu); the other 115 and the USB-B socket are on the port face.

| Part | Why it is on the cell face | Could it move? |
|---|---|---|
| D1–D3, green | Shine out to starboard | No |
| D20–D23, white | Half of the stern light, back to back with D24–D27 | No |
| BT1, holder | The cell | No: its area on the port face holds about 60 parts |
| C3, U2 (cell protector) | Next to the holder's minus end | Yes. U2's move puts about 4 vias in the cell current path |
| TH1, thermistor | Senses the cell, about 2 mm from the holder | Yes, after `sim/thermal.py` is run again: it would sense through the board |
| D33, wrong-polarity LED | Seen from the face where the cell goes in | Yes; it would then show on the opposite face |
| SW1, bow/stern button | Layout as on `bowstern_smt` | Yes; 22 mm lower, pressed from the port face |
| J3, 8-hour jumper | Opposite the USB sockets | Yes; 21 mm away |

Room for each of the six was found by courtyard only; copper was not checked. The six moves are roughly 15 to 25 track runs and 10 to 15 vias, then silkscreen, placement file, gerbers, a new quote and the report.

| Option, 10 boards | JLCPCB fits | By hand, each board | JLCPCB | With the hand-bought parts |
|---|---|---|---|---|
| 0: as quoted | both sides, Standard, 129 parts | SW3, J5 | $283.00 quoted | $283 |
| 1: no board change | port face only, Standard, 115 parts | 14 parts, 37 joints | about $182 | about $239 |
| **1E: option 1 on Economic (`port_face/`)** | port face only, Economic, 115 parts | 14 parts, 37 joints | **$143.52 quoted 2026-12-24** | about $201 to $220 |
| 2: six parts moved | port face only, Standard, 121 parts | BT1 and 7 LEDs, 19 joints | about $197 | about $247 to $262 |
| 2E: option 2 on Economic | port face only | BT1 and 7 LEDs, 19 joints | about $164 (from the 1E quote) | about $213 or more |

Option 1E was quoted on 2026-12-24 (`designs/d18650/combined/fab/jlcpcb/quote.md`), and JLCPCB took the bottom side on Economic. Its last column adds the 14 parts at JLCPCB's prices ($57) or mostly at DigiKey's ($76). Option 2E, which moves six more parts to JLCPCB, is now estimated from it: about $8 for the parts and four more Extended fees ($12.36). That is more than fitting the six by hand costs, and it needs a layout change, so on price alone 2E no longer has a case. The seven LEDs left by hand in every one-sided option have their pads under the body and need hot air; they set the brightness of the starboard and stern lights, and the white one is listed as obsolete at DigiKey.

**Recommendation of 2026-12-23: order the first 10 boards as quoted**, because the saving was then put at $20 to $60 on 10 boards for a layout change and 80 hand-soldered parts. With the quote of 2026-12-24 the choice is another one: option 1E saves $140 at JLCPCB, about $64 to $83 after buying the parts, with no layout change, for 140 hand-soldered parts on 10 boards, 70 of them LEDs that need hot air. Whether that is worth it is for the user to decide. If the board is opened anyway (DL-32), move the six parts then.

## What is left to decide

1. Done on 2026-12-23: the three new lists were made and quoted at JLCPCB, at $65.00 (`combined_usbc`, greens by hand), $87.02 (`bow_smt`, USB face only) and $77.59 (`bowstern_smt`, USB face only) for 10 boards. Nothing was ordered. A fourth, d18650 with the port face only, followed on 2026-12-24 at $143.52. Later that day two were quoted again and saved to the cart, not ordered: `combined_usbc` $65.35 (new R101 and R102) and `bowstern_smt` $78.05 (with placement confirmation); that evening, with the rounded tracks, $65.45 and $78.17, now in the cart, not ordered. Still only a proposal: `combined` with the USB face only (RX-24).
2. The finish for white boards on Economic: leaded HASL, or lead-free HASL, offered on 2026-12-24 for d18650 at about $1.40 more on 10 boards. Later that day it was not offered for `bowstern_smt` and `combined_usbc`: choosing it turned the form to Standard.
3. d18650: both sides on Standard ($283.36, in the cart) or the port face only on Economic ($143.52) with 14 parts a board by hand.
4. Done on 2026-12-24: RR-15, higher-power R101 and R102 in the RowKraft lists that carry them. `greens_by_hand/` was quoted with them that day; the full list still needs a new quote before an order.

The review rows: CM-10 (shared), DO-26 (d18650), RX-24 (RowKraft), UX-26 (updatedSimple).
