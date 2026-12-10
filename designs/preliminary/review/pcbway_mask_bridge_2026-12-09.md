# PCBWay solder mask bridge query (2026-12-09)

PCBWay's engineering question on order W1279800AS1V1 / T-1V2W1279800A:

> The solder mask for your order is white, so the spacing between IC pads requires min 0.22mm. Can we ignore the solder mask bridge and make whole soldermask opening? If you need the solder mask bridge to be made, please enlarge the spacing to be 0.22mm.

## Which board

The order is the **preliminary combined board**, not d18650. `designs/preliminary/combined/fab/pcbway/quote.md` records it: submitted 2026-12-08 08:05 with white mask, 10 boards, **PCBWay turnkey assembly on both sides**. The files sent were committed in 14c8fd9 (`kicad_project/boatlight.kicad_pcb` at that commit). I analysed that board, the current preliminary board, and d18650. The affected footprints are the same in the submitted and current preliminary boards.

## What a solder mask bridge is

Solder mask is the coloured coating over the copper. Each pad gets an opening in it, and the opening is usually a little larger than the pad (here 0.05 mm on every side, the board's `pad_to_mask_clearance`). The strip of mask left between two neighbouring openings is the **mask bridge** (or dam). During reflow, molten solder wets copper but not mask, so the dam helps keep solder from running between two adjacent pads and shorting them. It matters most on fine-pitch ICs.

Bridge width = copper gap between pads − 2 × mask expansion.

The fab can only make a dam so thin before it peels off or doesn't form. White (and black) mask is heavily pigmented, so UV exposure doesn't cure it as deeply and resolution is worse. PCBWay's minimum dam for white is about 0.22 mm, against about 0.1 mm for green. Anything thinner can't be made reliably, so they ask whether to drop it.

A **whole soldermask opening** (gang relief) means one rectangular window around a whole row of pads, with no mask between them. The laminate shows between the pads, and nothing on the board itself stops solder from bridging. With a stencil and reflow, as in PCBWay's assembly, this is standard practice for 0.5 mm-pitch parts. The stencil sets how much paste goes on each pad, and surface tension pulls the solder onto the pads. Fine-pitch bridges are caught at AOI inspection. Shorts are more likely if you solder by hand with a lot of solder, or rework.

## Pads with a mask bridge under 0.22 mm (submitted board)

Mask expansion 0.05 mm per side on every pad (board default, no footprint overrides).

| Ref | Footprint | Side | Pitch | Pad width | Copper gap | Mask bridge | Pairs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U5, U8 | VSSOP-8 (AiP74LVC1G74) | Bottom | 0.5 mm | 0.35 mm | 0.15 mm | **0.05 mm** | 6 per part (3 per side) |
| J1, J3 | USB-C 6P SHOUHAN TYPE-C-6PFS | Bottom | 1.2 mm | 0.9 mm | 0.30 mm | **0.20 mm** | 5 per part (A12-B9-A5-B5-A9-B12 row) |
| D18–D23 | Samsung LM301H 3030 LED | D18–20 front, D21–23 back | — | — | 0.30 mm | **0.20 mm** | 1 per part (anode–cathode) |

Everything else is at 0.25 mm or more. SOT-23-5 (U6, U7), SOT-23-6 (U2–U4) and the OSLON CRBP LEDs (D1, D3, D5) have a 0.35 mm gap, giving a 0.25 mm bridge. The SOIC/ESOP-8 (U1), 0805s, SOD-123, 2835 LEDs and switches have much more.

For reference, d18650 has the same problem on U6, U8 (VSSOP-8, 0.05 mm) and J1, J2 (USB-C, 0.20 mm). Its LEDs and SOT-23 parts pass.

## Part by part

- **U5, U8 (VSSOP-8, 0.5 mm pitch).** The spacing can't be enlarged to 0.22 mm: pitch is fixed by the part, and 0.5 mm − 0.22 mm leaves 0.28 mm pads with zero mask expansion. That is too tight for the leads (about 0.2–0.25 mm wide plus placement tolerance). **Gang opening: accept.** It is normal for this pitch with stencil and reflow.
- **J1, J3 (USB-C 6P, 1.2 mm pitch).** The 0.20 mm bridge only just misses 0.22 mm. A 0.30 mm gap at 1.2 mm pitch carries little bridging risk. **Gang opening: accept.** (Alternative: zero mask expansion on these pads would give a 0.30 mm bridge. Narrowing the pads to 0.8 mm would give 0.40 mm copper and a 0.30 mm bridge.)
- **D18–D23 (LM301H).** There is a single 0.30 mm gap between the large anode and cathode pads. **Opening it is acceptable** with reflow and a stencil: it is one gap with no trace through it. It can also be fixed easily (zero mask expansion gives a 0.30 mm bridge) if you'd rather keep the dam.

**Assembly:** PCBWay turnkey assembly (stencil and reflow) per `quote.md`, so gang openings are low risk. If you were hand-soldering, the VSSOPs would be the parts to watch: use flux and little solder, and check for bridges under a magnifier. The USB-C and LEDs would still be fine.

## Suggested reply

> Yes, please remove the solder mask bridges wherever the pad spacing is below 0.22 mm and use a single solder mask opening for those pad rows: U5 and U8 (VSSOP-8, 0.5 mm pitch), J1 and J3 (USB-C), and the anode/cathode gap of D18–D23 (LM301H LEDs). Please keep the solder mask bridges everywhere else. Since PCBWay is assembling the boards with a stencil, please inspect the VSSOP parts for solder bridges after reflow.

## Alternatives

- **Switch to green mask.** Its minimum dam (about 0.1 mm) keeps the USB-C and LED bridges (0.20 mm), but **not** the VSSOP ones (0.05 mm). Those would still be gang-opened unless the mask expansion is cut to 0 (0.15 mm bridge). Green is also faster at PCBWay (24 h against 3–4 days) for the same price at 10 boards.
- **Narrow pads or reduce mask expansion** on specific footprints. This works for J1/J3 and D18–D23, but not for the 0.5 mm-pitch VSSOPs.
- The same question will come up for d18650 (U6, U8, J1, J2) if it is ordered in white.

## Method

Read-only: KiCad 10 `pcbnew.LoadBoard` on the board at commit 14c8fd9, the current preliminary board and the d18650 board, with no saves. For each pair of pads in the same footprint with different pad numbers, the copper gap was taken from the pad polygons. The mask gap was taken from the same polygons grown by each pad's solder-mask expansion. Pads that share a number, such as the LM301H's two-part pads, were skipped.
