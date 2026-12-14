"""Draw the wired version of a KiCad schematic that connects its pins with net labels.

The schematic is the only editable source. Next to it the script writes
  - wired.png: the same circuit with every net drawn as wires, and one net label left on each named
    net so that it keeps its name. Generated; never edit it.

    .venv/Scripts/python.exe common/fab/wired.py designs/RowKraft/combined/kicad/RowKraft.kicad_sch
    .venv/Scripts/python.exe common/fab/wired.py --check designs/RowKraft/combined/kicad/RowKraft.kicad_sch
    .venv/Scripts/python.exe common/fab/wired.py --keep designs/updatedSimple/bow/kicad/updatedSimple.kicad_sch

It copies the project to a temporary folder and edits only the copy, through Konnect: it deletes the
wires, labels and junctions, moves each part onto the 1.27 mm grid (less than 0.64 mm), routes every net
with a maze router (wires may cross, never touch another net, never run through a symbol) and draws the
result. The new picture replaces the old one only if every check passes; otherwise the script lists what
is wrong, exits 1 and leaves the old wired.png alone. The checks, wired copy against source:
  - parts: references, values, footprints, fields, units, and the do-not-populate, BOM, board and
    simulation settings
  - nets: the same pins on every net, the same names, the same unconnected pins and no-connect marks
  - ERC: nothing the source does not also report
  - drawing: no symbols on top of each other, no text on other text or across a symbol, beyond what
    the source drawing already has

An optional wired.json next to the schematic tunes the drawing:
  {"place": {"R1": [120.65, 50.8]},        a part's position in mm, instead of where the source has it
   "order": ["GND", "VBAT"],               nets to route first, in this order
   "labels": {"VBAT": [150, 60]}}          where a net's one label goes (the nearest point on its wires)

--size WxH   size of the picture in pixels, each side 600 to 16000 (default 3840x2160, 4K UHD)
--check      only says whether wired.png is up to date (exit 1 if not); needs no packages
--keep       keep the temporary folder with the wired .kicad_sch copy, and print where it is

Needs kicad-cli (KiCad 10), the Konnect plugin, and pymupdf, Pillow and numpy (requirements.txt). Set
KICAD_CLI or KONNECT if they are not in the usual places. KiCad does not need to be open.
"""
import argparse
import os
import re
import sys

VERSION = "0.1.2"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("schematic", metavar="SCHEMATIC", help="path to the .kicad_sch file")
    ap.add_argument("--size", default="3840x2160", metavar="WxH", help="picture size in pixels, each side 600 to 16000")
    ap.add_argument("--check", action="store_true", help="only check whether wired.png is up to date (exit 1 if not)")
    ap.add_argument("--keep", action="store_true", help="keep the temporary folder with the wired copy")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    a = ap.parse_args(argv)
    m = re.fullmatch(r'([0-9]{3,5})x([0-9]{3,5})', a.size.lower())
    if not m or not all(600 <= int(v) <= 16000 for v in m.groups()):
        ap.error('--size needs WIDTHxHEIGHT in pixels, such as 3840x2160, each from 600 to 16000 (see --help)')
    a.size = tuple(int(v) for v in m.groups())
    return a


_HERE = os.path.dirname(os.path.abspath(__file__))
if __name__ == "__main__":
    for _p in (os.path.join(_HERE, ".."), _HERE):
        if _p not in sys.path:
            sys.path.insert(0, _p)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import copy         # noqa: E402
import hashlib      # noqa: E402
import heapq        # noqa: E402
import json         # noqa: E402
import shutil       # noqa: E402
import tempfile     # noqa: E402

if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
import netlabels as nl  # noqa: E402  (reading, comparing, Konnect and the picture checks are shared)

G = 1.27
PAPER = {'A4': (297, 210), 'A3': (420, 297), 'A2': (594, 420), 'A1': (841, 594), 'A0': (1189, 841)}
STEP = {0: (1, 0), 180: (-1, 0), 90: (0, -1), 270: (0, 1)}      # pin direction -> grid step (y grows downwards)
BEND, CROSS, TEXT = 3, 6, 8                                      # costs, in grid steps


def cell(x, y):
    return round(x / G), round(y / G)


def mm(c):
    return round(c[0] * G, 4), round(c[1] * G, 4)


def mark_of(sch, layfile):
    lay = open(layfile, encoding='utf-8').read() if os.path.exists(layfile) else ''
    return hashlib.sha256((nl.file_mark(sch) + VERSION + lay).encode()).hexdigest()


