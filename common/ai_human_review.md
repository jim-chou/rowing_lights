---
doc: ai-human-review
scope: common
updated: 2026-12-26
human_version: "AI-Human Review.pdf"
generator: "python report/review_summary.py"
---

# AI-Human Review

107 sessions, Dec 5, 9:11 am to Dec 25, 4:35 pm, 2026

How Jim and the AI (Claude) worked together on the boat light boards: the major design changes, who waited for whom, and what the messages were for. Over the 20 days the AI worked a little less than it waited.

| What | Amount |
| --- | --- |
| AI working, Jim possibly waiting | 103.8 h |
| AI waiting, in gaps under 2 hours | 105.0 h |
| Longer breaks (49) | 278.5 h |
| Typical AI turn / typical reply time | 43 s / 52 s |
| Messages from Jim / AI turns | about 1,802 / 1,899 |

**Contents**

[TOC]

## Major design changes

Dates and times are when each change was saved to the project.

**Idea** says where each change came from: Human means Jim specified it, AI means an AI review raised it and Jim approved it, and Joint means one side set the need or found the fault and the other chose the form. Fable 5.2 (and, for some rows added from Dec 17 to 19, Claude Sonnet 5.5) sorted them from the messages and records: 37 human, 5 AI, 33 joint. It is a judgement, and a few could go either way.

### First board (preliminary design)

| When | Change | Idea | Notes |
| --- | --- | --- | --- |
| Dec 5 | **Board narrowed to 55 mm** | Human | The charger, USB socket and switch were swapped for parts JLCPCB stocks. |
| Dec 6, 7:34 am | **White stern light added** | Human | One board now does both jobs: red and green for the bow, or white for the stern, chosen by a switch. |
| Dec 6, 3:03 pm | **Reversed-battery protection** | Human | A cell put in backwards does no harm and lights a warning LED. |
| Dec 6, 3:35 pm | **New red LEDs** | Joint | Six cheaper LEDs replace three, chosen to reach the 2 nautical mile brightness target. |
| Dec 6, 6:07 pm | **Sealed button for the mode** | Joint | An IP67 push button and a small memory chip replace the slide switch. |
| Dec 6, 11:50 pm | **One button for everything** (undone) | Human | Undone four minutes later, back to separate power and mode buttons. |
| Dec 7, 7:35 am | **Sealed power button** | Human | The same sealed button now turns the light on and off, replacing the microswitch. |
| Dec 7, 9:09 am | **Third USB-C socket** (undone) | Human | Removed the same night, at 11:22 pm, leaving two. |
| Dec 7, 10:06 pm | **3.0 V battery cut-off** | AI | The light turns itself off before the cell is drained too far. |
| Dec 7, 11:18 pm | **Parts kept 4 mm off the long edges** | Human | This became a standing rule for both boards. |
| Dec 8, 10:19 am | **LEDs moved toward the front edge** | Joint | Calculated to be up to about 40% brighter dead ahead for red and 25% for green. |
| Dec 8, 1:40 pm | **Two more red LEDs** | AI | Eight red LEDs, run more gently at 40 mA, after the design review. |
| Dec 14, 8:45 am | **Design archived** | Human | It was only a test of the AI tools: no further work except removing copyrighted material. Its report section is now an appendix. |

### Second board (18650 cell)

