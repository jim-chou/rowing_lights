<!--
The RowKraft design's section of "Boat Light Design Report.pdf". Edit this file, then run:
    python report/build.py --design RowKraft
The pictures are the boards' own renders and the schematics' pictures. The fuller notes are in ../README.md.
Supported Markdown: see report/mdconv.py.
-->

# RowKraft: the original bow light, reverse engineered

The c.2012 RowKraft Beacon's board, traced from six photographs of a real one and drawn on its measured 55 x 109 mm outline. It is a reference for the other designs, not a proposal: it shows what the original light does, with replacement parts chosen for corrosion resistance. It has three boards, two of them with several builds (one board, a different set of parts).

- **combined:** the original's USB-B socket and an unsealed lever switch. Its builds are the bow light, the stern light (white LEDs), and the bow light as JLCPCB delivers it.
- **combined_usbc:** the same circuit with holes for a USB-C socket as well. Each socket has its own diode into VBUS, so two chargers are never joined. Its builds are the USB-C bow (the base build), the USB-B bow, the sealed-switch bow (with solder terminals, or with molded leads), and the stern light.
- **combined_shortusbc (archived, a cost experiment; results in its ARCHIVE.md):** combined_usbc shortened to 55 x 99 mm (2026-12-17): the charger, the cell pads and the bottom LEDs moved up by 7 to 10 mm, the copper rerouted to suit. Same circuit and parts. Quoted bare and assembled (BOM and CPL as combined_usbc's, nine placement rows corrected); whether the cell and the enclosure still fit is not checked.

All three boards are laid out with JLCPCB fab files and have been quoted. **None has been built.**

## Pictures of the boards

The USB face carries the red LEDs and the USB socket; the battery face carries the green LEDs and the cell. The battery face is the view from the cell side.

**Bow light, combined (USB-B, lever switch):**

![USB face, combined bow](../combined/fab/render_usb_face.png) ![Battery face, combined bow](../combined/fab/render_battery_face.png)

**Bow light as JLCPCB delivers it, combined/fab/jlcpcb (before the cell, USB-B and the switch are fitted):**

![USB face, JLCPCB](../combined/fab/jlcpcb/render_usb_face.png) ![Battery face, JLCPCB](../combined/fab/jlcpcb/render_battery_face.png)

**Bow light, combined_usbc, through-hole build (USB-C):**

![USB face, combined_usbc through-hole](../combined_usbc/fab/render_usb_face.png) ![Battery face, combined_usbc through-hole](../combined_usbc/fab/render_battery_face.png)

**Bow light, combined_usbc, surface-mount build (the same board, USB-C, with the parts for the empty sockets J1 and J3 fitted too):**

![USB face, combined_usbc surface-mount](../combined_usbc/fab/smt/render_usb_face.png) ![Battery face, combined_usbc surface-mount](../combined_usbc/fab/smt/render_battery_face.png)

**combined_shortusbc (the USB-C board at 99 mm, parts as combined_usbc's bow build):**

![USB face, combined_shortusbc](../combined_shortusbc/fab/render_usb_face.png) ![Battery face, combined_shortusbc](../combined_shortusbc/fab/render_battery_face.png)

**USB-B build of combined_usbc (usbb), through-hole:**

![USB face, usbb through-hole](../combined_usbc/fab/usbb/render_usb_face.png) ![Battery face, usbb through-hole](../combined_usbc/fab/usbb/render_battery_face.png)

**USB-B build of combined_usbc (usbb), surface-mount:**

![USB face, usbb surface-mount](../combined_usbc/fab/smt/usbb/render_usb_face.png) ![Battery face, usbb surface-mount](../combined_usbc/fab/smt/usbb/render_battery_face.png)

The stern light (combined/fab/stern, combined_usbc/fab/stern) and the sealed-switch builds (combined_usbc/fab/sealed and sealed_leads) have no pictures of their own: the stern light differs from the bow builds only in its LEDs and their two resistors, the sealed-switch builds only in their switch, and the renders show the copper and silkscreen of the boards they share. The renders also show the pads of any socket a build leaves out (J2 and J3 on usbb, for instance), and on combined_usbc the empty pads of the other build's parts, because the copper stays on the board; the parts lists are what say which parts are fitted.

## Schematics

The schematic is drawn with net labels and is the source of truth: RowKraft.kicad_sch in each board's kicad/ folder. The second picture is the same circuit drawn with wires, generated from it by common/fab/wired.py, so the two can be checked against each other by eye. Each has its netlist in kicad/netlist.md.

**combined, the USB-B bow board.** Net labels (source), then wired (generated):

![combined, net labels](../combined/kicad/schematic.png)

![combined, wired](../combined/kicad/wired.png)

**combined_usbc, the USB-C board.** Net labels (source), then wired (generated):

![combined_usbc, net labels](../combined_usbc/kicad/schematic.png)

![combined_usbc, wired](../combined_usbc/kicad/wired.png)

## How it works

- **Charger:** an MCP73831 single-cell charger at 500 mA (its PROG resistor, 2.0 kohm, sets the current). Its yellow LED, D13, is on while charging and off when the cell is full.
- **LEDs:** six red on the USB face, six green on the battery face, each colour on one shared ballast resistor (33 ohm red and 47 ohm green on the bow build). The original's values were 15 and 27 ohm; the board uses the Cree LEDs chosen for their brightness. DigiKey does not stock the green one; its brighter bin, C5SMF-GJE-CX14Q7T2, is an alternative with 62 ohm in place of 47 (see the assembly section). If one LED fails as a short, its ballast has the full cell voltage across it: 0.37 W in 47 ohm and 0.53 W in 33 ohm. The USB-C board's surface-mount ballasts are therefore rated 0.5 W and 0.75 W since 2026-12-24 (0.25 W before).
- **Switch:** a lever switch on the battery face, pressed by the lid, in series with the LED rails. The combined_usbc board also has holes that take a sealed lever switch (the sealed build) and holes for a latching push button, which no build fits. The sealed_leads build is an alternative to the sealed one: the same switch with its leads molded in, so that no terminal is exposed at the switch. It costs $19.94 against $5.99, and its leads have only about 3.3 to 4.8 mm to turn at the tube wall, which is calculated and not tried. Neither sealed switch cures film on the silver contacts: the bow light's 87-93 mA is below the 160 mA the maker gives as a reference minimum.
- **USB-C:** each socket feeds VBUS through its own SS54 Schottky diode. Socket J2 has its CC pull-downs R5 and R6; the spare J3 has R7, R8 and R10. On the combined_usbc board every part other than the cell holder, switch, sockets, charger chip and the twelve red and green LEDs has two footprints on the same nets, one surface-mount and one through-hole (the second carries the first's number plus 100: D114 is an SB140 in DO-41 beside the SS54 at D14, R105 and R106 are axial 5.1k beside R5 and R6, C101 is an 0805 beside the radial C1, D113 an 0805 yellow LED for the 3 mm D13). A build fits one kind throughout: the lists in fab/ are the through-hole builds, those in fab/smt/ the surface-mount ones. The surface-mount bow build also fits the diodes and resistors of the two sockets it leaves empty (D16 for J1; D15, R7, R8 and R10 for J3), so either can be soldered in later. Its silkscreen has large PORT and STARBOARD labels and a BOW arrow on each face, since 2026-12-24.

## Runtime and cost

- **Runtime:** about 18.7 h on a full 1200 mAh cell (the YDL603450 chosen for every build; the same circuit on a 1000 mAh cell, the original light's size, runs about 15.6 h) at about 87 mA, modelled with the Cree LEDs and the 33 and 47 ohm resistors (sim/runtime_model.py, +/-15 %). The model is not a measurement.
- **Cost:** JLCPCB quotes are in each board's fab/quote.md. The combined board was quoted on 2026-12-24 at $123.16 for 10 assembled boards in its JLCPCB build. The USB-C board's surface-mount bow build, 30 parts a board with the parts of all three sockets, was quoted on 2026-12-24 at $142.39 for 10 assembled boards, before shipping, duty and tax. It was $141.91 on 2026-12-21, before the higher-power ballasts, and $145.90 the day before that, with dearer capacitors C101 and C102 and charge LED D113 and one more feeder. The earlier mixed parts list, 25 parts, was $136.96 on 2026-12-14; the difference is mostly five more feeder fees ($7.75), less $2.94 of manual assembly. Left without the twelve LEDs and their two resistors, which are then soldered in by hand, every part is on one side and one assembled board serves as a bow or a stern light: 10 boards were quoted on 2026-12-21 at $76.08 with Standard assembly and $43.71 with Economic, or $93.27 and $60.89 with the USB-B socket J1 and the spare USB-C socket J3 fitted too. Economic assembly with a white mask is offered only with leaded solder finish. A third list, quoted on 2026-12-23, leaves off only the six green LEDs, so JLCPCB also fits the red LEDs and both resistors on the same side with Economic assembly: $65.00 for 10 boards ($65.45 on 2026-12-24 with the higher-power ballasts), which become bow lights once the green LEDs are soldered in by hand. Bare boards (JLCONE, 2026-12-17): the 99 mm combined_shortusbc is $3.20 for 5 and $6.30 for 10, against $8.10 and $11.20 for the 109 mm combined_usbc, because a board within 100 x 100 mm gets JLCPCB's special offer and no $4.00 engineering fee; shipping is $24.82 either way. Quoted again on 2026-12-24, before and after the tracks were rounded, 10 bare combined_usbc boards are still $11.20 ($9.80 with leaded solder finish); a solder paste stencil for the USB face adds $7.22, and $4.92 to UPS shipping when ordered as a 100 x 150 mm sheet. Assembled (JLCONE, 2026-12-17, Standard PCBA, both sides, 24 hours, no shipping): the 99 mm board is $111.89 for 5 and $130.25 for 10, the 109 mm combined_usbc, with the earlier mixed list, $117.69 and $136.85; the assembly price is the same, the whole difference is the bare board. The hand-fitted USB-B socket and the switch are extra, and so is the cell: YDL Battery YDL603450, 1200 mAh, $2.10 at 10 before duty and freight from China. Its low-voltage cutoff, which the board relies on, is still to be confirmed with the seller.

## How sure the design is

- **Board outline and part positions:** good to about half a millimetre, from photographs rectified to the measured outline.
- **Charger, LEDs and resistors:** good; read from the colour bands and pad pairs of the original.
- **Switch and its mounting:** good as to its fitting, probable as to the throw used.
- **Copper:** the tracks were copied from a predecessor board whose copper shows; those under the cell and the LED bodies are inferred. On the USB-C board the corners of the long and wide tracks were rounded on 2026-12-24; the combined board keeps the copied tracks.

The fuller notes, the review of the design and the parts sources are in designs/RowKraft/README.md and designs/RowKraft/review/.

<!-- include: assembly.md -->
