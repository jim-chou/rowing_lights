# Antigravity reviews

Reviews of this repository by Antigravity, Google's AI coding agent, newest first. Each review is Antigravity's own text and ends with the prompt it was given. Finding numbers (AG-1 on) carry on from one review to the next. Claude's checks of the findings are in [antigravity_review_response.md](antigravity_review_response.md).

> **Note (2026-12-11, added by Claude):** `common/REVIEWS.md` is now [`common/SharedReviewSummary.md`](SharedReviewSummary.md). The reviews below use the old name.

## Contents

| Date | Review | Findings | Model | Commit |
| --- | --- | --- | --- | --- |
| 2026-12-14 | [Repository consistency check](#2026-12-14-repository-consistency-check) | AG-52 to AG-73 | Antigravity's default model through `agy` (not named; effort given as medium) | `06723eb` plus uncommitted changes |
| 2026-12-13 | [updatedSimple battery and LED placement](#2026-12-13-updatedsimple-battery-and-led-placement) | AG-45 to AG-51 | Gemini 4 Neon (medium), through `agy`, Antigravity's command line | `a9b8e08` |
| 2026-12-10 | [d18650 final review before the prototype order](#2026-12-10-d18650-final-review-before-the-prototype-order) | AG-31 to AG-44 | Neon, in the Antigravity app (named by the user; not disclosed to the agent) | `99999e4` plus uncommitted changes |
| 2026-12-10 | [Both designs](#2026-12-10-both-designs) | AG-1 to AG-30 | Gemini 4 Hydrogen (XHigh), in the Antigravity app | `4bc199d` plus uncommitted changes |

---

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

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
| AG-54 | High | `designs/README.md` misattributes `updatedSimple` IP2312U quotes (`$169.40`, `$144.93`) to the TP4056 charger |
| AG-55 | High | `designs/updatedSimple/review/REVIEWS.md` contradicts the current design on charger, review state, `F1`, and change log |
| AG-56 | High | `designs/README.md` and `RowKraft/combined_usbc/board.json` state `combined_usbc` has no gerbers/CPL/quote and "five builds" |
| AG-57 | Medium | `updatedSimple` `combined_smt` re-quote estimate (`~$130`, "$20 cheaper") and brightness ratio contradict `UX-10` (`+$34`, 17 lines / 44 parts) |
| AG-58 | Medium | `updatedSimple` TP4056 quote (`$150.84` / `$34.40`) and checked `U1` preview are contradicted by four stale locations (plus `20.8` vs `21.1 cd` green) |
| AG-59 | Medium | `updatedSimple` `combined` DRC error count disagrees (`6` vs `8`) and `combined/board.json` still lists `MF-R250` for `fab/jlcpcb/` |
| AG-60 | Medium | Stale cost and crossover figures in `d18650` and `preliminary` prose, charts, and `SharedReviewSummary.md` |
| AG-61 | Medium | `d18650/report/build_section.py` contradicts `design.json` and `section.md` on stern white intensity basis ("scaled, not modelled, typical white") |
| AG-62 | Medium | `d18650/report/section.md` Summary states fully diffusing walls give `4.3–7.0 cd` and "just passes", contradicting its own Visibility table (`4.00 cd` at 35%) |
| AG-63 | Medium | `RowKraft/combined/fab/parts_sourcing.md` states `"R1 and R2 33 ohm"` for a bow light (`R1` is `47 ohm`) |
| AG-64 | Medium | `RowKraft/README.md` and RowKraft BOM `Alternate` notes retain stale `R1 = 27 ohm`, old currents, `gen/build.py`, `runtime_model.py`, and dropped `push` build |
| AG-65 | Medium | `RowKraft/combined/board.json` and `RowKraft/review/REVIEWS.md` Design table contradict committed quotes, KiCad 10 conversion, and routing |
| AG-66 | Medium | Top-level `README.md` is stale on design count, laid-out boards, `ai_human_review.md` date range, and `requirements.txt` contents |
| AG-67 | Medium | `preliminary/combined/kicad/boatlight.kicad_pcb` title block still states `6x red` and `2x TPS61165`, contradicting the board and `PR-S11` ("Fixed") |
| AG-68 | Low | `d18650/design.json` contradicts itself on BT1's 3D model and states tube length is unmeasured |
| AG-69 | Low | Minor `updatedSimple` runtime / candela rounding mismatches against `sim/results_runtime.json` (and `rowkraft_original` `7.3` vs `7.4 h`) |
| AG-70 | Low | `updatedSimple` `F1` clearance note cites stale neighbors (`"against D7 and D27"`) after LEDs moved to the bow edge |
| AG-71 | Low | `updatedSimple/sim/runtime_model.py` `--help` docstring and fuse comment contradict `design.json` and current BOMs |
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

#### AG-67 — `preliminary/combined/kicad/boatlight.kicad_pcb` title block still states `6x red` and `2x TPS61165`, contradicting the board and `PR-S11` ("Fixed")
- **Severity:** Medium
- **Side A (PCB title block & `PR-S11`):**
  - `designs/preliminary/combined/kicad/boatlight.kicad_pcb:16` — `(comment 3 "B.Cu (PORT): 6x red S2-2835 625nm, 3x white LM301H, 2x USB-C IPX8, TP4056, 2x TPS61165")`.
  - `designs/preliminary/review/REVIEWS.md:40` (`PR-S11`, `Fixed`) & `designs/preliminary/review/design_review_2026-12-08.md:46` — mark title-block comments as `Fixed` (leaving only date/revision open under `PR-F8`).
- **Side B (board schematic/netlist & references):**
  - `designs/preliminary/combined/kicad/netlist.md` and `designs/preliminary/References.md:75` — the board has **8x** red S2-2835 LEDs (after `PR-S2` added D32 and D33) and **3x** TPS61165 drivers (`U2`, `U3`, `U4`).
- **Which side is right and why:** The schematic and netlist (`8x red`, `3x TPS61165`) are right; `PR-S11` (commit `961c439`) ran immediately before `PR-S2` (commit `752566b`) added D32 and D33, and the `2x TPS61165` count was missed.
- **Recommendation:** Note the stale title-block comment under `PR-F8` (or reopen `PR-S11`), and update comment 3 through KiCad / `board_apply.py` if `preliminary` is ever revised for fabrication.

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

---

<a id="2026-12-13-updatedsimple-battery-and-led-placement"></a>

## 2026-12-13: updatedSimple battery and LED placement (AG-45 to AG-51)

> **Note (added by Claude):** run from the command line with `agy -p` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort), on commit `a9b8e08`, at the user's request ("have ag-n review battery and led placement for these boards"). It read the repository and worked on copies outside it; it changed no file. The text below is Antigravity's own, as it saved it; only the heading levels were lowered to fit this file. The prompt it was given follows it.

- **Reviewer Model:** Gemini 4 Neon (Medium reasoning effort)
- **Repository & Commit:** `C:\Users\Jim\repos\rowing_lights`, commit `a9b8e08` on `main` (read-only)
- **Boards Reviewed:**
  - `designs/updatedSimple/combined/kicad/updatedSimple.kicad_pcb` (through-hole)
  - `designs/updatedSimple/combined_smt/kicad/updatedSimple.kicad_pcb` (surface-mount variant)
- **Method:** Read background documentation (`README.md`, `design.json`, both `board.json`, `review/REVIEWS.md`, `common/enclosure/tube_measurements_2026-12-12.md`, `fab/bom.csv`, `fab/jlcpcb/bom.csv`, `fab/jlcpcb/cpl.csv`, custom footprints, and renders) and compared against `designs/d18650`. Copied both `updatedSimple.kicad_pcb` boards and `designs/d18650/combined/kicad/boatlight.kicad_pcb` to an external scratch directory (`work/`) and ran KiCad 10.0.8 `pcbnew` Python scripts to extract exact coordinates, pads, nets, courtyards, fabrication outlines, and 3D model references, and to compute tube-bore clearances (including board thickness, lateral play, caliper tolerance, and `-20 °C` cold shrinkage), optical shadowing angles, pad-to-body clearances, and center-of-gravity shifts. Silkscreen text changes were ignored per review scope.

---

### Findings

#### AG-45 — BT1 outer corner has razor-thin clearance in the 56.3 mm bore at datasheet height; README's 55 mm bore figure is optimistic
- **Severity:** High
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - Board outline is `55.0 × 109.0 mm` (`x = 100.0–155.0`, `y = 50.0–159.0`, center `x = 127.50 mm`, thickness `1.60 mm`).
  - `BT1` (`Battery:BatteryHolder_MPD_BH-18650-PC`, `B.Cu`, `rot = -90°`) is centered at `x = 133.50 mm` (`+6.00 mm` aft of board center). With datasheet width `20.9 mm` (`B.Fab` `x = 123.00–144.00 mm`), its outer edge reaches `x = 143.95 mm` (`dx = 16.45 mm` from board centerline).
  - Subtracting `0.80 mm` (half of the `1.60 mm` PCB thickness) from the circular bore height $\sqrt{R^2 - dx^2}$:
    - **56.30 mm nominal bore (`R = 28.15 mm`):** `avail_z = 22.04 mm`. Against the datasheet height of `21.3 mm`, margin is **`+0.74 mm` Z (`+0.60 mm` radial)** centred, dropping to **`+0.26 mm` Z (`+0.21 mm` radial)** when the `55.0 mm` board shifts toward the holder wall by its `0.65 mm` lateral play (`dx = 17.10 mm`).
    - **56.05 mm (`-0.25 mm` caliper tolerance):** **`+0.59 mm` Z (`+0.47 mm` radial)** centred; **`+0.20 mm` Z (`+0.16 mm` radial)** shifted (`+0.525 mm`).
    - **55.71 mm (`-0.25 mm` caliper + `-0.34 mm` HDPE shrinkage at `-20 °C`):** **`+0.38 mm` Z (`+0.30 mm` radial)** centred; **`+0.11 mm` Z (`+0.09 mm` radial)** shifted (`+0.355 mm`).
    - **55.00 mm bore (basis stated in `designs/updatedSimple/README.md` line 17):** `avail_z = 21.24 mm`, which **interferes by `-0.06 mm`** at `21.3 mm` height (contradicting README's claim of "~1 mm clearance at 9.4 mm off-centre", which appears to omit the `0.8 mm` half-board thickness and/or conflate center vs. edge offset).
  - At the `19.1 mm` 3D-model height cited in `README.md`, radial clearance is comfortable: `+2.33 mm` nominal centred, `+1.91 mm` nominal shifted, and `+1.81 mm` cold worst-case shifted.
- **Recommendation:** Measure an actual MPD `BH-18650-PC` sample's height and top-corner profile (square vs. chamfered) and test-fit it in the `56.3 mm` tube before ordering PCBs. If the real part is close to `21.3 mm` with square corners, shift `BT1` `1.5–2.0 mm` toward the board centerline (which still leaves `~8.5 mm` for the `x = 145–155` charger strip) or select a lower-profile holder.

#### AG-46 — BT1 heavily shadows the green (starboard) LEDs abaft the beam, especially on `combined_smt`
- **Severity:** High
- **Boards:** `combined_smt` (severe), `combined` (moderate)
- **Evidence:**
  - `BT1` sits on `B.Cu` (the green / starboard face) with its bow-facing wall at `x = 123.05 mm`, only **`10.58 mm`** from the inner green column (`D14`–`D19`, `x = 112.47 mm`) and **`15.65 mm`** from the outer green column (`D1`–`D6`, `x = 107.40 mm`).
  - On `combined_smt`, the 3528 green LEDs (`TJ-S3528UG6W9TLC2G-A5`) emit from `z ≈ 1.9 mm` above `B.Cu`, so `BT1` towers `19.4 mm` (`21.3 mm` datasheet) or `17.2 mm` (`19.1 mm` model) above the emitter plane. Direct rays from the LED centers to the tube wall are cut off beyond:
    - Inner green (`D14`–`D19`, 6 of 12 LEDs): **`28.6°` abaft the beam** (`31.6°` at `19.1 mm`).
    - Outer green (`D1`–`D6`): **`38.9°` abaft the beam** (`42.3°` at `19.1 mm`).
  - On `combined` (5 mm Cree ovals, emitting tip `z ≈ 8.7 mm`), direct-ray cut-off occurs at **`40.0°` abaft the beam** (inner) and **`51.2°`** (outer) at `21.3 mm` (`45.5°` / `56.4°` at `19.1 mm`).
  - Although COLREGs sidelight coverage ends at `22.5°` abaft the beam, blocking rays from `28.6°` onward casts a large dark shadow onto the aft half of the translucent tube wall (which is the diffusing source seen at `22.5°` abaft the beam). Meanwhile, the red LEDs on `F.Cu` have no holder shadowing, creating red/green aft asymmetry.
  - By comparison, `designs/d18650/combined/kicad/boatlight.kicad_pcb` places its lower-profile (`14.86 mm`) holder `22.84 mm` from the green LEDs (`D1`–`D3`), delaying shadowing until **`52.3°–59.7°` abaft the beam** (`6–13%` aft dimming per `d18650/design.json`).
- **Recommendation:** Run `common/optics/sidelight_cylinder_model.py` (or bench-test in the tube) with `BT1` at `x = 123.05–143.95`, `z = 21.3 mm` to quantify green intensity at `22.5°` abaft the beam on `combined_smt` before committing to fabrication.

#### AG-47 — Protected 18650 length fit is unverified on paper, and mechanical retention of BT1 and the cell is incomplete
- **Severity:** Medium
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - `BT1` (`MPD BH-18650-PC`, body `77.7 mm`, pins `72.9 mm` apart) is paired with Liion Wholesale's protected 3500 mAh cell (`69.1 × 18.6 mm`; alternate KeepPower P1835J `68.9 mm`). As acknowledged in `README.md`, MPD's drawing does not dimension the internal cavity length, leaving `~8.6 mm` total for both end walls, compressed spring, and `+` contact.
  - **Holder retention:** `BT1`'s footprint includes two `3.2 mm` NPTH mounting holes at `(133.50, 87.095)` and `(133.50, 142.705)` (`55.61 mm` apart), completely clear of `F.Cu` components, **but neither `combined/fab/bom.csv` nor `combined_smt/fab/jlcpcb/bom.csv` lists M3 mounting hardware**. Holding a `~48 g` cell plus insertion/removal prying loads solely on two `1.57 mm` solder pins risks fractured solder joints or lifted pads.
  - **Cell retention:** `BH-18650-PC` is an open-top cradle with no clip or strap; shock can cause momentary contact bounce inside the tube, and the cell can fall out whenever the board is removed from the tube to charge.
- **Recommendation:** (1) Physically test-fit the `69.1 mm` protected cell in a sample `BH-18650-PC` before ordering boards. (2) Add two low-profile/countersunk M3 nylon (or insulated-head) screws and nuts to the BOM for `BT1`'s `3.2 mm` holes so the screw heads cannot abrade the cell wrapper. (3) Add a simple zip-tie, O-ring, or Velcro retention strap around the cell/holder if drop-resistance is desired.

#### AG-48 — `combined_smt` JLCPCB `cpl.csv` offsets all 12 red 2835 LEDs by ±0.24 mm; `D13` is stale in both `cpl.csv` files
- **Severity:** Medium
- **Boards:** `combined_smt` (red LEDs), `both` (`D13`)
- **Evidence:**
  - On `combined_smt`, `D7`–`D12` and `D20`–`D25` use `RowKraft:LED_PLCC_2835_REV`, which has asymmetric pads (`pad 1` at `-1.375 mm`, `pad 2` at `+0.90 mm`) around footprint origin/body center `(0, 0)`. The PCB places body centers at `x = 107.41 mm` (`D7`–`D12`) and `x = 112.47 mm` (`D20`–`D25`).
  - `designs/updatedSimple/combined_smt/fab/jlcpcb/cpl.csv` instead outputs pad midpoints: `Mid X = 107.64 mm` for `D7`–`D12` (`+0.23 mm` error) and `112.23 mm` for `D20`–`D25` (`-0.24 mm` error). By contrast, `designs/d18650/combined/fab/jlcpcb/cpl.csv` uses the footprint origin (`48.600 mm`) for the same `C2827313` part. A `0.24 mm` pick-and-place shift on a `0.55 mm` inter-pad gap increases bridging/skew risk during reflow.
  - In addition, `D13` was moved on both PCBs to `(138.65, 56.27)`, but both `combined/fab/jlcpcb/cpl.csv` (`146.88, -68.60`) and `combined_smt/fab/jlcpcb/cpl.csv` (`146.55, -68.60`) still hold its old coordinates (already listed in `README.md`, Open).
- **Recommendation:** Regenerate both `cpl.csv` files from KiCad's footprint origins (not pad midpoints), update `D13`'s coordinates (and `combined/fab/bom.csv` part number per `README.md`), and verify every LED's position and polarity in JLCPCB's 3D placement preview before ordering.

#### AG-49 — On `combined`, opposite-face LED cathode pads sit flush (0.00 mm gap) against adjacent 5.8 mm LED flanges, and bottom LEDs `D12`/`D19` sit 1.11 mm from the bottom edge
- **Severity:** Medium
- **Boards:** `combined`
- **Evidence:**
  - Each row pairs one `F.Cu` (red) and one `B.Cu` (green) `LED_D5.0mm_Clear` at the same `y` (`x = 107.40` outer, `112.47` inner). The distance from each LED's body center to the opposite-face LED's cathode pad (`pad 1`, `/GND`, `1.8 mm` diameter, `r = 0.90 mm`) is `3.80 mm`.
  - With a `5.8 mm` flange diameter (`r = 2.90 mm`, `Fab` `r = 2.95 mm`), the flange rim sits **`0.00 mm`** from the opposite-face `/GND` pad edge. While the epoxy flange is non-conductive and both pads are `/GND`, any proud solder fillet or untrimmed lead tail from the first side will keep the second side's LED flange from seating flush.
  - At the bottom edge (`y = 159.0 mm`), `D12` (`F.Cu`) and `D19` (`B.Cu`) at `y = 154.94 mm` place their `Fab` flanges at `y = 157.89 mm` (**`1.11 mm`** from the bottom edge) and courtyards at `y = 158.22 mm` (**`0.78 mm`** from the edge). `D12` (`x_fab_min = 104.45 mm`) clears the `3.7 mm` bottom-left corner radius (`x = 103.7 mm`), so it does not overhang, but `1.11 mm` is tighter than `d18650`'s `4 mm` keepout.
- **Recommendation:** Trim leads flush on the first-soldered side before seating the opposite-face LEDs (or mount with a small uniform standoff; outer LEDs retain `3.3–4.4 mm` tube-wall margin even at `11.0 mm` height). Verify that `1.11 mm` clears the closed bottom end's inner fillet in the real tube.

#### AG-50 — `BT1` 3D model path is missing in KiCad 10
- **Severity:** Low
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - Both PCBs point `BT1` to `${KICAD10_3DMODEL_DIR}/Battery.3dshapes/BatteryHolder_MPD_BH-18650-PC.step`, which does not exist in KiCad 10.0.8 (only `BatteryHolder_Keystone_1042_1x18650.step` and `BatteryHolder_MPD_BH-18650-PC2.step` ship in that directory). As a result, `BT1` is absent from `fab/render_battery_face.png` on both boards.
- **Recommendation:** Add a verified STEP/VRML model of `MPD BH-18650-PC` (matching the datasheet `21.3 mm` height or measured sample) under `3dmodels/` and update `BT1`'s model path so 3D renders and mechanical exports reflect the holder.

#### AG-51 — Off-centre battery mass shifts CG aft and toward the starboard/battery face, biasing the board into the tight-clearance side of the tube
- **Severity:** Info
- **Boards:** `combined`, `combined_smt`
- **Evidence:**
  - Modeling the PCB + small parts (`~22 g` at center), `SW1` (`~6.5 g` at `x = -0.9`, `y = -45.1`), and `BT1` + 18650 cell (`~58 g` at `x = +6.0`, `y = +10.6`, `z ≈ +10.5` on `B.Cu`) yields a total mass of `~86.5 g` with CG shifted **`+4.0 mm` aft, `+3.7 mm` downward, and `+7.5 mm` toward starboard (`B.Cu`)**.
  - The downward shift is slightly helpful for stability, while the aft/starboard bias means the board naturally rests against the aft-starboard tube wall — the exact direction that consumes the `0.65 mm` lateral play in AG-45.
- **Recommendation:** Treat the shifted-board clearance (`+0.65 mm` play) in AG-45 as the nominal resting condition when checking `BT1` fit in the tube.

---

### What Checks Out

1. **Red to port / Green to starboard orientation (both boards):** Verified by 3D right-handed vector check and cross-checked against `d18650`. With the cap/USB-C end (`y = 50.0`) up and the LED edge (`x = 100.0`, `<--- BOW` on USB face / `BOW --->` on battery face) facing the bow, `F.Cu` (USB face, Red `D7`–`D12`, `D20`–`D25`) faces **port** and `B.Cu` (Battery face, Green `D1`–`D6`, `D14`–`D19`) faces **starboard**. This matches `d18650` (which mirrors both face and bow edge).
2. **Opaque cap clearance (both boards):** The screw cap covers `y_rel = 0–15.9 ± 0.75 mm` (`16.65 mm` worst case). The highest navigation LEDs (`D1` green, `D20` red) are centered at `y_rel = 26.84 mm` (`Fab` top at `23.89 mm` on `combined`, `25.39 mm` on `combined_smt`), giving **`7.2–8.7 mm` (`combined`) / `8.7–10.2 mm` (`combined_smt`)** clear margin below the cap. Charge LED `D13` (`y_rel = 6.27 mm`) is intentionally under the cap next to `J2`.
3. **Staggered LED geometry, courtyards, and tube-wall clearance (both boards):** All 24 LEDs lie on an exact `7.10 mm` pitch (`y = 76.84–154.94 mm`) in two staggered columns (`x = 107.40` outer, `112.47` inner) with **zero same-layer courtyard overlaps** and **zero PTH-inside-opposite-courtyard violations** among the 24 nav LEDs. Outer-column LEDs clear the `56.3 mm` bore comfortably even when shifted and at `-20 °C`: `+5.60` to `+6.66 mm` margin for `combined` (`8.7 mm` body height; `+3.30` to `+4.36 mm` at `11.0 mm` with standoff) and `+14.05` to `+14.99 mm` for `combined_smt` (`1.9 mm` height).
4. **LED electrical polarity and Cree 5 mm oval beam axis (both boards):** On both PCBs, all 24 navigation LEDs have `pad 1 (K)` on `/GND` and `pad 2 (A)` on `/RED_A`, `/RED_B`, `/GRN_A`, or `/GRN_B`. On `combined`, the leads of all 24 Cree `C5SMF` oval LEDs run horizontally along `X` (fore-aft), placing the `100°` wide viewing axis horizontally and the `45°` narrow axis vertically as intended.
5. **BT1 polarity, SW1 clearance, and tall-part tube clearances (both boards):** `BT1` places `pad 1` (`+`, `/BAT_RAW`, square pad) at the top (`y = 78.65 mm`) and `pad 2` (`-`, `/GND`) at the bottom (`y = 151.55 mm`), matching `d18650`. `SW1`'s body on `B.Cu` (`B.Fab` `y_max = 68.82 mm`) clears `BT1`'s body (`y_min = 76.20 mm`) by `7.38 mm` (`6.16 mm` courtyard-to-courtyard), and `SW1`'s `COM` pad `(118.45, 71.90)` clears `BT1` by `4.3 mm` in Y and `4.6 mm` in X. Tall `F.Cu` parts near the aft edge clear the `56.3 mm` bore even with board lateral play and `-20 °C` shrinkage: `C1`/`C2` (`5 × 11 mm` radial on `combined`, `dx = 24.05 mm`) have `12.63–13.83 mm` available Z (`+1.63` to `+2.83 mm` margin; `+1.13` to `+2.33 mm` at `11.5 mm` with standoff), and `F1` (`MF-R185`, `~15.2 mm` tall, `dx = 21.05 mm`) has `17.02–17.89 mm` available Z (`+1.82` to `+2.69 mm` margin).
6. **Board-to-board parity (`combined` vs. `combined_smt`):** All shared footprints (`BT1`, `SW1`, `J1`, `J2`, `J3`, `U1`, `D26`, `R5`, `R6`) match identically in layer, coordinates, rotation, and footprint ID, and all 24 LED body centers match within `<0.005 mm` in X and Y on the same layers (the only unintended discrepancy is in `cpl.csv`, covered in AG-48).

### Prompt

````text
You are reviewing a hardware design in the git repository at C:\Users\Jim\repos\rowing_lights (commit a9b8e08 on main). Do not modify, create or delete any file inside that repository, and do not run git commands that change it. Another agent is adding silkscreen labels to these boards at the same time; ignore silkscreen text changes.

Scope: the battery (cell holder BT1 and the protected 18650 cell) placement and the LED placement on both boards of the design "updatedSimple":
- designs/updatedSimple/combined/kicad/updatedSimple.kicad_pcb (through-hole board)
- designs/updatedSimple/combined_smt/kicad/updatedSimple.kicad_pcb (surface-mount variant)
Background: designs/updatedSimple/README.md, designs/updatedSimple/design.json, both board.json files, designs/updatedSimple/review/REVIEWS.md, the renders in each fab/ folder, common/enclosure/tube_measurements_2026-12-12.md (the tube the board fits in: 56.3 mm inside, opaque screw cap over the top 15.9 mm), and the d18650 design (designs/d18650) for comparison. The board is a drop-in replacement for the RowKraft rowing-shell navigation light's board and stands in a translucent tube; the LED edge faces the bow; red shows to port and green to starboard.

Check, with evidence from the board files (coordinates, footprints, courtyards, 3D models) and calculation where you can:
1. Cell holder: fit in the 56.3 mm bore at its off-centre position (both the datasheet height and the 3D model's), clearance to the tube wall and to other tall parts, the cap end, holder orientation and polarity marking, mechanical retention of the cell, whether a protected cell (about 69-70 mm) fits, and its effect on the light (shadowing LEDs, weight balance).
2. LEDs: positions against the board edge and the tube, the two staggered columns, which face each colour is on and whether that puts red to port and green to starboard with the LED edge to the bow, spacing and courtyards, LEDs under the opaque cap (top 15.9 mm of the tube, at the board's top edge y=0 end) or shadowed by the holder or tall parts, orientation and polarity on both boards, and anything that differs between the two boards that should not.
3. Anything else about the battery or LED placement that would stop the board working or fitting.

You may read files, run kicad-cli (C:/Program Files/KiCad/10.0/bin/kicad-cli.exe) or KiCad's Python (C:/Program Files/KiCad/10.0/bin/python.exe) on COPIES you make outside the repository, under C:/Users/Jim/AppData/Local/Temp/claude/s/495813782877/scratchpad/agn/work.

Output: write your review as Markdown to C:/Users/Jim/AppData/Local/Temp/claude/s/495813782877/scratchpad/agn/review.md. Start it with: the model name and reasoning effort level you ran at (as far as you know them), the commit, and the method. Number findings AG-45, AG-46, ... in order. For each: a short title, severity (Critical / High / Medium / Low / Info), board(s), evidence (file, reference designators, coordinates, figures), and a recommendation. Say plainly when something checks out. Also print a one-paragraph summary to stdout.
````

---

<a id="2026-12-10-d18650-final-review-before-the-prototype-order"></a>

## 2026-12-10: d18650 final review before the prototype order (AG-31 to AG-44)

**Reviewed working tree:** `C:\Users\Jim\repos\rowing_lights`
- **Commit (`HEAD`):** `99999e4d6d6f78f51241290e42c85685068abe90` (`99999e4`, `main`)
- **Working tree (`git status --short`) before this edit:**
  - `M README.md`
  - `M common/antigravity_review.md`
  - `M common/antigravity_review_response.md`
  - `M designs/d18650/combined/kicad/boatlight.kicad_pro` (diff checked: only `last_paths.netlist` changed)
- **Method:** Independent Step 1 audit (`kicad-cli` ERC/DRC/Gerber export, KiCad Python PCB/BOM/CPL/clearance scripts, direct Gerber/Excellon inspection, and ngspice simulations run on a copy in a temp folder) completed and saved before opening any `REVIEWS.md`, `review/` folder, or `antigravity_review*.md`. Step 2 then cross-checked every finding, every `Fixed`/`Done` claim, and every open item against all prior review documents.

---

### 1. Verdict

**Verdict: Order after listed fixes** (the files in `designs/d18650/combined/fab/jlcpcb` are **not** ready to order as they are).

**Main reasons:**
1. **The late USB-C socket change (`DA-26` / `DL-21`, Amphenol `12401598E4#2A`, `C3197666`) was never pre-fab reviewed and introduced three manufacturing blockers plus a jumper clash.** Both `prefab_review_2026-12-10.md` and `AG-1`–`AG-30` reviewed the earlier SHOU HAN socket. The new Amphenol footprint leaves **`0.100 mm` white solder-mask dams** on 0.5 mm hidden Row B pads (`< 0.130 mm` JLCPCB white-mask minimum, contradicting `DF-4` marked `Fixed`), puts a **`0.65 × 0.95 mm` NPTH locating slot** (`< 1.0 mm` JLCPCB minimum NPTH slot width) and a `0.15 mm` rear shell annular ring in the drill files, creates an **unconfirmed two-sided reflow/stencil conflict** between `J1`/`J2`'s `0.50 mm` protruding shell legs on B.Cu and the `14.9 mm` `BT1` cell holder on F.Cu (with `DF-6` unpriced and `DF-7` unwritten), and leaves only **`0.18 mm` lateral clearance** between a `J3` `4HR` jumper cap and `J1`'s hand-soldered rear shell pad.
2. **Two circuit/safety flaws from late changes (`DA-18`, `DO-14`) should be fixed while regenerating the Gerbers.** Adding `R41 + D36` (`DA-18`) broke the reverse-polarity isolation protecting `U9` (`SSP61CN3002MR`), driving `U9.VIN` to `-4.01 V` (`-0.56 V` @ `0.34 mA` clamped while `VOUT = +4.20 V` with USB — latch-up risk), and `DO-14` wired un-resisted live `VBAT` (`J4.1`) and `VLED` (`J3.1`) `2.0 mm` from `GND` on open header pins inside an unsealed marine tube.
3. **The rest of the electrical and layout core is sound for a prototype.** ERC, DRC, schematic parity, Gerber-to-PCB parity, BOM-to-board parity, and CPL rotation families are all clean. The known requirement shortfalls (4.7 h nav runtime, unmeasured tube wall / `2 nm` red intensity, unscreened sector cut-offs, unselected green wavelength bin, `43 °C` hot-case thermal margin, `3.0 V` driver floor) are appropriate to settle by building and measuring these prototype boards once the blockers above are fixed.

---

### 2. Must do before ordering

#### Board, Gerber, and BOM fixes (before uploading to JLCPCB)

1. **Restore `J1`/`J2` white solder-mask dams (`AG-31`, Blocker):**
   - Set `solder_mask_margin = 0` on the `J1` and `J2` footprints (matching `U6`), increasing their white solder-mask dams from `0.100 mm` to `0.200 mm` (above JLCPCB's `0.130 mm` minimum).
   - Strongly consider changing the JLCPCB surface finish from **LeadFree HASL** to **ENIG** for coplanarity on the hidden 0.5 mm Row B USB-C pads and `U6` (VSSOP-8).
2. **Fix `J1`/`J2` NPTH locating slots and rear shell annular ring (`AG-32`, Blocker):**
   - Replace the `0.65 × 0.95 mm` oval NPTH slot in `USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` (lines 236–242) with a round NPTH drill sized to clear the Amphenol locating peg per drawing `C12401598` rev 4 (typically `0.70–0.80 mm` round drill), **or** obtain explicit JLCPCB CAM confirmation that a `0.65 × 0.95 mm` NPTH `G85` slot will be milled unplated without an engineering hold.
   - Increase `J1`/`J2` rear PTH shell pad Y size from `1.40 mm` to `1.50 mm` (giving a `0.20 mm` annular ring instead of `0.15 mm`, verifying clearance to Row B pads at `y = -3.32 mm`), or confirm `0.15 mm` ring acceptability with JLCPCB.
3. **Relocate `J3` clear of `J1`'s rear shell leg and NPTH peg (`AG-35`, Major):**
   - Shift `J3` left by `1.5–2.0 mm` (or move `J3` and `J4` clear of `J1`/`J2`'s rear shell legs) so a `4.0 × 3.5 mm` 2.0 mm jumper cap installed on `4HR` (pins 1–2) clears `J1`'s hand-soldered rear shell pad and locating peg by `>= 1.5 mm` (currently `0.18 mm` lateral to the solder pad and `0.00 mm` over the NPTH slot).
4. **Fix `U9` reverse-polarity negative bias (`AG-34`, Major) and add jumper series resistors (`AG-36`, Major) while spinning the board:**
   - **Move `R24.1` from `BAT_RAW` to `VBAT`** (one net change; adds only `~40–50 mV` `Q2` drop at `0.7 A`, inside `U9`'s `±60 mV` tolerance, and eliminates negative voltage on `U9.VIN` in every reversed-cell state).
   - **Add two `470 Ω` 0805 resistors (`C17710`, already on the BOM — zero new feeders)** in series with `J4.1` (`VBAT -> 470 Ω -> J4.1`) and `J3.1` (`VLED -> 470 Ω -> J3.1`). This caps dead shorts and saltwater faults to `< 9 mA` while still pulling `MODE_SEL`/`BRIGHT_EN` decisively HIGH against a `1 kΩ` saltwater film.
   - *(Recommended low-effort cleanups in the same spin: merge the 3 `C2827313` rows in `bom.csv` into 1 row [`AG-44`], pull `FID2`/`FID4` inward from `y = 1.5 mm` to `>= 3.85 mm` from the top edge and `FID2` inside `x <= 51.8 mm` [`AG-43`], and if adding one Basic part is acceptable, change `D36` from `DSK16` to a low-leakage silicon diode such as `1N4148W` / `BAV199` [`AG-37`].)*
5. **Regenerate and re-verify order files:**
   - Refill zones, run `kicad-cli` ERC (`0` errors) and DRC with `--schematic-parity` (`0` errors, `0` warnings, `0` unconnected, `0` parity), regenerate `gerbers.zip` (using `--use-drill-file-origin` and `--drill-origin plot`), `netlist.md`, `schematic.png`, `netlabels.png`, and board renders.
   - Update only the moved rows in `cpl.csv` (never re-export the whole file from KiCad) and re-verify `J1`/`J2` (`180°`, `Y -6.33`) and any moved parts in JLCPCB's 2D/3D placement preview.

#### Mandatory JLCPCB questions, order notes, and separate purchases

6. **Confirm two-sided assembly sequence, `BT1` handling, and `DF-6` pricing with JLCPCB (`AG-33`, Blocker):**
   - Ask JLCPCB engineering before placing the order:
     > *"This 2-sided PCBA has `J1`/`J2` (`C3197666`, 24-pin 0.5 mm SMD with four 2.10 mm THT shell legs) on the Bottom side and `BT1` (`C2988620`, 14.9 mm SMD 18650 cell holder) on the Top side. Please confirm: (1) your reflow order so `J1`/`J2`'s protruding 0.5 mm legs do not interfere with Top-side stencil printing and `BT1` does not detach during Bottom-side reflow; (2) whether `BT1` requires glue, a carrier, or hand soldering and any added fee; and (3) the confirmed fee to hand-solder all 8 protruding `J1`/`J2` shell legs from the Top side (`F.Cu`) to fill the PTH slots."*
7. **Attach the red-LED polarity note (`DF-7`, Blocker if omitted):**
   - Include this exact assembly note on the order:
     > *"For `D4`–`D17`, `D31`, and `D33` (`C2827313`, 2835 red LED), the package chamfer/corner mark is the **ANODE** (opposite standard 2835). The PCB silkscreen dot marks the **CATHODE**. Our CPL rotations have been verified against the JLCPCB preview — do NOT rotate these parts."*
8. **Verify every BOM row is ticked during upload (`AG-44`):**
   - Ensure all **124 parts** are enabled before checkout. (If `C2827313` stays split into 3 BOM rows, 5 rows default to unticked / qty 0: `BT1`, `J1`/`J2`, and all three `C2827313` rows.)
9. **Check the real tube bore (`CS-3`) and order accessories (`BO-2`):**
   - Measure the real RowKraft tube inner diameter before ordering if you want mechanical certainty (`>= 53.6 mm` for the cell, `55.0 mm` assumed).
   - Order **2.0 mm open jumper caps** (e.g., `C5664`, at least 2 per board plus spares) and **unprotected flat-top Panasonic/Sanyo NCR18650GA cells** separately so the boards can be configured and tested on arrival.

---

### 3. All findings (AG-31 to AG-44)

*(Severity: **Blocker** = unsafe, won't work, or will be built wrong; **Major** = misses a requirement or likely to fail in use; **Minor** = worth fixing, doesn't hold the order. All 14 Step 1 findings are preserved in order of severity; the Step 1 `U1` `D1`/`D2` polarity half of `AG-40` is explicitly marked **Withdrawn** after Step 2 verification.)*

#### Blockers

##### AG-31 — `J1`/`J2` white solder-mask dam is `0.100 mm` (`< 0.130 mm` JLCPCB white-mask minimum), risking un-reworkable bridges on hidden Row B pads
- **Severity:** Blocker | **Status:** Confirmed | **Prior review:** `new; contradicts DF-4 (marked Fixed)`
- **Finding:** `J1` and `J2` (`Amphenol 12401598E4#2A`, `C3197666`) have `0.100 mm` white solder-mask dams between all 12 pads in Row A and hidden Row B, violating JLCPCB's `0.130 mm` white solder-mask dam minimum.
- **Evidence:**
  - `designs/d18650/combined/kicad/bow_light_fp.pretty/USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` defines signal pads `0.30 mm` wide on `0.50 mm` pitch (`0.200 mm` copper gap) with no local `solder_mask_margin`, inheriting the board default `pad_to_mask_clearance = 0.050 mm` per side.
  - Verified directly in `designs/d18650/combined/fab/jlcpcb/gerbers.zip` (`boatlight-B_Mask.gbr`): macro `%ADD14` (`J1`/`J2` signal pads) is a rounded rectangle with corner radius `0.125 mm` and box `[-0.075..+0.075] mm` = **`0.400 mm` total mask opening width** (`0.500 - 0.400 = 0.100 mm` mask dam). By contrast, `U6` (`%ADD31`, `solder_mask_margin = 0`) plots `0.350 mm` wide on `0.500 mm` pitch = `0.150 mm` dam.
  - JLCPCB strips white solder-mask dams `< 0.130 mm` to a gang opening across the whole row. With lead-free HASL and Row B hidden underneath the metal USB-C body (`VBUS`, `CC1`/`CC2`, `GND`, `D+`/`D-` adjacent), solder bridges on Row B cannot be visually inspected or touched with an iron.
  - Conditions under which it fails: standard JLCPCB white-mask CAM processing + lead-free HASL + SMD reflow of `J1`/`J2`.
- **Suggested fix:** Set `solder_mask_margin = 0` on `J1` and `J2` footprints (`0.200 mm` dam) and regenerate `gerbers.zip`. Consider upgrading finish from LeadFree HASL to ENIG.

##### AG-32 — `J1`/`J2` non-plated locating slot (`0.65 × 0.95 mm`) is below JLCPCB's `1.0 mm` minimum NPTH slot width, and rear PTH shell slot annular ring is `0.15 mm`
- **Severity:** Blocker | **Status:** Confirmed | **Prior review:** `new`
- **Finding:** `J1` and `J2` each use a `0.65 × 0.95 mm` milled non-plated slot (`G85`) that violates JLCPCB's `1.0 mm` minimum NPTH slot width, and their rear PTH shell slots have only a `0.15 mm` annular ring in Y (below the `0.18 mm` JLCPCB limit cited in `prefab_review_2026-12-10.md`).
- **Evidence:**
  - `designs/d18650/combined/fab/jlcpcb/gerbers.zip` (`boatlight-NPTH.drl`, lines 22–25): `T1C0.650`, `X35.75Y-9.59G85X36.05Y-9.59` (`J2`) and `X48.95Y-9.59G85X49.25Y-9.59` (`J1`), matching `USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` lines 236–242 (`size 0.95 0.65`, `drill oval 0.95 0.65`). JLCPCB's published capability lists `1.0 mm` minimum NPTH slot width (`0.5 mm` is for PTH slots).
  - `USB_C_Receptacle_Amphenol_12401598E4-2A.kicad_mod` lines 420–437: rear shield PTH pads `S1` are `0.90 × 1.40 mm` copper over `0.50 × 1.10 mm` oval drill = `(1.40 - 1.10) / 2 = 0.150 mm` annular ring in Y (vs `0.18 mm` JLCPCB limit quoted in `prefab_review_2026-12-10.md` line 131; front shield pads are `1.10 × 2.15 mm` over `0.60 × 1.70 mm` = `0.225 mm` Y ring).
  - Conditions under which it fails: JLCPCB CAM review (EQ hold, unintended plating of the NPTH slot, oversized milling into adjacent copper, or drill breakout on the rear shell slot).
- **Suggested fix:** Change the oval NPTH pad to a round NPTH hole sized to clear the Amphenol locating peg (verify peg diameter on Amphenol drawing `C12401598` rev 4, typically `0.70–0.80 mm` round drill). Increase rear shell pad Y from `1.40` to `1.50 mm` (`0.20 mm` ring, verifying clearance to Row B pads at `y = -3.32 mm`), or obtain explicit JLCPCB CAM sign-off.

##### AG-33 — Two-sided reflow and stencil conflict between `J1`/`J2` (`2.10 mm` protruding shell legs on B.Cu) and `BT1` (`14.9 mm` SMD holder on F.Cu), plus unfinished order notes (`DF-6`, `DF-7`)
- **Severity:** Blocker | **Status:** Confirmed | **Prior review:** `new (reflow/stencil conflict); known (DF-6, DF-7)`
- **Finding:** Reflowing either side first creates a stencil/fixturing conflict that is not resolved or priced in the current quote, and both mandatory factory notes (`DF-6` top-side shell-leg soldering and `DF-7` red-LED polarity) remain unconfirmed/unwritten.
- **Evidence:**
  - `designs/d18650/combined/fab/jlcpcb/quote.md` (lines 3–9, 13, 34): `$279.61` Standard 2-sided PCBA quote includes `BT1` (`C2988620`, `14.9 mm` tall SMD 18650 holder on F.Cu, flagged "difficult") and `J1`/`J2` (`C3197666`, 24 hidden-row 0.5 mm SMD pads + four `2.10 mm` THT shell legs on B.Cu), with `$0` fixture/glue/hand-soldering line item.
  - If B.Cu is reflowed first, `J1`/`J2`'s `2.10 mm` legs protrude `0.50 mm` above `F.Cu` (`2.10 - 1.60 = 0.50 mm`), preventing the F.Cu solder stencil from sitting flat on the board. If F.Cu is reflowed first, `BT1` hangs upside down during B.Cu printing and reflow (risking detachment/skew on its two SMD pads unless glued, palletized, or hand-soldered later).
  - `quote.md` lines 31–34 explicitly state `DF-6` hand soldering of the 8 shell legs is *"not confirmed"* and `DF-7` (red LED anode corner mark) is still open.
  - Conditions under which it fails: submitting the current cart/files without resolving the two-sided sequence, `BT1` retention, `DF-6` soldering, and `DF-7` polarity warning.
- **Suggested fix:** Confirm reflow order, `BT1` handling, and `DF-6` hand-soldering price with JLCPCB engineering before ordering, and attach the written `DF-7` polarity note.

---

#### Majors

##### AG-34 — Reversed cell drives `U9` (`SSP61CN3002MR`) `VIN` (`SUPV_VDD`) to `-4.01 V` (unclamped) or `-0.56 V` @ `0.34 mA` (clamped), violating `-0.3 V` abs max and risking CMOS latch-up with USB
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new; contradicts DA-18 & design.json L187`
- **Finding:** Adding `R41 (5.1 kΩ) + D36 (DSK16)` from `BAT_N` to `GND` in `DA-18` broke the reverse-polarity isolation that `design.json` L187 relied on to protect `U9`. A reversed 18650 cell pulls `SUPV_VDD` (`U9.2 VIN`) below `GND` to `-4.01 V` (if unclamped) or `-0.56 V` at `~0.34 mA` continuous substrate injection (if `U9` has an input ESD clamp) while USB simultaneously pulls `U9.1 VOUT` to `+4.20 V` via `R23 (100 kΩ)`.
- **Evidence:**
  - `designs/d18650/combined/kicad/netlist.md` (lines 173–175, 303–305, 354–356, 402–404): `BAT_RAW -> R24 (5.1 kΩ) -> SUPV_VDD (U9.2, C14 22 µF)`; `BAT_N -> R41 (5.1 kΩ) -> D36 (DSK16) -> GND`; `U9.1 (VOUT) -> R23 (100 kΩ) -> VBAT`.
  - `designs/d18650/design.json` line 187 still assumes *"with cell reversed, BAT_N is isolated from GND by U2's open FETs so no current returns to GND"*. `sim/revpol.py` (lines 61–62) modelled `R24` and `C14` on node `supv` but omitted `U9` and never checked `v(supv)`.
  - Verified by running a modified copy of `sim/revpol.py` in ngspice (scratch run, `4.2 V` reversed cell):
    - **No USB, unclamped `U9`:** `SUPV_VDD = -4.01 V`, `VBAT = -1.83 V` (`R26` pulls `VBAT` negative via `BAT_RAW`, ~`35 µA` clamped).
    - **With USB (`4.20 V` on `VBAT`), unclamped `U9`:** `SUPV_VDD = -3.69 V` steady (`-3.88 V` min).
    - **With `U9` input ESD clamp diode to `GND`:** `SUPV_VDD = -0.56 V` at `~0.34 mA` continuous into `U9`'s substrate while `U9.VOUT = +4.20 V` (USB connected). `SSP61CN3002MR` absolute maximum rating is `VIN >= -0.3 V`.
  - Conditions under which it fails: user inserts an 18650 cell backwards (especially while USB is plugged in, or while leaving it reversed). Because `U9` controls `PWR_CLR`, a latched or damaged `U9` can either permanently disable the board or silently defeat the `3.0 V` low-battery cutoff.
- **Suggested fix:** Move `R24.1` from `BAT_RAW` to `VBAT`. In normal operation `Q2` drops only `~40–50 mV` at `0.7 A` (inside `U9`'s `±60 mV` tolerance, shifting cutoff slightly upward from `3.00` to `~3.05 V`), and with a reversed cell `Q2` is OFF so `U9.VIN` never goes negative.

##### AG-35 — `J3` (`4HR` jumper cap) has only `0.18 mm` lateral clearance to `J1`'s hand-soldered rear shell pad (`GND`) and `0.00 mm` clearance across `J1`'s NPTH peg location
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new`
- **Finding:** Placing a standard 2.0 mm jumper cap on `J3` pins 1–2 (`4HR` — the default full-brightness and storage position) brings the cap body within `0.18 mm` of `J1`'s right rear PTH shell pad (`GND`), where a `0.50 mm` leg protrudes onto `F.Cu` and is meant to be hand-soldered (`DF-6`), and directly across the XY footprint of `J1`'s right NPTH locating slot.
- **Evidence:**
  - Verified via KiCad Python geometry audit of `designs/d18650/combined/kicad/boatlight.kicad_pcb` (in origin coordinates):
    - `J3` (`PinHeader_1x03_XKB_P2.00_RightAngle_SMD`, `F.Cu`) pins sit at `x = 44.00, 46.00, 48.00 mm` with pin tips at `y = 9.71 mm` (pointing toward the top edge, toward `J1`).
    - A typical `4.0 × 3.5 mm` 2.0 mm jumper cap seated on pins 1–2 (`x = 46, 48 mm`, `4HR`) occupies `x = 45.00..49.00 mm`, sliding in across `y = 6.21..9.71 mm`.
    - `J1` (`B.Cu`, `(45.50, 5.23)`) right rear PTH shell pad (`S1`, `0.90 × 1.40 mm`, `GND`) is centred at `(49.63, 8.33)`, with inner edges at **`x = 49.18 mm`** and `y = 7.63..9.03 mm` -> **`0.18 mm` lateral gap** to a hand-soldered fillet on a `0.50 mm` protruding leg.
    - `J1`'s right NPTH locating slot (`0.95 × 0.65 mm`) occupies **`x = 48.62..49.57 mm, y = 9.27..9.91 mm`** -> overlaps the cap slide-on zone (`0.00 mm` XY clearance; only clears if the plastic peg ends well below `F.Cu` inside the `1.6 mm` board).
    - For comparison, `J4` (`x = 30.3..34.3 mm`) has `0.68 mm` lateral clearance to `J2`'s rear shell pads (tight against a hand-soldered dome, though better than `J3`).
  - Conditions under which it fails: installing or removing the `4HR` jumper cap after `J1`'s shell legs are hand-soldered (`DF-6`); solder meniscus or a slightly wider (`4.2 mm`) cap blocks insertion or shorts exposed metal inside an open-top cap (`C5664`) to `GND`.
- **Suggested fix:** Shift `J3` left by `1.5–2.0 mm` (or relocate `J3`/`J4` further from `J1`/`J2`'s rear shell legs) before ordering.

##### AG-36 — Exposed un-resisted live `VBAT` on `J4.1` and `VLED` on `J3.1` (`2.0 mm` from `GND`) create a dead-short and 24/7 saltwater electrolysis hazard inside an unsealed tube
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new; contradicts DO-14 (marked Fixed)`
- **Finding:** `DO-14` wired `J4.1` straight to `VBAT` (always live 24/7 whenever a cell is installed) and `J3.1` straight to `VLED` with zero series resistance, `2.0 mm` away from pins pulled to `GND` in `STERN` (`J4.2`) and `8HR` (`J3.2`) modes.
- **Evidence:**
  - `designs/d18650/combined/kicad/netlist.md` lines 192–197, 448, 452: `J4.1 = VBAT`, `J4.2 = MODE_SEL`, `J4.3 = GND`; `J3.1 = VLED`, `J3.2 = BRIGHT_EN`, `J3.3 = GND`.
  - When a board is configured as `STERN` (`J4` cap on pins 2–3), `J4.1` (`VBAT`, `3.0–4.2 V` always-on, capable of `> 3 A` until `U2` overcurrent trips) stands exposed `2.0 mm` from the grounded metal spring inside the open-top `C5664` jumper cap on `J4.2`–`J4.3`.
  - In an unsealed marine tube after spray or capsize, saltwater across `2.0 mm` at `3.7–4.2 V` drives continuous electrochemical corrosion (`24/7` even while the light is OFF), rapidly eating the `J4.1` tin/gold pin and forming conductive dendrites. A metal tool, loose cap, or probe slipping across `J4.1`–`J4.2` (in STERN) or `J3.1`–`J3.2` (in 8HR while ON) dead-shorts the cell or `Q6`.
  - Conditions under which it fails: water ingress / condensation in the unsealed tube, or accidental bridging during bench testing or jumper swaps.
- **Suggested fix:** Insert a `470 Ω` 0805 resistor (`C17710`, existing BOM Basic part — no new feeder) in series with `J4.1` and another in series with `J3.1`. Short-circuit current drops from `> 3 A` to `< 9 mA`, while `470 Ω` against a `1 kΩ` saltwater film still holds `MODE_SEL` / `BRIGHT_EN` at `~68%` of rail (safely above `74HC14` `VT+` / `AO3400A` `Vgs(th)`). Apply conformal coating (`DO-15`) after bring-up.

##### AG-37 — `D36` (`DSK16`, 60 V 1 A Schottky) reverse leakage bypasses `U2` over-discharge cutoff and leaks forward around `U2` overcharge cutoff
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `new; contradicts DA-18 1 µA assumption`
- **Finding:** `D36` (`DSK16`, `C8678`, 1 A 60 V Schottky) sits in series with `R41 (5.1 kΩ)` directly across `U2`'s protection MOSFETs (`BAT_N` to `GND`). Its warm reverse leakage is orders of magnitude larger than the `1 µA` assumed in `DA-18` and `sim/revpol.py`, defeating `U2`'s `1.5 µA` over-discharge power-down protection, and it conducts forward around `U2` during an overcharge cutoff.
- **Evidence:**
  - `designs/d18650/combined/kicad/netlist.md` lines 173–175, 354–356: `BAT_N -> R41 (5.1 kΩ) -> D36.1 (K) -> D36.2 (A) -> GND`.
  - `designs/d18650/sim/revpol.py` lines 17, 65 and `REVIEWS.md` `DA-18` assume `D36` reverse leakage is `1 µA` (`4 µA` total post-cutoff drain).
  - Standard `DSK16` (`SK16` / `SS16` SOD-123FL 60 V 1 A Schottky) datasheets specify **`IR max = 200 µA` at `25 °C` (`60 V`) and `20 mA` at `100 °C`** (rising roughly `2×` every `10 °C`). At `2.4 V` reverse bias after `U2` trips over-discharge, a `DSK16` leaks tens to hundreds of `µA` at `43–60 °C` (stored in a hot boathouse or car), draining an already-depleted cell toward `0 V` (copper dissolution / internal short hazard on recharge) far faster than `U2`'s `1.5 µA` spec.
  - Conversely, if `U2` opens its charge FET on an overcharge fault (`V_cell > 4.30 V`, charger still trying to push current), `BAT_N` falls below `GND` and forward-biases `D36` through `R41`, allowing `~40–90 µA` trickle current around `U2`. (Low enough not to cause immediate thermal runaway, but it defeats clean zero-current cutoff.)
  - Conditions under which it fails: a deeply discharged cell left installed in warm storage after `U2` trips (`2.4 V`).
- **Suggested fix:** Replace `D36` with a low-leakage silicon switching diode (`1N4148W` or `BAV199`, `IR < 25 nA` at `25 °C`, `< 5 µA` hot) on the next revision (note: slightly higher `Vf ≈ 0.7 V` still keeps `U2.VM` around `-0.8 V`, far inside `-6 V`). On the prototype, measure actual `D36` leakage at `2.4 V` (room temp and `50 °C`) and do not leave discharged cells stored in the holder.

##### AG-38 — USB hot-plug ringing exceeds `U1` `6.5 V / 10 µs` limit, and `D28`/`D29` (`SS54`) forward drop pushes `U1.VIN` to its `4.5 V` UVLO floor on weak USB ports
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `known (AG-5, DO-18) + new (SS54 UVLO margin)`
- **Finding:** `D30` (`SMF5.0A`, `VBR = 6.4–7.0 V`, `VC = 9.2 V`) clamps above `U1` (`IP2312U`) `6.5 V` absolute maximum `VIN`, allowing low-resistance USB cables to violate `U1`'s `10 µs` transient limit; simultaneously, `D28`/`D29` (`SS54`) drop `0.30–0.40 V` at `1.5 A`, leaving `U1.VIN` at `4.35–4.50 V` on `4.75–4.85 V` USB ports.
- **Evidence:**
  - Verified by running `designs/d18650/sim/hotplug.py` on the scratch copy: **7 of 36 cases exceed `6.5 V` for `> 10 µs`**, peaking at `6.96–7.46 V` for **`16–191 µs`** (including `5.00 V, 1.5 µH, 0.05 Ω`: `7.22 V` for `18 µs`, and `5.25 V, 2.0 µH, 0.05 Ω`: `7.36 V` for `27 µs`). A faulty `> 6.5 V` USB adapter destroys `U1` continuously.
  - **New finding (`SS54` UVLO margin):** `netlist.md` lines 149–157 routes `VBUS_J1`/`VBUS_J2` through `D28`/`D29` (`SS54`, `Vf ≈ 0.35–0.40 V` at `1.5 A`, plus `~35 mV` trace drop from `routing_2026-12-09.md` L113–116). On a compliant low-end `4.75 V` USB port (or `5.0 V` through a `0.15 Ω` cable under load = `4.78 V`), `U1.VIN` falls to `4.35–4.45 V`, right at `IP2312U`'s `4.5 V` minimum operating / input-voltage-loop floor, throttling charge current or causing hiccuping.
  - Conditions under which it fails: plugging a low-resistance cable/bank into `J1`/`J2`, using a `> 6.5 V` defective charger, or charging from a long cable / `4.75 V` USB port.
- **Suggested fix:** Acceptable to defer hardware change to Rev 2 if prototypes are tested with controlled supplies first, as decided in `DO-18`. On the bench, scope `TP3` (`VBUS`) on hot-plug and test charging at `4.75 V`, `5.00 V`, and `5.25 V`. For Rev 2, replace `D28`/`D29` + `D30` with a `>= 20 V`-rated OVP load switch or ideal-diode ORing controller.

##### AG-39 — Unmet or borderline system requirements (acceptable for prototype testing, not production)
- **Severity:** Major | **Status:** Confirmed | **Prior review:** `known (AG-1, AG-2, AG-4, AG-6, AG-9, DO-1, DO-3, DO-7, DO-8, DO-11, DO-16, DL-15) + new (U9 +80 °C max rating)`
- **Finding:** Several top-level requirements are missed or borderline on paper, including one newly identified IC temperature limit (`U9` rated `+80 °C` max):
  1. **Nav runtime (`4.7 h` vs `6 h` target):** `design.json` / `results_range_levels.json` give `4.7 h` (`4.4–4.9 h`, `4.2 h` cold) at `2 nm` full brightness; `8.4 h` is only available via `J3` `8HR` (`1 nm`, boats `< 12 m`).
  2. **`2 nm` red intensity, sector cut-offs, and green wavelength bin:** Dead-ahead red (`3.61 cd` @ `25 °C`, `3.15 cd` @ `43 °C` on reference `T75 lobe 42` wall) misses `4.3 cd` (`5.4 cd` ISO 19009 lab); unscreened tube fails COLREG `1–3°` cut-offs (`1.74/2.31 cd` wrong-side at `-30°`, stern shines `6.3 cd` ahead; even a `40 mm` fin leaks `1.71/2.23 cd` at `-10°`); green `C17387904` spans `492–512.5 nm` unselected (failing `33 CFR 84.13` above `508–509 nm`).
  3. **Thermal limits on a `43 °C` night (including new `U9` `+80 °C` limit):** `results_thermal.json` shows the `43 °C` hot-case cell reaches **`60.8 °C`** (`> 60 °C` Panasonic discharge limit) and the hot-case board mean reaches **`71.4 °C`** (`94.7 °C` red LEDs). **`U9` (`SSP61CN3002MR`, `C2885732`) is rated `-40 °C` to `+80 °C` operating temperature** — leaving only `~8.6 °C` margin above board average (less when accounting for `AG-42`'s understated snubber heat). Charging throttles above `32.7 °C` in open air (`24.6 °C` in closed tube).
  4. **Driver `VIN` below rated `3.0 V` minimum (`DL-15`, `AG-9`):** At a `3.0 V` cell, `results_drivers.json` shows `VLED = 2.73 V` typical (`2.46 V` stacked worst case), below `TPS61165` `3.0 V` minimum operating spec and touching its `2.5 V` max UVLO (risking red blinking in the last ~12 minutes).
- **Suggested fix:** Do **not** hold the prototype order for these (building and measuring the real RowKraft tube and thermal rise is how to settle them), except note `U9`'s `+80 °C` rating during thermal testing and switch to a `+85 °C` / `+125 °C` supervisor on Rev 2 if board temperature near `U9` exceeds `70 °C` at `43 °C` ambient.

---

#### Minors

##### AG-40 — `U1` (`IP2312U_VSET`) `D1`/`D2` polarity (WITHDRAWN) and `D31` (`C2827313`) `VSET` interaction residual
- **Severity:** Minor | **Status:** Suspected (polarity half **Withdrawn**) | **Prior review:** `partially withdrawn (AG-3, DO-20); new residual (DA-24)`
- **Finding:**
  - **Withdrawn part (Step 1 Finding #7, polarity):** Step 1 flagged a suspected reversed-polarity risk on `D31` and `Q8`/`D32` because online `IP2312` schematics conflict on whether `D1`/`D2` source or sink current. **Withdrawn in Step 2:** `common/antigravity_review_response.md` (`AG-3`) and `REVIEWS.md` (`DO-20`) verified directly from the `IP2312U` V1.0 datasheet (Fig. 5) that `D1` and `D2` source current to LEDs grounded through resistors, matching the schematic.
  - **Retained residual (Suspected Minor):** `DA-24` subsequently changed `D31` from a small `3528` indicator LED (`C440441`) to the `150 mA` power red LED `C2827313`. A larger-area AlGaInP die has a lower microamp-level forward voltage (`~1.4–1.5 V` at tens of `µA`, dropping further warm). Because `U1` Pin 1 (`D1/VSET`) probes the pin at startup to select charge termination (`NC = 4.20 V`, `43 kΩ = 4.30 V`, `75/100 kΩ = 4.35/4.40 V`), `D31` conducting during the `VSET` probe could theoretically shift termination above `4.20 V`.
  - **What settles it:** Reading the `VSET` probe voltage/current spec in the `C605432` PDF (not downloaded here) and measuring `VBAT` at end-of-charge on the first board (`4.20 V ± 1%`).
- **Suggested fix:** Keep as-is for the prototype, but **must** verify `4.20 V` CV termination on a bench supply / monitored cell before any unattended charging (Step 6 of test plan).

##### AG-41 — Four open vias inside `BT1.1` SMD pad, and zero thermal vias under `U1` exposed ground pad (`pad 9`)
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (DL-8, DL-9, O6) + new (U1 thermal vias)`
- **Finding:** `BT1.1` (the mechanically stressed positive cell-holder pad) has four open `0.3/0.6 mm` vias directly inside its solder pad, while `U1` (`IP2312U`, ESOP-8, `~0.6–0.9 W` at `1.5 A` charging) has zero thermal vias under its `2.4 × 3.2 mm` exposed ground pad (`pad 9`) and no `GND` via within `1.5 mm`.
- **Evidence:**
  - Verified via KiCad Python audit of `boatlight.kicad_pcb`:
    - `BT1.1` contains 4 vias on `BAT_RAW`: `(40.35, 27.35)`, `(41.95, 28.15)`, `(41.72, 26.73)`, `(41.22, 27.60)` (intentional per `DL-8`/`DL-9`, but open vias in SMD pads wick solder and risk voiding under a cantilevered holder tab).
    - `U1` pad 9 (`B.Cu`, `2.4 × 3.2 mm`) has `0` vias inside it; the nearest `GND` via is `> 1.5 mm` away, limiting heat spreading from `U1` to `F.Cu` during `1.5 A` charging (making `U1` and nearby `TH1` run warmer on `B.Cu`).
- **Suggested fix:** Acceptable for the prototype (standard JLCPCB tenting partially mitigates `BT1.1` wicking, and `U1` still ties to `B.Cu` ground pour). On Rev 2, move the `BT1.1` vias just outside the pad (or specify resin-plugged vias) and add 4–6 thermal vias on `U1` pad 9 (or a ring immediately adjacent if avoiding via-in-pad).

##### AG-42 — Simulation discrepancies (`thermal.py` 2× snubber-loss bug and `R36` charging bug), snubber first-spike increase, and `R12`/`R13` single-string-open overload
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (DL-4 snubber peak) + new (thermal.py bugs, R12/R13 fault power)`
- **Finding:** Three small calculation/fault-mode gaps in the simulation and ballast sizing:
  1. **`thermal.py` understates snubber power by 2× and mis-assigns `R36`:** `designs/d18650/sim/thermal.py` lines 56–57 compute snubber dissipation as `0.5 * 220e-12 * V^2 * 1.2e6` (`23 mW` + `21 mW` = `44 mW`), missing the factor of `2` for charge + discharge per switching cycle (`C V^2 f = 46 + 43 = 89 mW`, which `routing_2026-12-09.md` line 93 calculated correctly). Also `thermal.py` line 67 adds `R36 = 0.04 W` during **charging**, when `D32` ("charge complete") is OFF (`D31` + `R6` is what dissipates `~10 mW` during charging).
  2. **Routed snubbers worsen initial SW peak (already documented in `routing_2026-12-09.md` L104):** `results_ringing.json` shows `R34/C25` (`23 nH` loop) raises U3's initial SW peak from `13.8 V` to `16.4 V` (pessimistic `16.6 -> 17.8 V`) and `R35/C26` (`18 nH` loop) raises U4's from `16.2 V` to `16.5 V`, while burning `~89 mW` (~`3.5%` of nav runtime), in exchange for damping the `20 ns` tail (`3.6 -> 0.9 V`).
  3. **`R12`/`R13` (`10 Ω` 0805) exceed derated power if one red string opens:** `netlist.md` lines 270–275 place `R12` and `R13` (`0805`, `125 mW` rated at `70 °C`, derated to `~103 mW` at `85 °C`) as string ballasts. If one red string fails open, `U3` pushes all `111–112 mA` through the surviving string, dissipating `0.112^2 × 10 = 125.4 mW` in its ballast resistor (`~122%` of `85 °C` derated rating).
- **Suggested fix:** Fix the two lines in `thermal.py` when rerunning thermal models; test marine VHF Ch 16 with and without `R34/C25/R35/C26` populated (DNP them if not needed to recover `~3.5%` runtime); optionally upgrade `R12`/`R13` to `1/4 W` 0805 on Rev 2.

##### AG-43 — `B.Silkscreen` text overlaps, `FID2`/`FID4` only `1.50 mm` from top board edge, and `R36` edge-keepout violation from `4×470 Ω` `D32` ballast overkill
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (DL-17, AG-12) + new (B.Silkscreen overlaps, FID2/FID4 edge clearance)`
- **Finding:**
  1. **`B.Silkscreen` overlaps:** Verified in `boatlight.kicad_pcb` and `boatlight_port.png`: `J2`, `R3`, and `R4` overlap the `'Port 625-632 nm'` board label on `B.Silkscreen`, and reference designators `R7`, `R36`, `R37`, `R38`, and `R40` sit over copper pads (so JLCPCB will clip them in silkscreen cleanup).
  2. **Fiducials near board edge:** `FID2` `(52.3, 1.5)` (`F.Cu`) and `FID4` `(6.1, 1.5)` (`B.Cu`) have centres `1.50 mm` from the `y = 0` top board edge (`2.0 mm` mask opening -> `0.50 mm` mask-to-edge clearance, well below JLCPCB's recommended `>= 3.85 mm` fiducial-to-edge clearance for conveyor rails). `FID2` at `x = 52.3 mm` also sits outside the `x <= 51.8 mm` rear edge zone (`DL-22`).
  3. **`R36` edge-keepout violation (`x = 3.77 mm`):** `R36`–`R38` were added in parallel with `R7` (`4 × 470 Ω = 117.5 Ω`, `DA-12`) solely to drive indicator LED `D32` (`C440440`) at `~16 mA`, pushing `R36` `1.03 mm` into the `4 mm` front edge zone. A single `470 Ω` resistor drives `D32` at `~4.3 mA` (`~300 mcd`), which is already brighter than `D31` and removes three resistors plus the keepout violation.
- **Suggested fix:** Move `FID2`/`FID4` inward (e.g. `y >= 4.0 mm`, `FID2 x <= 51.0 mm`) if convenient during the `AG-31`/`AG-32`/`AG-35` board update; tidy `B.Silkscreen` and drop `R36`–`R38` on Rev 2.

##### AG-44 — `bom.csv` splits `C2827313` across three rows (5 rows unticked by default on upload) and omits 2.0 mm jumper caps
- **Severity:** Minor | **Status:** Confirmed | **Prior review:** `known (quote.md, BO-2)`
- **Finding:** `designs/d18650/combined/fab/jlcpcb/bom.csv` lists `C2827313` on three separate lines (`D4–D17`, `D31`, `D33` at lines 10, 14, 16), causing JLCPCB's BOM parser to flag duplicate LCSC numbers and leave all three rows unticked (`qty 0`) alongside `BT1` and `J1`/`J2` (5 unticked rows total — easy to miss on upload). Also, the required 2.0 mm open jumper caps (`C5664`, two per board) are not supplied by JLCPCB (`quote.md`) and must be bought separately before bring-up.
- **Suggested fix:** Merge `D4–D17, D31, D33` onto one `C2827313` row in `bom.csv` (leaving only `BT1` and `J1`/`J2` to manually tick) and order `C5664` caps + `NCR18650GA` cells ahead of board delivery.

---

### 4. Earlier conclusions disagreed with

#### Key disagreements with earlier reviews

1. **`DF-4` (`designs/d18650/review/REVIEWS.md`, line 90, marked `Fixed`) — FALSE after `DA-26`:**
   `DF-4` still claims *"J1/J2 dams are 0.20 mm."* That held for the old SHOU HAN socket, **not** for the Amphenol `12401598E4#2A` swapped in under `DA-26` / `DL-21`. Direct inspection of `boatlight-B_Mask.gbr` (`%ADD14`) confirms `0.400 mm` openings on `0.500 mm` pitch = **`0.100 mm` white solder-mask dams** (`AG-31`).
2. **`prefab_review_2026-12-10.md` and `common/antigravity_review_response.md` ("No fault that stops an order") — STALE after `DA-26` / `DL-21`:**
   Both reviews predated the 2026-12-10 evening Amphenol USB-C change and therefore missed all four defects it introduced: `AG-31` (`0.100 mm` white mask dam), `AG-32` (`0.65 × 0.95 mm` NPTH slot `< 1.0 mm` and `0.15 mm` rear shell ring), `AG-33` (two-sided stencil/reflow conflict between `0.50 mm` protruding shell legs on B.Cu and `BT1` on F.Cu), and `AG-35` (`0.18 mm` clearance between `J3` `4HR` cap and `J1` rear shell pad).
3. **`DA-18` (`REVIEWS.md`, line 44, marked `Fixed`) and `design.json` line 187 — INCOMPLETE:**
   `DA-18` correctly protected `U2.VM`, but adding `R41 + D36` from `BAT_N` to `GND` invalidated `design.json` L187's assumption that `U9` stays isolated when a cell is reversed (`AG-34`: `SUPV_VDD = -4.01 V` unclamped / `-0.56 V` @ `0.34 mA` clamped while `U9.VOUT = +4.20 V` with USB). Additionally, `DA-18`'s `1 µA` leakage assumption for `D36` (`DSK16` 60 V 1 A Schottky) is unrealistic when warm (`AG-37`).
4. **`DO-14` (`REVIEWS.md`, line 113, marked `Fixed`) — TRADES A LOGIC GLITCH FOR A SHORT-CIRCUIT / CORROSION HAZARD:**
   Tying `J4.1` straight to `VBAT` and `J3.1` straight to `VLED` prevents saltwater from flipping `BOW` to `STERN` when the cap is on pins 1–2, but leaves an un-resisted `> 3 A` live `VBAT` pin exposed `2.0 mm` from `GND` 24/7 whenever the board is set to `STERN` (`AG-36`). Adding `470 Ω` series resistors on `J4.1` and `J3.1` gets the water immunity without the short-circuit or 24/7 electrolysis hazard.
5. **`DO-8` (`REVIEWS.md`, line 107, `Decided`) and `thermal.py` — SLIGHTLY OPTIMISTIC ON HOT-CASE LIMITS:**
   `thermal.py` omits `~44 mW` of boost snubber dissipation (`0.5 C V^2 f` instead of `C V^2 f`, `AG-42`), the `43 °C` hot-case cell already reaches `60.8 °C` (`> 60 °C`), and `DO-8` did not check `U9`'s `+80 °C` max operating temperature against the `71.4 °C` hot-case board mean (`AG-39`).
6. **`BO-2` / `DF-3` (`REVIEWS.md`, lines 89, 125) — UNDERSTATES TWO-SIDED PCBA PROCESS RISK:**
   Treating `DF-6` as a simple `$5` hand-solder note misses the stencil interference on `F.Cu` if `B.Cu` is reflowed first, and the `BT1` gravity/reflow retention issue if `F.Cu` is reflowed first (`AG-33`).
7. **`DA-12` (`R7` + `R36`–`R38` = 4× `470 Ω` for `D32`) — UNNECESSARY:**
   Four parallel resistors to keep `D32` at `~16 mA` forced `R36` into the `4 mm` edge keepout (`x = 3.77 mm`, `AG-43`); one `470 Ω` (`4.3 mA`, `~300 mcd`) is plenty for an indoor charge-complete LED.

#### Audit of `Fixed` / `Done` items in `designs/d18650/review/REVIEWS.md`

| ID(s) | Marked | Verified in current files? | Notes |
| --- | --- | --- | --- |
| `DF-4` | Fixed | **NO — Broken by `DA-26`** | `U6` is `0.150 mm` (OK), but `J1`/`J2` are now **`0.100 mm`** (`boatlight-B_Mask.gbr` `%ADD14`, `AG-31`). |
| `DA-18` | Fixed | **Partially — Side effects missed** | `Q3` source on `WRONG_POL_A` and `R41+D36` are present and protect `U2.VM`, but break `U9` reverse-bias protection (`AG-34`) and add warm Schottky leakage (`AG-37`). |
| `DO-14` | Fixed | **Partially — Unsafe as wired** | `J4.1=VBAT`, `J3.1=VLED` are present, but un-resisted (`AG-36`). |
| `DL-21`, `DL-22` | Done | **Present, but introduced defects** | Amphenol sockets and renamed labels (`BOW`, `4HR`) are in PCB/Gerbers, but caused `AG-31`, `AG-32`, `AG-33`, `AG-35`, and put `FID2` at `(52.3, 1.5)` (`AG-43`). |
| `DA-12`..`DA-17`, `DA-19`..`DA-25` | Done / Fixed | **Yes** | Verified in `netlist.md`, `bom.csv`, and PCB (`R17=7.5 Ω`, `J3`/`J4` headers, `Q9`/`Q10`, `U5` Schmitt buffers, `R39`/`R40`, `R8`/`R11` moved, `C2827313` on `D31`/`D33`, `C98190`, `C347475`). |
| `DL-1`..`DL-20` | Done / Fixed | **Yes** | Verified: `0` ERC, `0` DRC, `0` parity, `200` vias, only `BT1.1` (and `TP2`) have in-pad vias (`DL-9`), `C21` turned `180°` (`DL-18`), `C8` GND via added (`DL-19`), `J3`/`J4` labels resized (`DL-20`). |
| `DF-1`, `DF-2`, `DF-3`, `DF-8` | Fixed / Done | **Yes** | `cpl.csv` matches PCB positions & consistent rotation families; `J1`/`J2` at `180°`, `Y -6.33`; all 12 files in `gerbers.zip` match current PCB. |
| `DO-7`, `DO-13`, `DO-20` | Done | **Yes** | `DO-20` confirmed `D1`/`D2` sourcing in `IP2312U` V1.0 Fig. 5 (test `DA-24` `D31`/`VSET` residual on bench, `AG-40`). |

#### Triage of all Open / Optional items (`designs/d18650/review/REVIEWS.md` & `common/REVIEWS.md`)

| ID | Item | Triage | Reason |
| --- | --- | --- | --- |
| `DF-6` | Hand-solder `J1`/`J2` shell legs from `F.Cu` | **Must settle before ordering** | Coupled with `AG-33` two-sided reflow/stencil sequence and unconfirmed cost. |
| `DF-7` | Red LED (`C2827313`) anode corner-mark note | **Must settle before ordering** | Without it, JLCPCB may rotate 14 red LEDs `180°` on assembly. |
| `BO-2` | Prototype order checklist (`DF-6`, `DF-7`, jumper caps, cells, bore check) | **Must settle before ordering** | Add `AG-31`, `AG-32`, `AG-33`, `AG-34`, `AG-35`, `AG-36` fixes; order `C5664` caps and `NCR18650GA` cells separately. |
| `CS-3` | Measure real RowKraft beacon (bore first; optics/wall on bench) | **Bore before ordering (recommended); optics can wait** | Confirming bore `>= 55 mm` (or `>= 53.6 mm` min) takes 2 minutes and avoids mechanical scrap; optical wall tests require or pair with the prototype. |
| `DO-1` | Nav runtime `4.7 h` vs `6 h` | **Can wait for prototype** | No 18650 reaches `14.8 Wh`; measure real current and decide if `4.7 h` (`2 nm`) / `8.4 h` (`1 nm`) is acceptable or if a larger cell is needed for Rev 2. |
| `DO-3` | Tube wall transmission / `2 nm` red | **Can wait for prototype** | Needs real tube + lit board (`enclosure_test_plan.md`). |
| `DO-5`, `BO-3` | First-board bench checks | **Can wait for prototype** | Executed via Section 5 test plan below. |
| `DO-11`, `DO-16` | ISO 19009 / ABYC C-5 & sector cut-offs | **Can wait for prototype** | Enclosure/screen problem; test tape + fin on the real tube with prototype boards. |
| `DO-12` | Shorter sealed switch (`SKRAAME010`, `C139788`) | **Can wait for prototype** | Same pads (`<= 0.05 mm`); evaluate `KSC641` dry-switching (`40 µA` vs `1 mA` min) and height on prototype first. |
| `DO-15` | Conformal coating (`Optional`) | **Can wait until after bring-up** | Hand-coat after bench testing (masking `J1`/`J2`/`J3`/`J4`/`SW1`/`BT1`/`TP1`–`TP4`) rather than paying `$38.07` + `17 mm` JLCPCB keepouts on untested prototypes. |
| `DO-18` | USB hot-plug ringing (`TP3`) | **Can wait for prototype** | Measure `TP3` on bench first (Step 5) before redesigning front-end OVP for Rev 2. |
| `DO-19` | Green LED chromaticity bin (`492–512.5 nm`) | **Can wait for prototype** | Measure delivered lot with Opple Light Master; specify tight bin outside JLCPCB for production if needed. |
| `CM-6` | Tariff rate (`37.5%` assumed) | **Can wait for prototype** | Commercial cost item; verify actual duty paid on this prototype shipment. |

---

### 5. First power-up and test plan

Follow these steps **in order** on **Board #1** before fitting a real 18650 cell or leaving any board unattended. Use a current-limited bench power supply (PSU), a DMM, a `>= 100 MHz` oscilloscope with a short ground spring, an IR camera or thermocouple, and an Opple Light Master (for Step 9). Keep **Board #10** (or a single designated board) for Step 10's destructive/stress reverse-polarity check.

| Step | Test & setup | Expected value | Pass limit |
| --- | --- | --- | --- |
| **0. Cold visual & continuity check (NO POWER)** | Inspect `J1`/`J2` Row A pads, rear shell legs (`F.Cu` solder fill), `D4`–`D17`/`D31`/`D33` chamfered corner = anode (opposite silk dot), `U1`–`U9` pin-1 dots, `BT1` solder joints. Test fitting a `C5664` cap on `J3` (`4HR`, `8HR`) and `J4` (`BOW`, `STERN`) checking `J1`/`J2` clearance. Dry-fit board + uncharged cell in RowKraft tube. DMM ohms/diode check on `TP1` (`VBAT`), `TP2` (`VLED`), `TP3` (`VBUS`), `VOUT_RED`, `VOUT_GW` to `TP4` (`GND`). | No bridges, no lifted pads, `J3`/`J4` caps seat smoothly, clean tube fit. High-Z / diode drop (`> 1 kΩ` after cap charge) on all rails to `GND`. | Zero dead shorts (`< 100 Ω` on any rail = **STOP**). Correct polarity on all 16 red LEDs, 3 green, 8 white, `D28`–`D36`, and all ICs. |
| **1. Initial power-up & standby (bench PSU on `BT1`)** | Fit `J4` = `BOW` (pins 1–2), `J3` = `4HR` (pins 1–2). Connect bench PSU to `BT1.1 (+)` / `BT1.2 (-)` set to **`3.70 V`, `50 mA` current limit**. Note: `U2` (`XB5352A`) may start tripped until USB is briefly touched or `BAT_N` briefly bridged to `GND` (check `R26` recovery behavior). Measure `TP1` (`VBAT`), `TP2` (`VLED`), `U9.1` (`VOUT`), and PSU current. | Light stays **OFF** on power-up. `TP1 ≈ 3.70 V`, `TP2 < 0.05 V`, `U9.1 ≈ 3.70 V`, `I_PSU ≈ 15–30 µA` (`BOW`) or `50–70 µA` (`STERN`). | `I_PSU < 200 µA` (`BOW` & `STERN`), `TP2 < 0.1 V`, zero warm components. (If PSU hits `50 mA` limit, **STOP**.) |
| **2. `SW1` toggle & `TP1` turn-on dip** | Raise PSU current limit to **`1.20 A`**. Probe `TP1` (`VBAT`) and `TP2` (`VLED`) on scope (`TP4` ground). Press `SW1` to toggle ON, wait `2 s`, press `SW1` to toggle OFF. Repeat 5×. | Clean single-press toggle ON/OFF (`10 ms` debounce). `TP2` ramps cleanly (`Q6` soft-start) to `~3.55–3.65 V`. `TP1` dip `< 200 mV` (confirm with real cell later). | Reliable toggle every press; `TP1 - TP2 < 200 mV` steady; no brownout reset (`U9.1` stays `> 3.0 V`). |
| **3. Mode (`J4`) and brightness (`J3`) currents** | With PSU at **`3.70 V`**, turn OFF between moves and test all 4 combinations: (a) `BOW + 4HR`, (b) `BOW + 8HR`, (c) `STERN + 4HR`, (d) `STERN + 8HR`. Measure `I_PSU`, `VOUT_RED`, `VOUT_GW`, and string currents via DMM voltage across `R12`/`R13` (`10 Ω`, red strings), `R18`/`R19` (`10 Ω`, white strings), and sense resistors (`R14`/`R15`/`R17`/`R9`). | (a) `BOW+4HR`: `I_PSU ≈ 610–640 mA`, red `55.5 mA`/str (`555 mV` across `R12`/`R13`), green `66 mA`, `VOUT_RED ≈ 12.8 V`, `VOUT_GW ≈ 8.0 V`. (b) `BOW+8HR`: `I_PSU ≈ 350–380 mA`, red `33 mA`/str, green `39 mA`. (c) `STERN+4HR`: `I_PSU ≈ 390–430 mA`, white `52.5 mA`/str (`525 mV` across `R18`/`R19`), `VOUT_GW ≈ 12.3 V`. (d) `STERN+8HR`: `I_PSU ≈ 290–320 mA`, white `39 mA`/str. | Every string current within **±10%** of nominal; red strings balanced within **±5%**; white strings balanced within **±5%**; no wrong-color LEDs dimly lit (`< 0.1 mA` leakage). |
| **4. Low-voltage regulation & `U9` cutoff** | In `BOW+4HR`, step PSU down from `3.70 V` to `3.20 V`, `3.10 V`, `3.05 V`, then in `20 mV` steps to `2.80 V`. Measure `TP2` (`VLED`), red/green string currents, and exact cutoff voltage. Repeat in `STERN+4HR`. Also test `BT1` at `2.30 V` (after `U2` trips) to measure total post-cutoff drain (`U2` + `D36` leakage). | Red/green hold `>= 95%` current down to `3.10 V` and `>= 80%` at `3.05 V` (`TP2 ≈ 2.75–2.85 V`, no blinking). Clean latch-OFF at `3.00 V ± 60 mV` (`2.94–3.06 V`; `~3.05 V` if `AG-34` fix applied). Below cutoff, `I_PSU < 50 µA`. | Cutoff within `2.94–3.12 V`; no driver UVLO blinking before cutoff; light stays OFF when PSU rebounds `100 mV` after trip; `D36` reverse leakage at `2.4 V` `< 50 µA` room temp. |
| **5. USB-C hot-plug transient (`J1` and `J2`)** | Disconnect PSU (or leave at `3.7 V`). Put scope with short ground spring on `TP3` (`VBUS`) / `TP4` (`GND`), single-shot rising trigger `5.6 V`. Plug a live `5.0 V` / `5.25 V` USB-C supply (try a short low-R cable and a power bank) into `J1`, then `J2` (5× each). Check unused port's `VBUS` pin stays `< 0.5 V` (`R39`/`R40`). | Peak `< 6.5 V` on standard cables; `< 7.5 V` on low-R cables. Unused port `VBUS < 0.2 V`. | **Hard limit:** peak `< 9.0 V` and time above `6.5 V` **`< 10 µs`** (per `IP2312U` spec). If `> 10 µs` or `> 7.5 V`, log for Rev 2 OVP (`DO-18`). |
| **6. Charger `U1`, `4.20 V` termination (`AG-40`), `D31`/`D32`, weak-port UVLO, & `TH1`** | Fit a known-good partially discharged `NCR18650GA` (`~3.6 V`) or 4-quadrant battery simulator. Plug `5.00 V` USB into `J1`, then `J2` (test `500 mA`, `1 A`, `2 A` sources and a `4.75 V` bench supply on `VBUS`). Monitor `I_charge`, `VBAT` at `BT1`, `D31` (red charging), `D32` (green full), and `U1` temperature. **Watch `VBAT` continuously through CV taper — ABORT immediately if `VBAT > 4.25 V` (`AG-40`).** Warm `TH1` gently with hot air (`45–50 °C`) to verify NTC throttle & stop. | CC charge `1.50 A ± 10%` on `2 A` supply; `D31` ON while charging, `D32` ON and `D31` OFF when full; CV terminates at **`4.20 V ± 42 mV`** (`4.16–4.24 V`). `U1` charges smoothly at `4.75 V` input (check if `SS54` drop triggers throttle). `TH1` cuts current near `45 °C` and stops near `48 °C`. | Termination **`4.16–4.24 V`** (strict); `I_charge <= 1.65 A`; `D31`/`D32` states unambiguous; `U1` case `< 85 °C` open air; NTC stops charge cleanly when warmed. |
| **7. Live stern-to-nav hot swap (`J4`)** | PSU at `4.20 V`, light ON in `STERN` (`J3 = 4HR`, then `J3 = 8HR`). Probe `U4.FB` (`TP4` ground), single-shot trigger `1.0 V`. Move `J4` cap live from `STERN` to `BOW`. | `U4.FB` peak `<= 2.33 V` (`4HR`) / `<= 2.51 V` (`8HR`); green LEDs light immediately with no visible flash-damage. | `U4.FB < 2.80 V` (`3.0 V` abs max); green string `Vf` and brightness unchanged afterwards. |
| **8. Switch-node ringing & VHF radio check (optional)** | Light ON (`BOW+4HR`). Scope `U3.SW` and `U4.SW` with short ground spring, and hold a marine VHF radio on Ch 16 (`156.8 MHz`) `0.3–1.0 m` away (squelch open and closed). | SW peaks `< 20 V` (`40 V` max); no VHF squelch break. | Peaks `< 25 V`; no VHF interference. (If clean, optionally remove `R34`/`R35`/`C25`/`C26` on one board to measure `~3.5%` runtime gain.) |
| **9. Closed-tube thermal, runtime, and optics** | Assemble full board + charged `NCR18650GA` inside real RowKraft tube (`BOW+4HR`, then `BOW+8HR`, then `STERN+4HR`). Run `60 min` in still room air (`~25 °C`) with thermocouples on cell can, red LED pad, `TH1`, and `U9`. Measure cold vs 60-min intensity, chromaticity (`33 CFR 84.13`), and horizontal cut-off (bare and with tape + `40 mm` fin) using Opple Light Master. Run one full discharge to `U9` cutoff. | At `25 °C` ambient (`BOW+4HR`): cell `~39 °C` (`+14 °C` rise -> `<= 57 °C` projected at `43 °C`), red pad `~60–69 °C`, `U9 < 60 °C` (`< 78 °C` projected at `43 °C`), nav runtime `4.4–4.9 h` (`4HR`) / `7.8–8.6 h` (`8HR`), stern `7.1–7.9 h`. | Projected `43 °C` cell **`<= 60 °C`** and `U9 <= 80 °C`; green dominant wavelength **`<= 508 nm`** (or note bin drift); runtime within simulation range. |
| **10. Sacrificial reversed-cell test (LAST, 1 board only)** | On **one designated board** (after Steps 0–9 pass), connect bench PSU reversed (`-4.20 V`, **`50 mA` limit** first; then real cell) to `BT1`: (a) without USB, (b) with `5.0 V` USB plugged into `J1` (5 s each). Measure `D33` (red reverse-polarity LED), `TP1` (`VBAT`), `U9.2` (`SUPV_VDD`), `U2.VM`, and `U2.VDD`. Remove reversed source, restore normal cell, and re-verify Steps 1, 3, 4 (`U9` `3.00 V` cutoff) and `U2` protection. | `D33` lights (`~3–4 mA`); `Q2` stays OFF; `U2.VM ≈ -0.5 V`. *(If `AG-34` fix is NOT applied, expect `U9.2 ≈ -0.56 V` to `-4.0 V` — verify whether `U9` survives!)* | No smoke/heating; after restoring normal polarity, standby current, `SW1`, `U9` `3.00 V` cutoff, `U2` protection, and `4.20 V` charging all pass unchanged. |

---

### 6. What was found sound, and what could not be checked

#### Found sound (verified)
- **KiCad rule & parity checks (on scratch copy):** `kicad-cli sch erc --severity-all` = `0` non-library findings; `kicad-cli pcb drc --schematic-parity --severity-all` = `0` non-library findings, `0` unconnected, `0` schematic parity mismatches; `common/fab/netlist_md.py --check` passed (`0`).
- **Order-file parity:** Freshly exported Gerbers and Excellon drill files match all 12 files inside `designs/d18650/combined/fab/jlcpcb/gerbers.zip` (identical modulo timestamps). All 134 PCB footprints account cleanly for `124` BOM/CPL parts + `10` excluded (`FID1`–`FID6`, `TP1`–`TP4`). Zero LCSC, MPN, or footprint mismatches between schematic, PCB, and `bom.csv`.
- **CPL rotation algebra:** Every part family in `cpl.csv` follows consistent JLCPCB mirrored-bottom (`(base - brot) % 360`) and top (`(base + brot) % 360`) offsets, and `J1`/`J2` (`180°`, `Y -6.33`) match the documented preview check (`DF-8`).
- **`U6` white solder-mask dam:** Directly verified in `boatlight-B_Mask.gbr` (`%ADD31`) as `0.350 mm` opening on `0.500 mm` pitch = `0.150 mm` dam (passes JLCPCB's `0.130 mm` white-mask minimum).
- **Power-button, logic, and reset architecture:** `SW1 -> R20/C13 -> U5A (74HC14)` Schmitt debounce, `U5E/U5F` buffered `PWR_CLR` (`< 10 ns/V` edge into `U6`), and power-up race (`U9` stays LOW during `~23.5 ms` startup while `C13` charges in `~9 ms`) reliably hold the light OFF on cell insertion. `J3`/`J4` silkscreen labels (`BOW`/`STERN`, `4HR`/`8HR`) match the schematic logic polarity (`U5B`/`U5C`, `Q9`/`Q10`).
- **Boost driver passive sizing & switching loops:** `L1`/`L2` (`FNR5040S220MT`, `Isat >= 1.5 A`) clear `TPS61165` `1.2–1.44 A` current limit; `D34`/`D35` (`DSK16`, `60 V`) clear `38 V` OVP; `TPS61165` `CTRL` pull-down (`400 kΩ` min) vs `R27 (100 kΩ)` gives `>= 2.16 V > 1.2 V` HIGH threshold; `Q4`/`Q5` (`AO3422`, `Rds(on) < 200 mΩ @ 2.5 V`) handle stern-to-nav hot swap safely (`FB <= 2.51 V`); power via current targets (`<= 0.25 A` nav, `<= 0.50 A` charging) and `<= 3 mV` GND return hold across all 200 vias.
- **Cell & holder radial fit (assuming `55.0 mm` bore):** `BT1`'s chamfered body clears a `55.0 mm` bore by `+2.42 mm` and a centred `18.6 mm` 18650 cell clears by `+1.46 mm`.

#### Could not be checked
- **Live JLCPCB stock, pricing, and component availability:** Local JLCPCB database (`%APPDATA%/konnect/jlcpcb.db`) is not downloaded in this environment (and rule prohibits downloading without asking); stock relies on `prefab_review_2026-12-10.md` and the 2026-12-10 10:30 pm quote in `quote.md`.
- **Manufacturer mechanical/electrical PDFs not in repo:** Could not download or directly inspect the full Amphenol `12401598E4#2A` drawing `C12401598` rev 4 (exact NPTH locating peg diameter & height below `B.Cu`), the `IP2312U_VSET` (`C605432`) datasheet PDF (exact `VSET` startup probe current/voltage window), `XB5352A` internal `VDD` reverse-polarity clamping structure (`AG-10`), or `SSP61CN3002MR` internal `VIN` ESD clamp topology (`AG-34`).
- **Physical enclosure & hardware:** Real RowKraft tube inner diameter (`CS-3`), actual plastic wall transmission and scattering lobe (`DO-3`), real-board thermal rise and EMC/VHF emissions, and paid standards (`ABYC C-5` and non-sample clauses of `ISO 19009:2015`).

---

### Prompt for this review

````markdown
Do the final design review of the d18650 combined board in this repository (C:\Users\Jim\repos\rowing_lights) before I order the first prototype: 10 assembled boards from JLCPCB. Decide whether the files in designs/d18650/combined/fab/jlcpcb are ready to order as they are. Nothing has been built or tested.

The board is a navigation light for rowing shells. A boat carries two identical boards, one set as the red and green bow light and one as the white stern light. Start with README.md, AGENTS.md, designs/d18650/design.json and designs/d18650/combined/kicad/netlist.md.

Requirements:
- Drop-in replacement for the RowKraft Beacon board (55 x 109 mm) in its enclosure, an unsealed white translucent tube
- Runs from one replaceable 18650 cell, charges over USB-C
- Sidelight range 2 nm for boats of 12 m and over, 1 nm below 12 m
- Nav runtime 6 h
- Works on a 43 °C (110 °F) night
- Cost target $35, board alone

A prototype may miss a requirement if building it is how we find out. It must be safe, work well enough to test, and be assembled correctly.

## Rules

- Follow the "Ground rules" in AGENTS.md. Never edit KiCad files.
- Review only: don't change, commit or push anything. The only file you may change in the repository is common/antigravity_review.md, as described under Report.
- Review the working tree. Record the commit hash and `git status`.
- Run kicad-cli, simulations and other scripts only on a copy in a temp folder, because many overwrite their results. Leave out .venv and .venv-cad; call the original .venv Python by full path.
- No orders, uploads or quote requests. Ask before downloading a file; reading datasheets online is fine.

## Step 1: your own review

Don't open any REVIEWS.md, review/ folder, review summary PDF or common/antigravity_review*.md yet. Treat the report, design.json, READMEs, simulation results and comments as claims to check, not facts.

Review the whole design as a senior engineer signing it off would. You choose the method and where to dig, but cover at least:
- Circuit: every part against its manufacturer's datasheet, in every operating, charging and fault state
- Safety: battery, charging, heat, water, single failures and user mistakes
- Board: layout, footprints, polarity, rule checks, mechanical fit
- Order files: gerbers, drills, BOM and placement against the current schematic and board, part choice and stock, and whether the factory can build it without guessing
- Performance: light output, colour and sector, runtime and temperature, including whether the simulations match the circuit and support their conclusions
- Testing: whether the first boards can be powered up safely, measured, programmed or set, and reworked

Then look for what that list misses. Save your findings to a file in your temp folder as you go, and finish them before step 2.

## Step 2: compare with earlier reviews

Read designs/d18650/review/, common/REVIEWS.md, common/antigravity_review.md and common/antigravity_review_response.md. Then:
- Mark each finding as new, known (give the ID) or contradicting an earlier conclusion.
- Check that items marked Fixed or Done really are in the current files.
- Decide whether each open item must be settled before ordering or can wait for the prototype.
- Challenge earlier conclusions and decisions you think are wrong, with reasons.
- Don't delete step 1 findings; if you change your mind, mark them withdrawn and say why.

## Evidence

- Each finding needs the file, the part, net or line, the calculation or datasheet section, and the conditions under which it fails.
- Label it Confirmed (you verified it) or Suspected (say what would settle it). Try to disprove serious findings first.
- If you can't find a datasheet or run a check, say so; never guess.
- Don't pad. If an area is sound, say what you checked and move on.

## Report (common/antigravity_review.md)

This file holds all your reviews, newest first. Don't open it until step 2. Insert your new section with a script or an exact edit, never by rewriting the file, and leave the text of earlier reviews unchanged.

- Add a row for this review at the top of the Contents table, in the same form: date, linked title, finding numbers, model, commit.
- Put your section above the previous review, starting with an anchor and a heading in the same form: "## <date>: d18650 final review before the prototype order (AG-31 to AG-n)". Use ### and #### for headings inside it, and a --- line between reviews.
- End your section with "### Prompt for this review", followed by this whole prompt, copied exactly from its file into a ````markdown block.
- Copy the file to your temp folder before inserting. Afterwards, compare with that copy to check that only your additions differ and the Contents links work. (The file already has uncommitted changes, so `git diff` shows more than yours.)

Your section has these parts:

1. Verdict: order as is, order after listed fixes, or don't order. Give the main reasons.
2. Must do before ordering: each fix, or question for JLCPCB, with the exact change.
3. All findings, most serious first: ID (AG-31 on, continuing the earlier review), severity, Confirmed/Suspected, finding, evidence, suggested fix, new/known. Severity: Blocker = unsafe, won't work, or will be built wrong; Major = misses a requirement or likely to fail in use; Minor = worth fixing, doesn't hold the order.
4. Earlier conclusions you disagree with.
5. First power-up and test plan, in order, with the expected value and pass limit for each measurement.
6. What you found sound, and what you could not check.

Finish by replying with the verdict, the must-do list and the five most important findings.
````

---

<a id="2026-12-10-both-designs"></a>

## 2026-12-10: Both designs (AG-1 to AG-30)

**Reviewed working tree:** `C:\Users\Jim\repos\rowing_lights`
- **Commit (`HEAD`):** `4bc199d70eb87b7aafac226421ee56c16628544e` (`main`)
- **Uncommitted changes present in working tree at completion (`git status`):**
  - Modified (`common/`, `report/`, `designs/preliminary/review/`): `AGENTS.md`, `Boat Light Design Report.pdf`, `common/Shared Review Summary.pdf`, `common/optics/sidelight_cylinder_model.py`, `designs/preliminary/review/Preliminary Design Review Summary.pdf`, `report/front.md`
  - Modified (`designs/d18650/`): `combined/fab/jlcpcb/{cpl.csv, gerbers.zip, quote.md}`, `combined/kicad/{boatlight.kicad_pcb, boatlight.kicad_pro, boatlight_port.png, boatlight_starboard.png}`, `combined/kicad/bow_light_fp.pretty/USB_C_Receptacle_SHOUHAN_TYPE-C-6PFS-4J-H7.5-IPX8.kicad_mod`, `design.json`, `report/section.md`, `review/{README.md, REVIEWS.md, d18650 Design Review Summary.pdf, heat_and_brightness_2026-12-10.md, routing_2026-12-09.md}`, `sim/{README.md, paths_copper.json, results_brightness.json, results_match_ntc.json, results_paths.json, results_range_levels.json, results_thermal.json, thermal_board.npz}`
  - Untracked (aside from this review): `designs/d18650/review/{iso_19009_2026-12-10.md, prefab_review_2026-12-10.md}`, `designs/d18650/sim/{screens.py, results_screens.json}`
  - Unchanged relative to `HEAD`: all `designs/preliminary/` KiCad/fab/sim files and `designs/d18650` `.kicad_sch` / `bom.csv`. *(Note: `2026-12-10 evening` updates implementing `DL-18`..`DL-20` and `DF-6` landed on `d18650` PCB/gerbers/cpl/sim during Step 2 and were re-verified before closing.)*
- **Review phase:** Step 1 independent review (`AG-1`..`AG-30`) completed prior to opening any `REVIEWS.md`, `review/` directory, `common/Shared Review Summary.pdf`, or `*Design Review Summary.pdf`; **Step 2 comparison and post-evening verification completed** against all prior review docs, summary PDFs, git history (`14c8fd9`..`4bc199d`), and updated working-tree KiCad/Gerber/sim files.

---

### 1. Verdict per design

#### `designs/d18650` — **Not ready for full production / compliant `2 nm` service; Ready for prototype bring-up AFTER listed fixes (`AG-2`, `AG-3`, `AG-5`, `AG-6`)**
- **Strengths:** Clean `74HC14` Schmitt buffering ahead of `U6` (`AiP74LVC1G74`), `FNR5040S` boost inductors (`22 µH`), `DSK16` (`60 V`) boost diodes with `10 Ω + 220 pF` SW snubbers, `XB5352A` cell protection + `Q2/Q3` reverse-polarity switch + `D36/R41`, thermal NTC charging monitor (`TH1`), and `100%` parity between KiCad `gerbers`/`bom`/`cpl` (`0` ERC, `0` DRC errors/unconnected).
- **Blocking / major gaps:**
  1. **Verify `U1` (`IP2312U_VSET`, `C605432`) `D1/D2` polarity (`AG-3`, Suspected Critical):** `D31` and `Q8`/`D32` are wired assuming active-HIGH sourcing, whereas Injoinic `IP2312` docs disagree (many schematics sink active-LOW on `D1`/`D2`) and `D1` is multiplexed with `VSET`.
  2. **Misses `6 h` nav runtime (`4.7 h` typical, `4.2 h` cold, `AG-1`)** and **misses `2 nm` (`4.3 cd`) dead-ahead intensity** on forward-scattering walls (`3.61 / 3.16 cd` on `T75 lobe 42`, `1.85 / 1.61 cd` on `lobe 18`, `AG-4`), with an unselected `492–512.5 nm` green bin exceeding the `~508–509 nm` `33 CFR 84.13` boundary (`AG-28`).
  3. **Fails COLREG Annex I / `33 CFR 84.15` horizontal sector cut-offs (`1–3°`) & all-round white spill (`AG-2`):** Unbaffled translucent cylinder shines across the bow (`1.74 / 2.31 cd` at `-30°`) and ahead from the stern; even external tape + a `40 mm` fin (`results_screens.json`) leaks `1.71 / 2.23 cd` at `-10°` and `0.45–1.36 cd` at `-20°`.
  4. **Overvoltage & thermal margins (`AG-5`, `AG-6`, `AG-7`):** `SMF5.0A` clamps at `6.4–9.2 V` vs `IP2312U` `6.5 V` max `VIN`; `43 °C` `hot case` cell reaches `60.8 °C` (`> 60 °C` spec); board-mounted `TH1` hits `47.2 °C` in `35 °C` open air (`cell = 42.7 °C`), prematurely throttling charging; unsealed board needs conformal coating (`$3.81/bd`, unquoted in base cost).

#### `designs/preliminary` — **Not ready (Do NOT build as submitted; HOLD/CANCEL PCBWay order `2026-12-08` immediately)**
- **Critical PCBWay order issue (`AG-14`):** Submitted at `8:05 am` on `2026-12-08` (`W1279800AS1V1` / `T-1V2W1279800A`, `34` parts / `84 SMD`, commit `14c8fd9` at `07:59:18`) **before** afternoon schematic/layout fixes (`7f9afa8` at `11:06`, `752566b` at `13:40`) adding `R25` (jump-start), `R26/C23` (inrush soft-start), `D32/D33` + `R2/R4 = 10 Ω` (red overcurrent fix), `FID1-6`, and `TP1-4`. Additionally `U5`/`U8` (`VSSOP-8`, `0.5 mm` pitch) have `0.150 mm` copper gaps and—via board-wide `pad_to_mask_clearance = 0.05` verified in Step 2—actual **`0.050 mm`** solder-mask dams (`B_Mask.gbr` `ADD23`), violating PCBWay's `0.22 mm` white-mask minimum (`PX-13`). *(See §3 regarding conflicting `mask_color` / `pcbway_mask_bridge` notes claiming `14c8fd9` vs `"don't change the order"`.)*
- **Electrical, safety, and compliance blockers:**
  1. **Unsafe LiPo charging (`AG-15`):** `TP4056` `TEMP` is grounded (`0–45 °C` cutoff disabled) on an un-rated `YDL 113442` pouch (`46.9 °C` closed-tube low-cell @ `35 °C`; cold-charge `< 10 °C` unprotected).
  2. **Logic reliability defects (`AG-17`):** `AiP74LVC1G74` (`U5`, `U8`) `~CLR` pins see unbuffered `10 ms` / `100 ms` RC ramps (`~10^6x` slower than `10 ns/V` max), and `U5` outputs directly drive `100 nF` capacitors (`C12`, `C13`), hidden by ideal `d_dff` models in `logic.py`.
  3. **Undersized boost passives (`AG-19`):** `SWPA4020S220MT` (`Isat 1.05 A`) vs `TPS61165` `1.2–1.44 A` `ILIM`, `B5819W` (`40 V`) vs `38 V` OVP with no SW snubbers.
  4. **Misses `6 h` nav runtime (`5.1 h`, `AG-18`), fails `2 nm` sidelights warm / forward-scattering (`AG-16`), and fails horizontal sector cut-offs (`AG-16`).**

---

### 2. Findings tables

*(Severity: **Critical** = safety hazard or board won't work / fails legal light rules where claimed; **Major** = misses a requirement or likely to fail in use; **Minor** = worth fixing, doesn't block a prototype build. Every Step 1 finding is preserved intact and tagged in `Prior review` against earlier conclusions.)*

#### A. `designs/d18650`

| ID | Sev | Status | Finding | Evidence | Suggested fix | Prior review |
| --- | --- | --- | --- | --- | --- | --- |
| **AG-1** | Major | Confirmed | **Misses 6 h nav runtime (`4.7 h` typ, `4.2 h` at `0–5 °C`)** | `designs/d18650/design.json` (`key_figures.nav.runtime_h: 4.7`, `runtime_range_h: [4.4, 4.9]`, `cell_power_W: 2.5`), `sim/results_range_levels.json` (`full brightness`: `cell_W=2.47`, `runtime_h=4.7`), `sim/results_drivers.json` (`nav_3V7`: `I_cell_mA=616`, `nav_3V3=723`, `nav_3V0=849`), `report/section.md` L27, L70–76. `J3` `8 h` jumper achieves `8.4 h` (`1.38 W`) only by dropping sidelights below `2 nm` (`66/39 mA`). Fails whenever >=12 m boats need `2 nm` for >4.7 h. | Either formally scope `2 nm` mode to `~4.5 h` (`8 h` jumper for `<12 m` `1 nm` only), add cell capacity, or use directional optics so `2 nm` needs `<1.7 W`. | `known` (`heat_and_brightness_2026-12-10.md`, `iso_19009_2026-12-10.md`) |
| **AG-2** | Critical | Confirmed | **Unscreened tube fails COLREG Annex I / `33 CFR 84.15` sector cut-offs (`1–3°`) & all-round white spills forward; `section.md` overstates `40 mm` fin cutoff** | `designs/d18650/sim/results_screens.json`, `sim/screens.py`, `report/section.md` L95–96. Unscreened (`fin=0`, `75 %, forward`, `30 °C`): red bleeds `1.74 cd` and green `2.31 cd` at `-30°` across bow (`-10°`: `2.81 / 3.72 cd`); stern shines all-round (`6.25–16.49 cd`, `~4.1–4.5 cd` forward on holder side). Even with `90°` tape + `40 mm` bow fin (`results_screens.json`), `75 %, forward` leaks `1.71 cd` red / `2.23 cd` green at `-10°` and `0.45 / 0.60 cd` at `-20°` (`full diffuser`: `4.20 / 5.43 cd` at `-10°`, `1.07 / 1.36 cd` at `-20°`), contradicting `section.md` L95 ("ends the wrong colour by about 20°"). Clearer tubes (`85 %`, `90 %`) fail `2 nm` dead ahead (`1.25`, `0.85 cd`). | Fit an internal opaque septum/screen on the bow/stern board centerline or directional optics in a clearer tube/window; verify horizontally with a goniometer. (Or use single all-round white under Rule 25(d)(ii) if sidelights are omitted.) | `known (CS-1, DO-16) / contradicts DO-16 & section.md` |
| **AG-3** | Critical | Suspected | **Possible reversed `U1` (`IP2312U_VSET`) `D1`/`D2` LED pin polarity (`D31`, `Q8`/`D32`) and `VSET` startup conflict** | `designs/d18650/combined/kicad/netlist.md` (`U1.1 D1 -> CHG_D1 -> R6 470 Ω -> D31.2 A -> D31.1 K -> GND`; `U1.3 D2 -> CHG_D2 -> Q8.1 G`, `R33 100k -> GND`). Several Injoinic `IP2312` app schematics drive `D1`/`D2` as current-sinking/open-drain pins (LED cathodes to `D1`/`D2`), while others tie LEDs to `GND`; additionally `U1.1 (D1)` doubles as `VSET` (`NC=4.20 V`, `43k=4.30 V`, `75k/100k=4.35/4.40 V`). If active-LOW, `D31` and `D32` never light; if `VSET` sources probe current above `D31` `V_f` (`~1.8 V`), `R6+D31` could corrupt charge voltage selection. **Settles by:** reading official `C605432` (`IP2312U_VSET`) datasheet schematic/truth table directly and bench-verifying D1/D2 behavior. | Confirm `C605432` datasheet diagram before fab (no download attempted without approval). On first board, measure `CHG_D1`, `CHG_D2`, and full-charge voltage (`4.20 V`). | `new` (pins checked in `DA-11`/`DA-12`/`DA-24` & `prefab_review`, but `D1`/`D2` sink-vs-source & `VSET` probe missed) |
| **AG-4** | Major | Confirmed | **Dead-ahead `2 nm` (`>= 4.3 cd`) fails on forward-scattering tubes or warm low-bin LEDs; unselected green bin (`492–512.5 nm`) risks `33 CFR 84.13` failure** | `designs/d18650/sim/results_range_levels.json` (`full brightness`, `111/66 mA`), `fab/jlcpcb/bom.csv` (`D1–D3` `C17387904`, `D4–D17` `C2827313`), `common/enclosure/calc/chroma.py` (`chroma.txt`). At `T75 lobe 42`: red `= 3.61 cd` (`25 °C`, `79%` pass rate) / `3.16 cd` (`43 °C`, `49%` pass — note `section.md` L101 writes `3.15 cd`). At `T75 lobe 30`: `2.78 / 2.43 cd`; `T75 lobe 18`: `1.85 / 1.61 cd` (`0%` pass). Green `C17387904` spans `492–512.5 nm` unselected; `chroma.py` shows `>=510 nm` (`FWHM <=30 nm`) fails `33 CFR 84.13` (`508 nm -> y=0.6637 True`, `510 nm -> y=0.6849 False`; boundary `508–509 nm`). | Measure real RowKraft tube optics first; specify `<=508 nm` wavelength bin or test lot color; increase red/green current or directional optics if tube scatters forward. | `known (DO-16) / contradicts DA-5` (`4.4 cd`) |
| **AG-5** | Major | Confirmed | **TVS `D30` (`SMF5.0A`) clamping (`6.4–9.2 V`) exceeds `U1` (`IP2312U`) `6.5 V` `VIN` abs max** | `designs/d18650/combined/kicad/netlist.md` (`D30`, `U1.8`, `C1`, `C21`, `R28 2.2 Ω`, `C23 10 µF`), `SMF5.0A` spec (`V_BR = 6.40–7.00 V @ 10 mA`, `V_C = 9.2 V @ 21.7 A`), `IP2312U` `VIN` abs max `-0.3..6.5 V`. USB hot-plug inductive overshoot or a `>6.5 V` faulty adapter / surge sees `U1.VIN` exceed `6.5 V` before `SMF5.0A` clamps. | Use an input OVP IC / load switch (`>=16–28 V` rated front end) or lower-`Vc` TVS moved ahead of `D28/D29` (`SS54` drop subtracts `~0.4 V`). | `new` (`prefab_review S1` / `DL-18` fixed `C21` `180°` -> `5.2 mm` return, still missed `D30` `6.4–9.2 V` clamp > `6.5 V`) |
| **AG-6** | Major | Confirmed | **Closed-tube `43 °C` hot case exceeds `NCR18650GA` `60 °C` spec (`60.8 °C`), while PCB-mounted `TH1` prematurely throttles `35 °C` open-air charging (`TH1 = 47.2 °C` vs cell `42.7 °C`)** | `designs/d18650/sim/results_thermal.json` L96–110, L175–224; `NCR18650GA` spec (`60 °C` discharge, `45 °C` charge). In `nav still air` @ `43 °C`: cell `= 55.9 °C` (`red_Tj_max = 88.7 °C`), `hot case` cell **`= 60.8 °C`** (`red_Tj_max = 99.8 °C`, `cell 60 °C` crossed at `42.1 °C` ambient). During charging in `room air @ 35 °C`: cell is `42.7 °C` (`<45 °C` safe), yet board-heated `TH1` (`U1`, `D28`/`D29` copper) reads **`47.2 °C`**, forcing half-rate above `32.7 °C` (`27.7 °C` hot case) and cutoff above `42.7 °C` (`40.4 °C` hot case). (Also closed-tube charging @ `25 °C` hits `TH1 = 45.3 °C`, halving current.) | Isolate `TH1` thermally from `U1`/`D28`/`D29` (slot or lead-free thermal gap) or place NTC against the cell body; limit hot-night continuous run or lower thermal impedance. | `contradicts DO-7, DO-8` (`Decided`) |
| **AG-7** | Major | Confirmed | **Unsealed enclosure exposes bare `0.5 mm` pitch logic (`U6`), boost nodes (`12–14.6 V`), and open headers (`J3`/`J4`) to water; conformal coating (`$3.81/bd`) omitted from baseline** | `designs/d18650/combined/kicad/netlist.md` (`J3`, `J4`, `U6`), `report/section.md` L43, L62, `quote.md` L3118. Tube is unsealed; `SW1` is IP67, but `J3/J4`, `TP1–TP4`, and all SMD pins have no coating in the `$261.90` quote. If a jumper cap falls off or is omitted, `100 kΩ` pull-ups (`R21`, `R44`) can be overridden by `~1 kΩ` salt-water films; moisture across `U6` (`0.15 mm` pad gap) or boost pins risks corrosion/shorts. | Apply acrylic conformal coating (`$38.07` / 10 boards per JLCPCB quote, masking `J1–J4`, `SW1`, `BT1` springs) and ensure positive cap retention on `J3`/`J4`. | `known` (`iso_19009_2026-12-10.md`, `prefab_review_2026-12-10.md`) |
| **AG-8** | Minor | Confirmed | **USB-C `5.1 kΩ` `Rd` (`R1–R4`) requests default `500/900 mA` while `U1` attempts `~1.25 A` (`1.49 A` charge)** | `designs/d18650/combined/kicad/netlist.md` (`R1–R4 5.1 kΩ`; `R5 100k || R30 1M = 90.9 kΩ` -> `~1.485 A` chg), `design.json` (`1.25 A` USB). Weak `500 mA–1 A` USB ports may droop to `U1` VIN-DPM (`~4.5 V`) or trip host OCP / cycle. | Document `>=1.5 A` USB adapter requirement or adjust `ICHG` (`R5`) to `~1.0 A` if compatibility with standard USB ports is desired. | `known` (`prefab_review_2026-12-10.md`) |
| **AG-9** | Minor | Confirmed | **`TPS61165` `U3` worst-case `UVLO` (`2.5 V` max) lies above `nav_3V0_worst` simulated `VIN_driver` (`2.456 V`)** | `designs/d18650/sim/results_drivers.json` (`nav_3V0_worst`: `VBAT=2.578 V`, `VIN_driver=2.456 V`, `r.I_in=911 mA`), TI SLVS790 (`V_UVLO` `2.2 V` typ / `2.5 V` max). `drivers.py` uses `2.20/2.27 V`, so a high-UVLO `TPS61165` can drop out/chatter just before `U9` (`3.0 V ±2%`) cuts off. | Bench-verify `U3` regulation stability down to `U9` cutoff (`2.94–3.06 V` cell) under worst-case load. | `new / contradicts DL-15` (`power_paths` L49 knew `2.5 V` UVLO, `drivers.py` used `2.20/2.27 V`) |
| **AG-10** | Minor | Confirmed | **Reversed `4.2 V` cell forward-biases `U2` (`XB5352A`) `VDD` (`-4.2 V` via `R8 470 Ω`); live-USB -> reversed cell transiently spikes `VM` to `-8.4 V`; `1.0 V` tripped cell stays locked off (`30 µA`)** | `designs/d18650/combined/kicad/netlist.md` (`U2`, `R8`, `R26`, `R41`, `D36`), `designs/d18650/sim/revpol.py` output. `revpol.py` omits `U2.VDD` pin (`R8 470 Ω`): reversed `4.2 V` drives `~7.4 mA` into `U2`'s `GND->VDD` ESD diode (`VDD >= -0.3 V` abs min). `USB, then reversed 4.2 V` spikes `VM` to `-8.40 V` (`<0.5 ms`, vs `-6 V` abs rating) as `C14` discharges. `tripped cell 1.0 V` (`Q3 Vth=1.45 V`) leaves `Q2` off (`0.030 mA` trickle — safe reject for a dead cell). (`VBAT` `-1.83 V` in `revpol.py` clamps to `~-0.5 V` at `35 µA` via IC ESD diodes on hardware.) | Test repeated reversed-cell insertions (`±` USB) on one unit to confirm `U2` (`R8 470 Ω`) survives; make `BT1` `+`/`-` polarity silkscreen unmissable. | `known (DA-20)` + `new` (`U2.VDD` forward-bias omitted in `revpol.py`) |
| **AG-11** | Minor | Confirmed | **Stern `3000 K` white (`C5220765`, `13 mm`, `52.6 mA`) linearly scaled rather than re-ray-traced; `8 HR` jumper (`J3`) also dims stern by `25%`** | `designs/d18650/report/section.md` L87, L93, L135, L137; `board.json` L1978–2005; `netlist.md` (`J3`, `Q10`, `R17`, `U4`). Scaling `1.34x` from `39 mA` ignores minor LED thermal/efficacy droop; `35–40%` holder shadowing estimate is from an earlier current. Also because `U4` shares `FB_GW`, setting `J3` to `8 HR` lowers stern white from `105 mA` to `78.4 mA` (`~10 h`, still `~9.7 cd > 4.3 cd`). | Re-run `sidelight_cylinder_model.py` for the current `4x` `13 mm` `3000 K` layout with realistic droop; note `J3` stern effect clearly on usage instructions. | `known (J3 effect)` + `new` (linear scale vs ray-trace) |
| **AG-12** | Minor | Confirmed | **`R36`, `R39` violate `4 mm` edge keepout (`x_rel = 3.80..5.70`, `50.55..52.45`); `BT1` clearance (`+1.46 mm` cell / `+2.42 mm` chamfer) tight to `55 mm` ID tube** | `audit_pcbs.txt` L319, L326 (`design.json` keepout `4.8..51.8`), `audit_verify_all.txt` (`18650 d=18.6 mm` max `R=26.04 mm` vs `R=27.5 mm`, `+1.46 mm` clear; chamfered `BT1` corner `(49.02, 14.86)` `+2.42 mm` clear, unchamfered nominal box would interfere `-1.38 mm`). | Confirm RowKraft tube ID (`>=55 mm`) with populated board + `18.6 mm` cell; move `R36`/`R39` inside `4.8–51.8 mm` on next board spin if fixtures rub edges. | `known (DL-17)` (`R36`/`R39` accepted exceptions; physical `BT1` fit pending) |
| **AG-13** | Minor | Confirmed | **Editorial/data mismatches in `d18650/report/section.md` (`cost_text_checked: false`, `3.15` vs `3.16 cd`, `508–509 nm` green limit, `fin=40 mm` cutoff prose)** | `designs/d18650/report/section.md` L89, L95, L101, L105, L176 vs `results_range_levels.json` (`3.16 cd`, `6.20 cd`), `chroma.txt` (`508–509 nm`), `results_screens.json` (`-20°: 0.45–1.36 cd`), `cost_model.py` L86–88 (`cost_text_checked: false`). | Sync `section.md` numbers to `results_*.json` and re-enable `cost_text_checked` prose checks. | `new / contradicts section.md` |

---

#### B. `designs/preliminary`

| ID | Sev | Status | Finding | Evidence | Suggested fix | Prior review |
| --- | --- | --- | --- | --- | --- | --- |
| **AG-14** | Critical | Confirmed | **Submitted PCBWay order (`2026-12-08 8:05 am`) is STALE (pre-fix BOM/layout) AND `U5`/`U8` violate PCBWay's `0.22 mm` white solder-mask dam** | `designs/preliminary/combined/fab/pcbway/quote.md` L2999–3001 (`W1279800AS1V1` / `T-1V2W1279800A`, `34` parts / `84 SMD` / `1 TH`), `preliminary/References.md` L49 (`0.22 mm` white mask min), `audit_pcbs.txt` (`U5`, `U8` `VSSOP-8_2.3x2mm_P0.5mm`: `cu_gap=mask_web=0.150 mm`, `smm=0`), `audit_step3_4.txt` (`F_Cu`, `B_Cu`, `SilkS` differ from current PCB). Submitted build lacks `R25` (jump-start), `R26/C23` (soft-start vs `6.4 A` inrush dip), `D32/D33` + `R2/R4=10 Ω` (without which red runs `~53 mA` vs `60 mA` rating), `FID1-6`, `TP1-4`, and moved LEDs/`J1`. *(SH slots in `pcbway/gerbers.zip` `PTH.drl` use 2-line `G00/G01` syntax and match current pad centers.)* | **Contact PCBWay immediately to cancel or hold `W1279800AS1V1` / `T-1V2W1279800A`.** Do not fabricate `preliminary` as submitted; if rebuilding `preliminary`, re-upload current files AND address `0.150 mm` dams (change `U5/U8` package or drop white mask). | `known (PX-13)` + `contradicts PR-F1, mask_color, pcbway_mask_bridge` *(Step 2 check confirms board-wide `pad_to_mask_clearance=0.05` shrinks `U5`/`U8` dams to **`0.050 mm`** in `B_Mask.gbr`, and `14c8fd9` is `07:59 am` pre-fix)* |
| **AG-15** | Critical | Confirmed | **No battery temperature protection (`U1` `TP4056` `TEMP` grounded) on un-rated `YDL 113442` pouch (`46.9 °C` closed tube @ `35 °C`, zero cold-charge cutoff) + tight linear dropout** | `preliminary_netlist.md` L266–268 (`U1.1 TEMP -> GND`, `R15=2 kΩ` -> `580 mA`), `designs/preliminary/design.json` L1757 (`no datasheet / limits`), `preliminary/sim/results_thermal.json` L570, L666 (`charge_low_cell @ 35 °C`: `40.7 °C` open air, `43.1 °C` hot case, `46.9 °C` closed tube `>45 °C`), `TP4056` datasheet (`Rds(on) ~0.6 Ω`). Cold (`<10 °C`) charging risks lithium plating; hot (`>45 °C`) charging risks swelling/rupture with zero vendor thermal guarantees. Also `4.75 V` USB minus `B5819W` (`~0.4 V`) leaves `4.35 V` vs `4.2 V + 0.58 A * 0.6 Ω = 4.55 V` (`~1.1–1.3 W` linear heat). | Add NTC sensing on `U1.1` (`TEMP`) thermally coupled to the pouch and obtain YDL's cell specification (or prefer `d18650`'s `NCR18650GA` + switching charger + `TH1`). | `contradicts PX-15` (`Decided` no thermistor; fixed in `d18650` `DA-19`) |
| **AG-16** | Critical | Confirmed | **Unscreened sidelights fail COLREG horizontal sector cut-offs (`1–3°`), and `2 nm` (`>=4.3 cd`) fails dead ahead at `43 °C` (`4.0 cd`) and on forward-scattering tubes (`3.1 / 4.0 cd` cold)** | `designs/preliminary/design.json` L1734–1750, `preliminary/report/section.md` L281–290, L353. Cylinder model (`65 %` full diffuser): `5.7 cd` cold red drops to `~4.6 cd @ 25 °C` and **`4.0 cd @ 43 °C`** (`<4.3 cd`); `75 %, forward` gives `3.1 cd` red / `4.0 cd` green **even cold** (`~2.2 cd` red warm). Zero sector cut-off baffling/analysis is present (`~all-round` bleed across bow & forward stern white). | Measure enclosure optics, add sector baffling, and increase red LED count/power (e.g. `12` higher-rated LEDs as in `d18650`) before claiming `2 nm` compliance. | `known (PR-M3, CS-1)` (`PR-M3` `Open`) |
| **AG-17** | Major | Confirmed | **`U5`, `U8` (`AiP74LVC1G74YA8`) `~CLR` inputs violate `10 ns/V` max edge rate by `~10^6x` (`10 ms` / `100 ms` RC ramps), and `U5` outputs drive `100 nF` caps (`C12`, `C13`) directly** | `preliminary_netlist.md` L278–289 (`U5.6 -> R9 100k + C17 100nF`; `U8.6 -> R21 1M + C19 100nF + U9`; `U5.3 -> EN_NAV + C12 100nF`; `U5.5 -> EN_STERN + C13 100nF`), `AiP74LVC1G74` datasheet (`dt/dv <= 10 ns/V` @ 3.3 V / `<=20 ns/V` @ <=2.7 V; `Iout_max = ±50 mA`), `preliminary/sim/logic.py` L132–140. `logic.py` uses ideal behavioral `d_dff` (`VCC/2`), missing `~CLR` shoot-through/oscillation/mis-latch at startup and `~150 mA` peak pin current (`>50 mA` abs max) charging `C12/C13` on mode toggle. | Buffer both `~CLR` lines with Schmitt triggers (as in `d18650` `U5`), insert `>=100 Ω` series resistors or shrink `C12/C13`, or drop `SW2` for a jumper. | `contradicts PR-N4, PR-N5` (`N4` misstated `100 ms` as `10 ms` & dismissed; both fixed in `d18650` `DA-17`) |
| **AG-18** | Major | Confirmed | **Misses `6 h` nav runtime (`5.1 h` typ, `4.3–5.7 h` range); `1 nm` resistor option under-drives green LEDs (`13.3 mA < 30 mA` min)** | `designs/preliminary/design.json` L1717–1723 (`333 mA`, `5.1 h`), `sim/results_drivers.json` (`nav_3V7: 330 mA`, `nav_3V0_hiVf: 510 mA`), `report/section.md` L291–295, L311–316 (`R1/R7=15 Ω` -> `13.3 mA` vs `OSLON` `30 mA` datasheet min). Fails `6 h` at `2 nm`; `1 nm` fixed resistor option violates green LED minimum current spec. | Use a larger cell (`~2500–3500 mAh`, e.g. `18650`) for `6 h`, or use PWM dimming (`>=30 mA` pulses) if `1 nm` mode is built. | `known (PR-S2, PR-S8)` (`5.1 h`; `PR-S8` `Open`) |
| **AG-19** | Major | Confirmed | **Boost inductors `L1–L3` (`SWPA4020S220MT`, `Isat 1.05 A, Irms 0.62 A`) & diodes `D15–D17` (`B5819W`, `40 V`) lack margin vs `TPS61165` (`1.2–1.44 A` ILIM / `38 V` OVP) with zero SW snubbers** | `preliminary_netlist.md` L104–112 (`D15–D17`), L171–179 (`L1–L3`), `results_drivers.json` (`IL_peak_startup_A` up to `0.502 A`, steady `18.92 V` hiVf `nav_3V0_hiVf`), `SWPA4020S220MT` (`Isat=1.05 A`), `B5819W` (`40 V` Vrrm, high hot `I_R`), `TPS61165` (`1.2 A typ / 1.44 A max` ILIM, `38 V` OVP). Open-LED fault or startup `ILIM` event saturates `L1–L3` and un-snubbed `SW` inductive ringing easily exceeds `40 V`. | Replace `L1–L3` with `FNR5040S220MT` (or higher `Isat`), `D15–D17` with `60 V` Schottkys (`DSK16`), and add `10 Ω + 220 pF` SW snubbers (already done on `d18650`). | `contradicts PR-N1` (`40 V` `B5819W` called `Acceptable`; fixed in `d18650` `DL-3`, `DL-4`) |
| **AG-20** | Major | Confirmed | **`J2` (`S2B-PH-K-S`) JST-PH polarity risk with stock `YDL 113442` pouches** | `preliminary_netlist.md` L166–168 (`J2.1 -> GND, J2.2 -> BAT_RAW`), `step1_wrap2.txt` L589–611 (`Pin 1 = Left` looking into header mouth with PCB below = Adafruit convention). Many generic/YDL `PHR-2` pouches ship with reversed pin polarity (`Pin 1 = +`). Reversed plug safely trips `Q1/Q2` and lights `D24` (`~168 µA` through `R25` if USB connected), **leaving the unit dead until crimps are manually extracted and swapped**. | Add mandatory pre-plug wire polarity check & PCB `F.SilkS` `+`/`-` labels next to `J2`, or require YDL custom harness polarity verification. | `new` (only generic reverse protection verified in `PR-M2`) |
| **AG-21** | Major | Confirmed | **Unsealed electronics (no conformal coating quoted, open `J2` header, unsealed `0.5 mm` pitch ICs & `~20 V` boost outputs) in unsealed tube** | `preliminary_netlist.md` (`J2`, `U5`, `U8`), `report/section.md` L239, L359. Fresh/salt water splashes enter the unsealed enclosure; un-coated `0.15 mm` pad gaps (`U5`, `U8`) and `16–19 V` LED nodes corrode/short rapidly. | Add selective conformal coating on assembly and inspect/pot exposed solder joints if deployed in marine use. | `known` (`design_review_2026-12-08.md`, unsealed tube) |
| **AG-22** | Minor | Confirmed | **`U9` (`TPV803S-3STR`) has only `~5.9 mV` hysteresis behind fast `1 ms` filter (`R24 1k, C22 1 µF`) & senses post-`Q1` `VBAT`** | `preliminary_netlist.md` L243–248, L290–292 (`U9`, `R24`, `C22`), `TPV803S-3STR` spec (`2.93 V` typ `2.85–3.00 V`, `~5.9 mV` hyst, `t_RP=200 ms`). Latching `U8` (`PWR_CLR -> ~CLR`) avoids rebound oscillation, but `Q1` `Rds(on)` drop + brief `>20 ms` cold/transient voltage dips instantly turn the light dark with zero low-battery warning. | Use slower RC filtering (`~100 ms`), sense `BAT_RAW`, or use a higher-hysteresis supervisor (`SSP61C`). | `known (PR-S5)` (note updated only; `d18650` `DA-20` fixed via `SSP61C` + `20–80 ms` RC) |
| **AG-23** | Minor | Confirmed | **`D13/D14` USB-off state & `TP4056` `CE -> VBUS` (`preliminary` sleep leakage sound)** | `preliminary_netlist.md` (`U1.8 CE -> VBUS`, `R16/R17 -> VBUS -> D13/D14`). Verified sound: when USB is unplugged, `D28/D30` block `VBAT` from `VBUS`, so `D13/D14` do not leak (`~1–2 µA` `TP4056` sleep + `<10 µA` CMOS). *(Soundness item, logged here only to confirm no backfeed defect.)* | Verify `<50 µA` standby current on bench. | `known (PR-S4)` (soundness confirmed) |
| **AG-24** | Minor | Confirmed | **`preliminary/design.json` contains stale `49 °C` thermal data (`58 °C` cell / `72 °C` red) contradicting `results_thermal.json` & `section.md` (`43 °C`)** | `designs/preliminary/design.json` L1697–1714 vs `sim/results_thermal.json` L1479–1490, L503–571, `report/section.md` L342–349 (`52.8 / 53 °C` cell, `66.3 / 66 °C` red @ `43 °C`; `charge @ 35 °C = 38.0 / 40.7 °C` vs `39 °C`). | Sync `preliminary/design.json` `key_figures.thermal` with `results_thermal.json`. | `new` (stale after `3606e73`) |
| **AG-25** | Minor | Confirmed | **`preliminary/report/section.md` mixes `56° / 30%` slab model (`1 nm`, RowKraft) with cylinder ray-trace (`2 nm`); `board.json` `smd_joints_at_quote` excludes TH pins** | `preliminary/report/section.md` L311–316, L334, L360, `board.json` L2037–2039 (`236` SMD at quote + `10` added = `246`, vs `246 Cu SMD + 10 TH = 256` total in `audit_verify_all.txt`). | Re-run `1 nm` and RowKraft baselines through `sidelight_cylinder_model.py` and keep joint totals consistent. | `known (models)` + `new` (`246` vs `256` joints) |

---

#### C. Shared (`common/` and `report/`)

| ID | Sev | Status | Finding | Evidence | Suggested fix | Prior review |
| --- | --- | --- | --- | --- | --- | --- |
| **AG-26** | Critical | Confirmed | **Enclosure optical parameters (`T`, `Rw`, `s`, `sigma`, inner diameter) unmeasured; `sidelight_cylinder_model.py` neglects board thickness & LED package sidewalls** | `common/optics/sidelight_cylinder_model.py` L110–140, `d18650/report/section.md` L91, `preliminary/report/section.md` L289. `75%` full diffuser passes `2 nm`, whereas `75%` forward-scattering (`lobe 30/18`) or `85–90%` clearer walls fail `2 nm` (`0.85–3.11 cd`). Model uses `R=28.5 mm` (`57 mm` ID), `0 mm` sheet thickness (`1.6 mm` FR-4 + LED cups shadow shallow grazing rays), and `RB=0.75` cap reflectance (`caps_opaque=True` shifts `escaped` `-5%`, dead-ahead unchanged). | Measure actual RowKraft tube `T`, angular scattering, and bore ID (`>=55 mm`) with a lux meter before revising LED currents/optics. | `known (CS-1, PR-M3, common/REVIEWS.md)` + `new` (board thickness / LED sidewall omission) |
| **AG-27** | Major | Confirmed | **Simulations omit worst-case IC boundary limits (`TPS61165` `2.5 V` max UVLO, `AiP74LVC1G74` `10 ns/V` slope, switching/AC losses, `U2` pin-diode paths)** | `common/sim/drivers.py`, `d18650/sim/drivers.py`, `preliminary/sim/logic.py` L132–140 (`d_dff`), `d18650/sim/revpol.py` L45 (`Ru2` resistor only, no `R8 -> U2.VDD` diode), `preliminary/report/section.md` L332. Ideal behavioral models mask logic slow-edge failures, underestimate driver/FET switching losses (~few % runtime optimism), and hide `U2` negative `VDD` current under reverse polarity. | Parameterize worst-case `2.5 V` UVLO, switching losses, Schmitt slope bounds, and `U2` substrate clamping in sim scripts; validate on hardware. | `new / contradicts PR-N4, DL-15` |
| **AG-28** | Minor | Confirmed | **Green `33 CFR 84.13` / COLREG boundary is `~508–509 nm` (`FWHM <=30 nm`), tighter than `510 nm` stated in reports** | `common/enclosure/calc/chroma.py` (`chroma.txt` L9–37): `dom=508 nm (y=0.6637) True`, `dom=510 nm (y=0.6849) False` for `FWHM 20/25/30 nm` vs `d18650/report/section.md` L89 and `preliminary/report/section.md` L335 (`~510 nm`). | Tighten green LED target spec to `<=508 nm` and update report prose. | `new / contradicts section.md` (`~510 nm` in both designs) |
| **AG-29** | Minor | Confirmed | **Cost model Option B omits spares/MOQ rounding on split BOMs & omits conformal coating (`$3.81/bd`); `d18650` `section.md` prose cost check disabled (`cost_text_checked: false`)** | `report/cost_model.py`, `d18650/report/section.md` L176, L254, `d18650/combined/fab/jlcpcb/quote.md` L3118, `step1_wrap2.txt` L86–88. Splitting 10-board combined line totals understates small-part MOQ/spares cost on Option B; outdoor use requires adding conformal coating (`$38.07 / 10 boards`); `cost_text_checked: false` leaves `d18650` cost text unvalidated against `cost_model.py`. | Quote dedicated `nav`/`stern` BOMs directly before Option B build; include conformal coating option in cost comparison; restore `cost_text_checked`. | `known (coating)` + `new` (`cost_text_checked: false`, split BOM MOQ) |
| **AG-30** | Minor | Confirmed | **Documentation/fab hygiene: `preliminary` working tree lacks generated `netlist.md`; `preliminary/pcbway` `quote.md` counts (`84 SMD`) lag current files (`89 SMD`)** | `designs/preliminary/combined/kicad/` (no `netlist.md`), `designs/preliminary/combined/fab/pcbway/quote.md` L2999 (`33 unique, 89 SMD, 1 TH` current vs `84 SMD` submitted). | Regenerate/commit `preliminary/combined/kicad/netlist.md` if kept active; update `pcbway/quote.md` upon re-submission. | `new` |

---

### 3. Earlier conclusions disagreed with

#### 3.1 Challenged `Decided`, `Acceptable`, and dismissed conclusions

| Prior item | Earlier conclusion | Reason disagreed with | Linked finding |
| --- | --- | --- | --- |
| **`PR-N4` / `PR-N5`** (`preliminary` `design_review_2026-12-08.md` `N4`/`N5`) | Dismissed `~CLR` RC ramps as `"Harmless here (clear only)"` (`misstated as 10 ms`) and `100 nF` capacitive loads (`C12/C13`) on `U5` outputs as non-blocking `Nice to have` | `R21 = 1 MΩ, C19 = 100 nF` on `U8.~CLR` is **`100 ms`** (`~10^7×` slower than `AiP74LVC1G74`'s `10 ns/V` max rate), risking shoot-through/oscillation/mis-latch (masked by ideal `d_dff` in `logic.py`); `C12/C13` subject `U5` outputs to `~150 mA > ±50 mA` peaks on toggle. `d18650` **`DA-17`** later fixed both and noted *"The preliminary design still has the 1 MΩ and the slow edges"*, yet `preliminary/review/REVIEWS.md` never escalated `PR-N4`/`PR-N5`. | **AG-17**, **AG-27** |
| **`PX-15`** (`preliminary/review/REVIEWS.md`) | `Decided`: omit any `TP4056` battery thermistor | `heat_and_battery_2026-12-10.md` and `preliminary/sim/results_thermal.json` show closed-tube low-cell charging at `35 °C` hits **`46.9 °C`** (`43.1 °C` open-air hot case) on an un-rated `YDL 113442` pouch (`zero spec limits`), with zero `<0–10 °C` cold-charge cutoff. `d18650` rightly reversed this choice (`DA-19` NTC `TH1`). | **AG-15** |
| **`PR-N1`** (`preliminary` `design_review_2026-12-08.md`) | Rated `40 V` `B5819W` boost diodes `Acceptable` (with zero SW snubbers and `1.05 A` `SWPA4020S220MT`) | `TPS61165` OVP reaches `38 V` and switch-node ringing exceeds `40 V` under fast transients / open-LED fault, while `ILIM` (`1.2–1.44 A`) exceeds `SWPA4020S220MT` `Isat = 1.05 A`. `d18650` upgraded to `60 V` `DSK16`, `FNR5040S`, and `10 Ω + 220 pF` snubbers (`DL-3`, `DL-4`). | **AG-19** |
| **`DO-7` / `DO-8`** (`d18650/review/REVIEWS.md`) | `Decided` that `d18650` closed-tube discharge and room-air charging are thermally acceptable | `results_thermal.json` shows `hot case @ 43 °C` reaches **`60.8 °C` cell** (`> 60 °C` `NCR18650GA` limit, crossed at `42.1 °C`), while PCB copper from `U1`/`D28`/`D29` heats `TH1` to **`47.2 °C`** during `35 °C` room-air charging (`cell = 42.7 °C`), throttling to half-rate above `32.7 °C` (`27.7 °C` hot case) and stopping above `42.7 °C`. | **AG-6** |
| **`DO-16` & `d18650/report/section.md` L95** | `Decided` / prose claims `"try tape and a fin"` (`40 mm` fin ends wrong colour at `~20°`), walking back `CS-1` | Directly contradicted by `d18650/sim/results_screens.json`: even with `90°` tape + `40 mm` bow fin, `75 %, forward` leaks **`1.71 cd` red / `2.23 cd` green at `-10°`** and **`0.45 / 0.60 cd` at `-20°`** (`full diffuser`: `4.20 / 5.43 cd` at `-10°`, `1.07 / 1.36 cd` at `-20°`), failing COLREG `1–3°` cut-offs. `CS-1` (`enclosure_optics_2026-12-09.md`) remains correct that a translucent diffusing sleeve cannot achieve a `3°` cut-off. | **AG-2**, **AG-13** |
| **`DA-5`** (`d18650/review/REVIEWS.md`) | `Decided` status line still cites `4.4 cd` dead ahead | Current `results_range_levels.json` gives `T75 l42 = 3.61 cd` (`25 °C`, `79%` pass) / `3.16 cd` (`43 °C`, `49%` pass) and `l18 = 1.85 / 1.61 cd` (`0%` pass) after the matched `111/66 mA` changes. | **AG-4** |
| **`DL-15`** (`d18650/review/REVIEWS.md`) | Claims sidelights `"dim to 78%"` down to `3.0 V` cutoff | `power_paths_2026-12-09.md` L49 explicitly flagged `TPS61165` max `UVLO = 2.5 V`, yet `d18650/sim/drivers.py` kept `2.20/2.27 V`, hiding that `nav_3V0_worst` drops `VIN_driver` to **`2.456 V` (`< 2.5 V`)** — risking premature boost dropout instead of smooth dimming. | **AG-9**, **AG-27** |
| **`PR-F1` / `mask_color_2026-12-09.md` / `pcbway_mask_bridge_2026-12-09.md`** | `mask_color` recommends `"don't change the order"`; `pcbway_mask_bridge` cites `14c8fd9`; `preliminary/REVIEWS.md` lists `14c8fd9` chronologically after `752566b` | `git show` proves `14c8fd9` was committed at **`07:59:18` on `2026-12-08`** (`85` parts, `84 SMD + 1 TH`), matching `pcbway/quote.md` L5 (`8:05 am`), *before* `7f9afa8` (`11:06 am`) and `752566b` (`1:40 pm`) added `R25`, `R26/C23`, `D32/D33`, `R2/R4=10 Ω`, fiducials, test pads, and updated `fab/pcbway/` (`quote.md` L3 banner warns to re-upload). Keeping the `8:05 am` order ships an obsolete pre-fix board; additionally `setup.pad_to_mask_clearance=0.05` leaves `0.050 mm` dams on `U5`/`U8` (`B_Mask.gbr` `ADD23`). | **AG-14** |
| **`prefab_review_2026-12-10.md` `S1` & `U1` pinout review** (`DL-18`) | Treated `U1` (`IP2312U_VSET`) pinout as verified and worried about `C21` trace length (`fixed via 180° rotation in DL-18`) vs `6.5 V` max | Checked IC pin assignments without resolving `D1`/`D2` sink-vs-source polarity or `VSET` startup probe interaction with `R6+D31` (`AG-3`), and flagged `C21` return length (`5.2 mm` now) while still overlooking `D30` (`SMF5.0A`) clamping at **`6.4–9.2 V > 6.5 V`** (`AG-5`). | **AG-3**, **AG-5** |

#### 3.2 Verification of `Fixed` / `Done` claims in current files
- **Verified truly fixed on `d18650` (current KiCad netlist, PCB, and JLCPCB Gerbers):**
  - `DA-17` (`74HC14` buffering ahead of `U6.~CLR`, no capacitive output loads), `DL-3` / `DL-4` (`FNR5040S`, `60 V` `DSK16`, `10 Ω + 220 pF` SW snubbers), `DA-19` (`TH1` NTC), `DA-20` (`SSP61C` + `Q6` soft-start + `D36/R41`; `revpol.py` omits `U2.VDD` pin current via `R8` per `AG-10`), `DL-17` (`R7` moved; `R36/R39` remain documented exceptions), and **`2026-12-10 evening` `DL-18`..`DL-20`** (`C21` rotated `180°` -> `cpl.csv` `270°`, 1 via at `C8` -> `196` vias, larger jumper labels, `F.Paste` on `J1`/`J2` shell slots -> `DF-6` still `Open` for manual shell soldering `~$5 / 10 boards` unquoted).
  - **`DF-4` (`U6` `0.5 mm` pitch mask web):** Verified directly in `d18650/combined/fab/jlcpcb/gerbers.zip` (`boatlight-B_Mask.gbr` `%ADD29`, `0.350 mm` pad height -> **`0.150 mm` web** `> 0.130 mm` JLCPCB white-mask minimum), whereas `d18650` board-wide `pad_to_mask_clearance` remains `0.05` and only per-pad overrides protect `U6`.
  - **`DL-9` (`U4.4`, `R20.1`, `J2.B5`, `R25.1` in-pad vias, fixed `7b8dc2d`):** Verified `0` intersecting vias on all four pads in `d18650` PCB.
  - **Nuance on `DL-8` & `prefab_review` `O6`:** `BT1.1` (`7.77 x 7.35 mm` surface-mount spring pad) still has **`4` via centers strictly inside + `1` overlapping the copper boundary** (`5` intersecting vias total), and `TP2.1` (`1.5 x 1.5 mm`, no solder paste) has **`1` via center inside** (`0.1 mm` offset) + `1` on its copper edge; neither poses a normal SMD paste-wicking hazard, though `BT1.1` still contains vias.
- **Verified in `preliminary` repo/fab files (`7f9afa8` / `752566b`) vs submitted order:**
  - `PR-M2` (`R25`), `PR-S1` (`R21=1 MΩ`), `PR-S2` (`D32/D33`, `R2/R4=10 Ω`), `PR-S3` (`R26/C23`), and `PR-S6` (`J1` moved) are verified present in `preliminary` KiCad files and `2026-12-08T13:35:13` `pcbway/gerbers.zip`, **but `quote.md` indicates the `8:05 am` (`14c8fd9`) PCBWay upload preceded those fixes** (`AG-14`).

#### 3.3 Cross-design gaps (`d18650` fixes still open in `preliminary`, and new `d18650` regressions)
- **`preliminary` still lacks six `d18650` improvements:** (1) `DA-17` Schmitt buffering + removing `100 nF` capacitive loads (`AG-17`), (2) `DA-19` battery thermistor `TH1` (`AG-15`), (3) `DL-3`/`DL-4` `FNR5040S` + `60 V` Schottkys + SW snubbers (`AG-19`), (4) `DF-4` per-pad `0` mask clearance on `0.5 mm`-pitch `VSSOP-8` (`U5`/`U8` still have `0.050 mm` dams, `AG-14`), (5) `DF-1`/`DF-2` CPL rotation audit (`PR-M1` `Open`), and (6) `DA-20` `20–80 ms` brownout ride-through + higher-rated (`150 mA`) red LEDs / `8 h` jumper (`AG-18`, `AG-22`, plus `screens.py` sector-cutoff evaluation).
- **`d18650` introduced three issues absent in `preliminary`:** unverified `IP2312U_VSET` `D1`/`D2`/`VSET` pin behavior (`AG-3`; `TP4056` open-drain `CHRG`/`STDBY` is unambiguous), `D30` `SMF5.0A` clamping above `U1` `6.5 V` max (`AG-5`; `TP4056` `8 V` max behind `B5819W`), and hotter `60.8 °C` discharge / board-heated `TH1` throttling (`AG-6`).

---

### 4. Which design to build first, and why

**Build `designs/d18650` first (prototype batch of 5–10 boards at JLCPCB), AFTER resolving `AG-3` (`IP2312U` `D1`/`D2` datasheet check) — and immediately cancel/hold the `2026-12-08` `preliminary` PCBWay order (`AG-14`).**
- `d18650` already solves six serious engineering risks present in `preliminary`:
  1. `74HC14` Schmitt buffering ahead of `AiP74LVC1G74` `~CLR` (`AG-17` fixed) and eliminates `U5` capacitive surge driving `100 nF` caps (`SW2` replaced by clean `J4` jumper).
  2. Proper NTC temperature-monitored `1.5 A` buck charger (`IP2312U` + `TH1` vs `TP4056` `TEMP=GND` + `0.78–1.28 W` linear dissipation on an un-rated LiPo pouch, `AG-15`).
  3. Proper `TPS61165` boost ratings (`FNR5040S` inductors, `DSK16` `60 V` Schottkys, `10 Ω + 220 pF` SW snubbers vs `SWPA4020S` + `B5819W` `40 V` un-snubbed, `AG-19`).
  4. `3300–3450 mAh` unprotected standardized cell (`NCR18650GA`, US-stocked, full specs/Sandia data, `11.6 Wh`) vs un-spec'd `1800 mAh` pouch with uncertain JST-PH wire polarity (`AG-20`).
  5. Higher-current `150 mA`-rated red LEDs (`12x`) + selectable `8 h` jumper (`J3`), avoiding `preliminary`'s `13.3 mA < 30 mA` green under-drive issue (`AG-18`).
  6. `0.150 mm` solder-mask dams on `U6` (`DF-4`, verified in `B_Mask.gbr` `%ADD29`) pass JLCPCB's `0.13 mm` white-mask rule cleanly, unlike `preliminary`'s `U5`/`U8` (`0.050 mm` dams via `pad_to_mask_clearance = 0.05`, `PX-13`, violating PCBWay's `0.22 mm` limit).
- **Exception before ordering `d18650`:** Confirm `IP2312U_VSET` (`C605432`) `D1`/`D2` polarity (`AG-3`) and measure a RowKraft tube's wall scattering & bore ID (`AG-26`, `AG-12`) first if hardware is already in hand — optics and sector screens (`AG-2`, `AG-4`) are the decisive blockers for final legal compliance, and building one `d18650` prototype validates power, thermal, switching, and enclosure illumination simultaneously.

---

### 5. Measurements for the first boards, in priority order

1. **RowKraft enclosure optical & mechanical baseline (before/on Day 1, `AG-2`, `AG-4`, `AG-26`, `AG-12`):** Measure actual tube inner diameter/wall thickness, forward vs diffuse transmittance (`T`, lobe width at `0–90°`), mechanical fit of populated `d18650` + `18.6 mm` NCR18650GA (`+1.46 mm` nominal gap), and check `BT1` `+`/`-` clarity.
2. **Goniometric light intensity & horizontal/vertical sector cut-off sweep (`AG-2`, `AG-4`, `AG-11`):** Measure with a calibrated lux meter at `1 m` (`1 lux = 1 cd`) on `0°` dead ahead, `-30°..-1°` wrong side, `+22.5..112.5°..140°` aft, `±5°`/`±25°` elevation, and stern `0..180°`, both **cold** and **thermally soaked in the closed tube** (`~30–45 min`, `25 °C` & `~43 °C` box) — with and without internal baffles / external black tape & bow fin — plus spectrometer/colorimeter check of green wavelength (`<=508–509 nm`, `AG-28`).
3. **`U1` (`IP2312U_VSET`) charger & `D1`/`D2`/`VSET` check (`AG-3`, `AG-5`, `AG-6`, `AG-8`):** Power `VBUS` via current-limited `5.0 V` bench supply *before* cell insertion; verify charge termination voltage (`4.20 V`, confirming `D1/VSET` is not accidentally latched to `4.30–4.40 V`), `D31`/`D32` LED indicator operation during precharge/CC/CV/full, input VIN-DPM behavior on `500 mA` / `1 A` / `2 A` USB sources, `U1.VIN` hot-plug overshoot (`D30` `SMF5.0A` clamping), and `TH1` temperature cutoffs (`~11 °C` cold ice bath, `~45 °C` half-rate, `~48 °C` hot cutoff) vs cell skin temperature.
4. **Closed-tube thermal & runtime soak test (`AG-1`, `AG-6`):** Log cell surface (`T_cell`), `TH1`, red/green LED pads, `U3`/`U4`, and `U1`/`D28` temperatures plus exact cell current (`nav`, `nav 8h`, `stern`) to `U9` cutoff (`2.94–3.06 V` @ `BAT_RAW`) at `25 °C` and inside a `43 °C` heated chamber. Verify `NCR18650GA` stays `<= 60 °C` and actual runtime vs `4.7 h` / `8.4 h` / `7.5 h`.
5. **Driver `SW` waveforms, `UVLO` cutoff, and stern-to-nav hot swap (`AG-9`, `AG-11`):** Scope `SW_RED`, `SW_GW`, `VOUT_RED`, `VOUT_GW`, `FB_GW`, and `VIN_driver` down to `U9` `3.0 V` trip (`verify U3 doesn't enter UVLO chatter at ~3.05 V`) and while toggling `J4` stern->nav under load (`check FB_GW < 3.0 V` and LED surge `< 1 A`).
6. **Reverse-cell & fault tests (on 1 sacrificial/test board, `AG-10`):** Test reversed `4.2 V` cell without USB (`D33` ON, `VBAT` & `DW_VCC` negative voltage/current in `R8`/`U2`) and USB connected before reversed `4.2 V` cell (`VM` peak on `U2`), plus tripped `2.3 V` cell recovery.
7. **Moisture / splash test (`AG-7`):** Verify jumper cap retention and test conformal-coated vs uncoated response to condensation / spray across `J3`/`J4` and USB-C receptacles.

---

### 6. What is sound, and what could not be checked

#### What was verified sound
- **KiCad netlist/PCB/fab parity (both boards):** `kicad-cli sch erc --severity-error` = `0` errors; `kicad-cli pcb drc --schematic-parity --severity-all` = `0` unconnected pads, `0` footprint errors (`106` / `80` `lib_footprint_issues` warnings only due to external library table path). `d18650/combined/kicad/netlist.md` matches schematic (`netlist_md.py --check` exit `0`).
- **Component footprints & pad geometries:** Verified `bow_light_fp.pretty` and standard KiCad footprints match `LCSC`/`MPN` pinouts and polarities for `LED_PLCC_2835_REV` (`1=K, 2=A`), `LED_PLCC-2_3528_TOGIALED` (`1=K, 2=A`), `LED_OSRAM_OSLON_Signal_CRBP_3x3mm`, `LED_Samsung_LM301H_3030`, `SN74LVC1G14DBVR`, `74HC14D`, `TPS61165DBVR`, `TP4056`, `IP2312U_VSET`, `XB5352A`, `SSP61CN3002MR`, `TPV803S-3STR`, `AiP74LVC1G74YA8`, `AO3400A/3401A/3422`, `BH-18650-B1BA002`, `TYPE-C 6PFS 4J-H7.5 IPX8`, `S2B-PH-K-S`, and `X4611WRS-03I-C40D28`.
- **`d18650` fab & placement files:** Re-verified against the `2026-12-10 20:40` evening export (`DL-18`..`DL-20`, `DF-6`): ERC `0`, DRC `0` unconnected/`0` footprint errors (`106` local `[lib_footprint_issues]`), and all 12 files in `d18650/combined/fab/jlcpcb/gerbers.zip` match fresh `kicad-cli` output byte-for-byte apart from `CreationDate` lines; `B_Mask.gbr` `%ADD29` confirms `0.150 mm` solder-mask dams on `U6` (`DF-4`), and PCB inspection confirms `DL-9` (`U4.4`, `R20.1`, `J2.B5`, `R25.1`) has `0` intersecting vias (`BT1.1` has `4` inside + `1` edge via, `TP2.1` has `1` inside + `1` edge via with no paste per `DL-8`/`O6`). BOM (`124` parts, `39` LCSC numbers, `318` Cu solder joints excluding the `9` paste-only center pads on `D1–D3`; `DF-6` `J1`/`J2` 8 shell slots need top-side manual fill not yet in `$261.90`) matches `quote_lines.json`, and `cpl.csv` reflects `C21` `270°`. *(Note: after `DL-19` via addition, `results_thermal.json` / `results_range_levels.json` keep `3.16 cd` `@43 °C` while `section.md` / `heat_and_brightness_2026-12-10.md` read `3.15 cd`.)*
- **Step 2 comparison sources:** Checked `REVIEWS.md`, `common/REVIEWS.md`, `designs/d18650/review/REVIEWS.md`, `designs/preliminary/review/REVIEWS.md`, all three summary PDFs (`Shared`, `d18650`, `Preliminary`), all linked `review/*.md` notes, `common/enclosure/` notes, and git commits (`14c8fd9`..`4bc199d`).
- **`d18650` power-path & logic core:** `U5` (`74HC14`) cleanly debounces `SW1` and double-inverts `U9` (`PWR_CLR`) before `U6.~CLR`; `Q6` soft-start (`R25 100k, C15 100nF`) limits inrush; `D34–D36` / `R34–R35+C25–C26` snubbers and `22 µH` `FNR5040S` boost stages regulate cleanly across nominal battery voltages (`4.2–3.1 V`).
- **Cost & chromaticity engines:** `report/cost_model.py` (`--design d18650`, `--design preliminary`) exits `0` with consistent arithmetic against `quote.md` and `quote_lines.json`; `common/enclosure/calc/chroma.py` accurately implements CIE 1931 color boundaries for `33 CFR 84.13`.

#### What could not be checked
- **Full `C605432` (`IP2312U_VSET`) PDF datasheet schematic/electrical table:** LCSC PDF was not downloaded (`no download without user approval`); local `%APPDATA%/konnect/jlcpcb.db` was absent (`jlcpcb.db exists: False`), leaving `D1`/`D2` sink-vs-source polarity and `VSET` resistor threshold behavior `Suspected` (`AG-3`).
- **Unverified third-party cell datasheet (`YDL 113442`):** Manufacturer product link has no downloadable cell spec (`no temp/internal-R spec`).
- **Actual RowKraft enclosure optical & mechanical sample:** Neither the plastic wall's true transmittance/lobe width nor the exact internal diameter (`~55–57 mm`) and RowKraft LED spectra/currents (`estimated` in `common/enclosure/`) have been measured physically.
- **Re-running heavy Monte Carlo / SPICE transient suites locally (`drivers.py` ~10 min, `thermal.py`/`brightness.py` ~40 min, `screens.py` ~3 min):** Only `revpol.py` (`d18650` and `preliminary`), `chroma.py`, `cost_model.py`, `netlist_md.py`, `kicad-cli` exports/ERC/DRC, and custom geometry/Gerber/BOM/CPL audit scripts were executed directly; `results_thermal.json`, `results_brightness.json`, `results_range_levels.json`, `results_drivers.json`, and `results_screens.json` were verified by inspecting their simulation scripts and JSON outputs.
- **`Boat Light Design Report.pdf` binary layout & `3D` STEP clearances:** Reviewed all Markdown/Python report sources (`front.md`, `section.md`, `build.py`, `cost_model.py`) and geometric board/cylinder dimensions mathematically rather than inspecting every page raster of the compiled PDF or interactive 3D CAD viewer.
- **Full text of `ABYC C-5` & `ISO 19009`:** Checked `33 CFR 84.13–84.16`, `COLREG Rule 25(d)(ii)`, and `ISO 19009` primary specs (`5.4 cd` `2 nm`, `12.5%` cutoff, `-25..+55 °C`, `IP66`) from references/search rather than the licensed full standards text.

### Prompt for this review

````markdown
Do an independent engineering review of this repository (C:\Users\Jim\repos\rowing_lights): two alternative designs for rowing-shell navigation lights. Find real mistakes before boards are built or ordered. No board has been built or tested.

## Designs

- designs/d18650: one 18650 cell, IP2312U charger, two TPS61165 LED drivers, jumpers for nav/stern and 8-hour mode. Quoted at JLCPCB, not ordered.
- designs/preliminary: 1800 mAh LiPo pouch, TP4056 charger, three TPS61165 drivers, power and mode buttons. PCBWay order submitted 2026-12-08: flag anything that justifies contacting them.

Only combined/ has a schematic and layout; nav/ and stern/ are cost estimates. Review both designs in equal depth, plus common/ (optics, simulation, enclosure, fab) and report/ (cost model, report text).

Requirements:
- Drop-in replacement for the RowKraft Beacon board (55 x 109 mm) in its enclosure, an unsealed white translucent tube
- Red and green sidelights at the bow, white light at the stern
- Sidelight range 2 nm for boats of 12 m and over, 1 nm below 12 m
- Nav runtime 6 h
- Works on a 43 °C (110 °F) night
- Cost target $35, board alone (RowKraft's price)

## Rules

- Follow the "Ground rules" in AGENTS.md. Never edit KiCad files.
- Review only: don't change, commit or push anything. The only file you may create in the repository is common/antigravity_review.md.
- Review the working tree, including uncommitted changes. Record the commit hash and `git status`.
- The board may be open in KiCad, and many scripts overwrite their results, so run kicad-cli, simulations and other scripts only on a copy in a temp folder. Leave out .venv and .venv-cad; call the original .venv Python by full path.
- No orders, uploads or quote requests. Ask before downloading a file; reading datasheets online is fine.

## Step 1: independent review

Don't open any REVIEWS.md, review/ folder or review summary PDF yet. Work from the schematics, boards, fab files, code and manufacturers' datasheets. Treat design.json, the report and READMEs as claims to check.

For the circuits, read d18650's combined/kicad/netlist.md; for preliminary, export a netlist from the copy with `kicad-cli sch export netlist` (C:/Program Files/KiCad/10.0/bin/kicad-cli.exe).

1. Circuit: each IC's pinout, ratings, operating range and external parts against its datasheet; charging, cell protection, reverse polarity, USB-C inputs, power on/off, low-battery cutoff, mode selection, LED drive. Cover every state: dead, tripped or reversed cell, with and without USB, mode change while lit.
2. Safety: short circuits, single-part failures, charging temperature, heat in the closed tube, water on the board.
3. Layout: ERC, DRC with schematic parity, footprints and pin numbers against datasheets, LED and diode polarity, current paths, switching loops, thermal copper, clearances, mechanical fit.
4. Fab files: gerbers, drills, BOM and placement against the current schematic and board. The d18650 cpl.csv rotations are hand-corrected, so differing from a KiCad export is not in itself an error.
5. Optics and rules: light model and assumptions, sector cut-offs, colour and claimed ranges, against the actual text of the COLREGs and US Inland Rules.
6. Simulations, thermal model, runtime: do they match the current circuit, are the assumptions sound, do the conclusions follow? Recalculate the key figures yourself.
7. Cost and report: arithmetic, like-for-like comparison with RowKraft, figures that disagree between the report, design.json, quotes and READMEs.

Save these findings to common/antigravity_review.md before step 2.

## Step 2: compare with earlier reviews

Read REVIEWS.md, the three summaries it links to and their source documents. Then:
- Mark each finding as new, known (give the ID) or contradicting an earlier conclusion.
- Check that items marked Fixed or Done really are in the current files.
- Challenge decisions you think are wrong, with reasons. "Decided" means I chose it, not that it is correct.
- Check whether a problem fixed in one design remains in the other.
- Don't delete step 1 findings; if you change your mind, mark them withdrawn and say why.

## Evidence

- Each finding needs the file, the part, net or line, the calculation or datasheet section, and the conditions under which it fails.
- Label it Confirmed (you verified it) or Suspected (say what would settle it). Try to disprove serious findings first.
- If you can't find a datasheet or run a check, say so; never guess.
- Don't pad. If an area is sound, say what you checked and move on.

## Report (common/antigravity_review.md)

1. Verdict per design, with main reasons: ready to build, ready after listed fixes, or not ready.
2. Findings tables for each design and for shared items, most serious first: ID (AG-1, ...), severity, Confirmed/Suspected, finding, evidence, suggested fix, new/known. Severity: Critical = safety hazard or board won't work; Major = misses a requirement or likely to fail in use; Minor = worth fixing, doesn't block a build.
3. Earlier conclusions you disagree with.
4. Which design to build first, and why.
5. Measurements for the first boards, in priority order.
6. What you found sound, and what you could not check.

Finish by replying with both verdicts and the five most important findings.
````

The review stopped partway at a usage limit and was resumed in the same conversation with this message:

````text
You were stopped by a usage limit; the plan has been raised. Continue the review in C:\Users\Jim\AppData\Local\Temp\claude\s\816277587192\scratchpad\antigravity_prompt.md from where you stopped. Re-read that file first; all of its rules still apply. The working tree has changed since you stopped at 16:06, through other work that is not yours: run git status, refresh your temp copy, and recheck anything that relied on design.json, common/optics, the d18650 simulation results or the report text. The KiCad schematics, boards and fab files have not changed. There are also new documents in designs/d18650/review: do not open them until step 2. Save your step 1 findings to common/antigravity_review.md as you go, so that another stop loses nothing.
````
