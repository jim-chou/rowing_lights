"""Keep each design's outside-review files small: the newest review stays, older ones move to archive/.

    python common/rotate_reviews.py                       dry run: say what would move, change nothing
    python common/rotate_reviews.py --apply               do it
    python common/rotate_reviews.py --design d18650 --keep 2 --apply

For every designs/<design>/review/<reviewer>_review.md and <reviewer>_review_response.md that holds more than
--keep reviews (a review is a section that starts with an `<a id="..."></a>` line), the oldest sections move to
designs/<design>/review/archive/<file stem>_<anchor>.md; the anchor starts with the review's date. The newest
file keeps its introduction and contents table, with the links pointed at the archive. Links to the moved
sections in every tracked Markdown file (and plain-text references such as `antigravity_review.md#anchor`) are
rewritten to the new place, and relative links inside a moved section are made right for the deeper folder.

Then it writes designs/<design>/review/<reviewer>_findings_index.md: one line per finding (id, title, verdict,
where the full text is), built from the response files. Give it to a reviewer to avoid repeating earlier
findings, instead of the whole history. The index is generated: never edit it. Safe to run again at any time.

The archived designs (preliminary, powerOnly) are skipped, and so is a reviewer with only one review (fable_review.md).
"""
import argparse
import os
import sys

VERSION = "0.1.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("--apply", action="store_true", help="write the changes (without it, only report)")
    ap.add_argument("--design", action="append", metavar="NAME",
                    help="design folder under designs/ (repeatable); all but the archived ones if left out")
    ap.add_argument("--keep", type=int, default=1, metavar="N", help="reviews kept in the main file")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.dirname(os.path.abspath(__file__))
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import posixpath  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402
from pathlib import Path  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SKIP_DESIGNS = {"preliminary", "powerOnly"}
ANCHOR = re.compile(r'^<a id="([^"]+)"></a>\s*$')
LINK = re.compile(r"\]\(([^)\s]+)\)")
REF = re.compile(r"((?:[\w.\-]+/)*)((?:antigravity|fable)_review(?:_response)?)\.md#([\w\-]+)")
TITLE = re.compile(r"^## (.+)$", re.M)


def _read(p):
    return p.read_text(encoding="utf-8")


def _write(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def _sections(text):
    """(preamble, [(anchor, body)]) with the '---' separators removed from the ends of each part."""
    lines = text.split("\n")
    starts = [i for i, ln in enumerate(lines) if ANCHOR.match(ln)]
    if not starts:
        return text, []
    pre = "\n".join(lines[:starts[0]]).rstrip()
    pre = re.sub(r"\n---\s*$", "", pre).rstrip() + "\n"
    out = []
    for n, s in enumerate(starts):
        e = starts[n + 1] if n + 1 < len(starts) else len(lines)
        body = "\n".join(lines[s:e]).rstrip()
        body = re.sub(r"\n---\s*$", "", body).rstrip() + "\n"
        out.append((ANCHOR.match(lines[s]).group(1), body))
    return pre, out


def _tracked_md():
    out = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / ln for ln in out.splitlines() if ln and "outside_reviews_backup" not in ln]


def _split_fences(text):
    """Yield (is_code, chunk) so links in fenced blocks are left alone."""
    parts = re.split(r"(^```.*?^```[^\n]*$)", text, flags=re.M | re.S)
    for i, p in enumerate(parts):
        yield i % 2 == 1, p


