# RowKraft tube: measurements and photos, 2026-12-12

Measurements of a real RowKraft KraftLight Beacon tube, and phone photos of its board lit bare and in the tube, with a Wurkkos CL-01 lantern for comparison. These are the first measured enclosure dimensions; until now the models used estimates (`enclosure_test_plan.md`, section A). Since 2026-12-13 the light and heat models use the measured inside diameter (see "Models updated").

## Tube dimensions

Measured by the user with calipers, one reading each. Each reading is taken as **±0.25 mm** for now, until repeat readings give a better figure. Worked-out values carry the worst case: the readings' errors added, not combined as root-sum-square.

| Item | Value | Test plan item |
| --- | --- | --- |
| Outside diameter | 59.4 ± 0.25 mm | A3 |
| Inside diameter | 56.3 ± 0.25 mm | A1 (model: 57 mm, R = 28.5, until 2026-12-13; now R = 28.15) |
| Wall thickness | 1.55 ± 0.25 mm (1.30–1.80), from (59.4 − 56.3) / 2 | B1 (expected 1.0–1.5 mm) |
| Tube length, cap off | 113.5 ± 0.25 mm | Outside length, not A4's inside length |
| Screw cap height | 20 ± 0.25 mm | A6 |
| Length with the cap screwed on tight | 117.6 ± 0.25 mm | |
| Cap overlap on the tube | 15.9 ± 0.75 mm (15.15–16.65), from 113.5 + 20 − 117.6 | A6, thread engagement |

