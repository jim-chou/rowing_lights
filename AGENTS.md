# Notes for agents

How to do the recurring jobs in this repository, and the things that went wrong before. Read this before you touch a KiCad file, a fab file or a vendor quote. `REVIEWS.md` has the rules for the review summaries; `README.md` has the layout and the report build.

## Ground rules

- **Never text-edit KiCad files** (`.kicad_sch`, `.kicad_pcb`, `.kicad_pro`, `.kicad_sym`, `.kicad_mod`, `fp-lib-table`, `sym-lib-table`). Change them through the Konnect MCP tools, or the KiCad GUI where Konnect cannot. Reading them, `kicad-cli`, and `pcbnew.LoadBoard` on a **copy** outside the repository are fine. If Konnect or KiCad's IPC is unavailable, stop and tell the user.
- **Exception for board changes (user, 2026-12-11):** a `.kicad_pcb` may be changed with KiCad's own Python library, `pcbnew`, through `common/fab/board_apply.py`. Make this the normal route for any board change of more than a few items, and for board jobs that would otherwise need control of the screen; use Konnect for one or two items. It covers the board file only, not schematics (see the next exception), project files or libraries, and never raw text edits. It takes precedence over the Konnect and `kicad-pcb` skills' rules against it. Read the script's `--help` first. Save the board and close the PCB Editor (if it has unsaved work that is not yours, ask the user first), write the change as `change(board)` in a Python file outside the repository, then:

      .venv/Scripts/python.exe common/fab/board_apply.py <board>.kicad_pcb <change>.py     (changes and checks a copy, about 10 s)
      .venv/Scripts/python.exe common/fab/board_apply.py --apply <work folder>             (installs the checked copy)

  Read the list of changes between the two: the script cannot know which ones you meant. Don't work round a refusal or a failed check, and don't replace the board by hand: change the script file and run step 1 again, or ask the user. Afterwards reopen the PCB Editor and go on with the usual steps after a board change (edge zone, cpl.csv rows, gerbers, pictures, notes).
- **Exception for schematic changes (user, 2026-12-15):** a `.kicad_sch` may be changed by text edit, but only through the user's script `~/.claude/scripts/sch_apply.py`, never directly. Use it for what Konnect cannot do ("not fitted" flags, title block, deleting fields), for changes to more than a few items, and instead of taking over the screen for the Schematic Editor. It takes precedence over the Konnect and `kicad-schematic` skills' rules against it. Read its `--help` first. Save and close the Schematic Editor (if it has unsaved work that is not yours, ask the user first), write the change as `change(text, h)` in a Python file outside the repository, then:

      python ~/.claude/scripts/sch_apply.py <schematic>.kicad_sch <change>.py     (changes and checks a copy, about 10 s)
      python ~/.claude/scripts/sch_apply.py --apply <work folder>                  (installs the checked copy)

  Read the lists of changed items, parts and nets between the two, and look at `after.pdf`. Give `--expect-nets` only when the change is meant to alter connections. Don't work round a refusal or a failed check. Afterwards go on with the usual steps after a schematic change (`netlist.md`, the generated picture, the board, the report). It covers schematics only: project files and libraries are still never edited as text. If the script is missing on this machine, use Konnect, or ask the user. The tests behind this: 7 past schematic changes replayed as text edits gave the same netlist and ERC findings as the commits.
