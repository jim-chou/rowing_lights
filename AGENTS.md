# Notes for agents

How to do the recurring jobs in this repository, and the things that went wrong before. Read this before you touch a KiCad file, a fab file or a vendor quote. `REVIEWS.md` has the rules for the review summaries; `README.md` has the layout and the report build.

## Ground rules

- **Never text-edit KiCad files** (`.kicad_sch`, `.kicad_pcb`, `.kicad_pro`, `.kicad_sym`, `.kicad_mod`, `fp-lib-table`, `sym-lib-table`). Change them through the Konnect MCP tools, or the KiCad GUI where Konnect cannot. Reading them, `kicad-cli`, and `pcbnew.LoadBoard` on a **copy** outside the repository are fine. If Konnect or KiCad's IPC is unavailable, stop and tell the user.
- **Exception for board changes (user, 2026-12-11):** a `.kicad_pcb` may be changed with KiCad's own Python library, `pcbnew`, through `common/fab/board_apply.py`. Make this the normal route for any board change of more than a few items, and for board jobs that would otherwise need control of the screen; use Konnect for one or two items. It covers the board file only, not schematics, project files or libraries, and never raw text edits. It takes precedence over the Konnect and `kicad-pcb` skills' rules against it. Read the script's `--help` first. Save the board and close the PCB Editor (if it has unsaved work that is not yours, ask the user first), write the change as `change(board)` in a Python file outside the repository, then:

      .venv/Scripts/python.exe common/fab/board_apply.py <board>.kicad_pcb <change>.py     (changes and checks a copy, about 10 s)
      .venv/Scripts/python.exe common/fab/board_apply.py --apply <work folder>             (installs the checked copy)

  Read the list of changes between the two: the script cannot know which ones you meant. Don't work round a refusal or a failed check, and don't replace the board by hand: change the script file and run step 1 again, or ask the user. Afterwards reopen the PCB Editor and go on with the usual steps after a board change (edge zone, cpl.csv rows, gerbers, pictures, notes).
- **Never pay, check out or order** at JLCPCB or PCBWay. Quotes only. Save to the cart only when the user asks for it that time (see "Cart" below), and stop there.
- **The preliminary design is archived (user, 2026-12-14).** `designs/preliminary/` was made only to test AI tools. Never work on it again: no fixes, reviews, checks of review findings, re-quotes, simulations or carried-over changes from other designs, and don't propose any. The one exception is removing copyrighted material from it. Its section is an archival appendix at the end of the report (`"archived"` in `report/report.json`); leave its open findings open.
- **Ask before any download.**
- **Every script takes `--help` and `--version`** (and `-h`): `--help` prints the usage, arguments with defaults, examples and version without running anything, and `--version` prints `<script> <VERSION>`. Use `argparse` (`RawDescriptionHelpFormatter` + `ArgumentDefaultsHelpFormatter`) right after the module docstring and before heavy imports, with `VERSION = "0.1.0"` near the top, and wrap `__main__` work in `common/perflog.py`'s `run(__file__, VERSION)` (imported after parsing args and before heavy imports; copy the pattern from `report/review_summary.py`).
- **Commit only when asked.** Stage files by name, write the message to a file, `git commit -q -F <file>`, then `git push -q origin main`.
- Stop only processes you started, by their PID. Never kill every python or java process.

## Words the user uses

- Board edges (d18650 and preliminary): **top** y = 0 (USB-C and SW1 end, up in the tube), **bottom** y = 109, and two long edges, x = 0.8 and x = 55.8. On d18650 the LEDs are at x = 55.8, which faces the bow, and the cell is at x = 0.8 (since 2026-12-11, DA-27). On the preliminary board the LEDs are still at x = 0.8, which puts red and green on the wrong sides (PX-20). Records from before that date call x = 0.8 "front" and x = 55.8 "rear". These are measured from the drill/place origin. On the d18650 board that origin is at (40, 15), because the board sits inside the frame of a 140 x 172 mm sheet: add 40 and 15 to get KiCad's absolute coordinates, which are what Konnect's move and route tools take. cpl.csv, the gerbers and common/render all use the origin frame.
- "visa" in a PCB request means **vias** (autocorrect).
- The boards are drop-in replacements for the RowKraft light's board, in RowKraft's enclosure. The $35 target is for the board alone.

