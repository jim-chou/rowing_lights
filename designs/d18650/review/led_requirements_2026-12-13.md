# d18650: LED requirements and LED choices against the measured tube (2026-12-13)

Written by Claude Fable 5.2 (`claude-fable-5-2`), run as a subagent; the effort level was not shown to the model. A paper review: nothing here was measured by this review, and no file other than this one was changed.

**Why now.** The RowKraft tube was measured on 2026-12-12 (`common/enclosure/tube_measurements_2026-12-12.md`): 56.3 ± 0.25 mm inside, wall 1.55 ± 0.25 mm, an opaque cap over the top 15.9 ± 0.75 mm. The light and heat models were rerun at the 28.15 mm radius (`sim/README.md`, "Update 2026-12-13"). This note states the LED requirements again, checks them against those results and the new facts, and says whether the LEDs should change.

**Update, later on 2026-12-13 (Claude Opus 5.5).** The sternlight figures were worked out again with the current light model: the compiled ray tracer, 12 batches of rays, and the cap now an option of the model itself (`cap_y` in `common/optics/sidelight_cylinder_model.py`, a black band down to board y 15.9 mm and the top end), so they can be rerun. The cap is now on by default in the model, so every saved result in `sim/results_*.json` counts it too (`sim/README.md`, "the tube's cap in the light model"). At the 75 % walls they moved by 0.2 cd or less; at darker walls the cap now costs a little more than in the first run (35 %, fully diffusing: 85 % of the light kept astern against 88 %), so white's thresholds rose by 1–5 points. The old script was not kept, and the cause of that difference was not found. White still has its margin at every plausible wall. The red and green figures are from the first run.

**What each figure is.** *Measured:* the tube's dimensions and the photo ratios. *Modelled:* every candela and temperature (`sim/results_*.json`, and one extra run of the same light model for this note, described under "Method"). *Assumed:* the wall's transmission and how it scatters, the red LED's loss with heat (T0 115 K), its chip-to-board resistance (30 K/W) and the dimmest-grade fluxes.

## Result

1. **The three LED choices stand. No part, count, current or position should change now.** Green and white keep their margin at every wall that is likely. Nothing in the new tube facts points to a different part.
2. **Red at 2 nm dead ahead is still not shown to be met, and the new facts all lean against it.** With the dimmest grade, hot, at the end of the run, red needs a fully diffusing wall that passes at least 45 % (52 % for the 10 % margin). The estimate for natural HDPE at the measured 1.55 mm is 46–53 %, and the photos say the wall scatters partly forward, which lowers dead ahead further. This is DO-3, open since 2026-12-10; the tube measurement makes it tighter, not looser.
3. **The cap costs light that the model did not count:** about 3–5 % of each sidelight and about 11 % of the sternlight at a 75 % wall (more at a darker wall). D20 and D24 are not shadowed, but each throws about 40 % of its direct light onto wall that the cap covers. The sternlight still has 2.7 times the 2 nm minimum, so they can stay.
4. **More red current is not the fix if red falls short.** 1.6 times the current gives only about 1.3 times the light on a hot night and puts the cell over 60 °C. The better lever is a more efficient red LED (fallback below), and it only helps if the wall diffuses well.
5. **Measure the wall (B2, B3 and B5) and one bare board's light before changing anything.** The thresholds below say what each reading means.

## Requirements as they stand

