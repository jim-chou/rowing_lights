# Responses to Antigravity's reviews of RowKraft

Claude's checks of the findings in [antigravity_review.md](antigravity_review.md), newest first: one section for each review, with the verdict on each finding and what was done about it. Each section ends with the request that started it.

> **Note (2026-12-14, added by Claude):** until 2026-12-14 every response was in `common/antigravity_review_response.md` and every review in `common/antigravity_review.md`. Responses from before that date use those paths.

## Contents

| Date | Response to | Findings | Checked against |
| --- | --- | --- | --- |
| 2026-12-14 | [RowKraft independent review](#2026-12-14-rowkraft-independent-review) | AG-101 to AG-115 | `d2acfd9` plus uncommitted changes |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73; here: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72 | `5504b6b` (updatedSimple after `8709a4a`, its boards renamed `bow` and `bow_smt`) |

---

<a id="2026-12-14-rowkraft-independent-review"></a>

## 2026-12-14: RowKraft independent review (AG-101 to AG-115)

Claude's check of the 15 findings (AG-101 to AG-115) in [Antigravity's review](antigravity_review.md#2026-12-14-rowkraft-independent-review), made on 2026-12-14 against `d2acfd9` plus uncommitted changes to review documents. Positions were read from copies of both boards with KiCad's Python; values from `netlist.md`, the parts lists and the notes. At the user's request, each finding that held on the base board was then compared with the real boards in `reference/` (the RowKraft board and its Water Buffalo predecessor): the real board is in general production and has been in use for over ten years, so where the drawing matches it, that record counts for more than a calculation. No datasheet was opened for this check.

### Summary

- **One real layout fault, on the USB-C board only (AG-101).** When SW1 was moved 1.3 mm down, the keep-out under its base was not: a /CC1 via and 5.6 mm of its track are now under the switch base. The base board is right. It does not stop the board working, and it is not High: the real board has bare copper under its switch.
- **The three "High" findings on the base board describe the real board.** The 500 mA SOT-23-5 charger on thin tracks beside an 85 °C capacitor (AG-102), and LEDs sharing one resistor that a shorted LED would overload (AG-103), are how the RowKraft board has been built for over ten years. The arithmetic is right; the severity is not.
- **Two notes were wrong and are corrected (AG-105, AG-108):** the spare socket J3 was offered "as a second port" although J2 and J3 are joined directly, and the step of cutting leads flush under the switch was in no assembly note.
- **Ten findings right, five partly right, none wrong.** Seven were already on record. No board was changed; one change is proposed (RR-9).
- **What it missed:** nothing found. It did catch a line that the check of AG-56 had missed (`designs/README.md` still said the USB-C board has no gerbers).

### What to do next

1. When the USB-C board is next changed: move the keep-out and the /CC1 via and track (RR-9), and clear the small leftovers (RR-12).
2. On the first boards: time a full charge and feel U1 and C1 (AG-102); try the Jauch cell between the LEDs and against the bottom edge (AG-110); watch the bow lights' switches in use (AG-104, already in the README).
3. Nothing to do on the base board.

### Findings

| Finding | Verdict | Analysis | Against the real board | Action |
| --- | --- | --- | --- | --- |
| AG-101 /CC1 runs under SW1 on the USB-C board | **Right**, severity overstated | Measured: SW1 at (126.625, 59.4), its base outline down to y 68.76 at the left end; the keep-out "switch base (RR-4)" still ends at y 67.52 (it was moved 0.5 mm left, not 1.3 mm down). The /CC1 via at (114.36, 68.09) is 0.6 mm inside the base, and its 0.3 mm B.Cu track stays under it to x 120.0. The VBUS track at y 69.21 is inside the courtyard but 0.5 mm outside the base. DRC is silent because nothing is in the keep-out | The real board has no USB-C. It does have copper under the switch: a 3 x 4 mm patch worn bare, and the socket's pins (`under_switch.jpg`), and it kept working | RR-9, open: a board change for the next revision of the USB-C board |
| AG-102 U1 runs hot at 500 mA beside C1 | **Partly right** | 500 mA from R4 = 2.0 k, and 0.9 to 1.1 W at the start of a charge: right. The chip then limits its own temperature and charges at less than 500 mA, which is how it is meant to work; the "207 °C rise" is what would happen without that. Tracks on U1's nets are 0.3 to 1.0 mm with no pour, as the review says | The same: the Water Buffalo photo shows the SOT-23-5 on thin tracks with no pour and an electrolytic about 5 mm away; the 2.0 k resistor was traced (RR-2) | None (RR-10). Time a charge on the first board |
| AG-103 Stern build: a shorted LED overloads R1 or R2; LEDs near 25 mA | **Partly right** | 4.18 V across 8.25 ohm is 0.51 A and 2.1 W, against 0.4 W and 0.6 W parts: right, and the cell's protection would not trip. But LEDs seldom fail short, and the 24.3 mA for a low-Vf batch against the 25 mA limit is already in `stern_white.md` and RX-10, with 10 ohm as the alternative. Uneven sharing between LEDs is likely and was not modelled | The same circuit: six LEDs on one resistor per colour. Its 15 ohm red resistor would take 1.2 W from a shorted LED, and it ran its reds at about 23 mA each | None (RR-10): RX-10 was the user's decision. 10 ohm remains the option if the stern LEDs run hot |
| AG-104 Bow builds under the switch's 160 mA minimum | **Right**, known | README and `sim/runtime_model.py` say the same: 87 to 93 mA against 160 mA | Here the design differs: the real board drew about 180 mA, just over the minimum | None: already recorded (RX-12, README) |
| AG-105 D13's leads under SW1 on the USB-C board, left long by JLCPCB | **Right** | D13's pads at (138.65, 53.73) and (138.65, 56.27) are inside SW1's courtyard (RX-15, accepted). That JLCPCB leaves 1 to 2 mm of lead is its usual practice, not checked on a board. No note told the assembler to cut them | The real switch rests on J1's cut pins, about 1 mm proud, and wore the mask through beside them | Assembly step added to the README (RR-11) |
| AG-106 No USB surge, reversed-cell or cold-charge protection | **Right**, known | None of these parts is in either netlist | The same, and it is why the other designs exist (CS-2) | None (RR-10) |
| AG-107 Light pattern, green colour and stern run time fall short | **Right**, known | All from the repository's own notes (CS-2, RX-3, RX-4, RX-10). 6.9 h at the cell's 950 mAh minimum follows from the 7.3 h at 1000 mAh | The LED positions are the real board's; the LEDs and currents are not | None |
| AG-108 J2 and J3 joined with no isolation | **Right** | Both sockets share VBUS, GND, CC1 and CC2 in `netlist.md`. Two chargers at once would be joined, and a shorted J2 left in place would short J3. The notes said "or fit it as a second port" | Not on the real board | Notes corrected in the README and the four parts lists (RR-11) |
| AG-109 SW1's corner 1.26 mm over the top edge on the base board | **Partly right** | The figure is right (base corner at y 48.74, edge at 50.0). It is not an unported fix: RX-12 moved the switch on the USB-C board at the user's request and says the overhang is "as on the original" | The same: the base board copies the real one, where the lid presses the lever | None (RR-10) |
| AG-110 The Jauch cell is larger than the drawn outline | **Right**, known | 34.8 x 52.5 mm against the 34.0 x 51.2 mm outline (RX-9, decided). Between the LED columns that leaves about 0.2 mm a side by the review's sum, and 0.15 mm to the bottom edge | The real 603450 cell also fills the space from LED to LED and reaches the bottom edge, with its tape over the edge (`cell.jpg`) | None (RR-10). Try the cell on the first board |
| AG-111 JLCPCB build: green dimmer than red with R1 47 ohm | **Right**, known | RX-7 records it (3.6 cd against 5.3 cd) and that the build was not requoted; the user chose 47 ohm | Not comparable: different LEDs | None |
| AG-112 SW2's holes close to SW1's pad; schematic note out of date | **Partly right** | 0.46 mm between SW2 pad 1 and SW1 pad 2: right, but pad 1 is the unconnected one, and SW2's two live holes are no more exposed than any other pad. The note still names the dropped 700C button: right | Not on the real board | RR-12, open: the note, at the next schematic change |
| AG-113 Charge LED dim at 0.9 mA; labels away from it; R1 over "Green" | **Partly right** | 0.9 mA through 3.3 k: right. The labels on the USB-C board were put below the nut on purpose (RX-15). The silkscreen overlap is known (RR-7) | The same 3.3 k and a yellow LED, in use for ten years. The USB-C board's 3 mm diffused LED is the only difference | None (RR-10). Look at D13 on the first USB-C board |
| AG-114 Notes out of step with the files | **Right** | `designs/README.md` still said "no gerbers" (missed when AG-56 was fixed); `combined_usbc/board.json` has no `jlcpcb` build; the third SW2 hole is at y 82.7, not 83.0; the Amphenol footprint file is unused; D1-D6 are valued "Green straw-hat" | Not applicable | `designs/README.md` and the 82.7 fixed; the rest in RR-12 |
| AG-115 ERC and DRC warnings; JLCPCB cost with the cell over $35 | **Right**, known | 88 ERC warnings and the DRC list are as recorded (RR-7). The cost figures are the notes' own; the $35 is RowKraft's price for a board, and the comparison with a board plus cell is the review's | Not applicable | None |

### Where Claude disagrees with the review's verdicts on earlier items

- **RX-7 and RX-10** were decisions by the user with the figures in front of them; the review adds a fault case to RX-10 but no new figure to RX-7.
- **RR-4 and RX-12:** agreed for the USB-C board (RR-9). The base board's keep-out is right.
- **AG-56:** agreed, one line had been missed; fixed now.

### Request

The user's requests:

```text
start independent ag-n reviews of each design
```

```text
check the findings for the other three designs. Start with the base rowkraft design if an item seems valid check the design board against the actual board, noting the actual RowKraft board is in general production and has been in use for over a decade. When done do the other two in parallel
```

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on RowKraft: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../d18650/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [preliminary](../../preliminary/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [updatedSimple](../../updatedSimple/review/antigravity_review_response.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

Claude's check of the 22 findings (AG-52 to AG-73) in [Antigravity's review](antigravity_review.md#2026-12-14-repository-consistency-check), made on 2026-12-14 against `5504b6b`, ten commits after the reviewed `06723eb`. Every cited file was opened and every quoted value read again; the cost crossovers were recomputed with `report/cost_model.py`'s own functions, and DRC was run on copies of both updatedSimple boards. Nothing was measured on hardware.

### Summary

- **No finding was wrong, and none changed a board.** 13 are right and 9 partly right: the mismatch is real in each, but in the partly right ones a figure, a citation or a suggested fix is off, or one of several sub-claims is a dated record that should stay.
- **What they are:** text left behind by later changes. updatedSimple moved fastest (charger, fuse, LED placement, the mode jumper, a new board) and has the most: its `REVIEWS.md` still described the IP2312U charger, and `designs/README.md` labelled the two IP2312U quotes as TP4056 ones. The others: d18650's cost chart and summary still quoted crossovers and per-boat costs from before the 35 % duty; RowKraft's notes still had the 27 ohm R1 and the dropped push-button build; the top-level README still said there were two designs.
- **One root cause found:** `report/cost_model.py` checked and rewrote a chart's rows but not its title or markers, and its preliminary text template called Option B "cheapest" from the boat count where it only beats RowKraft. Both fixed in the script.
- **The red LED polarity (AG-52) is right the way updatedSimple has it;** the d18650 note that disagreed had not read the datasheet. JLCPCB's preview of the bow/stern board showed the anode on the large pad. What is still unchecked is the inner column of reds on `bow_smt` (D20 to D25, rotation 0), which no preview has shown yet.
- **What it missed:** the new bow/stern board (`bowstern_smt`, $158.17) was absent from `designs/README.md`, and updatedSimple's `REVIEWS.md` had no row for the TP4056 change at all. It ran before that board was merged, so only the second counts.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-56 RowKraft `combined_usbc` said to have no gerbers or quote | **Right** | Its gerbers, BOM, CPL and $134.69 quote (RX-16) and the OSH Park price (RX-17) are committed. Two details: "five builds" is not clearly wrong (four `builds` plus the JLCPCB list), and the switch field is `push_button`, whose manufacturer should be C&K, not E-Switch | Fixed |
| AG-63 RowKraft sourcing note: "R1 and R2 33 ohm" | **Right** | R1 is 47 ohm in the same file's tables and the BOM | Fixed in the Markdown. `Parts Sourcing.pdf` still has the old line: no script in the repository builds it (it was printed from custom HTML), and the report's styles would change its layout |
| AG-64 RowKraft README and BOM notes: 27 ohm R1, old currents, retired scripts, the push build | **Right** | All five checked. The R1 row's "Was 27 ohm ... (RX-7)" history and the dated change log stay | Fixed |
| AG-65 RowKraft `board.json` and `REVIEWS.md`: "not quoted", "KiCad 7, autorouted" | **Partly right** | "Not quoted" and the design row are out of date. `board.json`'s same line already recorded the KiCad 10 conversion and the traced copper, so that part does not hold | Fixed |
| AG-66 Top-level README: two designs, the only laid-out boards, dates, packages | **Right** | Four designs; more laid-out boards (seven with the bow/stern one); `ai_human_review.md` runs to Dec 13; `requirements.txt` has six direct packages | Fixed |
| AG-69 updatedSimple run-time and candela rounding | **Partly right** | 5.3 and 10.8 h against 5.4 and 10.9 h in the results: right. 17.5 cd is the `--search` figure (coarser step), and 7.3 against 7.4 h comes from two models with different steps: not errors | The hours fixed |
| AG-72 A dated path, two index omissions, a count | **Partly right** | Three of four right. The `assemblyRequired` path in the dated 2026-12-12 review was right when written and stays | Fixed, the dated review left |

### Prompt

The user's request:

```text
have ag run consistency check on repo
```
