# Power across the screw cap: spring-pin study (Gemini Carbon), 2026-12-15

**Question:** how to power a certified 12 V bow light mounted on the RowKraft cap, with the battery in the tube, when the cap has to come off often. **Constraint (user, 2026-12-15):** the tube cannot be turned in the bow number holder, because the fin on its closed end fits into the holder.

**Status:** a paper study; nothing has been built or tested. The report below is as Gemini 4 Carbon (medium effort, Antigravity) wrote it, except that its links to files on the local disk are now relative. It favours a two-piece lid: a clamping ring cut from the screw cap, and a keyed disc that carries the light and does not turn, with spring pins pressing on flat pads.

## Corrections from Claude's check

Read these before using the report's figures.

1. **Pin travel is too tight.** The tolerance stack is 2.7 mm, but the report's own working window for the pin is 0.5–2.5 mm, which is 2.0 mm. Seat the disc on a solid shoulder, so that gasket compression (±0.45 mm, the largest item) drops out of the stack.
2. **The ±0.8° aim is not proven.** It covers only the slot clearance between the disc and the board, and assumes the board is lined up with the fin. The board has about 0.65 mm of play a side (`tube_measurements_2026-12-12.md`), and guide ribs in the tube are only inferred (`rowkraft_nav_board_2026-12-09.md`).
3. **The 333× life margin is overstated.** DigiKey lists 1,000,000 cycles for the 7939 pin, but Mill-Max's datasheet for the similar [7935](https://www.mill-max.com/products/datasheet/7935-1-15-20-06-14-11-0) gives 100,000 to 1,000,000 at mid-stroke (read as a search summary). Use 33× for 3,000 cycles. The 7939's own datasheet was not read.
4. **The bridge rectifier is not needed.** With + and − at different radii, a disc put on backwards cannot swap them. The key is still needed for aim.
5. **The cap's diameter is probably wrong.** The report says 62–64 mm; scaling the product photo (lid 223 px, body 179 px, body 59.4 mm) gives about 74 mm. Measure it.

Checked on DigiKey on 2026-12-15: the 7939 pin, the 2036 target disc and the 59170 reed switch exist, are in stock, and have the prices given. The other parts were not checked. Figures marked estimated, such as the wear life of ENIG and of pins dragged sideways, have no source.

**First step:** a mock-up of the lid, because the seal and the aim are the real unknowns. Check whether the board can turn in the tube, measure the cap (outside diameter, inside depth, thread pitch), then run the tests in §7.

---

## The report

**Model:** Gemini 4 Carbon | **Effort level:** Medium
*(Tool note: In the initial attempt before restart, `digikey/search` was refused once; DigiKey lookups succeeded in this run and no other MCP tools were called.)*

### 10-Line Executive Summary
1. A 12 V, 0.2 A (2.5 W [estimated]) certified bi-color bow light mounted on the jar cap must align dead ahead within 1°–3° [datasheet, COLREG Annex I] while the tube's fin locks its angle in the bow holder.
2. **Option A (one-piece screw cap + concentric rings) fails angular alignment:** every 0.1 mm of gasket compression set or torque variation shifts heading by 6.0°–12.0° [calculated], ruining sector cutoffs.
3. Option A also drags pins 3.1–37.7 mm [calculated] sideways per closure, bending standard plungers and wearing through cheap ENIG ring plating in <100 cycles [estimated] against a 1,500–3,000-cycle 5-year need [calculated].
4. **Option B (two-piece canning-jar lid: cut screw-cap clamping ring + keyed non-rotating disc)** eliminates angular drift (<±1° [estimated]) and reduces sideways pin scrub to ~0 mm [calculated].
5. With axial-only mating in Option B, standard 3.0 mm-stroke [calculated] through-hole Mill-Max pins against thick gold-plated discrete target discs easily outlast the 5-year life (>330× mechanical margin [calculated]).
6. However, Option B requires cutting the polypropylene cap (leaving a 1.55 mm [measured] tube-wall clamping lip), elevating the ~70 mm [estimated] light on a pedestal above the cap ribs, and sealing a new disc-to-rim interface.
7. **Option C (keyed disc + clamping ring + inductive wireless power + reed switch)** removes all exposed metal contacts and galvanic corrosion, at the cost of ~25%–35% power loss (~0.8–1.3 W extra battery draw [estimated]).
8. If sticking with spring pins, **recommend Option B** over Option A: mount 4 pins (2+, 2−) recessed inside the tube on a horizontal daughterboard, mating axially against 4 discrete Mill-Max gold target discs on the keyed cap disc.
9. Keep the tube side cold (0 V) until a cap magnet closes an internal reed switch at full clamping travel, and add a bridge rectifier or symmetric pin layout so a 180°-reversed build cannot damage the light.
10. Settle the two largest mechanical unknowns—cut-cap hoop strength/watertightness and torsional slip vs. key drag—with a $25 bench test before committing to 100 units.

---

### 1. Architecture Comparison (A vs. B vs. C) & Geometry / Tolerance