| When | Change | Idea | Notes |
| --- | --- | --- | --- |
| Dec 8, 2:56 pm | **New design around an 18650 cell** | Human | Started from an empty board, with a cell holder on the board. |
| Dec 8, 9:21 pm | **Simpler protection, new LED drive** | Joint | One protection chip replaces two. Red goes from 16 LEDs to 12 stronger ones, so if one of the two strings fails the other isn't overloaded. |
| Dec 8, 9:36 pm | **Faster charger** | Joint | A 1.5 A switching charger replaces the TP4056. It stops when the cell is too cold or too hot. |
| Dec 8, 10:55 pm | **Brighter stern light** | Human | White raised to 129 mA for about 6 hours of runtime. Lowered to 117 mA on Dec 9 and 105 mA on Dec 10. |
| Dec 9, 9:52 am | **Board fully wired** | Joint | First JLCPCB quote the same morning: $278.52 for 10 boards. |
| Dec 9, 3:14 pm | **Electrical noise damped** | Joint | Small filters added to both LED drivers, and part numbers merged to cut fees. |
| Dec 9, 11:06 pm | **Three faults fixed after review** | AI | A reversed cell with USB plugged in, charging in the cold, and the light going out when the cell contact bounces. |
| Dec 10, 2:48 pm | **8 hour jumper, and a jumper for the mode** | Human | The first dims the lights for about 8.4 hours instead of 4.7 (calculated). The second replaces the mode button and its chip. Red and green now look equally bright. Quote: $261.90. |
| Dec 10, 10:30 pm | **Gold-contact USB-C sockets, flush with the edge** | Joint | Quote rises to $279.61. |
| Dec 11, 7:18 am | **Layout turned round** | Joint | An outside AI review found that with the USB-C end up and the LEDs facing the bow, red and green were on the wrong sides. The LEDs moved to the other edge, with a BOW arrow on both faces. |
| Dec 11, morning | **Port side laid out again** | Joint | Shorter supply wiring, 302 vias instead of 325, and clear space around the labels. Not yet quoted. |
| Dec 11, 11:37 am | **Corners of the wide tracks rounded** | Human | 145 corners became curves, for looks. The copper's resistance barely changed. |
| Dec 12, 12:59 pm | **Rounded board corners, fiducials moved in** | Human | Corners rounded to match the RowKraft board; the fiducials moved to clear spaces further from the edges, with no rerouting. |
| Dec 13, 12:56 am | **Models on the measured tube** | Human | Jim measured RowKraft's tube (56.3 mm inside) and photographed the lit boards in it. The models now use it; heat and brightness moved by 2% or less. A Fable review found the LED choices stand. |
| Dec 18, 11:23 pm | **Tape on the clear tube** | Human | Jim had the two unmet light-sector requirements (DO-1, DO-16) accepted as not met and asked for the width of opaque tape that would meet them on a clear tube; the tape notes were then corrected so they say which causes are only probable. |

### Third board (RowKraft, reverse-engineered)

| When | Change | Idea | Notes |
| --- | --- | --- | --- |
| Dec 12, 10:35 am | **RowKraft board added** | Human | Redrawn from photos of the RowKraft Beacon and Water Buffalo boards. Moved to KiCad 10 at 12:59 pm with the original's traces kept. |
| Dec 12, 1:07 pm | **Branding replaced by a provenance note** | Human | The RowKraft and copyright labels came off the silkscreen. |
| Dec 12, 1:15 pm | **White board, first JLCPCB quote** | Human | |
| Dec 12, 2:34 pm | **Cree red LEDs** | Joint | The AI set out the case for a red LED change; Jim chose the Cree. |
| Dec 12, 3:44 pm | **Tighter-bin Cree green LED** | Joint | Jim asked for a better-matched red and green; Fable picked the part. |
| Dec 12, 4:58 pm | **Stern light build** | Human | Same board with all twelve LEDs white. |
| Dec 12, 5:09 pm | **Builds and board variants** | Joint | Jim asked how to hold small variations; Fable's layout of builds and variants was adopted. |
| Dec 12, 7:05 pm | **USB-B or USB-C on one board, sealed switch option** | Human | |
| Dec 12, 8:57 pm | **Switch model matched to the photos, push-button holes** | Joint | The AI found the alternative switches; Jim chose which the board should take. |
| Dec 12, 10:18 pm | **Six-pin USB-C socket for hand soldering** | Joint | Jim set the needs (hand soldering, firm, corrosion-resistant); the AI and Fable found the GCT part. |
| Dec 12, 10:46 pm | **Spare USB-C socket, labelled traces** | Human | |
| Dec 13, 6:42 am | **3 mm charge LED between the sockets** | Human | |
| Dec 14, 10:29 am | **One diode per USB socket** | Joint | An outside AI review found that two chargers plugged in at once would be joined, and suggested a note to fit only one. Jim asked for a fix instead, for two or three chargers (the third on the USB-B socket); each socket now feeds the board through its own Schottky diode. Quote: $136.96 for 10. |
| Dec 16, 9:35 pm | **Pads for a 3 W white stern LED** (undone) | Human | Jim asked for unfitted pads for a Chanzon LED on the USB-C board. Undone at Jim's request 29 minutes later, at 10:04 pm. |
| Dec 17, 4:36 pm | **Shortened USB-C board (shortusbc)** (archived) | Human | Jim asked for the RowKraft USB-C board cut to 99 mm, mostly by moving parts up from the bottom, and priced bare and assembled against the full-length board. Archived at 7:36 pm as a cost experiment, with its results in its archive. |
| Dec 18, 10:31 am | **Fixes from the final Gemini review** | AI | The final ag-c review of the USB-C board led to D14, R5 and R6 moved clear of SW1's nut, a 0.5 W R1, SW2's pads taken off their nets, and port and starboard marks. Fable then checked the final reviews of all three designs. |
| Dec 19, 11:21 pm | **Surface-mount LED alternative D113** | Joint | After a subagent search for surface-mount LEDs, Jim chose to add only D113; its rotation was confirmed against JLCPCB's footprint at 11:58 pm. |
| Dec 19, 11:45 pm | **Through-hole and surface-mount builds in parallel** | Human | Jim asked for the RowKraft USB-C board to carry traces for both builds, keeping BT1, the switch and the USB sockets and giving every other part both footprints. Haiku subagents found the through-hole parts first. Separate render sets for the two builds. |
| Dec 19, 11:54 pm | **JLCPCB files for the surface-mount build** | Human | Jim asked for the files with every part needed if all USB sockets were fitted. |
| Dec 20, 7:29 am | **Cheaper surface-mount parts, builds without the LEDs** | Joint | Jim asked for a review of the surface-mount build to cut parts and cost. Four parts became JLCPCB Basic parts, and parts lists without the LEDs were added, with and without J1 and J3, both quoted at 7:42 am: from $43.71 for 10 boards (Economic, without J1 and J3). |

