#!/usr/bin/env python3
"""Order lists for DigiKey: the parts that finish a board JLCPCB assembled, and whole kits for bare boards.

The parts tables in each design's report/assembly.md are the source; common/orders/kits.json says which
tables make which kit. The script only writes files: it orders nothing and fills no cart.

  build   read the tables, check them against the JLCPCB lists, and write, for one board of each kit,
          common/orders/digikey/<kit>.csv, plus common/orders/other_sources.csv and common/orders/kits.md
  check   look up every DigiKey part number (status, stock, price breaks) with the DigiKey script,
          save common/orders/digikey_check.json, then build again
  order   kit=boards ...: one merged list for DigiKey's list upload, and a list of what to buy elsewhere

Examples:
  python common/fab/order_lists.py build
  python common/fab/order_lists.py check --only-missing
  python common/fab/order_lists.py order d18650_finish=10 poweronly_bare=2 --spare 10
"""
import argparse
import os
import sys

VERSION = "0.1.1"

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ORDERS = os.path.join(ROOT, "common", "orders")
KITS_JSON = os.path.join(ORDERS, "kits.json")
CHECK_JSON = os.path.join(ORDERS, "digikey_check.json")
DIGIKEY_SCRIPT = os.path.join(os.path.expanduser("~"), "repos", "mcp-servers", "digikey", "digikey_mcp.py")


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=_HelpFormatter,
                                epilog=f"Version: {VERSION}")
    p.add_argument("--version", action="version", version=f"order_lists.py {VERSION}")
    sub = p.add_subparsers(dest="cmd", required=True, metavar="{build,check,order}")

    b = sub.add_parser("build", formatter_class=_HelpFormatter,
                       help="write the kit lists from the assembly tables",
                       description="Read the tables, check them, and write the kit lists (one board each).")
    b.add_argument("--verify", action="store_true",
                   help="write nothing; exit 1 if the files on disk differ from what build would write")

    c = sub.add_parser("check", formatter_class=_HelpFormatter,
                       help="look up every DigiKey part number, then build",
                       description="Look up status, stock and price breaks of every DigiKey part number in "
                                   "the kits, save digikey_check.json, then build.")
    c.add_argument("--only-missing", action="store_true",
                   help="keep the saved results and look up only part numbers that have none or failed")
    c.add_argument("--digikey-script", default=DIGIKEY_SCRIPT,
                   help="the DigiKey lookup script; it reads its own credentials")
    c.add_argument("--delay", type=float, default=0.3, help="seconds to wait between lookups")
    c.add_argument("--timeout", type=float, default=90.0, help="seconds allowed for one lookup")

    o = sub.add_parser("order", formatter_class=_HelpFormatter,
                       help="merge kits into one DigiKey list",
                       description="Merge kits into one list for DigiKey's list upload. Writes files only.")
    o.add_argument("kits", nargs="+", metavar="kit=boards", help="a kit name and the number of boards")
    o.add_argument("--spare", type=float, default=0.0,
                   help="percent of spare pieces to add to cheap parts, rounded up")
    o.add_argument("--spare-under", type=float, default=0.50,
                   help="spares are added only to parts whose unit price in the last check is under this (USD)")
    o.add_argument("--out", default=os.path.join(ORDERS, "out"), help="folder for the merged lists")
    return p.parse_args(argv)


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(HERE, ".."))
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import csv  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402
from datetime import date  # noqa: E402

REF = re.compile(r"^[A-Z]{1,3}\d{1,3}$")
RANGE = re.compile(r"^([A-Z]{1,3})(\d{1,3})-([A-Z]{1,3})?(\d{1,3})$")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
MAX_REFERENCE = 48          # DigiKey's limit for a customer reference


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


# ---------------------------------------------------------------- reading the tables