class Board:
    """What is where on the routing grid."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.body = set()       # cells inside a symbol
        self.node = {}          # cell -> net: a pin, wire end, corner or junction; nothing else may touch it
        self.hor = {}           # cell -> net with a horizontal wire through it
        self.ver = {}           # cell -> net with a vertical wire through it
        self.soft = set()       # cells under text
        self.exit = {}          # pin cell -> the only step a wire may leave it by

    def free(self, c, net, d):
        """May a wire of this net enter cell c moving by step d?"""
        if not (4 <= c[0] <= self.w - 4 and 4 <= c[1] <= self.h - 4) or c in self.body:
            return False
        if self.node.get(c, net) != net:
            return False
        along = self.hor if d[1] == 0 else self.ver
        return along.get(c, net) == net

    def foreign(self, c, net):
        return self.hor.get(c, net) != net or self.ver.get(c, net) != net

    def route(self, net, start, goals):
        """Cheapest path from a pin to any cell of the net's tree. Returns the cells, or None."""
        d0 = self.exit[start]
        heap, best, came = [(0, 0, start, d0)], {(start, d0): 0}, {}
        n = 0
        while heap:
            cost, _, c, d = heapq.heappop(heap)
            if cost > best.get((c, d), 1e9):
                continue
            if c in goals and c != start:
                path, s = [c], (c, d)
                while s in came:
                    s = came[s]
                    path.append(s[0])
                return path[::-1]
            for e in ((d,) if c == start else STEP.values()):
                if (e[0] == -d[0] and e[1] == -d[1]) and c != start:
                    continue
                turn = e != d
                if turn and self.foreign(c, net):          # a corner on another net's wire would join them
                    continue
                b = (c[0] + e[0], c[1] + e[1])
                if not self.free(b, net, e):
                    continue
                if b in self.exit:                          # a pin: only this net's, and only head on
                    if b not in goals or self.exit[b] != (-e[0], -e[1]):
                        continue
                if b in goals and self.foreign(b, net):
                    continue
                step = 1 + BEND * turn + CROSS * self.foreign(b, net) + TEXT * (b in self.soft)
                if b in goals:
                    step = 1 + BEND * turn
                nc = cost + step
                if nc < best.get((b, e), 1e9):
                    best[b, e] = nc
                    came[b, e] = (c, d)
                    n += 1
                    heapq.heappush(heap, (nc, n, b, e))
        return None

    def draw(self, net, path, tree, edges):
        for a, b in zip(path, path[1:]):
            (self.hor if a[1] == b[1] else self.ver)[a] = net
            (self.hor if a[1] == b[1] else self.ver)[b] = net
            edges.add((min(a, b), max(a, b)))
        for i, c in enumerate(path):
            if i in (0, len(path) - 1) or (path[i - 1][0] - c[0], path[i - 1][1] - c[1]) != (c[0] - path[i + 1][0], c[1] - path[i + 1][1]):
                self.node[c] = net
        tree.update(c for c in path if not self.foreign(c, net))


def segments(edges):
    """Unit steps -> straight wires that end at every corner, tee and end; and where the junction dots go."""
    nb = {}
    for a, b in edges:
        nb.setdefault(a, []).append(b)
        nb.setdefault(b, []).append(a)

    def vertex(c):
        n = nb[c]
        return len(n) != 2 or (n[0][0] - c[0], n[0][1] - c[1]) != (c[0] - n[1][0], c[1] - n[1][1])
    wires, seen = [], set()
    for c in nb:
        if not vertex(c):
            continue
        for n in nb[c]:
            if (c, n) in seen:
                continue
            d, p = (n[0] - c[0], n[1] - c[1]), n
            while not vertex(p):
                p = (p[0] + d[0], p[1] + d[1])
            seen.add((p, (p[0] - d[0], p[1] - d[1])))
            seen.add((c, n))
            wires.append((c, p))
    return wires, nb


