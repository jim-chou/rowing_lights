# RowKraft KraftLight Beacon: board reverse-engineering (from public photos)

Date: 2026-12-09. Sources are RowKraft's own pages and images only. Nothing was downloaded; the images were viewed and zoomed in the browser. Confidence tags:
- **[seen]**: directly visible in a photo or stated in page text.
- **[inferred]**: follows from what is seen, plus normal engineering practice.
- **[guess]**: plausible, but not supported by direct evidence.

Context: every design in this repo is a drop-in replacement for this board, in RowKraft's enclosure. The one deliberate change is that the lid-pressed lever microswitch is replaced by a sealed manual switch. (Since 2026-12-17 d18650 uses a lid-pressed lever switch again, an Omron V-154-1C25: DA-30.)

This report complements the Rowkraft section of `enclosure_optics_2026-12-09.md` (§R1–R6). Several items here corrected that report (§9); the corrections have been applied there and its §R3 figures regenerated.

## 1. Sources used

| # | URL | What it shows |
|---|---|---|
| S1 | https://rowkraft.com/the-kraftlight-beacon/ | Product page: "12 super bright LED's", USB rechargeable, at least 8 h per charge, yellow charging LED, "twist the cap closed" to turn on, lid gasket, floats, "just over 4 ounces", 1-mile claim |
| S2 | https://rowkraft.com/shop/kraftlight-beacon/ | Shop page: "burn bright for 8 hours", "polyurethane shell is waterproof", shipping box 6×3×3 in, $55 for the complete light (board in its enclosure). A replacement board alone is $35. |
| S3 | https://rowkraft.com/support/ | FAQ. Charging: remove the lid and plug a USB cable into the socket "on the top of the circuit board"; the yellow LED is on while charging and off when complete. Use and care: twist the cap closed to turn on. Re-glue the gasket with E6000. Dry a wet board with rice. CorrosionX on the boards and dielectric grease on socket and cord ends. |
| S4 | https://rowkraft.com/shop/beacon-replacement-parts/ | Parts list: bow board (red and green), stern board (white), enclosure base, lid with gasket, charging bus, charging cord, charging plug |
| S5 | https://rowkraft.com/wp-content/uploads/image.png (2048×1152, on S4) | Bare bow board mid-assembly, LED face up; other boards on the bench have untrimmed leads. Silkscreen "RowKraft LLC Beacon rowkraft.com (c)2012". White mask, gold (ENIG) pads. |
| S6 | https://rowkraft.com/wp-content/uploads/20230216_185430-scaled.jpg (on S4) | **Key photo.** A lit bow board, both faces. Red face: USB-B socket, yellow LED, charger parts. Green face: microswitch and LiPo pouch. |
| S7 | https://rowkraft.com/wp-content/uploads/20230216_185543-scaled.jpg (on S4) | The same views for a lit stern board (white LEDs on both faces) |
| S8 | https://rowkraft.com/wp-content/uploads/20221010_2130541-scaled.jpg (on S4) | Charging cord: **USB-A to full-size USB-B** (printer-style cable) |
| S9 | https://rowkraft.com/wp-content/uploads/20230216_183930-1-scaled.jpg (on S4) | Charging bus: a generic 10-port "USB Charger" brick on an IEC C7 mains lead |
| S10 | https://rowkraft.com/wp-content/uploads/20230216_184103-scaled.jpg (on S4) | Enclosure base alone: white tube, external thread, **moulded fin at the closed end** |
| S11 | https://rowkraft.com/wp-content/uploads/20230216_184139-, 184154-, 184204-scaled.jpg (on S4) | Lid outside (label) and inside: a black ring gasket around a white liner disc, with no contacts or magnet |
| S12 | https://rowkraft.com/shop/charging-stations-for-rowkraft-beacon-lights/ ; image https://rowkraft.com/wp-content/uploads/PXL_20260708_220946135-scaled.jpg | 3D-printed dock holding 10 bare boards, USB end down. The page says the boards must be taken out of the enclosures to charge. Serial labels such as "BOW0922TK310", "STERN0922TK168". |
| S13 | https://rowkraft.com/wp-content/uploads/Rowkraft_0021.jpg , o27t1jph.png , Image-1-1536x468.jpg | Lit lights in use: red/green halves split by the board, 3 hot spots per column, fin at the closed end |

## 2. Board

