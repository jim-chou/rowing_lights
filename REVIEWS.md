---
doc: design-reviews-summary
project: boatlight
updated: 2026-12-15
generator: "python report/review_summary.py"
---

# Boatlight design reviews and optimizations

<!-- agent-only -->
## How to use and edit this file

This file is the index of the review summaries. Each design keeps its own summary of every review, study and optimization, with the status of each finding, in `designs/<design>/review/REVIEWS.md`; items that apply to every design are in `common/SharedReviewSummary.md`. They are written to be read and edited by AI agents. Each has a human-readable PDF next to it, generated from it. Never edit the PDFs by hand.

- **Rows are records.** Every finding, decision or optimization is one table row: `| ID | Status | Date | Item | Outcome | Source |`. Keep one row per item, and keep all six columns in that order.
- **Read and change single rows** with `python report/records.py` (`list`, `show`, `set`, `add`; see `--help`) instead of reading a whole summary.
- **IDs are stable** and unique across all the summaries, so rows can refer to each other (for example PR-F7 to CM-2). Never renumber or reuse an ID, and never move an ID to another file. Add new rows with the next free number in that table's prefix:
  - `PR-` preliminary pre-fab review (keep the review's own M/S/N/F numbers);
  - `PX-` other preliminary work;
  - `DA-` d18650 architecture decisions;
  - `DL-` d18650 layout and routing;
  - `DF-` d18650 fab and assembly;
  - `DO-` d18650 open questions;
  - `BO-` before ordering (BO-1 preliminary, BO-2 d18650, BO-3 first boards in `common/`);
  - `CS-` shared studies;
  - `CM-` cost model;
  - `RR-` RowKraft review findings, `RX-` other RowKraft work;
  - `UR-` updatedSimple review findings, `UX-` other updatedSimple work;
  - `POR-` powerOnly review findings, `POX-` other powerOnly work;
  - `AR-` and `AX-` were the assemblyRequired design's prefixes; the design was deleted on 2026-12-12 (its files and summary are in git history), so don't reuse them;
  - a new design gets its own prefix pair, its own `review/REVIEWS.md`, and a line in the index below.
- **Status** is one of:
  - `Open`: still to do or decide;
  - `Fixed`: a review finding that has been corrected;
  - `Done`: an optimization or task that is complete;
  - `Decided`: a choice made (by the user unless the row says otherwise);
  - `Optional`: recommended but not required;
  - `Superseded`: replaced by a later row (name it in Outcome).
- **Date** is ISO (`2026-12-09`): when the status last changed.
- **Source** gives repo paths (relative to the repo root, in backticks) and/or commit hashes. The facts live in those files. Update the source document first, then this row.
- **After any edit**, regenerate the PDFs with `python report/review_summary.py --changed` (it builds the summaries that differ from `origin/main`; without `--changed`, every summary in the index below) and commit the Markdown and PDF together.
- **Each design's summary ends with "Appendix: work done on this design"**: every simulation (script, what it checks, main result, last run), every study or analysis, and every design change in date order with its commits. Add a line whenever a simulation is run or rerun, a study is made, or the design changes; findings still go in the record tables.
- **Outside reviews** (Antigravity, Fable or another model) and Claude's responses to them are kept per design too, in `designs/<design>/review/<reviewer>_review.md` and `<reviewer>_review_response.md`; a variant's review goes in its main design's files. `common/<reviewer>_review.md` and `common/<reviewer>_review_response.md` only link to them. `README.md`, "Outside reviews", has the format.
- **After an outside review has been checked**, update "How each AI model did on reviews" in `common/SharedReviewSummary.md`. Its counting rules are there.
- **Keep this file to links.** Findings go in the design's own summary, not here.
- Text inside `<!-- agent-only -->` blocks is left out of the PDFs.
- **Project rules that apply to any follow-up work:**
  - Never text-edit KiCad files (`.kicad_sch`, `.kicad_pcb`, `.kicad_pro`, libraries, lib tables). Change designs through the Konnect MCP tools, the two checked scripts (`board_apply.py` for boards, `sch_apply.py` for schematics) or the KiCad GUI; `AGENTS.md`, "Ground rules", has the two exceptions and when to use them.
  - The JLCPCB `cpl.csv` rotations are hand-corrected (see DF-1, DF-2). Re-exporting the CPL from KiCad undoes them.
  - Build the BOM from the schematic. Konnect does not copy LCSC/MPN fields to the board.
<!-- /agent-only -->

## Project context

- **Product:** navigation lights for rowing shells. A nav light (red port and green starboard sidelights) mounts at the bow and a white stern light at the stern, each a board in a white translucent tube.
- **Constraint:** every design is a drop-in replacement for the RowKraft KraftLight Beacon board (55 × 109 mm) in RowKraft's enclosure. The one deliberate change is a sealed manual switch in place of RowKraft's lid-pressed lever microswitch. RowKraft sells the board alone for $35.
- **Board conventions:** the top edge (y = 0) is the USB-C/SW1 end and is up in the tube. The LED edge faces the bow on a nav light and aft on a stern light: x = 55.8 on d18650 since 2026-12-11 (DA-27), x = 0.8 on the preliminary board, which puts its colours on the wrong sides (PX-20). Older records call x = 0.8 the front edge and x = 55.8 the rear edge. F.Cu is the green, starboard face and B.Cu the red, port face; white LEDs are on both faces.
- **Build options priced for each design:** Option A is two combined boards per boat, each set to nav or stern. Option B is one dedicated nav board and one dedicated stern board per boat.
- **Report:** `Boat Light Design Report.pdf`, built by `python report/build.py`. Each design's section is in `designs/<design>/report/section.md`.

## Review summaries

<!-- index: the generator builds a PDF for every .md file linked in this table -->
| Scope | Summary (agents) | PDF (people) | What it covers |
| --- | --- | --- | --- |
| Preliminary design (archived 2026-12-14, no further work) | [designs/preliminary/review/REVIEWS.md](designs/preliminary/review/REVIEWS.md) | `designs/preliminary/review/Preliminary Design Review Summary.pdf` | Pre-fab review of the combined board (IDs PR-), other optimizations (PX-), before ordering (BO-1) |
| d18650 design | [designs/d18650/review/REVIEWS.md](designs/d18650/review/REVIEWS.md) | `designs/d18650/review/d18650 Design Review Summary.pdf` | Architecture decisions (DA-), layout and power paths (DL-), fab and assembly (DF-), open questions (DO-), before ordering (BO-2) |
| RowKraft (reverse engineered) | [designs/RowKraft/review/REVIEWS.md](designs/RowKraft/review/REVIEWS.md) | `designs/RowKraft/review/RowKraft Design Review Summary.pdf` | Review findings (RR-), other work (RX-) |
| updatedSimple | [designs/updatedSimple/review/REVIEWS.md](designs/updatedSimple/review/REVIEWS.md) | `designs/updatedSimple/review/updatedSimple Design Review Summary.pdf` | Review (UR-) and other work (UX-) |
| powerOnly (archived 2026-12-24, no further work) | [designs/powerOnly/review/REVIEWS.md](designs/powerOnly/review/REVIEWS.md) | `designs/powerOnly/review/powerOnly Design Review Summary.pdf` | Review (POR-) and other work (POX-) |
| All designs | [common/SharedReviewSummary.md](common/SharedReviewSummary.md) | `common/Shared Review Summary.pdf` | Enclosure and optics studies (CS-), cost model (CM-), first-board tests (BO-3), how each AI model did on reviews |

The full review documents each summary draws on are in the same `review/` folders and in `common/enclosure/`. So are the outside reviews of each design and the responses to them; `common/antigravity_review.md` and `common/fable_review.md` list them.
