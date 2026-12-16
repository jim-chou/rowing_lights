> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on d18650: AG-52, AG-53, AG-60, AG-61, AG-62, AG-66, AG-68, AG-72, AG-73. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [preliminary](../../../preliminary/review/antigravity_review.md#2026-12-14-repository-consistency-check), [RowKraft](../../../RowKraft/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), [updatedSimple](../../../updatedSimple/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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
| AG-52 | High | OSRAM red LED `C17189008` footprint / polarity directly contradicts between `updatedSimple` and `d18650` |
| AG-53 | High | `d18650/report/chart_landed_cost.json` title and crossover markers contradict its own data rows and `section.md` |
| AG-60 | Medium | Stale cost and crossover figures in `d18650` and `preliminary` prose, charts, and `SharedReviewSummary.md` |
| AG-61 | Medium | `d18650/report/build_section.py` contradicts `design.json` and `section.md` on stern white intensity basis ("scaled, not modelled, typical white") |
| AG-62 | Medium | `d18650/report/section.md` Summary states fully diffusing walls give `4.3–7.0 cd` and "just passes", contradicting its own Visibility table (`4.00 cd` at 35%) |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-68 | Low | `d18650/design.json` contradicts itself on BT1's 3D model and states tube length is unmeasured |
| AG-72 | Low | Broken file path in `RowKraft/review/review_2026-12-12.md`, omitted documents in index READMEs, and minor internal count mismatch |
| AG-73 | Low | Stale `updated:` front matter, simulation last-run dates, and `1.09` vs `1.08` ratio in review summaries |

---

### Findings

#### AG-52 — OSRAM red LED `C17189008` footprint / polarity directly contradicts between `updatedSimple` and `d18650`
- **Severity:** High
- **Side A (`updatedSimple`):**
  - `designs/updatedSimple/combined_smt/fab/jlcpcb/bom.csv:4` — `D7..D12, D20..D25` (`C17189008`, OSRAM DURIS E 2835 red `GR JTLPS1.23-G7H4-45-1-150-R33`) assigned footprint `LED_PLCC_2835_REV`.
  - `designs/updatedSimple/combined_smt/kicad/netlist.md:29-40, 61-78` — places all 12 red LEDs on `RowKraft:LED_PLCC_2835_REV` (`pad 1` small = cathode, `pad 2` large = anode).
  - `designs/updatedSimple/README.md:55` & `designs/updatedSimple/review/REVIEWS.md:46` (`UX-10`) — `"Its large pad is the anode, as on the TUOZHAN part it replaces, so it keeps the LED_PLCC_2835_REV footprint"`.
- **Side B (`d18650`):**
  - `designs/d18650/review/led_requirements_2026-12-13.md:159` — for the exact same part `GR JTLPS1.23-G7H4-45-1-150-R33 (C17189008)`, states: `"The footprint changes from LED_PLCC_2835_REV to the plain one on 12 parts (polarity)"` (and notes at `:186`, `"its datasheet was not read"`).
- **Which side is right and why:** `updatedSimple` (`README.md:55`) explicitly checked OSRAM's `GR JTLPS1.23` polarity (AlInGaP red DURIS E 2835 puts the anode on the large thermal pad, unlike OSRAM's InGaN white DURIS E 2835 `GW JTLPS1.EM` where the large pad is the cathode), whereas `led_requirements_2026-12-13.md:186` admits its datasheet was not read. However, because `combined_smt` has not yet been through JLCPCB's placement preview after `UX-10`, a polarity mistake would assemble all 12 red LEDs backwards.
- **Recommendation:** Correct `designs/d18650/review/led_requirements_2026-12-13.md:159` to match the verified datasheet polarity, and confirm `GR JTLPS1.23` cathode/anode orientation against both the OSRAM datasheet and JLCPCB's 2D/3D placement preview before ordering `combined_smt`.

---

#### AG-53 — `d18650/report/chart_landed_cost.json` title and crossover markers contradict its own data rows and `section.md`
- **Severity:** High
- **Side A (`chart_landed_cost.json` title & markers):**
  - `designs/d18650/report/chart_landed_cost.json:2` — `"title": "Option A beats RowKraft from about 11 boats; Option B is cheapest from about 17"`
  - `designs/d18650/report/chart_landed_cost.json:93-109` — markers placed at `x: 11` (`"A beats RowKraft from ≈ 11 boats"`), `x: 13` (`"B beats RowKraft from ≈ 13 boats"`), and `x: 17` (`"B beats A from ≈ 17 boats"`).
