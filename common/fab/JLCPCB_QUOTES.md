# JLCPCB quotes, and the costs and report after one

How to get a JLCPCB quote for a board, and what to update afterwards. This was part of `AGENTS.md` until 2026-12-14; it moved here to keep that file under the 24,000 bytes that Antigravity loads. `AGENTS.md`, "JLCPCB quotes", keeps the rules that apply to every fab job. Read this file before a quote, a cart request, or any change to `gerbers.zip`, `bom.csv` or `cpl.csv`.

## JLCPCB quotes

Use the website, in the built-in browser pane (the `mcp__Claude_Browser__*` tools), with the steps below. The user asked for whichever is faster, and it is the website (compared 2026-12-10): the gerber upload takes about the same time (22 s against about 25 s), but every later step can be scripted in the background, while JLCPCB's desktop app, JLCONE (`%LOCALAPPDATA%\Programs\JLCONE\JLCONE.exe`), needs full control of the screen for its upload button and a click and a screenshot per step. JLCONE shows the same form and the same cart. JLCPCB advertises $1-20 off orders placed in it, but on 2026-12-10 the cart came to the same total in both. If you do use JLCONE, keep its window, and any dialog it opens, on the InnoView display (move them with user32 `SetWindowPos`); the user signs in. Record every quote in the board's `fab/jlcpcb/quote.md`, then update the costs (below).

**Files** (`designs/<design>/combined/fab/jlcpcb/`):

| File | Source | Notes |
| --- | --- | --- |
| `gerbers.zip` | `kicad-cli` (below) | Names inside the zip: `boatlight-F_Cu.gbr`, ..., `boatlight-PTH.drl`, `boatlight-NPTH.drl`, `boatlight-job.gbrjob` |
| `bom.csv` | Built from the schematic | Columns `Comment, Designator, Footprint, JLCPCB Part #, MPN`. Part numbers and MPNs must match the schematic's `LCSC` and `MPN` fields. The Comment column is plain descriptive text kept in this file (for example "Red LED, cell reversed", "10 ohm resistor"); keep it when you rebuild the file |
| `cpl.csv` | Hand-corrected | Rotations were corrected by hand against JLCPCB's preview. **Never re-export it from KiCad.** If a part moves, edit only that row. **A bottom-side part turned by +d in KiCad needs −d here**; a top-side part turns the same way in both (checked against every bottom part that JLCPCB's preview had confirmed, 2026-12-11) **When an LED or other polarized part is swapped, its rows may need a half turn even though the board is unchanged**, because library footprints differ between parts (two of OSRAM's 2835 whites are opposite ways round, 2026-12-15). Where the preview draws no body for the part, compare the pads in its library footprint (`https://easyeda.com/api/products/<LCSC>/components?version=6.4.19.5`, the `PAD` shapes and the symbol's pin names) with a part the preview has confirmed |
| `quote.md` | Hand-written | Date and time, options, every line item, and what changed since |
| `quote_lines.json` | Hand-written | Per-BOM-line cost behind the quote, for the split-board estimates in the cost model |

**Gerbers and drill files** (from a copy of the saved board, after the zones are refilled):

    kicad-cli pcb export gerbers --no-protel-ext --use-drill-file-origin -l F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts -o OUT/ boatlight.kicad_pcb
    kicad-cli pcb export drill --excellon-separate-th --drill-origin plot -o OUT/ boatlight.kicad_pcb

`kicad-cli` is `C:/Program Files/KiCad/10.0/bin/kicad-cli.exe`. The origin options keep the gerbers in the same frame as cpl.csv; without them the d18650 copper lands 40, 15 mm off the parts. Zip the 12 files flat, with the names above. To see what changed, compare with the old zip after dropping the date and generator lines.

