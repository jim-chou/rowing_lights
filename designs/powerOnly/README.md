# powerOnly: a 12 V supply for a light on the cap

**Archived on 2026-12-24.** No further work on this design (see `AGENTS.md`, "Ground rules"). It was quoted ($143.57 for 10, 2026-12-19) but never built, and R18 (POX-15) was added after that quote. The open points below, and those in `review/REVIEWS.md`, stay open.

A board with no LEDs. It goes in the RowKraft Beacon's tube in place of the RowKraft board and gives 12 V to a ready-made 12 V bow light mounted on the screw cap. First drawn 2026-12-15 from `updatedSimple/bowstern_smt`, whose outline and USB-C socket it keeps. On 2026-12-16 (rev B) the charger and boost converter were replaced by a power-bank chip and a USB PD trigger chip; the earlier circuit is in git history (40c769f). **Not built.** Last quoted at JLCPCB on 2026-12-19 ("Cost model" below). Before ordering more than a few, test on the bench the points under "Not proven".

| | |
| --- | --- |
| Source of truth | `board/kicad/powerOnly.kicad_sch`, drawn with net labels. Edit only this one |
| Generated | `board/kicad/wired.png`, the same circuit with drawn wires: `.venv/Scripts/python.exe common/fab/wired.py designs/powerOnly/board/kicad/powerOnly.kicad_sch` |
| To read the circuit | `board/kicad/netlist.md` (`python common/fab/netlist_md.py <the .kicad_sch>`) |
| Gerbers and renders | `.venv/Scripts/python.exe common/fab/fab_outputs.py designs/powerOnly/board` |
| Simulations | `sim/README.md` |

## How it works

USB-C charges two 18650 cells in parallel through an IP5356M power-bank chip. The same chip makes 12 V, but only for a load that asks for it over USB PD. A CH224A trigger chip on the board does the asking, so any 12 V light works: a plain one, or one with its own converter. The light plugs into J4, a JST PH 2-pin side-entry socket at the middle of the top edge.

1. A press on SW1 sets the latch (U5), which turns on Q2. Q2 joins the trigger chip (U4) to the CC1 pin of the power-bank chip (U1), as if a cable had been plugged in.
2. U1 gives 5 V, U4 asks for 12 V, and U1 steps up.
3. U7 (TLV431) and Q1 (AO3401A) pass the supply to J4 only above 10.6 V, and cut it again below 9.9 V. The light never sees the 5 V step, which could make a light with a converter draw double the current or hang. R18 (10k, added 2026-12-24) gives U7 the current its datasheet asks for; R16 and R17 alone gave about 54 uA against up to 80 uA.
4. A second press opens Q2. U1 sees the cable gone and turns its output off.

- **Cells:** each sits behind its own 2 A resettable fuse and XB5352A protector, in one Keystone 1049 holder.
- **The button (SW1)** is a C&K KSC641J LFS, sealed to IP67, 7.7 mm tall, facing up from the board at the top left, 1.2 mm from the top edge (moved up 6.2 mm on 2026-12-19), with its label under it. One press turns the light on, the next turns it off. **The cap does not work it:** press it before screwing the cap on.
- **The latch (U5, MAX16054)** ignores contact bounce (50 ms) and always starts off when cells are fitted.
- **Off is not quite zero.** U1 rests at 80 uA typical, 350 uA at most, and U5 at 7 uA: about 0.8 Ah a year typical, 3 Ah at most, from 6.7 Ah of cells. Take the cells out for the winter.
- **Output:** 11.6 to 12.4 V, 0.4 A continuous from two cells, 0.3 A from one (design limits, not measured). Pin 1 of J4 is +, marked on the board.
- **Gauge (D2-D5):** four yellow LEDs at the top edge, lit while charging and while the light is on. The lowest blinks below 3.2 V at the cells.
- **Empty:** U1 turns off at 3.0 V and then stays locked until a charger is connected.
- **Finger room:** about 14 mm between the button and the tube wall, calculated.
- **The cable.** The cap takes about two turns to screw on, so the cable needs enough slack to twist twice, and a soft two-wire cable (silicone, stranded). Unplug it at J4 to take the cap right off. Its length, how it seals through the cap and how many openings it survives have not been tried.
- **Run time,** calculated, +/-15 %, with two 3350 mAh cells and a light of constant power:

| Light at 12 V | Two cells | One cell |
| --- | --- | --- |
| 1.5 W | 12.9 h | 6.4 h |
| 3.0 W (the light below) | 6.9 h | 3.3 h |
| 3.5 W | 5.9 h | 2.8 h |
| 5.0 W | 4.2 h | 1.9 h (above the one-cell limit) |

- **Charging** takes about 5 to 9 hours for two empty cells, from simulation. U6 (SY6280) limits what is drawn from USB to about 1.3 A, because the sockets' 5.1 kohm resistors promise no more than the charger offers. With an ordinary 5.1 V charger and cable the limit is not reached: U1 cuts back by itself as its input sags, to about 0.8 to 1.0 A into the cells. **Charge with the light off:** with it on, the output falls to 5 V, so the light goes out. Charging stops below 0 C and above 45 C at TH1, between the cells.