| Item | Finding | Conf. |
|---|---|---|
| Shape | Rectangle with rounded corners. One plain mounting/tie hole near the USB end. | seen |
| Size | **Measured on a real board: 55 × 109 mm** (each rounded down to the whole mm, so 55–56 × 109–110 mm); our boards use this outline. The photo estimate below came out about 5–10% small. Photo estimate: about 50 × 95–104 mm (±10%). I scaled it two ways. The 603450 cell (34 × 50 mm, its label is legible in S6) gives about 54 × 104 mm. The USB-B housing (12 mm wide) gives about 41–48 mm wide. The two disagree because of perspective. | inferred |
| Mounting in the tube | The board runs along a diameter, with its long axis along the tube axis. Board width is about the same as the tube ID, so the tube wall (or moulded guide ribs; faint longitudinal lines show in S10) locates the board edges. The USB end and switch sit under the lid. | inferred |
| Colour and finish | **White solder mask, black silkscreen, gold (ENIG) pads**. Large copper pours under the mask on both faces. | seen |
| Layers | 2 layers: plated through-holes, with tracks visible through the mask on both faces. No sign of inner layers. | inferred |
| Thickness | Looks like the standard 1.6 mm. | guess |
| Same PCB for bow and stern | Yes. The stern board (S7) carries the same "Green"/"Red" resistor labels and the same artwork. Only the LED colours differ. | seen |
| Assembly | All through-hole except one SOT-23-5. Hand-soldered; "hand-assembled in Ann Arbor". Serial-number sticker on the green/battery face (S12). | seen |

## 3. LEDs

| Item | Bow (red/green) | Stern (white) | Conf. |
|---|---|---|---|
| Count | 6 red on one face, 6 green on the other (12 total, matching "12 super bright LED's") | 6 white per face, 12 total | seen |
| Type | **5 mm straw-hat (flat wide dome), water-clear**, through-hole, seated flush on the board | Same | seen |
| Arrangement per face | **2 columns × 3**. The columns sit about 6 mm in from each long edge, so they are about 38 mm apart (±19 mm from the tube axis). Rows are about 20–26 mm apart along the board. The two columns are slightly staggered along the length. Each LED on one face has the lead pair of an LED on the other face next to it, so the two faces' LEDs sit side by side, not back to back. | Same | seen (geometry ±15%) |
| Facing | Perpendicular to the board, i.e. abeam to port and to starboard. No forward-facing LEDs, so "dead ahead" relies on the diffusing wall (see enclosure report §R4). | Same | seen |
| Green wavelength | Looks blue-green in S6 (typical InGaN 520–525 nm) | n/a | guess |
| Charge indicator | **Yellow diffused 5 mm round LED**, standing at the USB-end corner, labelled "On: Charging / Off: Complete" | Same | seen |

## 4. Driver topology

**Resistor-limited, straight from the cell, with one resistor per colour bank: [seen + inferred].**
- There is one axial resistor labelled "**Red**" next to the red bank and one labelled "**Green**" next to the green bank (S5, S6). On the stern board the same two positions drive the two white banks.
- With a 3.0–4.2 V Li-ion cell and LED Vf of about 2.0 V (red) or about 3.0 V (green/white), two LEDs in series cannot light. So each bank must be **6 LEDs in parallel on one shared resistor** [inferred, strong].
- There is no inductor, no driver IC and no transistor. The only IC is the SOT-23-5 charger. So this is not a CCS and not a boost/buck [seen: no such parts on either face].
- Resistor values: the bands are not readable at the photo resolution. "Red" may be brown-green-black-gold (15 Ω), but that is a [guess]. At 15 Ω the red bank alone would draw about 115 mA, which does not square with "at least 8 h" from 1000 mAh unless the green bank draws very little. Treat the value as unknown and measure it (enclosure report §R6 step 4).
- The six LEDs in each bank share one resistor, so current sharing depends on Vf matching [inferred]. With straw-hats from one bin this is acceptable but not tight.

## 5. Battery, charging, protection

