---
doc: design-reviews-summary
scope: common
updated: 2026-12-10
human_version: "Shared Review Summary.pdf"
generator: "python report/review_summary.py"
---

# Shared studies and cost model: reviews

Items that apply to every design: the enclosure and optics studies, the cost model, and tests on the first boards.

<!-- agent-only -->
Editing rules, ID prefixes and project conventions are in the repo-root [REVIEWS.md](../REVIEWS.md). Paths in Source columns are relative to the repository root. After an edit, run `python report/review_summary.py`.
<!-- /agent-only -->

## Studies

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| CS-1 | Done | 2026-12-09 | Sidelight optics and enclosure for 1 nm | Green is easy; red is marginal at equal current. Shift current to red, add a weak vertical lens and a long centreline septum for the bow cut-off. Blocking issues are mechanical, not photometric | `common/enclosure/enclosure_optics_2026-12-09.md` |
| CS-2 | Done | 2026-12-09 | RowKraft beacon reverse-engineered from public photos | Resistor-driven LEDs from a 1000 mAh LiPo, USB-B charging, lid switch. Weaknesses: brightness falls through the run, no low-voltage cutoff or input protection, unsealed USB-B, green likely outside COLREG chromaticity. Commonest field failures: charge socket, then lid switch | `common/enclosure/rowkraft_nav_board_2026-12-09.md` |
| CS-3 | Open | 2026-12-09 | Measurements on a real RowKraft beacon | Tube, wall, board, intensity, runtime and charging, with a record sheet; uses an Opple Light Master III/4. The studies use two sizes: 55 mm inside for the holder's fit and 57 mm for the light model (FR-15); measure the bore and the wall first, then use one size in both | `common/enclosure/enclosure_test_plan.md` |
| CS-4 | Done | 2026-12-08 | Cylinder optics model and renders | `common/optics/sidelight_cylinder_model.py` gives per-design intensities; `common/render/` draws the light in its tube and on an eight | `common/optics/`, `common/render/` |

## Cost model

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| CM-1 | Done | 2026-12-09 | Landed-cost model with split boards | `report/cost_model.py` prices Option A and Option B per boat, including shipping, tariff and tax, against RowKraft. Nav and stern boards are derived from the combined board by removing parts (`cost.derived_from` in each `board.json`) | commit 04e9b9b |
| CM-2 | Fixed | 2026-12-09 | Feeder-loading fee misread | The fee is $1.55 per part number loaded on a feeder, Basic or Extended. Preliminary feeder counts: 31 combined, 28 nav, 26 stern | commit ce04e1e |
| CM-3 | Done | 2026-12-09 | 18650 cell price | NCR18650GA at $3.94 from Li-ion Wholesale (shipping about $9 + $0.035 a cell); 18650 Battery Store as fallback at $4.50–5.99 | commit 65bc758 |
| CM-4 | Done | 2026-12-11 | Results, delivered cost per boat at 10 boats | Preliminary: A $83.15, B $87.36 (with YDL's volume battery prices, CM-7). d18650: A $81.18, B $90.64 (JLCPCB re-quote of 2026-12-10, 10:30 pm, $279.61 for 10 boards, with the new USB-C sockets, DA-26). RowKraft pair about $76.86. Since R45 and R46 were added (DA-29): A $81.45, B $90.88, by the model | `report/cost_model.py`, design sections |
| CM-5 | Done | 2026-12-10 | Results, crossovers | Preliminary: A and B both beat RowKraft from about 13 boats, and B beats A from about 13. d18650: A beats RowKraft from about 12 boats, B from about 15; B beats A from about 21 | design sections |
| CM-6 | Open | 2026-12-09 | Tariff rate | 37.5 % assumed (HTS 8531.90.30.00); the largest cost uncertainty | `designs/preliminary/report/section.md` |
| CM-7 | Done | 2026-12-09 | Preliminary battery price | YDL's volume prices replace $5.50 at every quantity: $4.68 from 4, $4.13 from 10, $3.85 from 50, $3.30 from 100, on the batteries in the whole order. Takes $4.00 per boat off at 10 boats and $6.43 at 50 and 100 | `designs/preliminary/design.json` `battery` |

## First boards

| ID | Status | Date | Item | Outcome | Source |
| --- | --- | --- | --- | --- | --- |
| BO-3 | Open | 2026-12-09 | First boards, either design | Measure the turn-on dip at TP1, light output in the real tube, and runtime | PR-S3, PR-M3, DO-3 |
