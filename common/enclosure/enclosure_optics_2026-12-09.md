# Bow sidelight optics and enclosure: 1 nm with 6 straw-hat LEDs per side (2026-12-09)

Scope: red (port) and green (starboard) sidelights in nav mode. Each side has 6 straw-hat 4.8 mm through-hole LEDs. Power comes from one 1200 mAh, 3.7 V Li-ion cell for 8 h through TPS61165 boost drivers (about 85% efficient). This is a desk study. No KiCad files were changed. The calculation scripts (pure Python, no packages) are in `calc/` next to this report; see `README.md`.

## 1. COLREGS requirements (Annex I; text identical in 33 CFR 84)

| Item | Requirement | Source |
|---|---|---|
| Range | Sidelight 1 nm for vessels under 12 m | Rule 22(d) |
| Intensity | I = 3.43e6·T·D²·K^-D, with T = 2e-7 lx and K = 0.8. At D = 1 nm, **I_min = 0.9 cd** | Annex I §8; 33 CFR 84.14 |
| Horizontal sector | From right ahead to 22.5° abaft the beam: **0° to 112.5°** each side. Under 20 m, the two sidelights may share one lantern. | Rule 21(b) |
| Forward edge | Full minimum at 0° (the minimum required intensities "in the forward direction"). The light must reach **practical cut-off 1–3° across the bow**. | Annex I §9(a)(i); 84.15(a) |
| Aft edge | Full minimum to 107.5°. **At least 50% (0.45 cd) from 107.5° to 112.5°.** Practical cut-off by **≤117.5°**. | Annex I §9(a)(ii) |
| Vertical, power-driven | **≥0.9 cd within ±5°** of horizontal. **≥60% (0.54 cd) within ±7.5°**. | Annex I §10(a); 84.16 |
| Vertical, sailing vessel underway | ≥0.9 cd within ±5°. **≥50% (0.45 cd) within ±25°** (allows for heel). This applies if the light is used under sail. | Annex I §10(b) |
| Red colour | Chromaticity box with corners (x,y): (0.680,0.320), (0.660,0.320), (0.735,0.265), (0.721,0.259) | Annex I §7; 84.13(b)(iii) |
| Green colour | Chromaticity box with corners (x,y): (0.028,0.385), (0.009,0.723), (0.300,0.511), (0.203,0.356) | Annex I §7; 84.13(b)(ii) |

**Design target.** At least **1.35 cd** (1.5 × 0.9) at the worst required point when the light is new. The maintenance factor of 0.79 (below) is already included in the budget figures.

## 2. LED selection

Sources: OptoSupply datasheets (sold through TME, Chip&Dip and Akizuki), the Lucky Light datasheet, and an LCSC search. LCSC/JLCPCB list only dim or diffused 4.8 mm lamps; for example, Paralight L-413IW-4mm (C2844741) is 643 nm and diffused. Kingbright's 4.8 mm parts are 40–80 mcd (WP483SRSGW). I found no Everlight or Cree straw-hat part in these colours. **Treat stock as unverified.** These are not JLCPCB assembly parts and would be hand-soldered.

| Role | Part | Iv @ test current | 2θ½ | Vf min/typ/max | IF rated / max | λd | Annex I colour |
|---|---|---|---|---|---|---|---|
| **Red (chosen, datasheet claim)** | OptoSupply **OSR5MA56A1A-OP**, 4.8 mm straw | 3000 min / 4200 typ mcd @ 20 mA | 100° | 1.8 / 2.1 / 2.4 V | 20 mA test; 50 mA DC max; 120 mA pulse; 120 mW | 619 / 624 / 629 nm | Inside (needs λd ≳ 614 nm) |
| **Red (credible reference)** | Lucky Light **LL-483VC1C-V4-1B**, 4.8 mm straw | 500 min / 800 typ mcd @ 20 mA | 120° | 1.8 / 2.0 / 2.4 V | 20 mA test; 30 mA DC max; 100 mA pulse; 100 mW | 624 typ (λp 632) | Inside |
| Red (not used) | OptoSupply OS5RKE56C1A | 10–12 cd @ 60 mA (from search snippets; the PDF could not be read) | 120° | n/a | 75 mA max | 620–630 | Not credible (see below) |
| **Green (chosen)** | OptoSupply **OSG3DA56A1A**, 4.8 mm straw, *bluish green* | 2180 min / 3000 typ mcd @ 20 mA | 100° | – / 3.1 / 3.6 V | 20 mA test; 30 mA DC max (sibling part); 100 mA pulse; 108 mW | 500 / 505 / 510 nm | Inside at ≤508 nm. **The 510 nm bin edge is marginal.** Order the ≤507 nm bin or measure. |
| Green (rejected) | OptoSupply OSG5GP56A1A, "pure green" | 2180 min / 3000 typ mcd @ 30 mA (10 lm) | 100° | 2.7 / 2.9 / 3.4 V | 30 mA max | 520 / 525 / 530 nm | **Outside the box.** Too yellow-green (y too high). |

**Chromaticity check.** I modelled each LED as a Gaussian spectrum (red FWHM 18 nm, green FWHM 20–35 nm) using the Wyman–Sloan–Shirley analytic CIE 1931 colour-matching functions.
- Red passes for any λd ≥ about 614 nm. The binding edge is y ≤ 0.320.
- Green passes only for λd ≤ about 508 nm. At 510 nm, y = 0.685 against a limit of 0.682.
- So the common 520–530 nm "pure green" straw hats are **not COLREGS green**, and a 500–507 nm cyan/bluish-green part is required.

**Plausibility check (important).** I converted each Iv figure to flux using a cosᵐ beam pattern and asked what wall-plug efficiency (WPE) the LED would need to produce it.
- OSR5MA56A1A at 3.0 cd minimum needs about 7.3 lm from 42 mW. That is **85% WPE**; the 4.2 cd typical figure needs 119%. Red AlGaInP lamps reach about 25–45%, so **the OptoSupply red figure is not credible.** OS5RKE56C1A has the same problem.
- LL-483VC1C typical (0.8 cd at 120°) needs 31% WPE. That is credible.
- OSG3DA56A1A needs 30% WPE at its minimum and 41% at typical. That is credible.

**The budget therefore uses 0.5–0.8 cd at 20 mA as the realistic straw-hat red figure.** Buy OSR5MA56A1A if it is available, but measure 5 samples before relying on the datasheet.

## 3. Power budget and string arrangement