def convert(k, src, lay, sch_text, tmp):
    """Turn the copy into the wired version. Returns a list of problems (empty when every net is routed)."""
    import pymupdf
    pin_net = {q: n for n, s in src['nets'].items() for q in s}
    comp = k.symbols()
    lib = {c['reference']: c['lib_id'] for c in comp}
    refs = sorted(lib)
    pinned = [r for r in refs if not r.startswith('#') and lib[r] != 'Mechanical:Fiducial']
    flags = [c for c in comp if c['reference'].startswith('#')]
    at0 = k.pins(pinned)        # where every pin is before anything moves
    flag_net = {}       # power symbols and power flags: which net each is on (there may be many on one net)
    for c in flags:
        flag_net.update({r: n for n, r in nl.flag_nets(k, pin_net, at0, [c]).items()})

    k('batch_delete', uuids=[w['uuid'] for w in k('list_schematic_wires')['wires']] + [
        m.group(1) for m in re.finditer(r'\((?:label "|junction\s)(?:(?!\(uuid ).)*\(uuid "([^"]+)"\)', sch_text, re.S)])
    nc = [dict(x=float(m.group(1)), y=float(m.group(2))) for m in re.finditer(r'\(no_connect\s+\(at ([-\d.]+) ([-\d.]+)\)', sch_text)]
    # the pins that carry a no-connect mark keep it, wherever their part goes
    marked = [(r, q) for r, d in at0.items() for q, (x, y, _) in d.items()
              if any(abs(x - n['x']) < .01 and abs(y - n['y']) < .01 for n in nc)]
    if nc:
        k('batch_delete_no_connect', positions=nc)

    done = set()
    for c in sorted(comp, key=lambda c: c['unit']):
        r = c['reference']
        if r in done:
            continue
        done.add(r)
        x, y = lay.get('place', {}).get(r, (c['x'], c['y']))
        x, y = nl.snap(x), nl.snap(y)
        if abs(x - c['x']) > .001 or abs(y - c['y']) > .001:
            k('move_schematic_component', reference=r, x=x, y=y)
    comp = k.symbols()
    pins = k.pins(pinned)
    sym = [c['reference'] for c in comp if c['reference'].startswith('#')]
    for r, d in (k.pins(sym) if sym else {}).items():
        pins[r] = dict(list(d.items())[:1])
    # a power symbol joins its net by name, so the wires only have to reach the nearest one
    rails = {}
    for c in comp:
        r = c['reference']
        if r.startswith('#') and c['lib_id'] != 'power:PWR_FLAG' and r in flag_net and r in pins:
            rails.setdefault(flag_net[r], set()).add(cell(*next(iter(pins[r].values()))[:2]))
    off = [f'{r}.{q}' for r, d in pins.items() for q, (x, y, _) in d.items() if abs(x - nl.snap(x)) > .01 or abs(y - nl.snap(y)) > .01]
    if off:
        return [f'pins not on the 1.27 mm grid after moving their parts: {" ".join(off[:20])}']
    if marked:
        k('batch_add_no_connect', positions=[dict(x=pins[r][q][0], y=pins[r][q][1]) for r, q in marked])

    # the sheet without wires: where the text is
    paper = re.search(r'\(paper "(\w+)"', sch_text)
    pw, ph = PAPER.get(paper.group(1) if paper else 'A3', PAPER['A3'])
    bd = Board(round(pw / G), round(ph / G))
    pdf = os.path.join(tmp, 'bare.pdf')
    nl.cli('sch', 'export', 'pdf', '-o', pdf, k.sch)
    with pymupdf.open(pdf) as doc:
        pt = 25.4 / 72
        for w in doc[0].get_text('words'):
            a, b = cell(w[0] * pt, w[1] * pt), cell(w[2] * pt, w[3] * pt)
            bd.soft.update((i, j) for i in range(a[0], b[0] + 1) for j in range(a[1], b[1] + 1))
    for c in comp:
        q = c['bounds']
        a, b = (q['x_min'] - .3, q['y_min'] - .3), (q['x_max'] + .3, q['y_max'] + .3)
        bd.body.update((i, j) for i in range(int(a[0] // G) + 1, int(b[0] // G) + 1) for j in range(int(a[1] // G) + 1, int(b[1] // G) + 1))

    # pins: each is a node of its net, left only straight out
    terms = {}
    for r, d in sorted(pins.items(), key=lambda v: v[0].startswith('#')):     # parts first, then power symbols
        for q, (x, y, way) in d.items():
            c = cell(x, y)
            if r.startswith('#') and bd.node.get(c) == flag_net.get(r):         # a power symbol sitting on a pin
                continue
            net = flag_net.get(r) if r.startswith('#') else (nl.short(pin_net[r, q]) if (r, q) in pin_net else None)
            bd.body.discard(c)
            if c in bd.node and bd.node[c] != (net or f'nc {r}.{q}'):
                return [f'{r}.{q} is on top of another pin at {mm(c)} mm']
            bd.node[c] = net or f'nc {r}.{q}'
            bd.exit[c] = STEP[way]
            if net:
                terms.setdefault(net, []).append(c)
    for c, d in bd.exit.items():        # the way out of a pin stays clear of symbols
        bd.body.discard((c[0] + d[0], c[1] + d[1]))

    # the cell in front of each pin is kept for its net: others may cross it, not turn or end on it
    for c, d in bd.exit.items():
        net, e = bd.node[c], (c[0] + d[0], c[1] + d[1])
        if not net.startswith('nc ') and e not in bd.node:
            (bd.hor if d[1] == 0 else bd.ver).setdefault(e, net)

    def span(n):
        t = terms[n]
        return (max(c[0] for c in t) - min(c[0] for c in t)) + (max(c[1] for c in t) - min(c[1] for c in t))
    first = [n for n in lay.get('order', []) if n in terms]
    order = first + sorted((n for n in terms if n not in first), key=lambda n: (span(n), n))
    blank = bd
    for attempt in range(6):        # a net that found no room goes first the next time
        bd = copy.deepcopy(blank)
        problems, all_edges, failed = [], {}, []
        for net in order:
            t = sorted(set(terms[net]))
            if len(t) < 2:
                continue
            cx, cy = sum(c[0] for c in t) / len(t), sum(c[1] for c in t) / len(t)
            t.sort(key=lambda c: abs(c[0] - cx) + abs(c[1] - cy))
            tree, edges, todo = {t[0]}, set(), t[1:]
            if rails.get(net):
                tree = set(rails[net])
                todo = [c for c in t if c not in tree]
            while todo:
                todo.sort(key=lambda c: min(abs(c[0] - g[0]) + abs(c[1] - g[1]) for g in tree))
                c = todo.pop(0)
                path = bd.route(net, c, tree)
                if path is None:
                    problems.append(f'no room to wire {net} to the pin at {mm(c)} mm')
                    failed.append(net)
                    continue
                bd.draw(net, path, tree, edges)
            all_edges[net] = edges
        if not failed:
            break
        order = list(dict.fromkeys(failed)) + [n for n in order if n not in failed]

    wires, dots, label_at = [], [], {}
    pin_cells = set(bd.exit)
    for net, edges in all_edges.items():
        if not edges:
            continue
        segs, nb = segments(edges)
        wires += [dict(zip(('x1', 'y1', 'x2', 'y2'), mm(a) + mm(b))) for a, b in segs]
        dots += [dict(zip('xy', mm(c))) for c, n in nb.items() if len(n) + (c in pin_cells) >= 3]
        if net in {nl.short(n) for n in src['nets'] if not n.startswith('Net-(')} and net not in rails:
            want = lay.get('labels', {}).get(net)
            n = len(net) + 1
            # anywhere on the net's wires except where another net crosses; the text sits above, to the right
            spots = {(i, j) for a, b in segs for i in range(min(a[0], b[0]), max(a[0], b[0]) + 1)
                     for j in range(min(a[1], b[1]), max(a[1], b[1]) + 1)}
            spots = [c for c in spots if not bd.foreign(c, net) and c not in pin_cells] or list(spots)

            def clash(c):
                box = [(i, c[1] - j) for i in range(c[0], c[0] + n) for j in (1, 2)]
                under = sum((c[0] + i, c[1]) in nb for i in range(n))       # better along a wire of its own
                return sum((q in bd.soft) * 3 + (q in bd.hor or q in bd.ver) * 2 + (q in bd.body) * 6 for q in box) * 10 - under
            if want:
                at = min(spots, key=lambda c: abs(c[0] * G - want[0]) + abs(c[1] * G - want[1]))
            else:
                at = min(sorted(spots), key=clash)
            label_at[net] = at
            bd.soft.update((i, at[1] - j) for i in range(at[0], at[0] + n) for j in (1, 2))
    for i in range(0, len(wires), 200):
        k('batch_add_wire', wires=wires[i:i + 200])
    if dots:
        k('batch_add_junction', positions=dots)
    for net, at in label_at.items():
        x, y = mm(at)
        k('add_schematic_net_label', net=net, x=x, y=y, rotation=0)
    return problems


def main(sch, check, size, keep, rec=None):
    sch = os.path.abspath(sch)
    folder = os.path.dirname(sch)
    png, layfile = os.path.join(folder, 'wired.png'), os.path.join(folder, 'wired.json')
    mark = mark_of(sch, layfile)
    if rec is not None:
        rec.add_file(sch)
        rec.work['mode'] = 'check' if check else 'render'
        rec.work['size'] = list(size)
    if check:
        ok = nl.made_from(png) == mark
        print('wired.png is up to date' if ok else 'missing or out of date: wired.png')
        return 0 if ok else 1
    import pymupdf
    lay = json.load(open(layfile, encoding='utf-8')) if os.path.exists(layfile) else {}
    tmp = tempfile.mkdtemp(prefix='wired_')
    try:
        if rec is not None:
            rec.phase('read')
        src = nl.read(sch, tmp)
        if len({nl.short(n) for n in src['nets']}) != len(src['nets']):
            sys.exit('two nets shorten to the same name; wired.png was not changed')
        work = os.path.join(tmp, 'kicad')
        shutil.copytree(folder, work, ignore=shutil.ignore_patterns('*.lck', '.history', '*.kicad_pcb', '*.bak', '3dmodels', '*.png', '*.pdf', '*.svg'))
        wcopy = os.path.join(work, os.path.basename(sch)).replace('\\', '/')
        shutil.copytree(work, os.path.join(tmp, 'source'))      # an untouched copy, for comparing the drawings
        plain = os.path.join(tmp, 'source', os.path.basename(sch)).replace('\\', '/')

        def same(t):        # one finding, wherever it is and whichever text is named first
            kind, _, rest = re.sub(r' at \(\d+, \d+\) mm$', '', t).partition(': ')
            return kind, tuple(sorted(rest.split(' and ')))
        if rec is not None:
            rec.phase('convert')
        k = nl.Konnect(wcopy)
        try:
            problems = convert(k, src, lay, open(sch, encoding='utf-8').read(), tmp)
            if rec is not None:
                rec.phase('verify')
            now = nl.read(wcopy, tmp)
            problems += nl.compare(src, now, names=('source', 'wired copy'))
            a, b = nl.erc(sch, tmp), nl.erc(wcopy, tmp)
            problems += [f'ERC: {n} {t} in the wired copy, {a[t]} in the source' for t, n in b.items() if n > a[t]]
            pdf = os.path.join(tmp, 'wired.pdf')
            nl.cli('sch', 'export', 'pdf', '-o', pdf, wcopy)
            doc = pymupdf.open(pdf)
            pw, ph = doc[0].rect.width * 25.4 / 72, doc[0].rect.height * 25.4 / 72
            # text that already sits on a symbol or on other text in the source is not this drawing's fault
            title = dict(title_block=[pw - 120, ph - 44, pw - 12, ph - 12])
            spdf = os.path.join(tmp, 'source.pdf')
            nl.cli('sch', 'export', 'pdf', '-o', spdf, plain)
            ks = nl.Konnect(plain)
            try:
                with pymupdf.open(spdf) as sdoc:
                    old = set(same(t) for t in nl.crossings(ks, sdoc[0], title))
            finally:
                ks.close()
            for t in nl.crossings(k, doc[0], title):
                if same(t) not in old:       # KiCad plots some text twice, so the counts are not comparable
                    problems.append(t)
            wires, labels = len(k('list_schematic_wires')['wires']), len(k('list_schematic_labels')['labels'])
        finally:
            k.close()
        if rec is not None:
            rec.phase('wired_png')
            rec.work.update(parts=len(src['parts']), nets=len(src['nets']), wires=wires)
        made = os.path.join(tmp, 'wired.png')
        nl.save_png(doc[0], made, mark, size)
        doc.close()
        if keep or problems:
            keep = True
            print(f'The wired copy is {wcopy}')
        if problems:
            print(f'{len(problems)} problems; wired.png was not changed:', *problems, sep='\n  ')
            print(f'The rejected drawing is {made}')
            return 1
        nl.put(made, png)
        print(f'wrote {png}\n{len(src["parts"])} parts and {len(src["nets"])} nets match the source; {wires} wires, {labels} labels; ERC adds nothing; no overlaps')
        return 0
    finally:
        if not keep:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        sys.exit(main(_ARGS.schematic, _ARGS.check, _ARGS.size, _ARGS.keep, rec))
