"""Make a short, self-contained brief (and its evidence folder) for an outside review of ONE design.

    python common/review_brief.py d18650 --out C:/Users/Jim/AppData/Local/Temp/rv/d18650
    python common/review_brief.py d18650 --out <folder> --since last         only what changed since the newest review
    python common/review_brief.py d18650 --out <folder> --since b0237db      only what changed since that commit
    python common/review_brief.py updatedSimple --out <folder> --focus "the white LEDs" --max-findings 10

Why: a reviewer that explores the repository by itself reads whole files again and again (the netlist, the
200 KB review history, the 31 KB AGENTS.md) and every tool call sends everything read so far again. This script
does that exploring once, in plain code, and writes into --out:

  brief.md              the prompt: rules, the design's facts (boards, key figures, ERC/DRC counts, open review
                        rows), what to read and what not to, the report format and the first free finding number
  evidence/             git_log.txt, files.txt, <board>_erc.rpt and <board>_drc.rpt (kicad-cli, run on copies),
                        fab_check.txt (bom.csv, cpl.csv and gerbers against the board, common/fab/fab_check.py),
                        open_rows.md (the open review rows in full),
                        and with --since changes_since.txt (a stat and the text diff of small files)

The reviewer is told to read each board's netlist.md instead of the .kicad_sch, to search the .kicad_pcb instead
of opening it, to compare with earlier reviews only through <reviewer>_findings_index.md (one line per finding),
and to give the report as its final answer (agy_run.py --out saves it). It prints the agy_run.py command to start it.
The archived designs (preliminary, powerOnly) are refused. KiCad 10 is found through KICAD_BIN (default C:\\Program Files\\KiCad\\10.0\\bin).
"""
import argparse
import os
import sys

VERSION = "0.2.1"
ARCHIVED = {"preliminary", "powerOnly"}


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("design", help="folder name under designs/ (not an archived one)")
    ap.add_argument("--out", required=True, metavar="FOLDER", help="folder for brief.md and evidence/ (outside the repository)")
    ap.add_argument("--reviewer", default="antigravity", choices=["antigravity", "fable"], help="whose findings index and numbering")
    ap.add_argument("--since", metavar="COMMIT", help="review only what changed since this commit, or \"last\" for the commit of the reviewer's newest review (adds changes_since.txt)")
    ap.add_argument("--focus", metavar="TEXT", help="one extra thing to concentrate on")
    ap.add_argument("--max-findings", type=int, default=15, help="most findings to report")
    ap.add_argument("--model", default="ag-n", help="shorthand used in the printed agy_run.py command")
    ap.add_argument("--no-checks", action="store_true", help="skip ERC and DRC (use the reports already in evidence/)")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.dirname(os.path.abspath(__file__))
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
from pathlib import Path  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
KICAD_BIN = Path(os.environ.get("KICAD_BIN", r"C:\Program Files\KiCad\10.0\bin"))
COPY_SKIP = shutil.ignore_patterns("*.bak", "*.png", "*.pdf", "*.step", "*.wrl", "3dmodels", "models", "*-backups", "fp-info-cache")
MAX_DIFF_FILE = 60_000          # bytes: text files bigger than this appear in the stat only
MAX_DIFF_TOTAL = 200_000


def _git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


def _boards(design):
    out = []
    for pcb in sorted((ROOT / "designs" / design).rglob("*.kicad_pcb")):
        rel = pcb.relative_to(ROOT).as_posix()
        if "/review/" in rel or "/report/" in rel or "/archive/" in rel:
            continue
        sch = pcb.with_suffix(".kicad_sch")
        if sch.exists() and pcb.parent.name == "kicad":
            out.append((pcb.parent.parent.name, pcb, sch))
    return out


def _run_checks(label, pcb, sch, ev):
    """ERC and DRC (with schematic parity) on a copy that has the library tables and .pretty folders."""
    cli = KICAD_BIN / "kicad-cli.exe"
    if not cli.exists():
        return f"kicad-cli not found at {cli}"
    with tempfile.TemporaryDirectory(prefix="rvbrief_") as tmp:
        cp = Path(tmp) / "k"
        shutil.copytree(pcb.parent, cp, ignore=COPY_SKIP)
        for kind, args, src in (("erc", ["sch", "erc"], sch), ("drc", ["pcb", "drc", "--schematic-parity"], pcb)):
            outp = ev / f"{label}_{kind}.rpt"
            r = subprocess.run([str(cli), *args, "--severity-all", "-o", str(outp), str(cp / src.name)],
                               capture_output=True, text=True, timeout=300)
            if r.returncode not in (0, 5) and not outp.exists():
                return f"{kind} failed: {(r.stdout + r.stderr).strip()[:200]}"
    return ""


