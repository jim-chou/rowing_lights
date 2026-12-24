"""Draw a KiCad schematic as two pictures: as it is, and with a net name on every pin and almost no wires.

The wired schematic is the only editable source. Next to it the script writes
  - schematic.png: the schematic as drawn
  - netlabels.png: the net-label version, generated from the schematic and from netlabels.json (where
    each part goes on the sheet, and the text of the notes)

    .venv/Scripts/python.exe common/fab/netlabels.py designs/d18650/combined/kicad/boatlight.kicad_sch
    .venv/Scripts/python.exe common/fab/netlabels.py --size 1920x1080 designs/d18650/combined/kicad/boatlight.kicad_sch
    .venv/Scripts/python.exe common/fab/netlabels.py --check designs/d18650/combined/kicad/boatlight.kicad_sch
    .venv/Scripts/python.exe common/fab/netlabels.py --notes-reviewed designs/d18650/combined/kicad/boatlight.kicad_sch

For netlabels.png it copies the project to a temporary folder and edits only the copy, through Konnect. The new drawing
replaces the old one only if every check passes; otherwise the script lists what is wrong, exits 1 and
leaves the old netlabels.png alone (schematic.png is still updated). The checks, converted copy against source:
  - parts: references, values, footprints, fields, units, and the do-not-populate, BOM, board and
    simulation settings
  - nets: the same pins on every net, the same names, the same unconnected pins and no-connect marks
  - ERC: nothing the source does not also report
  - notes: the source's notes are the ones netlabels.json was written for
  - drawing: no symbols on top of each other, no text on other text or across a symbol

--size WxH        size of both pictures in pixels, each side 600 to 16000 (default 3840x2160, 4K UHD); the
                  whole sheet is fitted in, not stretched, with blank space at the sides or top and bottom
--check           only says whether the two pictures are up to date (exit 1 if not); needs only kicad-cli
--notes-reviewed  records the source's current notes as covered by the notes in netlabels.json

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
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("schematic", metavar="SCHEMATIC", help="path to the .kicad_sch file")
    ap.add_argument("--size", default="3840x2160", metavar="WxH",
                    help="picture size in pixels, each side 600 to 16000")
    ap.add_argument("--check", action="store_true",
                    help="only check whether schematic.png and netlabels.png are up to date (exit 1 if not)")
    ap.add_argument("--notes-reviewed", action="store_true",
                    help="record the source's current notes as covered by netlabels.json")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    a = ap.parse_args(argv)
    m = re.fullmatch(r'([0-9]{3,5})x([0-9]{3,5})', a.size.lower())
    if not m or not all(600 <= int(v) <= 16000 for v in m.groups()):
        ap.error('--size needs WIDTHxHEIGHT in pixels, such as 3840x2160, each from 600 to 16000 (see --help)')
    a.size = tuple(int(v) for v in m.groups())
    return a


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import collections
import glob
import hashlib
import json
import shutil
import subprocess
import struct
import tempfile
import xml.etree.ElementTree as ET

KICAD_CLI = os.environ.get('KICAD_CLI', r'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe')
GRID, PITCH = 1.27, 7 * 1.27
BLUE = [0, 0, 194]
TWO_LEFT = ('Device:LED', 'Device:D')   # pin 2 (the anode) goes on the left; pin 1 for everything else
SETTINGS = ('exclude_from_sim', 'in_bom', 'on_board', 'in_pos_files', 'dnp')


def snap(v):
    return round(round(v / GRID) * GRID, 4)


def short(net):
    """Net-(D4-K) -> D4_K, Net-(C23-Pad1) -> C23_1, /VBUS -> VBUS"""
    return re.sub(r'^Net-\((.+?)-(?:Pad)?(.+)\)$', r'\1_\2', net.lstrip('/'))


def cli(*args):
    r = subprocess.run([KICAD_CLI, *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'kicad-cli {" ".join(args[:3])} failed:\n{r.stdout}{r.stderr}')


# ---- reading a schematic (never writing one) ----

def read(sch, tmp):
    """Everything the two files must agree on."""
    x = os.path.join(tmp, 'netlist.xml')
    cli('sch', 'export', 'netlist', '--format', 'kicadxml', '-o', x, sch)
    root = ET.parse(x).getroot()
    d = dict(parts={}, nets={}, loose=set())
    for c in root.find('components'):
        d['parts'][c.get('ref')] = dict(value=c.findtext('value') or '', footprint=c.findtext('footprint') or '',
                                        fields={f.get('name'): f.text or '' for f in c.iter('field')})
    for n in root.find('nets'):
        pins = frozenset((p.get('ref'), p.get('pin')) for p in n.findall('node'))
        if n.get('name').startswith('unconnected-'):
            d['loose'] |= pins
        else:
            d['nets'][n.get('name')] = pins
    s = open(sch, encoding='utf-8').read()
    d['symbols'] = {}
    for b in re.split(r'\(symbol\s+(?=\(lib_id )', s)[1:]:
        ref = re.search(r'\(property "Reference" "([^"]*)"', b).group(1)
        unit = int(re.search(r'\(unit (\d+)\)', b).group(1))
        head = b[:b.index('(property ')]
        # KiCad writes in_pos_files after the properties, Kelvin before them: read the symbol's own settings in
        # both places, but not inside (instances ...), where a variant can have settings of its own
        tail = b[b.rindex('(property '):]
        own = head + (tail[:tail.index('(instances')] if '(instances' in tail else tail)
        st = {k: m.group(1) for k in SETTINGS if (m := re.search(rf'\({k} (yes|no)\)', own))}
        # a setting left out of the file has KiCad's default
        st = {k: st.get(k, 'yes' if k in ('in_bom', 'on_board', 'in_pos_files') else 'no') for k in SETTINGS}
        d['symbols'][f'{ref} unit {unit}'] = dict(symbol=re.search(r'\(lib_id "([^"]+)"', b).group(1), **st)
    d['no_connect'] = len(re.findall(r'\(no_connect\s', s))
    d['notes'] = sorted(m.group(1).replace('\\n', '\n').replace('\\"', '"') for m in re.finditer(r'\(text "((?:[^"\\]|\\.)*)"', s))
    t = re.search(r'\n\t\(title_block.*?\n\t\)', s, re.S)
    d['title'] = t.group(0) if t else ''
    # labels, notes and junctions, for deleting them from the copy
    d['uuids'] = [m.group(1) for m in re.finditer(r'\((?:text "|label "|junction\s)(?:(?!\(uuid ).)*\(uuid "([^"]+)"\)', s, re.S)]
    d['junctions'] = len(re.findall(r'\(junction\s', s))
    return d


def erc(sch, tmp):
    x = os.path.join(tmp, 'erc.json')
    cli('sch', 'erc', '--severity-all', '--format', 'json', '-o', x, sch)
    return collections.Counter(v['type'] for p in json.load(open(x, encoding='utf-8'))['sheets'] for v in p['violations'])


def fingerprint(d, layout):
    """Changes when the drawing would: not when only a wire or a hidden field moved."""
    see = [{r: p['value'] for r, p in d['parts'].items()}, sorted((short(n), sorted(p)) for n, p in d['nets'].items()),
           sorted(d['loose']), d['symbols'], d['notes'], d['title'], layout]
    return hashlib.sha256(json.dumps(see, sort_keys=True).encode()).hexdigest()


def file_mark(sch):
    """For schematic.png, which shows every wire: changes with anything in the file but its line endings."""
    return hashlib.sha256(open(sch, encoding='utf-8').read().encode()).hexdigest()


def made_from(png):
    """The mark save_png put in a picture, or None. Standard library only, so the commit check needs no packages."""
    if not os.path.exists(png):
        return None
    d = open(png, 'rb').read()
    i = 8
    while i + 8 <= len(d):
        n, kind = struct.unpack('>I4s', d[i:i + 8])
        if kind == b'tEXt' and d[i + 8:i + 8 + n].startswith(b'source\0'):
            return d[i + 15:i + 8 + n].decode()
        i += n + 12
    return None


def save_png(page, path, mark, size):
    import pymupdf
    from PIL import Image, PngImagePlugin
    z = min(size[0] / page.rect.width, size[1] / page.rect.height)
    # kicad-cli plots wires as hairlines, too faint to see, and junction dots with no size at all
    pymupdf.TOOLS.set_graphics_min_line_width(.78 * z)
    for d in page.get_drawings():
        if d.get('fill') and d['rect'].width == 0 and d['rect'].height == 0:
            page.draw_circle(d['rect'].tl, 1.3, color=d['fill'], fill=d['fill'], width=0)     # 0.9 mm across
    pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z))
    info = PngImagePlugin.PngInfo()
    info.add_text('source', mark)
    sheet = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    picture = Image.new('RGB', size, sheet.getpixel((2, 2)))
    picture.paste(sheet, ((size[0] - sheet.width) // 2, (size[1] - sheet.height) // 2))
    picture.save(path, 'PNG', pnginfo=info, optimize=True)


def put(made, path):
    """Replace a picture in one step, so a failed run never leaves half a file."""
    shutil.copyfile(made, path + '.part')
    os.replace(path + '.part', path)


def compare(a, b, names=('source', 'drawing')):
    """List every difference between the source (a) and the converted copy (b)."""
    out = []
    for kind in ('parts', 'symbols'):
        for r in sorted(set(a[kind]) | set(b[kind])):
            x, y = a[kind].get(r), b[kind].get(r)
            if x is None or y is None:
                out.append(f'{r}: only in the {names[y is not None]}')
                continue
            x, y = ({**d, **d.get('fields', {}), 'fields': None} for d in (x, y))
            for k in sorted(set(x) | set(y)):
                if x.get(k) != y.get(k):
                    out.append(f'{r}: {k} is {x.get(k)!r} in the source, {y.get(k)!r} in the drawing')
    # every pin must be on a net of the same name, which also means the same pins on every net
    na, nb = ({q: short(n) for n, pins in d['nets'].items() for q in pins} | {q: '(unconnected)' for q in d['loose']} for d in (a, b))
    for q in sorted(set(na) | set(nb)):
        if na.get(q) != nb.get(q):
            out.append(f'pin {".".join(q)}: on {na.get(q, "(missing)")} in the source, {nb.get(q, "(missing)")} in the drawing')
    if a['no_connect'] != b['no_connect']:
        out.append(f'no-connect marks: {a["no_connect"]} in the source, {b["no_connect"]} in the drawing')
    if a['title'] != b['title']:
        out.append('the title blocks differ')
    return out


# ---- Konnect ----

def konnect_exe():
    if os.environ.get('KONNECT'):
        return os.environ['KONNECT']
    home = os.path.expanduser('~')
    for docs in ('OneDrive/Documents', 'Documents'):
        hit = sorted(glob.glob(f'{home}/{docs}/KiCad/*/3rdparty/plugins/com_github_mixelpixx_konnect/bin/konnect.exe'))
        if hit:
            return hit[-1]
    sys.exit('Konnect not found: install the KiCad plugin or set KONNECT')


class Konnect:
    """Konnect's file-based schematic tools, on one file."""

    def __init__(self, sch):
        self.sch, self.i = sch, 0
        self.p = subprocess.Popen([konnect_exe()], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, encoding='utf-8')
        self.rpc('initialize', dict(protocolVersion='2025-06-18', capabilities={}, clientInfo=dict(name='netlabels', version='1')))
        self.send(dict(jsonrpc='2.0', method='notifications/initialized'))
        self.rpc('tools/call', dict(name='load_toolset', arguments=dict(name=['sch_components', 'sch_wiring', 'sch_batch', 'sch_analysis'])))

    def send(self, m):
        self.p.stdin.write(json.dumps(m) + '\n')
        self.p.stdin.flush()

    def rpc(self, method, params):
        self.i += 1
        self.send(dict(jsonrpc='2.0', id=self.i, method=method, params=params))
        for line in self.p.stdout:
            d = json.loads(line)
            if d.get('id') == self.i:
                if 'error' in d:
                    sys.exit(f'Konnect: {params.get("name", method)}: {d["error"]}')
                return d['result']
        sys.exit('Konnect stopped unexpectedly')

    def __call__(self, tool, /, **a):
        r = self.rpc('tools/call', dict(name=tool, arguments=dict(schematic=self.sch, **a)))
        t = ''.join(c.get('text', '') for c in r.get('content', []))
        if r.get('isError'):
            sys.exit(f'Konnect: {tool} {json.dumps(a)[:200]}: {t[:500]}')
        try:
            return json.loads(t)
        except ValueError:
            return t

    def symbols(self):
        return self('get_schematic_layout', include_wires=False, include_labels=False)['components']

    def pins(self, refs):
        """{ref: {pin: (x, y, direction away from the part)}}"""
        c = self('batch_get_schematic_pin_locations', references=refs)['components']
        return {p['reference']: {q['number']: (round(q['x'], 3), round(q['y'], 3), int(q['orientation_degrees']) % 360)
                                 for q in p['pins']} for p in c}

    def close(self):
        self.p.stdin.close()
        self.p.wait(10)