- **Edge zone (d18650):** every part's courtyard stays at least 4 mm from the two long edges, x 4.8–51.8 (`design.json`, `edge_keepout`). DRC does not check it: check the courtyards after placing or moving a part. The cell holder BT1 (x 4.76) is the only one past it, on purpose (FID2 moved inside on 2026-12-12, DL-27). The top and bottom edges have no such zone: the USB-C mouths sit flush with the top edge.

## Variants

A minor variation (other parts on the same board, or a changed layout such as USB-C in place of USB-B) is a build or a board variant inside the same design, not a new design folder or a git branch: `designs/README.md`, "Variants", has the layout. After changing a board that has a variant, or a variant itself, run `.venv/Scripts/python.exe common/fab/variant_check.py`; the pre-commit hook runs it too. A real difference goes in the variant's `differs` list in the same commit; a fix made to the base is ported to the variant (then update `base_commit`), not left behind. Example: RowKraft's `combined/fab/stern/` (build) and `combined_usbc/` (board variant).

## JLCPCB quotes

Use the website, in the built-in browser pane (the `mcp__Claude_Browser__*` tools), with the steps below. The user asked for whichever is faster, and it is the website (compared 2026-12-10): the gerber upload takes about the same time (22 s against about 25 s), but every later step can be scripted in the background, while JLCPCB's desktop app, JLCONE (`%LOCALAPPDATA%\Programs\JLCONE\JLCONE.exe`), needs full control of the screen for its upload button and a click and a screenshot per step. JLCONE shows the same form and the same cart. JLCPCB advertises $1-20 off orders placed in it, but on 2026-12-10 the cart came to the same total in both. If you do use JLCONE, keep its window, and any dialog it opens, on the InnoView display (move them with user32 `SetWindowPos`); the user signs in. Record every quote in the board's `fab/jlcpcb/quote.md`, then update the costs (below).

**Files** (`designs/<design>/combined/fab/jlcpcb/`):

| File | Source | Notes |
| --- | --- | --- |
| `gerbers.zip` | `kicad-cli` (below) | Names inside the zip: `boatlight-F_Cu.gbr`, ..., `boatlight-PTH.drl`, `boatlight-NPTH.drl`, `boatlight-job.gbrjob` |
| `bom.csv` | Built from the schematic | Columns `Comment, Designator, Footprint, JLCPCB Part #, MPN`. Part numbers and MPNs must match the schematic's `LCSC` and `MPN` fields. The Comment column is plain descriptive text kept in this file (for example "Red LED, cell reversed", "10 ohm resistor"); keep it when you rebuild the file |
| `cpl.csv` | Hand-corrected | Rotations were corrected by hand against JLCPCB's preview. **Never re-export it from KiCad.** If a part moves, edit only that row. **A bottom-side part turned by +d in KiCad needs −d here**; a top-side part turns the same way in both (checked against every bottom part that JLCPCB's preview had confirmed, 2026-12-11) |
| `quote.md` | Hand-written | Date and time, options, every line item, and what changed since |
| `quote_lines.json` | Hand-written | Per-BOM-line cost behind the quote, for the split-board estimates in the cost model |

**Gerbers and drill files** (from a copy of the saved board, after the zones are refilled):

    kicad-cli pcb export gerbers --no-protel-ext --use-drill-file-origin -l F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts -o OUT/ boatlight.kicad_pcb
    kicad-cli pcb export drill --excellon-separate-th --drill-origin plot -o OUT/ boatlight.kicad_pcb

`kicad-cli` is `C:/Program Files/KiCad/10.0/bin/kicad-cli.exe`. The origin options keep the gerbers in the same frame as cpl.csv; without them the d18650 copper lands 40, 15 mm off the parts. Zip the 12 files flat, with the names above. To see what changed, compare with the old zip after dropping the date and generator lines.