def _rewrite(text, file_dir, review_dirs, moved, own_stem=None):
    """Point links and references at moved sections.

    file_dir: folder (relative to ROOT, posix) the text will live in as far as relative links go.
    moved: {(review_dir, stem, anchor): archive_filename}.
    own_stem: when the text is a section of <own_stem>.md in review_dirs[0] ('#anchor' alone refers to it).
    """
    def target_for(prefix, stem, frag):
        d = posixpath.normpath(posixpath.join(file_dir, prefix)) if prefix else file_dir
        name = moved.get((d, stem, frag))
        return None if name is None else name

    def ref_sub(m):
        prefix, stem, frag = m.groups()
        name = target_for(prefix, stem, frag)
        if name is None:
            return m.group(0)
        d = posixpath.normpath(posixpath.join(file_dir, prefix)) if prefix else file_dir
        if file_dir.endswith("/archive") and d == posixpath.dirname(file_dir) and prefix == "../":
            return f"{name}#{frag}"            # from archive/ to a sibling in archive/
        return f"{prefix}archive/{name}#{frag}"

    out = []
    for code, chunk in _split_fences(text):
        if not code:
            chunk = REF.sub(ref_sub, chunk)
        out.append(chunk)
    return "".join(out)


def _relocate(body, review_dir, stem, own_anchor, moved):
    """Make the links of a section that moves into review_dir/archive/ right for the deeper folder."""
    def sub(m):
        t = m.group(1)
        if re.match(r"^[a-z][a-z0-9+.\-]*:", t) or t.startswith("//"):
            return m.group(0)
        path, _, frag = t.partition("#")
        if not path:                       # '#frag' alone: another review of the same file moved away
            name = moved.get((review_dir, stem, frag))
            if name and frag != own_anchor:
                return f"]({name}#{frag})"
            if not name and (review_dir, stem, frag) in _ANCHORS_IN_MAIN:
                return f"](../{stem}.md#{frag})"
            return m.group(0)
        return f"](../{path}{'#' + frag if frag else ''})"
    out = []
    for code, chunk in _split_fences(body):
        out.append(chunk if code else LINK.sub(sub, chunk))
    return "".join(out)


_ANCHORS_IN_MAIN = set()


def _clean_verdict(cell):
    v = re.sub(r"\*\*|`", "", cell).strip()
    v = re.split(r";|\s\(", v, maxsplit=1)[0].strip()
    return v[:70]


def _index_rows(text):
    rows = []
    for ln in text.split("\n"):
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        m = re.match(r"^((?:AG|FR)-\d+)\s+(.*)$", cells[0])
        if m:
            rows.append((m.group(1), m.group(2), _clean_verdict(cells[1])))
    return rows