Because the tube's bottom fin fixes its azimuth in the bow number holder (`rowkraft_nav_board_2026-12-09.md`), the cap-mounted bi-color light must stop dead ahead within **1° to 3°** (`COLREG Annex I §9(a)(i)` [datasheet/regulation]).

#### Option A: One-Piece Screw Cap with Concentric Rings
* **Stopping-angle repeatability:** For thread pitch $P$, axial advance per degree is $P / 360^\circ$. An axial shift $\Delta z = 0.1\text{ mm}$ (from gasket viscoelastic compression set, hand-torque variation, wet/dry thread friction, or HDPE thermal expansion of $\pm 0.10\text{ mm}$ over $15.9\text{ mm}$ overlap [measured/calculated, `tube_measurements_2026-12-12.md`]) rotates the light by $\Delta \theta = 360^\circ \times (0.1 / P)$ [calculated]:
  * **$P = 3\text{ mm}$:** **12.0°** per 0.1 mm [calculated] (0.5 mm gasket set = **60°** error [calculated]).
  * **$P = 4\text{ mm}$:** **9.0°** per 0.1 mm [calculated] (0.5 mm set = **45°** error [calculated]).
  * **$P = 5\text{ mm}$:** **7.2°** per 0.1 mm [calculated] (0.5 mm set = **36°** error [calculated]).
  * **$P = 6\text{ mm}$:** **6.0°** per 0.1 mm [calculated] (0.5 mm set = **30°** error [calculated]).
* **Can a hard stop or lockable base fix A?** No. A mechanical radial/axial hard stop on a moulded polyolefin jar thread either bottoms out *before* the gasket compresses (leaking water) or prevents reaching the stop when cold/new. A light base adjusted once and locked shifts by 15°–45° [estimated] over months as the foam/elastomer liner takes permanent set.
* **Sliding distance in A:** Pins engage for axial compression $\Delta z_c$ over fraction of turn $N = \Delta z_c / P$, sliding arc length $S = 2\pi r (\Delta z_c / P)$ [calculated] per closure (double for open+close). At nominal compression $\Delta z_c = 1.5\text{ mm}$ [calculated] with centre/inner radius $r_1 = 3\text{ mm}$ and outer ring $r_2 = 12\text{ mm}$ [estimated]:

| Pitch $P$ | Deg / 0.1 mm set (A) [calc] | Contact turn $N = 1.5/P$ [calc] | Slide $S$ at $r_1=3\text{ mm}$ (A) [calc] | Slide $S$ at $r_2=12\text{ mm}$ (A) [calc] | Slide $S$ in Option B [calc] |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **3 mm** | 12.0° | 0.500 turn (180°) | 9.42 mm (18.8 mm round-trip) | 37.70 mm (75.4 mm round-trip) | **0 mm** (<0.2 mm micro-wipe [est]) |
| **4 mm** | 9.0° | 0.375 turn (135°) | 7.07 mm (14.1 mm round-trip) | 28.27 mm (56.5 mm round-trip) | **0 mm** (<0.2 mm micro-wipe [est]) |
| **5 mm** | 7.2° | 0.300 turn (108°) | 5.65 mm (11.3 mm round-trip) | 22.62 mm (45.2 mm round-trip) | **0 mm** (<0.2 mm micro-wipe [est]) |
| **6 mm** | 6.0° | 0.250 turn (90°) | 4.71 mm (9.4 mm round-trip) | 18.85 mm (37.7 mm round-trip) | **0 mm** (<0.2 mm micro-wipe [est]) |

*(Note: If $r_1 = 0\text{ mm}$ exact centre, ideal arc is 0 mm, or $0.79\text{–}1.57\text{ mm}$ [calculated] at $0.5\text{ mm}$ eccentricity.)*

