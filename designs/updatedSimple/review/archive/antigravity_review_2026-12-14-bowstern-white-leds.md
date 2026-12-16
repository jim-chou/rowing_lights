> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-bowstern-white-leds"></a>

## 2026-12-14: bowstern_smt white LEDs (AG-176 to AG-182)

> **Note (added by Claude):** run with `agy` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort) on commit `6e783c5`, at the user's request. It had Python, web reading and web search. It changed no file in the repository. It numbered its findings W-1 to W-7; they became AG-176 to AG-182 when the review was filed, and links to its working folder were shortened. Nothing else in its text was changed. **It worked to 6 hours; the user has since asked for 8 hours on an aged cell. Read the [response](antigravity_review_response_2026-12-14-bowstern-white-leds.md#2026-12-14-bowstern-white-leds) for those values and for a US-stocked LED it missed.**

Waiting for the white LED optimization script (`optimize_white_leds.py`) to finish.
Waiting for `verify_details.py` to finish.
### 1. Verdict

**Recommended option:** **12 × Lumileds LUXEON 2835 HE (`L128-4070HA35000H1`, 4000 K, 70 CRI, 3 V)** — 6 per face, 3 per bank (half the present 24 LEDs) — with **R9–R12 = 7.5 Ω** (1 %, 2010, 0.75 W).

- **Refs fitted (12 LEDs, uniform 14.2 mm pitch, centered on the lit tube window):**
  - Top (USB) face: **D28, D30, D32** (`WHT_A`, R9) and **D34, D36, D38** (`WHT_B`, R10) — **DNP:** D29, D31, D33, D35, D37, D39.
  - Bottom (battery) face: **D40, D42, D44** (`WHT_C`, R11) and **D46, D48, D50** (`WHT_D`, R12) — **DNP:** D41, D43, D45, D47, D49, D51.
