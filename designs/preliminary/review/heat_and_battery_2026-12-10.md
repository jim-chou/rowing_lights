# Preliminary design: battery and LED heat in the tube (2026-12-10)

Calculated, not measured. Script: `designs/preliminary/sim/thermal.py`, results in `results_thermal.json`. It uses this board's real copper and the method of the d18650 heat model.

## Main results

1. **On a 43 °C (110 °F) night the battery reaches about 53 °C in nav mode** (51–56) and 47 °C in stern mode. That is under the 60 °C discharge limit usual for this kind of battery. 110 °F is the hottest night the light is designed for (user decision, 2026-12-10; 120 °F before).
2. **YDL publishes no temperature limits** for the 113442. Ask YDL for the datasheet before relying on the usual ones.
3. **Charge at 10–35 °C (50–95 °F).** The charger's temperature input is tied to ground, so it does not check. Heat while charging is accepted as it is, because the enclosure is open then (user decision, 2026-12-10).
4. **The red LEDs run over their rated current on hot nights:** above about 41 °C (106 °F) outside, not the 48 °C given in review item S2, because the air in the tube is 7 °C warmer than outside.

## The battery

| | YDL 113442 | Source |
| --- | --- | --- |
| Capacity, size, weight | 1800 mAh, 44 x 34 x 10 mm (11 mm in the description), 30 g | [YDL product page](https://ydlbattery.com/products/ydlll-3-7v-1800mah-113442-rechargeable-lipo-battery) |
| Charge and discharge current | 0.2C standard, 1C (1.8 A) maximum | same |
| Protection board | Limits current to 2.5 A; no temperature sensor listed (two-wire plug) | same |
| Temperature limits | **Not given.** Usual for LiPo pouches: charge 10 to 45 °C (some makers 0 to 45 °C), discharge -20 to 60 °C | [LiPol Battery](https://www.lipolbattery.com/LiPo-Battery-Safety-Precautions.html), another maker |
| Internal resistance | **Not given.** A like 1800 mAh pouch is rated under 160 mΩ | [Ufine 113942](https://www.ufinebattery.com/products/3-7-v-1800mah-lithium-ion-battery-113942/), another maker (figure from a search summary; the page would not load) |
| Heat capacity, conductivity, hot-box test | **Not given**, and no test of this cell was found | - |

The missing heat properties matter little here. The figures are for steady temperatures, so heat capacity drops out. The battery makes only about 0.02 W of its own heat in nav and 0.05 W while charging; nearly all its temperature rise comes from the board and the warm air.

## Method

- 0.25 mm grid of both copper layers, the vias and each part's heat; natural convection and radiation to the tube wall, then to the outside air. The battery is a 44 x 34 x 11 mm block on the green face.
- Heat at a 3.7 V cell: nav 0.99 W, stern 0.44 W, charging 0.82 W (1.11 W with a 3.2 V cell). LED currents are from `results_drivers.json`. Driver efficiency is taken as 85 %, lower than the simulated 94 % behind the runtimes, because the simulation leaves out switching losses.
- **Assumed:** 0.5 mm air gap between battery and board, 160 mΩ battery resistance, 30 K/W from red chip to board, and the shares of LED power that leave as light (red 30 %, green 50 %, white 60 %).
- Hot case: 15 % more heat and 20 % less heat transfer. Cool case: 10 % less and 25 % more.
- Checks: heat in and out agree to 0.04 %, no heat gives no rise, and halving the grid step changes nothing by more than 0.1 °C.

## With the light on, tube closed, still air

| Mode | Outside | Battery (cool to hot case) | Air in the tube | LED chips |
| --- | --- | --- | --- | --- |
| Nav | 25 °C (77 °F) | 36 °C (34–39) | 33 °C | red 50 °C, green 48 °C |
| Nav | 35 °C (95 °F) | 45 °C (43–49) | 42 °C | red 59 °C, green 57 °C |
| Nav | 43 °C (110 °F) | 53 °C (51–56) | 50 °C | red 66 °C, green 65 °C |
| Stern | 25 °C (77 °F) | 29 °C (29–31) | 29 °C | white 36 °C |
| Stern | 43 °C (110 °F) | 47 °C (46–48) | 46 °C | white 53 °C |

- A 3 m/s wind takes about 2 °C off. Taping the battery flat to the board adds 1 °C, and holding it 2 mm off takes 1 °C away.
- The battery reaches 60 °C in nav at about 51 °C (123 °F) outside, or 48 °C (118 °F) in the hot case.
- The d18650 board's cell runs hotter, about 56 °C on the same night, because that board puts more power into its LEDs.

## Charging, enclosure open

The USB-C sockets are inside the tube, so **the light must be opened to charge**. Figures are for the board out in still room air; a board left inside the open tube falls between these and the closed-tube figures.

| Room | Battery, board out | Battery, closed tube (upper bound) | TP4056 area |
| --- | --- | --- | --- |
| 25 °C (77 °F) | 30 °C (28–31) | 35 °C | 43 °C |
| 35 °C (95 °F) | 39 °C (38–41) | 44 °C | 53 °C |
| 45 °C (113 °F) | 49 °C (48–51) | 53 °C | 62 °C |

A nearly empty battery (3.2 V) makes the charger work harder and adds about 1.5 °C. The battery passes 45 °C at about 41 °C (106 °F) in the room, or 37 °C (99 °F) in the worst case. **Charge with the board out of the tube, between 10 and 35 °C (50–95 °F).** The TP4056's TEMP pin is grounded, so the user has to keep to this; the board will not. This settles review item N15 (charger heat beside the battery) by calculation. No thermistor will be added: charging happens with the enclosure open (user decision, 2026-12-10).

## Red LEDs when hot

- **Rating.** The S2-2835SRTA-60MA curve allows 40 mA up to about 48 °C around the LED. The tube's air gets there at about 41 °C (106 °F) outside. At 43 °C (110 °F) the curve allows about 38 mA and the board drives 40 mA. This shortens LED life; it is not a sudden failure.
- **Brightness.** The report's red figures are for cold LEDs. Using the loss curve of the d18650 board's red LED (same maker and series), red gives about 80 % of them at 25 °C outside and 70 % at 43 °C:

| Wall | Red dead ahead, cold (report) | 25 °C outside | 43 °C outside |
| --- | --- | --- | --- |
| 65 %, fully diffusing | 5.7 cd | 4.6 cd | 4.0 cd |
| 50 %, fully diffusing | 4.9 cd | 3.9 cd | 3.4 cd |
| 75 %, mostly forward scattering | 3.1 cd | 2.5 cd | 2.2 cd |

2 nm needs 4.3 cd and 1 nm needs 0.9 cd. So of these walls only the 65 % diffusing one holds 2 nm on a mild night, and none does on a 43 °C night. 1 nm is safe with all of them. Green hardly changes with heat.

## To measure on the first board

Battery, red LED and tube air temperature after an hour in nav with the tube closed; battery temperature during a charge from empty.

## Battery care

Heat and a full charge age a lithium battery faster, because the protective film on the anode (the SEI layer) keeps growing and uses up lithium. Nothing on the board changes that much. What helps: store the light indoors, about half charged, and keep it out of a hot car or boathouse.