def _count(report):
    if not report.exists():
        return "not run"
    t = report.read_text(encoding="utf-8", errors="replace")
    found = re.findall(r"\*\* Found (\d+) ([^*]+?) \*\*", t)
    sev = {s: len(re.findall(rf"\[{s}\]|; {s}\b", t)) for s in ("error", "warning")}
    parts = [f"{n} {w.strip()}" for n, w in found]
    return ", ".join(parts) if parts else f"{sev['error']} errors, {sev['warning']} warnings"


def _next_number(reviewer):
    t = (ROOT / "common" / f"{reviewer}_review.md").read_text(encoding="utf-8")
    m = re.search(r"Next free finding number: \*?\*?([A-Z]+)-(\d+)", t)
    return (m.group(1), int(m.group(2))) if m else ("AG" if reviewer == "antigravity" else "FR", 1)


def _last_review(design, reviewer):
    """(commit, title, date) of the first row of the review file's contents table, or None."""
    f = ROOT / "designs" / design / "review" / f"{reviewer}_review.md"
    if not f.exists():
        return None
    m = re.search(r"^\| (\d{4}-\d\d-\d\d) \| \[([^\]]+)\].*\| `([0-9a-f]{7,40})`[^|]*\|\s*$", f.read_text(encoding="utf-8"), re.M)
    return (m.group(3), m.group(2), m.group(1)) if m else None


def _changes(since, design, ev):
    d = f"designs/{design}"
    stat = _git("diff", "--stat=140", since, "HEAD", "--", d, ":!*/review/*", ":!*/report/*", ":!*.png", ":!*.pdf", ":!*.bak")
    names = _git("diff", "--name-only", since, "HEAD", "--", d, ":!*/review/*", ":!*/report/*").split()
    parts, total = [], 0
    for n in names:
        if not n.endswith((".md", ".json", ".py", ".csv", ".txt")):
            continue
        diff = _git("diff", since, "HEAD", "--", n)
        if len(diff.encode()) > MAX_DIFF_FILE or total + len(diff) > MAX_DIFF_TOTAL:
            parts.append(f"(diff of {n} left out: too long; see the stat)\n")
            continue
        total += len(diff)
        parts.append(diff)
    text = f"git diff --stat {since}..HEAD for {d}\n\n{stat}\n\n" + "\n".join(parts)
    (ev / "changes_since.txt").write_text(text, encoding="utf-8")
    return len(names), len(text.encode("utf-8"))


