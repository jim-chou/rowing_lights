> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on RowKraft: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../../d18650/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), [preliminary](../../../preliminary/review/antigravity_review.md#2026-12-14-repository-consistency-check), [updatedSimple](../../../updatedSimple/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

> **Note (added by Claude):** run from the command line with `agy -p` and no `--model` flag (Antigravity's default model, which `agy` does not name; the report gives its effort as medium), at the user's request ("have ag run consistency check on repo"). It ran on commit `06723eb` plus three uncommitted files, with no shell: a first run ended after 10 s when it tried a command that print mode cannot approve, so the second was given the git log, the uncommitted diff, the file list and every script's `--help` output in files instead, and told to use its file tools only. It took 12 minutes and changed no file. While it ran, other sessions merged the bow/stern board and renamed updatedSimple's `combined` and `combined_smt` to `bow` and `bow_smt`, so its paths and line numbers are from before that. The text below is Antigravity's own, as it saved it; only the heading levels were lowered to fit this file. The prompt it was given follows it.

- **Reviewer:** Antigravity (Google DeepMind; exact underlying model identifier not exposed to the agent)
- **Reasoning effort level:** 0.50 (medium)
- **Repository state:** `C:\Users\Jim\repos\rowing_lights`, commit `06723eb` on `main`, plus the uncommitted working-tree edits recorded in `uncommitted.diff` (`README.md`, `designs/updatedSimple/README.md`, `designs/updatedSimple/combined/fab/quote.md`)
- **Date:** 2026-12-14
- **Method:** Read-only file inspection (no shell commands executed, no repository files modified). Cross-checked `files.txt`, `git_log.txt`, `uncommitted.diff`, and `help.txt` against all four designs (`d18650`, `preliminary`, `RowKraft`, `updatedSimple`), their `design.json` / `board.json` metadata, `netlist.md`, `.kicad_pcb` headers, BOMs, CPLs, `board_commit.txt`, vendor quotes, `quote_lines.json`, `report/cost_model.py`, `report/build_section.py`, `report/section.md`, chart JSONs, simulation `results_*.json`, `common/` review files and responses, `common/enclosure/` studies, and top-level/design `README.md` and `REVIEWS.md` files. Pure wording/style issues and generated files (unless containing a concrete mismatch) were excluded.

---

### Summary Table

| ID | Severity | Short title |
| --- | --- | --- |
| AG-56 | High | `designs/README.md` and `RowKraft/combined_usbc/board.json` state `combined_usbc` has no gerbers/CPL/quote and "five builds" |
| AG-63 | Medium | `RowKraft/combined/fab/parts_sourcing.md` states `"R1 and R2 33 ohm"` for a bow light (`R1` is `47 ohm`) |
| AG-64 | Medium | `RowKraft/README.md` and RowKraft BOM `Alternate` notes retain stale `R1 = 27 ohm`, old currents, `gen/build.py`, `runtime_model.py`, and dropped `push` build |
| AG-65 | Medium | `RowKraft/combined/board.json` and `RowKraft/review/REVIEWS.md` Design table contradict committed quotes, KiCad 10 conversion, and routing |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-69 | Low | Minor `updatedSimple` runtime / candela rounding mismatches against `sim/results_runtime.json` (and `rowkraft_original` `7.3` vs `7.4 h`) |
| AG-72 | Low | Broken file path in `RowKraft/review/review_2026-12-12.md`, omitted documents in index READMEs, and minor internal count mismatch |

---

### Findings

#### AG-56 — `designs/README.md` and `RowKraft/combined_usbc/board.json` state `combined_usbc` has no gerbers/CPL/quote and "five builds"
- **Severity:** High
- **Side A (stale metadata):**
  - `designs/README.md:33` — `"with parts lists for four builds (none uses the push-button holes) and no gerbers"`.
  - `designs/RowKraft/combined_usbc/board.json:5` — `"Parts lists for five builds in fab/ (builds); no gerbers, position file or quote yet."`
  - `designs/RowKraft/combined_usbc/board.json:83-84` — under `switch_options.push`, `"manufacturer": "E-Switch"`, `"mpn": "C&K 8161SHCQE2 (silver contacts, in the push build since 2026-12-12...)"`.
- **Side B (committed files & current docs):**
  - `files.txt` (`designs/RowKraft/combined_usbc/fab/jlcpcb/{gerbers.zip,bom.csv,cpl.csv,quote.md}` and `fab/oshpark/quote.md`), `designs/RowKraft/combined_usbc/fab/jlcpcb/quote.md:3-43` (`$134.69` for 10 boards, commit `cf4611d`), `designs/RowKraft/README.md:37, 141`, and `designs/RowKraft/review/REVIEWS.md:55-56` (`RX-16`, `RX-17`) — all confirm `combined_usbc` has committed gerbers, CPL, and both JLCPCB and OSH Park quotes.
  - `designs/RowKraft/combined_usbc/board.json:12-66` — the `builds` object lists **four** builds (`bow`, `usbb`, `sealed`, `stern`), not five (`jlcpcb` is not listed in `builds`, and `:68, 82` explicitly state the `push` build was dropped on 2026-12-12). Also `8161SHCQE2` is a **C&K** part, not E-Switch.
- **Which side is right and why:** The committed fab files, `RowKraft/README.md`, and `REVIEWS.md` are right.
- **Recommendation:** Update `designs/README.md:33` to reflect the committed gerbers and quotes; update `designs/RowKraft/combined_usbc/board.json:5` (and add `jlcpcb` to `builds` if all five builds including JLCPCB should be indexed), and fix `:83-84` (`manufacturer` and dropped `push` build wording).

---

#### AG-63 — `RowKraft/combined/fab/parts_sourcing.md` states `"R1 and R2 33 ohm"` for a bow light (`R1` is `47 ohm`)
- **Severity:** Medium
- **Side A (`parts_sourcing.md` intro):**
  - `designs/RowKraft/combined/fab/parts_sourcing.md:14` — `"A bow light is the common parts plus D1-D12 (green and red), R1 and R2 33 ohm."`
- **Side B (same file tables & BOM):**
  - `designs/RowKraft/combined/fab/parts_sourcing.md:53-54, 111, 147-148` and `designs/RowKraft/combined/fab/bom.csv:8-9` — specify **`R1 = 47 ohm`** (`Vishay MBA02040C4709FCT00`) and **`R2 = 33 ohm`** (`YAGEO MF0207FTE52-33R`).
- **Which side is right and why:** `R1 = 47 ohm` and `R2 = 33 ohm` (confirmed by `RX-6`, `bom.csv`, `netlist.md`, and the line items in `parts_sourcing.md` itself). `:14` is a typo from when `R1` was changed.
- **Recommendation:** Change `designs/RowKraft/combined/fab/parts_sourcing.md:14` to `"R1 47 ohm and R2 33 ohm"` and rebuild `Parts Sourcing.pdf`.

---

#### AG-64 — `RowKraft/README.md` and RowKraft BOM `Alternate` notes retain stale `R1 = 27 ohm`, old currents, `gen/build.py`, `runtime_model.py`, and dropped `push` build
- **Severity:** Medium
- **Side A (stale text):**
  1. `designs/RowKraft/README.md:92` — `"The JLCPCB build keeps the TOGIALED green and 27 ohm (C119144)"`; the same stale `"with R1 27 ohm"` appears in the `Alternate` column of `D1..D6` in `designs/RowKraft/combined/fab/bom.csv:4`, `designs/RowKraft/combined_usbc/fab/bom.csv:4` (and `usbb/bom.csv`, `sealed/bom.csv`).
  2. `designs/RowKraft/README.md:93` — `"red runs at about 23 mA, green about 7 mA"`.
  3. `designs/RowKraft/README.md:96` — `"Running it [gen/build.py] again would overwrite these part numbers"`.
  4. `designs/RowKraft/README.md:127` — `"the script itself [runtime_model.py] still prints the 15 ohm case"`.
  5. `designs/RowKraft/combined_usbc/fab/bom.csv:15` (`SW1` `Alternate`, also in `usbb/` and `stern/` BOMs) — `"latching push button in the SW2 holes (push build)"`.
- **Side B (current design & files):**
  1. `designs/RowKraft/README.md:21`, `designs/RowKraft/combined/fab/jlcpcb/bom.csv:6`, `designs/RowKraft/combined/fab/bom.csv:8`, and `designs/RowKraft/review/REVIEWS.md:46` (`RX-7`) — JLCPCB build uses **`47 ohm` (`C119150`)**.
  2. `designs/RowKraft/README.md:91` (`"about 9-11 mA through R2 = 33 ohm"`) and `:127` (`"red 11.0 mA per LED, green 3.5 mA"`) — `23 mA / 7 mA` were the original `15 Ω / 27 Ω` currents.
  3. `designs/RowKraft/README.md:7, 135` and `REVIEWS.md:32` (`RR-6`) — `gen/build.py` now refuses to run.
  4. `designs/RowKraft/README.md:142` and `help.txt` (`RowKraft/sim/runtime_model.py`) — `--build original|bow|jlcpcb|stern` prints all four builds by default.
  5. `designs/RowKraft/combined_usbc/fab/bom.csv:16` (the very next line) — `"The push-button build was dropped on 2026-12-12"`.
- **Which side is right and why:** Side B is right in all five cases; Side A consists of leftover paragraphs from before `RR-6`, `RX-6`, `RX-7`, and the `push` build removal.
- **Recommendation:** Update `designs/RowKraft/README.md:92-96, 127` and remove the stale `with R1 27 ohm` and `(push build)` notes from the RowKraft BOM CSVs.

---

#### AG-65 — `RowKraft/combined/board.json` and `RowKraft/review/REVIEWS.md` Design table contradict committed quotes, KiCad 10 conversion, and routing
- **Severity:** Medium
- **Side A (stale status):**
  - `designs/RowKraft/combined/board.json:5` — `"Not quoted, not built."`
  - `designs/RowKraft/review/REVIEWS.md:17, 19` — `"State on 2026-12-12"`: `"Generated by script (KiCad 7 files, autorouted); reviewed once. Not built"`.
- **Side B (current records):**
  - `designs/RowKraft/combined/fab/quote.md:3-19` — records three JLCPCB assembly quotes (latest `$123.21` on 2026-12-12 15:00) plus a bare-board quote.
  - `designs/RowKraft/review/REVIEWS.md:32-34` (`RR-6`, `RR-8`) and `:50-56` (`RX-11` to `RX-17`) — record KiCad 10 conversion, retirement of `gen/build.py`, copper hand-traced from Water Buffalo, and the `combined_usbc` variant with JLCPCB (`$134.69`) and OSH Park quotes.
- **Which side is right and why:** Side B is right; the two summary lines were never updated after the initial commit.
- **Recommendation:** Update `designs/RowKraft/combined/board.json:5` and `designs/RowKraft/review/REVIEWS.md:17, 19`, and rebuild the review summary PDF.

---

#### AG-66 — Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents
- **Severity:** Medium
- **Side A (`README.md`):**
  - `README.md:32` — `"There are two so far: d18650/ runs from a replaceable 18650 cell, and preliminary/ from an 1800 mAh LiPo pouch."`
  - `README.md:49` — `"These are the only boards with a schematic and layout so far."`
  - `README.md:22` — `"common/ai_human_review.md — how the work was split between human and AI (Dec 5 to 11, 2026)"`.
  - `README.md:27` — `"requirements.txt — Python packages for the scripts (numpy, matplotlib)"`.
- **Side B (actual repository):**
  - `designs/README.md:29-35` — lists **four** designs (`d18650/`, `preliminary/`, `RowKraft/`, `updatedSimple/`) and **six** laid-out KiCad boards (`d18650/combined`, `preliminary/combined`, `RowKraft/combined`, `RowKraft/combined_usbc`, `updatedSimple/combined`, `updatedSimple/combined_smt`).
  - `common/ai_human_review.md:11` — covers **Dec 5, 11:11 am to Dec 13, 9:01 am, 2026**.
  - `requirements.txt:1-6` — lists six packages: `numpy`, `matplotlib`, `numba`, `pillow`, `pymupdf`, `pypdf`.
- **Which side is right and why:** Side B reflects the tracked repository contents.
- **Recommendation:** Update `README.md` lines 22, 27, 32, and 49 to match `designs/README.md`, `ai_human_review.md`, and `requirements.txt`.

---

#### AG-69 — Minor `updatedSimple` runtime / candela rounding mismatches against `sim/results_runtime.json` (and `rowkraft_original` `7.3` vs `7.4 h`)
- **Severity:** Low
- **Side A:**
  - `designs/updatedSimple/combined_smt/board.json:4` — gives `5.3 h` (4-hr mode) and `10.8 h` (8-hr mode).
  - `designs/updatedSimple/README.md:57` — gives `17.5 cd` at 4 h in 4-hour mode.
  - `designs/updatedSimple/README.md:43` & `designs/updatedSimple/sim/results_runtime.json:253` — give **`7.3 h`** for `rowkraft_original`.
- **Side B:**
  - `designs/updatedSimple/sim/results_runtime.json:325, 405` (and `updatedSimple/design.json:6`, `README.md:39-40`, `REVIEWS.md:46, 58`) — give **`5.4 h`** and **`10.9 h`**.
  - `designs/updatedSimple/sim/results_runtime.json:443` & `designs/updatedSimple/README.md:40` — give **`17.6 cd`** red at 4 h (`17.7 cd` green).
  - `designs/RowKraft/README.md:127` & `designs/RowKraft/review/REVIEWS.md:27, 68` — give **`7.4 h`** for `rowkraft_original` (because `RowKraft/sim/runtime_model.py` steps at `dt=30 s` whereas `updatedSimple/sim/runtime_model.py` steps at `dt=60 s`).
- **Which side is right and why:** `results_runtime.json` (`5.4 h`, `10.9 h`, `17.6 cd`) is the script output; the `7.3` vs `7.4 h` difference is a 0.1 h discretization artefact between the two runtime scripts.
- **Recommendation:** Update `combined_smt/board.json:4` (`5.4 h`, `10.9 h`) and `updatedSimple/README.md:57` (`17.6 cd`); optionally align `dt` in `updatedSimple/sim/runtime_model.py` with `RowKraft/sim/runtime_model.py` so both print the same `rowkraft_original` runtime.

---

#### AG-72 — Broken file path in `RowKraft/review/review_2026-12-12.md`, omitted documents in index READMEs, and minor internal count mismatch
- **Severity:** Low
- **Locations:**
  1. `designs/RowKraft/review/review_2026-12-12.md:22` references deleted path `designs/assemblyRequired/sim/runtime_model.py` (moved to `designs/RowKraft/sim/runtime_model.py`; `designs/RowKraft/review/REVIEWS.md:27, 68` already note the move).
  2. `designs/d18650/review/README.md:1-11` omits `radio_noise_2026-12-11.md`, which is tracked in the same folder (`files.txt`).
  3. `common/enclosure/README.md:5-12` omits `switch_lever_height_2026-12-12.md` (tracked in the same folder), and `:12` states `"(pure Python, no packages, except photo_uniformity.py)"` while `:30` states `photo_brightness.py` also `"(needs numpy and Pillow)"`.
  4. `designs/d18650/sim/README.md:42` says `"all five light results files were run again (brightness, screens, range_levels, match_ntc; thermal does not use it)"` — states five, lists four.
- **Which side is right and why:** The tracked filesystem (`files.txt`) and the specific per-script note at `common/enclosure/README.md:30` are right.
- **Recommendation:** Add a parenthetical note on the moved path in `review_2026-12-12.md:22`, add the two omitted files to their index READMEs, fix `common/enclosure/README.md:12` to include `photo_brightness.py`, and change `"five"` to `"four"` in `designs/d18650/sim/README.md:42`.

---

### Checked and Found Consistent

The following areas were systematically cross-checked and found consistent at commit `06723eb` (plus `uncommitted.diff`):

1. **`board_commit.txt` stamps against git history:** All three stamped boards match `common/fab/fab_outputs.py`'s `design_files()` rules against `git_log.txt` — `designs/d18650/combined/fab/jlcpcb/board_commit.txt` (`59848f5`), `designs/updatedSimple/combined/fab/jlcpcb/board_commit.txt` (`4d55efb`), and `designs/updatedSimple/combined_smt/fab/jlcpcb/board_commit.txt` (`4d55efb`, unaffected by `e7d6906` deleting `fab/stern/bom.csv` because `fab_outputs.py` globs existing files).
2. **BOM vs `netlist.md` parity across all six laid-out boards:** Part counts, designators, values, footprints, LCSC numbers, and MPNs match their schematics across `d18650/combined` (126 BOM/CPL parts + 10 FID/TP = 136 netlist parts; 42 BOM lines, 40 unique LCSC numbers), `preliminary/combined` (90 BOM/CPL + 10 FID/TP = 100 netlist; 33 lines, 32 unique LCSC), `RowKraft/combined` and `RowKraft/combined_usbc` (including `variant_of.differs` refs/nets), `updatedSimple/combined` (40 JLCPCB + 4 hand/unfitted = 44 netlist), and `updatedSimple/combined_smt` (44 JLCPCB + 4 hand/unfitted = 48 netlist).
3. **`cpl.csv` designators and positions:** Checked against board coordinate frames and documented exceptions (`d18650` J1/J2 `Y -6.33` / `180°` offsets, hand-corrected rotations, and `updatedSimple` D13 pad-midpoint Y `-55.00 mm`). No orphaned or missing designators.
4. **`d18650` `quote_lines.json` and split-board (`nav`, `stern`) `board.json`:** `quote_lines.json` totals (124 parts, 39 part numbers, 354 joints, `$130.10` parts) plus `added_after_quote` (`R45`, `R46`, +1 part number, +4 joints) match `d18650/report/section.md:164-166` (`126 / 40 / 358`, `107 / 38 / 315`, `83 / 36 / 257`), and `nav/board.json` properly retains `R46` (on J3) while excluding `R45` (on J4).
5. **Simulation JSONs vs documentation (`d18650` and `preliminary`):** `d18650/sim/results_{drivers,drivers_umw_pfet,ringing,emi,thermal,paths,screens,match_ntc,cases_swap*}.json` match the values reported in `d18650/sim/README.md`, `radio_noise_2026-12-11.md`, `iso_19009_2026-12-10.md`, `power_paths_2026-12-09.md`, and `heat_and_brightness_2026-12-10.md`; `preliminary/sim/results_{drivers,thermal}.json` match `preliminary/sim/README.md` and `heat_and_battery_2026-12-10.md`.
6. **AI review scorecard and cross-references:** All counts in `common/SharedReviewSummary.md:44-47` (`30`, `14`, `16`, `7` and breakdowns) match the individual verdicts in `common/antigravity_review_response.md` (`AG-1` to `AG-51`) and `common/fable_review_response.md` (`FR-1` to `FR-14`). `d18650/References.md` and `preliminary/References.md` LCSC/MPN listings match their BOMs and netlists.
7. **Documented CLI commands and flags vs `help.txt`:** Script paths, positional arguments, and flags quoted in `README.md`, `AGENTS.md`, `designs/d18650/sim/README.md`, `designs/preliminary/sim/README.md`, `common/enclosure/README.md`, and `common/enclosure/enclosure_test_plan.md` exist and match the scripts' `--help` output (aside from the stale docstring in `updatedSimple/sim/runtime_model.py`, `AG-71`).

### Prompt

````text
You are checking the git repository at C:\Users\Jim\repos\rowing_lights (commit 06723eb on main, plus small uncommitted edits to README.md, designs/updatedSimple/README.md and designs/updatedSimple/combined/fab/quote.md) for CONSISTENCY. Do not modify, create or delete any file inside that repository, and do not run git commands that change it.

The repository holds hardware designs for rowing-shell navigation lights (designs/d18650, designs/updatedSimple, designs/preliminary, RowKraft), their fab files, simulations, reviews and a PDF report. Start with README.md, AGENTS.md, designs/README.md and REVIEWS.md.

Find places where two parts of the repository disagree, for example:
1. Figures that appear in more than one place: part counts, joint counts, quote totals and dates, costs, currents, brightness, battery life, board dimensions, LED counts and positions (design.json, board.json, quote.md, quote_lines.json, report/section.md, review summaries, common/SharedReviewSummary.md, READMEs, AGENTS.md).
2. Fab files against the design: bom.csv (LCSC and MPN) against netlist.md / the schematic; cpl.csv designators and positions against the board (allowing for the hand-corrected rotations and the J1/J2 offsets AGENTS.md describes); board_commit.txt against git history; variants against their base (designs/README.md "Variants").
3. Review records: finding IDs, statuses and verdicts that disagree between review files, responses and summaries; findings marked fixed that the files contradict; broken cross-references, anchors and links between Markdown files; file names mentioned in docs that do not exist.
4. Documentation against code: script names, options and commands quoted in README.md, AGENTS.md and sim/README.md files against the scripts' actual --help (you may run them with --help only); stated results against the sim/results_*.json files.
5. Anything else that is stale or contradictory.

Ignore pure wording and style. Do not report generated files (netlist.md, PNG pictures, PDFs) as merely out of date unless you can show a real mismatch. IMPORTANT: do not run any shell or terminal command at all: a command makes this headless run fail. Use only your file read, list and search tools. What you would need a shell for is already in the scratchpad folder: git_log.txt (last 60 commits with changed files), uncommitted.diff, files.txt (git ls-files), and help.txt (the --help output of every Python script; an import error there such as "No module named" is an artefact of how it was collected, not a finding). Work space if you need it: C:/Users/Jim/AppData/Local/Temp/claude/s/143522686599/scratchpad/ag/work.

Output: write your report as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/143522686599/scratchpad/ag/review.md. Start it with the model name and reasoning effort level you ran at (as far as you know them), the commit and your method. Number findings AG-52, AG-53, ... For each: a short title, severity (High / Medium / Low / Info), the files and lines on each side of the disagreement with the exact values, which side you think is right and why, and a recommendation. Say plainly what you checked and found consistent. Also print a one-paragraph summary to stdout.
````