- **Never pay, check out or order** at JLCPCB or PCBWay. Quotes only. Save to the cart only when the user asks for it that time (see "Cart" below), and stop there.
- **The preliminary design is archived (user, 2026-12-14).** `designs/preliminary/` was made only to test AI tools. Never work on it again: no fixes, reviews, checks of review findings, re-quotes, simulations or carried-over changes from other designs, and don't propose any. The one exception is removing copyrighted material from it. Its section is an archival appendix at the end of the report (`"archived"` in `report/report.json`); leave its open findings open.
- **Every design change updates the design report (user, 2026-12-14).** When a design change is checked in (schematic, board, parts, simulation results, quote, or a design decision recorded in the notes), the same pull request updates `Boat Light Design Report.pdf`: correct the text of `designs/<design>/report/section.md` wherever the change makes it wrong or incomplete, run `python report/build.py --design <design>`, look at the changed pages, and commit the PDF and `report/built_from.json` with the change. The pre-commit hook refuses a commit whose design files are not the ones the report was built from; for an intermediate commit, set `REPORT_LATER=1`, and run `python report/report_check.py` before opening the pull request. It checks files, not whether the text is still right. Do this last, after the pictures, quotes and review summaries it draws on. The archived preliminary design is the exception. In a new worktree, first copy each `designs/*/report/build/` folder from the main checkout: they are not in git, and without them the build makes every section and its renders again (about 5 minutes per design).
- **Ask before any download.**
- **Every script takes `--help` and `--version`** (and `-h`): `--help` prints the usage, arguments with defaults, examples and version without running anything, and `--version` prints `<script> <VERSION>`. Use `argparse` (`RawDescriptionHelpFormatter` + `ArgumentDefaultsHelpFormatter`) right after the module docstring and before heavy imports, with `VERSION = "0.1.0"` near the top, and wrap `__main__` work in `common/perflog.py`'s `run(__file__, VERSION)` (imported after parsing args and before heavy imports; copy the pattern from `report/review_summary.py`).
- **Branch, worktree, pull request (user, 2026-12-14).** Never commit or push to `main` directly. Make every change in a git worktree on its own branch from an up-to-date `origin/main` (`git fetch origin`, then `git worktree add .claude/worktrees/<name> -b <branch> origin/main`), and leave the main checkout alone. Stage files by name, merge `origin/main` into the branch before each commit, write the message to a file outside the repository and `git commit -q -F <file>`. Push with `git push -u origin <branch>` and open a pull request against `main`. Review its full diff, fix what you find, and merge it when the review is clean and any checks pass; no need to ask first. Then copy ignored files worth keeping (`.perf/runs.jsonl`, `models/vendor/`) to the main checkout, remove the worktree, delete the branch and fast-forward the local `main`.
- Stop only processes you started, by their PID. Never kill every python or java process.

## Words the user uses

- Board edges (d18650 and preliminary): **top** y = 0 (USB-C and SW1 end, up in the tube), **bottom** y = 109, and two long edges, x = 0.8 and x = 55.8. On d18650 the LEDs are at x = 55.8, which faces the bow, and the cell is at x = 0.8 (since 2026-12-11, DA-27). On the preliminary board the LEDs are still at x = 0.8, which puts red and green on the wrong sides (PX-20). Records from before that date call x = 0.8 "front" and x = 55.8 "rear". These are measured from the drill/place origin. On the d18650 board that origin is at (40, 15), because the board sits inside the frame of a 140 x 172 mm sheet: add 40 and 15 to get KiCad's absolute coordinates, which are what Konnect's move and route tools take. cpl.csv, the gerbers and common/render all use the origin frame.
- "visa" in a PCB request means **vias** (autocorrect).
- The boards are drop-in replacements for the RowKraft light's board, in RowKraft's enclosure. The $35 target is for the board alone.

- **Edge zone (d18650):** every part's courtyard stays at least 4 mm from the two long edges, x 4.8–51.8 (`design.json`, `edge_keepout`). DRC does not check it: check the courtyards after placing or moving a part. The cell holder BT1 (x 4.76) is the only one past it, on purpose (FID2 moved inside on 2026-12-12, DL-27). The top and bottom edges have no such zone: the USB-C mouths sit flush with the top edge.

## Variants

A minor variation (other parts on the same board, or a changed layout such as USB-C in place of USB-B) is a build or a board variant inside the same design, not a new design folder or a git branch: `designs/README.md`, "Variants", has the layout. After changing a board that has a variant, or a variant itself, run `.venv/Scripts/python.exe common/fab/variant_check.py`; the pre-commit hook runs it too. A real difference goes in the variant's `differs` list in the same commit; a fix made to the base is ported to the variant (then update `base_commit`), not left behind. Example: RowKraft's `combined/fab/stern/` (build) and `combined_usbc/` (board variant).