### Fourth board (updatedSimple)

| When | Change | Idea | Notes |
| --- | --- | --- | --- |
| Dec 13, 6:38 am | **RowKraft circuit on a protected 18650** | Human | RowKraft's switch and sockets with the d18650's cell, 12 red and 12 green LEDs for an 8 hour runtime, and a surface-mount variant to compare costs. |
| Dec 13, 2:08 pm | **Faster charger, 1.35 A** (replaced) | Joint | Jim asked for the cell maker's recommended charge current or 80% of its limit. RowKraft's charger stops at 0.5 A, so the AI swapped in a switching charger: a full charge in about 3 hours instead of 8. Quote: $144.93 for 10 through-hole boards. |
| Dec 13, 3:35 pm | **TP4056 charger at 1 A** | Human | Jim asked for fewer extra parts; the TP4056 runs at 1 A with a hole for hand soldering its pad, on both boards. |
| Dec 13, 4:27 pm | **LEDs on the bow edge, cell off-centre** | Human | As on the 18650 board, so red and green face the right sides. |
| Dec 13, 7:04 pm | **Surface-mount board: new LEDs, 4-hour and 8-hour modes** | Joint | Jim asked for a brighter 4-hour mode; the AI found the OSRAM red and a 2835 green, chosen by jumpers. |
| Dec 13, 7:10 pm to 10:52 pm | **Labels, club name and QR codes** | Human | "Designed for: Austin Rowing Club", side and bow labels, a licence note, a warning to use a protected cell, and QR codes for the repository and for the commit the board was made from, filled in by `fab_outputs.py`. The same labels went onto the 18650 board at 11:35 pm. |
| Dec 13, 11:52 pm | **Bow or stern by one jumper** | Joint | Jim asked for one board for both lights, built by Fable in the background; it uses the 18650 board's white LEDs. Quote: $158.17 for 10. The earlier stern builds were removed. |
| Dec 14, 12:52 am | **Six stronger reds on the bow/stern board** | Joint | Jim asked for fewer red LEDs run harder; Jim proposed the 18650 board's red; the AI chose six of them at 6.8 ohm rather than 4.7, for 8 hours on an aged cell. Quote: $136.94 for 10. |
| Dec 14, 9:13 am | **Fixes from an outside AI review** | AI | The through-hole board's fuse became the surface-mount boards' flat one: the radial fuse hit D26 and was too tall for the tube. On the surface-mount board, smaller green resistors hold the greens at 41 mA in the 4-hour mode, with 4H and 8H labels at the jumpers. |
| Dec 14, 10:29 am | **One diode per USB socket** | Joint | As on the RowKraft board, plus a surge clamp on the charger input, on all three boards. Quotes for 10: $154.01 through-hole, $156.99 surface-mount, $139.63 bow/stern. |
| Dec 14, 6:19 pm | **Bow/stern jumper on a standard header, moved up** | Human | J4 became a standard 2.54 mm right-angle header at 5:42 pm (Jim asked Gemini in Antigravity for a more common jumper), then moved 9.5 mm toward the top edge, as far as the cell's track allows, with BOW on the left and STERN on the right. |
| Dec 14, 11:04 pm | **OSRAM red and green on the bow/stern board** | Joint | Jim asked for red always brighter than green, LEDs also sold in the US, and more light for about 6 hours on an aged cell. A Gemini Neon review recommended an OSRAM pair; Claude checked it, corrected its resistor values and changed the red feed diode to a Schottky so the colours fade together. Jim approved 6.8 and 43 ohm. Six OSRAM reds and six OSRAM greens, instead of six TUOZHAN reds and 12 greens. Calculated: 6.6 hours on an aged cell. Quote: $157.19 for 10. |
| Dec 15, 7:55 am | **US parts list for the bow/stern board** | Joint | Jim asked for a second parts list that fits the same bare board, with every part but the cell sold in the US, preferably by DigiKey. Claude chose the parts, all 19 lines from DigiKey: other makers' charger chip, fuse, diodes and jumper header, and a different OSRAM white LED; the red and green LEDs, USB-C socket, switch and holder stay. No copper changed. Parts: $15.24 a board for 10 when first priced (the current figure, $15.80, is in the 11:09 pm row). |
| Dec 15, 10:57 am | **12 new whites on the bow/stern board** | Joint | Claude proposed 12 of the OSRAM white LED that JLCPCB and DigiKey both stock, in place of 24 of one that is obsolete at Mouser, and Jim agreed. Calculated: 9.1 hours on an aged cell. Quote: $154.54 for 10. |
| Dec 15, 11:17 am | **LEDs level on the bow/stern board** | Human | Jim asked for red and green at the same heights, and the two faces' whites too. The greens and one face's whites moved to spare pads, so no copper changed. |
| Dec 15, 11:09 pm | **Sealed switch in the US parts list** | Human | Jim asked for the sealed IP67 Omron D2VW-5L3-1HS as SW1 in the bowstern_smt US list, with the unsealed V-154-1C25 as its alternate. $15.80 a board for 10, up from $14.90 with the unsealed V-154. Its solder joints are to be coated by hand. |
| Dec 16, 11:12 pm | **USB-B socket on the bow/stern board** | Joint | Jim asked for the empty USB-B place to be filled, with a corrosion-resistant socket JLCPCB stocks; Claude found the TE 292304-1, with a stainless steel shell and gold contacts. The quote for 10 rose from $154.54 to $180.69 with JLCPCB fitting it, so at 11:37 pm Jim went back to soldering it by hand: $154.88. |
| Dec 16, 11:32 pm | **Side-by-side resistors staggered** | Human | Jim asked for no overlap and an evenly spaced right-hand column on the bow/stern board. The traces kept their routes, apart from small shifts. |