# ---- converting ----

def flag_nets(k, pin, at, flags):
    """Which net each power flag is on: follow the wires from the flag to a label or a pin."""
    wires = [((round(w['x1'], 3), round(w['y1'], 3)), (round(w['x2'], 3), round(w['y2'], 3))) for w in k('list_schematic_wires')['wires']]
    labels = {(round(b['x'], 3), round(b['y'], 3)): b['net'] for b in k('list_schematic_labels')['labels']}
    pins = {v[:2]: short(pin[r, q]) for r, d in at.items() for q, v in d.items() if (r, q) in pin}

    def on(p, s):
        (x1, y1), (x2, y2) = s
        return (min(x1, x2) - .01 <= p[0] <= max(x1, x2) + .01 and min(y1, y2) - .01 <= p[1] <= max(y1, y2) + .01
                and abs((x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)) < .01)
    out = {}
    for c in flags:
        todo, done = [(round(c['x'], 3), round(c['y'], 3))], set()
        while todo:
            p = todo.pop()
            if p in done:
                continue
            done.add(p)
            if p in labels or p in pins:
                out[short(labels.get(p) or pins[p])] = c['reference']
                break
            for s in wires:
                if on(p, s):
                    todo += [*s, *(q for q in (*labels, *pins) if on(q, s))]
        else:
            sys.exit(f'cannot tell which net {c["reference"]} is on')
    return out