## JLCPCB quotes

The steps are in `common/fab/JLCPCB_QUOTES.md`: the fab files and how each is made, uploading through the website, the options, the BOM and placement checks, conformal coating, the cart, and what to update after a quote (`quote.md`, `quote_lines.json`, `design.json`, `board.json`, the cost model, the report). **Read it before a quote, a cart request, or any change to a fab file.** The rules that hold everywhere:

- Quotes only: never pay, check out or order. Don't press SAVE TO CART unless the user asked for it that time.
- `cpl.csv` is hand-corrected: **never re-export it from KiCad.** If a part moves, edit only that row. A bottom-side part turned by +d in KiCad needs −d there; a top-side part turns the same way in both.
- `bom.csv`'s part numbers and MPNs must match the schematic's `LCSC` and `MPN` fields; keep its Comment column.
- Make gerbers, drill files and the two renders with `common/fab/fab_outputs.py <board folder>`, from committed design files. It is the only right way for a board that prints `${BOARD_COMMIT}`: commit the change, run the script, commit its outputs.
- Record every quote in the board's `fab/jlcpcb/quote.md`, the new one first, then update the costs and the report.

## Outside reviews

When another AI model has reviewed the repository:

1. Review one design at a time (user, 2026-12-14). The review goes in that design's folder, `designs/<design>/review/<reviewer>_review.md`, never in `common/` or at the top level, with finding numbers that carry on across all designs (AG for Antigravity, FR for Fable; the next free number is in `common/<reviewer>_review.md`). A review of a variant (a build or a board variant) goes in its main design's file. `README.md`, "Outside reviews", has the format. Ask for the model and effort level to be written in it.
2. Check every finding and write the verdicts in `designs/<design>/review/<reviewer>_review_response.md`. Add a row for the review to both indexes, `common/<reviewer>_review.md` and `common/<reviewer>_review_response.md`, and raise the next free number there. The indexes hold links only.
3. Update the rows in the review summaries.
4. Update **"How each AI model did on reviews"** in `common/SharedReviewSummary.md`: a row of counts and a note on the model. The counting rules are there. The user wants this kept up to date after every review.
5. Run `python report/review_summary.py` and commit the PDFs with the Markdown. It rebuilds `common/Shared Review Summary.pdf`, which the main report links to above its contents (`report/front.md`): keep that file name and the heading "How each AI model did on reviews", or fix the links.

## KiCad

**Reading a schematic.** Read `netlist.md` next to the schematic (for d18650, `designs/d18650/combined/kicad/netlist.md`), not the `.kicad_sch`: it lists every part (value, LCSC, MPN, footprint, each pin and its net) and every net with its pins. It is generated, so never edit it. After any schematic change, run `python common/fab/netlist_md.py <path to .kicad_sch>` and commit `netlist.md` with the schematic. The pre-commit hook in `.githooks/` refuses a commit where they disagree (enable it once per clone with `git config core.hooksPath .githooks`). The schematic is wired within each block, with one net label per wired group; keep it that way when adding parts.

**Schematic pictures.** Next to the d18650 schematic, `schematic.png` shows it as drawn and `netlabels.png` shows the same circuit with a net name on every pin and almost no wires. Both are generated, so never edit them: after a schematic change run `.venv/Scripts/python.exe common/fab/netlabels.py <path to .kicad_sch>` (about 45 s; 3840 x 2160 unless `--size` says otherwise; `--check` only says whether they are out of date) and commit them with the schematic; the pre-commit hook refuses a commit where they disagree. For `netlabels.png` the script works on a temporary copy through Konnect, compares the result with the source (parts, settings, nets, ERC, notes, overlapping text) and replaces the picture only if everything passes. `netlabels.json` holds each part's place and the notes' text; a part missing from it goes in the spare area.

**Wired and net-label versions; source of truth.** Every schematic here exists in both forms. One is the `.kicad_sch`, the only file to edit; the other is a generated picture next to it, never edited, checked by the pre-commit hook. To read a circuit, `netlist.md` is still the cheapest.

