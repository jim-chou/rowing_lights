# RowKraft tube: measurements and photos, 2026-12-12

Measurements of a real RowKraft KraftLight Beacon tube, and phone photos of its board lit bare and in the tube, with a Wurkkos CL-01 lantern for comparison. These are the first measured enclosure dimensions; until now the models used estimates (`enclosure_test_plan.md`, section A). The models are **not yet updated** to them (see "Not yet done").

## Tube dimensions

Measured by the user with calipers, one reading each.

| Item | Value | Test plan item |
| --- | --- | --- |
| Outside diameter | 59.4 mm | A3 |
| Inside diameter | 56.3 mm | A1 (model: 57 mm, R = 28.5) |
| Wall thickness | 1.55 mm, from (59.4 − 56.3) / 2 | B1 (expected 1.0–1.5 mm) |
| Tube length, cap off | 113.5 mm | Outside length, not A4's inside length |
| Screw cap height | 20 mm | A6 |
| Length with the cap screwed on tight | 117.6 mm | |
| Cap overlap on the tube | 15.9 mm, from 113.5 + 20 − 117.6 | A6, thread engagement |

What follows from them:
- **Board fit across the tube.** The boards are 55.0 mm wide (d18650: x 0.8–55.8), so the inside diameter leaves **0.65 mm a side** (A5's estimate was 0.5 mm with a 57 mm tube). The board spans the diameter and divides the tube into a red half and a green half; in the photos the dark line between the colours is the board seen edge-on.
- **Length.** The 109 mm board has 4.5 mm to spare in the 113.5 mm tube. The opaque cap covers the top 15.9 mm, so the cap adds only 4.1 mm to the length.
- **d18650 LEDs and the cap.** With the board's top edge (y = 0, USB-C and SW1) at the cap end, the cap hides y 0–15.9 (y 0–11.4 if the 4.5 mm of spare length is at the cap end). The highest light LEDs, D20 and D24 at y 19.3, clear the cap's edge by **3.4 mm** in the tight case; D33 (y 22.7) also clears. D31 and D32 (y 2.3 and 5.5) are under the cap. A light LED moved higher would be partly under the cap.
- **d18650 bottom end.** The light LEDs stop at y 79.3 (D23, D27), so about 30 mm of board and 34 mm of tube have no LED behind them, and that end will look dimmer.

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
- **Red against green brightness.** The phone's red and green channels respond differently, so even under one lock there is no red-to-green ratio. That needs the Opple with its D0 factors, or a lux meter.

## Not yet done

From `enclosure_test_plan.md`, "After testing":
- The tube radius in the models is still 28.5 mm: `trace()` defaults in `common/optics/sidelight_cylinder_model.py`, `constraints.enclosure` in each `design.json`, and the RowKraft geometry in `calc/rowkraft_cases.py`. The measured value is 28.15 mm.
- The inside length (A4) is still unmeasured: 113.5 mm is the outside length, which includes the closed end's thickness.
- Still to measure: A2 (inside diameter deeper in), A5 (edge gaps with the board in), A8 (lit length), A9 (RowKraft LED positions), and all of B2–B6, C, D, E and F.
