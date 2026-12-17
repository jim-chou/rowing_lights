<!--
Front matter of "Boat Light Design Report.pdf": title, contents and overview. Build with
    python report/build.py                  (recompile from each design's last built section)
    python report/build.py --design NAME    (rebuild that design's section first)
{{date}} becomes the build date. "designs" below is replaced by the list of designs and "overview
table" by the comparison table, both written from each design's designs/<design>/report/build/summary.json
(see the summary() function in that design's build_section.py). "jlcpcb cost table" and "after
delivery table" are replaced by the costs per board and what each still needs, from report/cost_model.py and report/jlcpcb_costs.json. The hand-written text here should carry no figures, so it does not go
stale when a design changes. Markdown as in report/mdconv.py; # here is the title, then # Overview.
-->

# Boat Light Design Report

{{date}} · Jim Chou

**Warning: none of these designs has been manufactured or tested.** Every board, schematic, simulation and cost figure in this report is unverified. Do not build or use them as they are: no board here has been made, powered up or tried in a boat.

This project is for designing navigation and stern lights for rowing shells.

The best light of this kind that I know of is the [RowKraft Beacon](https://rowkraft.com/the-kraftlight-beacon/); its [replacement parts page](https://rowkraft.com/shop/beacon-replacement-parts/) has pictures of the boards. This project started as an attempt to recreate it with two changes, to the parts that fail most often: a USB-C socket in place of its USB-B socket, and a switch with an IP rating against water in place of its unsealed one. It grew from there, with Claude's help, into new boards that try to meet more of ABYC C-5 (accepted by the US Coast Guard) and ISO 19009 but still fit the Beacon's enclosure, with their own LED drivers, chargers and batteries. (The simplest solution for this is to attach a 12V USCG-approved light to the top and put a 2P 18650 board with boost converter in the enclosure, and I built one manually, but that requires compromising the enclosure to route the light wires through).

RowKraft's replacement boards are the cost comparison throughout.

One more design is a reference: the RowKraft Beacon's own board, redrawn from photographs, with a USB-C version. Its section shows the pictures and schematics of both boards and their builds. Its quotes and costs per board are in its own notes (designs/RowKraft/README.md in the project's repository) and in its review summary.

This report covers four designs and one reference. Two are complete lights: the 18650 cell design, with its own LED drivers and controls, and updatedSimple, the RowKraft circuit on a protected 18650 cell with twice the LEDs. The third, powerOnly, has no LEDs: it is a 12 V supply for a bought bow light on the tube's cap. The two lights each have a section on design, visibility, runtime and cost, with renders of the light in its tube and on a racing eight at night. The preliminary design, from which the 18650 cell design was developed, is kept at the end as an archival appendix. The preliminary design was made only to test AI tools. It is archived: no work has been done on it after Dec 14, 2026, and none is planned.

The designs were also reviewed by several AI models. The [Shared Review Summary](https://github.com/jim-chou/rowing_lights/blob/main/common/Shared%20Review%20Summary.pdf) (common/Shared Review Summary.pdf in the project's repository) covers the findings that apply to every design, and its section [How each AI model did on reviews](https://github.com/jim-chou/rowing_lights/blob/main/common/SharedReviewSummary.md#how-each-ai-model-did-on-reviews) compares the models' results.

**Human and AI changes.** Of the 60 major changes, 29 were Jim's ideas, 4 were the AI's and 27 were joint. The split is a judgement from the messages and records. Jim started all four later boards and archived the first. Jim's changes include the 4 mm edge rule, the QR codes and the sealed IP67 switch in the US parts list. All four AI changes followed AI reviews: the battery cut-off, two more red LEDs, three fault fixes, and the fourth board's flat fuse and smaller green resistors. In several joint changes Jim set the need and the AI chose the form. On the fifth board, powerOnly, Jim asked for a button that faces up, and Claude paired a sealed momentary one with a latch circuit; Jim then asked for a power-bank circuit with a USB PD chip, and Claude chose the chips and the output switch. Others fixed faults an outside AI review found: the turned-round layout and one diode per USB socket. Both changes marked undone were Jim's ideas. (Analysis by Claude Fable 5.2, from the [AI-Human Review](https://github.com/jim-chou/rowing_lights/blob/main/common/AI-Human%20Review.pdf), common/AI-Human Review.pdf, which has the timeline, and from the sessions' messages and records.)

**Contents**

[TOC]

# Overview

These are the three designs the report covers. All use boards that fit the Beacon's enclosure. The archived preliminary design is in the [appendix](#preliminary-appendix-preliminary-design-archived).

<!-- designs -->

**How the two lights differ.** Both run from one 18650 cell in a holder, on a board of the same outline. The 18650 cell design has boost drivers that hold the LED currents constant, so it stays as bright at the end of an outing as at the start, and its sidelights are sized for 2 nm on eights. updatedSimple has only a resistor for each bank of LEDs: fewer kinds of part and less to go wrong, but it dims steadily as the cell runs down, and by the render model its red side does not hold the 2 nm level. Its light through the tube has had no study of its own, so the two designs' brightness figures are not comparable. Both are cheaper per boat than RowKraft's pair of boards once enough boats are ordered together; the cost tables in each section show where.

**How the 18650 cell design differs from the preliminary design.** Both use the same board outline, the same tube and the same TPS61165 boost drivers, so their LED currents stay constant as the battery runs down. The 18650 design swaps the preliminary design's LiPo pouch for a larger replaceable cell in a holder, which brings its own cell protection and reverse-cell handling, and a faster switching charger. It spends most of the larger cell on brightness: its sidelights are sized for 2 nm on eights and its stern light is brighter, so its runtimes come out shorter than the preliminary design's rather than longer. Its brightness figures also use a more pessimistic basis (the worst tube wall considered, red LEDs taken warm), so the two designs' intensities are not directly comparable. Both are priced from JLCPCB quotes for their combined boards; the nav and stern boards of each are estimates worked out from those quotes.

**What is not known for any of the designs.** The tube wall has not been measured, and it decides whether the sidelights reach 2 nm dead ahead. No board has been built, so the runtimes and intensities are estimates from simulation and models, to be checked on the bench.

**Main figures.** The sections that follow explain them. The preliminary design's figures are in its appendix.

<!-- overview table -->

## What each board costs from JLCPCB

Each row is one board design, ordered on its own from JLCPCB, parts fitted. None has been ordered.

- **Landed** is everything paid to get the boards to Austin: JLCPCB's price, shipping, duty, customs brokerage and sales tax. It leaves out the battery and the parts fitted by hand, which are in the second table.
- **Per board without fees** is the bare board, its parts and the per-board assembly charges, at the 10-board price.
- **Setup** is what an order costs once, whatever its size: setup, stencils, any fixture and the feeder-loading fees. **Assembly** is the charges that grow with the number of boards: soldering, manual assembly and packaging. Setup, assembly, parts and bare boards add up to JLCPCB's price before shipping.

<!-- jlcpcb cost table -->

**How firm these are.** Only the 10-board prices before shipping come from JLCPCB quotes. The 5- and 20-board figures, and all shipping, duty, brokerage and tax, are estimates from the cost model, on the assumptions in the 18650 cell design's section. There is an allowance for brokerage, which may not be charged when JLCPCB collects the duty itself. The 18650 board's row also adds two resistors chosen after its quote, and takes a slightly lower bare-board price than that quote. Conformal coating is not included for any board. Every board goes in a Beacon enclosure, which is not priced.

### What each board needs after delivery

Prices are before shipping and tax, when buying for 10 boards.

<!-- after delivery table -->