### Fifth board (powerOnly, a 12 V supply)

| When | Change | Idea | Notes |
| --- | --- | --- | --- |
| Dec 15, 11:36 am | **Board to power a certified light** | Human | No LEDs: two 18650 cells in parallel, USB-C charging and a 12 V output for a ready-made, USCG-certified bow light on the tube's screw cap, joined by a cable with slack. A Gemini Carbon study of spring pins for the cap came first. |
| Dec 15, 11:56 am | **Sealed toggle switch, 12 V socket in the middle, no USB-B** (switch replaced) | Joint | Jim set the layout and asked for a sealed, latching switch; Claude found the toggle. It was replaced about an hour later. |
| Dec 15, 1:06 pm | **Sealed push button with a latch circuit** | Joint | Jim asked for a button that faces up, sold by JLCPCB and DigiKey. The latching ones found did not fit the needs, so Claude paired a sealed momentary button with a latch chip and a transistor, and Jim chose it. JLCPCB can fit every part but the cell holder. Not quoted; parts estimated at about $10 a board. |
| Dec 16, 3:39 pm | **Power-bank chip with a USB PD trigger** | Joint | Jim asked for a power-bank circuit with a USB PD chip that works with plain 12 V lights and ones with their own converter, and measured such a light at about 3 W. Claude chose the chips: an IP5356M that charges the cells and makes 12 V, a CH224A that asks it for 12 V, and an output switch that stays off until the voltage is there. They replace the charger and boost converter; the button and latch stay. Calculated: 6.9 hours with that light. The parts JLCPCB fits are about $8.20 a board. Quote the same evening: $183.56 for 10. |
| Dec 18, 11:41 pm | **Eight capacitors to JLCPCB Basic parts, one-sided check** | Joint | Jim asked whether the board counts as single-sided and could be made cheaper; Claude checked the parts list and swapped the capacitors, then quoted the Economic service. Jim's check against JLCPCB's 3D preview also corrected cpl.csv. |
| Dec 19, 12:16 am | **Power button moved to the top edge** | Human | Jim asked for the switch closer to the top and the power labels under it. |
| Dec 19, 12:30 am | **Green mask, lead-free HASL** | Human | White silkscreen and dark-on-light QR codes; quote, costs and notes updated. |
| Dec 19, 12:19 am | **J2 placement corrected, rotation check** | Joint | Jim asked for placements to be checked in JLCPCB's 3D preview; J2 moved 1.14 mm in cpl.csv on four boards and `fab_check` now checks rotations. |
| Dec 19, 7:29 am | **US parts moved to an Alternate column** | Joint | The AI asked whether to move the US parts in the powerOnly and bowstern_smt bom.csv to the Alternate column, so the main columns name the parts the schematic and JLCPCB use, and Jim approved. |