#### Option B: Two-Piece Canning-Jar Lid (Clamping Ring + Keyed Disc)
* **Geometry & lip:** Tube OD is $59.4 \pm 0.25\text{ mm}$, ID $56.3 \pm 0.25\text{ mm}$, wall **$1.55 \pm 0.25\text{ mm}$** ($1.30\text{–}1.80\text{ mm}$) [measured]. Boring a $48\text{–}50\text{ mm}$ [calculated] aperture in the cap top leaves a $4.7\text{–}5.7\text{ mm}$ radial inward flange [calculated] overlapping the entire $1.55\text{ mm}$ tube rim plus internal disc border.
* **70 mm light clearance & cut-cap strength:** The cap is $\sim 62\text{–}64\text{ mm}$ OD [estimated from 59.4 mm tube OD], narrower than the ~70 mm [estimated] light. The keyed disc therefore needs a raised central boss/pedestal ($5\text{–}8\text{ mm}$ proud of the cap top, $\varnothing 47\text{ mm}$ [calculated]) so the clamping ring slips *over* the boss (captive on the light base, or dropped over a top-bolted pedestal) while the 70 mm light sits clear above the ring. Removing the cap's web weakens hoop stiffness by ~30%–50% [estimated]; keeping at least a $4.5\text{ mm}$ radial flange [estimated] prevents thread jumping under hand torque.
* **Sealing & ring drag:** A flat $2\text{ mm}$ silicone gasket ($59.4\text{ mm}$ OD, $51\text{ mm}$ ID, Shore 40A–50A [estimated]) under the disc seals against the $1.55\text{ mm}$ tube rim ($269\text{ mm}^2$ contact area [calculated]; ~40–60 N axial clamp gives ~0.15–0.22 MPa seal pressure [calculated]). Without a slip washer, polypropylene-on-plastic ring friction ($\mu \approx 0.25\text{–}0.35$) generates torque against the key; adding a $0.5\text{ mm}$ PTFE/UHMW slip washer ($\mu \approx 0.08\text{–}0.12$ [estimated]) above the disc cuts torsional drag by ~65% [calculated].
* **Keying (do NOT notch the tube rim):** Cutting a notch into the $1.55\text{ mm}$ tube rim breaches the waterline gasket face. Instead, key **internally**: the main vertical PCB ($55.0\text{ mm}$ wide [measured]) spans the tube diameter and defines the red/green optical plane (`tube_measurements_2026-12-12.md`). Extending two asymmetric $3\text{ mm}$ alignment tongues (or a keyed 3D-printed top collar locked onto the vertical PCB plane) upward into matching slots on the underside of the cap disc keys the light directly to the PCB/fin plane within **$\pm 0.8^\circ$** [calculated: $0.3\text{ mm}$ slot clearance at $22\text{ mm}$ radius] while leaving the tube rim unbroken.
* **180° polarity protection:** Make the internal key asymmetric (one $4\text{ mm}$ tab, one $6\text{ mm}$ tab [calculated]) so the disc physically seats only forward. As electrical backup, put a 1 A Schottky bridge rectifier (`MCC LMB16S-TP`, $V_F \le 0.65\text{ V}$ at 0.5 A, $0.70 qty 1 [datasheet]) or ideal-diode bridge on the cap disc so reversed insertion cannot damage the 12 V light.

#### Option C: Better Idea — Keyed Clamping-Ring Lid + Inductive Wireless Power (or Captive Internal Coil Cord for Prototyping)
Keep Option B's two-piece keyed mechanical lid (solving alignment and sealing), **eliminate pogo pins completely**, and place a 5 W, 12 V resonant inductive Tx coil ($\varnothing 38\text{–}44\text{ mm}$ [estimated]) sealed inside the tube top against a potted Rx coil in the keyed cap disc across a $3\text{ mm}$ plastic wall [estimated]. Zero exposed metal, zero salt electrolysis, zero pin stroke stack. Drawback: ~65%–75% coupling efficiency adds **~0.8–1.3 W** [calculated] battery draw (~30%–50% larger battery needed). *(If battery budget forbids wireless loss, a $120\text{ mm}$ internal coiled two-wire tether with an IP67 quick-disconnect inside the dry tube cavity costs $1.50 and has zero wear, though it violates "no cable" when fully separating the cap.)*

| Criterion | Option A: 1-Piece Screw Cap + Rings | Option B: 2-Piece Clamping Ring + Keyed Disc + Axial Pins | Option C: 2-Piece Keyed Lid + Sealed Inductive Coupling |
| :--- | :--- | :--- | :--- |
| **Heading error** | **Fails:** 6°–12° per 0.1 mm wear/set [calc] | **Passes:** $\pm 0.8^\circ$ keyed to main PCB [calc] | **Passes:** $\pm 0.8^\circ$ keyed to main PCB [calc] |
| **Pin sideways scrub** | 9.4–75.4 mm round-trip per cycle [calc] | **~0 mm** (axial compression only) [calc] | **None** (no pins) |
| **5-yr contact life** | Fails on ENIG (<100 cyc); side-load binds pins | **>330× margin** (1M-cycle pins on target discs) [calc] | **Infinite** (solid-state) |
| **Saltwater corrosion** | High risk (wet rings, large exposed copper) | Low–moderate (recessed pads + grease + reed cutoff) | **Zero** (100% potted/sealed plastic faces) |
| **Electrical efficiency** | **>99.5%** (<5 mW contact loss) [calc] | **>99.5%** (~0.26 W loss only if bridge diode added) [calc] | **65%–75%** (~0.8–1.3 W wasted heat) [est] |
| **Added BOM (qty 100)** | ~$7.50 (Omniballs + selective hard gold PCB) [est] | **~$8.80** (4 pins + 4 target discs + printed disc/collar) [calc] | ~$11.50 (Tx/Rx coils + drivers + printed disc) [est] |