def convert(k, src, lay):
    """Turn the copy into the net-label version. Returns the parts that have no place in the layout."""
    pin = {q: n for n, s in src['nets'].items() for q in s}
    comp = k.symbols()
    lib = {c['reference']: c['lib_id'] for c in comp}
    refs = sorted(lib)
    pinned = [r for r in refs if not r.startswith('#') and lib[r] != 'Mechanical:Fiducial']
    flag = flag_nets(k, pin, k.pins(pinned), [c for c in comp if c['reference'].startswith('#')])

    k('batch_delete', uuids=[w['uuid'] for w in k('list_schematic_wires')['wires']] + src['uuids'])

    place = []
    for c in lay['columns']:
        for i, r in enumerate(c['refs']):
            r = flag.get(r[5:]) if r.startswith('flag:') else r
            if r in lib:
                place.append((r, snap(c['x']), snap(c['y']) + i * PITCH))
    known = {r for r, _, _ in place} | {b.split(':')[0] for b in lay['blocks']}
    new = [r for r in refs if r not in known]
    place += [(r, snap(lay['spare'][0] + 27 * (i % 4)), snap(lay['spare'][1]) + PITCH * (i // 4)) for i, r in enumerate(new)]

    # An LED's arrows would cross the label on its right. Konnect can only mirror a part as it places it,
    # so place the LEDs again, mirrored. One with non-default settings is left alone: they would be lost.
    default = dict(exclude_from_sim='no', in_bom='yes', on_board='yes', in_pos_files='yes', dnp='no')
    leds = [r for r, _, _ in place if lib[r] == 'Device:LED' and all(src['symbols'][f'{r} unit 1'][s] == v for s, v in default.items())]
    if leds:
        k('batch_delete_schematic_components', references=leds)
        for i, r in enumerate(leds):
            p = src['parts'][r]
            k('add_schematic_component', lib_id=lib[r], reference=r, value=p['value'], footprint=p['footprint'],
              x=snap(600 + 20 * i), y=snap(100), rotation=180, mirror='x')
        k('batch_edit_schematic_components', create_missing=True, edits=[
            dict(reference=r, fields={a: b for a, b in src['parts'][r]['fields'].items() if a not in ('Reference', 'Value', 'Footprint')}) for r in leds])

    # lay the two-pin parts flat, with the pin that comes first on the left
    for r, _, _ in place:
        if r in leds:
            continue
        for a in (90, 270, 0, 180):
            k('rotate_schematic_component', reference=r, rotation=a)
            if r.startswith('#') or r not in pinned:
                break
            p = k.pins([r])[r]
            if len(p) != 2:     # test points, and any new part with more pins
                break
            one = p.pop('2' if lib[r] in TWO_LEFT else '1', None) or p.popitem()[1]
            other = next(iter(p.values()))
            if one[0] < other[0] and abs(one[1] - other[1]) < .01:
                break
        else:
            sys.exit(f'{r} does not lie flat in any rotation')

    # move everything off the sheet first, so that no pin lands on another on the way
    k('bulk_move_schematic_components', references=refs, dx=snap(1000), dy=0)
    for r, x, y in place:
        k('move_schematic_component', reference=r, x=x, y=round(y, 4))
    for b, (x, y) in lay['blocks'].items():
        r, _, unit = b.partition(':')
        if r not in lib:
            continue
        if not unit:
            k('move_schematic_component', reference=r, x=snap(x), y=snap(y))
            continue
        c = next(c for c in k.symbols() if c['reference'] == r and c['unit'] == int(unit))
        k('move_region', x1=c['x'] - .1, x2=c['x'] + .1, y1=c['y'] - .1, y2=c['y'] + .1,
          dx=round(snap(x) - c['x'], 4), dy=round(snap(y) - c['y'], 4))

    # a label on every connected pin, reading away from the part
    for r, d in k.pins(pinned).items():
        for q, (x, y, way) in d.items():
            if (r, q) not in pin:
                continue
            if q in lay['stubs'].get(r, []):
                x2 = round(x + (2.54 if way == 0 else -2.54), 4)
                k('batch_add_wire', wires=[dict(x1=x, y1=y, x2=x2, y2=y)])
                x = x2
            crowded = any(p != q and abs(w[1] - y) < .01 and 0 < w[0] - x < 12 and w[2] == way for p, w in d.items())
            left = way == 180 or (way != 0 and crowded) or f'{r}.{q}' in lay['label_left']
            k('add_schematic_net_label', net=short(pin[r, q]), x=x, y=y, rotation=180 if left else 0)
    now = {c['reference']: c for c in k.symbols()}
    for net, r in flag.items():
        k('add_schematic_net_label', net=net, x=now[r]['x'], y=now[r]['y'], rotation=0)

    # names above, values below, all level
    offsets = {'Device:C': (3.3, 3.3), 'Device:Battery_Cell': (3.3, 3.3), 'Switch:SW_Push': (3.6, 2.0),
               'Device:Thermistor_NTC': (3.3, 4.6), 'Device:LED': (2.3, 3.4)}
    for r, _, _ in place:
        c = now[r]
        x, y, turn = c['x'], c['y'], 90 if c['rotation'] % 180 else 0
        up, down = offsets.get(lib[r], (2.3, 2.3))
        if r.startswith('#'):
            f = dict(Value=dict(x=x - 8.2, y=y, rotation=turn))
        elif lib[r] == 'Connector:TestPoint':
            f = dict(Reference=dict(x=x - 3.3, y=y - 2.5, rotation=turn), Value=dict(x=x - 3.3, y=y + 2.5, rotation=turn))
        else:
            f = dict(Reference=dict(x=x, y=round(y - up, 3), rotation=turn), Value=dict(x=x, y=round(y + down, 3), rotation=turn))
        k('edit_schematic_component', reference=r, field_placements=f)
    for t, x, y in lay['headers']:
        k('add_schematic_text', text=t, x=x, y=y, size=2.54, bold=True, color=BLUE)
    for t, x, y in lay['notes']:
        k('add_schematic_text', text=t, x=x, y=y, justify='left top', italic=True, color=BLUE)
    return new


def crossings(k, page, lay):
    """Symbols on symbols, text on text, and text on the lines or fill of a symbol."""
    import numpy as np
    import pymupdf
    out = [f'symbols overlap: {json.dumps(o)[:160]}' for o in k('check_schematic_overlaps')['overlaps']]
    mm = 25.4 / 72
    x0, y0, x1, y1 = lay['title_block']
    z = 8       # pixels per point
    pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z))
    rgb = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3].astype(int)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    red = (r > 90) & (g < 60) & (b < 60)                # symbol lines, pins and pin numbers
    fill = (r > 240) & (g > 240) & (b < 215)            # the yellow inside a chip
    words = {}
    for w in page.get_text('words'):
        a, t, c, d = w[:4]
        cut = .2 * min(c - a, d - t)                    # the text box is taller than the letters
        flat = c - a >= d - t or len(w[4]) == 1
        a, t, c, d = (a + .7, t + cut, c - .7, d - cut) if flat else (a + cut, t + .7, c - cut, d - .7)
        if not (a * mm > x0 and t * mm > y0):
            words[round(a), round(t), w[4]] = (a, t, c, d, w[4])    # KiCad plots some text twice in one place
    words = list(words.values())

    def hit(p, q):
        return min(p[2], q[2]) - max(p[0], q[0]) > 0 and min(p[3], q[3]) - max(p[1], q[1]) > 0
    for i, p in enumerate(words):
        at = f'at ({p[0] * mm:.0f}, {p[1] * mm:.0f}) mm'
        out += [f'text overlaps: "{p[4]}" and "{q[4]}" {at}' for q in words[i + 1:] if hit(p, q)]
        box = np.s_[int(p[1] * z):int(p[3] * z) + 1, int(p[0] * z):int(p[2] * z) + 1]
        dark = rgb[box].max(axis=2) < 215
        own = red[box].sum() > .6 * max(dark.sum(), 1)  # the word is itself red: a pin number or the frame
        black = (rgb[box].max(axis=2) < 60).sum() > .3 * max(dark.sum(), 1)     # a net label
        # one letter is a pin name, such as the C on a clock input's arrow
        if not own and len(p[4]) > 1 and red[box].sum() > z * z / 4:
            out.append(f'text "{p[4]}" is on the lines of a symbol {at}')
        elif black and fill[box].any():
            out.append(f'label "{p[4]}" is inside a symbol {at}')
    for c in k.symbols():
        q = c['bounds']
        if hit((q['x_min'], q['y_min'], q['x_max'], q['y_max']), (x0, y0, x1, y1)):
            out.append(f'{c["reference"]} is on the title block')
    return out


