# d18650 reviews

- [REVIEWS.md](REVIEWS.md): summary of every review, decision and optimization for this design, with status (for agents); `d18650 Design Review Summary.pdf` is its human-readable version.
- [routing_2026-12-09.md](routing_2026-12-09.md): Freerouting result, ERC/DRC, switching-loop (EMF) review, IR drop, switch-node ringing simulation.
- [power_paths_2026-12-09.md](power_paths_2026-12-09.md): DC analysis of battery-to-driver and driver-to-LED copper and vias (drops, heating, via current, GND return, sense error).
- [heat_and_brightness_2026-12-10.md](heat_and_brightness_2026-12-10.md): temperatures in the closed tube, sidelight brightness when warm, and the 8 hour jumper.
- [prefab_review_2026-12-10.md](prefab_review_2026-12-10.md): independent review before ordering: pinouts, BOM, layout, connectors, heights and fab limits.
- [radio_noise_2026-12-11.md](radio_noise_2026-12-11.md): radio noise from the two LED drivers with and without the snubbers, simulated with `sim/emi.py`, and whether it matters 2 m away.
- [iso_19009_2026-12-10.md](iso_19009_2026-12-10.md): paper check against ISO 19009, what is public of ABYC C-5, and the US rules.
- [led_requirements_2026-12-13.md](led_requirements_2026-12-13.md): the LED requirements restated and the LED choices checked against the measured tube (Fable): choices stand; the wall transmission at which each colour fails 2 nm; what the opaque cap costs.
- [antigravity_review.md](antigravity_review.md), [antigravity_review_response.md](antigravity_review_response.md): Antigravity's outside reviews of this design (its parts of AG-1 to AG-30 and AG-52 to AG-73, and AG-31 to AG-44) and Claude's check of each finding.
- [fable_review.md](fable_review.md), [fable_review_response.md](fable_review_response.md): Fable's outside review (FR-1 to FR-16) and Claude's check of each finding.

The enclosure optics study and the RowKraft board teardown apply to every design, so they are in [`common/enclosure/`](../../../common/enclosure/README.md).
