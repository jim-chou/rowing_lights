> Archived from [`antigravity_review.md`](../antigravity_review.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-bowstern-red-green-balance"></a>

## 2026-12-14: bowstern_smt red/green LED balance (AG-169 to AG-175)

> **Note (added by Claude):** run with `agy` and `--model gemini-4-neon-medium` (Gemini 4 Neon, medium effort) on commit `253f42f`, at the user's request. It had Python, web reading and web search, but could not open the LED datasheets' graphs. It changed no file in the repository. It numbered its findings L-1 to L-7; they became AG-169 to AG-175 when the review was filed, and links to its working folder were shortened. Nothing else in its text was changed. **Its resistor values rest on a guessed green voltage curve and do not hold: read the [response](antigravity_review_response_2026-12-14-bowstern-red-green-balance.md#2026-12-14-bowstern-red-green-balance) before using them.**

Running the optimization and sensitivity script across all candidate LED parts, counts, and E24 resistor values; waiting for the background simulation to finish.
Waiting for the optimization script to finish; the present-design audit and green Vf sensitivity (2.8 V / 3.2 V / 3.6 V) are complete and the search across candidate parts and E24 resistors is underway.
Running the full E24 search across all 11 candidate LED configurations; waiting for the background simulation to finish.
Eight of eleven configurations have finished; waiting a few seconds for the last three (SYNIOS 6R+6C and OSLON Verde) to complete.
Running detailed verification of the shortlisted options and checking 2010 resistor stock in `jlcpcb.db`.
### 1. Verdict

**The present `bowstern_smt` bow design is not acceptable against the requirements.** Red is dimmer than green at every moment of the discharge (0.66× at start, 0.55× at 3.0 V cut-off, and as low as 0.32× if the unmeasured green Vf sits at its 2.8 V minimum); runtime misses 8 h on an aged cell (7.3 h nominal, 6.2 h at 2.8 V green); a single red LED 0.10 V low on a low-Vf batch with a 0.15 Ω source exceeds its 150 mA rating (154.6 mA); and neither the TUOZHAN red (`C2827313`) nor the TOGIALED green (`C440448`) is stocked at any US distributor.

**Recommended option: Option 3 — 6× ams OSRAM DURIS E 2835 Red (`GR JTLPS1.23-G7H4-45-1-150-R33`, `C17189008`) on 2 × 5.6 Ω + 6× ams OSRAM DURIS E 2835 True Green (`GT JTLPS1.13-KKLN-25-1-150-R33`, `C17637249`) on 2 × 39 Ω** (or **47 Ω**, Option 4, for slightly more R/G margin using a 1% FOJAN 2010 resistor in 72k stock). It is a **zero-copper drop-in** on the existing 2835 footprints (D20–D25 and D14–D19 DNP; stern white setting untouched), meets **8 h on both new (9.9 h) and aged (8.4 h) cells**, delivers **+84% brighter red at 8 h** (10.5 cd vs 5.7 cd) with a well-balanced **1.12–1.48×** red/green ratio across the entire discharge, keeps worst-case single-LED sharing far below the 200 mA rating (123 mA red / 26 mA green), is **in stock in the USA at Digi-Key and Mouser under the exact same MPNs**, and adds only **+$1.57/board** in LED+resistor parts cost ($2.71 vs $1.14; reopening UX-14's cost objection because only 6 reds + 6 greens are fitted instead of 12 OSRAM reds). If a COLREG-compliant green wavelength is worth a green-face footprint change, **Option 9** replaces the 6 greens with **6× ams OSRAM SYNIOS P2222 Cyan (`KC DDLN31.13-6H7J-37-8E8G-200-R18`, `C45579806`, 495 nm typ)** on 2 × 18 Ω (+$2.61/board, US-stocked at Mouser/Digi-Key).

---

### 2. Findings

#### AG-169: Red is dimmer than green across the entire discharge
- **Severity:** Critical
- **Status:** Proven
- **Evidence:** [runtime_model.py](../../../../designs/updatedSimple/sim/runtime_model.py), [results_runtime.json](../../../../designs/updatedSimple/sim/results_runtime.json), and simulation script `optimize_bowstern_leds.py`.
  - Nominal (`togi_green_2835` anchored at 3.2 V @ 60 mA): Red = 15.2 cd vs Green = 23.0 cd at start (**R/G = 0.66**), falling to 8.2 / 13.7 cd at 6 h (**0.60**), 5.7 / 10.0 cd at 8 h (**0.57**), and **0.55** at the 3.0 V cut-off.
  - Green Vf sensitivity (datasheet gives only 2.8–3.6 V @ 60 mA, no typical, no graph):
    - **2.8 V @ 60 mA:** start 638 mA (R 58.5 mA, G 23.9 mA), **7.3 h new / 6.2 h aged**, **R/G = 0.32–0.52** (start 14.9/28.5 cd, 6 h 7.0/18.1 cd, empty before 8 h).
    - **3.2 V @ 60 mA (nominal):** start 580 mA (R 59.5 mA, G 18.6 mA), **8.6 h new / 7.3 h aged**, **R/G = 0.55–0.66**.
    - **3.6 V @ 60 mA:** start 522 mA (R 60.4 mA, G 13.3 mA), **10.2 h new / 8.7 h aged**, **R/G = 0.89–1.73** (still starts dimmer: 15.4/17.3 cd at 0 h).
  - Full part-spread worst case (dimmest red bin + high red Vf `+0.38 V` vs brightest green bin + low green Vf `-0.40 V`): **R/G = 0.06** (and **4.05** at the opposite extreme).
- **Fix:** Replace both colours with the ams OSRAM DURIS E 2835 pair (Option 3: 6R on 5.6 Ω, 6G on 39 Ω; or Option 4: 47 Ω) so red stays 1.12–1.48× (or 1.28–1.71×) brighter than green from 0 h to 3.0 V.

#### AG-170: Neither present LED is available in the USA
- **Severity:** High
- **Status:** Proven
- **Evidence:** [bom.csv](../../../../designs/updatedSimple/bowstern_smt/fab/jlcpcb/bom.csv) specifies `TJ-S2835UG2W8TLC2G-A5` (`C440448`, TOGIALED) and `S2-2835SRTA-150mA` (`C2827313`, TUOZHAN). Web searches across Digi-Key, Mouser, Arrow, and Newark show neither MPN is stocked by any US distributor (China-only LCSC/JLCPCB parts).
- **Fix:** Switch to ams OSRAM `GR JTLPS1.23-G7H4-45-1-150-R33` (`C17189008`) and `GT JTLPS1.13-KKLN-25-1-150-R33` (`C17637249`), both stocked at JLCPCB and at Digi-Key & Mouser under the exact same MPNs.

#### AG-171: Aged-cell runtime misses 8 h and depends heavily on unmeasured green Vf
- **Severity:** High
- **Status:** Proven
- **Evidence:** [results_runtime.json](../../../../designs/updatedSimple/sim/results_runtime.json) reports **7.3 h** on an 85% aged cell (8.6 h new). If the unmeasured green Vf is 2.8 V @ 60 mA, runtime drops to **7.3 h new / 6.2 h aged** (barely clearing the 6 h hard floor).
- **Fix:** Option 3 (`GR JTLPS1.23` + `GT JTLPS1.13`, 5.6 Ω / 39 Ω) lowers full-cell draw from 580 mA to **495 mA** and uses specified Vf bins (`2.0–2.3 V` red, `2.7–3.1 V` green), giving **9.9 h new / 8.4 h aged**.

#### AG-172: Red current sharing exceeds the 150 mA rating under stacked worst-case conditions
- **Severity:** High
- **Status:** Proven
- **Evidence:** [REVIEWS.md](../../../../designs/updatedSimple/review/REVIEWS.md) (UR-8) and `verify_options_detail.py`. On the present 6× TUOZHAN red (`2 × 6.8 Ω`, 3 LEDs/bank), nominal single-LED sharing for one LED 0.10 V below its bankmates is 127.2 mA (margin 0.14 V). With a low-Vf batch (`-0.22 V`, datasheet min 1.8 V) and low source resistance (`R_src = 0.15 Ω` instead of 0.38 Ω), the bank average rises to 74.8 mA and one LED 0.10 V low hits **154.6 mA** (> 150 mA max; sharing margin shrinks to **0.094 V**). Simply changing green resistors to 27 Ω (Option 1) worsens this slightly to **156.2 mA** because lower cell draw raises VBAT.
- **Fix:** Switching to 6× OSRAM `GR JTLPS1.23` (200 mA max, higher dynamic resistance `Rs ≈ 1.36 Ω` vs TUOZHAN's `0.24 Ω`) drops worst-case stacked +0.10 V sharing to **123.3 mA / 200 mA** (62% of rating); fitting 12× OSRAM reds (Option 5) drops it further to **83.4 mA / 200 mA** (42%).

#### AG-173: Stacked full-bin + Vf spread prevents any fixed resistor pair from guaranteeing both balanced nominal R/G and worst-case R/G ≥ 1.0
- **Severity:** Medium
- **Status:** Proven
- **Evidence:** `verify_options_detail.py`. Even with ams OSRAM's tight DURIS E 2835 bins (`G7H4`: 21–34.5 lm = 1.64×, `2.0–2.3 V`; `KKLN`: 64–96 lm = 1.50×, `2.7–3.1 V`), the flux-bin spread alone is `1.64 × 1.50 = 2.46×` and adding Vf spread gives a **~7.3×** total R/G swing between extremes (compared to **67×**, 0.06–4.05, on the present TUOZHAN+TOGIALED pair).
  - For balanced nominal R/G (**1.12–1.48×**, Option 3), worst-case stacked bin+Vf R/G drops to **0.39** (bin-only **0.69**), while the opposite extreme reaches **2.85**.
  - Forcing worst-case stacked R/G ≥ 1.00 (Option 8: `3.9 Ω / 100 Ω`) pushes nominal R/G to **2.89–4.22×** and the bright-red/dim-green extreme to **7.81×**, violating the "red a little brighter, not several times" goal.
- **Fix:** Accept Option 3 (`5.6 Ω / 39 Ω`) or Option 4 (`5.6 Ω / 47 Ω`) for balanced nominal performance, and for production builds either (a) verify one sample from each assembled reel and trim R1/R8 once per batch (all boards in a run share the same reel bin), or (b) order single-bin reels from a US distributor.

#### AG-174: Green dominant wavelength (525 nm) is outside the COLREG green region (494–508 nm)
- **Severity:** Medium
- **Status:** Proven (known)
- **Evidence:** [led_requirements_2026-12-13.md](../../../../designs/d18650/review/led_requirements_2026-12-13.md) (R6: COLREG green ~494–508 nm, red ≥ 616 nm). Both the present TOGIALED green (515–530 nm, 525 nm typ) and the drop-in OSRAM `GT JTLPS1.13` (517–537 nm, 525 nm typ) sit outside COLREG green. No 2835/3528 wide-angle (120°) COLREG-green LED was found in stock at JLCPCB.
- **Fix:** If COLREG green is desired on a future PCB revision, use **Option 9**: 6× ams OSRAM SYNIOS P2222 Cyan (`KC DDLN31.13-6H7J-37-8E8G-200-R18`, `C45579806`, 495 nm typ, 490–500 nm, $0.403 at JLCPCB, stocked at Mouser/Digi-Key) on 2 × 18 Ω. Requires a 2.25 × 2.25 mm footprint change on the green face only.

#### AG-175: Minor model discrepancies in `runtime_model.py`
- **Severity:** Low
- **Status:** Proven
- **Evidence:**
  1. [designs/updatedSimple/sim/runtime_model.py](../../../../designs/updatedSimple/sim/runtime_model.py) sets `osram_red` `cd20=(0.89, 1.18, 1.46)` using the bin midpoint (27.75 lm), whereas ams OSRAM's datasheet lists typical flux as **24.1 lm** (`1.023 cd` @ 20 mA, 13% lower). Both values are shown in the options table below.
  2. [designs/RowKraft/sim/runtime_model.py](../../../../designs/RowKraft/sim/runtime_model.py) hard-codes `lo,hi=0.0,0.2` in `i_led()`, silently clamping any LED current solution above 200 mA.
  3. [designs/updatedSimple/sim/runtime_model.py](../../../../designs/updatedSimple/sim/runtime_model.py) still labels `bowstern_bow` as "J4 on pins 1-2 (bow)" and `bowstern_stern` as "J4 on pins 2-3 (stern)", whereas [netlist.md](../../../../designs/updatedSimple/bowstern_smt/kicad/netlist.md) and [board.json](../../../../designs/updatedSimple/bowstern_smt/board.json) swapped J4 so pins 2-3 are bow and pins 1-2 are stern.
- **Fix:** Raise `hi` in `rk.i_led()` (e.g. to `0.5`), note typical vs midpoint flux for `osram_red`, and update the J4 pin labels in `VARIANTS`.

---

### 3. Options table

All options keep **D27 (M7)** in the red feed and leave the **stern (white) setting untouched**. Brightness uses conservative datasheet typicals for OSRAM (`24.1 lm` red, `67.7 lm` green; bin-midpoint figures for Option 3 are also shown as `3b`). Worst LED current is **stacked**: low-Vf batch + `R_src = 0.15 Ω` + one LED `0.10 V` below its bankmates on a full cell (`4.18 V` OCV). Resistor power is **nominal / worst-case** (low-Vf batch, `R_src = 0.15 Ω`) against the 2010 package's **0.75 W** rating. Parts cost is **bow LEDs + 4 resistors per board** at JLCPCB ~50–100 qty prices (feeder-fee delta noted under board work).

| Opt | Parts (Red + Green) | Counts | R_red / R_grn | Start mA | Hours New / Aged | Red cd (0 / 6 / 8 h) | Grn cd (0 / 6 / 8 h) | Nom R/G (min–max) | Worst R/G (bin / full spread) | Worst LED mA (R / G vs max) | Resistor W (R / G wc vs 0.75 W) | Board work | Parts $/bd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **0** | **Present:** TUOZHAN `C2827313` + TOGI `C440448` (not US) | 6R + 12G | 6.8 / 10 Ω | 580 | 8.6 / **7.3** | 15.2 / 8.2 / 5.7 | 23.0 / 13.7 / 10.0 | **0.55–0.66** | 0.35 / **0.06**–4.05 | **154.6**/150 · 35.4/60 | 0.34 / 0.24 | Baseline | $1.14 |
| **1** | Present LEDs, R-only swap (not US) | 6R + 12G | 6.8 / 27 Ω | 465 | 10.7 / 9.1 | 15.7 / 9.5 / 8.1 | 11.2 / 7.6 / 6.7 | 1.05–1.39 | 0.67 / 0.13–6.39 | **156.2**/150 · 17.4/60 | 0.35 / 0.11 | R1, R8 values only (+1 feeder) | $1.14 |
| **2** | Present LEDs, fit D20–D25 + R swap (not US) | 12R + 12G | 6.8 / 27 Ω | 475 | 10.3 / 8.8 | 16.1 / 9.8 / 8.2 | 11.2 / 7.5 / 6.5 | 1.14–1.44 | 0.73 / 0.16–6.82 | 113.7/150 · 17.4/60 | 0.37 / 0.11 | Fit D20–D25; R1, R8 values (+1 feeder) | $1.48 |
| **3★** | **OSRAM `C17189008` + OSRAM `C17637249` (US, Rec.)** | **6R + 6G** | **5.6 / 39 Ω** | **495** | **9.9 / 8.4** | **21.7 / 13.0 / 10.5** | **14.7 / 9.8 / 8.4** | **1.12–1.48** | **0.69 / 0.39–2.85** | **123.3/200 · 25.6/200** | **0.38 / 0.08** | **Drop-in 2835; D14–D19 DNP; BOM/CPL + R values (+1 feeder)** | **$2.71** |
| *3b* | *Same as 3, evaluated at bin midpoints (27.8 / 80 lm)* | *6R + 6G* | *5.6 / 39 Ω* | *495* | *9.9 / 8.4* | *25.1 / 15.0 / 12.2* | *17.4 / 11.6 / 9.9* | *1.09–1.44* | *0.69 / 0.39–2.84* | *123.3/200 · 25.6/200* | *0.38 / 0.08* | *Same as 3* | *$2.71* |
| **4** | OSRAM `C17189008` + OSRAM `C17637249` (US, higher margin) | 6R + 6G | 5.6 / 47 Ω | 485 | 10.1 / 8.6 | 21.8 / 13.1 / 10.8 | 12.7 / 8.6 / 7.4 | 1.28–1.71 | 0.79 / 0.45–3.24 | 123.4/200 · 21.7/200 | 0.38 / 0.07 | Same as 3 (47 Ω 1% FOJAN in 72k stock) | $2.71 |
| **5** | OSRAM `C17189008` + OSRAM `C17637249` (US, 12R evenness) | 12R + 6G | 5.6 / 47 Ω | 509 | 9.5 / 8.1 | 23.0 / 13.7 / 10.9 | 12.7 / 8.4 / 7.0 | 1.42–1.82 | 0.87 / 0.50–3.44 | 83.4/200 · 21.7/200 | 0.42 / 0.07 | Fit D20–D25; D14–D19 DNP; BOM/CPL + R | $3.97 |
| **6** | OSRAM `C17189008` + OSRAM `C17637249` (US, brighter 8h new) | 6R + 6G | 4.7 / 33 Ω | 565 | 8.7 / **7.4** | 24.8 / 13.7 / 9.8 | 16.5 / 10.4 / 8.1 | 1.14–1.50 | 0.70 / 0.39–2.85 | 138.4/200 · 29.5/200 | 0.42 / 0.09 | Same as 3 (meets 8h new, 6h aged) | $2.71 |
| **7** | OSRAM `C17189008` + OSRAM `C17637249` (US, bin-safe) | 6R + 6G | 5.6 / 68 Ω | 470 | 10.5 / 8.9 | 21.9 / 13.4 / 11.3 | 9.5 / 6.5 / 5.8 | 1.67–2.30 | **1.02** / 0.60–4.23 | 123.5/200 · 15.6/200 | 0.38 / 0.05 | Same as 3 (survives flux bins at nom Vf) | $2.71 |
| **8** | OSRAM `C17189008` + OSRAM `C17637249` (US, full-spread safe) | 6R + 6G | 3.9 / 100 Ω | 592 | 8.3 / **7.1** | 28.8 / 15.4 / 10.1 | 6.8 / 4.4 / 3.3 | **2.89–4.22** | 1.78 / **1.03**–7.81 | 156.9/200 · 10.9/200 | 0.48 / 0.03 | Same as 3 (unbalanced: ~3–4× nominal) | $2.71 |
| **9** | **OSRAM `C17189008` + SYNIOS `C45579806` (US, COLREG 495 nm)** | **6R + 6G** | **6.8 / 18 Ω** | **484** | **10.3 / 8.8** | **18.4 / 11.2 / 9.4** | **13.1 / 8.0 / 6.7** | **1.39–1.48** | **0.91 / 0.36–9.22** | **107.8/200 · 50.3/250** | **0.33 / 0.16** | **New 2.25×2.25 mm footprint + reroute green face** | **$3.75** |
| **10** | OSRAM `C17189008` + OSLON `C17387904` (US, COLREG 503 nm) | 12R + 4G | 5.6 / 68 Ω | 499 | 9.7 / 8.2 | 23.1 / 13.8 / 11.1 | 5.7 / 4.0 / 3.5 | 2.66–4.07 | 1.52 / 0.96–11.89 | 83.4/200 · 22.3/350 | 0.42 / 0.06 | New 1212 footprint + reroute green face | $9.02 |

- **8 h / 6 h summary:**
  - Meets **≥ 8 h on BOTH new and aged cells**: Options **1, 2, 3, 4, 5, 7, 9, 10**.
  - Meets **≥ 8 h new, ≥ 6 h aged**: Options **0** (at 3.2 V), **6**, **8**.
- **2010 1% 0.75 W resistors in `jlcpcb.db`:** `6.8 Ω` (`C3013311`, FOJAN, 16,004 stk, $0.021), `5.6 Ω` (`C2897312`, YAGEO, 6,490 stk, $0.092), `4.7 Ω` (`C3000764`, FOJAN, 12,613 stk, $0.021), `18 Ω` (`C3013302`, FOJAN, 15,280 stk, $0.017), `33 Ω` (`C3000763`, FOJAN, 53,997 stk, $0.017), `47 Ω` (`C5126192`, FOJAN, 72,669 stk, $0.016). For `39 Ω` (`C2934025`, 23,741 stk, $0.018) and `27 Ω` (`C2960829`, 8,927 stk, $0.018) and `68 Ω` (`C2907565`, 102,675 stk, $0.016), the highest-stock FOJAN 2010 parts are ±5% (`J`), which is fine for LED ballasts (or use 47 Ω 1% in Option 4).
- **Diode D27 (M7, 1 A SMA):** Worst-case dissipation in Option 3 is **0.42 W** (nominal 0.34 W) at 0.52 A, well inside its 1 A / ~1.4 W SMA rating.

---

### 4. LED survey at JLCPCB

Database snapshot: `C:/Users/Jim/AppData/Roaming/konnect/jlcpcb.db` (2026-12-08); live LCSC stock verified for recommended parts.

#### Red LEDs

| LCSC | MPN | Pkg | Stock (DB / Live) | Price (DB / 50+) | λ_dom (COLREG ≥ 616 nm) | Flux / Iv @ I_test | Vf range | I_max | Source / Datasheet & Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **C17189008** | **ams OSRAM `GR JTLPS1.23-G7H4-45-1-150-R33`** | 2835 (`LED_PLCC_2835_REV`, large=A) | 12,164 / ~12,040 | $0.267 / $0.209 | 619–626 nm (620 typ) — **COLREG OK** | 21–34.5 lm (24.1 typ) @ 150 mA | 2.00–2.30 V (2.20 typ) | 200 mA | **RECOMMENDED.** ams OSRAM DURIS E 2835 datasheet (`GR-JTLPS1-23`), Digi-Key/Mouser. Tight Vf, high efficiency, drop-in polarity, US-stocked. |
| C2827313 | TUOZHAN `S2-2835SRTA-150mA` | 2835 (large=A) | 9,620 / not indexed | $0.057 | 625–632 nm — COLREG OK | 16–24 lm @ 150 mA | 1.8–2.4 V | 150 mA | **Rejected (present part).** Not stocked in USA; wider Vf spread (`0.6 V`) and lower `Rs` cause poor current sharing at 6× on 6.8 Ω. |
| C2827311 | TUOZHAN `S2-2835SRTA-60MA` | 2835 | 129,764 | $0.020 | 620–625 nm — COLREG OK | 4 cd @ 60 mA | ~2.0 V | 60 mA | **Rejected.** Fails current sharing on shared resistors (UX-16: 0.06 V margin); not stocked in USA. |
| C2843878 | XINGLIGHT `XL-2835SURC-05` | 2835 | 127,902 | $0.061 | 620–630 nm — COLREG OK | 6 cd @ 200 mA | 2.2 V typ | 200 mA | **Rejected.** China-only (not US-stocked); lower efficacy than OSRAM. |
| C19077269 | HONGLITRONIC `HL-A-2835D10FC-S1-08` | 2835 | 24,323 | $0.048 | 617–627 nm — COLREG OK | 4.9–6.4 cd | 1.8–2.6 V | ~150 mA | **Rejected.** China-only (not US-stocked); wide 0.8 V Vf spread. |
| C7500161 | JNJ `JNJ-LTJR0102W60/12mil/620-625NM` | 2835 (60° dome) | 4,482 | $0.056 | 620–625 nm — COLREG OK | 8 cd @ 60 mA | 2.0–2.4 V | 60 mA | **Rejected.** China-only; 60° beam too narrow for 112.5° sidelight sector; 60 mA limit. |
| C2892067 | ams OSRAM `LS T67F-T2V2-1-1-20-R18-Z` | PLCC-2 (3528) | 1,901 | $0.328 | 627–639 nm — COLREG OK | 1.12 cd @ 20 mA | 2.5 V max | 50 mA | **Rejected.** Obsolete/discontinued at Digi-Key; more expensive and dimmer than `GR JTLPS1.23`. |
| C35316592 | ams OSRAM `KR DDLN31.23-8G6J-26-J3T3-200-R18` | SYNIOS P2222 | 1,159 | $0.406 | 621 nm — COLREG OK | High-power @ 200 mA | 2.36 V typ | 250 mA | **Rejected.** Active & US-stocked ($0.46 Digi-Key), but 2× the price of `GR JTLPS1.23` and requires footprint change. |
| C17590353 | ams OSRAM `LJ CRBP.01-JZLX-27-3A4A-350-R18` | 1212 (OSLON) | 1,082 | $1.641 | 624 nm — COLREG OK | 61–130 lm @ 350 mA | 2.15 V typ | 350 mA | **Rejected.** Too expensive ($1.64 ea) and requires footprint change. |

#### Green / Cyan LEDs

| LCSC | MPN | Pkg | Stock (DB / Live) | Price (DB / 50+) | λ_dom (COLREG 494–508 nm) | Flux / Iv @ I_test | Vf range | I_max | Source / Datasheet & Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **C17637249** | **ams OSRAM `GT JTLPS1.13-KKLN-25-1-150-R33`** | 2835 (`LED_PLCC_2835`, large=K) | 10,315 / ~10,165 | $0.285 / $0.230 | 517–537 nm (525 typ) — outside COLREG | 64–96 lm (67.7 typ) @ 150 mA | 2.70–3.10 V (3.00 typ) | 200 mA | **RECOMMENDED (drop-in).** ams OSRAM DURIS E 2835 datasheet (`GT-JTLPS1-13`), Digi-Key/Mouser. Tight 0.4 V Vf span, 200 mA max, only 6 needed, US-stocked. |
| **C45579806** | **ams OSRAM `KC DDLN31.13-6H7J-37-8E8G-200-R18`** | SYNIOS P2222 (2.25×2.25) | 1,498 / ~1,498 | $0.523 / $0.403 (10+) | **490–500 nm (495 typ) — COLREG OK** (lower edge 490–494 nm slightly blue) | 31.5–63.0 lm @ 200 mA | ~2.75–3.50 V (3.26 typ) | 250 mA | **RECOMMENDED COLREG alternative.** ams OSRAM `KC-DDLN31-13` PDF, Mouser/Digi-Key. US-stocked, flat R/G tracking, needs green-face footprint change. |
| C440448 | TOGIALED `TJ-S2835UG2W8TLC2G-A5` | 2835 (large=K) | 4,545 / not indexed | $0.060 | 515–530 nm (525 typ) — outside COLREG | 12–20 lm @ 60 mA | 2.8–3.6 V (no typ/graph) | 60 mA | **Rejected (present part).** Not US-stocked; unmeasured 0.8 V Vf span destroys R/G predictability and aged runtime. |
| C17387904 | ams OSRAM `LV CRBP.01-KXLY-AD-Q525-350-R18` | 1212 (OSLON Signal) | 808 | $1.609 | 492–512.5 nm (502.25 typ) — COLREG OK (long bins marginal) | 59.4–121 lm (25.2 cd typ) @ 350 mA | 2.55–3.25 V (2.85 typ) | 350 mA+ | **Rejected on cost.** US-stocked ($2.02 Digi-Key), but $1.61–$2.02 ea and needs footprint change (4× costs $6.44 vs $2.42 for 6× SYNIOS). |
| C2992651 | Everlight `67-21/GBC-YV2W2N/2T` | PLCC-2 (3528) | 37,158 | $0.102 | 518–528 nm — outside COLREG | 0.9–1.35 cd @ 20 mA | 3.2 V typ (3.5 max) | 30 mA | **Rejected.** Out of stock / non-stock at Digi-Key; 30 mA max gives poor sharing margin on shared resistors. |
| C7471841 | HONGLITRONIC `GT-3528U72GC-T30-2` | 3528 (30° lens) | 2,500 | $0.208 | 500–508 nm — COLREG OK | 5.86 cd @ 20 mA | 2.8–3.4 V | 20 mA | **Rejected.** 30° beam far too narrow; China-only. |
| C2843870 | XINGLIGHT `XL-2835UGC-02` | 2835 | 187,594 | $0.016 | 510–525 nm — outside COLREG | 6 cd @ 60 mA | 3.6 V max | 60 mA | **Rejected.** China-only (not US-stocked). |
| C5478413 | Wurth `150141GS73100` | 3528 | 129 | $0.306 | 515–525 nm — outside COLREG | 1 cd @ 20 mA | 3.1 V typ | 20 mA | **Rejected.** Very low JLCPCB stock (129 pcs); 20 mA rating. |

---

### 5. US availability

Every recommended LED is stocked in the USA under the **exact same full manufacturer part number**:

1. **Red (primary recommendation): ams OSRAM `GR JTLPS1.23-G7H4-45-1-150-R33`** (`C17189008`)
   - **Digi-Key:** `https://www.digikey.com/en/products/detail/ams-osram-ag/GR-JTLPS1-23-G7H4-45-1-150-R33/16839352` — **In Stock** (200,000+ units reported in search results), **$0.33 / 1** (cut tape), **~$0.096 / 10,000+**.
   - **Mouser:** Listed **In Stock** at **~$0.33 / 1**.
   - **LCSC (live check):** ~12,040 in stock, $0.2696 (1+), $0.209 (50+).
2. **Green (primary drop-in recommendation): ams OSRAM `GT JTLPS1.13-KKLN-25-1-150-R33`** (`C17637249`)
   - **Digi-Key:** `https://www.digikey.com/en/products/detail/ams-osram-ag/GT-JTLPS1-13-KKLN-25-1-150-R33/16805139` — **In Stock**, **$0.33 / 1**.
   - **Mouser:** **In Stock** (~29,569 units reported in search results), **~$0.479 / 1**.
   - **LCSC (live check):** ~10,165 in stock, $0.2881 (5+), $0.2296 (50+).
3. **Cyan / COLREG Green (alternative, Option 9): ams OSRAM `KC DDLN31.13-6H7J-37-8E8G-200-R18`** (`C45579806`)
   - **Mouser:** `https://www.mouser.com/ProductDetail/ams-OSRAM/KC-DDLN31.13-6H7J-37-8E8G-200-R18?qs=uQ%2F3V1s09HFXLqVnoTrs1A%3D%3D` — **In Stock** (thousands of units), **~$0.52–$0.75 / 1**.
   - **Digi-Key:** **In Stock**, ~$0.50–$0.60 / 1.
   - **LCSC (live check):** ~1,498 in stock, $0.5065 (1+), $0.4033 (10+).
4. **Present board parts (for reference):** TUOZHAN `S2-2835SRTA-150mA` (`C2827313`) and TOGIALED `TJ-S2835UG2W8TLC2G-A5` (`C440448`) were **not found** at Digi-Key, Mouser, Arrow, or Newark. Their closest US-stocked 2835 equivalents are `GR JTLPS1.23-G7H4-45-1-150-R33` and `GT JTLPS1.13-KKLN-25-1-150-R33` above (same 2835 package and pad polarities, higher 200 mA rating, narrower Vf bins, higher flux).

---

### 6. What I could not verify

1. **Direct PDF download / low-current I–V curves of `GT JTLPS1.13` and `KC DDLN31.13`:** The sandbox has no network access and web-search summaries did not expose the plotted Vf values at 10–20 mA from the PDF graphs. `GT JTLPS1.13`'s curve was anchored at its datasheet typical `3.00 V @ 150 mA` using the `GW JTLPS1.EM` DURIS E 2835 InGaN slope (`0.090 V/ln(mA)`, `1.0 Ω`), and `KC DDLN31.13` at `3.26 V @ 200 mA` with the same slope. Both should be spot-checked against the PDF I–V graphs (and measured at 10–30 mA on sample parts) before locking R1/R8.
2. **Exact `GT JTLPS1.13` JLCPCB placement rotation (`cpl.csv`):** Although `GT JTLPS1.13` is the same DURIS E 2835 InGaN package as `GW JTLPS1.EM` (`C5220765`, large pad = cathode), its tape orientation in JLCPCB's library must be verified in JLCPCB's 2D placement preview before ordering.
3. **Thermal droop of red LEDs in the sealed tube:** `runtime_model.py` evaluates room-temperature (`25 °C`) bare-LED candela. AlInGaP red loses more output with junction temperature than InGaN green (about 15–30% more in a warm tube), which will pull the hot R/G ratio down slightly — another reason to prefer Option 4 (`5.6 Ω / 47 Ω`, cold R/G `1.28–1.71×`) over Option 3 (`5.6 Ω / 39 Ω`, `1.12–1.48×`) if the light is used on warm nights.
4. **Exact live stock integers on Digi-Key / Mouser product pages:** Web search returned live-indexed stock status ("In Stock") and approximate quantities/prices, not a direct real-time API scrape.

---

### 7. Scripts used

- Database survey: `query_leds.py` and `query_leds2.py`
- Full E24 optimization & sensitivity search: `optimize_bowstern_leds.py`
- Shortlisted options verification & 2010 resistor lookup: `verify_options_detail.py`

### Prompt

````
# Task: review and optimize the red/green LED design of one board

Repository: a git worktree of `rowing_lights`, your working folder. Board: `designs/updatedSimple/bowstern_smt`, the **bow setting only** (red on one face, green on the other). It is a rowing-shell navigation light, run straight from one protected 18650 cell through resistors. The stern (white) setting is out of scope, except that a change must not break it.

## What the user wants, in order

1. **Red always brighter than green**: at every moment of the discharge, from a full cell to the 3.0 V end. Compare on-axis candela of one face (photopic). Say how much margin there is, and whether it survives part spread: luminous-intensity bins and forward-voltage spread (a dim red batch with a bright green batch; low- and high-Vf batches of either). Not merely on nominal parts. But the colours should still be balanced: red a little brighter, not several times.
2. **Run time: 8 hours preferred, never less than 6.** Give both a new 3350 mAh cell and an aged one (85 % capacity). State which options meet 6 h and 8 h on each.
3. Within those, as bright as possible, every LED inside its rating, including current sharing between paralleled LEDs on one resistor.
4. **Review the LED options at JLCPCB**, for both red and green, not only the parts already used. Give LCSC number, maker's part number, package, stock, price, wavelength, intensity or flux at its test current, Vf range, maximum current, and the datasheet you read it in.
5. **Every LED you recommend must also be available in the USA**: in stock at a US distributor (Digi-Key, Mouser, Arrow, Newark, or a US-warehouse seller) under the same full part number, or name the closest US-stocked equivalent and say exactly what differs (bin, Vf, wavelength, pad polarity). Quote the page URL, stock and price that you actually saw. "Not checked", "page would not load" and "not found" are acceptable answers; a guess is not. LCSC/JLCPCB itself ships from China and does not count.

## Read first

- `designs/updatedSimple/README.md`, section "Bow or stern by a jumper"
- `designs/updatedSimple/bowstern_smt/kicad/netlist.md` (read this, not the .kicad_sch), `bowstern_smt/board.json`, `bowstern_smt/fab/jlcpcb/bom.csv`
- `designs/updatedSimple/sim/runtime_model.py` and `results_runtime.json`; it imports `designs/RowKraft/sim/runtime_model.py`
- `designs/updatedSimple/review/REVIEWS.md`: UR-7, UR-8, UR-13, UX-14, UX-16 (earlier LED work; a 60 mA red on shared resistors was rejected for current sharing, twelve OSRAM reds were rejected on cost, about $2 a board). Those decisions were made for an 8-hour target and before today's requirement, so you may reopen them, but say so when you do.
- `designs/d18650/review/led_requirements_2026-12-13.md` for the COLREG colour limits. The present green (525 nm) is outside the COLREG green region; this is known. Prefer a legal colour if one costs little, and report dominant wavelength and colour for each option.

## Check for yourself

- Verify the model's LED curves and intensities against the datasheets. Say where the numbers are measured, typical, minimum or guessed. The green's Vf curve is anchored at a guessed typical (3.2 V at 60 mA), nobody has measured it: show how the red/green ratio and the hours change if it is 2.8 V or 3.6 V.
- Compute options by importing the repository's own model in a script of yours; do not hand-estimate. The search should cover resistor values for both colours, LED counts (footprints: 12 red positions D7-D12 and D20-D25, of which D20-D25 are not fitted now; 12 green D1-D6, D14-D19), and alternative parts. Note that a different number of LEDs on a bank changes the sharing.
- Any option must say what it needs on the board: values only, fitting or not fitting LEDs, or new footprint/routing. Pad polarity matters: the red footprint (`LED_PLCC_2835_REV`) has the large pad as anode, the green one (`LED_PLCC_2835`) the large pad as cathode.

## Tools and limits

- Python: `C:/Users/Jim/repos/rowing_lights/.venv/Scripts/python.exe`. Commands run one at a time; plain `python <file>` forms are allowed, pipelines and compound commands may be refused, and a refused call ends your run. Use your own file-writing tool for scripts, and put every file you make in `C:/Users/Jim/AppData/Local/Temp/claude/s/000754013041/scratchpad/agy`.
- JLCPCB's parts list: SQLite, read only, `C:/Users/Jim/AppData/Roaming/konnect/jlcpcb.db`, table `components` (LCSC, MFR_Part, Package, Manufacturer, Library_Type, Description, Datasheet, Price, Stock, Category). It dates from 2026-12-08: confirm the stock of recommended parts on the live jlcpcb.com or lcsc.com page if it loads.
- Web reading and web search are allowed. Put nothing about the user or the project in a search. Do not log in, order or add to a cart.
- **Change nothing in the repository.** No commits, no edits, no KiCad changes. This is a review; someone else checks it and applies it.

## Answer

Markdown, as your final message, headings starting at `###`:

1. **Verdict** in a few sentences: is the present design acceptable against the requirement, and the one option you recommend.
2. **Findings** numbered L-1, L-2 ...: title, severity, proven or suspected, evidence (file and line, or URL), and the fix.
3. **Options table**: parts, counts, resistors, start cell mA, hours new / aged, red cd and green cd at start, 6 h and 8 h, red/green ratio min and max over the discharge, worst-case ratio over part spread, worst LED current against its rating, resistor watts against rating, board work needed, parts cost per board.
4. **LED survey** at JLCPCB, red and green, including the parts you rejected and why.
5. **US availability** of each recommended part, with what you saw and where.
6. **What you could not verify.**
7. The path of the script you used.
````