### Parts lists and alternates (Dec 25)

| When | Change | Idea | Notes |
| --- | --- | --- | --- |
| Dec 25, 8:33 am | **RowKraft USB-C board: sealed switch with molded leads as an alternative build** | Joint | Jim asked whether the D2VW-5L3-1HS fits SW3; its terminals must be cut, so the AI wrote the molded-lead variant and Jim asked for it as an alternative build. |
| Dec 25, 8:43 am | **Brightness comparison of the designs, with renders and a chart** | Human | Jim asked for the report section. |
| Dec 25, 8:50 am | **DigiKey's green LED and 62 ohm ballast as an alternate (RowKraft)** | Joint | Jim asked whether the green LEDs can come from DigiKey and told the AI which builds to change. |

## Day by day

"AI waiting" counts gaps under 2 hours.

| Day | Messages | AI working | AI waiting | What was done |
| --- | --- | --- | --- | --- |
| Dec 5 | 112 | 2.9 h | 9.7 h | KiCad connected. Parts swapped for ones JLCPCB stocks, board narrowed to 55 mm, first design review. |
| Dec 6 | 64 | 5.4 h | 5.0 h | White stern light and mode switch added, reversed-battery protection, red LEDs chosen. Three changes tried and undone: a sealed switch, other red LEDs and one-button control. |
| Dec 7 | 156 | 5.6 h | 7.5 h | Soft power button, USB-C sockets and their protection, 3.0 V battery cut-off, parts moved off the edges. First cost report and circuit simulations. |
| Dec 8 | 277 | 7.4 h | 11.7 h | First JLCPCB and PCBWay quotes, pre-fab review. New 18650 design started the same afternoon, with its charger, drivers and LEDs. |
| Dec 9 | 234 | 11.3 h | 6.1 h | 18650 board placed, routed and quoted. Schematic redrawn, project put in order, design report and review summaries written. |
| Dec 10 | 161 | 10.3 h | 6.1 h | Heat and brightness study, 8 hour and mode jumpers, cheaper parts ($261.90 for 10 boards), flush USB-C sockets. First outside AI review. |
| Dec 11 | 90 | 3.7 h | 10.2 h | Layout turned round so red and green face the right sides. Port side tidied and rewired, wide-track corners rounded. Two Fable reviews: what to check before ordering, and how to work faster. A script now makes board changes on a checked copy. Repository made public. Schematic redrawn by Fable. |
| Dec 12 | 187 | 8.3 h | 6.6 h | RowKraft board reverse-engineered, moved to KiCad 10, quoted and given stern, USB-C and switch variants. Parts and landed-cost reports. RowKraft tube measured and photographed. |
| Dec 13 | 197 | 7.7 h | 4.2 h | Models on the measured tube. updatedSimple: charger changed twice, LEDs moved to the bow edge, labels and QR codes, and a bow-or-stern board. Faster light and heat scripts, and every script given help, a version and timing. US board makers priced. |
| Dec 14 | 90 | 9.2 h | 2.5 h | updatedSimple boards renamed and restamped, six stronger reds on the bow/stern board, an Antigravity consistency check. Outside reviews moved into each design's folder, four Gemini reviews checked and their fixes made, one diode per USB socket, boards re-quoted. Preliminary design archived. Second Gemini Neon reviews of three designs, RowKraft USB-C parts priced at Mouser, branches and sessions tidied, and the bow/stern board's jumper put on a standard header and moved up. In the evening, the updatedSimple labels reworded and moved, the jumper moved clear of the cell holder's peg hole, a report section for updatedSimple, a check that the report matches the design, worktrees and pull requests made the rule, and OSRAM red and green LEDs on the bow/stern board after another Neon review, and a Neon review of its white LEDs. |
| Dec 15 | 43 | 2.9 h | 2.1 h | To 3:11 pm: a US parts list, 12 new white LEDs and level LED rows for the bow/stern board. A spring-pin study, then the powerOnly board drawn, laid out and given two switch designs. Text edits of schematics tested against past changes, and a script that makes them on a checked copy. The AI's rules and scripts put under version control. After 3:11 pm: the sealed IP67 switch in the bowstern_smt US list, conformal coating priced and dropped, and out-of-date outputs regenerated, with a fix to the fab script. |
| Dec 16 | 60 | 4.4 h | 11.1 h | powerOnly redrawn and laid out again around a power-bank chip, with a measured 12 V light in its notes, and quoted. Outside reviews made cheaper after suggestions from Gemini: a script checks the fab files, and briefs cover only what changed. RowKraft: gerbers made again, a report section with pictures and schematics, a 1,200 mAh cell chosen after a search of US and other sellers, and pads for a 3 W stern LED added and taken out. JLCPCB cost tables for every design in the report. In the late evening, the bow/stern board got its USB-B socket and staggered resistors and was quoted twice. Just before midnight, Jim asked for the 18650 board's top end to match the bow/stern board. |
| Dec 17 | 13 | 3.5 h | 5.8 h | Shortened USB-C board made, quoted bare and assembled, then archived as a cost experiment. Gemini reviews of bowstern_smt, d18650 and the RowKraft USB-C board run in sequence, stopped by the quota and retried after resets. |
| Dec 18 | 35 | 2.4 h | 6.5 h | Fable checked the Gemini reviews; the RowKraft USB-C fixes were made. Brighter red, green and white LEDs priced against the 8 hour runtime, with renders. Open issues listed, DO-1 and DO-16 accepted as unmet and an opaque-tape study added. powerOnly: single-sided check, capacitors swapped to Basic parts and quoted. |
| Dec 19 | 20 | 0.9 h | 0.6 h | powerOnly power button moved up, green board with lead-free HASL, J2 placement corrected against JLCPCB's preview. Faster report rebuilds (compiled renders, parallel panels, shared cache), an assembly section for each active design (finishing an assembled board, and assembling an empty PCB), US sources for the bare-board lists, and notes brought in line with the BOMs. Late evening: RowKraft USB-C board given parallel through-hole and surface-mount builds, D113 added, separate renders and JLCPCB files for the surface-mount build. |
| Dec 20 | 5 | 0.6 h | 1.8 h | To 9:29 am: the RowKraft USB-C surface-mount build quoted and D113 checked, cheaper parts and builds without the LEDs quoted, a search for brighter LEDs asked for, and the price tables and design report checked and corrected. |
| Dec 21 | 24 | 2.4 h | 2.2 h | Not yet described. |
| Dec 23 | 7 | 12.0 h | 2.8 h | Long unattended work; not yet described. |
| Dec 24 | 27 | 2.2 h | 2.0 h | Not yet described. |
| Dec 25 | 24 | 0.9 h | 0.6 h | DigiKey parts lists and cart for the JLCPCB boards, sealed switch D2VW-5L3-1HS fit checked, green-LED alternate from DigiKey, brightness comparison of the designs. |

