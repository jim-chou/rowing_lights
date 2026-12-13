"""Draw a KiCad schematic laid out like its board: every symbol where its footprint sits, wires along the traces.

    .venv/Scripts/python.exe common/fab/boardview.py designs/d18650/combined/kicad/boatlight.kicad_sch
    .venv/Scripts/python.exe common/fab/boardview.py --size 3000x2600 designs/d18650/combined/kicad/boatlight.kicad_sch

Writes boardview.png next to the schematic. The schematic and the board (same name, .kicad_pcb) are only
read. The picture shows the two sides of the board next to each other, each seen from its own side and
enlarged SCALE times, so the back is mirrored the way the board looks when turned over:
  - each schematic symbol is turned and placed so its pins lie as near as they can to the footprint's pads
  - a thin line joins each pin to its pad (a dot)
  - the tracks of that side are drawn where they run on the board, with the net's name on its longest
    track; a pad that no track of its side reaches has the net's name beside it
  - ground is the copper pour, so ground pads get a ground mark and no tracks
  - vias are rings: the net carries on at the same place on the other side

It copies the project to a temporary folder and moves the symbols in the copy, through Konnect, then
draws the tracks over KiCad's own drawing of that copy. It stops if a schematic pin has no pad on the
same net (run DRC with --schematic-parity first), and lists symbols that overlap.

--size WxH   size of the picture in pixels (default 3840 wide, height to fit)

Needs kicad-cli (KiCad 10), the Konnect plugin, and pymupdf (requirements.txt). KiCad does not need to be open.
"""
import argparse
import os
import re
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
    ap.add_argument("schematic", metavar="SCHEMATIC", help="path to the .kicad_sch file")
    ap.add_argument("--size", default=None, metavar="WxH",
                    help="size of the picture in pixels; if omitted, 3840 wide with height to fit")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    a = ap.parse_args(argv)
    if a.size is not None:
        m = re.fullmatch(r'(\d+)x(\d+)', a.size)
        if not m:
            ap.error('--size takes WxH in pixels, for example 3840x3300')
        a.size = (int(m.group(1)), int(m.group(2)))
    if not a.schematic.endswith('.kicad_sch'):
        ap.error('give one .kicad_sch file (see --help)')
    return a


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import collections
import math
import shutil
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import netlabels as nl  # noqa: E402  (Konnect client, netlist reader, kicad-cli)

SCALE = 4.0             # sheet mm per board mm: an 0805's pads are then one resistor symbol apart
MARGIN, GAP, TOP = 12.0, 24.0, 26.0
GRID = 1.27
SIDES = (('F.Cu', 'Starboard side (F.Cu), seen from starboard'), ('B.Cu', 'Port side (B.Cu), seen from port'))
COLOUR = {'F.Cu': (0.78, 0.20, 0.20), 'B.Cu': (0.20, 0.40, 0.78)}
GROUND = '/GND'


def snap(v):
    return round(round(v / GRID) * GRID, 4)


# ---- reading the board (never writing it) ----

def sexpr(text):
    stack = [[]]
    for t in re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()]+', text):
        if t == '(':
            stack.append([])
        elif t == ')':
            done = stack.pop()
            stack[-1].append(done)
        else:
            stack[-1].append(t[1:-1].replace('\\"', '"') if t.startswith('"') else t)
    return stack[0][0]


def kids(n, name):
    return [c for c in n if isinstance(c, list) and c and c[0] == name]


def kid(n, name):
    k = kids(n, name)
    return k[0] if k else None


def xy(n):
    return float(n[1]), float(n[2])


def arc_points(a, m, b, n=10):
    """Points along the arc through a, m, b."""
    ax, ay, bx, by, cx, cy = *a, *m, *b
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-9:
        return [a, b]
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    r = math.hypot(ax - ux, ay - uy)
    t0, t1, t2 = (math.atan2(p[1] - uy, p[0] - ux) for p in (a, m, b))
    span = (t2 - t0) % (2 * math.pi)
    if (t1 - t0) % (2 * math.pi) > span:
        span -= 2 * math.pi
    return [(ux + r * math.cos(t0 + span * i / n), uy + r * math.sin(t0 + span * i / n)) for i in range(n + 1)]