| Item | Finding | Conf. |
|---|---|---|
| Cell | **1 × LiPo pouch, label "Li-ion 603450 3.7V 1000mAh"** (6 × 34 × 50 mm). It lies flat on the green face, below the switch. | seen |
| Retention | A wire/cable tie threaded through two board holes across the pouch | seen |
| Connection | Red/black flying leads soldered to through-holes marked "BLACK" and "RED" | seen |
| Cell protection | No protection IC or FETs on the board. The yellow Kapton-taped top of the pouch is where the usual PCM board sits, so protection is probably the cell's own PCM (OV about 4.25 V, UV about 2.5–3.0 V, OC). | inferred |
| Charge port | **Full-size USB-B receptacle, through-hole**. The shield tabs are bolted with M2–M2.5 screws and nuts (S6, S7). It is not sealed and sits inside the enclosure under the lid. The supplied cord is USB-A to USB-B (S8). | seen |
| Charging method | Lid off, cord into the board. For fleet charging the boards come out of the tubes and stand USB-down in a 3D-printed dock, fed from a 10-port 5 V USB brick (S9, S12). There is no magnetic or sealed connector. | seen |
| Charge IC | **SOT-23-5**, with **2 axial resistors** (PROG and LED-limit), **2 small radial electrolytic capacitors** (VIN and VBAT bulk) and the yellow STAT LED. This is the classic MCP73831/2 (or TP4054/LTC4054-class) linear 1-cell charger. The 2012-era hobbyist origin points to the **Microchip MCP73831** reference circuit. "On while charging, off when complete" fits either part's STAT/CHRG output. | part count and package seen; IC identity inferred; exact part guessed |
| Charge current | Probably 250–500 mA (1000 mAh cell, PROG resistor unknown), giving about 2.5–4 h to full | guess |
| Input protection | No fuse, TVS or reverse-polarity part visible | seen (absence) |

## 6. Switching and modes

- **Lid-actuated microswitch [seen]:** a large lever snap-action microswitch, moulded "BAO LIAN" (Baolian), with terminals marked 1/2/3 (SPDT). It is screwed to the green/battery face at the USB end, and its bent-wire hinge lever sticks out past the board edge.
- **How it works [inferred]:** screwing the lid down presses the lever with the lid's inner liner disc, which closes the COM–NO contact and connects the cell to both LED banks. That matches "twist the cap closed to turn it on". With the lid off the light is off, so it is always off while charging.
- **Sealing:** none at the switch, which is unsealed, as is the USB-B socket. The only sealing is the lid gasket.
- **Modes:** one mode, steady on. No flash, no dimming, no low-battery indication.
- **Lockout:** none.
  - If the lid is left closed in storage, the light runs until the cell PCM cuts off [inferred]. That would explain the FAQ's storage and charging advice.
  - There is also green masking tape on the switch body and near the yellow LED (S6, S7). It may hold the lever or insulate leads; its purpose is unclear [seen; purpose guessed].

## 7. Current, power and the 1 nm requirement

**Budget from stated figures:** 1000 mAh nominal (about 950 mAh usable to the PCM cut-off), "at least 8 h".

| Quantity | Estimate | Basis |
|---|---|---|
| Average cell current | **≤ 120 mA** (about 110–120 mA) | 950 mAh / 8 h |
| Split, bow board | Red bank about 60–70 mA (10–12 mA per LED), green bank about 40–50 mA (6–8 mA per LED) | Resistor drive at about 3.7 V. Green gets less current for the same resistor because of its higher Vf. |
| Stern board | About 55–60 mA per white bank (about 9–10 mA per LED) | Same budget |
| Power from the cell | About 0.44 W (120 mA × 3.7 V) | |
| Power into LEDs | Red about 0.13 W, green about 0.13 W | Vf × I |
| Driver efficiency | **About 55–60 %**. The rest is burned in the two resistors. | |
| Drift over the run | Red current falls about 40–45 % from 4.2 V to 3.5 V. Green/white current falls about 60–80 %, so most of the brightness is lost late in the run. | Resistor drive with Vf near Vbat |