def _script(path, *args):
    r = subprocess.run([sys.executable, str(ROOT / path), *args], cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.stdout.strip() or (f"({path} failed: {r.stderr.strip()[-300:]})" if r.returncode else "")


def _size(p):
    return f"{p.stat().st_size / 1024:.0f} KB" if p.exists() else "missing"


def main(rec):
    a = _ARGS
    design = a.design
    if design in ARCHIVED:
        sys.exit(f"The {design} design is archived: no reviews of it (AGENTS.md).")
    ddir = ROOT / "designs" / design
    if not ddir.is_dir():
        sys.exit(f"No design folder {ddir}")
    out = Path(a.out).resolve()
    if ROOT in out.parents or out == ROOT:
        sys.exit("--out must be outside the repository")
    since = a.since
    if since == "last":
        last = _last_review(design, a.reviewer)
        if not last:
            sys.exit(f"{design} has no {a.reviewer} review with a commit in its contents table: give a commit, or leave --since out for a full review")
        since = last[0]
        print(f"since {since}: \"{last[1]}\", {last[2]}. If that review covered only one board, give an older commit for the others.")
    if since and not _git("rev-parse", "--verify", "--quiet", since + "^{commit}").strip():
        sys.exit(f"no commit {since} in this repository")
    ev = out / "evidence"
    ev.mkdir(parents=True, exist_ok=True)
    rec.phase("evidence")
    commit = _git("rev-parse", "--short", "HEAD").strip()
    dirty = bool(_git("status", "--porcelain", "--", f"designs/{design}").strip())
    (ev / "git_log.txt").write_text(_git("log", "-25", "--stat=100", "--format=%h %ad %s", "--date=short", "--", f"designs/{design}"),
                                    encoding="utf-8")
    (ev / "files.txt").write_text(_git("ls-files", f"designs/{design}"), encoding="utf-8")
    boards = _boards(design)
    problems = []
    if not a.no_checks:
        for label, pcb, sch in boards:
            err = _run_checks(label, pcb, sch, ev)
            if err:
                problems.append(f"{label}: {err}")
    rec.phase("digest")
    changes = None
    if since:
        changes = _changes(since, design, ev)
        if not changes[0]:
            sys.exit(f"nothing in designs/{design} changed since {since} (reviews and the report aside): no review needed")
    rows = _script("report/records.py", "list", "--design", design)
    ids = re.findall(r"^([A-Z]+-\d+) ", rows, re.M)
    (ev / "open_rows.md").write_text(_script("report/records.py", "show", *ids) if ids else "(none)", encoding="utf-8")
    fab = _script("common/fab/fab_check.py", design, "--known") or "(no board with JLCPCB files)"
    (ev / "fab_check.txt").write_text(fab, encoding="utf-8")
    fab = "\n".join(x for x in fab.splitlines() if not x.startswith("  known"))
    try:
        dj = json.loads((ddir / "design.json").read_text(encoding="utf-8"))
        kf = json.dumps({"description": dj.get("description"), "status": dj.get("status"), "key_figures": dj.get("key_figures"),
                         "constraints": dj.get("constraints")}, ensure_ascii=False, indent=1)
    except (OSError, ValueError):
        kf = "(no design.json)"
    if len(kf) > 9000:
        kf = kf[:9000] + "\n... (cut; the rest is in design.json)"
    pre, num = _next_number(a.reviewer)
    idx = ddir / "review" / f"{a.reviewer}_findings_index.md"
    base = ROOT.as_posix()
    btab = "\n".join(
        f"- **{lab}**: `{sch.parent.relative_to(ROOT).as_posix()}/netlist.md` ({_size(sch.parent / 'netlist.md')}), "
        f"{pcb.name} ({_size(pcb)}, search it, do not open it), `{pcb.parent.parent.relative_to(ROOT).as_posix()}/board.json`, `fab/` "
        f"(bom.csv, cpl.csv, quote.md where they exist). ERC: {_count(ev / (lab + '_erc.rpt'))}; DRC with parity: {_count(ev / (lab + '_drc.rpt'))}."
        for lab, pcb, sch in boards) or "- (no KiCad boards found: read the design's files)"
    scope = (f"\n## What changed\n\nReview **only what changed since commit {since}**: read `{out.as_posix()}/evidence/changes_since.txt` "
             f"({changes[0]} files, {changes[1] // 1024} KB) first, then open only what those changes touch, including what they could break "
             f"elsewhere. Do not repeat a full review of untouched parts.\n") if changes else ""
    focus = f"\n## Focus\n\n{a.focus}\n" if a.focus else ""
    brief = f"""You are doing an independent, read-only design review of ONE hardware design, `designs/{design}`, in the git repository at {base} (commit {commit}{', with uncommitted changes in the design' if dirty else ''}). Do not modify, create or delete any file there.

The repository holds rowing-shell navigation lights (a red and green bow light and a white stern light), each a board standing in a translucent tube with an opaque screw cap over its top end, drop-in replacements for the RowKraft light's board. The user's board words: **top** y = 0 (USB-C and switch end, in the cap), **bottom** the other short edge, two long edges x = 0.8 and x = 55.8 (d18650/preliminary frame). Red is to port and green to starboard, with the LED edge toward the bow. Other designs say where theirs differ.

## Rules

- Use only your file read, list and search tools. Run no shell command (a refused command ends a headless run with no answer).
- `AGENTS.md` is loaded for you but it is about how the repository is edited: ignore it, and do not read the part that was cut off. Do not open pictures, PDFs, `.bak` files, `archive/` folders or any `*_review*.md` file except the ones named below.
- Be economical: each tool call sends everything read so far again. Read a file once, in as few calls as possible, and search with a designator or net name instead of opening a big file. Do not write prose between tool calls.
- Evidence for every finding: file, designators, nets, coordinates, datasheet figures, your calculation. Keep proven faults apart from suspected ones; say what you could not check.

## The design

{btab}

Evidence files, already made for you in `{out.as_posix()}/evidence/`: `git_log.txt` (last 25 commits touching the design), `files.txt`, `fab_check.txt`, `open_rows.md`, and each board's `*_erc.rpt` and `*_drc.rpt` (KiCad 10, all severities, run today on copies). {'Not run: ' + '; '.join(problems) if problems else ''}

Key figures from `designs/{design}/design.json` (the file has more):

```json
{kf}
```

Open or optional rows of the review summaries for this design (id, status, date, title; the full rows are in `evidence/open_rows.md`, so do not open `REVIEWS.md`). They are known: do not report them again unless you can settle one or show it is wrong:

```text
{rows or '(none)'}
```
{scope}{focus}
## What to check

1. Schematic (from `netlist.md`): every IC's pins against its datasheet, power path, charging and cell protection, reversed cell or plug, LED currents and driver settings, on/off, absolute maximum ratings, flat cell and first power-up.
2. Board (search the `.kicad_pcb`): placement against the tube and the edges, LED faces and sides, parts under the cap, courtyards, track width against current, thermal, connectors, silkscreen and polarity marks, the ERC and DRC reports.
3. Fab files. A script has already compared them, so do not do it again: part numbers and footprints in `bom.csv` with `netlist.md`, designators, sides and positions in `cpl.csv` with the board, and the age of the gerbers. Its result is below (the reasons for the known ones are in `evidence/fab_check.txt`). Check only what it cannot: the part numbers of parts listed as "not compared", whether a difference matters, that the chosen parts suit their value and rating, rotations of polarized parts, and `quote.md` against the BOM.

```text
{fab}
```

4. Requirements: brightness and range, sector cut-offs, run time, charge time and cost as the design's documents state them, and whether the simulation results support them.
5. Variants: differences from the base board not listed in `board.json`, and fixes made to one board and not the others.

Do all of this BEFORE you open anything under `designs/{design}/review/`.

## Earlier reviews

Then read only `designs/{design}/review/{a.reviewer}_findings_index.md` ({_size(idx)}; one line per earlier finding with Claude's verdict){' and nothing else from that folder' if idx.exists() else ' (it does not exist yet: then read nothing from that folder)'}. For each finding of yours say New or Known (<ID>). Open an earlier response only to dispute a verdict, and name which one.

## Report

Give the whole report as your final answer (it is saved from there), in Markdown, with at most {a.max_findings} findings, the most important first. Start with the model name and reasoning level you ran at as far as you know them, the commit, and your method in two lines. Then:

1. **Verdict**: is the design ready to order as prototypes, and what must be done first.
2. **Findings**: a table (ID, title, severity Critical / High / Medium / Low / Info, Proven or Suspected, board, New or Known), then for each finding at most 6 lines: evidence, then recommendation. Number them {pre}-{num}, {pre}-{num + 1}, and so on: those are final numbers.
3. **Earlier conclusions you disagree with**, and why (one line each).
4. **What to measure on the first boards**, in priority order, at most 6 lines.
5. **Found sound, and could not check**, at most 8 lines.
"""
    (out / "brief.md").write_text(brief, encoding="utf-8")
    rec.work.update({"boards": len(boards), "brief_bytes": len(brief.encode("utf-8")), "since": since})
    total = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"wrote {out / 'brief.md'} ({len(brief.encode('utf-8')) / 1024:.1f} KB) and evidence/ ({total / 1024:.0f} KB in all)")
    if problems:
        print("checks: " + "; ".join(problems))
    cmd = (f'python "$HOME\\.claude\\scripts\\agy_run.py" {a.model} --prompt-file "{out / "brief.md"}" --profile read '
           f'--cwd "{ROOT}" --add-dir "{out}" --out "{out / "review.md"}"')
    print("start it with:\n  " + cmd)


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(rec)