#### Axial Tolerance Stack & Required Pin Stroke (Applies to A and B)
* **Tube top-rim to internal PCB datum:** $\pm 0.40\text{ mm}$ [estimated] (board spare length is $4.5 \pm 0.25\text{ mm}$ [measured]; assumes pin carrier keys against tube rim or fixed stop, not floating at bottom).
* **Gasket compression variation (new vs. aged/wet/dry torque):** $\pm 0.45\text{ mm}$ [estimated, 2 mm silicone gasket compressed 15%–35%].
* **Cap / disc moulding & 3D-print Z tolerance:** $\pm 0.25\text{ mm}$ [estimated].
* **Thermal differential expansion (-20 °C to +60 °C over 15.9 mm overlap):** $\pm 0.10\text{ mm}$ [measured/calculated, `tube_measurements_2026-12-12.md`].
* **PCB thickness & solder seating:** $\pm 0.15\text{ mm}$ [estimated].
* **Worst-case arithmetic stack:** $\pm 1.35\text{ mm}$ (**$2.70\text{ mm}$ total window**; RSS = $\pm 0.68\text{ mm}$ / $1.36\text{ mm}$) [calculated].
* **Required pin stroke:** Select a **3.0 mm maximum stroke** pin (working window $0.5\text{–}2.5\text{ mm}$, nominal mid-stroke **$1.5\text{ mm}$** [datasheet]). If referencing the board to the tube's *bottom* instead of the top rim, add $\pm 0.68\text{ mm}$ thermal length change [calculated] + $\pm 0.25\text{ mm}$ tube length tolerance [measured] = $4.56\text{ mm}$ window [calculated], which exceeds standard pogo strokes—**therefore the tube's contact carrier MUST register against the top rim or a fixed upper shoulder.**

---

### 2. Cycle Life: Pins, Sideways Sliding & Target Surfaces

* **5-year target cycles:** $2\text{ cycles/day} \times 300\text{ days/yr} \times 5\text{ yr} =$ **3,000 cycles** ($1\text{/day} = 1,500\text{ cycles}$) [calculated].

| Maker & MPN (In Stock, DigiKey) | Mounting & Stroke [datasheet] | Force @ Mid [datasheet] | Current [datasheet] | Plating [datasheet] | Rated Axial Cycles [datasheet] | Unit Price (1 / 100) [datasheet] |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Mill-Max `0919-0-15-20-89-14-11-0`** | SMT; **3.00 mm** max ($9.63\rightarrow 6.63\text{ mm}$), 1.50 mm mid | 100 gf (0.98 N) | 2.0 A | 20 µin (0.51 µm) Au | **1,000,000** | $1.55 / $1.12 |
| **Mill-Max `7939-1-15-20-89-14-11-0`** | TH; **2.98 mm** max ($12.62\text{ mm}$ free, 1.50 mm mid) | 100 gf (0.98 N) | 8.8 A | 10 µin (0.25 µm) Au | **1,000,000** | $1.76 / $1.27 |
| **Mill-Max `0858-0-15-20-82-14-11-0`** | TH rugged; **2.28 mm** max ($9.60\rightarrow 7.32\text{ mm}$), 1.14 mm mid | 120 gf (1.18 N) | 9.6 A | 20 µin (0.51 µm) Au | **1,000,000** | $2.54 / $1.83 |
| **Mill-Max `0845-0-15-20-52-14-11-0`** | SMT **Omniball** (rolling ball); **1.52 mm** max | 72 gf (0.71 N) | 10.4 A | 20 µin (0.51 µm) Au | **1,000,000** | $4.70 / $3.40 |
| **Preci-Dip `90224-AS`** | TH; **2.00 mm** max ($7.90\rightarrow 5.90\text{ mm}$) | 92 gf (0.90 N) | 3.0 A | 10 µin (0.25 µm) Au | **40,000** | $1.15 / $0.83 |
| **Harwin `P70-2200045`** | TH; **0.80 mm** max ($7.20\rightarrow 6.40\text{ mm}$) | 99 gf (0.97 N) | 2.0 A | 16 µin (0.41 µm) Au | **10,000** | $1.14 / $0.82 |
| **Bourns `70ADJ-2-ML1G`** | SMT 2-pos modular; ~0.8–1.0 mm working travel [est] | ~80–100 gf [est] | 3.0 A [est] | 30 µin (0.76 µm) Au | **50,000** [web summary] | $1.49 / $1.07 (2-pin) |

