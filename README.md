# Boatlight

> [!WARNING]
> **None of these designs has been manufactured or tested.** Every board, schematic, simulation and cost figure in this repository is unverified. Do not build or use them as they are: no board here has been made, powered up or tried in a boat.

Full information is in the PDF report in this repo: [Boat Light Design Report.pdf](<Boat Light Design Report.pdf>).

This repo holds attempts to design navigation and stern lights for rowing shells. The best light I'm aware of is the [RowKraft Beacon](https://rowkraft.com/the-kraftlight-beacon/) light; its [replacement parts page](https://rowkraft.com/shop/beacon-replacement-parts/) has pictures of the boards. This project started as just an attempt to recreate the design but replacing the USB-B with a USB-C and replacing the switch with an IPX-rated switch, since those are the parts that fail most often, but it spiraled after I started playing with Claude.

The repo includes design files, simulations, fab outputs and the design report.

## Directory structure

| Path | Holds |
| --- | --- |
| `designs/` | One folder per alternative design. See `designs/README.md` |
| `common/` | Code shared by every design: `sim/` (ngspice loader, TPS61165 driver model), `optics/` (light output inside the enclosure cylinder), `enclosure/` (design-independent enclosure and optics studies, and the RowKraft beacon teardown), `render/` (renders of the light in its tube and on a racing eight), `fab/` (PCBWay export, parts list, the local file server for JLCPCB uploads, checked board changes) |
| `report/` | The report compiler, its front matter and overview, the cost model, and `report.json`, which lists the designs the report covers. Each design's own section is in `designs/<design>/report/` |
| `Boat Light Design Report.pdf` | The built report (until Dec 9, 2026 it was the cost-only "Boat Light Production Cost Report.pdf") |
| `REVIEWS.md` | Index of the review summaries, with the rules for editing them. Each design keeps its summary of every review, study and optimization (one row per item, with status and source) in `designs/<design>/review/REVIEWS.md`; shared items are in `common/SharedReviewSummary.md`. Written for AI agents |
| `designs/<design>/review/*Design Review Summary.pdf`, `common/Shared Review Summary.pdf` | Human-readable versions of the summaries, open items first. Built by `python report/review_summary.py` (`--changed` for only the changed ones); `report/records.py` lists and edits single rows; never edit them by hand |
| `common/AI-Human Review.pdf`, `common/ai_human_review.md` | How Jim and the AI worked together, Dec 5 to 15, 2026: the major design changes, who waited for whom, and what the messages were for. The report links to the PDF. Built from the Markdown by `python report/review_summary.py` |
| `designs/<design>/review/antigravity_review.md`, `antigravity_review_response.md` | Antigravity's own reviews of that design, newest first, and Claude's check of each finding: verdict, reasons and what was changed. The findings (AG-1 on) are separate from the review summaries. Only the newest review is in each file; older ones are in `review/archive/`, and `antigravity_findings_index.md` lists every finding in one line (made by `common/rotate_reviews.py`). See [Outside reviews](#outside-reviews) for the format |
| `designs/<design>/review/fable_review.md`, `fable_review_response.md` | The same pair for the reviews by Fable (Claude Fable 5.2): its findings (FR-1 on) and Claude's check of them |
| `common/antigravity_review.md`, `common/antigravity_review_response.md`, `common/fable_review.md`, `common/fable_review_response.md` | Indexes only: one row per review and design, linking to the files above, and the next free finding number. `common/outside_reviews_backup_2026-12-14/` holds the four files as they were before the reviews moved into the design folders |
| `AGENTS.md` | Notes for AI agents: ground rules, KiCad through Konnect and its gaps, where to look parts up. Kept under 24,000 bytes, the most Antigravity loads of a rule file |
| `common/fab/JLCPCB_QUOTES.md` | Getting a JLCPCB quote and updating the costs and the report after one (part of `AGENTS.md` until 2026-12-14) |
| `common/land.py` | Takes a change from a new worktree to a merged pull request in three calls: `new`, `open`, `merge` (see `--help`) |
| `common/OUTSIDE_REVIEWS.md` | Starting a review by another AI model, how much to review, and what to do with its findings (part of `AGENTS.md` until 2026-12-16) |
| `common/fab/fab_check.py` | Compares each board's JLCPCB files (`bom.csv`, `cpl.csv`, the gerbers' name and commit) with its board and netlist, and the rotation and position of every IC, connector and polarized part with JLCPCB's library footprints (`common/fab/jlc_footprints.json`). Differences that are meant are in `fab/jlcpcb/fab_check.json` |
| `common/fab/gerbers_name.py` | The file name of each board's gerbers, `<design>_<board>_gerbers.zip`, made from its folder. The other scripts take the name from here |
| `common/orders/README.md`, `common/fab/order_lists.py` | Ordering: what to send to JLCPCB for each board, and the DigiKey lists that follow, made from the parts tables in each design's `report/assembly.md` (kits to finish an assembled board, and kits for a bare board). The script writes lists only; it orders nothing |
| `.ignore` | Keeps old review text out of AI agents' searches (ripgrep reads it, git does not). The files are still there to open by name |
| `.docfind-archives` | The archived designs and old review text that `~/.claude/scripts/docfind.py` leaves out of a lookup unless given `--all` (it also skips every `archive` and `backup` folder by itself) |
| `common/fab/KICAD_NOTES.md` | Konnect MCP gaps, `pcbnew` pitfalls and KiCad GUI workarounds (part of `AGENTS.md` until 2026-12-15) |
| `designs/d18650/sim/RUNNING.md` | Which d18650 simulations to run after a change, and in what order (part of `AGENTS.md` until 2026-12-14) |
| `requirements.txt` | Python packages for the simulations and the report (numpy, matplotlib, numba, pillow, pymupdf, pypdf, with their dependencies) |
| `requirements-cad.txt` | build123d, for 3D parts; see Python below |