def main(rec):
    args = _ARGS
    designs_dir = ROOT / "designs"
    designs = args.design or sorted(p.name for p in designs_dir.iterdir() if (p / "review").is_dir())
    designs = [d for d in designs if d not in SKIP_DESIGNS]
    plan = []          # (review_dir, stem, pre, kept, moved_sections)
    moved = {}         # (review_dir posix, stem, anchor) -> archive file name
    review_dirs = set()
    for d in designs:
        rdir = designs_dir / d / "review"
        for f in sorted(rdir.glob("*_review.md")) + sorted(rdir.glob("*_review_response.md")):
            pre, secs = _sections(_read(f))
            rel = f.parent.relative_to(ROOT).as_posix()
            if len(secs) <= args.keep:
                continue
            kept, old = secs[:args.keep], secs[args.keep:]
            for a, _ in kept:
                _ANCHORS_IN_MAIN.add((rel, f.stem, a))
            for a, _ in old:
                moved[(rel, f.stem, a)] = f"{f.stem}_{a}.md"
            review_dirs.add(rel)
            plan.append((f, rel, pre, kept, old))
    # anchors already in archive/ from an earlier run keep their links valid: add them to the map
    for d in designs:
        arch = designs_dir / d / "review" / "archive"
        rel = (designs_dir / d / "review").relative_to(ROOT).as_posix()
        for af in arch.glob("*.md") if arch.is_dir() else []:
            m = re.match(r"^(.*_review(?:_response)?)_(\d{4}-\d\d-\d\d.*)$", af.stem)
            if m:
                moved.setdefault((rel, m.group(1), m.group(2)), af.name)
    rec.work.update({"files_split": len(plan), "sections_moved": sum(len(p[4]) for p in plan)})
    if not plan:
        print("Nothing to rotate.")
    changed = {}
    for f, rel, pre, kept, old in plan:
        stem = f.stem
        note = ("<!-- rotate_reviews -->\n> **Older reviews** are in [`archive/`](archive/), one file per review "
                "and named by date. Only the newest stays here; the contents table below still lists all of them.\n")
        if "<!-- rotate_reviews -->" not in pre:
            idx = pre.find("\n## Contents")
            pre = (pre[:idx].rstrip() + "\n\n" + note + pre[idx:]) if idx >= 0 else pre.rstrip() + "\n\n" + note
        main_text = pre.rstrip() + "\n\n---\n\n" + "\n---\n\n".join(b.rstrip() + "\n" for _, b in kept)
        changed[f] = main_text
        for anchor, body in old:
            body = _relocate(body, rel, stem, anchor, moved)
            head = (f"> Archived from [`{stem}.md`](../{stem}.md) by `common/rotate_reviews.py`. "
                    f"Contents table and newer reviews are there.\n\n")
            changed[f.parent / "archive" / moved[(rel, stem, anchor)]] = head + body
    # an archive file that exists from an earlier run is kept as is (but its links are refreshed below)
    for md in _tracked_md():
        if md in changed:
            continue
        changed[md] = _read(md)
    final = {}
    for p, text in changed.items():
        rel_dir = p.parent.relative_to(ROOT).as_posix()
        new = _rewrite(text, rel_dir, review_dirs, moved)
        # '#anchor' alone in a main file whose section moved (the contents table)
        for (rd, stem, a), name in moved.items():
            if p.parent.relative_to(ROOT).as_posix() == rd and p.name == f"{stem}.md":
                new = new.replace(f"](#{a})", f"](archive/{name}#{a})")
        if new != (_read(p) if p.exists() else None):
            final[p] = new
    for p, text in sorted(final.items()):
        print(("wrote  " if args.apply else "would write  ") + p.relative_to(ROOT).as_posix()
              + f"  ({len(text.encode('utf-8')) / 1024:.0f} KB)")
        if args.apply:
            _write(p, text)
    # findings indexes
    for d in designs:
        rdir = designs_dir / d / "review"
        for stem in sorted({p.stem.replace("_response", "") for p in rdir.glob("*_review_response.md")}):
            reviewer = stem.replace("_review", "")
            files = [rdir / f"{stem}_response.md"] + sorted((rdir / "archive").glob(f"{stem}_response_*.md"))
            lines = []
            for fp in files:
                text = final.get(fp) if args.apply or fp in final else None
                text = text if text is not None else _read(fp)
                where = fp.relative_to(rdir).as_posix()
                for fid, title, verdict in _index_rows(text):
                    lines.append((int(fid.split("-")[1]), f"| {fid} | {title[:90]} | {verdict} | [{where}]({where}) |"))
            if not lines:
                continue
            lines.sort(key=lambda x: -x[0])
            out = (f"# {reviewer.capitalize()} findings in {d}: index\n\n"
                   f"Generated by `common/rotate_reviews.py`; never edit. One line per finding, newest first: "
                   f"its id, title, Claude's verdict, and the response file with the full analysis. "
                   f"Use it to avoid repeating a finding; open the file only for the ones that matter.\n\n"
                   f"| ID | Title | Verdict | Full text |\n| --- | --- | --- | --- |\n"
                   + "\n".join(x[1] for x in lines) + "\n")
            ip = rdir / f"{reviewer}_findings_index.md"
            if ip.exists() and _read(ip) == out:
                continue
            print(("wrote  " if args.apply else "would write  ") + ip.relative_to(ROOT).as_posix()
                  + f"  ({len(lines)} findings, {len(out.encode('utf-8')) / 1024:.0f} KB)")
            if args.apply:
                _write(ip, out)
    if not args.apply:
        print("Dry run: nothing written. Run again with --apply.")


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        main(rec)