def main(sch, check, reviewed, size, rec=None):
    sch = os.path.abspath(sch)
    folder = os.path.dirname(sch)
    png, wired, layfile = (os.path.join(folder, n) for n in ('netlabels.png', 'schematic.png', 'netlabels.json'))
    lay = json.load(open(layfile, encoding='utf-8'))
    if rec is not None:
        rec.add_file(sch)
        rec.work['mode'] = 'check' if check else 'render'
        rec.work['size'] = list(size)
        rec.phase('read')
    tmp = tempfile.mkdtemp(prefix='netlabels_')
    keep = False
    try:
        src = read(sch, tmp)
        if reviewed:
            lay['source_notes'] = src['notes']
            with open(layfile, 'w', encoding='utf-8', newline='\n') as f:
                json.dump(lay, f, indent=1, ensure_ascii=False)
                f.write('\n')
        mark = fingerprint(src, lay)
        if check:
            stale = [os.path.basename(p) for p, m in ((wired, file_mark(sch)), (png, mark)) if made_from(p) != m]
            print(f'missing or out of date: {", ".join(stale)}' if stale else 'schematic.png and netlabels.png are up to date')
            return 1 if stale else 0

        if rec is not None:
            rec.phase('schematic_png')
        import pymupdf
        pdf, made = os.path.join(tmp, 'sheet.pdf'), os.path.join(tmp, 'schematic.png')
        cli('sch', 'export', 'pdf', '-o', pdf, sch)
        with pymupdf.open(pdf) as doc:
            save_png(doc[0], made, file_mark(sch), size)
        put(made, wired)
        print(f'wrote {wired}')
        old, new = set(lay['source_notes']), set(src['notes'])
        if old != new:
            print('The notes on the schematic have changed:')
            print(*[f'  removed: {t!r}' for t in sorted(old - new)], *[f'  added:   {t!r}' for t in sorted(new - old)], sep='\n')
            print('Bring "notes" in netlabels.json up to date, then run again with --notes-reviewed.\nnetlabels.png was not changed.')
            return 1
        if len({short(n) for n in src['nets']}) != len(src['nets']):
            sys.exit('two nets shorten to the same name; netlabels.png was not changed')

        work = os.path.join(tmp, 'kicad')
        shutil.copytree(folder, work, ignore=shutil.ignore_patterns('*.lck', '.history', '*.kicad_pcb', '3dmodels', 'netlabels.*'))
        copy = os.path.join(work, os.path.basename(sch)).replace('\\', '/')
        if rec is not None:
            rec.phase('convert')
        k = Konnect(copy)
        try:
            spare = convert(k, src, lay)
            if rec is not None:
                rec.phase('verify')
            now = read(copy, tmp)
            problems = compare(src, now)
            if now['junctions']:
                problems.append(f'{now["junctions"]} junction dots are left from the old wires')
            a, b = erc(sch, tmp), erc(copy, tmp)
            problems += [f'ERC: {n} {t} in the drawing, {a[t]} in the source' for t, n in b.items() if n > a[t]]
            pdf = os.path.join(tmp, 'netlabels.pdf')
            cli('sch', 'export', 'pdf', '-o', pdf, copy)
            doc = pymupdf.open(pdf)
            problems += crossings(k, doc[0], lay)
            wires = len(k('list_schematic_wires')['wires'])
        finally:
            k.close()
        if rec is not None:
            rec.phase('netlabels_png')
            rec.work['parts'] = len(src['parts'])
            rec.work['nets'] = len(src['nets'])
        made = os.path.join(tmp, 'netlabels.png')
        save_png(doc[0], made, mark, size)
        doc.close()
        if spare:
            print('No place in netlabels.json, put in the spare area:', ' '.join(spare))
        if problems:
            keep = True
            print(f'{len(problems)} problems; netlabels.png was not changed:', *problems, sep='\n  ')
            print(f'The rejected drawing is {made}')
            return 1
        put(made, png)
        print(f'wrote {png}\n{len(src["parts"])} parts and {len(src["nets"])} nets match the source; {wires} wires left; ERC adds nothing; no overlaps')
        return 0
    finally:
        if not keep:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        sys.exit(main(_ARGS.schematic, _ARGS.check, _ARGS.notes_reviewed, _ARGS.size, rec))
