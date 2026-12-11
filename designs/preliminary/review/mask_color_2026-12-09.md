# Solder mask colour: green with white silk against white with black silk (2026-12-09)

This note covers the preliminary combined board (55 × 109 mm, 2 layers, 1.6 mm FR-4, 1 oz, HASL lead-free), ordered from PCBWay as order W1279800AS1V1 / T-1V2W1279800A. It has white mask, black silk, and turnkey assembly on both sides. It follows on from `pcbway_mask_bridge_2026-12-09.md`.

Labels used below: **[S]** is sourced (URL given), **[E]** is my own estimate or reasoning, and **[R]** comes from this repo.

## Short answer

- **Keep white and don't change the order's colour.** (The order was cancelled on 2026-12-10 because its files were out of date: see BO-1.) Changing to green would **not** save the VSSOP-8 bridges (U5, U8), which is the only place PCBWay's rule clearly bites. Green would at most keep the USB-C and LM301H bridges, and those are low-risk to gang-open anyway.
- White suits a light inside a diffusing cylinder. I estimate 5–15 % more light out of the enclosure **[E]** (white sternlight, and red and green near the low end of that range). It costs the same at 10 boards. It takes 2–3 extra days on a turnkey order, where parts sourcing and assembly take far longer anyway.
- The downsides of white are weaker AOI and visual contrast, possible slight yellowing, and dirt that shows. None of them matters much for 10 boards assembled with a stencil and reflow, inside a closed enclosure.
- Before replying, ask PCBWay which pads it means. Its published rule is about **copper pad spacing**, and on that reading only U5 and U8 fail (see section 1.2).

## 1. Manufacturing

### 1.1 Published capabilities

| Item | PCBWay | JLCPCB |
| --- | --- | --- |
| Min. spacing between IC pads for a mask bridge, 1 oz, standard PCB | Green, blue, red, purple: **0.19 mm (7.5 mil)**; "others" (includes white): **0.22 mm (9 mil)** [S1] | — |
| Min. mask bridge (dam), 1 oz, advanced PCB | Green: **4 mil (0.10 mm)** normal, 3–4 mil hard; "variegated or black": **4.5 mil (0.114 mm)** normal, 4 mil hard [S2] | Green, red, yellow, blue, purple: **0.10 mm**; black, white: **0.13 mm** [S3] |
| Older PCBWay figure (page marked outdated) | Bridge 100 µm green, 150 µm other colours; min. mask clearance 50 µm (75 µm preferred) green, 75 µm other colours [S4] | — |
| Mask expansion / registration | Not stated [S2]. JLCPCB's blog gives ±0.025 mm registration [S5] | Openings 1:1 with the gerber (LDI equipment since June 2025) [S3] |
| Silkscreen | Min. line 0.15 mm, min. height 0.8 mm; silk colours white, black, yellow at no charge [S2] | Min. line 0.15 mm, min. height 1.0 mm, 0.15 mm from pads [S3] |
| Lead time | "Lead time for green mask should be shorter than others" [S1]. Your quote: 24 h for green against 3–4 days for white [R quote.md] | Other colours "standard", green fastest [S5] |
| Cost at 10 boards | White costs the same as green [S1, R quote.md] | No colour fee on most 2-layer orders [S5] |

**Why white is worse [S/E].** White mask is filled with TiO₂, which scatters the UV used to expose it. It doesn't cure as deeply and resolves less finely. Taiyo itself says more TiO₂ gives more reflectance but lower resolution [S6]. That is why every fab sets a larger dam for white (and black).

### 1.2 What this means for the flagged parts

PCBWay's email and its standard-PCB page both say **"spacing between IC pads"** [S1]. The numbers fit a copper-gap rule with about 0.05 mm of mask expansion added by the fab on each side: 0.19 mm − 2 × 0.045 ≈ 0.10 mm dam for green, and 0.22 mm − 2 × 0.053 ≈ 0.114 mm for white. Those match the advanced-PCB dam figures [S2]. **[E]** The previous review compared the *bridge* (0.20 mm) with 0.22 mm, which is stricter than this reading.

| Part | Copper gap | Mask bridge in our gerbers | White at PCBWay (0.22 mm gap / ~0.114 mm dam) | Green at PCBWay (0.19 mm gap / 0.10 mm dam) | JLCPCB white (0.13 mm) / green (0.10 mm) |
| --- | --- | --- | --- | --- | --- |
| U5, U8 VSSOP-8, 0.5 mm pitch | 0.15 mm | 0.05 mm | **Gang open** | **Gang open** (0.15 < 0.19) | Gang open as drawn. With 0 expansion the bridge is 0.15 mm and passes both |
| J1, J3 USB-C | 0.30 mm | 0.20 mm | Passes as a pad-gap rule; fails only if 0.22 mm is read as the bridge width | **Kept** | Kept |
| D18–D23 LM301H | 0.30 mm | 0.20 mm | Same as USB-C | **Kept** | Kept |