## What the messages were for

One goal per message, sorted by the AI after reading them, so the split is approximate.

| Goal | Messages |
| --- | --- |
| Decisions and approvals | 319 |
| Tools and housekeeping | 228 |
| Questions | 179 |
| Layout and looks | 162 |
| Documents, report, pictures | 161 |
| New needs | 165 |
| Unblocking the AI | 145 |
| Cost and parts | 145 |
| Checks and reviews | 135 |
| Corrections and undo | 105 |

## What the design changes aimed at

- **Use on the water:** brightness and range, 6 to 8 hours of runtime, water, heat in the tube, and fit as a drop-in for the RowKraft board.
- **Layout:** readable, centred labels with clear space around them, parts kept off the long edges, charge lights easy to see, shorter routes, and the same look on both sides.
- **Cost:** standard JLCPCB parts and fewer part numbers.
- Over the week the top goal moved from unblocking the AI (Dec 5 to 7), to decisions and documents (Dec 8 to 9), to new needs (Dec 10), to tools and checks (Dec 11), to tools, decisions and photos and measurements for the RowKraft board (Dec 12), to layout and looks, the labels and QR codes of the updatedSimple boards (Dec 13), to tools and housekeeping: branches, pull requests and sessions (Dec 14), back to new needs, the 12 V supply board (Dec 15), to cost and parts: cells, sockets and quotes (Dec 16), to unblocking the AI after the Gemini quota ran out (Dec 17 to 18), to tools and documents: faster report builds and assembly sections (Dec 19), and then to cost and parts again (Dec 20).