| Board | Source of truth (edit this) | Generated version | Regenerate |
|---|---|---|---|
| `d18650/combined` | `boatlight.kicad_sch`, wired | `netlabels.png`, net labels | `common/fab/netlabels.py <sch>` |
| `RowKraft/combined`, `RowKraft/combined_usbc` | `RowKraft.kicad_sch`, net labels | `wired.png`, wired | `common/fab/wired.py <sch>` |
| `updatedSimple/bow`, `bow_smt`, `bowstern_smt` | `updatedSimple.kicad_sch`, net labels | `wired.png`, wired | `common/fab/wired.py <sch>` |
| `powerOnly/board` | `powerOnly.kicad_sch`, net labels | `wired.png`, wired | `common/fab/wired.py <sch>` |
| `preliminary/combined` | archived: neither is kept up | | |

`wired.py` (about 15 s) works on a temporary copy through Konnect: it removes the labels, routes every net as wires with a maze router, leaves one label per named net so the net keeps its name, and replaces `wired.png` only if parts, nets, unconnected pins and ERC match the source and the drawing adds no overlapping text. The routing is automatic and not always tidy; an optional `wired.json` beside the schematic moves a part, sets the routing order or places a label (see `--help`). `--keep` leaves the wired `.kicad_sch` copy in the temporary folder for opening in KiCad; it is not kept in the repository, so that there is one editable schematic per board. After a schematic change, run it and commit `wired.png` with the schematic.

**Board pictures.** `boatlight_starboard.png` (front, F.Cu) and `boatlight_port.png` (back, B.Cu) next to the board file open each design's section of the report. Nothing checks them, so after a board change render them again from a copy of the KiCad folder that includes `3dmodels` and the `.pretty` folders:

    kicad-cli pcb render --side top --quality high --floor --use-board-stackup-colors --background opaque -w 1176 -h 2184 -o boatlight_starboard.png boatlight.kicad_pcb
    (the same with --side bottom -o boatlight_port.png)

**Konnect.** Call `load_toolset` for what you need. Useful facts:

- `batch_edit_schematic_components` sets values and fields in the schematic. With `create_missing` it adds fields (hidden), but **Konnect cannot delete a field**, and setting one to "" leaves it (`sch_apply.py` can, see "Ground rules"). Don't add a schematic field the board does not have: DRC then reports `footprint_symbol_field_mismatch` for every footprint, and Konnect cannot add fields to footprints.
- `update_pcb_from_schematic` (dry run, then apply with the plan revision) syncs values and nets but **not** custom fields such as LCSC or MPN. It skips U5 (the 74HC14, a multi-unit part): set its value with `edit_component`. It also regenerates the teardrops, which changes the copper slightly: refill the zones and regenerate the gerbers afterwards.
- `refill_zones`, then `save_project`. Both can fail with `AS_BUSY`; try again, or press B and Ctrl+S in the PCB Editor.
- `update_pcb_from_schematic` will not move a routed pad to a renamed net (`routed_pad_net_change`), and on 2026-12-09 it kept refusing after the copper was deleted. To add parts to an existing auto-named net (such as `Net-(D32-A)`), join them in the schematic with wires, not a net label, so the net keeps its name. Footprints it adds land on F.Cu beside the board: `flip_component`, then `set_component_placements`.
- When `update_pcb_from_schematic` refuses (`routed_pad_net_change`), import a netlist in the PCB Editor instead: `kicad-cli sch export netlist --format kicadsexpr`, then File > Import > Netlist with "Replace footprints" and "Group footprints" off. It works standalone, moves routed pads to their new nets, and syncs U5 and the LCSC/MPN fields. With "Replace footprints" ticked it swaps a part's footprint in place, fields included, and nothing hangs on the cursor. New footprints hang on the cursor until a click in the editor drops them; until then Konnect returns `AS_BUSY`. Delete the old copper on the changed nets first.
- It can also refuse for a pad with no copper of its own (J3 and J4 pin 1, 2026-12-10). Go straight to the netlist import; don't delete and re-add the footprint, which loses its fields and text positions. Check planned vias against the tracks planned with them before drawing.
- If a symbol was deleted and drawn again, link the netlist import by reference designator, not by UUID; otherwise it adds a second footprint instead of replacing the old one.
- `delete_trace` deletes tracks only, not vias or track arcs. Edit > Undo takes back API changes one by one, in the background too, also after a save. Select vias with `mutate_editor_selection` and press Delete in the editor. `mutate_editor_selection` needs backslashes in `project_path` (the project's folder, not its `.kicad_pro`) and `document_path`, and adds to what is already selected: clear first.
- `add_board_text` cannot mirror text: for the back side, select it and tick Mirrored in the Properties panel. `save_project` straight after `refill_zones` can save the old fill: wait about 5 s, and check with DRC.
- Ground is the net `/GND`, with the slash, like every labelled net.
- In `pcbnew` scripts, keep a Python reference to every item you take off the board with `board.Remove()` (append it to a module-level list). When Python frees one, later calls return bare `SwigPyObject`s with no methods (2026-12-12). Collect the footprints, zones and texts you need into lists at the top of `change()`, and read fields by looping over `fp.GetFields()`.
- In `pcbnew` scripts, `GetWidth()` on a via needs a layer (`t.GetWidth(pcbnew.F_Cu)`): without one KiCad 10 asserts in `pcb_track.cpp` and KiCad's Python exits with code 3. Check `t.GetClass() == "PCB_VIA"` (or `isinstance(t, pcbnew.PCB_VIA)`) when looping over `GetTracks()`.
- Turning a footprint turns its reference text with it, and Konnect cannot move text: select the text with `mutate_editor_selection`, then type the position in the editor's Properties panel (needs full control of the screen). For many labels, one selection call and one batch of clicks per label works well; clear the selection by clicking empty canvas in between (40 labels, 2026-12-11).
- Importing a Specctra session (File > Import) replaces every track and via on the board, and turns arcs into short straight segments. Refill the zones afterwards. The import also works in the background: File > Import, type the path in the dialog, then press Enter (its Open button cannot be clicked in the background).
- Rounding track corners: select the tracks with `mutate_editor_selection`, then right-click > Fillet Tracks (not in the menu bar, so it needs full control of the screen), or, for more than a few corners, draw the arcs with `pcbnew` through `common/fab/board_apply.py` (see "Ground rules"). Largest radius first. Where the two tracks differ in width, the arc can take the wider one: on 2026-12-11 that broke clearance at two corners, fixed by typing the narrower width in the Properties panel.
- If the footprint editor's library list is out of date, select the part on the board and press Ctrl+Shift+E with the mouse over the canvas: that opens its library footprint.
- `edit_footprint_pad` cannot change a pad's layers. To add paste to a through-hole pad, draw the shape on `F.Paste` with `set_footprint_graphics`, then `update_footprints_from_library`. The update drops teardrops on that part's pads.
- `run_drc` with the live board often returns `AS_BUSY`. Instead save, copy the board, schematic and project to a scratch folder and run `kicad-cli pcb drc --schematic-parity --severity-all` there.

**Checks to run after any design change** (on copies outside the repository):

    kicad-cli sch erc --severity-error -o erc.rpt boatlight.kicad_sch
    kicad-cli pcb drc --schematic-parity --severity-all -o drc.rpt boatlight.kicad_pcb

The d18650 board's baseline: ERC 0; DRC 0 errors, 0 warnings, 0 unconnected, 0 parity. FID1–FID6 are KiCad's standard Fiducial_1mm_Mask2mm (2 mm mask opening, 0.6 mm keep-out, which matters on the white mask); TP1–TP4 use a bow_light_fp copy of TestPoint_Pad_D1.5mm that keeps their teardrop settings. Run DRC on a copy that includes fp-lib-table and the .pretty folders, or kicad-cli adds lib_footprint_issues. Anything else is new.

**Render and look, every design change (user, 2026-12-12).** After any change to a board, and after a schematic change that reaches the board, render both sides with `kicad-cli pcb render --use-board-stackup-colors` (as under "Board pictures") from a copy, then open the pictures and look at them before saying the change is done: parts where they should be, turned the right way, nothing on the edges, silkscreen readable and off the pads, copper and colours as expected. Do this even when DRC passes, and for a subagent's change too. Then regenerate the design's committed pictures (d18650: `boatlight_starboard.png`, `boatlight_port.png`; RowKraft: `board_top.svg`, `board_bottom.svg`), and show the user the render when they asked for the change.

**The GUI.** The PCB Editor runs standalone (`pcbnew.exe`), so F8 (Update PCB from Schematic) refuses to run.

- Keep one PCB Editor. Never call `open_application` for KiCad: it opens a second, empty editor. Bring the existing window forward with PowerShell user32 `SetForegroundWindow`.
- For what Konnect cannot do in the schematic (title block, deleting fields, "not fitted" flags), use `sch_apply.py` (see "Ground rules"). Only if that cannot do it either, start the standalone Schematic Editor: `Start-Process "C:\Program Files\KiCad\10.0\bin\eeschema.exe" '"<path>\boatlight.kicad_sch"'`. The title block is File > Page Settings. Save, check `git diff` shows only what you meant, compare the netlist (`kicad-cli sch export netlist`) and run ERC, then close the editor with File > Quit. Saving from the editor merges wires and drops junction dots, which broke 35 connections on 2026-12-10: close the editor, then put the junctions back with Konnect `batch_add_junction` until the netlist matches the one from before.
- To set LCSC or MPN fields on the board: select the footprints, then edit the field in the Properties panel.
- Dialogs can open behind other windows: Alt+Space, M, then the arrow keys moves them. Click to Do and 1Password take focus; never interact with 1Password. The E key needs the canvas focused.

**Schematic values.** Values are short so they fit beside the symbols: resistors as `10R`, `2R2`, `0R5`, `5.1k`; capacitors as `100nF`, with the voltage only where it is the point (`2.2uF 50V`); transistors by part number; LEDs and ICs by what they do ("Red LED, port", "TPS61165 LED driver"). Render the sheet (`render_schematic_png`, width 4096) and look for overlapping text after changing values. The longer descriptions are in `bom.csv`'s Comment column.

## Simulations

d18650: `designs/d18650/sim/RUNNING.md` has the commands, their order and what to check afterwards; `designs/d18650/sim/README.md` describes each script and its results. **Read `RUNNING.md` before running or changing a simulation.** In short: a routing change moves `paths`; the heat and brightness set depends on the LEDs, currents and copper; the rest depends on the circuit only. Run the set in the background, then check `git diff --stat sim/results_*.json`.

## Looking things up

- **JLCPCB parts:** Konnect `get_jlcpcb_part` (by LCSC number) and `search_jlcpcb_parts` use a local copy of JLCPCB's database (`%APPDATA%/konnect/jlcpcb.db`, also read by `common/fab/make_parts.py`). The description line gives ratings, such as the DSK16's "1A 60V". If the tools are missing, read the database directly (SQLite, read only: table `components`, key `LCSC`).
- **Datasheets:** the LCSC product page `https://www.lcsc.com/product-detail/<LCSC>.html` links the PDF. Direct PDF fetches often fail; LCSC's own viewer (`static.lcsc.com/.../pdfjs/web/viewer.html?file=...`) lets the JavaScript tool read the text with `PDFViewerApplication`. If a datasheet won't load, a web search for the part number and the rating usually finds a distributor listing (Mouser listed the 60 mA rating that ruled out C5210949).
- **Samsung capacitor codes** (CL21A106KAYNNNE): 21 = 0805, A = X5R / B = X7R, 106 = 10 uF, K/M tolerance, then voltage: A = 25 V, B = 50 V, O = 16 V, P = 10 V, Q = 6.3 V.
- **18650 cell prices:** 18650batterystore.com and liionwholesale.com, in the browser pane.
- **JLCPCB's white solder mask:** minimum mask dam 0.13 mm. The 0.5 mm pitch VSSOP pads (U6) need mask expansion 0 to keep a 0.15 mm dam.
