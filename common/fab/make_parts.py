"""Rebuild a board's fab/parts.csv from its fab/jlcpcb/bom.csv and the JLCPCB parts database.

Usage:  python common/fab/make_parts.py FAB_DIR [path to jlcpcb.db]
  FAB_DIR  the board's fab folder, for example designs/preliminary/combined/fab

JLCPCB columns are refreshed from the database. The PCBWay and Notes columns
are filled in by hand and are kept (matched by MPN) when the file is rebuilt.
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
    ap.add_argument("fab_dir", metavar="FAB_DIR",
                    help="the board's fab folder, for example designs/preliminary/combined/fab")
    ap.add_argument("db_path", metavar="DB_PATH", nargs="?", default=None,
                    help="path to jlcpcb.db (default: %%APPDATA%%/konnect/jlcpcb.db)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import csv
import sqlite3
from pathlib import Path

KEPT = ["PCBWay source", "PCBWay unit price USD", "Notes"]
COLS = ["Designators", "Qty", "Value", "Footprint", "Manufacturer", "MPN", "JLCPCB part",
        "JLCPCB type", "JLCPCB unit price USD", "JLCPCB stock"] + KEPT


def main(fab_dir, db_path=None, rec=None):
    FAB = Path(fab_dir)
    BOM = FAB / "jlcpcb" / "bom.csv"
    OUT = FAB / "parts.csv"
    DB = Path(db_path) if db_path is not None else Path(os.environ["APPDATA"]) / "konnect" / "jlcpcb.db"
    if rec is not None:
        rec.add_file(BOM)
        rec.add_file(DB)

    kept = {}
    if OUT.exists():
        with OUT.open(newline="", encoding="utf-8") as f:
            kept = {r["MPN"]: {k: r.get(k, "") for k in KEPT} for r in csv.DictReader(f)}

    db = sqlite3.connect(DB)
    rows = []
    with BOM.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            part = r["JLCPCB Part #"]
            hit = db.execute("select Manufacturer, Library_Type, Price, Stock from components where LCSC=?",
                             (part,)).fetchone() or ("", "not in database", "", "")
            row = {"Designators": r["Designator"], "Qty": len(r["Designator"].split(",")),
                   "Value": r["Comment"], "Footprint": r["Footprint"].split(":")[-1],
                   "Manufacturer": hit[0], "MPN": r["MPN"], "JLCPCB part": part,
                   "JLCPCB type": hit[1], "JLCPCB unit price USD": hit[2], "JLCPCB stock": hit[3]}
            row.update(kept.get(r["MPN"], dict.fromkeys(KEPT, "")))
            rows.append(row)

    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows(rows)
    parts_count = sum(r["Qty"] for r in rows)
    total = sum(r["Qty"] * r["JLCPCB unit price USD"] for r in rows if r["JLCPCB unit price USD"] != "")
    if rec is not None:
        rec.work["lines"] = len(rows)
        rec.work["parts"] = parts_count
    print(f"wrote {OUT}: {len(rows)} lines, {parts_count} parts, JLCPCB parts total ${total:.2f}")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.fab_dir, _ARGS.db_path, rec)