* **Effect of sideways sliding (Option A vs. Option B):** Datasheet cycle ratings assume **pure axial compression**. Mill-Max application notes (`Can a Pogo Pin Take a Side Load?`) warn that lateral wiping forces tip the plunger against the barrel mouth, causing binding, brass galling, bent plungers, and rapid gold wear-through at the contact apex (cutting life from $10^6$ to **$10^3\text{–}10^4$ cycles** [estimated]). Mill-Max's rolling-ball `0845` Omniball tolerates lateral translation, but its $1.52\text{ mm}$ max stroke [datasheet] falls short of the $2.70\text{ mm}$ stack [calculated]. **Option B removes lateral sliding**, restoring the full **333× margin** ($1,000,000 / 3,000$ cycles [calculated], high confidence) for `7939` / `0919`.
* **Target pad / ring plating life:**
  * **JLCPCB standard ENIG ($0.05\text{–}0.10\text{ }\mu\text{m}$ soft immersion gold over Ni):** Under Option A's $19\text{–}75\text{ mm}$ sliding scrub at 100 gf, ENIG wears through to oxidizing nickel in **<100 cycles** [estimated, web summary] (**0.03× margin — guaranteed failure**). Even under Option B's axial micro-wipe, ENIG is marginal (**~300–1,000 cycles** [estimated]).
  * **Electroplated Hard Gold ($0.75\text{–}1.27\text{ }\mu\text{m}$ Co-hardened Au):** Survives **5,000–10,000+ sliding cycles** (A) and **>50,000 axial cycles** (B) [estimated]. However, JLCPCB restricts standard hard gold to straight edge fingers, making concentric hard-gold rings a costly custom fab order.
  * **Carbon ink / solid brass / Ni / 316SS:** Carbon ink has high resistance ($10\text{–}50\text{ }\Omega$ [estimated], dropping $2\text{–}10\text{ V}$ at $0.2\text{ A}$ — unusable). Bare brass tarnishes in moist air; 316 stainless steel forms a passive $\text{Cr}_2\text{O}_3$ film ($>100\text{ m}\Omega\text{–}1\text{ }\Omega$ at 100 gf [estimated]).
  * **Best target for Option B:** Solder discrete turned brass target discs plated with $10\text{–}20\text{ }\mu\text{in}$ gold over nickel—**Mill-Max `1618-0-57-15-00-00-03-0`** ($\varnothing 2.99\text{ mm}$, $0.64\text{ mm}$ high, $0.68/$0.49 [datasheet]) or **`2036-3-57-15-00-00-03-0`** ($\varnothing 5.99\text{ mm}$, $1.40\text{ mm}$ high, $1.23/$0.89 [datasheet])—onto a standard HASL/ENIG JLCPCB board. Zero custom plating; >10,000-cycle axial life (**>3.3× margin** [estimated], high confidence).

---

### 3. Reliability, Pin Placement & Failure Mode Ranking

* **Which side carries the pins?** Put the **spring pins inside the TUBE** (pointing up, recessed $4\text{ mm}$ below the tube rim) and the **flat gold target discs on the CAP disc** (pointing down).
  * *Why:* The cap is taken off wet and set down on docks, gravel, and car roofs; pins on the cap will snag rags, pick up sand in their barrels, and bend. Inside the tube, pins are shielded by the tube wall, and electronics in the tube keep them **switched off (0 V)** whenever the cap is removed—eliminating wet-finger/key shorts and electrolytic corrosion while open.
* **Electrical robustness:** Initial contact resistance is $\le 20\text{ m}\Omega$ [datasheet]. Two parallel pins per pole ($2\times +12\text{ V}$, $2\times\text{GND}$) halve resistance to $10\text{ m}\Omega$ ($2\text{ mV}$ drop, $0.4\text{ mW}$ at $0.2\text{ A}$ [calculated]). Rowing strokes ($40\text{ spm} = 0.67\text{ Hz}$ [measured/known]) and hull slap cause micro-fretting; at $100\text{ gf}$ ($0.98\text{ N}$) per pin $\times 4\text{ pins} = 3.9\text{ N}$ total [calculated], acceleration $>40\text{ g}$ is required to unseat a $1\text{ g}$ plunger [calculated]. Add a **$100\text{ }\mu\text{F}$, 25 V electrolytic/MLCC hold-up capacitor** on the cap disc: at $0.2\text{ A}$, $C = I \cdot \Delta t / \Delta V$ bridges a $1\text{ ms}$ dock-knock bounce with only **$2.0\text{ V}$ droop** ($12\text{ V} \rightarrow 10\text{ V}$) [calculated], preventing visible flicker.

| Rank (Option B) | Failure Mode | Likelihood / Severity (B) | Effect in Option A (for contrast) | Mitigation in Option B |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Saltwater / condensation galvanic & electrolytic corrosion** under 12 V DC bias | Med / High (dissolves Au breaches & Ni underplate in minutes if wet + live) | **Critical #1** (wide exposed concentric tracks stay wet) | Reed switch keeps pins at **0 V** until cap is clamped; internal gasket sits *outside* pins; coat targets with **Nye Nyogel 760G** dielectric grease; current-limit boost output to 0.35 A (PTC/foldback). |
| **2** | **Water leak at cut-cap / keyed-disc gasket** | Med / High (floods charger & battery) | Low (factory one-piece cap seal) | Keep tube rim uncut; internal PCB key; $2\text{ mm}$ Shore 40A silicone gasket; captive pedestal lip seal. |
| **3** | **Fretting / contamination (sand, salt crystals) raising $R_c$** | Low–Med / Med (flicker or warm contact) | High (grit ploughs circular grooves into rings) | **2 redundant pins per pole** (4 pins total); flat wipeable target discs on cap; $100\text{ }\mu\text{F}$ cap-side hold-up. |
| **4** | **Plunger bending, side-load binding, or plating wear-out** | Low / High | **Critical #2** (sideways scrub bends plungers & strips ENIG in <100 cyc) | Pure axial motion via keyed disc + PTFE slip washer; TH pins (`7939`) recessed $4\text{ mm}$ below rim; discrete Mill-Max gold target discs. |
| **5** | **Accidental shorting or 180° reverse polarity** | Low / Med | High (sweeping pins bridge rings if off-centre; keys short live pins) | Zero voltage when cap off (reed switch); asymmetric mechanical key + cap-side Schottky bridge (`LMB16S-TP`) + 0.35 A current limit. |

