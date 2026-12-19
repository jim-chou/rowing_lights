# Running the d18650 simulations

Which scripts to run after a change, in what order, and what to check afterwards. This was the "Simulations" section of `AGENTS.md` until 2026-12-14; it moved here to keep that file under the 24,000 bytes that Antigravity loads. `README.md` in this folder describes each script and its results.

d18650: `designs/d18650/sim/README.md` lists the scripts and commands. Run from that folder:

    "C:/Program Files/KiCad/10.0/bin/python.exe" paths_dump.py        (needs KiCad's Python: reads the board)
    ../../../.venv/Scripts/python.exe -I paths.py
    ../../../.venv/Scripts/python.exe -I ringing.py
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap.json
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap_c22.json
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap_8h.json
    ../../../.venv/Scripts/python.exe -I swap.py cases_swap_ao3400a.json
    ../../../.venv/Scripts/python.exe -I drivers.py cases_drv.json results_drivers.json   (about 3 minutes)
    ../../../.venv/Scripts/python.exe -I revpol.py   (prints only)
    ../../../.venv/Scripts/python.exe -I hotplug.py   (prints only)
    ../../../.venv/Scripts/python.exe -I lever.py --workers 12   (lever switch and latch, about 20 s)

Run the set in the background. Then `git diff --stat sim/results_*.json`: only the files that changed need checking against `sim/README.md` and the review notes (`review/power_paths_2026-12-09.md` quotes the paths results). A routing change moves `paths`; the others depend on the circuit, not the copper. `lever.py` depends only on the circuit around SW3, Q6, U5, U6 and U9: after a change there, check that `summary.final.final_failures` in `results_lever.json` is empty and compare the pin peaks and standby figures with `README.md`, "Lever switch". `paths.py` has the lever path's copper (VBAT to SW3, VSW to Q6) but not SW3's contact, about 20 mΩ; `drivers.py` has neither.

The heat and brightness set, in this order, when LEDs, currents or the copper change much (about 3 minutes in all, plus `thermal_dump.py`):

    "C:/Program Files/KiCad/10.0/bin/python.exe" thermal_dump.py      (needs KiCad's Python: reads the board)
    ../../../.venv/Scripts/python.exe -I thermal.py
    ../../../.venv/Scripts/python.exe -I brightness.py
    ../../../.venv/Scripts/python.exe -I range_levels.py
    ../../../.venv/Scripts/python.exe -I match_ntc.py

These depend on the copper too: `thermal_dump.py` reads it from the board. `review/heat_and_brightness_2026-12-10.md` quotes the results.

`screens.py` and `tape.py` (tape and fins outside the tube, about 5 s and 1 min) are separate: it needs only the LED positions and brightness in `board.json`.

The light model (`common/optics/sidelight_cylinder_model.py`, used by `brightness.py` and `screens.py`) runs its ray loop compiled with numba (`common/optics/sidelight_kernel.py`, in `requirements.txt`). Its random numbers differ from the older numpy loop, so its figures differ from those before 2026-12-13 within the Monte Carlo noise; `ENGINE = "numpy"` in the model reproduces the old ones. Since 2026-12-13 every trace also includes the tube's opaque screw cap (top 15.9 mm, `CAP_Y`), which is on whenever the light is used; pass `cap_y=None` to leave it out.
