<!--
Front matter of "Boat Light Design Report.pdf": title, contents and overview. Build with
    python report/build.py                  (recompile from each design's last built section)
    python report/build.py --design NAME    (rebuild that design's section first)
{{date}} becomes the build date. "designs" below is replaced by the list of designs and "overview
table" by the comparison table, both written from each design's designs/<design>/report/build/summary.json
(see the summary() function in that design's build_section.py). "jlcpcb cost table" and "after
delivery table" are replaced by the costs per board and what each still needs, and the two "one-sided"
marks by the same for boards with one face assembled, from report/cost_model.py and report/jlcpcb_costs.json.
"brightness" is replaced by the renders, chart and table of the brightness comparison, from each design's renders. The hand-written text here should carry no figures, so it does not go
stale when a design changes. Markdown as in report/mdconv.py; # here is the title, then # Overview.
-->

# Boat Light Design Report

{{date}} · Jim Chou

**Warning: none of these designs has been manufactured or tested.** Every board, schematic, simulation and cost figure in this report is unverified. Do not build or use them as they are: no board here has been made, powered up or tried in a boat.

This project is for designing navigation and stern lights for rowing shells.

The best light of this kind that I know of is the [RowKraft Beacon](https://rowkraft.com/the-kraftlight-beacon/); its [replacement parts page](https://rowkraft.com/shop/beacon-replacement-parts/) has pictures of the boards. This project started as an attempt to recreate it with two changes, to the parts that fail most often: a USB-C socket in place of its USB-B socket, and a switch with an IP rating against water in place of its unsealed one. It grew from there, with Claude's help, into new boards that try to meet more of ABYC C-5 (accepted by the US Coast Guard) and ISO 19009 but still fit the Beacon's enclosure, with their own LED drivers, chargers and batteries. (The simplest solution for this is to attach a 12V USCG-approved light to the top and put a 2P 18650 board with boost converter in the enclosure, and I built one manually, but that requires compromising the enclosure to route the light wires through).

RowKraft's replacement boards are the cost comparison throughout.

One more design is a reference: the RowKraft Beacon's own board, redrawn from photographs, with a USB-C version. Its section shows the pictures and schematics of its boards, their builds and their JLCPCB quotes; more on the costs is in its own notes (designs/RowKraft/README.md in the project's repository).

This report covers two current designs, two archived ones and one reference. The current two are complete lights: the 18650 cell design, with its own LED drivers and controls, and updatedSimple, the RowKraft circuit on a protected 18650 cell with twice the LEDs. Each has a section on design, visibility, runtime and cost, with renders of the light in its tube and on a racing eight at night. The preliminary design, from which the 18650 cell design was developed, was made only to test AI tools, and no work has been done on it after Dec 14, 2026. The other archived design, powerOnly, has no LEDs: it is a 12 V supply for a bought bow light on the tube's cap, and no work has been done on it after Dec 24, 2026. Both are kept at the end as archival appendices, and no more work on them is planned.

The designs were also reviewed by several AI models. The [Shared Review Summary](https://github.com/jim-chou/rowing_lights/blob/main/common/Shared%20Review%20Summary.pdf) (common/Shared Review Summary.pdf in the project's repository) covers the findings that apply to every design, and its section [How each AI model did on reviews](https://github.com/jim-chou/rowing_lights/blob/main/common/SharedReviewSummary.md#how-each-ai-model-did-on-reviews) compares the models' results.

**Human and AI changes.** Of the 75 major changes, 37 were Jim's ideas, 5 were the AI's and 33 were joint. The split is a judgement from the messages and records. Jim started all four later boards and archived the first. His changes include the 4 mm edge rule, the QR codes and the through-hole and surface-mount builds on one RowKraft board. All five AI changes followed AI reviews: the battery cut-off, two more red LEDs, three fault fixes, the fourth board's flat fuse and smaller green resistors, and the fixes from the final Gemini review. In several joint changes Jim set the need and the AI chose the form: on powerOnly, Jim asked for a button that faces up, and Claude paired a sealed momentary one with a latch circuit. Others fixed faults an outside AI review found: the turned-round layout and one diode per USB socket. All three changes marked undone were Jim's ideas. (Analysis by Claude Fable 5.2, from the [AI-Human Review](https://github.com/jim-chou/rowing_lights/blob/main/common/AI-Human%20Review.pdf), common/AI-Human Review.pdf, which has the timeline, and from the sessions' messages and records.)

**Contents**

[TOC]

# Overview

These are the two current designs and the RowKraft reference. All use boards that fit the Beacon's enclosure. The archived designs are in the appendices: [powerOnly](#powerOnly-appendix-poweronly-a-12-v-supply-archived) and the [preliminary design](#preliminary-appendix-preliminary-design-archived).

<!-- designs -->

**How the two lights differ.** Both run from one 18650 cell in a holder, on a board of the same outline. The 18650 cell design has boost drivers that hold the LED currents constant, so it stays as bright at the end of an outing as at the start, and its sidelights are sized for 2 nm on eights. updatedSimple has only a resistor for each bank of LEDs: fewer kinds of part and less to go wrong, but it dims steadily as the cell runs down, and by the render model neither sidelight holds the 2 nm level until the cell is empty, the green one for only about half of the charge. The brightness figures in the two designs' own sections rest on different models, so compare the lights by [How bright each design is](#front-how-bright-each-design-is) instead, which puts them all through one. Both are cheaper per boat than RowKraft's pair of boards once enough boats are ordered together; the cost tables in each section show where.

**How the 18650 cell design differs from the preliminary design.** Both use the same board outline, the same tube and the same TPS61165 boost drivers, so their LED currents stay constant as the battery runs down. The 18650 design swaps the preliminary design's LiPo pouch for a larger replaceable cell in a holder, which brings its own cell protection and reverse-cell handling, and a faster switching charger. It spends most of the larger cell on brightness: its sidelights are sized for 2 nm on eights and its stern light is brighter, so its runtimes come out shorter than the preliminary design's rather than longer. Its brightness figures also use a more pessimistic basis (the worst tube wall considered, red LEDs taken warm), so the two designs' intensities are not directly comparable. Both are priced from JLCPCB quotes for their combined boards; the nav and stern boards of each are estimates worked out from those quotes.

**What is not known for any of the designs.** The tube wall has not been measured, and it decides whether the sidelights reach 2 nm dead ahead. No board has been built, so the runtimes and intensities are estimates from simulation and models, to be checked on the bench.

**Main figures.** The sections that follow explain them. The archived designs' figures are in their appendices.

<!-- overview table -->

## How bright each design is

The same render model draws every light here: the same tube, the same wall, the same camera and the same exposure, so a picture that looks brighter is brighter. The archived designs are left out.

<!-- brightness -->

**Why they differ.** The two new designs carry more LEDs or stronger ones, run them harder from a much larger cell, and put them all on the edge that faces the way the light has to be seen. RowKraft's board drives six LEDs of each colour gently from a small cell and stands them along both long edges, so its light goes backward as strongly as forward, and it runs far longer. Its stern light also looks greyer in the pictures because its LEDs are a cooler white.

**What this comparison can and cannot tell.** It ranks the designs. It does not show that any of them reaches 2 nm: the wall has not been measured, and a wall that passes more or scatters less changes every figure. The model is simple, and the LED grades are not taken alike: the 18650 cell design's red LEDs are taken at their dimmest grade, the other designs' at the middle of theirs. RowKraft's light is worked out from its LEDs' datasheets, their oval beam included, not measured on a Beacon, and its fading is modelled only for the bow light, on a slightly smaller cell than it has now. The 18650 cell design's own section assumes a different wall and warm LEDs, and gives lower figures.

## What each board costs from JLCPCB

Each row is one board design, ordered on its own from JLCPCB. The first table is for boards with both faces assembled. JLCPCB's cheaper Economic assembly fits one face only; the boards quoted that way are in a table of their own below.

**Nothing has been ordered.** On Dec 24, 2026 the JLCPCB cart held four orders of 10 boards each: the 18650 combined board with both faces assembled, the bow/stern board with its USB face assembled, the RowKraft USB-C board with its green LEDs left off, and the RowKraft USB-C board bare, with a stencil.

- **Landed** is everything paid to get the boards to Austin: JLCPCB's price, shipping, duty, customs brokerage and sales tax. It leaves out the battery and the parts fitted by hand, which are in the second table.
- **JLCPCB's price** is for 10 boards, before shipping, duty and tax.
- **Per board without fees** is the bare board, its parts and the per-board assembly charges, at the 10-board price.
- **Setup, assembly and parts** are most of JLCPCB's price for 10 boards; the rest of it is the bare boards. The first figure is for all 10 boards together; the one in brackets is per board.
- **Setup** is paid once per order, whatever its size: setup, stencils, any fixture and the feeder-loading fees. **Assembly** is the charges that grow with the number of boards: soldering, manual assembly and packaging.

<!-- jlcpcb cost table -->

### What each board needs after delivery

Parts and prices are for one board, at the price when buying for 10, before shipping and tax.

<!-- after delivery table -->

### Cheaper: one face assembled, the rest by hand

Here JLCPCB fits the parts of one face, and those of the other face are soldered on after delivery. The columns are the same as above. Economic assembly takes at most 30 boards an order, and with white solder mask these were quoted with a leaded finish.

<!-- one-sided cost table -->

These boards also need everything the table under "What each board needs after delivery" lists for the same board, and then:

<!-- one-sided after delivery table -->

The RowKraft board is for a bow light only. The RowKraft USB-B board and the through-hole bow light have not been quoted with one face assembled.

### How firm the costs are

Only JLCPCB's prices for 10 boards are quoted, on Dec 24, 2026 for every fully assembled board. The other figures are estimates from the cost model (assumptions in the 18650 cell design's section), with a brokerage allowance that may not be charged. The 18650 board's row uses the bare-board price of its quote; the cost tables in its own section use a slightly lower one. Conformal coating and the Beacon enclosure are not included.