### Inside each design

Each folder in `designs/` is one complete alternative for the lights. There are five: `d18650/` runs from a replaceable 18650 cell, `preliminary/` from an 1800 mAh LiPo pouch, `RowKraft/` is the original RowKraft board traced as a reference, `updatedSimple/` is the RowKraft circuit on a protected 18650, and `powerOnly/` is a 12 V supply for a bought light on the cap; `preliminary/` and `powerOnly/` are archived ([designs/README.md](designs/README.md) describes each). `d18650/` and `preliminary/` have this layout; the others have their own board folders, listed in their READMEs:

```
designs/<design>/
  design.json    description, battery, key figures and the quote its prices come from
  combined/      initial prototype: one board with both the nav and the stern lights
    board.json     title, status, cost data and LED positions
    kicad/         the KiCad project: schematic, board, symbol and footprint libraries, 3D models
    fab/           files to order the board (gerbers, parts list, part positions) and quotes, by vendor
  nav/           nav-only board (red and green); only a cost estimate in board.json so far
  stern/         stern-only board (white); only a cost estimate in board.json so far
  References.md  links to the design's sources and component datasheets
  sim/           circuit simulations and their results
  review/        design reviews and the summary of their findings
  report/        the design's section of the PDF report
```

**The `combined/` folders hold the initial prototype designs, which have both the nav and the stern lights on one board.** A jumper (18650 design) or a button (preliminary design) sets the mode, so a boat carries two identical boards, one set to nav and one to stern. [designs/README.md](designs/README.md) shows which boards are laid out. The `nav/` and `stern/` folders are for later boards that each do one job.

[designs/README.md](designs/README.md) has more detail, including how to add a design.

### Outside reviews

