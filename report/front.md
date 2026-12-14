<!--
Front matter of "Boat Light Design Report.pdf": title, contents and overview. Build with
    python report/build.py                  (recompile from each design's last built section)
    python report/build.py --design NAME    (rebuild that design's section first)
{{date}} becomes the build date. "designs" below is replaced by the list of designs and "overview
table" by the comparison table, both written from each design's designs/<design>/report/build/summary.json
(see the summary() function in that design's build_section.py). The hand-written text here should carry no figures, so it does not go
stale when a design changes. Markdown as in report/mdconv.py; # here is the title, then # Overview.
-->

# Boat Light Design Report

{{date}} · Jim Chou

**Warning: none of these designs has been manufactured or tested.** Every board, schematic, simulation and cost figure in this report is unverified. Do not build or use them as they are: no board here has been made, powered up or tried in a boat.

This project is for designing navigation and stern lights for rowing shells.

The best light of this kind that I know of is the [RowKraft Beacon](https://rowkraft.com/the-kraftlight-beacon/); its [replacement parts page](https://rowkraft.com/shop/beacon-replacement-parts/) has pictures of the boards. This project started as an attempt to recreate it with two changes, to the parts that fail most often: a USB-C socket in place of its USB-B socket, and a switch with an IP rating against water in place of its unsealed one. It grew from there, with Claude's help, into new boards that try to meet more of ABYC C-5 (accepted by the US Coast Guard) and ISO 19009 but still fit the Beacon's enclosure, with their own LED drivers, chargers and batteries. (The simplest solution for this is to attach a 12V USCG-approved light to the top and put a 2P 18650 board with boost converter in the enclosure, and I built one manually, but that requires compromising the enclosure to route the light wires through).

RowKraft's replacement boards are the cost comparison throughout.

Two more boards are drawn and quoted but are not costed in this report: the RowKraft board redrawn from photographs, with a USB-C version, and updatedSimple, the RowKraft circuit on a protected 18650 cell with twice the LEDs. Their quotes and costs per board are in their own notes (designs/RowKraft/README.md and designs/updatedSimple/README.md in the project's repository) and in their review summaries.

This report covers the 18650 cell design: its design, visibility, runtime and cost, with renders of the light in its tube and on a racing eight at night. The preliminary design it was developed from is kept at the end as an archival appendix. The preliminary design was made only to test AI tools. It is archived: no work has been done on it after Dec 14, 2026, and none is planned.

The designs were also reviewed by several AI models. The [Shared Review Summary](https://github.com/jim-chou/rowing_lights/blob/main/common/Shared%20Review%20Summary.pdf) (common/Shared Review Summary.pdf in the project's repository) covers the findings that apply to every design, and its section [How each AI model did on reviews](https://github.com/jim-chou/rowing_lights/blob/main/common/SharedReviewSummary.md#how-each-ai-model-did-on-reviews) compares the models' results.

**Human and AI changes.** Of the 46 major changes on the timeline, 24 were the human's ideas, 3 were the AI's and 19 were joint. The split is a judgement made from the messages. Jim started all four boards, and Jim's changes include the white stern light, the 4 mm edge rule, and the club name and QR codes. All three AI changes followed AI reviews: the battery cut-off, two more red LEDs and three fault fixes. In several joint changes Jim named a need and the AI found the part or circuit, as on the bow-or-stern board. Both undone changes were Jim's ideas. The one replaced change was joint: the fourth board's 1.35 A charger, which Jim replaced with a TP4056 at 1 A. The layout was turned round after an outside AI review found red and green on the wrong sides. (Analysis by Claude Fable 5.2, from the [AI-Human Review](https://github.com/jim-chou/rowing_lights/blob/main/common/AI-Human%20Review.pdf), common/AI-Human Review.pdf, which has the timeline, and from the sessions' messages and records.)

**Contents**

[TOC]

# Overview

This is the design the report covers, a board that fits the Beacon's enclosure. The archived preliminary design is in the [appendix](#preliminary-appendix-preliminary-design-archived).

<!-- designs -->

**How it differs from the preliminary design.** Both designs use the same board outline, the same tube and the same TPS61165 boost drivers, so their LED currents stay constant as the battery runs down. The 18650 design swaps the preliminary design's LiPo pouch for a larger replaceable cell in a holder, which brings its own cell protection and reverse-cell handling, and a faster switching charger. It spends most of the larger cell on brightness: its sidelights are sized for 2 nm on eights and its stern light is brighter, so its runtimes come out shorter than the preliminary design's rather than longer. Its brightness figures also use a more pessimistic basis (the worst tube wall considered, red LEDs taken warm), so the two designs' intensities are not directly comparable. Both are priced from JLCPCB quotes for their combined boards; the nav and stern boards of each are estimates worked out from those quotes.

**What is not known for either design.** The tube wall has not been measured, and it decides whether the sidelights reach 2 nm dead ahead. No board has been built, so the runtimes and intensities are estimates from simulation and models, to be checked on the bench.

**Main figures.** The section that follows explains them. The preliminary design's figures are in its appendix.

<!-- overview table -->
