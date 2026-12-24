<!--
The powerOnly design's section of "Boat Light Design Report.pdf". Edit this file, then run:
    python report/build.py --design powerOnly
The {{...}} values come from sim/results_power_path.json, sim/results_inductor.json and the board file, through build_section.py.
The fuller notes are in ../README.md. Supported Markdown: see report/mdconv.py.
-->

# Appendix: powerOnly, a 12 V supply (archived)

**Archived.** This design is archived: no work has been done on it after Dec 24, 2026, and none is planned, so its figures, quote and open points stay as they were on that date. It was never built. It is kept as a record.

A board with no LEDs. It goes in the RowKraft Beacon's tube in place of the RowKraft board, and powers a ready-made 12 V bow light mounted on the tube's screw cap. If that light is certified, the certificate belongs to the bought light, and this board only has to keep it fed.

It was first drawn on Dec 15, 2026 from the updatedSimple bow/stern board, and keeps that board's outline and USB-C socket. On Dec 16 its charger and 12 V converter were replaced by a power-bank chip. **It has been quoted but not built.** Its figures come from calculation and simulation, except the light's, which were measured.

![USB face](../board/fab/render_usb_face.png) ![Battery face](../board/fab/render_battery_face.png)

Left, the USB face: the power button is at the top left, close to the top edge and with its label under it, the 12 V socket in the middle and the USB-C socket at the top right. Right, the battery face, with the two-cell holder.

## Summary

- **Output:** 12 V, up to 0.4 A from two cells or 0.3 A from one.
- **Lights:** plain 12 V lights and lights with their own converter, from about 1 W up. Smaller ones may be turned off.
- **Run time:** about {{run.w30.two}} hours on two cells for the 3 W light measured below, {{run.w30.one}} on one.
- **Charging:** USB-C, about 5 to 9 hours for both cells depending on the charger and cable, with the cap off and the light off.
- **Switch:** a sealed (IP67) push button facing up from the board. One press turns the light on, the next turns it off. The cap does not work it: switch on, then screw the cap on.
- **Connection:** a soft cable from the light plugs into the board. It needs enough slack to twist about two turns as the cap screws on; the cable has not been chosen or tried.
- **Test first:** that the power-bank chip (U1, IP5356M) and the trigger chip that asks it for 12 V (U4, CH224A) agree on 12 V. The simulation takes it for granted, and if they do not, the light stays off.

## How it works

| Function | Part | Notes |
| --- | --- | --- |
| Cells | Two unprotected 18650 cells side by side, in parallel, in a Keystone 1049 holder (BT1) | Plain 65 mm cells. Protected cells are too long for the holder |
| Protection | One XB5352A protector (U2, U3) and one 2 A resettable fuse (F1, F2) per cell | A shorted or empty cell cannot draw freely on the other one |
| Charger and 12 V | IP5356M power-bank chip (U1) | Turns off cleanly at 3.0 V. Charges from 0 to 45 °C, sensed between the cells (TH1) |
| Asking for 12 V | CH224A USB PD trigger (U4) | Stands in for the phone or laptop that a power bank expects |
| Output switch | TLV431 (U7) and AO3401A (Q1) | Passes the supply to the light above 10.6 V and cuts it below 9.9 V, so the light never sees the 5 V a power bank starts at. R18 (10k) gives U7 the current it needs to switch cleanly |
| USB input limit | SY6280 (U6), about 1.3 A | Keeps a weak charger from being overloaded |
| Switch | C&K KSC641J push button (SW1), IP67, with a MAX16054 latch (U5) and a DMG1012T MOSFET (Q2) | The button "plugs in" and "unplugs" the trigger chip. The light is always off after cells are fitted. About 14 mm of finger room in the tube, calculated |
| Charge gauge | Four yellow LEDs (D2 to D5) at the top edge | Lit while charging and while the light is on |
| Output | JST PH two-pin socket (J4) at the middle of the top edge | Pin 1 is +, marked on the board |

## Why a power-bank chip with a trigger

Power-bank chips combine the charger, the converter and short-circuit protection at a low price, but give 12 V only to a load that asks for it over USB, which a light cannot do. The first version of this board therefore used a separate charger and converter. A $0.44 trigger chip on the board does the asking instead. The main chips now cost about $1.55, against about $6.80 before.

The drawback is a chip that decides for itself when to turn off: below about 60 mA for 16 seconds, at low battery, or when a charger is connected.

## The light measured

Jim measured a bow light sold as 10–30 V, 3.4 W, IP66 (Amazon B07WSBFBH8):