**Against COLREGs 1 nm (0.9 cd per sidelight, Annex I with K = 0.8):**
- The enclosure report (§R3, with the corrected geometry) finds that with a natural PP/HDPE wall (T ≈ 0.6) and the white board as reflector, each LED needs I0 ≥ 0.35 cd for 0.9 cd abeam.
- Red straw-hats rated 0.8 cd at 20 mA give about 0.40–0.48 cd at 10–12 mA, and about 0.34–0.41 cd after the thermal derate (the enclosure report's end-of-run case, 9.6 mA, gives 0.33 cd and 0.83 cd abeam). That is **just enough abeam at mid-run, marginal at the end, and not enough dead ahead** (about 0.5 × abeam).
- Green does better early in the run, because InGaN gives more cd per mA. Late in the run green falls further than red because its Vf is close to Vbat.
- The "1 mile" claim is best read as statute miles (0.63 cd), abeam, early in the charge. That reading agrees with the enclosure report.

**Scaling to our 18650 at the same light output:**
- Same light at ~0.45 W: about 25 h from a 3000 mAh cell.
- Same 8 h: about 3× the current is available. A constant-current driver would also remove the decay over the run.

## 8. Best-guess schematic

```
                USB-B (TH, unsealed)                        SOT-23-5 linear charger
   VBUS 5V ───┬─────────────────────────────────────────►  VDD      (MCP73831-class) [inferred]
              │                                              │
             C1 (radial elec., ~4.7-10 µF)                 PROG ──R_PROG (axial, ~2-4 kΩ) ── GND
              │                                              │
   GND ───────┴──────────────────────────────────────────── VSS
                                                             │
   VBUS ── R_STAT (axial, ~470 Ω-1 kΩ) ── LED_Y (yellow 5 mm) ── STAT   (lit while charging)
                                                             │
                                                           VBAT ──┬── C2 (radial elec.) ── GND
                                                                  │
                                          "RED"/"BLACK" pads ─────┤
                                                                  │
                                       LiPo 603450 1000 mAh (with own PCM) [seen/inferred]
                                                                  │
                                              SW1 Baolian lever microswitch (COM–NO),
                                              closed by the lid [seen/inferred]
                                                                  │
                                                         V_SW ────┴──────────────┐
                                                           │                     │
                                                      R_RED "Red"           R_GRN "Green"
                                                      (axial, ? Ω)          (axial, ? Ω)
                                                           │                     │
                                          ┌──┬──┬──┬──┬──┐ │       ┌──┬──┬──┬──┬──┐ │
                                          D1 D2 D3 D4 D5 D6 (red)  D7 ... D12 (green)
                                          6 × straw-hat in parallel    6 × straw-hat in parallel
                                          (port face)                  (starboard face)
                                          │  │  │  │  │  │          │  │  │  │  │  │
   GND ───────────────────────────────────┴──┴──┴──┴──┴──┴──────────┴──┴──┴──┴──┴──┴──
   (Stern board: identical, with 12 white LEDs on both banks.)
```

**Parts list (one board)**

| Ref | Part | Qty | Conf. |
|---|---|---|---|
| J1 | USB-B receptacle, through-hole, right-angle, bolted shield tabs | 1 | seen |
| U1 | 1-cell Li-ion linear charger, SOT-23-5 (MCP73831T-2xxI/OT or TP4054 class) | 1 | package seen, part guessed |
| C1, C2 | Radial aluminium electrolytic, about 5 mm diameter (value unreadable; 4.7–10 µF typical) | 2 | seen (values guessed) |
| R1, R2 | Axial carbon-film ¼ W: PROG and STAT-LED resistors | 2 | seen (values unknown) |
| LED_Y | 5 mm yellow diffused round LED | 1 | seen |
| R_RED, R_GRN | Axial carbon-film ¼ W bank resistors, silkscreen "Red" and "Green" | 2 | seen (values unknown) |
| D1–D12 | 5 mm straw-hat, clear: 6 red + 6 green (bow) or 12 white (stern) | 12 | seen |
| SW1 | Baolian lever snap-action microswitch, SPDT, screw-mounted | 1 | seen |
| BT1 | LiPo pouch 603450, 3.7 V 1000 mAh, with wire leads and integral PCM | 1 | seen (PCM inferred) |
| — | Wire/cable tie for the cell; screws and nuts for J1 and SW1 | — | seen |
| PCB | 2-layer, 55 × 109 mm (measured, rounded down), white mask, ENIG | 1 | seen/measured |

## 9. Corrections to the enclosure report (§R1–R2; applied 2026-12-09)

1. **The clip blade is moulded on the enclosure, not the PCB.**
   - S10 shows the base sold on its own with a flat fin on the closed end. S13 shows the same fin on lit units.
   - The board stays fully inside the tube. §R1 ("board protrudes from the closed end as the clip blade") should be revised.
2. **Dimensions are a little larger than assumed.**
   - Scaling from the legible 603450 cell puts the board at about 50–54 × 95–104 mm, against about 90 × 50 mm in §R2. A real board measures 55 × 109 mm (rounded down to the whole mm), so even the corrected photo estimate was a little small.
   - The LED columns are about ±19 mm off axis (not ±16), with a row pitch of about 20–26 mm (not 19).
   - The tube ID must be at least the board width, so at least 55 mm. Since our 55 mm boards are drop-in replacements, the enclosure report now uses our own model's tube, ID 57 mm and 115 mm long. The optics conclusions in §R3 do not change, because intensity does not depend on the diameter (§A4).
3. **Shell material.** The shop page (S2) calls it a "polyurethane shell".
   - The photos (thin wall, threaded neck, ribbed lid) look like a moulded polyolefin jar. The term may be used loosely. The §R6 transmission measurement settles it either way.
4. **Battery.** The 1000 mAh 603450 cell is now seen on the board. The earlier 1200 mAh figure was wrong or refers to an older build. The §R2 figure of about 150 mA average becomes **about 120 mA**.

## 10. Design choices, weaknesses, and ideas

**Worth borrowing**
- **The lid is the switch.** Sealing the light turns it on and opening it turns it off. No hole through the enclosure for a switch, and the light cannot be charged while on. Our replacement boards dropped this at first in favour of a sealed manual switch (d18650 went back to a lid-pressed lever switch on 2026-12-17, DA-30), because the lever switch is the second most common failure (below). A reed switch with a magnet in the cap would keep the lid-as-switch behaviour while sealed, if that is ever wanted.
- **The board is the septum.** LEDs on both faces of one white-mask PCB:
  - the board itself separates red from green;
  - it acts as a reflector (+20–35 %, enclosure report §R3);
  - it needs no extra optical parts.
- **One PCB for both bow and stern.** Only the LED colour (and probably the resistor values) changes.
- **Staggered LED pairs.** Each LED sits next to its opposite-face partner rather than behind it, so both faces can use through-hole straw-hats with no lead clash.
- **Fleet charging.** Serial-labelled boards stand in a dock on a multi-port 5 V brick. A club with 10+ lights would value a dock, or a multi-light charge lead.

**Field failures.** In our experience with these lights, the most common failures are:
1. **The USB-B socket stops charging.** This fits the unsealed, through-hole socket that is plugged and unplugged at every charge, inside a tube that gets wet (FAQ advice on CorrosionX and dielectric grease).
2. **The lid switch fails.** This fits the bent-wire lever microswitch, unsealed and held with tape.
3. **The battery fails**, a distant third.

So the two parts that wear and corrode, the charge port and the switch, matter far more than the cell. Our drop-in boards first replaced the lever switch with a sealed manual switch; d18650 has had a lever switch again since 2026-12-17 (DA-30). The charge port still sits inside RowKraft's enclosure, so it should be a sturdier, better-sealed socket than the bare USB-B.

**Weaknesses (avoid)**
- **Resistor drive from Li-ion.** About 55–60 % efficient, and brightness falls through the run, worst for green and white. This is the main reason the 1 nm compliance is marginal at the end of the charge. Our CC driver, or a linear CCS with low headroom, fixes it.
- **Six LEDs in parallel on one resistor.** Current hogging and uneven brightness, and one shorted LED takes down the bank.
- **Unsealed USB-B inside the tube, and the enclosure must be opened to charge.**
  - Every charge cycle is a chance for water and gasket damage.
  - The FAQ's advice on CorrosionX, dielectric grease, drying wet boards in rice and re-gluing gaskets suggests corrosion and water ingress happen in the field.
  - A sealed magnetic pogo-pin port or Qi charging through the cap would avoid opening the light.
- **No low-voltage cut-off on the board.** It relies on the pouch PCM. Leaving the lid closed in storage deep-discharges the cell. There is no low-battery warning.
- **No input protection** (no fuse, TVS or reverse-polarity part). No thermal or NTC input to the charger.
- **Large lever microswitch** with a hinge lever that bends, held on with tape (S6 and S7). It is mechanically fragile and takes a lot of board area.
- **No forward light and no sector cut-off.** The LEDs face only abeam. Dead ahead gets about 0.45× abeam intensity, and there is red/green spill across the bow (enclosure report §R4).
- **Green is probably 520–525 nm**, likely outside the COLREGs green chromaticity region.

## 11. What to check on a real unit

These add to enclosure report §R6. Both lists are now merged into [`enclosure_test_plan.md`](enclosure_test_plan.md), with the tube measurements added.
1. Read the bands, or measure, R_RED, R_GRN, PROG and STAT.
2. Read the SOT-23-5 marking code. Expected "KDxx" for MCP73831 or similar.
3. Check whether SW1 is wired COM–NO or COM–NC.
4. Measure the cell current at 4.1 V and at 3.6 V.
5. Measure the charge current and time.
6. Check for a PCM under the Kapton tape on the pouch.