| # | Requirement | Value | Source |
| --- | --- | --- | --- |
| R1 | Sidelight range | 2 nm: at least 4.3 cd (eights are 12–20 m). 1 nm is 0.9 cd in the Annex I table, 0.86 cd by its formula; it applies only to boats under 12 m, with the 8 hour jumper | COLREG Annex I §8; DA-5, DA-22 |
| R2 | Sternlight range | 2 nm: at least 4.3 cd | Annex I §8; `studies.stern_white_leds` |
| R3 | Sidelight sector | Full minimum from dead ahead to 107.5° on its own side, half to 112.5°, cut-off by 117.5° and within 1–3° across the bow | Annex I §9; `enclosure_optics_2026-12-09.md` §1 |
| R4 | Sternlight sector | 67.5° each side of dead astern (full to 62.5°, cut-off by 72.5°) | Annex I §9; `iso_19009_2026-12-10.md` |
| R5 | Up and down | Full within ±5°, 60 % within ±7.5°; 50 % within ±25° under sail | Annex I §10 |
| R6 | Colour | Red, green and white inside the Annex I §7 areas: red about 616 nm or longer, green about 494–508 nm, white 2700–5700 K bins inside | Annex I §7; `report/section.md`, Visibility |
| R7 | Runtime | Nav 6 h (target), stern at least 8 h (the white study's target) | `key_figures`, `studies.stern_white_leds` |
| R8 | Red when warm | Counted at the calculated chip temperature: 67 % of cold light at 25 °C outside, 59 % at 43 °C (110 °F), the hottest night considered | `heat_and_brightness_2026-12-10.md` |
| R9 | End of the run | Cut-off at a 3.0 V cell (the light goes off at about 3.07–3.09 V since DA-28). Typical parts hold full LED current to there; with every limit stacked, red is at 79 % and white at 99 % | DL-15, `sim/README.md` |
| R10 | Margin | 10 % over the minimum in the worst wall considered (75 %, scattering mostly forward), dimmest LED grade | DA-5, `studies.sidelight_2nm` |
| R11 | ISO 19009 (not required of an owner; DO-11) | 5.4 cd for 2 nm and 1.1 cd for 1 nm in the laboratory, at up to 30 °C after 120 minutes | `iso_19009_2026-12-10.md` |

R10 was set on 2026-12-08 with red taken 15 % down for warmth. The real loss is 33–41 %, so red has not met R10 since 2026-12-10; the decision then was to wait for a tube measurement (DO-3).

## Method

- **Saved results** (`results_brightness.json`, `results_thermal.json`, `results_range_levels.json`, `results_screens.json`, all from the 2026-12-13 rerun): 24 walls, 20–85 % passed, fully diffusing or forward scattering ("lobe" 42, 30, 18: the smaller, the clearer).
- **One extra run for this note**, with the same model (`common/optics/sidelight_cylinder_model.py`, called from a scratch script outside the repository; nothing in the repository was written): walls of 5–85 %, red, green and white, with and without the cap. The model has a 115 mm tube that glows over its whole length. The cap was added as a band of side wall, and the top end, that pass no light outward; light that reaches the band is lost. That is slightly pessimistic: a white cap would send some of it back. Walls of 5 % and 10 % are taken to reflect 82 % and 78 % (assumed, continuing the saved set).
- **Check:** without the cap the extra run gives red 6.18 cd at the fully diffusing 75 % wall, hot; the saved result is 6.17 cd.
- **"Hot, end of run"** means: 43 °C outside in still air (red chips 86.3 °C, 59 % of cold light; green 98 %), dimmest grades (red 71 lm cold, green 59.4 lm, white 90 lm a face), typical drivers at a 3.0 V cell (full current).
- **"Passes N %"** is the model's single-pass transmission. A flat-sample reading (B3) is the closest match; the intact-tube reading (B2) includes some light bounced around the tube and reads higher.

## Checks

### R1 and R10: sidelights, hot, end of run, cap included (modelled)

| Wall | Red ahead | Red abeam | Green ahead | Green abeam |
| --- | --- | --- | --- | --- |
| 75 %, fully diffusing | 5.99 cd | 6.55 cd | 8.56 cd | 7.78 cd |
| 50 %, fully diffusing | 4.64 cd | 5.60 cd | 6.45 cd | 6.21 cd |
| 35 %, fully diffusing | 3.61 cd | 4.59 cd | 4.86 cd | 4.82 cd |
| 20 %, fully diffusing | 2.40 cd | 3.25 cd | 3.06 cd | 3.12 cd |
| 10 %, fully diffusing | 1.36 cd | 1.91 cd | 1.64 cd | 1.71 cd |
| 75 %, lobe 42 (the reference wall) | 3.03 cd | 7.76 cd | 4.39 cd | 10.03 cd |
| 50 %, lobe 42 | 2.53 cd | 6.21 cd | 3.45 cd | 7.55 cd |
| 75 %, lobe 18 (clearest) | 1.55 cd | 9.97 cd | 2.41 cd | 13.67 cd |

- Dead ahead is the weakest bearing at every forward-scattering wall. At fully diffusing walls of 65 % and more, red's weakest is 107.5° (4.96–5.22 cd), still above 4.3 cd.
- At 25 °C outside red is 14 % brighter than in the table. A typical red grade is about 1.37 times the dimmest (the middle of the part-to-part spread in `results_brightness.json`).
- With every driver limit stacked (R9), red is at 79 % of the table in the last minutes of the run.

### Wall transmission at which each colour falls below the minimum (modelled; hot, end of run, cap included)

| Colour, bearing | Wall | 2 nm, 4.3 cd | With 10 % margin, 4.73 cd | 1 nm, 0.9 cd | 1 nm, 0.86 cd |
| --- | --- | --- | --- | --- | --- |
| Red, ahead | Fully diffusing | **45 %** | 52 % | 6 % | 6 % |
| Red, ahead | Lobe 42 | never (3.2 cd at 85 %) | never | 10 % | 10 % |
| Red, ahead | Lobe 18 | never (1.6 cd) | never | 14 % | 13 % |
| Red, abeam | Fully diffusing | 31 % | 37 % | under 5 % | under 5 % |
| Red, abeam | Lobe 42 | 29 % | 33 % | under 5 % | under 5 % |
| Green, ahead | Fully diffusing | **30 %** | 34 % | 5 % | 5 % |
| Green, ahead | Lobe 42 | 72 % | never (4.7 cd at 85 %) | 10 % | 9 % |
| Green, ahead | Lobe 18 | never (2.5 cd) | never | 15 % | 15 % |
| Green, abeam | Fully diffusing | 30 % | 34 % | 5 % | under 5 % |
| Green, abeam | Lobe 42 | 25 % | 28 % | under 5 % | under 5 % |
| White, astern | Fully diffusing | **10 %** | 12 % | under 5 % | under 5 % |
| White, astern | Lobe 42 | 17 % | 19 % | under 5 % | under 5 % |
| White, astern | Lobe 18 | 27 % | 31 % | under 5 % | under 5 % |
| White, 90° from astern (past its arc) | Fully diffusing | 15 % | 17 % | under 5 % | under 5 % |

Other cases for red dead ahead, fully diffusing wall: 37 % at 25 °C outside; 29 % for a typical grade; 64 % with the stacked worst-case drivers at a 3.0 V cell; 54 % for ISO 19009's 5.4 cd at 30 °C.

**Reading the table.**
- **1 nm is safe.** Both sidelights hold 0.9 cd down to a wall of 6–15 %, whatever its scattering.
- **Green has room at 2 nm** if the wall diffuses fully (30 %). At the reference wall it passes only above 72 %, with no margin.
- **Red at 2 nm dead ahead needs a fully diffusing wall of 45 % or more.** No forward-scattering wall studied reaches 4.3 cd dead ahead, at any transmission.
- **White is not at risk** at any plausible wall.

### What the new tube facts say about the wall

1. **Wall thickness (measured 1.55 mm, expected 1.0–1.5 mm).** The enclosure note's estimate for milky natural HDPE (`enclosure_optics_2026-12-09.md` §A5: T = 0.92 / (1 + 0.56 t), fitted to a guessed 50 % at 1.5 mm, no published data behind it) gives **49 %** at 1.55 mm and 46–53 % over 1.30–1.80 mm. At 49 %, fully diffusing: red 4.6 cd ahead (7 % over 4.3 cd), green 6.4 cd. Red's margin is inside the error of the estimate.
2. **Hot spots (photos, measured ratios about 2 : 1; the fully diffusing model predicts 1.5–1.9).** The real wall scatters partly forward. Forward scatter moves light from dead ahead to abeam: at 49 % with lobe 42 red would be 2.5 cd ahead and 6.1 cd abeam. The real wall is somewhere between the two rows, so red dead ahead is probably between 2.5 and 4.6 cd for the dimmest grade on a hot night, and 3.4–6.3 cd for a typical grade.
3. **Phone brightness of the RowKraft light (from the task brief: 0.07–0.13 cd red and 0.19–0.32 cd green abeam, against 1.42 and 1.76 cd predicted at a 60 % wall; phone error perhaps 2–3 times; not yet in the enclosure note when this was written).** If the whole gap were the wall, the wall would pass about 2–10 % (model: output is nearly proportional to transmission down there). Then this board would give about 0.3–1.4 cd of red and 0.8–4 cd of green: 1 nm at best, and no LED choice within one 18650's power would reach 2 nm. **That reading is unlikely to be the wall alone:** a wall that dark returns most light several times before it leaves, which would wash the hot spots out to roughly 1.3 : 1 (hand estimate, not modelled), and the photos show 2 : 1 or more. RowKraft's unknown LEDs and the phone's calibration are the likelier causes. Only B2 settles it.

### The cap edge (R1, R2; modelled, with measured dimensions)

Tight case: the cap hides board y 0–15.9 ± 0.75 mm. Loose case (4.5 mm of spare length at the cap end): y 0–11.4 mm.

| | Red ahead / abeam | Green ahead / abeam | White astern / 90° |
| --- | --- | --- | --- |
| Light kept, 75 % fully diffusing wall, tight | 97 % / 94 % | 96 % / 92 % | 89 % / 87 % |
| Light kept, 75 % lobe 42, tight | 97 % / 96 % | 96 % / 95 % | 89 % / 89 % |
| Light kept, 35 % fully diffusing wall, tight | 95 % / 91 % | 94 % / 90 % | 85 % / 82 % |
| Light kept, 75 % fully diffusing, loose | 98 % ahead | 98 % ahead | 93 % astern |
| Effect of the ±0.75 mm on the overlap | ±0.4 % | ±0.4 % | ±0.8 % |

The white column is from the later run (see the update at the top); red and green are from the first.

- **No light LED is shadowed.** D20 and D24 (y 19.3) sit 3.4 ± 0.75 mm below the cap's edge and 23.6 mm from the wall, and the wall straight in front of them is clear. D33 (y 22.7) is the wrong-polarity indicator, not a light LED. D31 and D32 are charge indicators under the cap; charging is done with the tube open, so that is as intended.
- **D20 and D24 do throw light into the cap:** 40 % of each one's direct light lands on wall the cap covers (38–43 % over the tolerance; 30 % in the loose case). The next white pair (y 39.3) sends 10 % there. The top red LED (y 29.3) sends 17 %, the one below it 13 %; red and green as a whole lose 3–6 %.
- **Sternlight with the cap, dimmest group:** 11.8 cd astern at the reference wall (13.2 cd in `results_screens.json` without it), 20.5 cd if fully diffusing, 6.8 cd at the clearest wall. All above 4.3 cd and above ISO's 5.4 cd. Moving D20 and D24 down would recover most of the 11 %, but it is not needed and it would move the white strings' copper.
- **The 34 mm of tube below the last LEDs** does not lower the candela: the same flux leaves a shorter lit length. It will look dimmer at that end, and evenness along the tube is an ISO matter, not a COLREG one.
- **Expansion** moves the cap's edge by under 0.1 mm (measured note): no effect.

### R3, R4: sectors

Unchanged, and not something the LEDs decide. The tube has no screens, so each sidelight shows well across the bow and the sternlight shows all round (DO-16; `results_screens.json`, where the rerun moved the figures by 0.1 cd or less). The photos add one fact: across the red/green boundary the board splits the colours with almost no mixing, as the model assumes.

### R5: up and down

Passes. With the cap in the model, ±25° keeps 88–106 % of the level value ahead and abeam for all three colours (0.83–1.02 in `results_brightness.json` without the cap; 0.76–1.00 with it since the later rerun, which takes the least anywhere from 0 to 107.5°). The rule asks for 50 % at ±25°.

### R6: colour

Unchanged by the tube's dimensions. The open points remain:
- **Green:** the groups span 492–512.5 nm and JLCPCB cannot choose one; at this board's currents the colour is about 3.5–4.5 nm longer, so the long groups fall outside the COLREG green. This is the largest colour risk and it was accepted on 2026-12-08.
- **Red:** 625–632 nm, a few nm longer when warm; inside COLREG.
- **White:** 3000 K, margin 0.0074 to the green-side line (DO-4).
- **New with the HDPE guess:** a UV absorber in the wall takes out violet and a little blue. That cannot move a red or green LED's colour noticeably. It moves white slightly toward yellow; whether that uses up any of the margin on the green side is not known (not calculated). Check the white through the tube on the first board, as DO-4 already says.

### R7, R8, R9: runtime, heat, end of run

- **Runtime (modelled):** nav 4.7 h (4.4–4.9) at 2.47 W, against the 6 h target (DO-1, open); 8.4 h with the jumper; stern 7.5 h against 8 h. The tube measurement changes none of these.
- **Heat (modelled, rerun at 28.15 mm):** red chips 70.8 / 86.3 °C at 25 / 43 °C outside, up 0.1 °C; cell 39.7 / 56.2 °C, inside the 60 °C limit; white chips 50 / 67 °C in stern.
- **End of run:** typical drivers hold full current to the cut-off; the stacked worst case leaves red at 79 % for about the last 12 minutes.

## Do the selections still give the required margin?

| LED | Now | R1/R2 at the likely wall (about 49 %, between fully diffusing and lobe 42), hot, dimmest | R10 (10 % margin at the reference wall) | Verdict |
| --- | --- | --- | --- | --- |
| Red, TUOZHAN S2-2835SRTA-150mA (C2827313), 12 at 55.5 mA a string | $0.057, 9,620 in stock | 2.5–4.6 cd ahead: **not shown to reach 4.3 cd**. 5.5–6.1 cd abeam: passes | Not met: 3.03 cd, needs 4.73 cd | Keep. Decide after B2 and B5 |
| Green, OSRAM LV CRBP.01-KXLY-AD (C17387904), 3 at 66 mA | $1.609, 808 in stock | 3.4–6.4 cd ahead: passes if the wall diffuses well. 6.1–7.4 cd abeam: passes | Not met by 7 %: 4.39 cd | Keep |
| White, OSRAM DURIS E 2835 3000 K (C5220765), 8 at 52.6 mA a string | $0.027, 29,397 in stock | 9.4–15.5 cd astern: passes, 2.2–3.6 times | Met: 11.8 cd | Keep |

Prices and stock are from the local JLCPCB database, dated 2026-12-08. An order of 10 boards needs 140 red (with D31 and D33), 30 green and 80 white.

**Why not change red now.**
- If the wall diffuses fully and passes 52 % or more, red meets 2 nm with the 10 % margin as it is.
- If the wall scatters forward like the reference wall, red needs 1.42 times its light for 4.3 cd and 1.56 times for the margin. No drop-in change gives that (below), so the fix would be in the enclosure (a diffusing liner at the bow) or in aiming some LEDs forward, not a part swap.
- If the wall is very dark (the phone reading taken at face value), nothing on the board fixes it.
- So the right change depends on a reading that takes an hour to make.

## If red does fall short: options, with their cost

| Option | Light, hot | Runtime | Heat | Cost | Verdict |
| --- | --- | --- | --- | --- | --- |
| **A. More efficient red LED:** OSRAM DURIS E 2835 red, GR JTLPS1.23-G7H4-45-1-150-R33 (**C17189008**), 21–34.5 lm at 150 mA against 16–24 lm, same 2835 size, 12,164 in stock, $0.267 | About 1.31 times at the dimmest grade, if it loses no more light with heat than the present part (not checked). Red's threshold for 4.3 cd ahead drops from 45 % to about 31 % (fully diffusing); 4.0 cd at the reference wall, still short | Listed 2.2 V against about 2.0 V: perhaps 3–5 % less nav runtime | Slightly more | About $0.21 a part: $25 for 10 boards, plus $1.55 if D31 and D33 keep the old part. The footprint changes from `LED_PLCC_2835_REV` to the plain one on 12 parts (polarity), so a new placement check and quote. *Note 2026-12-14 (AG-52): updatedSimple's JLCPCB preview of its bow/stern board (`designs/updatedSimple/combined_smt_bowstern/fab/quote.md`) showed this part's large pad is the anode, as on the present part, so `LED_PLCC_2835_REV` stays and the footprint does not change; the placement check is still needed* | **The fallback to prepare.** Before using it, read its datasheet for the wavelength groups (the database says 620 nm; COLREG needs about 616 nm or longer) and its light against temperature |
| B. More red current: 89 mA a string (sense about 1.1 Ω) | 1.6 times the current gives about 1.32 times the light at 43 °C: the chips go from 86 to about 108 °C and lose 17 % more | Nav about 3.3 h (cell about 3.5 W) | Cell about 63 °C at 43 °C outside, over the 60 °C limit; red chips past their 85 °C rating | Two resistors | **Reject.** Red is limited by heat, not by current |
| C. More red LEDs at the same current (16 in two strings of 8) | 1.33 times, less the extra warmth | About 20 % less nav | About 0.45 W more in the tube | 4 parts; strings at about 16.5 V put U3 near its 90 % duty limit at a 3.0 V cell | Reject |
| D. A diffusing liner inside the tube's bow half | Up to twice dead ahead if the wall scatters forward (3.0 → 6.0 cd at 75 %), less the liner's own loss | None | None | Not a board change | Worth a bench trial once B5 shows forward scatter |

Options B and C are scaled by hand from the 2026-12-13 heat results (rise in proportion to the heat in the tube), not modelled.

## What would change the verdict

| Measurement (test plan item) | Result | Then |
| --- | --- | --- |
| Wall transmission, flat sample or intact tube (B3, B2), with the red LED as the source | 52 % or more, and no distinct spot in B5 | Selections confirmed for 2 nm with margin |
| | 45–52 %, or a faint spot in B5 | Red is marginal: take option A, or accept that only typical-grade boards reach 2 nm when hot |
| | 30–45 % | Red fails 2 nm ahead with the dimmest grade; option A recovers it down to about 31 % if the wall diffuses fully |
| | Under 30 % | Green fails 2 nm as well. Under 15 % the sidelights are a 1 nm light. A board change cannot fix this; the tube has to change |
| | Under 10–27 % | The sternlight fails 2 nm too |
| Diffusion (B5): a distinct spot through the wall | Yes | Red ahead is nearer 2.5–3 cd whatever the transmission: try the liner (D) before any part change |
| One bare d18650 board's red light, cold and after an hour (section G) | Red loses much more than 33–41 % | The T0 of 115 K is wrong and every red figure here scales with it |
| Red and green candela through the tube at 0.5 m, dead ahead and abeam (section D) | Direct answer | Replaces the model |

## Limits

- Every candela is modelled. The wall's scattering is one of four assumed shapes; the real one is somewhere between "fully diffusing" and "lobe 42".
- The cap is modelled as a black band. A white cap returns some light, so its real cost is a little less than shown.
- The model's tube is 115 mm long inside; the real inside length is under 113.5 mm and unmeasured. The effect is on the unlit end, not on the figures here.
- The HDPE transmission of 46–53 % is an estimate with no measurement or published figure behind it.
- The phone figures were taken from the task brief, not from a file in the repository.
- The OSRAM red's data are the one line in the JLCPCB database; its datasheet was not read.
- Stock and prices are a snapshot of 2026-12-08.

## Sources

- `common/enclosure/tube_measurements_2026-12-12.md` (dimensions, photos, material guess)
- `designs/d18650/sim/results_brightness.json`, `results_thermal.json`, `results_range_levels.json`, `results_screens.json` and `sim/README.md` (rerun of 2026-12-13)
- `common/optics/sidelight_cylinder_model.py` (the light model; the extra run used it unchanged)
- `designs/d18650/design.json` (`studies.sidelight_leds`, `sidelight_2nm`, `stern_white_leds`, `key_figures`), `combined/board.json` (`optics`)
- `designs/d18650/review/heat_and_brightness_2026-12-10.md`, `iso_19009_2026-12-10.md`, `REVIEWS.md` (DA-5, DA-21, DA-22, DL-15, DO-1, DO-3, DO-4, DO-11, DO-16)
- `common/enclosure/enclosure_optics_2026-12-09.md` (§1 requirements, §A5 wall materials), `enclosure_test_plan.md` (B2, B3, B5, D, G)
- Local JLCPCB database, `%APPDATA%/konnect/jlcpcb.db`, dated 2026-12-08 (read only)