`common/fab/fab_outputs.py <board folder>` does all of that, plus the two renders, from a copy (about 15 s). It is the only right way for a board that prints `${BOARD_COMMIT}`, which so far are `updatedSimple/bow`, `updatedSimple/bow_smt` and `d18650/combined`. It fills that variable with the last commit that changed the board, schematic, `bom.csv` or `cpl.csv`, and writes the hash to `fab/jlcpcb/board_commit.txt`. Plotted without the script, the board prints the variable's default, `main`. So after such a change: commit it, run the script, commit its outputs. It refuses while a design file has uncommitted changes (`--allow-dirty` makes a preview with the default), and `--check` reports a stale stamp. kicad-cli 10 makes renders 24 px smaller than `-w`/`-h` ask for; the script allows for that. It writes the renders named by `top` and `bottom` in `board.json`'s `renders` (d18650: `boatlight_starboard.png` and `boatlight_port.png`). KiCad does not fill text variables inside a barcode, so the script also writes the hash into any QR code whose text holds `${BOARD_COMMIT}` (the commit QR codes on both updatedSimple boards and on d18650's port face), on its copy, with KiCad's Python.

Before uploading, run `python common/fab/fab_check.py <design>`: it compares `bom.csv`, `cpl.csv` and the gerbers' commit with the board and netlist. It does not check rotations: compare the pads as under `cpl.csv` above for every IC, connector and polarized part (on powerOnly, 2026-12-18, that found three ICs and a socket turned wrongly with every other check clean). A difference that is meant goes in the board's `fab/jlcpcb/fab_check.json` with the reason.

**Uploading.** The page has file inputs only. Serve the three files locally and hand them to the inputs from inside the page:

1. Start `common/fab/serve_fab.py <fab/jlcpcb folder>` in the background. It serves only those three files, on 127.0.0.1:8765, and only to `https://cart.jlcpcb.com`.
2. Open `https://cart.jlcpcb.com/quote` and upload the gerbers with the JavaScript tool:

       const b=await (await fetch('http://127.0.0.1:8765/gerbers.zip')).blob();
       const inp=document.querySelector('input[type=file]');
       const dt=new DataTransfer(); dt.items.add(new File([b],'boatlight_d18650_gerbers.zip',{type:'application/zip'}));
       inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));

   Wait for "Detected 2 layer" in the page text. Check "My Account" is shown (signed in).
3. Options used so far: **PCB Qty 10**, **PCB Color White** (silkscreen switches to black by itself), **Surface Finish LeadFree HASL**, 1.6 mm, 1 oz, tented vias, everything else default. Clicking the `button` elements with JavaScript works for all three (2026-12-10). For the quantity take the button just before "15", because "10" is also a layer count. Check the result in "Charge Details" and a screenshot.
4. Turn on **PCB Assembly** (the switch at the bottom of the PCB options), choose **Standard**, **Assembly Side: Both Sides**, PCBA Qty 10. **Economic** assembly is cheaper for a board with parts on one side (powerOnly, 2026-12-18: setup $8.24, stencil $1.55 and $3.09 per charged Extended part, against $25.75, $8.27 and $1.55 for every part number), but it stops at 30 boards an order and was not offered with white mask and lead-free HASL or ENIG; white needed leaded HASL, and green, black and blue could be lead-free. Read the PCB price from "Charge Details", then click **NEXT** (goes to the assembly-file step, not the cart).
5. On the next page click **NEXT** again to reach the Bill of Materials step. Put `bom.csv` in the first file input and `cpl.csv` in the last one, the same way as the gerbers, then click **Process BOM & CPL**. Wait about 15 s.
6. Every BOM line should be matched. Five lines come up unticked with quantity 0: **BT1** (C2988620, cell holder, flagged "difficult"), **J1/J2** (C3197666) and the three red LED lines (**D4-D17, D31, D33**), because they share C2827313. Tick them. Every line ticked means none is left out: 44 BOM lines (129 parts, 42 part numbers) at the quote of 2026-12-17.
7. **NEXT** to Component Placements. Zoom on the LEDs and ICs and compare with the last check (the cathode marks). In the 2D view a right-button drag pans and the wheel zooms about the centre; a left drag in 3D turns the board. Don't press the arrow buttons: they move parts. For a new connector, tilt the 3D view to see which end the contacts are on, and check its pegs against their holes: J1 and J2 came up backwards and 1.1 mm off on 2026-12-10, so their `cpl.csv` rows (180°, Y -6.33) differ from the board on purpose. **NEXT** to Quote & Order and read "Charge Details": setup, stencil, components, feeders loading ($1.55 per part number), SMT assembly, packaging, special components fee, total. **Do not press SAVE TO CART** unless the user asked for it.
8. Stop the file server. Reset the viewport if you resized it (`resize_window` preset desktop).

Previous totals (d18650 combined, 10 boards): $278.52 on 2026-12-09 11:25, $278.79 after the 3000 K LED change, $276.53 at 4:30 pm after the snubbers and the part-number merge, $269.93 on 2026-12-10 at 8 am (122 parts, 38 part numbers), $261.90 at 3 pm with both jumpers (124 parts, 39 part numbers), $279.61 at 10:30 pm with the Amphenol USB-C sockets, $283.00 on 2026-12-17 with the lever switch circuit, the diode for the USB-B socket and the bow/stern button (129 parts, 42 part numbers; SW3 and J5 fitted by hand and not included).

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
   RowKraft and updatedSimple are priced the same way but quote each board on its own: the quote block is in each `board.json` ("quote", same fields, plus `pcb`, the bare-board price shown), with the hand-fitted parts in its `cost.hand_fitted`, and their options, battery and report file (`cost_report`, the design's `README.md`) in `design.json`. After a quote of one of their boards, update that board's `quote` and `cost`, then run the model with `--write`; their figures are not in the report.
5. `python report/build.py --design <design>`, then `python report/review_summary.py`.