`common/fab/fab_outputs.py <board folder>` does all of that, plus the two renders, from a copy (about 15 s). It is the only right way for a board that prints `${BOARD_COMMIT}`, which so far are `updatedSimple/bow`, `updatedSimple/bow_smt` and `d18650/combined`. It fills that variable with the last commit that changed the board, schematic, `bom.csv` or `cpl.csv`, and writes the hash to `fab/jlcpcb/board_commit.txt`. Plotted without the script, the board prints the variable's default, `main`. So after such a change: commit it, run the script, commit its outputs. It refuses while a design file has uncommitted changes (`--allow-dirty` makes a preview with the default), and `--check` reports a stale stamp. kicad-cli 10 makes renders 24 px smaller than `-w`/`-h` ask for; the script allows for that. It writes the renders named by `top` and `bottom` in `board.json`'s `renders` (d18650: `boatlight_starboard.png` and `boatlight_port.png`). KiCad does not fill text variables inside a barcode, so the script also writes the hash into any QR code whose text holds `${BOARD_COMMIT}` (the commit QR codes on both updatedSimple boards and on d18650's port face), on its copy, with KiCad's Python.

**Uploading.** The page has file inputs only. Serve the three files locally and hand them to the inputs from inside the page:

1. Start `common/fab/serve_fab.py <fab/jlcpcb folder>` in the background. It serves only those three files, on 127.0.0.1:8765, and only to `https://cart.jlcpcb.com`.
2. Open `https://cart.jlcpcb.com/quote` and upload the gerbers with the JavaScript tool:

       const b=await (await fetch('http://127.0.0.1:8765/gerbers.zip')).blob();
       const inp=document.querySelector('input[type=file]');
       const dt=new DataTransfer(); dt.items.add(new File([b],'boatlight_d18650_gerbers.zip',{type:'application/zip'}));
       inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));

   Wait for "Detected 2 layer" in the page text. Check "My Account" is shown (signed in).
3. Options used so far: **PCB Qty 10**, **PCB Color White** (silkscreen switches to black by itself), **Surface Finish LeadFree HASL**, 1.6 mm, 1 oz, tented vias, everything else default. Clicking the `button` elements with JavaScript works for all three (2026-12-10). For the quantity take the button just before "15", because "10" is also a layer count. Check the result in "Charge Details" and a screenshot.
4. Turn on **PCB Assembly** (the switch at the bottom of the PCB options), choose **Standard**, **Assembly Side: Both Sides**, PCBA Qty 10. Read the PCB price from "Charge Details", then click **NEXT** (goes to the assembly-file step, not the cart).
5. On the next page click **NEXT** again to reach the Bill of Materials step. Put `bom.csv` in the first file input and `cpl.csv` in the last one, the same way as the gerbers, then click **Process BOM & CPL**. Wait about 15 s.
6. Every BOM line should be matched. Five lines come up unticked with quantity 0: **BT1** (C2988620, cell holder, flagged "difficult"), **J1/J2** (C3197666) and the three red LED lines (**D4-D17, D31, D33**), because they share C2827313. Tick them. Every line ticked means none is left out: 42 BOM lines (126 parts, 40 part numbers) since R45 and R46 were added on 2026-12-11 (41, 124 and 39 at the last quote).
7. **NEXT** to Component Placements. Zoom on the LEDs and ICs and compare with the last check (the cathode marks). In the 2D view a right-button drag pans and the wheel zooms about the centre; a left drag in 3D turns the board. Don't press the arrow buttons: they move parts. For a new connector, tilt the 3D view to see which end the contacts are on, and check its pegs against their holes: J1 and J2 came up backwards and 1.1 mm off on 2026-12-10, so their `cpl.csv` rows (180°, Y -6.33) differ from the board on purpose. **NEXT** to Quote & Order and read "Charge Details": setup, stencil, components, feeders loading ($1.55 per part number), SMT assembly, packaging, special components fee, total. **Do not press SAVE TO CART** unless the user asked for it.
8. Stop the file server. Reset the viewport if you resized it (`resize_window` preset desktop).

Previous totals (d18650 combined, 10 boards): $278.52 on 2026-12-09 11:25, $278.79 after the 3000 K LED change, $276.53 at 4:30 pm after the snubbers and the part-number merge, $269.93 on 2026-12-10 at 8 am (122 parts, 38 part numbers), $261.90 at 3 pm with both jumpers (124 parts, 39 part numbers), $279.61 at 10:30 pm with the Amphenol USB-C sockets.

**Conformal coating** is under the assembly's Advanced Options. It requires a note and a flying probe test, and the page leaves both prices out of its total: add them by hand. Set it back to No afterwards, so the saved draft matches the quote.

**Cart** (only when the user asks; done 2026-12-10). The saved draft reopens from its `smt-order` address; check its total and that every BOM line is still ticked.