def read_board(path):
    root = sexpr(open(path, encoding='utf-8').read())
    b = dict(parts={}, tracks=collections.defaultdict(list), vias=[])
    for fp in kids(root, 'footprint'):
        ref = next(p[2] for p in kids(fp, 'property') if p[1] == 'Reference')
        at = kid(fp, 'at')
        x, y, t = float(at[1]), float(at[2]), math.radians(float(at[3]) if len(at) > 3 else 0)
        pads = []
        for p in kids(fp, 'pad'):
            px, py = xy(kid(p, 'at'))
            net = kid(p, 'net')
            layers = kid(p, 'layers')[1:]
            pads.append(dict(number=p[1], x=x + px * math.cos(t) + py * math.sin(t), y=y - px * math.sin(t) + py * math.cos(t),
                             net=net[-1] if net else '', both=any(n.startswith('*') for n in layers)))
        b['parts'][ref] = dict(side=kid(fp, 'layer')[1], x=x, y=y, pads=pads)
    for s in kids(root, 'segment'):
        b['tracks'][kid(s, 'layer')[1]].append(dict(net=kid(s, 'net')[-1], width=float(kid(s, 'width')[1]),
                                                    pts=[xy(kid(s, 'start')), xy(kid(s, 'end'))]))
    for s in kids(root, 'arc'):
        if kid(s, 'net'):
            b['tracks'][kid(s, 'layer')[1]].append(dict(net=kid(s, 'net')[-1], width=float(kid(s, 'width')[1]),
                                                        pts=arc_points(xy(kid(s, 'start')), xy(kid(s, 'mid')), xy(kid(s, 'end')))))
    for v in kids(root, 'via'):
        b['vias'].append(dict(net=kid(v, 'net')[-1], x=float(kid(v, 'at')[1]), y=float(kid(v, 'at')[2])))
    edge = [xy(kid(g, k)) for g in kids(root, 'gr_line') + kids(root, 'gr_rect') if kid(g, 'layer')[1] == 'Edge.Cuts' for k in ('start', 'end')]
    if not edge:
        sys.exit('the board has no straight outline on Edge.Cuts')
    b['box'] = (min(p[0] for p in edge), min(p[1] for p in edge), max(p[0] for p in edge), max(p[1] for p in edge))
    return b


class View:
    """Board millimetres to sheet millimetres, for one side."""

    def __init__(self, box, index):
        self.box, self.back = box, index == 1
        self.w, self.h = (box[2] - box[0]) * SCALE, (box[3] - box[1]) * SCALE
        self.x0, self.y0 = MARGIN + index * (self.w + GAP), TOP

    def __call__(self, x, y):
        bx = self.box[2] - x if self.back else x - self.box[0]
        return self.x0 + bx * SCALE, self.y0 + (y - self.box[1]) * SCALE


# ---- placing the symbols in the copy ----

