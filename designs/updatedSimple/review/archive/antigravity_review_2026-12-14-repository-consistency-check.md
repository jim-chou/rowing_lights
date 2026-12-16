> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on updatedSimple: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../../d18650/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), [preliminary](../../../preliminary/review/antigravity_review.md#2026-12-14-repository-consistency-check), [RowKraft](../../../RowKraft/review/archive/antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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
| AG-54 | High | `designs/README.md` misattributes `updatedSimple` IP2312U quotes (`$169.40`, `$144.93`) to the TP4056 charger |
| AG-55 | High | `designs/updatedSimple/review/REVIEWS.md` contradicts the current design on charger, review state, `F1`, and change log |
| AG-57 | Medium | `updatedSimple` `combined_smt` re-quote estimate (`~$130`, "$20 cheaper") and brightness ratio contradict `UX-10` (`+$34`, 17 lines / 44 parts) |
| AG-58 | Medium | `updatedSimple` TP4056 quote (`$150.84` / `$34.40`) and checked `U1` preview are contradicted by four stale locations (plus `20.8` vs `21.1 cd` green) |
| AG-59 | Medium | `updatedSimple` `combined` DRC error count disagrees (`6` vs `8`) and `combined/board.json` still lists `MF-R250` for `fab/jlcpcb/` |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-69 | Low | Minor `updatedSimple` runtime / candela rounding mismatches against `sim/results_runtime.json` (and `rowkraft_original` `7.3` vs `7.4 h`) |
| AG-70 | Low | `updatedSimple` `F1` clearance note cites stale neighbors (`"against D7 and D27"`) after LEDs moved to the bow edge |
| AG-71 | Low | `updatedSimple/sim/runtime_model.py` `--help` docstring and fuse comment contradict `design.json` and current BOMs |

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

#### AG-54 — `designs/README.md` misattributes `updatedSimple` IP2312U quotes (`$169.40`, `$144.93`) to the TP4056 charger
- **Severity:** High
- **Side A (`designs/README.md`):**
  - `designs/README.md:34` — `"charger changed to a TP4056 at 1 A the same day; both quoted at JLCPCB with the new charger ($169.40 and $144.93 for 10 assembled)"`.
- **Side B (`quote.md` files):**
  - `designs/updatedSimple/combined/fab/quote.md:3-22` (uncommitted edit) — with the **TP4056**, `combined` quoted at **`$150.84`** for 10 boards (2026-12-13 22:55). `$169.40` (`:32-51`) is the earlier 14:10 quote for the **IP2312U** switching charger.
  - `designs/updatedSimple/combined_smt/fab/quote.md:3-21` — `$144.93` is the 14:25 quote for the **IP2312U** charger; `combined_smt` has not yet been re-quoted with the TP4056 (or after `UX-10`).
- **Which side is right and why:** The `quote.md` files are the primary quote records; `$169.40` and `$144.93` are unmistakably IP2312U quotes (`L1`, `C3-C6`, `R9-R12`, `TH1` listed in their component lines).
- **Recommendation:** Update `designs/README.md:34` to state that `combined` quoted at `$150.84` with the TP4056 (down from `$169.40` with the IP2312U), while `combined_smt` was last quoted at `$144.93` with the IP2312U and has not been re-quoted since the TP4056 and `UX-10` LED/mode-jumper changes.

---

#### AG-55 — `designs/updatedSimple/review/REVIEWS.md` contradicts the current design on charger, review state, `F1`, and change log
- **Severity:** High
- **Side A (`designs/updatedSimple/review/REVIEWS.md`):**
  - `:12` — `"This design's prefixes are UR- (review findings; none yet)"`.
  - `:19` (Design table) — `"the d18650 board's switching charger at 1.35 A ... Not reviewed, not built"`.
  - `:43` (`UX-7`) — `"no heat estimate for U1 at 1.35 A ... and the JLCPCB build's MF-R250"`.
  - `:60-66` (`Design changes` appendix) — stops at commit `bec306d` (early 2026-12-13 IP2312U change).
- **Side B (same file, BOMs, and git history):**
  - `designs/updatedSimple/review/REVIEWS.md:25-31` — directly below `:12` and `:19`, lists five review findings `UR-1` through `UR-5` from `AG-45` to `AG-51`.
  - `designs/updatedSimple/combined/fab/bom.csv:9, 19` and `designs/updatedSimple/combined/fab/jlcpcb/bom.csv:7, 13` — `U1` is **TP4056 linear charger at 1 A** (`C16581`) and `F1` is **Bourns MF-R185** (`C208484`), not IP2312U at 1.35 A or MF-R250.
  - `git_log.txt` — commits `f1f59a1` through `06723eb` (TP4056 switch, D13 move, LED move to bow edge, AG-45..51 fixes, UX-10, QR codes/labels, stern build add/remove) all occurred after `bec306d`.
- **Which side is right and why:** The BOMs, `UR-1..UR-5` table, and git history reflect the actual design; the header/summary rows and `UX-7` text were missed during later edits.
- **Recommendation:** Update `designs/updatedSimple/review/REVIEWS.md` lines 12, 19, 43 (`UX-7` to note TP4056 at 1 A and `MF-R185`), and append the post-`bec306d` commits to the Design changes table, then run `python report/review_summary.py`.

---

#### AG-57 — `updatedSimple` `combined_smt` re-quote estimate (`~$130`, "$20 cheaper") and brightness ratio contradict `UX-10` (`+$34`, 17 lines / 44 parts)
- **Severity:** Medium
- **Side A (stale pre-`UX-10` estimates):**
  - `designs/updatedSimple/README.md:78` — `"with the TP4056 on both, expect it about $20 cheaper per 10"`.
  - `designs/updatedSimple/README.md:79` — `"about half the through-hole build JLCPCB can fit, and about 40 % of the through-hole board with the Cree ovals"`.
  - `designs/updatedSimple/README.md:80` — `"with the TP4056 (six fewer part numbers) expect about $130 for 10"`.
  - `designs/updatedSimple/combined_smt/fab/quote.md:3` — `"The parts and part-number counts are back to those of the 01:00 quote below [14 lines, 40 parts] ... expect about $130 for 10"` and `"no L1, C3 to C6, R9 to R12 or TH1"`.
  - `designs/updatedSimple/design.json:6` — `"expect about $150 and $130"`.
- **Side B (post-`UX-10` BOM, notes, and simulation):**
  - `designs/updatedSimple/combined_smt/fab/jlcpcb/bom.csv` — now has **17 BOM lines and 44 parts**, including reused `R9` (2.7 Ω) and `R10` (3.9 Ω), added headers `J4`/`J5`, and OSRAM reds `C17189008`.
  - `designs/updatedSimple/README.md:61` and `designs/updatedSimple/review/REVIEWS.md:46` (`UX-10`) — state `UX-10` adds about **`$2.75` a board in parts plus 4 feeder fees (~`$34` for 10 boards)**. Starting from ~$130, that puts `combined_smt` around **`~$164` for 10** — roughly **$13 more** than `combined`'s `$150.84`, not $20 cheaper.
  - `designs/updatedSimple/sim/results_runtime.json:379-380, 443-444` (vs `:67-68, 147-148`) — at 8 h in 8-hour mode, `combined_smt` gives **`9.3 cd` red / `9.6 cd` green**, which is **73%** of `main_jlcpcb` (`12.8 cd`) and **58%** of `main` (`16.1 cd`) — not "about half" and "40%" (those were the pre-`UX-10` 6.8 cd ratios). In 4-hour mode it gives `17.6 cd` at 4 h.
- **Which side is right and why:** `combined_smt/fab/jlcpcb/bom.csv`, `results_runtime.json`, and the `UX-10` notes are current (commit `531e7d1`); the summary paragraphs and `combined_smt/fab/quote.md:3` were not updated after `UX-10`.
- **Recommendation:** Update `designs/updatedSimple/README.md:78-80`, `designs/updatedSimple/combined_smt/fab/quote.md:3`, and `designs/updatedSimple/design.json:6` to reflect the post-`UX-10` part/line count (17 lines, 44 parts), expected cost (~$164 for 10, slightly more than `combined`), and updated brightness percentages.

---

#### AG-58 — `updatedSimple` TP4056 quote (`$150.84` / `$34.40`) and checked `U1` preview are contradicted by four stale locations (plus `20.8` vs `21.1 cd` green)
- **Severity:** Medium
- **Side A (new TP4056 quote, in `uncommitted.diff`):**
  - `designs/updatedSimple/combined/fab/quote.md:3-30` — records the 2026-12-13 22:55 JLCPCB quote for the TP4056 build (`$150.84` for 10 boards; **`$34.40` a board** all-in with SW1 and BT1), and `:26` explicitly states `U1` (`cpl.csv` rotation `0`) was verified in JLCPCB's 2D preview.
  - `designs/updatedSimple/sim/results_runtime.json:99-100` & `designs/updatedSimple/README.md:38` — `main_jlcpcb` starts at `20.8 cd` **red** and **`21.1 cd` green**.
- **Side B (stale notes):**
  - `designs/updatedSimple/design.json:6` — `"the TP4056 build is not quoted, expect about $150 ... U1's rotation in cpl.csv has not been through JLCPCB's preview"`.
  - `designs/updatedSimple/combined/board.json:5` — `"JLCPCB files in fab/jlcpcb/ (current, not uploaded); the quotes in fab/quote.md are for the two earlier chargers"`.
  - `designs/updatedSimple/README.md:96` — `"The TP4056 (U1) is in a new place and has not been through the preview... unchecked"` (still present alongside the uncommitted quote update at `:67`).
  - `designs/updatedSimple/combined/fab/quote.md:124` — bottom summary table still says `"JLCPCB assembled (quote above) | 10 | ... | about $35.00"` (left over from the 01:05 MCP73831 quote) instead of `$34.40`.
  - `designs/updatedSimple/combined/fab/quote.md:128` — says `"20.8 against 34.7 cd green at the start"`, substituting `main_jlcpcb`'s red figure (`20.8 cd`) for its green figure (`21.1 cd`).
- **Which side is right and why:** The new 2026-12-13 22:55 quote at the top of `combined/fab/quote.md` and `results_runtime.json` are authoritative.
- **Recommendation:** Update `design.json:6`, `combined/board.json:5`, `README.md:96`, and `combined/fab/quote.md:124, 128` before committing the uncommitted diff.

---

#### AG-59 — `updatedSimple` `combined` DRC error count disagrees (`6` vs `8`) and `combined/board.json` still lists `MF-R250` for `fab/jlcpcb/`
- **Severity:** Medium
- **Side A (current board & BOM):**
  - `designs/updatedSimple/combined/board.json:5` & `designs/updatedSimple/README.md:26` — `combined` has **8** `pth_inside_courtyard` DRC errors (6 from J1 + 2 from D13's through-hole leads under SW1; `combined_smt` has 6 because its D13 is 0805 SMD).
  - `designs/updatedSimple/combined/fab/jlcpcb/bom.csv:7`, `combined/fab/bom.csv:9`, and `combined/fab/quote.md:24` — `F1` is **Bourns MF-R185** (`C208484`).
- **Side B (stale metadata):**
  - `designs/updatedSimple/design.json:6` — `"DRC as the RowKraft boards: 6 errors (J1 pins under SW1) ... DRC unchanged"`.
  - `designs/updatedSimple/README.md:99` — `"DRC shows the same 6 errors as the RowKraft boards (J1's pads under SW1)"`.
  - `designs/updatedSimple/combined/board.json:13` — `"fab/jlcpcb/ is the board as JLCPCB can fit it (straw-hat green C331033, four 12 ohm ballasts, MF-R250 fuse)"`.
- **Which side is right and why:** `combined` has 8 DRC errors since commit `a168608` / `0768ea4` moved through-hole D13 between J1 and J2 under SW1's base, and `F1` was changed from MF-R250 to MF-R185 with the TP4056 1 A charger (`f1f59a1`).
- **Recommendation:** Update `design.json:6` and `README.md:99` to state 8 errors on `combined` (6 on `combined_smt`), and change `MF-R250` to `MF-R185` in `combined/board.json:13`.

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

#### AG-70 — `updatedSimple` `F1` clearance note cites stale neighbors (`"against D7 and D27"`) after LEDs moved to the bow edge
- **Severity:** Low
- **Side A (stale clearance note):**
  - `designs/updatedSimple/README.md:88` and `designs/updatedSimple/combined/fab/bom.csv:9` (`Alternate`) — `"body not checked against D7 and D27"`.
- **Side B (current placement):**
  - `designs/updatedSimple/combined/fab/jlcpcb/cpl.csv` — `F1` is at `(147.00, -78.95)` beside `D26`, `BT1`, and `J2`, whereas after commit `5291665` moved the LEDs to the bow edge, `D7` is at `(107.40, -83.94)` (~40 mm away) and `D27` is at `(117.50, -106.58)` (~40 mm away).
- **Which side is right and why:** `cpl.csv` reflects the current board layout.
- **Recommendation:** Update the `F1` clearance note in `designs/updatedSimple/README.md:88` and `designs/updatedSimple/combined/fab/bom.csv:9` to reference its actual neighbors (`D26`, `BT1`, `J2`) or remove the obsolete warning if already verified.

---

#### AG-71 — `updatedSimple/sim/runtime_model.py` `--help` docstring and fuse comment contradict `design.json` and current BOMs
- **Severity:** Low
- **Side A (`runtime_model.py`):**
  - `designs/updatedSimple/sim/runtime_model.py:21` (`help.txt:1707`) — `"The variants are the builds in ../design.json (\"builds\")"`.
  - `designs/updatedSimple/sim/runtime_model.py:70` — `R_FUSE = 0.20  # PTC fuse F1, Bourns MF-R110: 0.10-0.31 ohm`.
- **Side B (`design.json` & BOMs):**
  - `designs/updatedSimple/design.json` — has no `"builds"` key (the script hardcodes its variants in `VARIANTS` and reads `smt_variant.json`).
  - `designs/updatedSimple/combined/fab/bom.csv:9` uses **Bourns MF-R185** (`C208484`), and `designs/updatedSimple/combined_smt/fab/jlcpcb/bom.csv` uses **Littelfuse 1812L200/16GR** (`C3755779`), not `MF-R110`.
- **Which side is right and why:** `design.json` and the BOMs reflect the actual design; the docstring and comment were never updated after `F1` was upsized and `design.json` was structured.
- **Recommendation:** Update the docstring at `runtime_model.py:21` to name `VARIANTS` / `smt_variant.json`, and update the comment at `:70` (clarifying whether `0.20 Ω` is kept as a conservative post-trip/aged allowance for `MF-R185` / `1812L200`).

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