- **Customs description:** SAVE TO CART needs one under Product Description. Used: Office Appliance and Accessories / "LED Board - HS Code 853190", which matches the report's tariff heading. "DIY Hobby Circuit Board - HS Code 902300" does not fit: 9023 is for demonstration models unsuitable for other uses, and has no hobby exception.
- **Price:** tick the item in the cart to see shipping and coupons. Click the coupon amount for the list of coupons held; only one applies per order. The shipping price seems to leave out import duty, also for the DDP options. The user saw a little under $100 of duty at checkout on the $261.90 order.
- **Loose parts:** JLCPCB does not ship unassembled parts with the boards (customs). It can push jumper caps onto the pins by hand, from $0.03 each, if they are in the BOM with a note; the user buys the caps separately instead (2.0 mm, two per board).

## After a quote: costs and the report

1. `quote.md`: the new quote first, the older ones kept below.
2. `quote_lines.json`: set the lines JLCPCB showed as totals; scale the others so all lines add to the quote's component total. Say which lines are which in its `note`. `joints` counts each part's copper pads only: paste openings are also pads in the KiCad file, and counting D1-D3's made the total 9 too high until 2026-12-10.
3. `designs/<design>/design.json` `quote` block: `parts`, `smt`, `smt_joints`, fees, and its `note`; and its `status` line. In `combined/board.json`: `parts_count_at_quote`, `smd_joints_at_quote`, `extended_part_sides` (part numbers) and the `status` line. The quote date is also typed into `report/build_section.py` (the Maturity row). Parts now in the quote come out of `added_after_quote` and `changed_after_quote`.
4. `.venv/Scripts/python.exe report/cost_model.py --design <design>` shows the tables and flags tables that are out of date; add `--write` to rewrite them. The sentences in `report/section.md` that quote figures are **not** checked for d18650: compute the figures with the model's functions (`load_alternative`, `option_order`, `reference`, `first`) and edit the text by hand, with the parts and joints table under Cost. Also the CM rows in `common/SharedReviewSummary.md` and the cost row in the design's `review/REVIEWS.md`.
5. `python report/build.py --design <design>`, then `python report/review_summary.py`.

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
| `preliminary/combined` | archived: neither is kept up | | |

`wired.py` (about 15 s) works on a temporary copy through Konnect: it removes the labels, routes every net as wires with a maze router, leaves one label per named net so the net keeps its name, and replaces `wired.png` only if parts, nets, unconnected pins and ERC match the source and the drawing adds no overlapping text. The routing is automatic and not always tidy; an optional `wired.json` beside the schematic moves a part, sets the routing order or places a label (see `--help`). `--keep` leaves the wired `.kicad_sch` copy in the temporary folder for opening in KiCad; it is not kept in the repository, so that there is one editable schematic per board. After a schematic change, run it and commit `wired.png` with the schematic.

**Board pictures.** `boatlight_starboard.png` (front, F.Cu) and `boatlight_port.png` (back, B.Cu) next to the board file open each design's section of the report. Nothing checks them, so after a board change render them again from a copy of the KiCad folder that includes `3dmodels` and the `.pretty` folders:

    kicad-cli pcb render --side top --quality high --floor --use-board-stackup-colors --background opaque -w 1176 -h 2184 -o boatlight_starboard.png boatlight.kicad_pcb
    (the same with --side bottom -o boatlight_port.png)

**Konnect.** Call `load_toolset` for what you need. Useful facts:

- `batch_edit_schematic_components` sets values and fields in the schematic. With `create_missing` it adds fields (hidden), but **Konnect cannot delete a field**, and setting one to "" leaves it. Don't add a schematic field the board does not have: DRC then reports `footprint_symbol_field_mismatch` for every footprint, and Konnect cannot add fields to footprints.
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
- For what Konnect cannot do in the schematic (title block, deleting fields), start the standalone Schematic Editor: `Start-Process "C:\Program Files\KiCad\10.0\bin\eeschema.exe" '"<path>\boatlight.kicad_sch"'`. The title block is File > Page Settings. Save, check `git diff` shows only what you meant, compare the netlist (`kicad-cli sch export netlist`) and run ERC, then close the editor with File > Quit. Saving from the editor merges wires and drops junction dots, which broke 35 connections on 2026-12-10: close the editor, then put the junctions back with Konnect `batch_add_junction` until the netlist matches the one from before.
- To set LCSC or MPN fields on the board: select the footprints, then edit the field in the Properties panel.
- Dialogs can open behind other windows: Alt+Space, M, then the arrow keys moves them. Click to Do and 1Password take focus; never interact with 1Password. The E key needs the canvas focused.