def place(k, src, board, views):
    """Turn and move every symbol to its footprint. Returns {(ref, pin): (pin x, pin y, pad x, pad y, net)}."""
    pin_net = {q: n for n, s in src['nets'].items() for q in s}
    comp = k.symbols()
    flags = sorted({c['reference'] for c in comp if c['reference'].startswith('#')})
    k('batch_delete', uuids=[w['uuid'] for w in k('list_schematic_wires')['wires']] + src['uuids'])
    if flags:
        k('batch_delete_schematic_components', references=flags)
    comp = [c for c in comp if not c['reference'].startswith('#')]
    missing = sorted({c['reference'] for c in comp} - set(board['parts']))
    if missing:
        sys.exit(f'not on the board: {" ".join(missing)}')
    units = collections.defaultdict(list)
    for c in comp:
        units[c['reference']].append(c)
    refs = sorted(units)
    single = [r for r in refs if len(units[r]) == 1]

    def target(ref, number):
        """Where a pin should go: its nearest pad of that number, on the sheet."""
        p = board['parts'][ref]
        v = views[p['side']]
        return [v(q['x'], q['y']) for q in p['pads'] if q['number'] == number]

    def offsets():
        """{(ref, unit): {pin: offset from the unit's origin}} as the symbols lie now."""
        at = {(c['reference'], c['unit']): (c['x'], c['y']) for c in k.symbols() if not c['reference'].startswith('#')}
        out = collections.defaultdict(dict)
        for r, pins in k.pins(refs).items():
            for q, (x, y, _) in pins.items():
                u = min((u for (rr, u) in at if rr == r), key=lambda u: math.hypot(x - at[r, u][0], y - at[r, u][1]))
                out[r, u][q] = (x - at[r, u][0], y - at[r, u][1])
        return out

    def fit(off, ref):
        """Where the unit's origin goes so its pins are nearest their pads, and how far off they are."""
        pads = {q: target(ref, q) for q in off}
        pads = {q: t for q, t in pads.items() if t}
        if not pads:
            return None, 0
        cx = sum(off[q][0] for q in pads) / len(pads)
        cy = sum(off[q][1] for q in pads) / len(pads)
        near = {q: min(t, key=lambda p: math.hypot(p[0], p[1])) for q, t in pads.items()}
        for _ in range(2):      # centre on the pads, then pick each pin's nearest pad again
            px = sum(p[0] for p in near.values()) / len(near)
            py = sum(p[1] for p in near.values()) / len(near)
            ox, oy = px - cx, py - cy
            near = {q: min(t, key=lambda p: math.hypot(p[0] - ox - off[q][0], p[1] - oy - off[q][1])) for q, t in pads.items()}
        return (ox, oy), sum(math.hypot(p[0] - ox - off[q][0], p[1] - oy - off[q][1]) for q, p in near.items())

    # try the four rotations of every single-unit part, keep the one whose pins lie nearest the pads
    best = {}
    for a in (0, 90, 180, 270):
        for r in single:
            k('rotate_schematic_component', reference=r, rotation=a)
        off = offsets()
        for r in single:
            u = units[r][0]['unit']
            o, miss = fit(off[r, u], r)
            if r not in best or miss < best[r][1] - 0.01:
                best[r] = (a, miss)
    for r in single:
        if best[r][0] != 270:
            k('rotate_schematic_component', reference=r, rotation=best[r][0])

    k('bulk_move_schematic_components', references=refs, dx=snap(2000), dy=0)   # clear of where they are going
    off = offsets()
    for r in refs:
        p = board['parts'][r]
        for c in sorted(units[r], key=lambda c: c['unit']):
            u = c['unit']
            o, _ = fit(off[r, u], r)
            if o is None:               # no pins, or a unit with no pads of its own: at the footprint
                o = views[p['side']](p['x'], p['y'])
            if len(units[r]) > 1 and off[r, u]:
                # the units of one chip: push each outwards from the chip's middle, clear of its pads
                mx = views[p['side']](p['x'], p['y'])[0]
                px = o[0] + sum(v[0] for v in off[r, u].values()) / len(off[r, u])
                o = (o[0] + (9 if px > mx + 1 else -9 if px < mx - 1 else 0), o[1])
            x, y = snap(o[0]), snap(o[1])
            if len(units[r]) == 1:
                k('move_schematic_component', reference=r, x=x, y=y)
            else:
                now = next(n for n in k.symbols() if n['reference'] == r and n['unit'] == u)
                k('move_region', x1=now['x'] - .1, x2=now['x'] + .1, y1=now['y'] - .1, y2=now['y'] + .1,
                  dx=round(x - now['x'], 4), dy=round(y - now['y'], 4))

    # names and values beside the two-pin parts, along them
    now = {(c['reference'], c['unit']): c for c in k.symbols()}
    pins = k.pins(refs)
    for r in single:
        c = now[r, units[r][0]['unit']]
        if len(pins.get(r, {})) != 2:
            continue
        (x1, y1, _), (x2, y2, _) = pins[r].values()
        # KiCad turns a field's text with its symbol: on a symbol turned a quarter, 90 reads level
        level, upright = (90, 0) if c['rotation'] % 180 else (0, 90)
        if abs(y1 - y2) < .01:      # lying flat
            f = dict(Reference=dict(x=c['x'], y=round(c['y'] - 2.2, 3), rotation=level), Value=dict(x=c['x'], y=round(c['y'] + 2.2, 3), rotation=level))
        else:
            f = dict(Reference=dict(x=round(c['x'] - 2.2, 3), y=c['y'], rotation=upright), Value=dict(x=round(c['x'] + 2.2, 3), y=c['y'], rotation=upright))
        k('edit_schematic_component', reference=r, field_placements=f)

    out, bad = {}, []
    for r, d in pins.items():
        for q, (x, y, _) in d.items():
            t = target(r, q)
            nets = {p['net'] for p in board['parts'][r]['pads'] if p['number'] == q}
            want = pin_net.get((r, q), '')
            if not t or (want and want not in nets):
                bad.append(f'{r}.{q} ({want or "not connected"}; board {", ".join(sorted(nets)) or "no pad"})')
                continue
            pad = min(t, key=lambda p: math.hypot(p[0] - x, p[1] - y))
            out[r, q] = (x, y, pad[0], pad[1], want)
    if bad:
        sys.exit('schematic pins without a pad on the same net:\n  ' + '\n  '.join(bad))
    return out