What follows from them:
- **Board fit across the tube.** The boards are 55.0 mm wide (d18650: x 0.8–55.8), so the inside diameter leaves **0.65 ± 0.13 mm a side** (0.53–0.78; A5's estimate was 0.5 mm with a 57 mm tube). The board spans the diameter and divides the tube into a red half and a green half; in the photos the dark line between the colours is the board seen edge-on.
- **Length.** The 109 mm board has 4.5 ± 0.25 mm to spare in the 113.5 mm tube (less in fact: the inside length is shorter by the closed end's thickness). The opaque cap covers the top 15.9 ± 0.75 mm, so the cap adds only 4.1 ± 0.5 mm to the length.
- **d18650 LEDs and the cap.** With the board's top edge (y = 0, USB-C and SW1) at the cap end, the cap hides y 0–15.9 ± 0.75 (y 0–11.4 ± 1.0 if the 4.5 mm of spare length is at the cap end). The highest light LEDs, D20 and D24 at y 19.3, clear the cap's edge by **3.4 ± 0.75 mm** (2.65–4.15) in the tight case, and 7.9 ± 1.0 mm in the other; D33 (y 22.7) also clears. D31 and D32 (y 2.3 and 5.5) are under the cap. A light LED moved higher would be partly under the cap.
- **d18650 bottom end.** The light LEDs stop at y 79.3 (D23, D27), so about 30 mm of board and 34.2 ± 0.25 mm of tube have no LED behind them, and that end will look dimmer.

## Material (a guess) and thermal expansion

**Guess: UV-stabilised high-density polyethylene (HDPE).** Not confirmed; B6 in the test plan (recycling mark, moulding text, scratch test) would settle it.
- **Why HDPE.** The tube is translucent white, stiff enough at a 1.55 mm wall to hold a screw thread, and a moulded jar body; low-density PE would be floppier at that wall. RowKraft calls it "polyurethane", but it looks and moulds like a polyolefin (`enclosure_optics_2026-12-09.md`).
- **Likely recipe.** HDPE with a hindered-amine light stabiliser (HALS), typically 0.2–0.5% by weight, often with a UV absorber (benzotriazole or benzophenone type) and a little titanium dioxide, or none, for the white. Much titanium dioxide would make the tube opaque, and it is translucent, so the white comes mostly from the polyethylene's own crystallinity. Carbon black, the usual outdoor stabiliser, is ruled out by the colour.
- **The cap** may be polypropylene, as screw caps often are. Its expansion is close to HDPE's, so the thread changes by less than 0.1 mm in diameter (below).

**Expansion figures used.** HDPE expands 100–200 ppm/K (millionths per kelvin) along a line, typically about 150; the board (FR-4, in its plane) about 16 ppm/K, ten times less. The tube was measured at about 20 °C.

**Temperature ranges.**
- **Operating:** the tube wall runs 2.2–51.4 °C and the board 13.8–71.7 °C over every case in the d18650 thermal model (`designs/d18650/sim/results_thermal.json`, 0–43 °C outside air, still air and wind, no sun).
- **Storage and sun:** −20 °C (cold soak, board at the same temperature) to 60 °C (tube in full sun). This range is assumed, not modelled.

**Changes** from `calc/tube_expansion.py`, at the typical 150 ppm/K; the range for 100–200 ppm/K is in brackets.

| | At 20 °C | Operating, cold / hot | Storage and sun, −20 / 60 °C |
| --- | --- | --- | --- |
| Outside diameter | 59.4 mm | −0.16 / +0.28 mm (−0.21 to +0.37) | −0.36 / +0.36 mm (±0.24 to ±0.48) |
| Inside diameter | 56.3 mm | −0.15 / +0.27 mm (−0.20 to +0.35) | −0.34 / +0.34 mm (±0.23 to ±0.45) |
| Wall | 1.55 mm | under 0.01 mm | about 0.01 mm |
| Length | 113.5 mm | −0.30 / +0.54 mm (−0.40 to +0.71) | −0.68 / +0.68 mm (±0.45 to ±0.91) |
| Gap each side of the board | 0.65 mm | 0.58 / 0.76 mm | 0.50 / 0.80 mm |
| Same, inside diameter read 0.25 mm small | 0.53 mm | 0.45 / 0.64 mm | 0.37 / 0.68 mm |
| Spare length beside the board | 4.5 mm | 4.2 / 4.9 mm | 3.9 / 5.1 mm |
| Cap overlap | 15.9 mm | −0.04 / +0.08 mm | ±0.10 mm |

What it means:
- **The board always fits.** The tube shrinks about ten times more than the board when cold, but even at −20 °C with the inside diameter at the low end of its reading the gap is still 0.37 mm a side.
- **The changes are about the size of the reading tolerance.** The operating changes (up to 0.27 mm in diameter, 0.54 mm in length) are close to the ±0.25 mm of the readings, so expansion matters only at the storage extremes and at the 200 ppm/K end.
- **The cap's edge moves by under 0.1 mm**, small beside the ±0.75 mm on the overlap: the 3.4 mm clearance above the d18650's top LEDs is not changed by temperature.
- **Cap and thread.** If the cap is polypropylene (about 120 ppm/K), the tube's thread grows 0.07 mm more in diameter than the cap's at 60 °C and shrinks 0.07 mm more at −20 °C: the cap is slightly tighter when hot and looser when cold, both small against a thread's clearance.
- **Caveat.** The operating range pairs the coldest wall with the coldest board, and the hottest with the hottest, from different cases; that is the realistic pairing (the board and tube warm together). Sun on the tube is not in the thermal model.

## Photos

In `photos_2026-12-12/`. Board photos at 20 in (0.5 m) unless noted. Exposure and focus were **locked for every board photo** (01–09, 11), so their pixel values can be compared with each other; the Wurkkos photos (10, 12) were taken with automatic exposure. The phone wrote no exposure data into the files.

| File | Shows |
| --- | --- |
| `01_bare_green.jpg` | RowKraft board ("Water Buffalo Equipment, Beacon 2-4-11"), green side, bare: 6 LEDs in two staggered columns of three |
| `02_bare_red.jpg` | The same, red side |
| `03_tube_red.jpg` | Red side in the tube |
| `04_tube_green.jpg` | Green side in the tube |
| `05_tube_both.jpg` | Seen across the board's edge: green and red halves side by side |
| `06_closeup_green.jpg` | Camera against the tube, green (2576 × 1932: a different crop, same lock) |
| `07_closeup_red_a.jpg`, `08_closeup_red_b.jpg` | Camera against the tube, red |
| `09_closeup_boundary.jpg` | Camera against the tube over the red/green boundary |
| `10_wurkkos_bare.jpg` | Wurkkos CL-01: clear ribbed tube over a white inner diffuser (automatic exposure) |
| `11_tube_both_handheld.jpg` | Board in the tube, handheld, red and green halves |
| `12_wurkkos_tube.jpg` | Wurkkos CL-01 inside the RowKraft tube (automatic exposure) |

## Uniformity from the photos

`calc/photo_uniformity.py` prints these figures. Pixel values are converted from sRGB to linear light; the phone's tone curve is still in them, so the ratios are approximate. Where a colour's own channel is near clipping (red: raw 251 of 255), its blue channel, which sees the same light pattern unclipped, gives the better ratio.

**Along each LED column** (03–05, peak at an LED : lowest point between two LEDs):

| | Own channel | Blue channel |
| --- | --- | --- |
| Green | 2.0–2.2 | 2.2–2.5 |
| Red | 1.3–1.45 (squeezed by clipping) | 1.8–1.9 |

Both colours are about **2 : 1**. The close-ups (06–08), taken with the same lock, agree: the frame corners are 0.43–0.55 of the centre, and the peak raw values (green 242, red 246–250) match the 20 in photos (green 241–248, red 251–253), as they should for a diffuse surface seen from any distance. So the 2 : 1 is in the tube, not blur from the distance.

**Across the tube** (03–04, about 13.5–14 px/mm): the strip in front of each LED column is **2.2–2.75×** the middle of the tube at an LED row and 1.8–1.9× halfway between rows (green; red 1.3–1.45 in its clipped channel). The light sits in two bright vertical strips near the sides, rather than across the face.

**Red/green boundary** (09): green's share stays at 5% or less until about two-thirds of the way across the frame and crosses over at about 82%. Around the crossover the total falls to 0.16–0.33 of the red side's 0.97: the board splits the colours with almost no mixing, and leaves a dim seam between them.

**Wurkkos CL-01** (10, 12): in the tube it looks even, with no separate spots and one faint horizontal band near the top. Its exposure was automatic, so only the shape counts, not the brightness.

**What the photos cannot give:**
- **Wall transmission (B2).** The bare LED centres are clipped (78–100% of each centre at 255), so the loss through the tube cannot be worked out.
- **Red against green brightness, reliably.** The phone's red and green channels respond differently, and red is near clipping. The estimate below converts both to luminance, but red is the less certain; the Opple with its D0 factors, or a lux meter, would settle it.

## Compared with the model

`calc/photo_brightness.py` prints these figures.

**RowKraft's LED positions** (A9), from bare-board photo 02 with the board's 55 mm width as the scale (about 14.6–15.0 px/mm): the columns are 19.8 and 21.1 mm from the centre line (the model assumed ±21 mm), and the rows are staggered, not at an even 25 mm pitch: one column at 18, 47 and 83 mm from the board's top edge in the photo (pitch 29 and 36 mm), the other at 24, 47 and 76 mm (23 and 29 mm). About ±5%: the board leans slightly away from the camera.

**Pattern on the tube.** The model in `calc/rowkraft.py` (fully diffusing wall, measured 56.3 mm tube) against the photos, bright spot ÷ gap:

| | Model, assumed LED positions | Model, measured positions | Photos, red | Photos, green |
| --- | --- | --- | --- | --- |
| Along the wide-pitch column | 1.49 | 1.80 | 1.86 | 2.2–2.5 |
| Along the close-pitch column | 1.49 | 1.55 | 1.76 | 2.0–2.2 |
| Across the tube at an LED row | 2.78 | — | 1.45 (clipped) | 2.2–2.75 |

With the measured LED positions the model's pattern is within about 20% of the photos. The photos' spots are somewhat sharper, as from a wall that scatters partly forward rather than fully diffusing; the enclosure study found such a wall raises the abeam intensity slightly (`enclosure_optics_2026-12-09.md`).

**Brightness, with the phone as a luminance meter.** The locked exposure was ISO 160, 1/59 s at f/1.78 (given by the user), with the light freshly charged. Two standard calibrations (saturation-based, ISO 12232, and the K = 12.5 reflected-light meter) put a linear pixel value of 1.0 at 81–140 cd/m², and they bracket the result. Summed over the 97.6 mm of tube lit below the cap, seen face-on (abeam; the outlined area, 5778–5816 mm², matches the measured 5797 mm²):

| | Luminance on the tube | Abeam, measured | Abeam, model at full charge (`rowkraft_cases.py` geometry d, T = 0.6) |
| --- | --- | --- | --- |
| Red | 13–22 cd/m² | **0.07–0.13 cd** | 1.42 cd |
| Green | 32–55 cd/m² | **0.19–0.32 cd** | 1.76 cd |

The measured light is about a tenth of the model's for red and a sixth for green. The phone may read low, by perhaps 2–3×, where it compresses highlights even with the exposure locked; red reads lower still, being near clipping and outside the JPEG's colour range. That does not cover a factor of 6–10. The likely causes on the model's side are RowKraft's LEDs (unknown parts, assumed 0.8 cd red and 2.0 cd green per LED at 20 mA) and the wall's transmission (assumed 0.6, not measured). A reference photo of a known luminance under the same locked exposure, or the Opple readings in section D of the test plan, would separate the two.

**Range.** RowKraft claims the light is visible at 1 nm, not that it meets COLREGs. With 0.8 transmission per nautical mile:

| | Intensity | COLREG basis (2 × 10⁻⁷ lx at the eye) | Faintest star the eye sees (8.3 × 10⁻⁹ lx) |
| --- | --- | --- | --- |
| Red, measured | 0.07–0.13 cd | 0.3–0.4 nm | 1.4–1.7 nm |
| Green, measured | 0.19–0.32 cd | 0.5–0.65 nm | 2.0–2.5 nm |
| Model, red / green | 1.42 / 1.76 cd | 1.25 / 1.4 nm | 4.3 / 4.7 nm |

At 1 nm, COLREGs need 0.86 cd; the eye's limit is about 0.036 cd. So RowKraft's claim holds for a watcher looking for the light on a clear, dark night, but on the COLREG basis it reaches a third to a half of a 1 nm sidelight's range.

## Models updated (2026-12-13)

The tube radius is now the measured 28.15 ± 0.13 mm (28.5 before) in `trace()` in `common/optics/sidelight_cylinder_model.py`, `constraints.enclosure` in `designs/d18650/design.json`, the renders' fallback in `common/render/light.py`, both designs' `sim/thermal.py`, and a new geometry d in `calc/rowkraft_cases.py`. The d18650 heat, brightness, range, NTC and screen simulations and the preliminary heat model were run again (`designs/d18650/sim/README.md`, "Update 2026-12-13"). Nothing of note moved: temperatures by 0.2 °C or less, candela by 2.2% or less; the RowKraft figures by 0.01 cd or less. The inside length stays at the estimated 115 mm.

## Not yet done

- The inside length (A4) is still unmeasured: 113.5 mm is the outside length, which includes the closed end's thickness.
- Wall transmission (B2): the largest unknown, and the likeliest reason, with RowKraft's LEDs, that the measured brightness is far below the model's.
- A reference photo of a known luminance under the same locked exposure, to calibrate the phone.
- Still to measure: A2 (inside diameter deeper in), A5 (edge gaps with the board in), A8 (lit length), and all of B2–B6, C, D, E and F.