**Schematic values.** Values are short so they fit beside the symbols: resistors as `10R`, `2R2`, `0R5`, `5.1k`; capacitors as `100nF`, with the voltage only where it is the point (`2.2uF 50V`); transistors by part number; LEDs and ICs by what they do ("Red LED, port", "TPS61165 LED driver"). Render the sheet (`render_schematic_png`, width 4096) and look for overlapping text after changing values. The longer descriptions are in `bom.csv`'s Comment column.

## Simulations

d18650: `designs/d18650/sim/README.md` lists the scripts and commands. Run from that folder:

    "C:/Program Files/KiCad/10.0/bin/python.exe" paths_dump.py        (needs KiCad's Python: reads the board)
    ../../../.venv/Scripts/python.exe -I paths.py
    ../../../.venv/Scripts/python.exe -I ringing.py
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap.json
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap_c22.json
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap_8h.json
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap_ao3400a.json
    ../../../.venv/Scripts/python.exe -I drivers.py cases_drv.json results_drivers.json   (about 3 minutes)
    ../../../.venv/Scripts/python.exe -I revpol.py   (prints only)
    ../../../.venv/Scripts/python.exe -I hotplug.py   (prints only)

Run the set in the background. Then `git diff --stat sim/results_*.json`: only the files that changed need checking against `sim/README.md` and the review notes (`review/power_paths_2026-12-09.md` quotes the paths results). A routing change moves `paths`; the others depend on the circuit, not the copper.

The heat and brightness set, in this order, when LEDs, currents or the copper change much (about 3 minutes in all, plus `thermal_dump.py`):

    "C:/Program Files/KiCad/10.0/bin/python.exe" thermal_dump.py      (needs KiCad's Python: reads the board)
    ../../../.venv/Scripts/python.exe -I thermal.py
    ../../../.venv/Scripts/python.exe -I brightness.py
    ../../../.venv/Scripts/python.exe -I range_levels.py
    ../../../.venv/Scripts/python.exe -I match_ntc.py

These depend on the copper too: `thermal_dump.py` reads it from the board. `review/heat_and_brightness_2026-12-10.md` quotes the results.

`screens.py` (tape and fins outside the tube, about 5 s) is separate: it needs only the LED positions and brightness in `board.json`.

The light model (`common/optics/sidelight_cylinder_model.py`, used by `brightness.py` and `screens.py`) runs its ray loop compiled with numba (`common/optics/sidelight_kernel.py`, in `requirements.txt`). Its random numbers differ from the older numpy loop, so its figures differ from those before 2026-12-13 within the Monte Carlo noise; `ENGINE = "numpy"` in the model reproduces the old ones. Since 2026-12-13 every trace also includes the tube's opaque screw cap (top 15.9 mm, `CAP_Y`), which is on whenever the light is used; pass `cap_y=None` to leave it out.

## Looking things up

- **JLCPCB parts:** Konnect `get_jlcpcb_part` (by LCSC number) and `search_jlcpcb_parts` use a local copy of JLCPCB's database (`%APPDATA%/konnect/jlcpcb.db`, also read by `common/fab/make_parts.py`). The description line gives ratings, such as the DSK16's "1A 60V". If the tools are missing, read the database directly (SQLite, read only: table `components`, key `LCSC`).
- **Datasheets:** the LCSC product page `https://www.lcsc.com/product-detail/<LCSC>.html` links the PDF. Direct PDF fetches often fail; LCSC's own viewer (`static.lcsc.com/.../pdfjs/web/viewer.html?file=...`) lets the JavaScript tool read the text with `PDFViewerApplication`. If a datasheet won't load, a web search for the part number and the rating usually finds a distributor listing (Mouser listed the 60 mA rating that ruled out C5210949).
- **Samsung capacitor codes** (CL21A106KAYNNNE): 21 = 0805, A = X5R / B = X7R, 106 = 10 uF, K/M tolerance, then voltage: A = 25 V, B = 50 V, O = 16 V, P = 10 V, Q = 6.3 V.
- **18650 cell prices:** 18650batterystore.com and liionwholesale.com, in the browser pane.
- **JLCPCB's white solder mask:** minimum mask dam 0.13 mm. The 0.5 mm pitch VSSOP pads (U6) need mask expansion 0 to keep a 0.15 mm dam.