# ---- drawing ----

def draw(svg, png, board, views, pins, size, title):
    import pymupdf
    w = MARGIN * 2 + GAP + 2 * views['F.Cu'].w
    h = TOP + views['F.Cu'].h + MARGIN
    s = open(svg, encoding='utf-8').read()
    s = re.sub(r'width="[^"]*" height="[^"]*" viewBox="[^"]*"', f'width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}"', s, count=1)
    doc = pymupdf.open(stream=pymupdf.open(stream=s.encode(), filetype='svg').convert_to_pdf(), filetype='pdf')
    page = doc[0]
    k = page.rect.width / w

    def pt(p):
        return pymupdf.Point(p[0] * k, p[1] * k)

    under, over = page.new_shape(), page.new_shape()
    labels = []
    under.draw_rect(pymupdf.Rect(0, 0, w * k, h * k))
    under.finish(fill=(0.96, 0.96, 0.94), color=None)
    for layer, name in SIDES:
        v = views[layer]
        under.draw_rect(pymupdf.Rect(v.x0 * k, v.y0 * k, (v.x0 + v.w) * k, (v.y0 + v.h) * k))
        under.finish(fill=(1, 1, 1), color=(0.35, 0.35, 0.35), width=0.5 * k)
        page.insert_text(pt((v.x0, v.y0 - 4)), name, fontsize=5 * k, color=(0, 0, 0.6))
        longest = {}
        ends = collections.defaultdict(list)
        for t in board['tracks'][layer]:
            p = [v(*q) for q in t['pts']]
            under.draw_polyline([pt(q) for q in p])
            under.finish(color=COLOUR[layer], width=max(0.5, min(t['width'] * SCALE * 0.45, 1.6)) * k, closePath=False, lineCap=1, lineJoin=1)
            ends[t['net']] += [p[0], p[-1]]
            length = math.hypot(p[-1][0] - p[0][0], p[-1][1] - p[0][1])
            if length > longest.get(t['net'], (0,))[0]:
                longest[t['net']] = (length, ((p[0][0] + p[-1][0]) / 2, (p[0][1] + p[-1][1]) / 2))
        for net, (length, mid) in longest.items():
            if net != GROUND and length > 6:
                labels.append((mid, nl.short(net), True))
        for via in board['vias']:
            if via['net'] == GROUND:
                continue
            over.draw_circle(pt(v(via['x'], via['y'])), 1.0 * k)
            over.finish(color=(0.25, 0.25, 0.25), fill=(1, 1, 1), width=0.3 * k)
            ends[via['net']].append(v(via['x'], via['y']))
        for ref, part in board['parts'].items():
            if part['side'] != layer:
                continue
            for pad in part['pads']:
                p = v(pad['x'], pad['y'])
                if not pad['net'] or pad['net'].startswith('unconnected-'):
                    continue
                over.draw_circle(pt(p), 0.55 * k)
                over.finish(color=None, fill=COLOUR[layer])
                if pad['net'] == GROUND:
                    for i, half in enumerate((1.3, 0.85, 0.4)):
                        over.draw_line(pt((p[0] - half, p[1] + 1.0 + i * 0.5)), pt((p[0] + half, p[1] + 1.0 + i * 0.5)))
                    over.draw_line(pt(p), pt((p[0], p[1] + 1.0)))
                    over.finish(color=(0.1, 0.45, 0.1), width=0.3 * k)
                elif not any(math.hypot(e[0] - p[0], e[1] - p[1]) < 1.2 * SCALE for e in ends[pad['net']]):
                    labels.append(((p[0], p[1] + 1.6), nl.short(pad['net']), False))
    for (ref, q), (x, y, px, py, net) in pins.items():
        if math.hypot(px - x, py - y) > 0.05:
            over.draw_line(pt((x, y)), pt((px, py)))
            over.finish(color=(0, 0.52, 0), width=0.2 * k)
    under.commit(overlay=False)
    over.commit(overlay=True)
    font = pymupdf.Font('helv')
    for (x, y), text, boxed in labels:
        fs = 1.5 * k
        tw = font.text_length(text, fs)
        if boxed:
            page.draw_rect(pymupdf.Rect(x * k - tw / 2 - 0.3 * k, y * k - 0.9 * k, x * k + tw / 2 + 0.3 * k, y * k + 0.9 * k), color=None, fill=(1, 1, 1), fill_opacity=0.8)
        page.insert_text(pymupdf.Point(x * k - tw / 2, y * k + 0.55 * k), text, fontsize=fs, color=(0.1, 0.1, 0.1))
    page.insert_text(pt((MARGIN, 9)), title, fontsize=7 * k, color=(0, 0, 0.6))
    page.insert_text(pt((MARGIN, 15)), f'Schematic symbols at their footprints, {SCALE:g} x board size. Coloured lines: tracks of that side. Dots: pads. '
                     'Rings: vias to the other side. Ground mark: pad in the ground pour.', fontsize=3 * k, color=(0.2, 0.2, 0.2))
    z = (size[0] / page.rect.width) if size else 3840 / page.rect.width
    if size:
        z = min(size[0] / page.rect.width, size[1] / page.rect.height)
    page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False).save(png)


