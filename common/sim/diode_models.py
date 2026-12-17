"""Check the generated diode models in common/models/spice/ against the datasheet figures they were fitted to.

Loads each model in ngspice (KiCad's ngspice.dll, through common/sim/ngs.py), sweeps a diode on its own
forward and reverse, and prints the model's voltage at each datasheet point beside the figure. Exits 1 if
a point is off by more than its tolerance.
"""
import argparse
import os
import sys

VERSION = "0.2.0"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}\n\nExample:\n  .venv/Scripts/python.exe common/sim/diode_models.py",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == "__main__":
    _COMMON = os.path.join(HERE, "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

LIB = os.path.join(HERE, "..", "models", "spice")

# (file, model, [(label, current in A (+ forward, - reverse), datasheet volts, tolerance volts)])
CASES = [
    ("SS54_generated.lib", "SS54_GEN", [
        ("VF typ at 1 A", 1.0, 0.40, 0.03),
        ("VF max at 5 A", 5.0, 0.55, 0.03),
        ("VR at 0.5 mA (above VRRM 40 V)", -0.5e-3, -44.0, 4.0),
    ]),
    ("SMAJ5.0A_generated.lib", "SMAJ5V0A_GEN", [
        ("VBR at 10 mA (6.40 to 7.07)", -10e-3, -6.7, 0.35),
        ("VC max at 43.5 A", -43.5, -9.2, 0.25),
        ("VF max at 50 A", 50.0, 3.5, 0.5),
    ]),
    ("Chanzon_3W_white_generated.lib", "CHANZON_3W_WHITE_GEN", [   # shop listings and a typical part, no datasheet
        ("VF 3.0 to 3.4 at 650 mA (listing)", 0.65, 3.2, 0.2),
        ("VF typical part at 150 mA", 0.15, 2.9, 0.15),
    ]),
]


def volts_at(ngs, lib, model, amps):
    """Voltage across the diode (anode minus cathode) when a current source forces `amps` through it."""
    ngs.LOG.clear()
    ngs.circ(f"""diode check
.include {lib.replace(os.sep, '/')}
I1 0 a DC {amps}
D1 a 0 {model}
.op""")
    ngs.cmd("run")
    ngs.cmd("print v(a)")
    for line in ngs.LOG:
        if "v(a)" in line and "=" in line:
            return float(line.split("=")[1])
    raise RuntimeError("no result:\n" + "\n".join(ngs.LOG[-20:]))


def main(rec=None):
    import ngs  # noqa: E402  (loads ngspice.dll)
    bad = 0
    for fname, model, points in CASES:
        lib = os.path.abspath(os.path.join(LIB, fname))
        if rec is not None:
            rec.add_file(lib)
        print(f"{fname} ({model})")
        for label, amps, want, tol in points:
            got = volts_at(ngs, lib, model, amps)
            ok = abs(got - want) <= tol
            bad += not ok
            print(f"  {label:32s} model {got:8.3f} V   datasheet {want:7.2f} V   {'ok' if ok else 'OFF'}")
    if rec is not None:
        rec.work["models"] = len(CASES)
        rec.work["points"] = sum(len(c[2]) for c in CASES)
    return 1 if bad else 0


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        code = main(rec)
    sys.exit(code)
