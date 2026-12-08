"""Rebuild fab/parts.csv from fab/jlcpcb/bom.csv and the JLCPCB parts database.

Usage:  python fab/make_parts.py [path to jlcpcb.db]

JLCPCB columns are refreshed from the database. The PCBWay and Notes columns
are filled in by hand and are kept (matched by MPN) when the file is rebuilt.
"""
import csv
import os
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOM = HERE / "jlcpcb" / "bom.csv"
OUT = HERE / "parts.csv"
DB = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(os.environ["APPDATA"]) / "konnect" / "jlcpcb.db"
KEPT = ["PCBWay source", "PCBWay unit price USD", "Notes"]
COLS = ["Designators", "Qty", "Value", "Footprint", "Manufacturer", "MPN", "JLCPCB part",
        "JLCPCB type", "JLCPCB unit price USD", "JLCPCB stock"] + KEPT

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
total = sum(r["Qty"] * r["JLCPCB unit price USD"] for r in rows if r["JLCPCB unit price USD"] != "")
print(f"wrote {OUT}: {len(rows)} lines, {sum(r['Qty'] for r in rows)} parts, JLCPCB parts total ${total:.2f}")