def main(sch, size, rec=None):
    sch = os.path.abspath(sch)
    pcb = sch[:-len('.kicad_sch')] + '.kicad_pcb'
    if not os.path.exists(pcb):
        sys.exit(f'no board next to the schematic: {pcb}')
    if rec is not None:
        rec.add_file(sch)
        rec.add_file(pcb)
        rec.phase('read_board')
    board = read_board(pcb)
    views = {layer: View(board['box'], i) for i, (layer, _) in enumerate(SIDES)}
    with tempfile.TemporaryDirectory() as tmp:
        src = nl.read(sch, tmp)
        work = os.path.join(tmp, 'kicad')
        shutil.copytree(os.path.dirname(sch), work, ignore=shutil.ignore_patterns('*.png', '*.lck', '~*', '3dmodels'))
        copy = os.path.join(work, os.path.basename(sch))
        if rec is not None:
            rec.phase('place')
        k = nl.Konnect(copy)
        try:
            pins = place(k, src, board, views)
            overlaps = k('check_schematic_overlaps')['overlaps']
        finally:
            k.close()
        if rec is not None:
            rec.phase('export_svg')
        nl.cli('sch', 'export', 'svg', '--exclude-drawing-sheet', '--no-background-color', '-o', tmp, copy)
        title = re.search(r'\(title "([^"]*)"', src['title'])
        png = os.path.join(os.path.dirname(sch), 'boardview.png')
        if rec is not None:
            rec.phase('draw')
        draw(os.path.join(tmp, os.path.basename(sch)[:-len('.kicad_sch')] + '.svg'), png, board, views, pins, size,
             (title.group(1) if title else os.path.basename(sch)) + ': schematic laid out like the board')
    if rec is not None:
        rec.work['pins'] = len(pins)
        rec.work['overlaps'] = len(overlaps)
    print(f'wrote {png}')
    print(f'{len(pins)} pins joined to their pads; {len(overlaps)} symbol overlaps')
    for o in overlaps:
        print('  overlap:', str(o)[:160])


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        main(_ARGS.schematic, _ARGS.size, rec)