---

### 4. Alternatives in the Same Family

| Contact Type | Real Example | Stroke | Lateral Tolerance | Corrosion / Vibration | Assessment for Option B |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Turned Pogo Pins** | Mill-Max `7939-1-15-20-89-14-11-0` [datasheet] | **3.0 mm** | Poor (needs Option B axial mate) | 10–20 µin Au over Ni; stainless/BeCu spring | **CHOSEN:** Fits 2.7 mm stack cleanly, compact footprint, 1M axial cycles, 100 gf force. |
| **Stamped Leaf / Shield Fingers** | Harwin `S7051-42R` ($6.0\text{ mm}$ H, $0.53/$0.39) [datasheet] | ~1.5–2.0 mm [est] | Good along beam, snags across beam | Flash gold only [datasheet]; fatigue relaxation | Flash gold wears fast in marine air; stroke is tight for 2.7 mm stack. Second choice. |
| **Flashlight Coil Springs** | Keystone `240` / `211` ($0.12–$0.15) [datasheet] | 4–8 mm [est] | Scrubs & buckles sideways | Nickel-plated piano wire (rusts in salt spray) | Great for 1-pole axial battery tailcaps; bulky and corrosion-prone for 2-pole 12 V marine joints. |
| **Wave Springs / Battery Leafs** | Keystone `1017-1` leaf ($0.20) [datasheet] | 2–4 mm [est] | Moderate | Nickel-plated steel | High force (>3–5 N), poor noble plating for low-current wet marine duty. |
| **Miniature Capsule Slip Rings** | 2–6 ch Au-Au capsule ($10–$30 [web summary]) | 0 mm axial (needs floating mount) | 360° continuous | IP51 typical (IP67 >$100) [web summary] | Solves rotation only if wires unplug when cap comes off—defeats cable-free cap removal. |

---

### 5. Manufacturing Difficulty & Cost (1–10 vs. 100 Units)

* **Fixing boards to polyolefin (HDPE/PP):** Structural adhesives (epoxy, cyanoacrylate, silicone) fail on low-surface-energy HDPE/PP (~30 dyn/cm) without flame/primer treatment (`Loctite SF 770`). **Do not rely on glue.** Capture the tube's horizontal contact daughterboard mechanically: slot it onto two vertical tabs at $y=0$ of the $55\times 109\text{ mm}$ main PCB (soldered at $90^\circ$ via castellated/tab-in-slot pads) and rest a 3D-printed PETG/ASA upper collar against the tube's inner rim shoulder or retain it with two M2.5 radial stainless countersunk screws + O-rings through the upper 15.9 mm thread-overlap zone (hidden under the cap).
* **Passing light wires watertight through the cap disc:**
  * *1–10 units:* Drill a central hole in the PETG/ASA printed cap disc, pass the light's jacketed 2-core cable through an IP68 M12 polyamide cable gland (**Amphenol `AIO-CSM12`**, $2.19/$1.58 [datasheet]) or an O-ring compression boss under the bolted light base, and backfill the disc's internal wire pocket with 2-part polyurethane/epoxy potting compound.
  * *100 units:* MJF Nylon-12 (PA12) printed cap disc (watertight when vapour-smoothed/epoxy-potted), 2-bolt light fastener pattern sealed with EPDM sealing washers, and potted wire entry directly under the light base (no separate gland needed).
* **What is easy vs. hard:**
  * *Easy:* JLCPCB 2-layer HASL/ENIG contact PCBs (~$0.50 each at qty 100 [estimated]); soldering TH pins (`7939`) and SMT target discs (`2036`).
  * *Hard:* Cleanly boring the $\varnothing 49\text{ mm}$ aperture in the ribbed PP screw cap without concentricity runout (use a 3D-printed collet chuck + stepped Forstner/lathe boring jig); keeping potting resin off the gold target discs.