- Cell: 3.7 V × 150 mA = 555 mW. Reserving 5 mA for quiescent and MCU current leaves 3.7 × 0.145 × 0.85 = **456 mW delivered to the LEDs**.
- **String arrangement: one string of 6 per side, one TPS61165 per colour.**
  - Red: 6 × 2.1 = 12.6 V typ, 14.4 V max.
  - Green: 6 × 3.1 = 18.6 V typ, 21.6 V max.
  - Both are well under the roughly 38 V OVP, so no parallel strings and no ballast resistors are needed. The FB/sense pin adds 0.2 V.
  - Worst-case green duty cycle at 3.0 V input is about 0.86, which is within the TPS61165 limit.
- **Equal current on both sides:** 456 mW / (12.8 V + 18.8 V) = **14.4 mA per LED** (Rsense ≈ 13.9 Ω).
- **Rebalanced (recommended):**
  - Red: 25 mA, Rsense = 0.2 / 0.025 = **8.06 Ω**.
  - Green: 6 mA, Rsense = **33 Ω**.
  - LED power = 25 × 12.9 V + 6 × 18.2 V ≈ 437 mW.
  - Cell current = 437 / 0.85 / 3.7 + 5 ≈ **144 mA, which gives 8.3 h**.
  - Green needs far less current than red, because cyan InGaN gives about 4× the cd per mA of realistic red.
  - Run red at no more than 25 mA (LL-483VC1C max is 30 mA; OSR5MA56A1A max is 50 mA).
- **Caveat:** expect TPS61165 efficiency below 85% at a 6 mA, 18 V load. Check it on the bench. If it falls short, run green at 8 mA. There is enough margin.

## 4. Light budget

**Model**
- Each LED has the pattern I(θ) = I0·cosᵐθ, where m = 1.57 for 100° and 1.0 for 120°.
- The 6 LEDs are aimed in azimuth at 9.4°, 28.1°, 46.9°, 65.6°, 84.4° and 103.1°. That is 18.75° spacing, with the LED axes horizontal.
- The intensity at each azimuth/elevation point is the sum of the six LEDs.

**Factors applied**
- **Current derating:** linear from 20 mA (Iv ∝ IF). This is close to the AlGaInP curve and slightly conservative for InGaN.
- **Temperature:** red × 0.80, green × 0.95. This assumes Ta = 35 °C and Tj ≈ 45–55 °C with Rth(j-a) ≈ 250–450 °C/W. It uses the typical AlGaInP coefficient of about −1%/°C and about −0.25%/°C for InGaN.
- **Lens transmission:** 0.88 (clear 3 mm PC or PMMA).
- **Maintenance factor:** 0.92 (lens UV ageing) × 0.90 (salt film) × 0.95 (LED depreciation) = 0.79.

**Optics options**
- **Bare:** no vertical optic.
- **Sail lens:** a cylindrical vertical lens with gain 1.4 and 56° vertical FWHM, which keeps ±25° at ≥50%.
- **Power lens:** gain 3 and 20° vertical FWHM, which meets ±7.5° but **not** ±25°.

All values in the tables are cd per side, new light, after every factor above.

**At equal current (14.4 mA per LED):**

| Case | Centre 56° | Dead ahead 0° | 107.5° | 112.5° (≥0.45) | 0°, ±5° | 0°, ±7.5° (≥0.54) | 0°, ±25° (≥0.45, sail) |
|---|---|---|---|---|---|---|---|
| Green OSG3DA min, bare | 4.86 | 2.72 | 3.00 | 2.72 | 2.70 | 2.68 | 2.33 |
| Red LL-483 typ 0.8, bare | 1.63 | **0.98** | 1.07 | 0.98 | **0.98** | 0.97 | 0.89 |
| Red LL-483 min 0.5, bare | 1.02 | **0.61 ✗** | 0.67 ✗ | 0.61 | 0.61 ✗ | 0.61 | 0.55 |
| Red LL-483 min 0.5, sail lens | 1.43 | 0.86 ✗ | 0.93 | 0.86 | 0.84 ✗ | 0.82 | 0.49 |
| Red LL-483 min 0.5, power lens | 3.06 | 1.84 | 2.00 | 1.84 | 1.54 | 1.24 | 0.02 (not sail) |
| Red OSR5MA min 3.0 (if true), bare | 5.64 | 3.15 | 3.48 | 3.15 | 3.13 | 3.11 | 2.70 |

**Current per LED needed for 1.35 cd at the worst point (0–107.5°, ±5°):**

| LED | Bare | Sail lens (G 1.4) | Power lens (G 3) |
|---|---|---|---|
| Green OSG3DA (min bin) | 7.2 mA | 5.2 mA | 2.8 mA |
| Red LL-483 typ (0.8 cd) | 20.0 mA | 14.5 mA | 7.9 mA |
| Red LL-483 min (0.5 cd) | 32.0 mA ✗ (over 30 mA max) | 23.2 mA | 12.6 mA |

**Recommended configuration** (red 25 mA, green 6 mA, sail lens, 144 mA from the cell, 8.3 h):

| Point | Red, min bin | Green, min bin |
|---|---|---|
| Worst point (0–107.5°, ±5°) | ≈1.45 cd, about 1.35 cd after the extra self-heating at 25 mA | ≈1.55 cd |
| ±25° (needs ≥0.45 cd) | ≈0.85 cd | ≈0.95 cd |

The worst point is dead ahead at +5° elevation. Every requirement is met with at least 1.5× margin.

## 5. Enclosure and optics requirements

1. **Clear lens, not a translucent tube.** A diffusing white wall cannot meet the forward cut-off. Seen from α degrees to starboard, a Lambertian half-cylinder still shows a fraction (1 − sin α) of its dead-ahead red output: 95% at 3° and 50% at 30°. No practical external fin fixes this: blocking the port half of an R 28.5 mm tube at 3° needs a fin about 0.5 m long. The existing d18650 enclosure (white translucent cylinder) is therefore **non-compliant for sidelights** whatever LED is used.
2. **Lens material**
   - Preferred: **PMMA (acrylic), 2.5–3 mm, clear, UV-stabilised.** It transmits about 92%, does not yellow, and has good salt-spray resistance, but it is brittle, so protect it from impact.
   - Alternative: **UV-stabilised PC with a hard coat, 2.5–3 mm.** It transmits about 88% and is tough, but it slowly yellows, which costs a few percent at 505 nm.
   - Keep the lens clean. Salt crust can cost 10–30%.
   - Seal to IP67, use stainless or nylon fasteners, and conformal-coat the board.