**So green would keep the USB-C and LM301H bridges, but not the VSSOP ones.** If PCBWay applies its rule to copper gaps, white keeps them too, and the colour choice makes no difference to the bridge question. Either way U5 and U8 are gang-opened, which is normal practice for 0.5 mm pitch with a stencil and reflow (previous review).

## 2. Assembly and inspection

- **AOI and visual contrast [S5, S7].** Fab guidance ranks green "excellent" for AOI and manual inspection, and white only "good". White gives "poor contrast for inspection", like black. Lead-free solder looks whitish to AOI cameras [S7], and HASL pads are silvery, so solder against a white board is the weakest combination. AOI programmes are tuned per board, and white LED boards are routine production. **[E]** For 10 boards the impact is small. Ask PCBWay to look closely at U5 and U8.
- **Solder bridge visibility [E].** In a gang opening the gap between pads is bare laminate (tan) on either colour, so a bridge across U5 or U8 is equally visible on green and white. On white the edges of pads and traces are harder to see, and so is fine solder balling on the mask.
- **Silkscreen readability [E].** Black on white has the higher contrast, and it stays readable under a loupe and in photos. White on green is the industry default and reads well at the minimum sizes (0.15 mm line, 0.8–1.0 mm text). Neither choice is a problem at your silk sizes. The weak point of black on white is that dirt and flux residue look like silk under low light.

## 3. Optical and thermal

### 3.1 Reflectance