- **Side B (`chart_landed_cost.json` rows & `section.md`):**
  - `designs/d18650/report/chart_landed_cost.json:57-61` — at `boats: 20`, `"A: Combined": 66.08` is still cheaper than `"B: Split": 66.2` (so Option B has not yet beaten Option A at 20 boats, let alone 17).
  - `designs/d18650/report/section.md:176` — `"Option A beats RowKraft from about 12 boats ($75.70 against $76.68 per boat) and Option B from about 14 ($76.42 against $76.55). Option B overtakes Option A at about 21 boats ($65.32 against $65.49)"`.
- **Which side is right and why:** `rows` and `section.md:176` are right. `report/cost_model.py --write` updates `rows` from the current Dec 10 Amphenol USB-C quote + R45/R46 + 35% duty, leaving `title` and `markers` stale from an earlier pre-Amphenol quote.
- **Recommendation:** Update `title` and `markers` in `designs/d18650/report/chart_landed_cost.json` to `12`, `14`, and `21` boats, and rebuild the report.

---

#### AG-60 — Stale cost and crossover figures in `d18650` and `preliminary` prose, charts, and `SharedReviewSummary.md`
- **Severity:** Medium
- **Side A (stale prose / markers):**
  - **d18650:** `designs/d18650/report/section.md:30` (Summary) — `"about $81 per boat delivered at 10 boats with two combined boards (Option A), $91 with a nav and a stern board (Option B); at 50 boats $58 and $53 ... Option B from about 15"`.
  - `designs/d18650/review/REVIEWS.md:182` — `"At 10 boats A $81.18, B $90.64 per boat delivered"`.
  - `common/SharedReviewSummary.md:34` (`CM-5`) — `"preliminary ... B beats A from about 13; d18650 ... B from about 15"`.
  - **preliminary:** `designs/preliminary/report/section.md:36` (`"From about 13 boats up, Option B is cheapest"`), `:157` (`"From about 13 boats, Option B is the cheapest of the three"`), `:183` (`"From about 13 boats up, Option B is cheaper"`), and `designs/preliminary/report/chart_landed_cost.json:2, 97` (`"Option B from there up"` / `"A and B both beat RowKraft, and B beats A, from ≈ 13 boats"`).
- **Side B (current `cost_model.py` tables & crossover prose):**
  - **d18650:** `designs/d18650/report/section.md:174, 176, 241, 246` — at 10 boats **`$80.43`** (`$80`) and **`$89.76`** (`$90`); at 50 boats **`$57.37`** (`$57`) and **`$51.84`** (`$52`); Option B beats RowKraft from **14** boats (`$76.42` against `$76.55`).
  - **preliminary:** `designs/preliminary/report/section.md:30` (`"Option A costs less below about 14 boats ... From about 14 boats up, Option B costs less"`) and `:156` (`"Below about 14 boats, Option A is cheaper than Option B"`). Since Option A also beats RowKraft at 13 boats (`:36, 158, 184`) while staying cheaper than Option B below 14 boats, Option A is cheapest at 13 boats and Option B becomes cheapest at **14**, not 13.
- **Which side is right and why:** The `cost_model.py` tables (`section.md:174-176` for d18650; `:30, 156` for preliminary) reflect the current 35% duty rate (`CM-6`) and R45/R46 additions. The d18650 Summary (`:30`) and `REVIEWS.md:182` still show pre-35%-duty figures (`d18650/design.json:239` sets `"cost_text_checked": false`).
- **Recommendation:** Update `d18650/report/section.md:30` (`$80` / `$90`, `$57` / `$52`, `14`), `d18650/review/REVIEWS.md:182` (`$80.43` / `$89.76`), `common/SharedReviewSummary.md:34` (`14` for both), and reconcile preliminary's 13 vs 14 crossover wording across `preliminary/report/section.md:36, 157` and `preliminary/report/chart_landed_cost.json:2, 97`.

---

#### AG-61 — `d18650/report/build_section.py` contradicts `design.json` and `section.md` on stern white intensity basis
- **Severity:** Medium
- **Side A (`build_section.py`):**
  - `designs/d18650/report/build_section.py:85-86` — generates the report Overview table row: `"white roughly {w['dead_astern_cd']} cd (scaled, not modelled). Dimmest grade red, typical white"`.
- **Side B (`design.json` & `section.md`):**
  - `designs/d18650/design.json:86` — `"white_cd_basis": "modelled with sim/screens.py (2026-12-13, with the opaque cap), least over the 135 deg stern arc, lowest brightness group (90 lm per face)"`.
  - `designs/d18650/report/section.md:87` — `"The same model (sim/screens.py), least over the 135° arc, the lowest brightness group"`.
- **Which side is right and why:** `design.json:86` and `section.md:87` are right; stern white was modelled in `sim/screens.py` with the opaque cap using the lowest brightness group (90 lm/face), replacing the earlier scaled typical-white estimate.
- **Recommendation:** Update `designs/d18650/report/build_section.py:85-86` to state that stern white is modelled with the opaque cap on the lowest brightness group, and rebuild the report.