3. **Tint**
   - Use **a clear lens over coloured LEDs.**
   - A red tint over red LEDs costs about 10–15% and moves chromaticity slightly redder, which is harmless.
   - **Do not use a green tint.** Typical green filters peak at 520–560 nm, cost 25–40% at 505 nm, and can pull the colour toward the yellow-green edge of the box.
4. **Horizontal optics:** **no horizontal-spread lens or Fresnel is needed.** Six 100–120° beams at 18.75° spacing give an even arc, with a ripple of about ±10%. Aim as in §4. You can bias the two outer LEDs about 3° outward to add margin at 0° and 107.5°.
5. **Vertical collimation**
   - This is optional for compliance, but it is the cheapest margin available. Bare straw hats waste about 85% of their flux outside ±7.5°.
   - Use a cylindrical (horizontal-axis) strip lens or a toroidal "drum" Fresnel section, with f ≈ 5–8 mm in front of the LED row.
   - Collimation is limited by source size. With an apparent source about 2 mm across, f = 6 mm gives a vertical FWHM of about ±9.5° (≈19°), which suits a power-driven boat (gain about 3).
   - If the light will be used **under sail**, keep the vertical FWHM at 50–60° (gain about 1.4) so that ±25° stays at ≥50%.
6. **Forward cut-off (the hardest constraint)**
   - Use a matt-black septum on the centreline with reflectance under 5%. Seal it to the inside of the lens so no light leaks around its edge and no internal lens reflections cross over (about 4% per surface).
   - Leakage into the wrong side reaches angle β = atan((e + w/2)/d), where e is the chip offset from the septum plane, w is the apparent emitter width (about 2 mm, to be measured), and d is the septum length forward of the chip.
   - For β ≤ 2.5–3°, a straw hat lying against the septum (e ≈ 2.4 mm) needs **d ≥ 65 mm**. That does not fit inside a 55 mm-diameter tube.
   - Options:
     - (a) A black fin extending about 40 mm forward of the lens at the bow.
     - (b) A longer fore-aft lantern, with the forward-aimed LED set ≥65 mm behind the septum tip.
     - (c) Use small SMD side-emitters (e < 1 mm, so d ≈ 20 mm) for the 0–15° sub-sector only.
   - At 0° the septum must not shade any part of the forward LED (no penumbra in its own half).
7. **Aft cut-off:** a black aft screen or a cup edge. With a 10° allowance (≥50% at 112.5°, cut-off by 117.5°), d ≥ (e + w/2)/tan 10° ≈ 20 mm, which is easy.
8. **Thermal:** keep the red LEDs at Tj ≤ 60 °C. Leave lead length or copper on the anode for heat, and avoid a sealed black housing in sun. Red loses about 1%/°C.
9. **Regulatory:** check the build with a goniometric measurement (a lux meter at a known distance on a turntable). For US use, ABYC A-16/USCG-certified labelling is required on new boats from manufacturers. A home build is checked against 33 CFR 84 directly.

## 6. Verdict

- **Green: easily achievable.** At the minimum bin, 6 × OSG3DA56A1A at only 6–7 mA give more than 1.5 cd across the whole sector, even without vertical optics.
- **Red: marginal as an equal-current design.**
  - At 14.4 mA each, a credible straw-hat red gives 0.6–1.0 cd at the worst point. That fails or barely passes 0.9 cd, with no margin.
  - The 3–4 cd OptoSupply red rating is not physically credible.
- **Minimum change, within the 8 h / 1200 mAh budget:**
  1. Shift current to red: about 25 mA red and 6 mA green.
  2. Add a weak cylindrical vertical lens (gain about 1.4, sail-compatible) behind a clear PMMA cover.
  3. Use a long black centreline septum (or fin) for the 1–3° cut-off.

  Together these give **≥1.35 cd at the worst point** with min-bin parts for 144 mA from the cell (8.3 h). No extra LEDs or battery are needed.
- If the boat is power-only, a gain-3 lens alone would let red run at about 13 mA, giving about 11 h.
- **Blocking issues** are mechanical, not photometric:
  - the translucent tube must become a clear lens;
  - the forward screen needs about 65 mm of septum beyond the forward LEDs, or SMD emitters for the first 15°.

## Sources