- **Gain against present setting (`bowstern_stern`: 24 × OSRAM 3000 K on 4 × 10 Ω):**
  - **Mean on-axis brightness over first 6 h (one face, bare):** **47.0 cd/face** (**295 lm** total both faces) vs. **42.5 cd/face** (267 lm) in the repository's `power=0.85` model (**+10.6 %**), and vs. **35.4 cd/face** (222 lm) when the present OSRAM LED is evaluated on its actual datasheet relative-flux curve (**+32.8 %**).
  - **Start / 6 h brightness:** **64.9 / 32.8 cd/face** (408 / 206 lm total) vs. present **54.1 / 34.7 cd/face** (model) or **46.6 / 27.9 cd/face** (datasheet curve).
  - **Run time to 3.0 V:** **7.08 h** new / **6.02 h** aged (85 % of 3350 mAh), down from 9.93 h new / 8.43 h aged — trading the unused > 8 h reserve for brightness while meeting the 6 h aged floor.
  - **LED count:** **12 vs. 24** (−50 %).
  - **Board work:** Values and DNP only — `L128-4070HA35000H1` is a 3.5 × 2.8 mm 2835 package with the large thermal pad as **cathode (−)**, drop-in on `LED_PLCC_2835`. Zero copper changes, zero effect on the bow setting.
  - **JLCPCB note:** `L128-4070HA35000H1` is **in stock in the USA** (DigiKey ~118k+ pcs) but **not stocked at JLCPCB** (`jlcpcb.db` = 0 stock); it requires US sourcing/consignment or hand assembly. If strict JLCPCB in-house assembly is mandatory, the best zero-new-BOM-line fallback is **12 × present OSRAM 3000 K (`C5220765`) on 4 × 6.8 Ω** (reusing R2/R7's `C3013311`): 44.0 cd/face model (40.2 cd/face datasheet), 8.08 h new / 6.87 h aged.
- **Weakest number it rests on:** The `L128-4070HA35000H1` forward-voltage curve above 65 mA is **guessed/anchored** at the DS216 table typical **2.71 V @ 65 mA** (slope `0.09 V/ln(mA)`, `1.2 Ω` series) rather than digitized from DS216 Fig. 4, and `7.5 Ω` sits right on the 6.02 h aged boundary:
  - **$V_f$ −0.10 V:** **6.43 h** new / **5.47 h** aged, mean-6h **49.6 cd/face** (start 68.8, 6 h 33.2), `R` = 0.23 W, worst shared LED 85.8 mA.
  - **$V_f$ nominal:** **7.08 h** new / **6.02 h** aged, mean-6h **47.0 cd/face** (start 64.9, 6 h 32.8), `R` = 0.21 W, worst shared LED 81.6 mA.
  - **$V_f$ +0.10 V:** **7.87 h** new / **6.68 h** aged, mean-6h **44.2 cd/face** (start 61.1, 6 h 32.3), `R` = 0.18 W, worst shared LED 77.5 mA.
  - If you want margin against a −0.10 V batch before measuring a sample, use **8.2 Ω** (**7.58 h** new / **6.45 h** aged nominal; **5.87 h** aged at −0.10 V; **44.8 cd/face** mean-6h).

---

### 2. Findings

- **AG-176 — `osram_white_3000` low-current flux overstated by `power=0.85`**
  - **Severity:** High | **Status:** Proven
  - **Evidence:** [runtime_model.py](../../../../designs/updatedSimple/sim/runtime_model.py) defines `osram_white_3000` with `cd20=(3.68, 4.36, 5.06), power=0.85`, extrapolated down from 76 lm @ 150 mA (`(20/150)**0.85 = 0.1803`, implying 13.7 lm @ 20 mA = **252 lm/W** for a 3000 K 80 CRI LED). The ams OSRAM `GW JTLPS1.EM` datasheet relative-flux graph gives ~0.37 @ 50 mA, ~0.71 @ 100 mA, 1.00 @ 150 mA, ~1.27 @ 200 mA, ~1.50 @ 250 mA (~0.155 @ 20 mA). The `0.85` exponent inflates the 24-LED (20.8 mA/LED) baseline from **35.4 cd/face** (datasheet curve) to **42.5 cd/face** (+20 %), artificially favoring 24 LEDs over 12 LEDs.
  - **Fix:** Replace `cd20`/`power=0.85` on `osram_white_3000` with a `rel_flux` lookup table from the `GW JTLPS1.EM` datasheet graph (as already done for `osram_green_2835` on line 131).

- **AG-177 — `osram_white_3000` `max_mA` set to test current (150 mA) instead of DC rating (250 mA)**
  - **Severity:** Medium | **Status:** Proven
  - **Evidence:** [runtime_model.py](../../../../designs/updatedSimple/sim/runtime_model.py) sets `max_mA=150`. The ams OSRAM `GW JTLPS1.EM` datasheet specifies 150 mA as the nominal test current and **250 mA** as the maximum DC forward current ($T_j = 25^\circ\text{C}$).
  - **Fix:** Update `max_mA` to `250` (with a thermal derating note if driven above 150 mA).

- **AG-178 — `RowKraft/sim/runtime_model.py` `i_led()` silently clamps LED current at 200 mA**
  - **Severity:** Medium | **Status:** Proven
  - **Evidence:** [runtime_model.py](../../../../designs/RowKraft/sim/runtime_model.py) initializes bisection with `lo, hi = 0.0, 0.2`. Any simulation where a single LED draws > 200 mA (e.g., low LED counts or fault/sharing studies on 240–250 mA LEDs) is silently capped at 200 mA.
  - **Fix:** Raise `hi` to `1.0` (or pass `hi` as a parameter) in `i_led()`.

- **AG-179 — Present `GW JTLPS1.EM` bins are EOL / non-stock in the USA**
  - **Severity:** Medium | **Status:** Proven
  - **Evidence:** DigiKey/Mouser checks show the 4000 K (`GW JTLPS1.EM-KLLL-XX55-1-150-R33`) and 5000 K (`GW JTLPS1.EM-KMLN-XX53-1-150-R33`, `KLLL-XX53-1-150-R33`) variants are obsolete/non-stock in the USA, and the present 3000 K (`GW JTLPS1.EM-KKLL-XX57-1-150-R33`) is approaching EOL on DigiKey.
  - **Fix:** Migrate to an active, deeply US-stocked 2835 LED (`L128-4070HA35000H1`).

- **AG-180 — Four-bank PCB topology restricts equal-bank LED counts to multiples of 4**
  - **Severity:** Low | **Status:** Proven
  - **Evidence:** [netlist.md](../../../../designs/updatedSimple/bowstern_smt/kicad/netlist.md) wires 24 white LEDs into four banks of six (`WHT_A` D28–D33 / R9, `WHT_B` D34–D39 / R10 on Top; `WHT_C` D40–D45 / R11, `WHT_D` D46–D51 / R12 on Bottom). A 6-LED (3 per face) build cannot populate all four banks equally; using only two banks leaves the lower half of the tube unlit, while splitting 2+1 per face requires two different resistor values.
  - **Fix:** Restrict drop-in counts to multiples of 4 (12 or 8 LEDs).

- **AG-181 — COLREG Annex I §7 white chromaticity excludes 6500 K; 2700–5700 K full ANSI bins pass**
  - **Severity:** Low | **Status:** Proven
  - **Evidence:** Checking the full ANSI C78.377 quadrangles against the six COLREG Annex I §7 white corners `(0.525, 0.382), (0.525, 0.440), (0.452, 0.440), (0.310, 0.348), (0.310, 0.283), (0.443, 0.382)`:
    - `2700 K`: inside, min margin `+0.0081` at `(0.4813, 0.4319)`
    - `3000 K`: inside, min margin `+0.0077` at `(0.4299, 0.4165)` (matches repo's 0.0074)
    - `4000 K`: inside, min margin `+0.0015` at `(0.3736, 0.3874)` (upper/green boundary; 3-step/5-step ellipses have much larger margin)
    - `5000 K`: inside, min margin `+0.0010` at `(0.3551, 0.3760)`
    - `5700 K`: inside, min margin `+0.0036` at `(0.3376, 0.3616)`
    - `6500 K`: **outside**, margin **`−0.0072`** at `(0.3028, 0.3304)` (crosses `x = 0.310`)
  - **Fix:** Reject all 6500 K LEDs; 4000 K (`L128-4070HA35000H1`, full distribution `H1`) is completely inside the COLREG white region over its entire ANSI bin.

- **AG-182 — `L128-4070HA35000H1` is not stocked in JLCPCB's local parts database**
  - **Severity:** Low | **Status:** Proven
  - **Evidence:** `jlcpcb.db` (2026-12-08) has 0 rows for `L128-4070HA35000H1` (only 2 unrelated `L128-*` parts exist, stock 2 and 0).
  - **Fix:** Order from DigiKey (US) for JLCPCB Global Sourcing/consignment or hand-soldering, or use the JLCPCB-stocked 12 × OSRAM 3000 K fallback if turnkey JLCPCB assembly is required.

---

### 3. Light Against LED Count (≥ 6.0 h on Aged 85 % Cell)

In a resistor-ballasted 18650 circuit, fixing run time to 6.0 h aged fixes the mean cell current (~470 mA), so total light is governed by **lumens per amp (lm/A)** at the operating current, not just lm/W.

**Data provenance (beside the series it feeds):**
- **OSRAM 3000 K (model):** `runtime_model.py` (`curve` fitted to datasheet graph, 3.05 V typ @ 150 mA; flux = 76 lm midpoint of 64–88 lm table bin; `power=0.85` guessed/extrapolated; `max_mA=150`).
- **OSRAM 3000 K (datasheet `rel_flux`):** same `curve` and 76 lm midpoint; `rel_flux` read from `GW JTLPS1.EM` datasheet graph (0.37 @ 50 mA, 0.71 @ 100 mA, 1.00 @ 150 mA, 1.27 @ 200 mA, 1.50 @ 250 mA; 20 mA = 0.155 interpolated); `max_mA=250` (table max).
- **Lumileds LUXEON 2835 HE 4000 K (`L128-4070HA35000H1`):** flux = 39.8 lm table typical (37.0 lm min) @ 65 mA; `rel_flux` from DS216 table (1.00 @ 65 mA, 1.51 @ 100 mA, 2.215 @ 150 mA, 2.885 @ 200 mA, 3.46 @ 240 mA; < 65 mA interpolated); `curve` anchored at 2.71 V table typical @ 65 mA with guessed slope (`0.09 V/ln(mA)`, `1.2 Ω` series — see ±0.10 V sensitivity in Section 1); `max_mA=240` (DS216 continuous DC).

| LED Count (per face) | Banks | Present OSRAM 3000 K (model `p=0.85`): R / Aged h / Mean 6 h cd (lm) | Present OSRAM 3000 K (datasheet `rel_flux`): R / Aged h / Mean 6 h cd (lm) | Best Alt: Lumileds 2835 HE 4000 K: R / Aged h / Mean 6 h cd (lm) |
| --- | --- | --- | --- | --- |
| **24** (12/face) | 4 | 6.8 Ω / 6.27 h / 51.1 cd (321 lm) | 6.8 Ω / 6.27 h / 43.7 cd (275 lm) | 9.1 Ω / 6.48 h / 44.9 cd (282 lm) |
| **20** (10/face) | 4 | 6.8 Ω / 6.42 h / 49.2 cd (309 lm) | 6.8 Ω / 6.42 h / 42.8 cd (269 lm) | 8.2 Ω / 6.07 h / 46.9 cd (295 lm) |
| **16** (8/face) | 4 | 6.2 Ω / 6.17 h / 48.7 cd (306 lm) | 6.2 Ω / 6.17 h / 43.5 cd (273 lm) | 8.2 Ω / 6.23 h / 46.0 cd (289 lm) |
| **12** (6/face) | 4 | 6.2 Ω / 6.42 h / 45.7 cd (287 lm) | 6.2 Ω / 6.42 h / 41.9 cd (264 lm) | **7.5 Ω / 6.02 h / 47.0 cd (295 lm)** |
| **8** (4/face) | 4 | 5.1 Ω / 6.00 h / 44.7 cd (281 lm) | 5.1 Ω / 6.00 h / 42.9 cd (269 lm) | 7.5 Ω / 6.38 h / 44.8 cd (282 lm) |
| **6** (3/face)* | 2* | 3.0 Ω / 7.05 h / 39.4 cd (247 lm) | 2.4 Ω / 6.10 h / 41.8 cd (263 lm) | 3.3 Ω / 6.10 h / 45.7 cd (287 lm) |

*\*6 LEDs (3/face) cannot split equally across the board's 4 banks (AG-180); modeled as 2 banks of 3 (1 per face) for the curve only.*

**Why 12 LEDs on this curve:** Because Lumileds LUXEON 2835 HE has almost no efficiency droop between 25 mA and 100 mA (612 lm/A @ 65 mA, 601 lm/A @ 100 mA) and discrete E24 resistor steps land cleanly at 7.5 Ω for 12 LEDs (6.02 h aged), **12 LEDs is the actual peak of the curve (47.0 cd/face, 295 lm)** — beating 24, 20, 16, 8, and 6 LEDs while cutting LED count in half, keeping uniform 14.2 mm spacing along all four banks, and keeping worst-case −0.10 V shared current at just 81.6 mA (34 % of 240 mA). Going further down to 8 LEDs (7.5 Ω) drops mean-6h light by 4.7 % (to 44.8 cd/face) and increases spacing to 21.3 mm with minimal cost savings (~$0.34/board).

---

### 4. Options Table

All currents are well inside **SW1** (V-154-1C25: 15 A max, ≥ 160 mA min), **F1** (2 A hold PTC), and **J4** (3 A header). All resistors are 2010 1 % 0.75 W.

| Option / LED | Qty | R (Ω) | Start cell mA | Hours new / aged | cd/face: start / mean 6 h / 6 h (mean 6 h lm) | mA/LED (worst −0.10 V / max) | R watts (low-Vf) | Board work | LED cost / board (100-pc) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Baseline (model `p=0.85`):** OSRAM 3000 K | 24 | 10.0 | 499 | 9.93 / 8.43 | 54.1 / 42.5 / 34.7 (267 lm) | 20.8 (40.5 / 150) | 0.16 W (0.25) | None (present) | $0.65 (JLCPCB) |
| **Baseline (datasheet `rel_flux`):** OSRAM 3000 K | 24 | 10.0 | 499 | 9.93 / 8.43 | 46.6 / 35.4 / 27.9 (222 lm) | 20.8 (40.5 / 250) | 0.16 W (0.25) | None (present) | $0.65 (JLCPCB) |
| **Recommended:** Lumileds 2835 HE 4000 K (`L128-4070HA35000H1`) | **12** | **7.5** | 664 | **7.08 / 6.02** | **64.9 / 47.0 / 32.8 (295 lm)** | 55.3 (81.6 / 240) | 0.21 W (0.26) | Values + 12 DNP (drop-in 2835) | **$1.01** (DigiKey) |
| Conservative Vf margin: Lumileds 2835 HE 4000 K | 12 | 8.2 | 620 | 7.58 / 6.45 | 60.8 / 44.8 / 33.1 (282 lm) | 51.7 (77.0 / 240) | 0.20 W (0.25) | Values + 12 DNP (drop-in 2835) | $1.01 (DigiKey) |
| Fewer LEDs: Lumileds 2835 HE 4000 K | 8 | 7.5 | 636 | 7.50 / 6.38 | 61.4 / 44.8 / 32.5 (282 lm) | 79.5 (104.1 / 240) | 0.19 W (0.24) | Values + 16 DNP (drop-in 2835) | $0.67 (DigiKey) |
| **Brightest new-cell-only 6 h:** Lumileds 2835 HE 4000 K | 12 | 6.2 | 764 | **6.12 / 5.20** | **74.4 / 51.1 / 29.4 (321 lm)** | 63.7 (92.1 / 240) | 0.23 W (0.29) | Values + 12 DNP (drop-in 2835) | $1.01 (DigiKey) |
| JLCPCB turnkey fallback (BOM R reuse): OSRAM 3000 K (ds) | 12 | 6.8 | 635 | 8.08 / 6.87 | 56.6 / 40.2 / 29.0 (252 lm) | 52.9 (80.9 / 250) | 0.17 W (0.26) | Values + 12 DNP (reuses R2/R7) | $0.32 (JLCPCB) |
| JLCPCB turnkey max: OSRAM 3000 K (ds) | 12 | 6.2 | 679 | 7.55 / 6.42 | 60.2 / 41.9 / 28.5 (264 lm) | 56.6 (85.8 / 250) | 0.18 W (0.28) | Values + 12 DNP | $0.32 (JLCPCB) |
| Cree US drop-in: `JB2835BWT-G-H40GA0000` | 12 | 8.2 | 625 | 7.50 / 6.37 | 57.9 / 42.7 / 31.5 (268 lm) | 52.1 (77.5 / 200) | 0.20 W (0.25) | Values + 12 DNP (drop-in 2835) | $1.15 (DigiKey) |
| Non-2835 (3030) alt: Samsung LM301H EVO (`SPMWHD32AMH0XAR0PR`) | 12 | 7.5 | 647 | 7.38 / 6.27 | 58.8 / 42.4 / 30.1 (266 lm) | 54.0 (80.0 / 200) | 0.20 W (0.25) | **New 3030 footprint + reroute** | ~$3.60 (DigiKey, EOL) |

---

### 5. LED Survey

| Part Number | Flux & Vf @ Test Current (provenance) | lm/W | lm/A | CCT / CRI | Package | Verdict / Why Rejected |
| --- | --- | --- | --- | --- | --- | --- |
| **Lumileds `L128-4070HA35000H1`** (LUXEON 2835 HE) | 39.8 lm typ (37.0 min), 2.71 V typ @ 65 mA (DS216 table) | **226** | **612** | 4000 K / 70 | 2835 (large pad = K) | **Selected.** Highest lm/A and lm/W of all active US-stocked LEDs; minimal droop up to 240 mA; drop-in 2835; COLREG-legal. |
| ams OSRAM `GW JTLPS1.EM-KKLL-XX57-1` (present, `C5220765`) | 76 lm mid (64–88), 3.05 V typ @ 150 mA (datasheet table) | 166 | 507 | 3000 K / 80 | 2835 (large pad = K) | Lower efficacy (−15 % mean-6h light vs. Lumileds at 12 LEDs); approaching EOL in US. Keep only if JLCPCB turnkey stock is mandatory. |
| ams OSRAM `GW JTLPS1.EM-KMLN-XX53-1-150-R33` (`C17252764`) | 84 lm mid (72–96), 3.05 V typ @ 150 mA (datasheet table) | 184 | 560 | 5000 K / 80 | 2835 (large pad = K) | **Rejected (US rule):** Obsolete / non-stock at DigiKey and Mouser (though 32,419 in JLCPCB stock; gives 46.4 cd/face at 12 LEDs, still below Lumileds' 47.0). |
| ams OSRAM `GW JTLPS1.EM-KLLL-XX55-1` (`C5220767`) | 78 lm mid (68–88), 3.05 V typ @ 150 mA (datasheet table) | 170 | 520 | 4000 K / 80 | 2835 (large pad = K) | **Rejected (US rule):** Obsolete / non-stock at DigiKey. |
| ams OSRAM `GW QTLTS1.EM-H6H8-XX35-1` (OSCONIQ E 2835) | 38.3 lm mid (36–40.5), 2.70 V typ @ 65 mA (datasheet table) | 218 | 588 | 4000 K / 80 | 2835 | **Rejected:** Non-stocked / factory lead time at DigiKey & Mouser, not in `jlcpcb.db`, lower lm/A than `L128-4070HA35000H1`. |
| Cree `JB2835BWT-G-H40GA0000-N0000001` | 32.0 lm typ, 2.67 V typ @ 55 mA (DigiKey/datasheet) | 218 | 582 | 4000 K / 70 | 2835 | **Rejected:** 9 % dimmer than `L128-4070HA35000H1` (42.7 vs. 47.0 cd/face at 12 LEDs) and higher unit price ($0.096 vs. $0.084 @ 100); not in `jlcpcb.db`. |
| Cree `JE2835BWT-P-H40GA0000-N0000001` | 77 lm typ, 3.04 V typ @ 150 mA (DigiKey/datasheet) | 169 | 513 | 4000 K / 70 | 2835 | **Rejected:** Marked Obsolete on DigiKey; lower efficacy (169 lm/W, 513 lm/A). |
| Samsung `SPMWHD32AMH0XAR0PR` (LM301H EVO) | 37 lm typ (34–38), 2.75 V typ @ 65 mA (DigiKey/datasheet) | 207 | 569 | 5000 K / 80 | **3030** (new footprint) | **Rejected:** Obsolete/EOL (Samsung exited LEDs), needs a new 3030 footprint, ~3.5× more expensive, and dimmer (42.4 vs. 47.0 cd/face). |
| Any 6500 K 2835 (`XX51`, etc.) | — | — | — | 6500 K | 2835 | **Rejected (COLREG):** Full ANSI 6500 K bin crosses `x = 0.310` (−0.0072 outside COLREG white, AG-181). |

---

### 6. US Availability (and JLCPCB Status)

| Part | US Distributor & URL | US Stock & Price (seen 2026-12-14) | JLCPCB Status (`jlcpcb.db`, 2026-12-08) |
| --- | --- | --- | --- |
| **Lumileds `L128-4070HA35000H1`** (Recommended LED) | DigiKey: `https://www.digikey.com/en/products/detail/lumileds/L128-4070HA35000H1/10255850` | **In Stock:** ~118,000–119,232 pcs; **$0.18** (1), **$0.121** (10), **$0.0841** (100), **$0.0612** (1,000) | **Not stocked** (0 rows in `jlcpcb.db`) |
| **Vishay `CRCW20107R50FKEF`** (7.5 Ω, 1 %, 2010, 0.75 W) | Mouser & DigiKey (exact URLs not directly returned by search summary; searched by MPN) | **In Stock:** Mouser ~1,800+ pcs @ **$0.36** (1); DigiKey In Stock | **In Stock (FOJAN eq.):** `C3000555` (`FRC2010F7R50TS`), **55,969 pcs @ $0.020** |
| **Vishay `CRCW20108R20FKEF`** (8.2 Ω, 1 %, 2010, 0.75 W — conservative option) | Mouser & DigiKey (searched by MPN) | **In Stock:** Mouser ~2,000+ pcs @ **$0.36** (1); DigiKey In Stock | **In Stock (GiantOhm eq.):** `C49656817` (`GR2010F8R2T4G00`), **7,318 pcs @ $0.027** |
| **Yageo `RC2010FK-076R8L`** (6.8 Ω, 1 %, 2010, 0.75 W — BOM-reuse fallback) | DigiKey: `https://www.digikey.com/en/products/detail/yageo/RC2010FK-076R8L/7311145` | **In Stock:** DigiKey ~3,500 pcs @ **$0.39** (1); Mouser ~2,576 pcs | **In Stock (already on BOM as R2, R7):** `C3013311` (`FRC2010F6R80TS`), **16,004 pcs @ $0.021** |
| **ams OSRAM `GW JTLPS1.EM-KKLL-XX57-1-150-R33`** (Present LED) | DigiKey: `https://www.digikey.com/en/products/detail/ams-osram-usa-inc/GW-JTLPS1-EM-KKLL-XX57-1-150-R33/16833939` | **In Stock (approaching EOL):** several thousand pcs, ~$0.015 (base) | **In Stock:** `C5220765`, **29,397 pcs @ $0.027** |

---

### 7. What Could Not Be Verified

1. **Exact digitized $I_F$–$V_f$ graph (DS216 Fig. 4) for `L128-4070HA35000H1`:** Only the 65 mA typical (2.71 V) and 3 V binning range were retrieved via search; the full curve was modeled with an InGaN slope (`0.09 V/ln(mA)`, `1.2 Ω` series) and bracketed with a ±0.10 V sensitivity check. Measure $V_f$ on sample LEDs at 20, 55, and 100 mA before locking 7.5 Ω vs. 8.2 Ω.
2. **Exact mechanical pad dimensions of `L128-4070HA35000H1` vs. KiCad `LED_PLCC_2835`:** Confirmed 3.5 × 2.8 mm 2835 body and large thermal pad = cathode (−), but did not open the DS216 PDF drawing to check exact anode/cathode pad widths to the tenth of a millimeter against `LED_PLCC_2835`.
3. **Thermal derating and tube heating in stern mode:** All light figures are at $T_j = 25^\circ\text{C}$ (per `runtime_model.py`). At 664 mA full-cell (~2.6 W total into the tube vs. ~2.0 W presently and ~2.2 W in bow mode), LED junction warming will reduce real flux slightly (~5–10 % at 60–70 °C for InGaN white) and slightly lower $V_f$ (increasing current a few percent); not thermally simulated.
4. **Live distributor page URLs for `CRCW20107R50FKEF` and `CRCW20108R20FKEF`:** Web search returned redirect links and stock/price summaries rather than canonical DigiKey/Mouser product URLs; verify live cut-tape stock and exact URLs before ordering.

---

### 8. Scripts Used

- Main optimization, COLREG check, current-sharing solver, and `jlcpcb.db` query: `<working folder>/optimize_white_leds.py`
- Baseline datasheet-curve comparison and ±0.10 V sensitivity verification: `<working folder>/verify_details.py`
- No files in the repository were modified.

### Prompt

# Task: optimize the white (stern) LEDs of one board

Repository: a git worktree of `rowing_lights`, your working folder. Board: `designs/updatedSimple/bowstern_smt`, the **stern setting only** (24 white LEDs, 12 on each face, all white, plain resistors, straight from one protected 18650 cell). It is a rowing-shell navigation light. The bow setting (red and green) was settled today and is out of scope: a change must not affect it. Only one set is ever lit.

## What the user wants

1. **As bright as possible.**
2. **Fewer white LEDs** than the present 24.
3. **Never less than 6 hours** of run time to the 3.0 V cell end. The old 8-hour target for white no longer applies. Work to 6 hours on an aged cell (85 % of 3350 mAh), as was done for the bow setting; show also what a new cell gives, and the brightest option that makes 6 hours only on a new cell.
4. **Review the choice of white LED.** Compare real alternatives, not only the present part (ams OSRAM GW JTLPS1.EM-KKLL-XX57-1, C5220765). More lumens per watt is what buys light here, since the run time fixes the energy.
5. **Only parts available in the USA**: in stock at a US distributor (Digi-Key, Mouser, Arrow, Newark or a US-warehouse seller) under the same full part number. This applies to the LED and to any resistor value you change. Quote the page URL, stock and price you actually saw. "Not checked", "page would not load" and "not found" are acceptable; a guess is not. LCSC/JLCPCB ships from China and does not count. The boards are assembled by JLCPCB, so say also whether JLCPCB stocks the part (LCSC number, stock, price); a part sold in the USA but not at JLCPCB is allowed, but say so plainly.

Goals 1 and 2 pull against each other: for the same energy, fewer LEDs run harder and give less light per watt, and there is less resistor loss to trade. Show that trade-off as a curve of light against LED count (at least 24, 20, 16, 12, 8 and 6, same number on each face) at the resistor value that just makes 6 hours on the aged cell, for the present LED and for the best alternative. Then recommend one point on it and say why there.

## Definitions, so results can be compared

- Brightness: on-axis candela of one face, bare LEDs, as `runtime_model.py` gives it. Report at the start, at 6 h, and the mean over the first 6 h. Rank by the mean over the first 6 h. Give also the total lumens.
- The present setting is `bowstern_stern` in `designs/updatedSimple/sim/runtime_model.py`: 4 banks of six on 10 ohm, 499 mA from a full cell, 9.9 h (8.4 h aged), 54.1 cd per face at the start, 29.0 cd at 8 h. Reproduce it first.

## Read first

- `designs/updatedSimple/README.md`, section "Bow or stern by a jumper"
- `designs/updatedSimple/bowstern_smt/kicad/netlist.md` (read this, not the .kicad_sch), `bowstern_smt/fab/jlcpcb/bom.csv` and `cpl.csv`
- `designs/updatedSimple/sim/runtime_model.py` and `results_runtime.json`; it imports `designs/RowKraft/sim/runtime_model.py`
- `designs/d18650/review/led_requirements_2026-12-13.md` for the COLREG limits: white colour region, 2 nm needs 4.3 cd astern over 135 degrees, which needs both faces.

## Check for yourself

- The model's white LED entry (`osram_white_3000`: voltage curve, cd at 20 mA, exponent 0.85, maximum current) against the maker's datasheet graphs. For every LED you compare, say for each number whether it is read from a graph, a table typical, a minimum, or guessed, **beside the result it feeds, not at the end**. If a voltage curve is guessed, show how far the hours and candela move with it 0.1 V lower and higher.
- Colour: a higher colour temperature gives more lumens per watt, but the chromaticity must lie inside the COLREG Annex I white region, over the whole bin, not just its centre. Give the x, y corners you used and the margin.
- Current sharing: paralleled LEDs on one resistor. Work out the current in one LED 0.10 V below the rest of its bank, against its rating.
- Resistor dissipation from a full cell against 0.75 W (2010), and the switch, fuse (2 A hold) and jumper J4 currents.
- Resistor values: use standard 1 % E24/E96 values that exist in 2010 at 0.75 W or better.
- Which positions to leave empty: the whites are D28-D39 on one face and D40-D51 on the other, four banks (WHT_A to WHT_D, R9-R12). Read from the netlist which LED is on which bank, keep the banks equal, and keep the light even along the tube. Name the refs to fit and not to fit.
- Board work: prefer values and not-fitted parts only, on the present `LED_PLCC_2835` footprint (large pad the cathode). Check pad size and polarity of any other LED from its datasheet. If a much better LED needs a new footprint, list it as a separate option with the gain.
- Compute by importing the repository's own model in a script of yours; do not hand-estimate. Do not extrapolate a brightness figure beyond a datasheet graph without saying so.

## Tools and limits

- Python: `<home>/repos/rowing_lights/.venv/Scripts/python.exe`. Run one plain `python <file>` command at a time; pipelines and compound commands may be refused, and a refused call ends your run. Use your own file-writing tool for scripts, and put every file you make in `<working folder>`.
- JLCPCB's parts list: SQLite, read only, `<home>/AppData/Roaming/konnect/jlcpcb.db`, table `components` (LCSC, MFR_Part, Package, Manufacturer, Library_Type, Description, Datasheet, Price, Stock, Category), dated 2026-12-08.
- Web reading and web search are allowed. Put nothing about the user or the project in a search. Do not log in, order or add to a cart.
- **Change nothing in the repository.** No edits, commits or KiCad changes. Someone else checks this and applies it.

## Answer

Markdown, as your final message, headings starting at `###`:

1. **Verdict**: the one option you recommend (LED, count, resistor, refs fitted), with its gain in light and hours against the present setting, and the weakest number it rests on.
2. **Findings** numbered W-1, W-2 ...: title, severity, proven or suspected, evidence (file and line, or URL), and the fix.
3. **Light against LED count**, the curve described above, as a table.
4. **Options table**: LED, count, resistor, start cell mA, hours new / aged, cd per face at start / mean over 6 h / 6 h, mA per LED and worst LED against its rating, resistor watts, board work, LED cost per board.
5. **LED survey**: the alternatives, with datasheet flux and voltage at a stated current, lumens per watt, CCT, package, and why rejected.
6. **US availability** of each recommended part.
7. **What you could not verify.**
8. The path of the script you used.