| Item (Option B Incremental Joint Cost) | 1–10 Prototypes (per unit) | 100 Production Units (per unit) | Basis |
| :--- | :--- | :--- | :--- |
| 4× Mill-Max `7939-1-15-20-89-14-11-0` TH pins | $5.99 ($1.50 ea @ 10) | $5.09 ($1.27 ea @ 100) | [datasheet, DigiKey] |
| 4× Mill-Max `1618-0-57-15-00-00-03-0` target discs | $2.32 ($0.58 ea @ 10) | $1.97 ($0.49 ea @ 100) | [datasheet, DigiKey] |
| Tube daughterboard + cap target PCB (JLCPCB) | $2.00 (amortised min order) | $0.80 | [estimated] |
| Keyed cap pedestal disc + tube keying collar + PTFE washer | $3.50 (in-house FDM PETG + washer) | $4.50 (outsourced MJF PA12 + laser PTFE) | [estimated] |
| Silicone flat gasket + epoxy potting + `LMB16S-TP` + reed/magnet | $3.80 | $2.15 (`59170` $0.78 + `LMB16S` $0.28 [datasheet] + gasket) | [datasheet + estimated] |
| **Total added joint BOM (excl. light & main board)** | **~$17.60 / unit** + ~35 min labour [est] | **~$14.50 / unit** (or **$8.80** with 2 pins+2 discs) + ~12 min labour [calc/est] | |

---

### 6. Switching: Loosening the Cap vs. Sealed / Magnetic Switch

* **Do NOT use pogo-pin make/break as the switch, and do NOT loosen the cap on the water to switch off.**
  1. Breaking 12 V DC at the spring pins arcs and electrolyzes any salt moisture film right at the moment the gasket unseals.
  2. Carrying a rowing shell to the dock with a loosened cap invites water ingress into the USB charging cavity and risks losing the cap overboard.
  3. Remember field history: the lid-pressed Baolian lever microswitch is the **#2 field failure** (`rowkraft_nav_board_2026-12-09.md`).
* **Recommended hybrid switching:**
  1. **Automatic cap-off safety interlock (mandatory):** Put a moulded SMD reed switch (**Littelfuse `59170-1-S-00-D`**, $1.11/$0.78 [datasheet]) on the tube board and a tiny $\varnothing 4\times 2\text{ mm}$ NdFeB magnet potted in the keyed cap disc. The reed enables the 12 V boost converter (`EN` pin, $\mu\text{A}$ control current, zero contact wear) *only* when the cap disc is seated within $3\text{ mm}$ of home. Unscrewing the ring automatically kills 12 V before the gasket opens or charging starts.
  2. **On-water control (recommended for 100 units):** Add a rotatable external magnetic collar ring (or a second magnet parking notch / Hall sensor through the unpierced translucent tube wall) so rowers can switch the light off on the trailer or dock **without cracking the waterproof cap seal** and without drilling any switch hole through the tube.

---

### 7. Cheap Bench Test Plan

**Biggest uncertainty:** Whether a bored-out RowKraft PP screw cap clamping a 3D-printed keyed pedestal disc over the $1.55\text{ mm}$ HDPE tube rim stays watertight under thermal shock without twisting the disc out of its $\pm 1^\circ$ alignment or stripping the cut cap.

* **Setup (~$25, 1 afternoon):** Bore one real cap to $\varnothing 49\text{ mm}$ in a printed jig. Print the PETG keyed disc (with $70\text{ mm}$ dummy top plate and a laser-pointer/protractor line), PTFE slip washer, and PCB-keyed tube collar. Fit 4× `7939` pins, 4× `1618` target discs, a $2\text{ mm}$ silicone gasket, dry tissue + cobalt-chloride moisture strip inside, and wire a 12 V, $60\text{ }\Omega$ ($0.20\text{ A}$) load.
* **Protocol:**
  1. **500 wet hand-tighten cycles** (dipping cap threads and rim in 3.5% NaCl saltwater every 25 cycles), recording resting laser angle at 2 m distance every 50 cycles.
  2. **Thermal & dunk test:** Bake closed assembly at $+55^\circ\text{C}$ for 1 h, plunge immediately into $0^\circ\text{C}$ ice water to $0.3\text{ m}$ depth for 30 min (internal vacuum pulls hardest on the gasket).
  3. **Shock test:** 50× $15\text{ g}$ wooden-block dock knocks while logging cap-side voltage on an oscilloscope ($1\text{ ms/div}$).
* **Pass / Fail Limits:**
  * **Alignment:** Resting heading stays within **$\pm 1.5^\circ$** across all 500 cycles, and cut cap shows zero stress-whitening or thread jumping up to **$3.5\text{ N}\cdot\text{m}$** hand torque.
  * **Sealing:** Zero water droplets or moisture-strip colour change inside after hot-to-ice-water dunk.
  * **Electrical:** Total loop contact resistance stays **$<100\text{ m}\Omega$** ($<20\text{ mV}$ drop at $0.20\text{ A}$), zero green/black corrosion on targets, and zero load dropouts $>0.1\text{ ms}$ (or $>1.0\text{ V}$ droop with $100\text{ }\mu\text{F}$ fitted).

---

### 8. Final Verdict

**Reject Option A** (one-piece rotating cap with concentric rings): $6^\circ\text{–}12^\circ$ heading drift per $0.1\text{ mm}$ of gasket set violates COLREG forward sector alignment, and $9\text{–}75\text{ mm}$ lateral pin scrub destroys standard plungers and ENIG pads.

