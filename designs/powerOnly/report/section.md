<!--
The powerOnly design's section of "Boat Light Design Report.pdf". Edit this file, then run:
    python report/build.py --design powerOnly
The {{...}} values come from sim/results_boost.json and the board file, through build_section.py.
The fuller notes are in ../README.md. Supported Markdown: see report/mdconv.py.
-->

# powerOnly: a 12 V supply for a light on the cap

A board with no LEDs. It goes in the RowKraft Beacon's tube in place of the RowKraft board, and powers a ready-made, USCG-certified 12 V bow light mounted on the tube's screw cap. The certificate then belongs to the bought light, and this board only has to keep it fed.

It was drawn on Dec 15, 2026 from the updatedSimple bow/stern board, and keeps that board's outline and USB-C socket. **It has not been built or quoted.** Its figures come from calculation and simulation.

![USB face](../board/fab/render_usb_face.png) ![Battery face](../board/fab/render_battery_face.png)

Left, the USB face: the power button is at the top left, the 12 V socket in the middle and the USB-C socket at the top right. Right, the battery face, with the two-cell holder.

## Summary

- **Output:** 12.1 V, up to 0.4 A from two cells or 0.3 A from one.
- **Run time:** about {{run.w25.two}} hours for a 2.5 W light on two cells, {{run.w25.one}} on one.
- **Charging:** USB-C, about 5 hours for both cells, with the cap off and the power off.
- **Switch:** a sealed (IP67) push button facing up from the board. One press turns the light on, the next turns it off. The cap does not work it: switch on, then screw the cap on.
- **Connection:** a soft cable from the light plugs into the board. It has enough slack to twist about two turns as the cap screws on.
- **No power-bank chip fitted the job,** so it uses the 18650 cell design's charger and protector with a separate 12 V converter.
- **Test first:** a cell put in backwards beside a good one. The holder does not prevent it, and it takes the protector past its rating.

## How it works

| Function | Part | Notes |
| --- | --- | --- |
| Cells | Two unprotected 18650 cells side by side, in parallel, in a Keystone 1049 holder (BT1) | Plain 65 mm cells. Protected cells are too long for the holder |
| Protection | One XB5352A protector (U2, U3) and one 2 A resettable fuse (F1, F2) per cell | A shorted or empty cell cannot draw freely on the other one |
| Charger | IP2312U (U1), 1.48 A shared by the two cells | Stops below about 11 °C and above about 48 °C, sensed between the cells (TH1) |
| Switch | C&K KSC641J push button (SW1), IP67, with a MAX16054 latch (U5) and a DMP2035U MOSFET (Q1) | The button only signals; Q1 carries the current and turns on softly. Always off after cells are fitted. Draws about 7 µA when off. About 14 mm of finger room in the tube, calculated |
| 12 V converter | TPS55340 (U4), 600 kHz, 5 A switch | Stays on until the button is pressed again, however little the light draws |
| Output | JST PH two-pin socket (J4) at the middle of the top edge | Pin 1 is +, marked on the board |

## Why not a power-bank chip

Power-bank chips combine the charger, the protection and a converter, so they were the first choice. Those with a 12 V output (Injoinic IP5356M and IP5328P) give it as a fast-charging voltage, which the load has to request over USB, and a plain light cannot. The IP5356M also turns off below about 60 mA. The simpler IP5306 gives only 5 V. The IP5328P's datasheet was not read; its entry rests on a search summary. No single chip was found that charges a cell and gives a fixed 12 V.

## Run time

For a light that takes constant power, with two 3350 mAh cells, ±15%:

| Light at 12 V | Two cells | One cell |
| --- | --- | --- |
| 1.5 W | {{run.w15.two}} h | {{run.w15.one}} h |
| 2.5 W | {{run.w25.two}} h | {{run.w25.one}} h |
| 3.5 W | {{run.w35.two}} h | {{run.w35.one}} h |
| 5.0 W | {{run.w50.two}} h | {{run.w50.one}} h, above the one-cell limit |

The converter is taken to pass on about {{run.w25.eff}}% of the cells' energy at 2.5 W. That is calculated from its parts' ratings, not measured.

## Simulation of the converter

- **Stability:** the first choice of R12 and C13 left a phase margin of only 18° in the worst case. With 1 kΩ and 220 nF it is {{loop.worst}}° in the worst case and {{loop.typical}}° in ordinary use.
- **Start-up:** 12 V is reached in about 4.5 ms. The inductor peaks at {{sw.il}} A, inside its 5.5 A rating.
- **A step from 0.2 to 0.4 A and back** moves the output between {{sw.low}} and {{sw.high}} V.
- **Switch-on surge:** charging the converter's input capacitors takes 2.2 A at most from the cells. A plain switch would have let through about 40 A for a few microseconds.

## Open points

- **Reversed cell.** A reversed cell beside a good one puts about −8 V on a protector rated to −6 V. The fuses limit what follows. To be tested on the bench.
- **First use.** A protector may stay off after its cell is fitted, until USB is connected once.
- **Nearly empty cells.** There is no clean cut-off, so the light may pulse at the very end.
- **Shorted cable.** Only the protectors and fuses limit the current, because a boost converter cannot disconnect its output.
- **Unequal cells.** Two cells 0.3 V apart push about 1 A into each other when fitted. Fit a matched pair, within 0.1 V.
- **The light and the cap.** No light has been chosen. Its current and start-up surge, the seal where the cable passes through the cap, the cable's life, and keeping the light pointed forward on a screw cap are all open.
- **Moisture.** The button is sealed but the board is not. A wet path from its pad to ground could act as a press, so the board needs coating round SW1 and U5.
- **Left on.** Nothing on the board shows that it is on; only the light itself does.
- **Fit.** The two cells fit the tube on paper, with about 5 mm to spare. It has not been tried.

## Cost status

The board has not been quoted. JLCPCB lists the parts it would fit at about $10 a board (Dec 8, 2026 prices), of which the 12 V converter chip is $3.32 and the button's latch chip $3.14. A rough estimate, not a quote, puts 10 boards at about $41 each with the holder, duty, shipping and tax, without cells. The holder, cells, cable and the 12 V light are extra.
