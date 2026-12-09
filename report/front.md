<!--
Front matter of "Boat Light Design Report.pdf": title, contents and overview. Build with
    python report/build.py                  (recompile from each design's last built section)
    python report/build.py --design NAME    (rebuild that design's section first)
{{date}} becomes the build date. "overview" below is replaced by the table and paragraphs written
from each design's designs/<design>/report/build/summary.json (see the summary() function in that
design's build_section.py). The hand-written text here should carry no figures, so it does not go
stale when a design changes. Markdown as in report/mdconv.py; # here is the title, then # Overview.
-->

# Boat Light Design Report

{{date}} · Jim

Navigation and stern lights for rowing shells: one light board in a white translucent tube, used as the nav light (red and green) on the bow and as the stern light (white). This report covers each design of the light that is being worked on. The overview compares them; each design then has its own major section with its design, visibility, runtime and cost, and appendices with renders of the light in its tube and of two lights on a racing eight at night.

Each design's section is built from that design's own files, and the overview from what those builds report, so a figure that changes in a design's files changes here when its section is rebuilt.

**Contents**

[TOC]

# Overview

<!-- overview -->

**How they differ.** Both designs use the same board outline, the same tube and the same TPS61165 boost drivers, so their LED currents stay constant as the battery runs down. The 18650 design swaps the LiPo pouch for a larger replaceable cell in a holder, which brings its own cell protection and reverse-cell handling, and a faster switching charger. It spends most of the larger cell on brightness: its sidelights are sized for 2 nm on eights and its stern light is brighter, so its runtimes come out shorter than the preliminary design's rather than longer. Its brightness figures also use a more pessimistic basis (the worst tube wall considered, red LEDs taken warm), so the two designs' intensities are not directly comparable. The preliminary design is the only one priced so far.

**What is not known for either design.** The tube wall has not been measured, and it decides whether the sidelights reach 2 nm dead ahead. No board has been built, so the runtimes and intensities are estimates from simulation and models, to be checked on the bench.