**Conditionally Recommend Option B** for prototypes and 100-unit builds:
* **Exact configuration:** Two-piece canning-jar closure (bored PP clamping ring + PTFE slip washer + internally PCB-keyed PA12/PETG pedestal disc holding the 70 mm light above the cap + $2\text{ mm}$ Shore 40A silicone rim gasket).
* **Contacts:** **4× Mill-Max `7939-1-15-20-89-14-11-0`** through-hole pins (**3.0 mm max stroke, 1.5 mm nominal compression, 100 gf / 0.98 N force each**, $10\text{ }\mu\text{in}$ Au) mounted in the **tube** (recessed 4 mm, $2\times +12\text{ V}$ at $r = 8\text{ mm}$, $2\times\text{GND}$ at $r = 15\text{ mm}$ on fixed keyed angles [calculated]), mating axially onto **4× Mill-Max `1618-0-57-15-00-00-03-0`** ($\varnothing 3.0\text{ mm}$, $10\text{ }\mu\text{in}$ Au) or `2036-3-57-15-00-00-03-0` ($\varnothing 6.0\text{ mm}$) discrete target discs on the **cap disc**, lubricated with Nyogel 760G, switched cold via a `59170-1-S-00-D` reed interlock, buffered by $100\text{ }\mu\text{F}$, and reverse-protected by an asymmetric key + `LMB16S-TP` Schottky bridge.
* **What would change my mind:**
  1. If the bored PP cap cracks or jumps threads below $3.5\text{ N}\cdot\text{m}$ in the §7 bench test, 3D-print/machine a thicker custom PA12 clamping ring instead of cutting the stock cap.
  2. If battery capacity has $\sim 1\text{ W}$ of spare margin (e.g. shorter runtime target or twin 18650s), switch immediately to **Option C (inductive wireless coupling across a sealed keyed disc)** to eliminate contacts and salt corrosion altogether.

---

### Sources & URLs Accessed
*(Local repository documents read directly; external specifications retrieved via DigiKey API tool and web search summaries—no raw web URLs were inventively cited beyond returned product/datasheet records.)*
* Repository files read: [AGENTS.md](../../AGENTS.md), [tube_measurements_2026-12-12.md](tube_measurements_2026-12-12.md), [rowkraft_nav_board_2026-12-09.md](rowkraft_nav_board_2026-12-09.md), [switch_lever_height_2026-12-12.md](switch_lever_height_2026-12-12.md), [enclosure_test_plan.md](enclosure_test_plan.md), [design.json](../../designs/d18650/design.json).
* DigiKey product records & linked datasheets queried (2026-12-15):
  * Mill-Max `0919-0-15-20-89-14-11-0`: `https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/0919-0-15-20-89-14-11-0/6193088`
  * Mill-Max `7939-1-15-20-89-14-11-0`: `https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/7939-1-15-20-89-14-11-0/27791162` (`https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7528/54_7939-1-15-20-89-14-11-0.pdf`)
  * Mill-Max `0858-0-15-20-82-14-11-0`: `https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/0858-0-15-20-82-14-11-0/7667985`
  * Mill-Max `0845-0-15-20-52-14-11-0` (Omniball): `https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/0845-0-15-20-52-14-11-0/21777615`
  * Mill-Max `1618-0-57-15-00-00-03-0` & `2036-3-57-15-00-00-03-0` (Target Discs): `https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/1618-0-57-15-00-00-03-0/12323665`, `https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/2036-3-57-15-00-00-03-0/14307097`
  * Preci-Dip `90224-AS`: `https://www.digikey.com/en/products/detail/preci-dip/90224-AS/5451911`
  * Harwin `P70-2200045` & `S7051-42R`: `https://www.digikey.com/en/products/detail/harwin-inc/P70-2200045/6211186`, `https://www.digikey.com/en/products/detail/harwin-inc/S7051-42R/3131057`
  * Bourns `70ADJ-2-ML1G`: `https://www.digikey.com/en/products/detail/bourns-inc/70ADJ-2-ML1G/2537935` (`https://www.bourns.com/docs/Product-Datasheets/70adm.pdf`)
  * Keystone `240`, `211`, `1017-1`: `https://www.digikey.com/en/products/detail/keystone-electronics/240/8627058`, `https://www.digikey.com/en/products/detail/keystone-electronics/1017-1/4499386`
  * Littelfuse `59170-1-S-00-D` (Reed Switch): `https://www.digikey.com/en/products/detail/littelfuse-inc/59170-1-S-00-D/1237238`
  * MCC `LMB16S-TP` (Schottky Bridge): `https://www.digikey.com/en/products/detail/mcc-micro-commercial-components/LMB16S-TP/10398852`
  * Amphenol `AIO-CSM12` (IP68 M12 Gland): `https://www.digikey.com/en/products/detail/amphenol-industrial-operations/AIO-CSM12/3904956`