Reviews by another AI model are kept with the design they are about (since 2026-12-14; before that they were all in `common/`). `designs/<design>/review/antigravity_review.md` holds the newest review of that design by Antigravity (older ones are in `review/archive/`) (Google's AI coding agent), and `antigravity_review_response.md` next to it holds Claude's response to each. `fable_review.md` and `fable_review_response.md` do the same for Fable; a new reviewer gets its own pair.

- **One design per review.** Review each design on its own, and file the review and the response in that design's `review/` folder, never in `common/` or at the top level. If a review does cover several designs, divide it: each design's file gets its own findings, and a finding about files that belong to no design goes in every design's copy.
- **Variants stay with their design.** A review of a build or a board variant (for example `RowKraft/combined_usbc` or `updatedSimple/bow_smt`) goes in the main design's files, not in a folder of the variant's own.
- **The files in `common/` are indexes.** `common/<reviewer>_review.md` and `common/<reviewer>_review_response.md` have one row per review and design, linking to the per-design files, and the next free finding number. Add a row to both and raise the number when a review is filed; put no findings there.

All the per-design files have the same format:

- **Contents first:** a table with one row per review, newest at the top: date, linked title, finding numbers, and the commit it was made on. The review file also names the model.
- **One section per review, newest first:** add a new one above the older ones, with a `---` line between them. Don't rewrite older sections. Each starts with an anchor and a heading, and a review and its response use the same anchor and title:

      <a id="2026-12-10-both-designs"></a>

      ## 2026-12-10: Both designs (AG-1 to AG-30)

- **Headings inside a section** start at `###`.
- **Finding numbers carry on** from one review to the next across all designs, so each number (AG for Antigravity, FR for Fable) means one finding. The next free number is in the reviewer's index in `common/`. When several reviews run at the same time, have each number its findings from 1 with a letter for its design, and give them their AG or FR numbers when the reviews are filed, one design after another, with a note saying so.
- **Score kept:** after each review is checked, its results are added to "How each AI model did on reviews" in `common/SharedReviewSummary.md`.
- **The prompt last:** each section ends with the full prompt or request that started it, in a code block.

## Python

The scripts use a local environment in `.venv/`, which git ignores. To create it:

    python -m venv .venv
    .venv/Scripts/python -m pip install -r requirements.txt

For 3D parts (enclosure, mounts, models for KiCad) there is a second environment with [build123d](https://build123d.readthedocs.io/), a CAD library that writes STEP files. build123d 0.14 needs Python 3.11 to 3.14, so this one uses KiCad's bundled Python; recreate it if a KiCad update breaks it:

    "C:/Program Files/KiCad/10.0/bin/python.exe" -m venv .venv-cad
    .venv-cad/Scripts/python -m pip install -r requirements-cad.txt

Run scripts with `.venv/Scripts/python.exe -I`. The report scripts need no packages. The renders (`common/render`) need numpy and Pillow, and are several times faster with numba; the report build runs them with `.venv` (a worktree uses the main checkout's), or without one with KiCad's bundled Python (`C:/Program Files/KiCad/10.0/bin/python.exe`, or set `KICAD_PYTHON`), which has no numba. The images are the same.

## Building the report

The report is compiled from one section per design. Each design builds its own section into `designs/<design>/report/build/`; `report/build.py` puts the front matter, an overview written from every section's summary, and the sections together into `Boat Light Design Report.pdf`.

    python report/build.py                     recompile from each design's last built section
    python report/build.py --design d18650     rebuild that design's section, then recompile
    python designs/d18650/report/build_section.py    the same, run from the design
    python report/build.py --all               rebuild every section, then recompile
    python report/build.py --design d18650 --renders   also redo that design's renders

A section build updates the design's cost tables from `report/cost_model.py` (if the design has cost data), runs its renders (they only rerun when the light's data or the rendering code change, about 15 seconds per design, or 80 without numba; finished renders are kept in the main checkout's `report/build/render_cache/`, shared by all worktrees), fills in and converts `designs/<design>/report/section.md` and writes `build/summary.json`, which the overview reads. `report/build.py` warns when a section's inputs have changed since it was built.

`report/report.json` selects what the report covers:

- `designs`: folders under `designs/`, in report order.
- `options`: `combined` (two combined boards per boat), `split` (one nav and one stern board per boat), or both. A design with options of its own (updatedSimple) names them in its `design.json`, `cost_options`.
- `references`: bought lights to compare with, priced per pair.
- `title` and `pdf`: the report's title and the PDF's file name.

| Path | Holds |
| --- | --- |
| `report/front.md` | Title, contents, the overview's hand-written text; the list of designs, the comparison table and the brightness comparison are generated |
| `report/build.py` | The compiler and the command line |
| `report/report_check.py`, `report/built_from.json` | The pre-commit check that the report was built from the design files being committed, and the build's record of them (generated; commit it with the PDF) |
| `report/page_diff.py` | The changed text and pictures of only the changed pages of a generated PDF, against a commit |
| `report/section.py` | The steps of a section build, shared by every design |
| `report/mdconv.py` | The Markdown subset the report uses, and the charts |
| `report/cost_model.py` | The landed-cost model; `python report/cost_model.py --design NAME` prints a design's tables |
| `designs/<design>/report/section.md` | The design's section |
| `designs/<design>/report/build_section.py` | Builds the section; supplies the design's row of the overview |
| `designs/<design>/report/build/` | Built section, summary and renders (not in git) |
| `common/render/` | Renders of the light in its tube and on an eight, from the board's `optics` block in `board.json`: the combined board's if it has one, else the first board that does (updatedSimple: `bowstern_smt`). `make_usb_c_step.py` writes the boards' generic USB-C socket 3D model (run it with `.venv-cad`, see Python below) |

The sentences in a cost section that quote figures are written for one design with both options and RowKraft; the cost model lists any that no longer match. updatedSimple's section takes its figures from the data files instead: its `build_section.py` writes the cost tables, the chart and the list of open items into `report/build/`, and the cost model keeps the tables in `designs/updatedSimple/README.md` in step.

## KiCad

Open a board from its own folder, for example `designs/preliminary/combined/kicad/boatlight.kicad_pro`. Each project carries its own symbol and footprint libraries, found through `${KIPRJMOD}`.

## License

[MIT](LICENSE). It covers everything in this repo that is ours to license: the hardware design files, fab outputs, documents and reports as well as the code.

- **AI-generated content:** much of this repo was made with Claude, an AI model, under human direction. Some of it may not be protected by copyright. Where it isn't, no rights are claimed and you can use it freely; where it is, the MIT license applies.
- **Third-party content keeps its own terms:** symbols and footprints taken from KiCad's libraries are under the [KiCad library license](https://www.kicad.org/libraries/license/). RowKraft and other product names belong to their owners; this project is not affiliated with RowKraft.
- **No warranty:** no board has been built or tested yet, and nothing here is certified as a navigation light.