def expand_refs(cell):
    """The reference designators a Ref cell names ("D28-D38 even, R1 R2"), or None when the cell names
    something that is not on the board (a cell, a jumper cap, a cable plug)."""
    text = re.sub(r"\s*[-\u2013]\s*", "-", cell)
    refs, last = [], 0
    for tok in (t for t in re.split(r"[,\s]+", text) if t):
        if tok == "and":
            continue
        if tok in ("even", "odd"):
            if not last:
                return None
            want = 0 if tok == "even" else 1
            start = len(refs) - last
            refs[start:] = [r for r in refs[start:] if int(re.search(r"\d+$", r).group()) % 2 == want]
            last = 0
            continue
        m = RANGE.match(tok)
        if m:
            prefix, a, b = m.group(1), int(m.group(2)), int(m.group(4))
            if (m.group(3) or prefix) != prefix or b < a:
                return None
            new = [f"{prefix}{n}" for n in range(a, b + 1)]
            refs += new
            last = len(new)
        elif REF.match(tok):
            refs.append(tok)
            last = 0
        else:
            return None
    return refs or None


def compact(refs):
    """["D1","D2","D3","R1"] -> "D1-D3 R1"."""
    def split(r):
        m = re.match(r"([A-Z]+)(\d+)$", r)
        return m.group(1), int(m.group(2))
    out, i = [], 0
    while i < len(refs):
        j = i
        while j + 1 < len(refs) and split(refs[j + 1]) == (split(refs[j])[0], split(refs[j])[1] + 1):
            j += 1
        out.append(refs[i] if j == i else f"{refs[i]} {refs[j]}" if j == i + 1 else f"{refs[i]}-{refs[j]}")
        i = j + 1
    return " ".join(out)


def classify(source):
    """Where a Source cell says to buy the part: (kind, part number, link, alternate).
    kind is digikey, mouser, lcsc, shop or none. A DigiKey link anywhere in the cell wins, since these are
    DigiKey lists; alternate is True when it is not the cell's first link."""
    links = LINK.findall(source)
    for n, (text, url) in enumerate(links):
        if "digikey." in url:
            return "digikey", re.sub(r"^DigiKey\s+", "", text.strip()), url, n > 0
    if not links:
        return "none", "", "", False
    text, url = links[0][0].strip(), links[0][1]
    if "mouser." in url:
        return "mouser", re.sub(r"^Mouser\s+", "", text), url, False
    if "lcsc." in url:
        m = re.search(r"C\d+", text)
        return "lcsc", m.group() if m else text, url, False
    return "shop", text, url, False


def make_row(cells, where, problems):
    if len(cells) != 5:
        problems.append(f"{where}: {len(cells)} cells, expected 5 (Ref, Qty, Part, Maker and part number, Source)")
        return None
    ref, qty, part, maker, source = cells
    try:
        q = int(qty)
    except ValueError:
        problems.append(f"{where}: the quantity {qty!r} is not a whole number")
        return None
    refs = expand_refs(ref)
    if refs and len(refs) != q:
        problems.append(f"{where}: {ref!r} names {len(refs)} parts but Qty is {q}")
    kind, pn, url, alt = classify(source)
    return {"name": ref, "refs": refs, "qty": q, "part": part, "maker": maker, "source": source,
            "kind": kind, "pn": pn, "url": url, "alt": alt, "where": where}


def md_tables(path):
    """Every table of a Markdown file whose header row starts with Ref, with the headings above it."""
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    out, stack, i = [], {}, 0
    while i < len(lines):
        m = re.match(r"(#{2,6})\s+(.*\S)", lines[i])
        if m:
            level = len(m.group(1))
            stack = {k: v for k, v in stack.items() if k < level}
            stack[level] = m.group(2)
        elif re.match(r"\|\s*Ref\s*\|", lines[i]):
            head, rows = i + 1, []
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append((i + 1, [c.strip() for c in re.split(r"(?<!\\)\|", lines[i].strip())[1:-1]]))
                i += 1
            out.append({"headings": [stack[k] for k in sorted(stack)], "line": head, "rows": rows})
            continue
        i += 1
    return out


