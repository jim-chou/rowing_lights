> Archived from [`antigravity_review_response.md`](../antigravity_review_response.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-bowstern-white-leds"></a>

## 2026-12-14: bowstern_smt white LEDs (AG-176 to AG-182)

Claude's check of the 7 findings in [Antigravity's review](antigravity_review_2026-12-14-bowstern-white-leds.md#2026-12-14-bowstern-white-leds) (Gemini 4 Neon, medium effort), made on 2026-12-14 against `6e783c5`. W-n in the prompt is AG-(175 + n). Read for the check: the present white's datasheet (version 1.8, 2021-08-27) and Lumileds' DS216 (edition 2018-10-19), graphs included, in LCSC's viewer; Mouser's and JLCPCB's live pages. Digi-Key's pages would not load. The newer DS216 (2023) could not be opened. Options were run with `sim/runtime_model.py` 0.11.0. Nothing was measured on hardware, and the board was not changed.

### Summary

- **6 right, 1 partly right, 0 not shown, 0 wrong.** Its main point holds: this light needs far fewer than 24 whites. Claude's own calculation, made before the review was read, gave the same present figure (35.4 cd a face over 6 h) and the same flat curve of light against count.
- **The LED it recommends is real, better and in stock in the USA.** Lumileds L128-4070HA35000H1: 39.8 lm and 2.71 V at 65 mA, 113,968 at Mouser, $0.18 each, $0.122 at 10, $0.085 at 100. Large pad the cathode, as `LED_PLCC_2835`. Not at JLCPCB (live search: nothing found), so it must be consigned or fitted by hand.
- **Its guessed voltage curve was close, on the safe side for run time.** On the datasheet's graph its 12 LEDs on 7.5 ohm run 7.4 h (6.3 aged), not 7.1 (6.0), at 45.9 cd, not 47.0.
- **"12 LEDs is the peak of the curve" is an effect of the resistor steps.** With the exact resistor for the same hours, 24 to 8 of these LEDs give the same light within 1 %.
- **What it missed:** the direct successor of the present white is in stock in the USA: ams OSRAM GW JTLPS3.EM-KLKN-XX37-1, 3000 K, 68-80 lm and 2.96 V at 150 mA, 63,977 at Mouser, $0.15 each, $0.058 at 10. Also not at JLCPCB.
- **Colour margin it understated:** 4000 K lies inside the COLREG white region over its whole ANSI bin by only 0.0015, and the maker's tolerance on x and y is 0.007; the 3000 K white has 0.0077. The 3000 K version of the Lumileds is only sold 120,000 at a time at Mouser.

### Eight hours on an aged cell

The user changed the target to 8 hours on a cell at 85 % of its capacity after the review was started. Standard resistors; light is one face on the aged cell, the mean over 8 hours.

| White LEDs | Ohm per bank | Hours aged (new) | Mean over 8 h | Cell, full | Hours aged if the LEDs are 0.10 V low |
| --- | --- | --- | --- | --- | --- |
| **24 OSRAM JTLPS1 (the board)** | 10 | 8.4 (9.9) | 31.2 cd | 499 mA | 7.6 |
| 8 OSRAM JTLPS1 | 8.2 | 8.4 (9.8) | 30.1 cd | 530 mA | 7.4 |
| 8 OSRAM JTLPS3 (guessed graphs) | 9.1 | 8.1 (9.6) | 29.6 cd | 520 mA | 7.3 |
| **8 Lumileds HE 4000 K** | **10** | **8.2 (9.7)** | **32.9 cd** | **511 mA** | **7.4** |
| 8 Lumileds HE 4000 K | 11 | 8.9 (10.5) | 31.5 cd | 473 mA | 8.0 |
| 12 Lumileds HE 4000 K | 11 | 8.6 (10.2) | 32.3 cd | 484 mA | 7.8 |

Eight Lumileds on the 10 ohm resistors already fitted need no value changed: D29, D32, D35, D38 on the USB face and D41, D44, D47, D50 on the battery face, two on each bank, 21.3 mm apart. One LED 0.10 V below its bank takes at most 130 mA of its 240. How even the tube looks with 21.3 mm between LEDs has not been worked out.

### Findings

| Finding | Verdict | Why | Done |
| --- | --- | --- | --- |
| AG-176 White's light overstated at low current | **Right** | The graph gives about 0.155 of the 150 mA flux at 20 mA; the model had 0.18. The present setting starts at 46 cd a face, not 54, and gives 23 cd at 8 h, not 29 | `runtime_model.py` 0.11.0 uses the graph |
| AG-177 White rated 250 mA, not 150 | **Right** | Datasheet page 3: 10 to 250 mA; 150 mA is the test current | Corrected in the model |
| AG-178 `i_led()` stops at 200 mA | **Right** | Known from AG-175. No setting here comes near it | Noted |
| AG-179 Present white not stocked in the USA | **Partly right** | Mouser lists GW JTLPS1.EM-KKLL-XX57-1 as obsolete and not sold. The claim that Digi-Key still has the -150-R33 version could not be checked, and the review missed the JTLPS3 successor | In UX-18 |
| AG-180 Equal banks need a multiple of 4 | **Right** | Netlist: WHT_A to WHT_D, six LEDs each, two banks a face | In UX-18 |
| AG-181 6500 K outside the COLREG white, 2700-5700 K inside | **Right** | Worked out again for 3000 and 4000 K (0.0077 and 0.0015); it left out the maker's tolerance, as above | In UX-18 |
| AG-182 Recommended LED not at JLCPCB | **Right** | Live search: nothing found | In UX-18 |

### Request

The user asked: "run ag-n to optimize bowstern_smt design white leds - maximize brightness and reduce led count while maintaining 6 hour limit. review led selection and only use parts available in us". Later: "recalculate for 8 hours on aged cell".
