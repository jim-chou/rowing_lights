"""Thermal expansion of the RowKraft tube and the board in it (tube_measurements_2026-12-12.md).

The tube is taken to be UV-stabilised HDPE (a guess, see the note). Prints how its diameters,
length and wall, and the board's fit, change over:
  - operating: the tube wall and board temperatures from designs/d18650/sim/results_thermal.json
    (every mode and case, 0-43 C outside air, no sun);
  - storage and sun: -20 C (cold soak, board at the same temperature) to 60 C (tube in full sun),
    an assumption, not modelled.
Dimensions were measured at about 20 C. Writes nothing.

Run: .venv/Scripts/python.exe -I common/enclosure/calc/tube_expansion.py
"""
import argparse
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
T_MEAS = 20.0  # C, room temperature when measured

# linear expansion, 1/K: (low, typical, high)
ALPHA_HDPE = (100e-6, 150e-6, 200e-6)
ALPHA_FR4_XY = 16e-6  # in-plane, below Tg

TUBE = {"outside diameter": 59.4, "inside diameter": 56.3, "wall": 1.55, "length": 113.5}
BOARD_W, BOARD_L = 55.0, 109.0
CAP_OVERLAP = 15.9


def operating_range():
    d = json.loads((ROOT / "designs/d18650/sim/results_thermal.json").read_text())
    walls, boards = [], []
    for mode in d.values():
        if not isinstance(mode, dict):
            continue
        for case in mode.values():
            if not isinstance(case, dict):
                continue
            for r in case.values():
                if isinstance(r, dict) and "wall" in r:
                    walls.append(r["wall"])
                    boards.append(r["board_mean"])
    return (min(walls), max(walls)), (min(boards), max(boards))


def grow(size, alpha, t):
    return size * alpha * (t - T_MEAS)


def table(title, wall_t, board_t):
    lo, hi = wall_t
    print(f"\n{title}: tube {lo:.1f} to {hi:.1f} C, board {board_t[0]:.1f} to {board_t[1]:.1f} C")
    print("  change in mm at the cold / hot end, HDPE alpha 100 / 150 / 200 ppm/K")
    for name, size in TUBE.items():
        cells = []
        for t in (lo, hi):
            cells.append(" / ".join(f"{grow(size, a, t):+.3f}" for a in ALPHA_HDPE))
        print(f"  {name:17s} {size:6.2f}   cold {cells[0]}   hot {cells[1]}")
    print("  board fit (typical HDPE, 150 ppm/K); the board is at its own temperature")
    a = ALPHA_HDPE[1]
    for label, tt, tb in (("cold", lo, board_t[0]), ("hot", hi, board_t[1])):
        gap = (TUBE["inside diameter"] + grow(TUBE["inside diameter"], a, tt) - BOARD_W - grow(BOARD_W, ALPHA_FR4_XY, tb)) / 2
        spare = TUBE["length"] + grow(TUBE["length"], a, tt) - BOARD_L - grow(BOARD_L, ALPHA_FR4_XY, tb)
        worst = gap - 0.125  # inside diameter read 0.25 mm small
        print(f"    {label}: gap each side {gap:.3f} mm ({worst:.3f} with the reading 0.25 mm small), "
              f"spare length {spare:.2f} mm, cap overlap change {grow(CAP_OVERLAP, a, tt):+.3f} mm")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(ROOT / "designs/d18650/sim/results_thermal.json")
        print(f"Measured at {T_MEAS:.0f} C. Gap each side at {T_MEAS:.0f} C: {(TUBE['inside diameter'] - BOARD_W) / 2:.3f} mm")
        walls, boards = operating_range()
        table("Operating (d18650 thermal model, 0-43 C air)", walls, boards)
        table("Storage and sun (assumed)", (-20.0, 60.0), (-20.0, 60.0))
        # PP cap on an HDPE tube: different expansion across the thread
        for t in (-20.0, 60.0):
            d = TUBE["outside diameter"] * (ALPHA_HDPE[1] - 120e-6) * (t - T_MEAS)
            print(f"\nIf the cap is PP (about 120 ppm/K) at {t:.0f} C: the tube's thread grows {d:+.3f} mm "
                  "more in diameter than the cap's")