def read_table(tid, spec, cache, problems):
    path = os.path.join(ROOT, spec["file"])
    if path not in cache:
        cache[path] = md_tables(path)
    under = spec.get("under", [])
    hits = [t for t in cache[path] if all(u in t["headings"] for u in under)]
    n = spec.get("n", 1)
    if len(hits) < n:
        problems.append(f"table {tid}: {spec['file']} has {len(hits)} parts tables under {under}, wanted number {n}")
        return {"file": spec["file"], "line": 0, "rows": []}
    rows = []
    for line, cells in hits[n - 1]["rows"]:
        row = make_row(cells, f"{spec['file']}:{line}", problems)
        if row:
            rows.append(row)
    return {"file": spec["file"], "line": hits[n - 1]["line"], "rows": rows}


def jlc_designators(path):
    """Designators of a JLCPCB BOM's rows that have a part number: what JLCPCB fits."""
    refs = set()
    with open(os.path.join(ROOT, path), encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            if (row.get("JLCPCB Part #") or "").strip():
                refs.update(r.strip() for r in (row.get("Designator") or "").split(",") if r.strip())
    return refs


# ---------------------------------------------------------------- putting kits together

def narrow(row, keep):
    """The row cut down to the references in keep (None when none is left)."""
    left = [r for r in row["refs"] if r in keep]
    if not left:
        return None
    if len(left) == len(row["refs"]):
        return row
    return dict(row, refs=left, qty=len(left), name=compact(left))


def take_over(rows, new):
    """Add `new`; it replaces the same references, or the same named item, in the rows already there."""
    if new["refs"]:
        taken, out = set(new["refs"]), []
        for r in rows:
            if r["refs"]:
                r = narrow(r, set(r["refs"]) - taken)
                if r is None:
                    continue
            out.append(r)
        rows[:] = out
    else:
        rows[:] = [r for r in rows if r["refs"] or r["name"] != new["name"]]
    rows.append(new)


def make_kit(spec, tables, problems):
    name, rows, used = spec["name"], [], []

    def table(tid):
        if tid not in tables:
            problems.append(f"kit {name}: no table {tid!r} in kits.json")
            return {"file": "", "line": 0, "rows": []}
        t = tables[tid]
        if f"{t['file']}:{t['line']}" not in used:
            used.append(f"{t['file']}:{t['line']}")
        return t

    for step in spec["steps"]:
        if "add" in step:
            only, skip, prefix = step.get("only"), set(step.get("except", [])), step.get("prefix")
            seen = set()
            for row in table(step["add"])["rows"]:
                if prefix is not None:
                    if not row["part"].startswith(prefix):
                        continue
                    row = dict(row, part=row["part"][len(prefix):].strip())
                if row["refs"]:
                    keep = set(row["refs"]) - skip
                    if only is not None:
                        keep &= set(only)
                    seen |= keep
                    row = narrow(row, keep)
                    if row is None:
                        continue
                else:
                    if row["name"] in skip or (only is not None and row["name"] not in only):
                        continue
                    seen.add(row["name"])
                take_over(rows, dict(row))
            for want in (only or []):
                if want not in seen:
                    problems.append(f"kit {name}: {want!r} is not in table {step['add']}")
        elif "drop" in step:
            gone = set(step["drop"])
            have = {r for row in rows for r in (row["refs"] or [row["name"]])}
            for want in sorted(gone - have):
                problems.append(f"kit {name}: cannot drop {want!r}, it is not in the kit")
            out = []
            for row in rows:
                if row["refs"]:
                    row = narrow(row, set(row["refs"]) - gone)
                    if row is None:
                        continue
                elif row["name"] in gone:
                    continue
                out.append(row)
            rows = out
        elif "copy" in step:
            src = [r for r in table(step["copy"])["rows"] if r["refs"] and step["ref"] in r["refs"]]
            if not src:
                problems.append(f"kit {name}: {step['ref']!r} is not in table {step['copy']}")
                continue
            take_over(rows, dict(src[0], refs=[step["as"]], qty=1, name=step["as"]))
        elif "row" in step:
            row = make_row(step["row"], f"kits.json, kit {name}", problems)
            if row:
                take_over(rows, row)
        else:
            problems.append(f"kit {name}: step {step} has none of add, drop, copy, row")

    kit = dict(spec, rows=rows, tables=used, notes=[])
    refs = {r for row in rows for r in (row["refs"] or [])}
    kit["refs"] = refs
    if spec.get("jlc_bom"):
        fitted = jlc_designators(spec["jlc_bom"])
        kit["fitted"] = fitted
        if spec["kind"] == "finish":
            both = sorted(refs & fitted)
            if both:
                problems.append(f"kit {name}: {compact(both)} is in the kit but {spec['jlc_bom']} has JLCPCB fit it")
        elif spec.get("covers", True):
            missing = sorted(fitted - refs - set(spec.get("leave_empty", [])), key=ref_key)
            if missing:
                kit["notes"].append(f"JLCPCB fits {compact(missing)}; the bare-board table has no row for "
                                    f"{'it' if len(missing) == 1 else 'them'}.")
    return kit


def ref_key(ref):
    m = re.match(r"([A-Z]+)(\d+)$", ref)
    return (m.group(1), int(m.group(2))) if m else (ref, 0)


def load(problems):
    with open(KITS_JSON, encoding="utf-8") as fh:
        cfg = json.load(fh)
    cache = {}
    tables = {tid: read_table(tid, spec, cache, problems) for tid, spec in cfg["tables"].items()}
    kits = [make_kit(spec, tables, problems) for spec in cfg["kits"]]
    by_name = {k["name"]: k for k in kits}
    if len(by_name) != len(kits):
        problems.append("kits.json: two kits have the same name")
    for kit in kits:                      # a finishing kit and JLCPCB together should cover the bare kit
        pair = by_name.get(kit.get("pair", ""))
        if kit.get("pair") and pair is None:
            problems.append(f"kit {kit['name']}: its pair {kit['pair']!r} is not a kit")
        elif pair is not None and "fitted" in kit:
            gap = sorted(pair["refs"] - kit["fitted"] - kit["refs"], key=ref_key)
            if gap:
                kit["notes"].append(f"{compact(gap)}: in the bare-board kit `{pair['name']}`, but neither "
                                    f"fitted by JLCPCB nor in this kit.")
    return cfg, kits, sorted(cache)


def load_check():
    try:
        with open(CHECK_JSON, encoding="utf-8") as fh:
            check = json.load(fh)
    except FileNotFoundError:
        return {"checked": None, "parts": {}}
    for part in check.get("parts", {}).values():
        part.setdefault("checked", check.get("checked"))      # files from 0.1.0 have one day for all parts
    return check


def check_dates(check):
    """The oldest and the newest day on which the parts' figures were looked up, or (None, None)."""
    days = sorted({p["checked"] for p in check.get("parts", {}).values() if p.get("checked") and not p.get("error")})
    return (days[0], days[-1]) if days else (None, None)


def when(check):
    old, new = check_dates(check)
    return f"on {new}" if old == new else f"between {old} and {new}"


# ---------------------------------------------------------------- prices and stock

def buy(info, need):
    """(pieces to buy, cost in USD) for `need` pieces at the last check's prices, or None without prices."""
    if not info or info.get("error") or not info.get("prices"):
        return None
    breaks = sorted((int(q), float(p)) for q, p in info["prices"].items())
    pieces = max(need, int(info.get("moq") or 1), breaks[0][0])
    unit = [p for q, p in breaks if q <= pieces][-1]
    return pieces, pieces * unit


def stock_notes(info, each):
    """What to know before ordering this part, for `each` pieces a board."""
    if not info:
        return ["not looked up"]
    if info.get("error"):
        return [f"lookup failed ({info['error']})"]
    out = []
    if info.get("status") and info["status"] != "Active":
        out.append(f"status: {info['status']}")
    stock = info.get("stock")
    if stock is not None and stock < each * 10:
        out.append("none in stock" if not stock else f"{stock} in stock, 10 boards need {each * 10}")
        if info.get("lead_weeks"):
            out[-1] += f" (lead time {info['lead_weeks']} weeks)"
    moq = int(info.get("moq") or 1)
    if moq > each:
        cost = buy(info, each)
        out.append(f"sold in lots of {moq}" + (f" (${cost[1]:.2f})" if cost else ""))
    return out


def digikey_lines(kit):
    """The kit's DigiKey rows merged by part number: [(pn, qty, reference, rows)]."""
    merged = {}
    for row in kit["rows"]:
        if row["kind"] == "digikey":
            merged.setdefault(row["pn"], []).append(row)
    return [(pn, sum(r["qty"] for r in rows), " ".join(r["name"] for r in rows), rows)
            for pn, rows in merged.items()]


# ---------------------------------------------------------------- writing

def csv_text(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def kit_csv(kit, parts):
    rows = []
    for pn, qty, reference, src in digikey_lines(kit):
        info = parts.get(pn) or {}
        cost = buy(info, qty) if info else None
        rows.append([pn, cost[0] if cost else qty, reference[:MAX_REFERENCE], info.get("mpn") or src[0]["maker"], src[0]["part"]])
    return csv_text(["DigiKey Part Number", "Quantity", "Customer Reference", "Manufacturer Part Number",
                     "Description"], rows)


def other_csv(kits):
    rows = []
    for kit in kits:
        for row in kit["rows"]:
            if row["kind"] != "digikey":
                where = {"mouser": "Mouser", "lcsc": "LCSC", "shop": "other shop", "none": "no source recorded"}
                rows.append([kit["name"], row["name"], row["qty"], row["part"], row["maker"],
                             where[row["kind"]], row["pn"], row["url"]])
    return csv_text(["Kit", "Ref", "Quantity", "Part", "Maker and part number", "Where", "Part number", "Link"],
                    rows)


def money(x):
    return f"${x:,.2f}"


def kit_totals(kit, parts):
    """(DigiKey lines, pieces, cost of 1 board, cost per board at 10, lines without a price)."""
    lines = digikey_lines(kit)
    one = ten = 0.0
    unpriced = 0
    for pn, qty, _, _ in lines:
        a, b = buy(parts.get(pn), qty), buy(parts.get(pn), qty * 10)
        if a is None or b is None:
            unpriced += 1
        else:
            one += a[1]
            ten += b[1] / 10
    return len(lines), sum(q for _, q, _, _ in lines), one, ten, unpriced


def kits_md(cfg, kits, check):
    parts = check["parts"]
    out = ["# Order kits (generated)", "",
           "Generated by `python common/fab/order_lists.py build` from the parts tables in each design's "
           "`report/assembly.md` and from `kits.json`. Do not edit it: change the tables or `kits.json` and "
           "run the script again. A kit is the parts for one board; `digikey/<kit>.csv` is its DigiKey list. "
           "`README.md` in this folder says how the kits are used.", ""]
    if check.get("checked"):
        out += [f"DigiKey status, stock and prices were looked up {when(check)} "
                "(`digikey_check.json`). They change: run `order_lists.py check` again before ordering. "
                "The two price columns are the DigiKey lines only, at the price breaks of that day, with "
                "minimum order quantities applied; shipping and tax are not in them.", ""]
    else:
        out += ["DigiKey stock and prices have not been looked up yet (`order_lists.py check`).", ""]
    out += ["| Kit | Board | For | Status | DigiKey lines | Pieces | Bought elsewhere | 1 board | Each of 10 |",
            "|---|---|---|---|---|---|---|---|---|"]
    for kit in kits:
        n, pieces, one, ten, unpriced = kit_totals(kit, parts)
        others = sum(1 for r in kit["rows"] if r["kind"] != "digikey")
        mark = "" if not unpriced else f" (+{unpriced} not priced)"
        price = ("", "") if not check.get("checked") else (money(one) + mark, money(ten) + mark)
        kind = "finish a JLCPCB board" if kit["kind"] == "finish" else "bare board"
        out.append(f"| `{kit['name']}` | {kit['board']} | {kind} | {kit.get('status', 'current')} | {n} | "
                   f"{pieces} | {others} | {price[0]} | {price[1]} |")
    out += ["", "A kit marked proposed goes with a JLCPCB list that does not exist yet (see the review rows "
            "its text names).", ""]
    for kit in kits:
        out += [f"## `{kit['name']}`", "", f"{kit['board']}. {kit['what']}", "",
                "- Tables: " + ", ".join(f"`{t}`" for t in kit["tables"])]
        if kit.get("jlc_bom"):
            out.append(f"- JLCPCB list checked against: `{kit['jlc_bom']}`")
        if kit.get("leave_empty"):
            out.append(f"- Left empty in this build: {compact(kit['leave_empty'])}")
        for row in kit["rows"]:
            if row["kind"] == "digikey":
                continue
            where = {"mouser": f"Mouser {row['pn']}", "lcsc": f"LCSC {row['pn']}", "shop": row["pn"],
                     "none": "no source recorded"}[row["kind"]]
            out.append(f"- Not from DigiKey: {row['name']}, {row['qty']} x {row['part']} "
                       f"({row['maker']}): {where}")
        for pn, qty, reference, src in digikey_lines(kit):
            notes = stock_notes(parts.get(pn), qty) if check.get("checked") else []
            if any(r["alt"] for r in src):
                notes.append("the DigiKey part is an alternate to the table's first source")
            if notes:
                out.append(f"- `{pn}` ({reference}, {qty} a board): " + "; ".join(notes))
        out += [f"- Check: {note}" for note in kit["notes"]]
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def outputs(cfg, kits, check):
    files = {os.path.join(ORDERS, "digikey", f"{k['name']}.csv"): kit_csv(k, check["parts"]) for k in kits}
    files[os.path.join(ORDERS, "other_sources.csv")] = other_csv(kits)
    files[os.path.join(ORDERS, "kits.md")] = kits_md(cfg, kits, check)
    return files


def do_build(rec, verify=False):
    rec.phase("read")
    problems = []
    cfg, kits, sources = load(problems)
    for path in [KITS_JSON] + sources:
        rec.add_file(path)
    check = load_check()
    pns = {pn for k in kits for pn, _, _, _ in digikey_lines(k)}
    rec.work.update(kits=len(kits), digikey_part_numbers=len(pns), problems=len(problems))
    if problems:
        print(f"{len(problems)} problems, nothing written:")
        for p in problems:
            print("  " + p)
        rec.error = f"{len(problems)} problems in the tables or kits.json"
        return 1
    rec.phase("write")
    files = outputs(cfg, kits, check)
    stale = []
    for path, text in files.items():
        try:
            with open(path, encoding="utf-8", newline="") as fh:
                same = fh.read().replace("\r\n", "\n") == text      # a checkout may have turned LF into CRLF
        except FileNotFoundError:
            same = False
        if not same:
            stale.append(rel(path))
            if not verify:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
    folder = os.path.join(ORDERS, "digikey")
    extra = [rel(os.path.join(folder, f)) for f in sorted(os.listdir(folder))
             if os.path.join(folder, f) not in files] if os.path.isdir(folder) else []
    notes = sum(len(k["notes"]) for k in kits)
    print(f"{len(kits)} kits, {len(pns)} DigiKey part numbers, {notes} notes from the checks (see kits.md).")
    if extra:
        print("Not a kit any more, delete by hand: " + ", ".join(extra))
    if verify:
        if stale or extra:
            print("Out of date: " + ", ".join(stale + extra))
            print("Run: python common/fab/order_lists.py build")
            rec.error = "order lists out of date"
            return 1
        print("The order lists are up to date.")
    else:
        print(f"{len(stale)} files written, {len(files) - len(stale)} unchanged, in {rel(ORDERS)}.")
    return 0


def lookup(script, pn, timeout):
    """One part number's record from the DigiKey script, or {"error": ...}."""
    try:
        run = subprocess.run([sys.executable, script, "part", pn, "--json"], capture_output=True, text=True,
                             encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"error": "timed out"}
    if run.returncode != 0:
        tail = (run.stderr or run.stdout or "").strip().splitlines()
        return {"error": (tail[-1] if tail else f"exit {run.returncode}")[:160]}
    try:
        data = json.loads(run.stdout)
    except ValueError:
        return {"error": "the answer was not JSON"}
    found = data if isinstance(data, list) else [data]
    found = [d for d in found if isinstance(d, dict)]
    if not found:
        return {"error": "not found"}
    part = next((d for d in found if any(p.get("digikey_pn") == pn for p in d.get("packages") or [])), found[0])
    pack = next((p for p in part.get("packages") or [] if p.get("digikey_pn") == pn), None)
    rec = {k: part.get(k) for k in ("mpn", "manufacturer", "description", "status", "lead_weeks", "url")}
    if pack is None:
        rec.update(error="DigiKey does not list this part number among the part's packagings",
                   packagings=[p.get("digikey_pn") for p in part.get("packages") or []])
        return rec
    stock = pack.get("stock")
    rec.update(package=pack.get("package"), moq=pack.get("moq"), prices=pack.get("prices") or {},
               stock=part.get("stock") if stock is None else stock)
    return rec


def do_check(rec, args):
    rec.phase("read")
    problems = []
    _, kits, _ = load(problems)
    if problems:
        print(f"{len(problems)} problems in the tables or kits.json; run build to see them.")
        rec.error = "problems in the tables"
        return 1
    if not os.path.isfile(args.digikey_script):
        print(f"The DigiKey script is not at {args.digikey_script} (see --digikey-script).")
        rec.error = "no DigiKey script"
        return 1
    pns = sorted({pn for k in kits for pn, _, _, _ in digikey_lines(k)})
    check = load_check()
    known = check["parts"]
    todo = [pn for pn in pns if not args.only_missing or not known.get(pn) or known[pn].get("error")]
    rec.work.update(part_numbers=len(pns), lookups=len(todo))
    rec.phase("lookup")
    today, failed, kept = date.today().isoformat(), 0, []
    for n, pn in enumerate(todo, 1):
        new = lookup(args.digikey_script, pn, args.timeout)
        failed += 1 if new.get("error") else 0
        if new.get("error") and known.get(pn) and not known[pn].get("error"):
            kept.append(f"{pn}: {new['error']}; the figures of {known[pn].get('checked')} are kept")
        else:
            known[pn] = dict(new, checked=today)
        if n % 10 == 0 or n == len(todo):
            print(f"  {n} of {len(todo)} looked up, {failed} failed", flush=True)
        time.sleep(max(args.delay, 0))
    check["parts"] = {pn: known[pn] for pn in pns}      # drop numbers no kit uses any more
    check["checked"] = check_dates(check)[0]             # the day of the oldest figures in use
    rec.work["failed"] = failed
    rec.phase("write")
    os.makedirs(ORDERS, exist_ok=True)
    with open(CHECK_JSON, "w", encoding="utf-8", newline="") as fh:
        json.dump(check, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for line in kept[:20]:
        print("  " + line)
    if len(kept) > 20:
        print(f"  ... and {len(kept) - 20} more kept as they were")
    for pn in pns:
        if check["parts"][pn].get("error"):
            print(f"  {pn}: {check['parts'][pn]['error']}")
    code = do_build(rec)
    if failed:
        print(f"{failed} of {len(todo)} lookups failed.")
        rec.error = f"{failed} lookups failed"
        return 1
    return code


def do_order(rec, args):
    rec.phase("read")
    problems = []
    _, kits, _ = load(problems)
    by_name = {k["name"]: k for k in kits}
    wanted = []
    for item in args.kits:
        name, _, count = item.partition("=")
        if name not in by_name or not count.isdigit() or int(count) < 1:
            problems.append(f"{item!r}: give a kit name from kits.md and a number of boards, as kit=10")
        else:
            wanted.append((by_name[name], int(count)))
    if problems:
        for p in problems:
            print(p)
        rec.error = "problems"
        return 1
    check = load_check()
    parts = check["parts"]
    need, refs, others = {}, {}, []
    for kit, boards in wanted:
        for pn, qty, reference, _ in digikey_lines(kit):
            need[pn] = need.get(pn, 0) + qty * boards
            refs.setdefault(pn, []).append(f"{kit['name']}:{reference}")
        for row in kit["rows"]:
            if row["kind"] != "digikey":
                others.append([kit["name"], boards, row["name"], row["qty"] * boards, row["part"], row["maker"],
                               row["kind"], row["pn"], row["url"]])
    rows, total, unpriced, warnings = [], 0.0, 0, []
    for pn in sorted(need):
        info, pieces = parts.get(pn), need[pn]
        cost = buy(info, pieces)
        if args.spare and cost and cost[1] / cost[0] < args.spare_under:
            pieces = math.ceil(round(pieces * (100 + args.spare) / 100, 6))      # 100 at 10% is 110, not 111
            cost = buy(info, pieces)
        if cost:
            if cost[0] > pieces:
                warnings.append(f"{pn}: {pieces} needed, sold in lots of {info.get('moq')}: {cost[0]} ordered")
            pieces, total = cost[0], total + cost[1]
        else:
            unpriced += 1
        if not info:
            warnings.append(f"{pn}: not looked up")
        elif info.get("error"):
            warnings.append(f"{pn}: lookup failed ({info['error']})")
        elif info.get("status") and info["status"] != "Active":
            warnings.append(f"{pn}: status: {info['status']}")
        if info and not info.get("error") and info.get("stock") is not None and info["stock"] < pieces:
            warnings.append(f"{pn}: {info['stock']} in stock, {pieces} wanted")
        rows.append([pn, pieces, "; ".join(refs[pn])[:MAX_REFERENCE]])
    rec.work.update(kits=len(wanted), lines=len(rows), boards=sum(b for _, b in wanted))
    rec.phase("write")
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "digikey_order.csv"), "w", encoding="utf-8", newline="") as fh:
        fh.write(csv_text(["DigiKey Part Number", "Quantity", "Customer Reference"], rows))
    with open(os.path.join(args.out, "other_sources.csv"), "w", encoding="utf-8", newline="") as fh:
        fh.write(csv_text(["Kit", "Boards", "Ref", "Quantity", "Part", "Maker and part number", "Where",
                           "Part number", "Link"], others))
    print(f"{len(rows)} DigiKey lines, {sum(r[1] for r in rows)} pieces, in {os.path.join(args.out, 'digikey_order.csv')}")
    if check.get("checked"):
        print(f"About {money(total)} at the prices looked up {when(check)}, before shipping and tax"
              + (f"; {unpriced} lines have no price." if unpriced else "."))
    else:
        print("No prices: run check first.")
    print(f"{len(others)} lines to buy elsewhere, in other_sources.csv.")
    for w in warnings:
        print("  " + w)
    print("Nothing was ordered and no cart was filled: upload the list at DigiKey yourself.")
    return 0


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        if _ARGS.cmd == "build":
            code = do_build(rec, verify=_ARGS.verify)
        elif _ARGS.cmd == "check":
            code = do_check(rec, _ARGS)
        else:
            code = do_order(rec, _ARGS)
        if code:
            sys.exit(code)      # inside the block, so that the record carries the exit code