| Wavelength | Taiyo PSR-4000 LEW3 / LEW5 white, 20 µm on Cu [S8] | Generic white (patents, vendor) | Green mask |
| --- | --- | --- | --- |
| ~460 nm (blue pump of white LEDs) | 86 % | ~80 % visible, falling below 60–70 % under ~410–430 nm [S9] | No datasheet value found. **[E] 10–20 %** |
| ~520–525 nm (green OSLON) | 85 % | 87–90 % at 525 nm (LEW1 on metal base) [S10] | **[E] 25–40 %** (green's reflectance peak). One blog says 40–50 % "visible" with no method [S11] |
| ~620–640 nm (red 2835) | 84 % (640 nm) | Taiyo: a generic white is 90–95 %, falling toward red near 650 nm [S6] | **[E] 5–15 %**. The phthalocyanine green pigment absorbs red strongly |
| Y (photopic, white LED) | 85 % | Patents: "about 80 % or less" [S12]; poor whites 20–60 % [S13] | **[E] 15–30 %** |

The Taiyo numbers come from the datasheet as summarised in search results; I didn't open the PDF (no downloads). PCBWay doesn't say which white ink it uses, and a generic white may be 5–10 points below LEW grades **[E]**.

### 3.2 Does the board surface matter inside the diffuser?

Yes, modestly **[E]**. The LEDs radiate away from the board, so the first pass doesn't touch the mask. A diffusing wall, though, sends a fraction of the light back inside the 57 mm cylinder [R report "Runtime and visibility", design review M3]. The board is nearly as wide as the cylinder and is the largest surface that returned light hits. A simple recycling model gives gain ≈ 1 / (1 − R_wall × f_board × R_board). Take a wall back-reflectance of 0.15–0.4, with about half of the returned light landing on the board (the rest hits parts, copper and the opposite wall):

| Wall | Green (R ≈ 0.15–0.25) | White (R ≈ 0.8) | White over green |
| --- | --- | --- | --- |
| Light diffuser (0.15) | +1–2 % | +6 % | **≈ +4–5 %** |
| Strong diffuser (0.4) | +3–5 % | +19 % | **≈ +13–15 %** |

For red, green mask reflects even less, so white helps red slightly more. For the green LEDs the gap is narrower. This matters most for the open item M3 (2 nm dead ahead "depends on the enclosure wall"). A strongly diffusing wall is the case where white helps most. Green mask would also tint the recycled part of the white sternlight slightly green. **[E]** The tint is small next to the COLREG white chromaticity box, but white mask avoids it.

### 3.3 Yellowing and discoloration

- **Reflow [S8].** On Taiyo LEW-series white, reflectance drops about 1–3 points after 5 reflow cycles at 285 °C. Your board gets 2 passes at about 245–250 °C, so expect less **[E]**. Generic whites yellow more. Heat yellowing comes from epoxy oxidising, which forms chromophores above about 100 °C, and is "very pronounced" on white [S6, S14]. The LM301H datasheet allows **2 reflows max** [S15]. The first-side LEDs use both, which leaves no margin for reflow rework.
- **ENIG pinking [S16, S17].** TiO₂ white can turn pink with immersion gold. **Not relevant:** the board is HASL.
- **Service heat [E].** About 1 W of LEDs in a sealed tube, perhaps 50–70 °C in an Austin summer [R S2], is well below the 150–200 °C aging tests used for masks [S18]. Expect a slow cosmetic yellow tint over years and a few per cent less reflectance, mostly near LED bodies.
- **UV [S14].** Light below 380 nm drives yellowing. Inside a polycarbonate or acrylic tube most solar UV is blocked **[E]**, and the LEDs emit almost no UV (white LEDs pump at about 450 nm).

### 3.4 Thermal (emissivity)

No measured mask emissivity was found [S19]. **[E]** In the thermal IR (8–14 µm) both are epoxy films and both are close to 0.9; visible colour hardly changes IR emissivity. In a sealed tube radiation is a minor heat path anyway. White absorbs slightly less of the LED light that comes back to the board, but that is tens of mW at most. **No meaningful thermal difference.**

## 4. Reliability and appearance outdoors and on a boat

- **UV [S/E].** Cured epoxy masks of every colour chalk and yellow in direct sun. White shows it, green hides it [S14]. Inside the enclosure the board sees little UV **[E]**.
- **Moisture [E].** Mask colour doesn't change moisture or salt-fog resistance in any meaningful way. Those depend on the resin system, cure, enclosure sealing and any conformal coating. If the boards will see condensation, conformal coating matters far more than colour.
- **Dirt and residue [S5, E].** White shows flux residue, fingerprints, corrosion bloom and mildew, and green hides them. On a boat that is an advantage for inspection (you see trouble early) and a drawback for looks.
- **Appearance in the tube [E].** A white board inside a white diffuser looks uniform when off and gives no green cast when lit. A green board can show as a darker band through a light diffuser.

## 5. Options compared

| Option | Bridges kept | Light (est.) | AOI | Cost / time | Fit |
| --- | --- | --- | --- | --- | --- |
| **White mask, black silk (as ordered)** | VSSOP gang-opened; USB-C and LED probably kept (copper-gap reading) or gang-opened (bridge reading) | Best, **+5–15 %** over green | Fair | Same price, +2–3 days | **Best fit for a light** |
| Green mask, white silk | VSSOP still gang-opened; USB-C and LED kept | Baseline | Best | Same price, 24 h fab | Good for electronics; wastes recycled light |
| Green mask + large white silk fills around the LEDs | Same as green | Close to white where filled. **[E]** Silk ink is roughly 70–85 % reflective; it can't go on pads and needs about 0.15 mm pad clearance [S3] | Best | No fab option needed. Fill polygons on F.Silkscreen / B.Silkscreen; a layout change and re-export | Workable hybrid for a later rev, not worth it now |
| White mask + local changes (0 expansion on J1, J3, D18–D23, optionally U5, U8) | All kept at JLCPCB; USB-C and LED kept at PCBWay; VSSOP 0.15 mm still under PCBWay's 0.22 mm | Best | Fair | Layout change and re-upload | For the next revision |

Selective white mask only around the LEDs (two mask colours on one side) isn't a standard option at PCBWay or JLCPCB; neither capability page lists it [S2, S3]. Silk fill is the practical substitute.

## 6. Recommendation

1. **Keep white mask with black silk** for this light. It reflects about 85 % against an estimated 15–30 % for green across the LED wavelengths. In a diffusing cylinder that is worth an estimated 5–15 % more output, at the same price. That helps the marginal 2 nm case (M3) and avoids a green tint on the sternlight.
2. **Don't change the PCBWay order.** Green would still gang-open U5 and U8, and the only parts it would rescue (USB-C, LM301H) are safe to gang-open with a stencil and reflow. The only gain from green would be about 2–3 days of PCB fab, small against turnkey parts sourcing.
3. **Reply as the previous review suggests,** but first ask PCBWay to confirm which pads are affected. On its published "spacing between IC pads" rule only U5 and U8 (0.15 mm copper gap) fall short, and the USB-C and LM301H pads (0.30 mm gap) should keep their bridges.
4. **For the next revision:** set the mask expansion to 0 on J1, J3 and D18–D23, which gives a 0.30 mm bridge that passes everywhere. Ask whether PCBWay's white is a high-reflectance LED grade (for example Taiyo PSR-4000 LEW or WT). Consider a conformal coat for marine humidity.
5. **Choose green instead** only for a board without LEDs (such as a control-only variant), or if fab speed or AOI yield at volume become the priority.

## Sources

- [S1] PCBWay, PCB solder mask (standard and advanced IC pad spacing by colour; green faster; white same cost): https://pcbway.com/pcb_prototype/PCB_Solder_mask.html
- [S2] PCBWay capabilities (dam 4 mil green, 4.5 mil other colours; silkscreen limits; colours): https://www.pcbway.com/capabilities.html
- [S3] JLCPCB PCB capabilities (bridge 0.10 mm green, 0.13 mm black/white at 1 oz; 1:1 mask; silkscreen): https://jlcpcb.com/capabilities/pcb-capabilities
- [S4] PCBWay blog, Solder stop mask (100 µm green, 150 µm other colours; marked outdated): https://www.pcbway.com/blog/Engineering_Technical/Solder_stop_mask.html
- [S5] JLCPCB blog, solder mask colours (inspection ratings, registration ±0.025 mm, green fastest): https://jlcpcb.com/blog/pcb-solder-mask-colors-performance
- [S6] Taiyo America, "Solder Mask for LED Applications: Formulation 101" (TiO₂ vs resolution, reflectance at 450 nm, heat yellowing). Via PCB Magazine: https://iconnect007.com//article/96199/solder-mask-for-led-applications-formulation-101/96202/pcb and https://iconnect007.uberflip.com/i/636678/65
- [S7] Fab and AOI guidance on mask colour contrast: https://www.allpcb.com/allelectrohub/the-impact-of-solder-mask-color-on-pcb-assembly-visibility-inspection-and-more ; https://www.besterpcba.com/aoi-inspection-dark-masks-fine-pitch
- [S8] Taiyo PSR-4000 LEW5 and LEW3 technical data (reflectance at 460, 520 and 640 nm; after 5 reflows at 285 °C). Values from search-result excerpts, PDF not opened: https://www.taiyo-hd.co.jp/_cms/wp-content/uploads/2016/01/PSR4000LEW5_CA40LEW5_TD_E.pdf ; https://www.taiyo-hd.co.jp/_cms/wp-content/uploads/2016/01/PSR4000LEW3_CA40LEW3_TD_E.pdf ; product page: https://www.taiyo-hd.co.jp/en/products/high-reflectance-solder-resist-photoimageable-type.html
- [S9] US 7717591 (white mask below 60 % under ~410 nm): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7717591
- [S10] US 8449143 (PSR-4000 LEW1 reflectance at 460 and 525 nm): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8449143
- [S11] Wevolver, why circuit boards are green (40–50 % claim, unverified): https://www.wevolver.com/article/why-are-circuit-boards-green
- [S12] US 7431479 (white mask about 80 % or less): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7431479
- [S13] US 8887384 (conventional white 20–60 %): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8887384
- [S14] Yellowing mechanisms (heat >100 °C, UV <380 nm): https://iconnect007.uberflip.com/i/1002143/65 ; https://www.allpcb.com/allelectrohub/solder-mask-for-led-pcbs-optimizing-light-reflection-and-thermal-performance
- [S15] Samsung LM301H datasheet (reflow 2 times max.), from search-result excerpt: https://download.led.samsung.com/led/file/resource/2022/05/Data_Sheet_LM301H_One_Rev.2.2.pdf
- [S16] NCAB/Evertiq, white mask for LEDs (ENIG pinking; use Taiyo WT/LEW grades): https://evertiq.com/sponsored-content/34116
- [S17] Technic, non-cyanide gold and white mask discoloration: https://iconnect007.com/article/92191/technics-noncyanide-gold-process-eliminates-discoloration-of-white-solder-mask/92194/pcb
- [S18] Lackwerke Peters, thermal capabilities of solder masks (aging at 150, 175 and 200 °C for 2,000 h): https://iconnect007.com/article/112308/thermal-capabilities-of-solder-masks-how-high-can-we-go/112311/pcb
- [S19] No measured mask emissivity found; colour and emissivity discussion: https://www.allpcb.com/ar-SA/blog/pcb-knowledge/solder-mask-color-and-thermal-management-which-colors-dissipate-heat-best.html

## Method

Read-only. Read `quote.md`, the 2026-12-09 mask-bridge review, the 2026-12-08 design review and the report for enclosure context. Researched the web without logging in or downloading anything (PDF datasheets cited from search excerpts). No KiCad or other repo files changed, and nothing committed.
