# Luxeon III Star, LXHL-LW3C (on hand, 2026-12-13)

A white high-power LED the user has on hand, identified from its markings. Not yet part of any design.

## Identification

Back of the star, dot-matrix print:

```
TY?K? 0000062        (lot / serial, partly illegible)
0504LXHLLW3C         date code 0504 (probably early 2005) + part number LXHL-LW3C
LUXEON
```

- Maker: Philips Lumileds (now Lumileds). Luxeon III, discontinued years ago.
- LXHL-**L**W3C: **L** = Lambertian, **W** = white, **3** = Luxeon III, **C** = mounted on the 20 mm hex aluminium star.
- Front: the classic Luxeon emitter (clear dome over a yellow phosphor die) with two bent leads soldered to the star pads.
- Photos: `photos_2026-12-13/luxeon_iii_star_back.jpg` (markings), `photos_2026-12-13/luxeon_iii_star_front_back.jpg` (front and back).

## Datasheet

Lumileds Technical Datasheet **DS46**, "Luxeon III Star" (DS45 covers the bare emitter). Copy: https://www.farnell.com/datasheets/57039.pdf

Figures for LXHL-LW3C, TJ = 25 °C:

| Parameter | Value |
| --- | --- |
| Flux at 700 mA | min 60.0 lm, typ 65 lm |
| Flux at 1000 mA | typ 80 lm |
| VF at 700 mA | min 3.03 V, typ 3.70 V, max 4.47 V |
| VF at 1000 mA | typ 3.90 V |
| Max DC forward current | 1000 mA |
| Max junction temperature | 135 °C |
| Thermal resistance, junction to board (RθJB) | 17 °C/W |
| CCT | min 4500 K, typ 5500 K, max 10000 K |
| Viewing angle | 2θ½ = 140°, θ0.90V = 160° |
| Polarity | star pads marked + and −; all + pads joined, all − pads joined |

## Notes

- Drive with constant current (700 mA is the usual choice), not a resistor from a voltage rail.
- At 1 A and about 3.9 V it dissipates about 4 W: 17 °C/W gives about 66 °C rise from junction to board before the board's own rise, so it needs a real heatsink with thermal paste.