| Supply | Current | Power |
| --- | --- | --- |
| 9 V | 0.34 A | 3.06 W |
| 12 V | 0.25 A | 3.00 W |
| 18 V | 0.17 A | 3.06 W |
| 30 V | 0.10 A | 3.00 W |

It draws about 3 W at any voltage, so it has its own converter, and it runs down to about 8 V. At 12 V it is well inside what this board gives. Whether it is certified is not known.

## Run time

For a light that takes constant power, with two 3350 mAh cells, ±15%:

| Light at 12 V | Two cells | One cell |
| --- | --- | --- |
| 1.5 W | {{run.w15.two}} h | {{run.w15.one}} h |
| 3.0 W | {{run.w30.two}} h | {{run.w30.one}} h |
| 3.5 W | {{run.w35.two}} h | {{run.w35.one}} h |
| 5.0 W | {{run.w50.two}} h, just above the 0.4 A limit | {{run.w50.one}} h, above the one-cell limit |

The chip is taken to pass on about {{run.w30.eff}}% of the cells' energy at 3 W. That comes from a simple loss estimate matched to its datasheet, not from a measurement.

## Simulation

- **Switch-on:** with a 3 W light of either kind, the light's socket stays at 0 V while the supply is at 5 V, then comes on once and settles at {{sw.out}} V. It does the same from full and nearly empty cells, and with the parts at their tolerance limits.
- **Surge:** {{sw.peak}} A at most for a 3 W light with 22 µF at its input. The chip's limit is at least 1.7 A.
- **Inductor:** its current peaks at {{ind.w3}} A with a 3 W light and {{ind.limit}} A at the 0.4 A limit, with every part at its worst. The part is rated {{ind.sat}} A. A lasting overload with nearly empty cells could pass that, up to about {{ind.over}} A, until the cells' protectors or the chip turn off.
- **Charging:** {{chg.low}} to {{chg.high}} A into the cells from chargers of 5.1 to 5.25 V. The chip cuts back as its input sags; how sharply is assumed.
- **Not covered:** the USB messages by which the two chips agree on 12 V.

## Open points

- **The 12 V request.** Whether the two chips agree every time, stay on for hours and stay off when told to needs a bench test.
- **First use.** The chip is locked when cells are first fitted, and after it has turned off at low battery, until a charger is connected.
- **Standby.** It draws about 0.8 Ah a year when off, and up to 3 Ah at the datasheet's limit, from 6.7 Ah. Take the cells out for the winter.
- **Small lights.** Below about 1 W the chip may take the light for nothing connected and turn off.
- **Reversed cell.** A reversed cell beside a good one puts about −8 V on a protector rated to −6 V. The fuses limit what follows. To be tested on the bench.
- **Unequal cells.** Two cells 0.3 V apart push about 1 A into each other when fitted. Fit a matched pair, within 0.1 V.
- **The light and the cap.** The light's start-up surge, the seal where the cable passes through the cap, the cable's slack and life, and keeping the light pointed forward on a screw cap are all open.
- **Radio noise.** Noise from the 350 kHz converter along the cap cable has not been looked at.
- **Chip version.** What the suffix of the power-bank chip's part number (IP5356M_LBZ_CB) means is not known.
- **Moisture.** The button is sealed but the board is not. A wet path from its pad to ground could act as a press, so the board needs coating round SW1 and U5.
- **Fit.** The two cells fit the tube on paper, with about 5 mm to spare. It has not been tried.

## Cost status

JLCPCB quoted 10 boards on Dec 19, 2026 at **$143.57 assembled**, before shipping: $11.20 for the bare boards, $73.44 for parts and $58.93 in assembly charges and fees. Parts are fitted on the top side only, and nothing was ordered. This is JLCPCB's cheaper Economic assembly, with green solder mask and a lead-free finish. The same board in white with Standard assembly, also lead-free, was quoted at $183.56 on Dec 16.

Economic assembly stops at 30 boards an order, so the figures for 50 and 100 use the Standard fees.

| Boats (one board each) | 5 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- |
| Delivered cost per boat | $61.08 | $44.65 | $36.60 | $32.94 | $30.64 |

These figures add the two-cell holder ($5.62, Digi-Key), two NCR18650GA cells ($3.94 each, Li-ion Wholesale) and estimated shipping, duty, brokerage and sales tax. **The 12 V light, its cable and the cable's seal are not included**, so these totals cannot be compared with the price of a complete pair of lights.

<!-- include: assembly.md -->