- COLREGS Annex I and Rules 21/22: IMO COLREG (https://www.imo.org/en/About/Conventions/Pages/COLREG.aspx); USCG Navigation Rules handbook (https://www.navcen.uscg.gov/sites/default/files/pdf/navRules/navrules.pdf).
- US implementation of Annex I (same text):
  - colour: 33 CFR 84.13 (https://www.law.cornell.edu/cfr/text/33/84.13)
  - intensity: 84.14 (https://www.law.cornell.edu/cfr/text/33/84.14)
  - horizontal sectors: 84.15 (https://www.law.cornell.edu/cfr/text/33/84.15)
  - vertical sectors: 84.16 (https://www.law.cornell.edu/cfr/text/33/84.16)
- OptoSupply OSR5MA56A1A-OP datasheet: https://komplekt-a.ru/image/catalog/pdf/osr5ma56a1a-op.pdf
- Lucky Light LL-483VC1C-V4-1B datasheet: https://storage.sea.com.ua/tech_info/Lucky%20Light/LL-483VC1C-V4-1B.pdf
- OptoSupply OSG3DA56A1A datasheet: https://static.chipdip.ru/lib/289/DOC045289159.pdf (sibling part OSG3DA5PE1A: https://static.chipdip.ru/lib/506/DOC042506507.pdf)
- OptoSupply OSG5GP56A1A datasheet (rejected, 525 nm): https://doc.7-el.ru/o/osg5gp56a1a.pdf
- OptoSupply OS5RKE56C1A listing (only the listing was read; the PDF could not be read): https://dtsheet.com/doc/834139/optosupply-os5rke56c1a
- LCSC Paralight L-413IW-4mm (C2844741): https://lcsc.com/datasheet/lcsc_datasheet_2108142030_PARALIGHT-L-413IW-4mm_C2844741.pdf
- Kingbright WP483SRSGW: https://www.mouser.com/datasheet/2/216/WP483SRSGW-74409.pdf
- CIE colour-matching approximation: Wyman, Sloan and Shirley, "Simple Analytic Approximations to the CIE XYZ Color Matching Functions", JCGT 2(2), 2013.
- TPS61165 (200 mV FB reference; OVP figure taken from the design brief): https://www.ti.com/product/TPS61165

## Alternative: white translucent cylinder, resistor drive

Assumptions for this section, as set by the user:
- The enclosure is a white translucent (diffusing) cylinder.
- Green may sit slightly outside the Annex I colour box, so the brightest 520–530 nm straw hats are allowed.
- Each colour has 6 straw hats driven straight from the cell, one series resistor per LED, no boost converter.
- The sector, cut-off and vertical-spread rules are ignored. The only target is **≥0.9 cd abeam, outside the tube, at the end of the 8 h run**.
- Scripts: `calc/resistor.py` (discharge and resistor choice) and `calc/diffuser.py` (wall materials and light budget).

### A1. Parts and electrical model

| | Part | Flux basis | Vf model (V0 + 10 Ω·I) |
|---|---|---|---|
| Red | Lucky Light LL-483VC1C-V4-1B, 120° | 0.8 cd typ / 0.5 cd min at 20 mA, which is 2.5 / 1.56 lm. Flux taken as linear in current. | V0 1.8 V typ (2.0 V at 20 mA). Max-Vf bin: V0 2.2 V (2.4 V at 20 mA). |
| Green | OptoSupply OSG5GP56A1A, 520–530 nm, 100° | 10 lm typ / 9 lm min at 30 mA. Flux taken as ∝ I^0.85; InGaN is more efficient at low current. | V0 2.6 V typ (2.9 V at 30 mA). Max-Vf bin: V0 3.1 V (3.4 V at 30 mA). |

**Cell model**
- Generic Li-ion open-circuit-voltage curve: 4.20 V full, 3.72 V at 40%, 3.48 V at 10%, 3.00 V empty.
- 0.15 Ω internal resistance plus 30 mV for the switch and protection.
- Capacity 1.2 Ah.

### A2. Resistor drive: currents and discharge

The resistors were chosen so that red and green give equal flux at hour 8 with min-bin LEDs, while leaving at least 5% charge at 8 h.
- **Red: 94 Ω per LED.** Use 91 Ω (E24).
- **Green: 280 Ω per LED.** Use 270 Ω.

Green needs far less current than red because 525 nm InGaN gives about 4× the lumens per mA of a straw-hat red.

Typical LEDs over the run:

| Hour | V cell (loaded) | I red / LED | I green / LED | I cell | Red lm/side | Green lm/side |
|---|---|---|---|---|---|---|
| 0 | 4.14 | 22.5 mA | 5.3 mA | 167 mA | 16.9 | 13.8 |
| 4 | 3.72 | 18.4 | 3.8 | 134 | 13.8 | 10.5 |
| 8 | 3.42 | 15.6 | 2.8 | 111 | 11.7 | 8.1 |

- The run uses about 1.09 Ah, so 9% charge is left at 8 h.
- At hour 8, min-bin LEDs give 7.3 lm per side for both colours.
- At hour 8, min-bin LEDs that are also max-Vf give 6.4 lm red and 5.0 lm green.

**Resistor drive and discharge**
- Brightness follows the headroom (V_cell − Vf). Over 8 h, red current falls 31% (22.5 → 15.6 mA) and green current falls 47% (5.3 → 2.8 mA).
- The light is brightest when it is needed least, so **the design point is the end of discharge (≈3.4 V loaded)**, not 3.7 V.
- At 3.7 V the cell supplies about 500 mW, but only about 280 mW reaches the LEDs. That is roughly 56% efficiency, compared with 85% for the boost design, so about 44% is burnt in the resistors.
- It still works because a straw-hat LED at 3–20 mA needs little power, and the full 150 mA cell budget becomes LED current directly, with no voltage step-up.
- No regulator also means no current control. Iv varies with the Vf bin, with temperature (about −2 mV/°C on Vf), and with the cell's state of charge.

**Green headroom**
- 525 nm OSG5GP56A1A at 3–5 mA:
  - Vf is about 2.65 V typ and 3.1–3.15 V for the max bin.
  - At 3.42 V that leaves **0.75 V typ but only about 0.3 V for the max bin**, so the max-Vf bin runs at 1.8 mA and gives 31% less flux.
- A cyan part with Vf 3.1–3.6 V (e.g. OSG3DA56A1A, needed for in-box colour) would have 0–0.3 V of headroom at end of discharge:
  - typ bin: about 1–2 mA;
  - max bin: about zero, so it is effectively dark below about 3.6 V. That is roughly the last 30% of the charge.
- **Resistor drive is only workable for green if you buy a narrow, low Vf bin (≤3.0 V at 30 mA for the 525 nm part), or accept large dimming.** Cyan parts need a boost or charge pump.

### A3. Light at the inside wall and bare intensity

The LEDs face abeam from the board, about 21 mm from the wall (inner radius 28.5 mm, minus about 7 mm for the board and LED).

| | I per LED | 6 × I (bare, all abeam) | Wall illuminance at the spot |
|---|---|---|---|
| Red typ, hour 0 (22.5 mA) | 0.90 cd | 5.4 cd | 2040 lx |
| Red typ, hour 8 (15.6 mA) | 0.62 cd | 3.7 cd | 1420 lx |
| Green typ, hour 0 (5.3 mA) | 0.69 cd | 4.1 cd | 1560 lx |
| Green typ, hour 8 (2.8 mA) | 0.40 cd | 2.4 cd | 910 lx |

The bare LEDs would pass easily. The diffuser is what costs intensity.

### A4. What a diffusing tube does to on-axis candela

**Physics**
- A diffusing wall turns the narrow beams into a roughly Lambertian glow with luminance L. Seen from abeam, the lit half-cylinder has projected area 2R·H, so I = L·2R·H.
- If the exiting flux Φ_out leaves the half-cylinder (area πR·H) with uniform luminance, then L = Φ_out / (π·πR·H).
- Therefore **I_abeam = (2/π²)·Φ_out ≈ 0.20·Φ_out**, and I_dead-ahead ≈ 0.10·Φ_out.
- **R and H cancel out.** For a given flux, tube diameter and lit length do not change the candela. They only set the luminance and its uniformity.

**Effect of the diffuser grade**
- If the light leaves concentrated at the abeam point (a weak diffuser, LEDs aimed abeam), the geometry factor rises towards 1/π ≈ 0.32.
- Assumed geometry factor G: **0.20** for dense opal, **0.25** for medium grades such as Satinice WH10, **0.30** for weak "DF" diffusers.
- Compared with the bare beam, the abeam intensity becomes G·T_eff·(Φ/I0). For a 120° LED, Φ/I0 ≈ π:
  - weak diffuser: about 0.8× bare;
  - medium: about 0.7×;
  - dense opal: about 0.4×.
- **This is the trade-off: denser diffusion gives a more even glow but lower candela, and lower wall transmission compounds the loss.**

**Recycling**
- Light reflected by the wall is partly recycled by the backing behind the LEDs: **T_eff = T / (1 − ρ_wall·ρ_backing)**, with ρ_wall = 1 − T − 0.02 absorption.
- Typical backing reflectance ρ_b:
  - green solder mask: about 0.1–0.3, worth taking as 0;
  - white mask with parts: about 0.6;
  - white reflector film or white-painted septum: about 0.85.

**Required luminance** (abeam, R = 28.5 mm)

| Lit height H | For 0.9 cd | For 1.35 cd |
|---|---|---|
| 60 mm | 263 cd/m² | 395 cd/m² |
| 100 mm | 158 cd/m² | 237 cd/m² |
| 115 mm | 137 cd/m² | 206 cd/m² |

### A5. Wall materials: transmission against thickness

Method:
- Kubelka–Munk with no absorption plus 8% Fresnel loss: T(t) = 0.92 / (1 + S·t).
- Each material's S was fitted to one published point (marked †). HDPE and LDPE figures are **estimates**: I found no published data. Measure them.
- Brackets give T_eff for ρ_b = 0 / 0.6 / 0.85.

| Material / grade | 1 mm | 2 mm | 3 mm | Diffusion | Notes |
|---|---|---|---|---|---|
| PMMA Satinice 0D010 DF (weak) | 0.88 (0.88/0.94/0.96) | 0.85 (0.85/0.92/0.96) | 0.82† (0.82/0.91/0.95) | Weak: LED hot spots visible | UV-stable, no yellowing. Brittle. |
| PMMA Satinice WH10 DC (white, good hiding) | 0.83 (0.83/0.91/0.95) | 0.76 (0.76/0.88/0.93) | 0.70† (0.70/0.84/0.92) | Medium, near-uniform | **Recommended balance** |
| PMMA WH02 / standard opal (dense) | 0.67 (0.67/0.83/0.91) | 0.53 (0.53/0.73/0.86) | 0.44† (0.44/0.65/0.81) | Full hiding | Too lossy beyond 1–1.5 mm |
| PC Makrolon DQ high-T (~85% @ 2 mm†) | 0.88 | 0.85 | 0.82 | Weak (half-angle about 19°) | Tough. UV-stabilised grades still yellow slowly. |
| PC Makrolon DQ mid (~65% @ 2 mm†) | 0.76 (0.76/0.88/0.94) | 0.65 (0.65/0.81/0.90) | 0.57 (0.57/0.75/0.87) | Medium (about 43°) | Grade-to-value mapping from the datasheet is uncertain |
| PC Makrolon DQ dense (~57% @ 2 mm†) | 0.70 | 0.57 (0.57/0.76/0.87) | 0.48 | Dense (about 56°) | |
| HDPE natural, milky (est. ~50% @ 1.5 mm) | 0.59 (0.59/0.77/0.88) | 0.43 (0.43/0.65/0.81) | 0.34 | Dense, uneven | Thickness-sensitive. Chalks in UV unless stabilised. Hard to bond or seal. |
| LDPE natural (est. ~80% @ 1 mm) | 0.80 | 0.71 (0.71/0.85/0.92) | 0.63 | Weak, hazy | Soft, creeps, UV-degrades. Not a lens material. |
| White-pigmented (TiO₂) HDPE or PP | < 0.1 at 2 mm | | | Opaque | **Do not use** |

**Maximum wall thickness**

| Material | For T_eff ≥ 0.8 (needed below) | For T_eff ≥ 0.9 |
|---|---|---|
| WH10-type PMMA | > 10 mm with any backing | 4 mm (ρ_b 0.6) |
| 0D010 DF / DQ high-T | Any practical thickness | Any practical thickness |
| WH02 / dense opal | 3.3 mm (ρ_b 0.85); ≈1.5 mm (ρ_b 0.6) | 1.2 mm (ρ_b 0.85) |
| DQ mid | 5.7 mm (ρ_b 0.85) | 2.1 mm (ρ_b 0.85) |
| DQ dense | 3.9 mm (ρ_b 0.85) | 1.4 mm (ρ_b 0.85) |
| HDPE (est.) | 2.1 mm (ρ_b 0.85); ≈1 mm (ρ_b 0.6) | 0.8 mm (ρ_b 0.85) |

### A6. Light budget at hour 8 (end of run)

Factors applied:
- **Temperature:** red × 0.85, green × 0.97.
- **Maintenance factor:** 0.85 for salt film and ageing.
- **End caps:** × 0.92, with white reflective caps.

Abeam cd per side:

| Wall | ρ_b | Red typ | Red min | Red min, max Vf | Green typ | Green min | Green min, max Vf |
|---|---|---|---|---|---|---|---|
| WH10-type 2 mm, G 0.25 | 0 | 1.48 | 0.92 | 0.81 ✗ | 1.17 | 1.05 | 0.72 ✗ |
| WH10-type 2 mm, G 0.25 | 0.6 | 1.70 | 1.06 | 0.94 | 1.34 | 1.21 | 0.83 ✗ |
| WH10-type 2 mm, G 0.25 | 0.85 | **1.82** | **1.14** | **1.00** | **1.43** | **1.29** | 0.88 (≈) |
| 0D010 DF / DQ high-T 2 mm, G 0.30 | 0.85 | 2.23 | 1.39 | 1.23 | 1.76 | 1.58 | 1.08 |
| Dense opal (WH02) 3 mm, G 0.20 | 0.85 | 1.28 | 0.80 ✗ | 0.71 ✗ | 1.01 | 0.91 | 0.62 ✗ |
| HDPE natural 2 mm (est.), G 0.20 | 0.6 | 1.02 | 0.64 ✗ | 0.56 ✗ | 0.80 ✗ | 0.72 ✗ | 0.49 ✗ |

**T_eff needed for 0.9 cd at hour 8:**

| LED | Uniform glow (G 0.20) | Medium diffuser (G 0.25) |
|---|---|---|
| Red typ | 0.57 | ≈0.46 |
| Red min | 0.91 | ≈0.73 |
| Green min | 0.81 | ≈0.65 |

### A7. Enclosure requirements (white translucent cylinder, resistor drive)

1. **Material and grade:** a medium-diffusion PMMA such as Röhm Plexiglas Satinice WH10 DC (≈70% at 3 mm), or an equivalent UV-stabilised PC diffuser with about 65–75% transmission at 2 mm (Makrolon DQ mid-range).
   - PMMA is preferred for no yellowing.
   - Use PC only if impact matters. With PC, expect a slow yellowing (ΔYI) that cuts 525 nm transmission by a few percent per year of sun and pulls green further yellow.
   - Avoid dense opal (WH02-type) and natural HDPE unless the wall is ≤1–1.5 mm.
   - Avoid pigmented white HDPE/PP.
   - PE grades also chalk and embrittle in UV and are hard to seal; they are not recommended for a marine light.
2. **Wall thickness:** 2 mm (≤3 mm for WH10-type PMMA or high-T PC; ≤1.5 mm for dense opal or HDPE).
3. **Transmission:** wall total transmission **T ≥ 0.70** (luminous, D65, DIN 5036 / ASTM D1003 total). Combined with the white backing, **T_eff ≥ 0.85**.
4. **Backing:** a **white reflective backing on both faces of the septum/board**, ρ ≥ 0.85 (white reflector film or white paint over the board, with the LEDs poking through). It must be **opaque**: FR-4 alone passes light, so use a copper pour or a film. Also fit white reflective end caps. Together these add 15–25%.
5. **Tube diameter and lit length:** intensity does not depend on these (A4), so keep the existing **Ø 57 mm (R 28.5)**.
   - Use a **lit height of 90–110 mm per side**: 6 LEDs in a column at about 16–18 mm pitch, which is about 0.8× the 21 mm LED-to-wall distance. This gives near-uniform luminance with a WH10-type wall. It fits the 115 mm inner length.
   - Required luminance is about 160–240 cd/m² (A4).
   - A wider tube only lowers luminance and hot spots.
6. **LED aim:** aim all six abeam, perpendicular to the board. A weak or medium diffuser then keeps some directionality (G 0.25–0.30 instead of 0.20), which is free candela.
7. **Colour:**
   - Clear-white PMMA diffusers are essentially neutral (scattering shifts xy by < 0.005), so the 520–530 nm green stays as it is: just outside the Annex I box, as accepted.
   - PC or PE that yellows absorbs more at 525 nm than at 625 nm, so green dims and shifts towards yellow over time.
   - The diffusing wall pipes light a few millimetres sideways. Expect red/green mixing at the bow and stern seams unless the septum passes through the wall or a black stripe is added. The angle rules are ignored here, but the colour at the seam will still be visible.
8. **LED bins and resistors**
   - Red: Iv bin ≥ 0.8 cd at 20 mA. The 0.5 cd minimum only passes with ρ_b 0.85 and no margin.
   - Green: Vf bin ≤ 3.0 V at 30 mA.
   - Resistors: 91 Ω (red) and 270 Ω (green), 1%, ≥ 0.1 W.
9. **Seal and maintenance:** IP67 seal. Clean salt off the wall. The 0.85 maintenance factor assumes a light salt film.

**Verdict for this alternative:** feasible within 1200 mAh / 8 h. The design is:
- a 2 mm WH10-type PMMA (or 65–75% PC) cylinder, Ø 57 mm, 100 mm lit height;
- a white opaque reflective septum and white end caps;
- red bin ≥ 0.8 cd and a low-Vf green bin;
- 91 Ω / 270 Ω resistors.

It gives **1.4–1.8 cd at hour 8**. With min-bin red it gives 1.1 cd, which is about 25% margin. Dense opal or HDPE walls, a dark board, or max-Vf green bins drop below 0.9 cd by the end of discharge.

Sources added for this section:
- Röhm Plexiglas Satinice technical data, transmission at 3 mm per DIN 5036 (0D010 DF 82–83%, WH10 DC 70%, WH02 44%): https://www.zenit.cz/public/media/Plasty/Zenit_Technicky_List_Plasty_Plexiglas_Satinice_AJ.pdf and https://www.zenit.cz/public/media/Plasty/Zenit_Technicky_List_Plasty_Plexiglas_Satinice_DF_AJ.pdf
- ACRYLITE Satinice technical information: https://www.tapplastics.com/image/catalog/ACRYLITE-Satinice-Technical-Information.pdf
- Covestro Makrolon DQ diffuser grades (2 mm transmission and half-angle): https://solutions.covestro.com/-/media/covestro/solution-center/brands/downloads/imported/1585569908.pdf
- OptoSupply OSG5GP56A1A (10 lm / 3.0 cd at 30 mA, 520–530 nm): https://doc.7-el.ru/o/osg5gp56a1a.pdf
- HDPE and LDPE: no published optical data found. The values here are estimates and should be measured on a sample.

## Model: Rowkraft beacon bow light enclosure

Goal: a realistic model of the RowKraft KraftLight Beacon bow light, assuming it meets 1 nm (0.9 cd) as built. LEDs and driver are modelled only as far as the enclosure needs. The sector and cut-off rules are ignored except where §R4 notes what the product appears to do. Model: `calc/rowkraft.py`; the tables below come from `calc/rowkraft_cases.py`.

**Updated 2026-12-09** with the board photos in `rowkraft_nav_board_2026-12-09.md` (§9 there): the cell is 1000 mAh, the board and tube are larger, and the clip fin is part of the enclosure. Our boards are drop-in replacements for RowKraft's, so the model now uses the same tube as `common/optics/sidelight_cylinder_model.py` (ID 57 mm, inner length 115 mm). `calc/rowkraft_cases.py` also prints the first estimate (ID 49 mm, 1200 mAh) and the photo-only correction (ID 52 mm) for comparison. The main change: with typical red LEDs, the light now falls just short of 0.9 cd abeam at the end of the run (0.83 cd at T = 0.6), where the first estimate gave 1.08 cd.

### R1. What is known (facts, with sources)

| Item | Finding | Source |
|---|---|---|
| Product | KraftLight Beacon™, RowKraft Products LLC, hand-assembled in Ann Arbor, MI. Sold as a bow light (red/green) and a stern light (white). | https://rowkraft.com/the-kraftlight-beacon/ , https://rowkraft.com/ |
| LEDs | "12 super bright LED's". The board photo shows clear-dome through-hole LEDs about 5 mm across, low-profile (straw-hat style). Six domes on the visible face sit in **two rows of 3 along the board's long axis**, each row about 9 mm in from a long edge. Next to each dome is a pair of pads holding the leads of an LED on the other face, so there are **6 per face**. | Product page; board photo https://rowkraft.com/wp-content/uploads/image.png (on https://rowkraft.com/shop/beacon-replacement-parts/) |
| Board | **White solder-mask PCB**, silkscreen "RowKraft LLC Beacon (c)2012". The board is the red/green septum, with LEDs on both faces. Through-hole resistors are labelled **"Red" (one) and "Green" (one)**, plus two more near an SOT-23 part (charger), and an "On: Charging / Off: Complete" indicator. | Board photo |
| Enclosure | **Milky white translucent screw-cap cylinder** (jar or vial style), white ribbed screw lid with a gasket. Floats when the cap is closed. The board runs on a diameter, fully inside the tube. The bow-number-clip blade is a fin moulded on the closed end of the enclosure (sold alone as the "enclosure base"). The shop page calls the shell "polyurethane". | Product photos https://rowkraft.com/wp-content/uploads/beacon-e1665629523855.png , https://rowkraft.com/wp-content/uploads/Team-Set-8.30.22-1024x768.jpg ; FAQ https://rowkraft.com/support/ |
| Lit appearance | Three soft hot spots per face along the axis, roughly 19 mm apart. The bow photo also shows the **red half glowing as a stripe when viewed from the green side**. | Product photos |
| Battery and runtime | Rechargeable over USB (socket on the board). "At least 8 hours" per charge. The pages do not state the capacity. The parts photo shows a **LiPo pouch labelled "603450 3.7V 1000mAh"**. Our earlier report (`designs/preliminary/report/section.md`, "Brightness compared with the RowKraft beacon") recorded 1200 mAh, which was wrong or refers to an older build. | Product page, FAQ |
| Visibility claim | "Visible from 1 mile away, the minimum distance required by the U.S. Coast Guard". No COLREGS, USCG-certification or ABYC test claim. "Mile" is not specified as nautical. | Product page |
| Weight, price | "Just over 4 ounces". Replacement-parts carton 3 × 3 × 3 in. Comparison guide: 4 oz, $95, "Visible Up to 1 Mile". | Product page; https://cdn.shopify.com/s/files/1/0003/9957/3051/files/Rowing-Shell-Bow-and-Stern-Light-Comparison-Guide-013123.pdf |

### R2. Estimates (from photos and physics, not published)

**Size**
- In the product photo the body is 179 px wide, 277 px tall below the lid, and the lid is 223 px wide.
- First estimate, scaled from the LED dome (≈ 5 mm): board about 90 × 50 mm, body OD ≈ 52 mm, ID ≈ 49 mm, lit height 75–78 mm, lid OD ≈ 64 mm.
- **Corrected** from the legible 603450 cell in the board photos: the board is about 50–54 × 95–104 mm (±10%). The tube ID must be at least the board width, so about 50–55 mm.
- **Measured:** a real RowKraft board is 55 × 109 mm (each rounded down to the whole mm), the outline our drop-in boards use. The photo estimates above were about 5–10% small.
- **Used in the model:** the tube must be at least 55–56 mm inside, so it is taken as the one our own model uses, **ID 57 mm (R 28.5 mm), inner length 115 mm**. The tube itself has not been measured.
- **Updated 2026-12-12:** the tube measures 56.3 ± 0.25 mm inside (`tube_measurements_2026-12-12.md`), and `rowkraft_cases.py` geometry d uses it. Every figure in R3 moves by 0.01 cd or less (end of run, red abeam at T = 0.6: 0.82 cd against 0.83), so the tables below are left as computed for 57 mm.
- Uncertainty is about ±15%.

**LED layout**
- Two columns of 3 per face, about 6 mm in from each long edge: ±19 mm and 20–26 mm pitch on the photo scale, which becomes **±21 mm and 25 mm pitch** on the measured 55 × 109 mm board (used in the model; first estimate ±16 mm, 19 mm).
- Each LED faces abeam (perpendicular to the board). The outer columns sit close to the wall, a few mm from the dome.

**Wall material**
- Probably natural (unpigmented) PP or HDPE, as used for screw-cap specimen jars. Typical wall is 1.0–1.5 mm.
- Estimated total transmission is **0.5–0.75** (natural PP is clearer than HDPE). No published data was found.

**Drive**
- Resistor drive straight from the cell, **6 LEDs in parallel on one resistor per colour** (one resistor labelled "Red" and one "Green", no driver parts; see the board report).
- With 1000 mAh over 8 h, the average draw is about 120 mA, about 10 mA per LED. The first estimate's currents (1200 mAh) are scaled by 0.8: red about 16.5 mA on a full charge, 13 mA at 3.7 V and about 9.6 mA at the end; green 525 nm about 6 mA, 2.6 mA at the end.

**Green colour:** most likely a 520–530 nm part (outside the COLREGS box, as already noted).

### R3. Model and light budget

**Model**
- Six LEDs per side, each with a 110° cosᵐ beam, placed as in R2 inside a 57 mm ID half-tube 115 mm long.
- Inverse-square irradiance on the wall is computed point by point. The wall re-emits as a Lambertian surface: exit luminance L = T·E/π.
- Recycling adds back light reflected by the wall (ρ = 1 − T − 0.03) via the white PCB (ρ_b) and the white lid.
- Intensity is the sum of L·cosθ·dA over the visible lit half-tube.
- Result: 97% of the LED flux lands on the side wall. The abeam intensity is about **0.21 cd per lumen leaving the wall**, close to the uniform-glow value of 2/π² = 0.20.

**Intensity per side, per cd of LED on-axis intensity I0** (ρ_b = 0.65, white mask with parts):

| Wall T | Dead ahead 0° | 45° | Abeam 90° | 112.5° | I0 per LED for 0.9 cd abeam | I0 for 0.9 cd dead ahead |
|---|---|---|---|---|---|---|
| 0.40 | 1.03 | 1.70 | 2.02 | 1.91 | 0.45 cd | 0.87 cd |
| 0.50 | 1.17 | 1.93 | 2.30 | 2.17 | 0.39 | 0.77 |
| **0.60** | **1.30** | **2.13** | **2.54** | **2.39** | **0.35** | **0.69** |
| 0.70 | 1.42 | 2.31 | 2.76 | 2.59 | 0.33 | 0.64 |
| 0.80 | 1.52 | 2.48 | 2.96 | 2.78 | 0.30 | 0.59 |

Against the first estimate (ID 49 mm, columns ±16 mm), abeam is about 4% lower and dead ahead about 8% higher, because the outer LEDs sit nearer the wall. The tube size itself matters little: the 52 mm tube of the photo-only correction gives abeam within 2%.

The backing matters: with a non-reflective board (ρ_b = 0), the abeam factor drops about 20–35%. For example, at T = 0.6 it falls from 2.54 to about 2.01.

**Light budget, most plausible case.** Red at the end of the 8 h run, typical straw-hat grade, T = 0.60, ρ_b = 0.65:

| Step | Value |
|---|---|
| LED on-axis intensity, 0.8 cd at 20 mA, scaled to 9.6 mA | 0.38 cd |
| × temperature (red, warm enclosure) 0.85 | **I0 = 0.33 cd** per LED |
| Flux of 6 LEDs (2π·I0/(m+1), m = 1.27) | 5.5 lm |
| Reaching the side wall (97%) | 5.3 lm |
| Leaving the wall: T = 0.60 direct, plus recycling via the white PCB and lid | ≈ 4.0 lm (effective transmission ≈ 0.76 of the wall flux) |
| × abeam geometry factor ≈ 0.21 cd/lm | **≈ 0.83 cd abeam, just under 0.9 cd** |
| Luminance of the lit half-tube (I / (2R·H) = 0.83 / (0.057 × 0.115)) | ≈ 130 cd/m² |

With the first estimate (1200 mAh, 12 mA at the end, ID 49 mm) this budget gave 1.08 cd.

**Other cases at T = 0.5 / 0.6 / 0.7 (abeam, per side)**

| Case | I0 | Abeam at T 0.5 / 0.6 / 0.7 | Dead ahead at T 0.6 |
|---|---|---|---|
| Red, start of run (16.5 mA) | 0.56 cd | 1.29 / 1.42 / 1.55 cd | 0.73 cd |
| Red at 3.7 V (13.2 mA) | 0.45 cd | 1.03 / 1.14 / 1.24 cd | 0.58 cd |
| Red end of run, typical (9.6 mA) | 0.33 cd | 0.75 / 0.83 / 0.90 cd ✗ | 0.42 cd |
| Red end of run, low grade (0.5 cd at 20 mA) | 0.20 cd | 0.47 / 0.52 / 0.56 cd ✗ | |
| Green 525 nm (2 cd at 20 mA typ), 6.0 mA | 0.70 cd | 1.60 / 1.77 / 1.92 cd | 0.91 cd |
| Green 525 nm, end of run (2.6 mA) | 0.35 cd | 0.80 / 0.88 / 0.96 cd | 0.45 cd |

**Range of enclosure properties consistent with 0.9 cd abeam (typical LEDs):**
- At the end of the run (I0 = 0.33 cd), **T ≥ about 0.70** with the white PCB (ρ_b ≈ 0.65). With a non-reflective board no plausible wall reaches it.
- Through mid-run (3.7 V, I0 = 0.45 cd), T ≥ 0.40 is enough with the white board.
- With low-grade red LEDs, no wall reaches 0.9 cd at the end of the run (T = 0.8 gives about 0.59 cd).
- A statute mile (0.869 nm) needs only 0.63 cd (Annex I formula). That needs I0 ≥ 0.25 cd at T = 0.6, which typical LEDs meet for the whole run.

### R4. What the real product appears to do with angles

These are noted only, not used in the model.

- **Strongest light is abeam.** With the two-column layout, intensity is highest abeam. Dead ahead is about 0.5× abeam, so at the end of the run red is about 0.4 cd dead ahead. The "1 mile" claim is therefore most plausible **abeam, early in the charge, or in statute miles**.
- **No forward cut-off.** The bow photo shows the red half visible from the green side, as A4 predicts for a diffusing tube. The clip fin is moulded on the enclosure's closed end; there is no forward fin.
- **Vertical spread.** The light is effectively unscreened vertically (a Lambertian glow), so the sailing-vessel ±25° rule would be met trivially.

### R5. Enclosure properties the product must have (most plausible set)

| Property | Value (most plausible) | Range consistent with 0.9 cd abeam |
|---|---|---|
| Material and grade | Natural (unpigmented) PP or HDPE screw-cap jar, milky translucent, not TiO₂-pigmented | Any unpigmented PP/HDPE/PE or a light opal grade. A pigmented white wall (T < 0.2) cannot work. |
| Wall thickness | 1.0–1.5 mm | Thinner is better: T ≥ 0.70 needs a thin, lightly diffusing wall; natural HDPE at 1.5 mm (T ≈ 0.5, §A5 estimate) is not enough |
| Total transmission (diffuse) | 0.55–0.65 | ≥ about 0.70 for 0.9 cd at the end of the run; ≥ 0.40 through mid-run (white board) |
| Diffusion | Strong (hot spots blurred but visible) | Any. Lighter diffusion raises abeam intensity slightly. |
| Diameter | ID 57 mm assumed (must be ≥ 55–56 mm, the measured board width); measured 56.3 mm on 2026-12-12 | Does not set intensity (§A4). Sets luminance (≈ 130 cd/m² at the end of the run) and uniformity. |
| Length | 115 mm inside assumed (6 LEDs per face as 2 × 3 at about 25 mm pitch) | Same: does not set intensity |
| Interior | White solder-mask PCB as the septum (ρ ≈ 0.6–0.8), white lid | A white board adds about 20–35%. Needed if T < 0.55. |
| LED on-axis intensity at end of run | ≥ 0.35 cd per LED at T = 0.6; the 0.8 cd at 20 mA grade gives about 0.33 cd at 9.6 mA | 0.30–0.45 cd for T 0.8–0.4 |

### R6. What to measure on a real unit

Superseded by [`enclosure_test_plan.md`](enclosure_test_plan.md), which adds the tube measurements and a record sheet. Kept here as first written.

1. **Wall thickness:** callipers at the open rim and on an offcut from the closed end (cylinder wall).
2. **Wall transmission:** with the board out of the tube, set a phone lux meter about 50 mm from one lit face and read E_bare. Slide the tube back on and read E_tube at the same spot, with the sensor against the outside wall. E_tube / E_bare (≈ T × recycling) should come out at 0.5–0.8. For the bare wall, hold an offcut flat over the sensor under a steady lamp: T = E_with / E_without.
3. **Intensity:** in a dark room, measure illuminance at d = 0.5 m (at least 10× the tube diameter) abeam, at 45° and dead ahead. I = E·d²: 0.9 cd at 0.5 m is 3.6 lx. Repeat at full charge and after 7–8 h.
   - Phone sensors read low-level red and green poorly. Check the meter against a known source, or use a cheap calibrated lux meter.
4. **LED current:** measure the voltage across the "Red" and "Green" resistors and read their values (bands or a meter): I = V/R. Also measure cell current in series at full and low charge. This confirms the parallel-on-one-resistor hypothesis.
5. **LED type:** measure dome diameter and height, read the green dominant wavelength with a phone spectrometer app or a diffraction grating, and measure Vf at the operating current.
6. **Board reflectance:** compare a white-paper reference against the PCB under the same light with the phone camera locked. It should be 0.6–0.8 for white mask.
7. **Battery:** the label reads 1000 mAh (603450). Time a full run to the point where the light visibly dims.
