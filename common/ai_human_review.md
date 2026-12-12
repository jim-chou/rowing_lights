---
doc: ai-human-review
scope: common
updated: 2026-12-11
human_version: "AI-Human Review.pdf"
generator: "python report/review_summary.py"
---

# AI-Human Review

One session, Dec 5, 11:11 am to Dec 11, 9:52 pm, 2026

How Jim and the AI (Claude) worked together on the two boat light boards: the major design changes, who waited for whom, and what the messages were for. Over the session the AI waited a little longer than it worked.

| What | Amount |
| --- | --- |
| AI working, Jim possibly waiting | 44.8 h |
| AI waiting, in gaps under 2 hours | 53.9 h |
| Longer breaks (12, five of them overnight) | 55.9 h |
| Typical AI turn / typical reply time | 35 s / 51 s |
| Messages from Jim / AI turns | about 1,048 / 999 |

**Contents**

[TOC]

## Major design changes

Dates and times are when each change was saved to the project.

**Idea** says where each change came from: Human means Jim specified it, AI means an AI review raised it and Jim approved it, and Joint means one side set the need or found the fault and the other chose the form. Fable 5.2 sorted them from the messages and records: 11 human, 3 AI, 10 joint. It is a judgement, and a few could go either way.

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

## Day by day

"AI waiting" counts gaps under 2 hours.

| Day | Messages | AI working | AI waiting | What was done |
| --- | --- | --- | --- | --- |
| Dec 5 | 83 | 2.3 h | 7.7 h | KiCad connected. Parts swapped for ones JLCPCB stocks, board narrowed to 55 mm, first design review. |
| Dec 6 | 90 | 5.9 h | 7.0 h | White stern light and mode switch added, reversed-battery protection, red LEDs chosen. Three changes tried and undone: a sealed switch, other red LEDs and one-button control. |
| Dec 7 | 128 | 4.9 h | 6.9 h | Soft power button, USB-C sockets and their protection, 3.0 V battery cut-off, parts moved off the edges. First cost report and circuit simulations. |
| Dec 8 | 262 | 7.0 h | 10.5 h | First JLCPCB and PCBWay quotes, pre-fab review. New 18650 design started the same afternoon, with its charger, drivers and LEDs. |
| Dec 9 | 267 | 11.7 h | 7.9 h | 18650 board placed, routed and quoted. Schematic redrawn, project put in order, design report and review summaries written. |
| Dec 10 | 149 | 10.7 h | 6.0 h | Heat and brightness study, 8 hour and mode jumpers, cheaper parts ($261.90 for 10 boards), flush USB-C sockets. First outside AI review. |
| Dec 11 | 69 | 2.3 h | 7.9 h | Layout turned round so red and green face the right sides. Port side tidied and rewired, wide-track corners rounded. Two Fable reviews: what to check before ordering, and how to work faster. A script now makes board changes on a checked copy. Repository made public. Counted until 9:52 pm. |

## What the messages were for

One goal per message, sorted by the AI after reading them, so the split is approximate.

| Goal | Messages |
| --- | --- |
| Decisions and approvals | 205 |
| Documents, report, pictures | 124 |
| Tools and housekeeping | 113 |
| New needs | 98 |
| Layout and looks | 98 |
| Unblocking the AI | 92 |
| Cost and parts | 82 |
| Checks and reviews | 86 |
| Corrections and undo | 73 |
| Questions | 77 |

## What the design changes aimed at

- **Use on the water:** brightness and range, 6 to 8 hours of runtime, water, heat in the tube, and fit as a drop-in for the RowKraft board.
- **Layout:** readable, centred labels with clear space around them, parts kept off the long edges, charge lights easy to see, shorter routes, and the same look on both sides.
- **Cost:** standard JLCPCB parts and fewer part numbers.
- Over the week the top goal moved from unblocking the AI (Dec 5 to 7), to decisions and documents (Dec 8 to 9), to new needs (Dec 10), and to tools and checks (Dec 11).

## Where Jim waited

- Most turns were short: 600 took under a minute. But 131 turns of 5 minutes or more took 31.1 of the 44.8 hours.
- The longest were the brightness and jumper study (108 min), turning the layout round (101 min) and one on Dec 6 (79 min).
- Jim was probably present for 24 to 33 of those hours, judged by how soon they replied.
- 176 messages were sent while the AI was still working.

## What held the AI up

| Cause | Times | Hours | Note |
| --- | --- | --- | --- |
| KiCad steps done by hand | 59 | 4.8 | Mostly Dec 5 to 7; rare once the AI could do them itself |
| Usage limit | 5 | 9.7 | 3.0 h outside the long breaks |
| Restarts | 2 | 6.9 | Includes a night |
| Sign-ins and browser | 8 | 6.7 | Includes a night |
| Locked screen | 12 | 5.8 | 1.0 h without the night |
| Approval cards and questions | 79 | 2.2 | Inside the AI's working time |
| Commit signing | 5 | 0.1 |  |

## What would save the most time

- **Beep when input is needed.** Set up on Dec 11, from 8 am to 9 pm. It shortens waits on approvals and questions.
- **Ask for screen control and sign-ins at the start** of a long job, while Jim is there.
- **Run long studies in the background** or overnight, since a few long turns make up most of Jim's waiting.
- **Change the board by script on a checked copy.** Set up on Dec 11 (`common/fab/board_apply.py`). A Fable review of the session found about 2,800 one-at-a-time routing calls and 2,300 screen-control steps that a script could replace, and a finished layout that waited 5 hours for an unlocked screen.
- **Start a new session for each job or day.** This one was compacted 135 times; long sessions cost more per step.
- **Show one picture of a layout before wiring it.** Label and clear-space wishes tended to come after the routing was done, which meant routing again.

## How it was measured

From the time stamps in the session's own history. A gap between turns counts as waiting even if Jim was reading, testing or doing KiCad work. About 2.7 h of the gaps had helper agents running. Three small side sessions are left out.