---

#### AG-62 — `d18650/report/section.md` Summary states fully diffusing walls give `4.3–7.0 cd` and "just passes", contradicting its own Visibility table (`4.00 cd` at 35%)
- **Severity:** Medium
- **Side A (`section.md` Summary):**
  - `designs/d18650/report/section.md:25` — `"with a fully diffusing tube wall it gives 4.3–7.0 cd and just passes."`
- **Side B (`section.md` Visibility table & review docs):**
  - `designs/d18650/report/section.md:103-105` (updated 2026-12-13 for the opaque cap) — fully diffusing walls give `6.83 cd` (75%), `5.22 cd` (50%), and **`4.00 cd` (35%)** at 25 °C.
  - `designs/d18650/review/REVIEWS.md:114` (`DO-3`) & `designs/d18650/review/heat_and_brightness_2026-12-10.md:9` — explicitly state `"a fully diffusing 35 % wall no longer reaches 4.3 cd at 25 °C"`.
- **Which side is right and why:** The Visibility table (`:103-105`) and `DO-3` reflect the 2026-12-13 opaque-cap simulation (`results_brightness.json`); `:25` still quotes the pre-cap `4.3–7.0 cd` range.
- **Recommendation:** Update `designs/d18650/report/section.md:25` to `4.0–6.8 cd` (passing on 50% and 75% fully diffusing walls, falling just below 4.3 cd on the 35% wall).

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

#### AG-68 — `d18650/design.json` contradicts itself on BT1's 3D model and states tube length is unmeasured
- **Severity:** Low
- **Side A (`design.json`):**
  - `designs/d18650/design.json:129` (`battery.holder_placement`) — `"3D model: the KiCad Keystone 1042 STEP, rotated 180 degrees, used as a stand-in (MYOUNG supplies none; same body and pad spacing)."`.
  - `designs/d18650/design.json:120` (`enclosure.cylinder.source`) — `"length 115 an estimate, not yet measured"`.
- **Side B (same file & enclosure measurements):**
  - `designs/d18650/design.json:199` (`manufacturing.placement`) — `"BT1's 3D model replaced the same day [2026-12-09] with a project VRML model of the MYOUNG holder (3dmodels/BatteryHolder_MYOUNG_BH-18650-B1BA002.wrl, built from the drawing), so renders no longer show the Keystone 1042 stand-in's two extra posts"` (confirmed present in `files.txt`).
  - `common/enclosure/tube_measurements_2026-12-12.md:14-16` — measured tube outside length `113.5 ± 0.25 mm` cap off (`117.6 ± 0.25 mm` cap on), while noting inside length (`A4`) is still unmeasured.
- **Which side is right and why:** `design.json:199` and `tube_measurements_2026-12-12.md` are current.
- **Recommendation:** Update `design.json:129` to reference `3dmodels/BatteryHolder_MYOUNG_BH-18650-B1BA002.wrl`, and clarify `:120` as `"inside length 115 an estimate (outside measured 113.5 mm cap off, 117.6 mm cap on)"`.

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

#### AG-73 — Stale `updated:` front matter, simulation last-run dates, and `1.09` vs `1.08` ratio in review summaries
- **Severity:** Low
- **Side A (stale dates & figure):**
  - `common/SharedReviewSummary.md:4` — `updated: 2026-12-11`, despite 2026-12-12 (`CS-3`, `CM-6`) and 2026-12-13 (`AG-45` to `AG-51`) entries in `:35, 44-47`.
  - `designs/d18650/review/REVIEWS.md:4` (`updated: 2026-12-11`), `:17` (`State on 2026-12-10`), and Appendix Simulations table `:157, 160, 162, 163` (`Last run: 2026-12-11` for `paths.py`, `thermal.py`, `range_levels.py`, `match_ntc.py`), plus `:162` (`"1.09 with the jumper"`).
- **Side B (actual commit dates & current JSON):**
  - `git_log.txt` — `aec3533`, `147b109`, `0d5a0d4` reran `paths.py`, `thermal.py`, `range_levels.py`, and `match_ntc.py` on **2026-12-13** (after the measured tube diameter, opaque cap, and `DL-28` QR-code via removals).
  - `designs/d18650/sim/results_range_levels.json:332` and `designs/d18650/report/section.md:148` — green-over-red dead ahead at 25 °C with the 8-hour jumper is **`1.08`** (not `1.09`).
- **Which side is right and why:** The git log, `results_range_levels.json:332`, and `section.md:148` are right.
- **Recommendation:** Update the `updated:` dates, `State on` heading, `Last run` dates, and `1.09` → `1.08` in `common/SharedReviewSummary.md` and `designs/d18650/review/REVIEWS.md`, then regenerate the PDFs with `python report/review_summary.py`.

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