## Where Jim waited

- Most turns were short: 1,039 took under a minute. But 260 turns of 5 minutes or more took 66.5 of the 86.3 hours.
- The longest were an earlier update of this review, started by the idle hook at 12:52 pm on Dec 14 (319 min), the brightness and jumper study (108 min), turning the layout round (101 min), one on the evening of Dec 13 (94 min), matching the RowKraft switch model to the photos (83 min, in a side session) and one on Dec 6 (79 min).
- Up to Dec 11, Jim was probably present for 24 to 33 of those hours, judged by how soon they replied.
- 439 messages were sent while the AI was still working in some session.

## What held the AI up

Counted in the main session up to Dec 11, apart from the approval cards and questions, which cover every session.

| Cause | Times | Hours | Note |
| --- | --- | --- | --- |
| KiCad steps done by hand | 59 | 4.8 | Mostly Dec 5 to 7; rare once the AI could do them itself |
| Usage limit | 5 | 9.7 | 3.0 h outside the long breaks |
| Restarts | 2 | 6.9 | Includes a night |
| Sign-ins and browser | 8 | 6.7 | Includes a night |
| Locked screen | 12 | 5.8 | 1.0 h without the night |
| Approval cards and questions | 137 | 7.2 | Inside the AI's working time |
| Commit signing | 5 | 0.1 |  |

## What would save the most time

- **Beep when input is needed.** Set up on Dec 11, from 8 am to 9 pm. It shortens waits on approvals and questions.
- **Ask for screen control and sign-ins at the start** of a long job, while Jim is there.
- **Run long studies in the background** or overnight, since a few long turns make up most of Jim's waiting.
- **Change the board by script on a checked copy.** Set up on Dec 11 (`common/fab/board_apply.py`). A Fable review of the session found about 2,800 one-at-a-time routing calls and 2,300 screen-control steps that a script could replace, and a finished layout that waited 5 hours for an unlocked screen.
- **Start a new session for each job or day.** The main session was compacted 135 times before the work moved into separate sessions on Dec 11 and 12; long sessions cost more per step.
- **Show one picture of a layout before wiring it.** Label and clear-space wishes tended to come after the routing was done, which meant routing again.

## How it was measured

From the time stamps in the histories of all 107 sessions of the project (only the main session before Dec 13). Sessions can run at once: AI working time is the time when any session was working, and waiting is the time when none was, so nothing is counted twice. A gap counts as waiting even if Jim was reading, testing or doing KiCad work. Briefs one session wrote to start another are not counted as Jim's messages. Up to Dec 11, about 2.7 h of the gaps had helper agents running.