## A light measured

[Amazon B07WSBFBH8](https://www.amazon.com/dp/B07WSBFBH8), a bow light listed as IP66, 10-30 V DC, 3.4 W. Jim's bench measurements, recorded 2026-12-16:

| Supply | Current | Power |
| --- | --- | --- |
| 9 V | 0.34 A | 3.06 W |
| 12 V | 0.25 A | 3.00 W |
| 18 V | 0.17 A | 3.06 W |
| 30 V | 0.10 A | 3.00 W |

It draws about 3 W whatever the voltage, so it has its own converter. It runs down to about 8 V. At 12 V it takes 0.25 A, well inside the 0.4 A limit and well above the 60 mA at which U1 turns off. Its start-up surge has not been measured. Whether it is USCG- or ABYC-certified is unknown; the listing details we have do not say.

## Why these chips

| Looked at | Outcome |
| --- | --- |
| **IP5356M** (Injoinic, power bank with PD) | Chosen, $1.10. Charges, makes 12 V, protects against shorts and shows the charge. Gives 12 V only on request: the CH224A solves that |
| **CH224A** (WCH, PD trigger) | Chosen, $0.44. R12, 24 kohm, sets it to 12 V |
| TPS55340 with an IP2312U charger and a DMP2035U switch | On this board until 2026-12-16. Runs at any load, but the main chips cost about $6.80 against about $1.55 |
| IP5328P | From a search summary; its datasheet was not read |
| IP5306 | 5 V output only (from a secondary source) |

## Not proven: test on the bench first

The simulation's power-bank model hands over 12 V to any load it sees; it does not exchange PD messages.

1. **Getting 12 V.** Whether U1 and U4 agree on 12 V every time, and how fast. If they do not, the light stays off.
2. **Staying on** for hours at 0.25 A.
3. **Staying off** after the second press, and the current then.
4. **Waking up.** U1 is locked when cells are first fitted, and a protector may be off too. Connect a charger once.
5. **Charging.** How U6's limit works together with U1's own input regulation, whose curve is assumed in the simulation.
6. **The order code.** U1 is bought as `IP5356M_LBZ_CB`; what the suffix means is not known. It may change the charge gauge or the voltages offered.

## Limits and open points

1. **Small lights may go out.** U1 turns off when a light draws less than about 60 mA (30 to 100 mA) for 16 seconds: under about 1 W.
2. **A reversed cell beside a good one.** The holder is not keyed. The good cell then puts about -8 V across the reversed cell's protector, which is rated to -6 V. The fuses limit what follows. One reversed cell on its own stays inside the rating. Test on the bench before anyone else fits cells.
3. **USB surges.** U6 is rated to 6 V, and the surge clamp D55 lets about 9 V through at full surge current. R1, C3 and C1 damp the overshoot of plugging in; that has not been measured. Use 5 V chargers (a PD charger gives 5 V here).
4. **Unequal cells** push current into each other: 1.1 A at 0.3 V apart. Fit two of the same type within 0.1 V, and keep them together.
5. **Fit in the tube** is calculated only: the cells reach about 23.3 mm from the tube's axis, against a 28.15 mm bore radius. The holder's drawing is for plain 18650 cells, about 65 mm long; protected cells (69 mm) do not fit, and are not needed.
6. **Mounting the light on the cap** has to keep it pointing forward: the tube cannot turn in the bow number holder (`common/enclosure/cap_spring_pins_2026-12-15.md`).
7. **Radio noise** from the 350 kHz converter along the cable has not been looked at.
8. **Placement file:** checked against JLCPCB's preview and library footprints on 2026-12-18, and five rows corrected (U1, U5, U6, J4, J2). F1, F2, L1, SW1 and TH1 were checked by eye in the preview only (`board/fab/jlcpcb/quote.md`).
9. **Water on the board can press the button.** U5's input has a weak pull-up (63 kohm): a wet path of about 10 kohm or less from SW1's pad to ground counts as a press. Coat the board round SW1 and U5; the button itself is sealed.

ERC, DRC and the schematic-to-board check show no errors.

## Fitted by hand

BT1 (Keystone 1049, $5.62 at 10 at Digi-Key) and the cells. JLCPCB fits everything else: 70 parts. The quote of 2026-12-19 had 69, $73.44 for 10 boards; R18 came later and adds about $0.003 a board.

## Colour and finish (decided 2026-12-19)

Green solder mask, white silkscreen, lead-free HASL. JLCPCB's Economic assembly offers lead-free HASL on green but not on white, and it costs $1.40 more for 10 boards than white with leaded HASL. White print on green would turn the two QR codes light on dark, which some scanners can't read, so each is a white block with the code left open in it (KiCad's barcode "knockout"), 13 mm instead of 14.3 so that the block keeps 1 mm from vias, text and the edge.

## Switches looked at

| Switch | Seal | Contacts | Verdict |
| --- | --- | --- | --- |
| **C&K KSC641J LFS**, momentary push button, with a MAX16054 latch and a MOSFET | IP67 | 50 mA, 32 V DC | Chosen: faces up, short, at JLCPCB ($0.62, 11,745 in stock on its Dec 8 list) and DigiKey ($0.82, 27,813 on 2026-12-15) |
| E-Switch 200AWMSP1T1A1M7QE, toggle | IP67 | 3 A, 28 V DC | On this board until 2026-12-15 (git history). Not at JLCPCB, fitted by hand, and switched the full surge |
| C&K PVA1 / PVA2, latching push button | None | 0.1 A, silver-plated | Unsealed, steel frame, needs the MOSFET too |
| Alps SPEF210200, latching push button | None | 1 A, 14.5 V DC | Not at DigiKey; plating not stated |
| E-Switch 700CSP7B60M2QEH, latching push button | Terminals only | 3 A, 28 V DC | 26.6 mm tall: no room for a finger in the tube |
| E-Switch 100A series, toggle | IP67 | 5 A, 28 V DC | The right-angle 5 A versions were out of stock |
| C&K ET01MD1AVGE, toggle | IP57 | 3 A, 28 V DC | $14.80, 11 in stock |
| C&K 8161SHCQE2, latching push button | Terminals only | 3 A, 28 V DC | $12.56 (from the RowKraft notes), not sealed at the button |
| Adam Tech SW-PB9-BBA2RE-7, latching push button | IP67 | 0.4 A, 20 V | Faces the edge; too little current without a MOSFET |

## Cost model (2026-12-19)

Generated by `report/cost_model.py` from the board's JLCPCB quote (`board/board.json` "quote" and "cost"; `board/fab/jlcpcb/quote.md`) and `design.json` "battery" and "cost_options". Rewrite the tables with `.venv/Scripts/python.exe report/cost_model.py --design powerOnly --write`. The assumptions are those of the d18650 report's cost model.

**Up to 30 boards an order the fees are those of Economic assembly** (quote of 2026-12-19). JLCPCB does not take more than 30 boards that way, so the rows for 50 and 100 use the Standard assembly fees of 2026-12-16, quoted in white. Both are lead-free HASL.

**The totals are not a like-for-like comparison with RowKraft.** They cover the assembled board, its 18650 holder ($5.62) and its two 18650 cells (NCR18650GA, $3.94 each). They leave out the 12 V light, its cable and the cable's seal, none of which has a recorded price. RowKraft's $70 buys a finished pair of lights.

**JLCPCB cost per board, without the setup fees** (bare board, parts and assembly)

<!-- model: per_board -->
| Boards per order | A: powerOnly board |
| --- | --- |
| 5 | $10.04 |
| 10 | $9.37 |
| 20 | $9.14 |
| 50 | $9.04 |
| 100 | $8.91 |
<!-- end model -->

<!-- model: breakdown -->
**Option A (One board a boat): cost breakdown per order**

| Boats | Boards | Factory price | Shipping | Brokerage | Tariffs | Sales tax | **Total** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 5 | $168 | $44 | $40 | $36 | $17 | **$305** |
| 10 | 10 | $279 | $50 | $40 | $51 | $27 | **$447** |
| 15 | 15 | $391 | $55 | $40 | $67 | $37 | **$589** |
| 20 | 20 | $503 | $60 | $40 | $82 | $46 | **$732** |
| 25 | 25 | $614 | $66 | $40 | $98 | $56 | **$874** |
| 30 | 30 | $726 | $71 | $40 | $113 | $66 | **$1,015** |
| 50 | 50 | $1,214 | $92 | $40 | $193 | $108 | **$1,647** |
| 100 | 100 | $2,328 | $146 | $40 | $347 | $204 | **$3,064** |

**Option A, delivered**

| Boats | A: per board | A: order total |
| --- | --- | --- |
| 5 | $61.08 | $305 |
| 10 | $44.65 | $447 |
| 15 | $39.29 | $589 |
| 20 | $36.60 | $732 |
| 25 | $34.95 | $874 |
| 30 | $33.85 | $1,015 |
| 50 | $32.94 | $1,647 |
| 100 | $30.64 | $3,064 |
<!-- end model -->

**Delivered cost per boat**

<!-- model: per_boat -->
| Boats | A: One board a boat | RowKraft |
| --- | --- | --- |
| 5 | **$61.08** | $77.94 |
| 10 | **$44.65** | $76.86 |
| 15 | **$39.29** | $76.50 |
| 20 | **$36.60** | $76.32 |
| 25 | **$34.95** | $76.21 |
| 30 | **$33.85** | $76.14 |
| 50 | **$32.94** | $75.99 |
| 100 | **$30.64** | $75.88 |
<!-- end model -->
