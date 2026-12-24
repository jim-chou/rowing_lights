"""RETIRED 2026-12-12: both designs that used it (RowKraft RR-6, assemblyRequired AR-11, a design deleted on 2026-12-12) were converted to KiCad 10,
and their KiCad files are now the source. Kept as the record of how they were first made.

Helpers that generate a KiCad schematic and board from a Python description.

Not run on its own: designs/RowKraft/gen/build.py imports it (as did designs/assemblyRequired/gen/build.py, deleted 2026-12-12).
Needs KiCad's Python (pcbnew), kicad-cli, the stock KiCad symbol and footprint libraries, and for routing
Java, xvfb-run and a Freerouting jar named by the FREEROUTING_JAR environment variable.
Written against KiCad 7.0 on Linux; newer KiCad opens the files it writes.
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
        epilog=f"Example:\n  python common/fab/kgen.py\n\nVersion: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)
    with perflog.run(__file__, VERSION):
        print(__doc__)
        sys.exit()

import re, uuid, math, subprocess, pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerbers_name import gerbers_name  # noqa: E402
SYM = '/usr/share/kicad/symbols/'
FPL = '/usr/share/kicad/footprints/'
MM = pcbnew.FromMM
def U(): return str(uuid.uuid4())

# ---------------------------------------------------------------- schematic
def _block(text, name):
    i = text.find('\n  (symbol "%s"' % name)
    if i < 0: raise KeyError(name)
    d = 0; j = i + 1
    while True:
        c = text[j]
        if c == '(': d += 1
        elif c == ')':
            d -= 1
            if d == 0: break
        j += 1
    return text[i + 1:j + 1]
_PIN = re.compile(r'\(pin (\w+) \w+ \(at ([-\d.]+) ([-\d.]+) (\d+)\) \(length ([\d.]+)\)[^\n]*\n\s*\(name "([^"]*)"[^\n]*\n\s*\(number "([^"]*)"')

class Sch:
    def __init__(self, project, title, rev='1', paper='A3', comment=''):
        self.project, self.title, self.rev, self.paper, self.comment = project, title, rev, paper, comment
        self.root = U(); self.libs = {}; self.items = []; self.pins = {}; self.nets = {}; self.fps = {}; self.vals = {}; self.fields = {}
    def _lib(self, lib_id):
        if lib_id not in self.libs:
            lib, name = lib_id.split(':')
            b = _block(open(SYM + lib + '.kicad_sym').read(), name)
            pins = [(m[6], float(m[1]), float(m[2]), int(m[3])) for m in _PIN.findall(b)]
            self.libs[lib_id] = (b.replace('(symbol "%s"' % name, '(symbol "%s"' % lib_id, 1), pins)
        return self.libs[lib_id]
    def part(self, ref, lib_id, x, y, value, footprint, conn, fields=None, stub=2.54):
        """conn: {pin_number: net or None (no-connect)}"""
        _, pins = self._lib(lib_id)
        self.nets[ref] = dict(conn); self.fps[ref] = footprint; self.vals[ref] = value; self.fields[ref] = fields or {}
        s = ['(symbol (lib_id "%s") (at %.2f %.2f 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid %s)' % (lib_id, x, y, U())]
        def prop(k, v, dx, dy, hide=False):
            s.append('(property "%s" "%s" (at %.2f %.2f 0) (effects (font (size 1.27 1.27)) (justify left)%s))' % (k, v, x + dx, y + dy, ' hide' if hide else ''))
        ys = [p[2] for p in pins]; top = max(ys) if ys else 0
        prop('Reference', ref, 2.0, -top - 1.0 if len(pins) > 3 else -1.27)
        prop('Value', value, 2.0, -top + 1.2 if len(pins) > 3 else 1.27)
        prop('Footprint', footprint, 0, 0, True); prop('Datasheet', '~', 0, 0, True)
        for k, v in (fields or {}).items(): prop(k, v, 0, 0, True)
        for num, px, py, ang in pins:
            s.append('(pin "%s" (uuid %s))' % (num, U()))
            ex, ey = x + px, y - py
            net = conn.get(num, None)
            if net is None:
                self.items.append('(no_connect (at %.2f %.2f) (uuid %s))' % (ex, ey, U())); continue
            ox, oy = -math.cos(math.radians(ang)), math.sin(math.radians(ang))
            lx, ly = ex + ox * stub, ey + oy * stub
            la = {(1, 0): 0, (-1, 0): 180, (0, -1): 90, (0, 1): 270}[(round(ox), round(oy))]
            just = 'right' if la in (180, 270) else 'left'
            self.items.append('(wire (pts (xy %.2f %.2f) (xy %.2f %.2f)) (stroke (width 0) (type default)) (uuid %s))' % (ex, ey, lx, ly, U()))
            self.items.append('(label "%s" (at %.2f %.2f %d) (effects (font (size 1.27 1.27)) (justify %s bottom)) (uuid %s))' % (net, lx, ly, la, just, U()))
        s.append('(instances (project "%s" (path "/%s" (reference "%s") (unit 1)))))' % (self.project, self.root, ref))
        self.items.append('\n'.join(s))
    def text(self, t, x, y, size=1.8):
        self.items.append('(text "%s" (at %.2f %.2f 0) (effects (font (size %g %g)) (justify left bottom)) (uuid %s))' % (t.replace('"', "'").replace('\n', '\\n'), x, y, size, size, U()))
    def write(self, path):
        out = ['(kicad_sch (version 20230121) (generator kgen)', '(uuid %s)' % self.root, '(paper "%s")' % self.paper,
               '(title_block (title "%s") (rev "%s") (comment 1 "%s"))' % (self.title, self.rev, self.comment),
               '(lib_symbols', *[b for b, _ in self.libs.values()], ')', *self.items,
               '(sheet_instances (path "/" (page "1")))', ')']
        open(path, 'w').write('\n'.join(out))

# ---------------------------------------------------------------- pcb
class Pcb:
    def __init__(self, w, h, r=2.54, track=0.5, clearance=0.25):
        self.b = pcbnew.BOARD(); self.w, self.h = w, h; self.netobj = {}
        ds = self.b.GetDesignSettings()
        nc = ds.m_NetSettings.m_DefaultNetClass
        nc.SetTrackWidth(MM(track)); nc.SetClearance(MM(clearance)); nc.SetViaDiameter(MM(1.0)); nc.SetViaDrill(MM(0.5))
        ds.m_TrackMinWidth = MM(0.25); ds.m_MinClearance = MM(0.2); ds.m_CopperEdgeClearance = MM(0.4)
        def line(x1, y1, x2, y2):
            s = pcbnew.PCB_SHAPE(self.b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(self.P(x1, y1)); s.SetEnd(self.P(x2, y2)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(MM(0.1)); self.b.Add(s)
        def arc(cx, cy, a0):
            s = pcbnew.PCB_SHAPE(self.b); s.SetShape(pcbnew.SHAPE_T_ARC)
            p = lambda a: self.P(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
            s.SetArcGeometry(p(a0), p(a0 + 45), p(a0 + 90)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(MM(0.1)); self.b.Add(s)
        line(r, 0, w - r, 0); line(w, r, w, h - r); line(w - r, h, r, h); line(0, h - r, 0, r)
        arc(r, r, 180); arc(w - r, r, 270); arc(w - r, h - r, 0); arc(r, h - r, 90)
    OX, OY = 100.0, 50.0   # page offset so the board sits inside the drawing sheet
    def P(self, x, y): return pcbnew.VECTOR2I(MM(x + self.OX), MM(y + self.OY))
    def net(self, name):
        if name not in self.netobj:
            n = pcbnew.NETINFO_ITEM(self.b, name); self.b.Add(n); self.netobj[name] = n
        return self.netobj[name]
    def fp(self, ref, value, lib, name, conn, x=None, y=None, rot=0, bottom=False, center=None, fields=None):
        """Place a footprint. Either origin (x,y) or center=(cx,cy) = centre of its pads."""
        f = pcbnew.FootprintLoad(lib if os.path.isabs(lib) else FPL + lib + '.pretty', name)
        if f is None: raise KeyError(name)
        f.SetReference(ref); f.SetValue(value)
        f.SetFPID(pcbnew.LIB_ID(os.path.basename(lib).replace('.pretty', ''), name))
        f.SetPosition(self.P(0, 0)); self.b.Add(f)
        if bottom: f.Flip(f.GetPosition(), False)
        f.SetOrientationDegrees(rot)
        if center is not None:
            xs = [p.GetPosition().x for p in f.Pads()]; ys = [p.GetPosition().y for p in f.Pads()]
            c = pcbnew.VECTOR2I((min(xs) + max(xs)) // 2, (min(ys) + max(ys)) // 2)
            t = self.P(*center); f.Move(pcbnew.VECTOR2I(t.x - c.x, t.y - c.y))
        else:
            f.Move(pcbnew.VECTOR2I(MM(x), MM(y)))
        for p in f.Pads():
            n = conn.get(p.GetNumber())
            if n: p.SetNet(self.net(n))
        for k, v in (fields or {}).items(): f.SetProperty(k, v)
        return f
    def text(self, t, x, y, size, angle=0, bottom=False, thick=None, layer=None):
        s = pcbnew.PCB_TEXT(self.b); s.SetText(t); s.SetPosition(self.P(x, y))
        s.SetLayer(layer if layer is not None else (pcbnew.B_SilkS if bottom else pcbnew.F_SilkS))
        s.SetTextSize(pcbnew.VECTOR2I(MM(size), MM(size))); s.SetTextThickness(MM(thick or size * 0.15))
        s.SetTextAngle(pcbnew.EDA_ANGLE(angle, pcbnew.DEGREES_T)); s.SetMirrored(bottom); self.b.Add(s)
    def rect(self, x1, y1, x2, y2, layer, width=0.12):
        for a, b_, c, d in ((x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)):
            s = pcbnew.PCB_SHAPE(self.b); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetStart(self.P(a, b_)); s.SetEnd(self.P(c, d)); s.SetLayer(layer); s.SetWidth(MM(width)); self.b.Add(s)
    def pads_report(self):
        for f in sorted(self.b.GetFootprints(), key=lambda f: f.GetReference()):
            print(f.GetReference(), [(p.GetNumber(), round(pcbnew.ToMM(p.GetPosition().x) - self.OX, 2), round(pcbnew.ToMM(p.GetPosition().y) - self.OY, 2), p.GetNetname()) for p in f.Pads()])
    def route(self, workdir, jar, passes=30):
        dsn, ses = os.path.join(workdir, 'r.dsn'), os.path.join(workdir, 'r.ses')
        for p in (dsn, ses):
            if os.path.exists(p): os.remove(p)
        assert pcbnew.ExportSpecctraDSN(self.b, dsn)
        subprocess.run(['xvfb-run', '-a', 'java', '-jar', jar, '-de', dsn, '-do', ses, '-mp', str(passes)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900, cwd='/tmp', env={k: v for k, v in os.environ.items() if k != 'JAVA_TOOL_OPTIONS'})
        assert os.path.exists(ses), 'router produced no session file'
        txt = open(ses).read(); txt = txt[txt.index('(network_out'):]
        toks = re.findall(r'\(|\)|"[^"]*"|[^\s()]+', txt); net = None; i = 0; nt = nv = 0
        while i < len(toks):
            if toks[i] == 'net' and toks[i - 1] == '(': net = self.net(toks[i + 1].strip('"'))
            elif toks[i] == 'path' and toks[i - 1] == '(':
                layer = self.b.GetLayerID(toks[i + 1]); wdt = int(toks[i + 2]) * 100; j = i + 3; pts = []
                while toks[j] != ')': pts.append((int(toks[j]) * 100, -int(toks[j + 1]) * 100)); j += 2
                for a, b_ in zip(pts, pts[1:]):
                    tr = pcbnew.PCB_TRACK(self.b); tr.SetStart(pcbnew.VECTOR2I(*a)); tr.SetEnd(pcbnew.VECTOR2I(*b_)); tr.SetWidth(wdt); tr.SetLayer(layer); tr.SetNet(net); self.b.Add(tr); nt += 1
                i = j
            elif toks[i] == 'via' and toks[i - 1] == '(':
                v = pcbnew.PCB_VIA(self.b); v.SetPosition(pcbnew.VECTOR2I(int(toks[i + 2]) * 100, -int(toks[i + 3]) * 100)); v.SetWidth(MM(1.0)); v.SetDrill(MM(0.5)); v.SetNet(net); self.b.Add(v); nv += 1
            i += 1
        self.routed = (nt, nv)
    def save(self, path):
        self.b.BuildConnectivity(); pcbnew.SaveBoard(path, self.b)

def footprint_file(path, name, descr, body):
    open(path, 'w').write('(footprint "%s" (version 20221018) (generator kgen)\n (layer "F.Cu")\n (descr "%s")\n (attr through_hole)\n%s\n)\n' % (name, descr, body))
def th(num, x, y, size, drill, shape='circle'):
    return ' (pad "%s" thru_hole %s (at %.3f %.3f) (size %g %g) (drill %g) (layers "*.Cu" "*.Mask"))' % (num, shape, x, y, size, size, drill)
def npth(x, y, d):
    return ' (pad "" np_thru_hole circle (at %.3f %.3f) (size %g %g) (drill %g) (layers "*.Cu" "*.Mask"))' % (x, y, d, d, d)
def gline(x1, y1, x2, y2, layer, w=0.12):
    return ' (fp_line (start %.3f %.3f) (end %.3f %.3f) (stroke (width %g) (type solid)) (layer "%s"))' % (x1, y1, x2, y2, w, layer)
def grect(x1, y1, x2, y2, layer, w=0.12):
    return '\n'.join(gline(*s, layer, w) for s in ((x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)))
def gtext(kind, t, x, y, layer, size=1.0, mirror=False, hide=False, angle=0):
    return ' (fp_text %s "%s" (at %.3f %.3f %g) (layer "%s")%s (effects (font (size %g %g) (thickness %g))%s))' % (kind, t, x, y, angle, layer, ' hide' if hide else '', size, size, size * 0.15, ' (justify mirror)' if mirror else '')

def check_and_export(kicad_dir, name):
    """DRC, schematic-vs-board net comparison, and exports. Pictures and the schematic PDF go next to the
    project; the gerbers (named by gerbers_name.py), bom.csv and drc_report.txt go to ../fab."""
    import csv, collections, zipfile, tempfile, shutil
    pcb, sch = '%s/%s.kicad_pcb' % (kicad_dir, name), '%s/%s.kicad_sch' % (kicad_dir, name)
    fab = os.path.normpath(kicad_dir + '/../fab'); os.makedirs(fab, exist_ok=True)
    b = pcbnew.LoadBoard(pcb)
    rpt = fab + '/drc_report.txt'
    pcbnew.WriteDRCReport(b, rpt, pcbnew.EDA_UNITS_MILLIMETRES, True)
    run = lambda *a: subprocess.run(['kicad-cli', *a], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    tmp = tempfile.mkdtemp(); os.makedirs(tmp + '/g')
    run('sch', 'export', 'netlist', '-o', tmp + '/n.net', sch)
    run('sch', 'export', 'pdf', '-o', '%s/schematic.pdf' % kicad_dir, sch)
    run('pcb', 'export', 'gerbers', '-o', tmp + '/g/', '-l', 'F.Cu,B.Cu,F.SilkS,B.SilkS,F.Mask,B.Mask,F.Paste,B.Paste,Edge.Cuts', pcb)
    run('pcb', 'export', 'drill', '-o', tmp + '/g/', pcb)
    with zipfile.ZipFile(fab + '/' + gerbers_name(kicad_dir), 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(tmp + '/g')): z.write(tmp + '/g/' + f, f)
    run('pcb', 'export', 'svg', '-o', '%s/board_top.svg' % kicad_dir, '-l', 'F.Cu,F.SilkS,F.Fab,Edge.Cuts', '--exclude-drawing-sheet', '--page-size-mode', '2', pcb)
    run('pcb', 'export', 'svg', '-o', '%s/board_bottom.svg' % kicad_dir, '-l', 'B.Cu,B.SilkS,B.Fab,Edge.Cuts', '--mirror', '--exclude-drawing-sheet', '--page-size-mode', '2', pcb)
    # parts list
    key = lambda r: (re.sub(r'\d', '', r), int(re.sub(r'\D', '', r) or 0)); g = collections.OrderedDict()
    for f in sorted(b.GetFootprints(), key=lambda f: key(f.GetReference())):
        pr = f.GetProperties()
        g.setdefault((f.GetValue(), str(f.GetFPID().GetLibItemName()), pr.get('Manufacturer', ''), pr.get('MPN', ''), pr.get('Distributor', ''), pr.get('LCSC', ''), pr.get('Alternate', '')), []).append(f.GetReference())
    with open(fab + '/bom.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['Designator', 'Qty', 'Comment', 'Footprint', 'Manufacturer', 'MPN', 'US distributor', 'JLCPCB Part #', 'Alternate'])
        for kk, refs in g.items(): w.writerow([' '.join(refs), len(refs), *kk])
    # compare nets: schematic netlist vs board pads
    net = open(tmp + '/n.net').read(); schn = {}
    for m in re.finditer(r'\(net \(code "\d+"\) \(name "([^"]*)"\)(.*?)(?=\(net \(code|\Z)', net, re.S):
        for r_, p_ in re.findall(r'\(node \(ref "([^"]+)"\) \(pin "([^"]+)"\)', m.group(2)): schn[(r_, p_)] = m.group(1).lstrip('/')
    brd = {(f.GetReference(), p.GetNumber()): p.GetNetname() for f in b.GetFootprints() for p in f.Pads() if p.GetNumber()}
    bad = [(kk, schn.get(kk), v) for kk, v in brd.items() if v and schn.get(kk) != v] + [(kk, v, None) for kk, v in schn.items() if not v.startswith('unconnected') and kk not in brd]
    drc = open(rpt).read(); kinds = collections.Counter(re.findall(r'^\[([a-z_]+)\]', drc, re.M))
    u = re.search(r'Found (\d+) unconnected', drc)
    shutil.rmtree(tmp)
    for f in os.listdir(kicad_dir):
        if f.endswith('.kicad_prl'): os.remove(os.path.join(kicad_dir, f))
    print('%s: %d footprints, %d tracks/vias | unconnected %s | sch/pcb net mismatches %d %s | DRC items %s' % (name, len(b.GetFootprints()), len(b.GetTracks()), u and u.group(1), len(bad), bad[:6], dict(kinds)))

# Switch position measured from the rectified photographs, in the 55 x 109 mm board frame (mm, top view).
SW_HOLES = ((15.55, 4.14), (38.70, 12.06))          # 24.47 mm apart = the standard 22.2 x 10.3 mm V-size pattern, rotated
SW_ORIGIN = ((SW_HOLES[0][0] + SW_HOLES[1][0]) / 2, (SW_HOLES[0][1] + SW_HOLES[1][1]) / 2)
SW_TILT = math.degrees(math.atan2(SW_HOLES[1][1] - SW_HOLES[0][1], SW_HOLES[1][0] - SW_HOLES[0][0]) - math.atan2(10.3, 22.2))
SW_COM, SW_NO, SW_SPARE = (18.95, 20.60), (5.95, 13.36), ((3.25, 7.99), (12.45, 21.46))
def switch_footprint(path, spare_holes=True, silk_labels=False):
    """V-size snap switch lying flat on the BOTTOM face, tilted as on the original board. Coordinates are as
    seen from the TOP (footprint is placed un-flipped, graphics on B layers). Origin = midpoint of mounting holes."""
    ox, oy = SW_ORIGIN; c, s = math.cos(math.radians(SW_TILT)), math.sin(math.radians(SW_TILT))
    R = lambda x, y: (x * c - y * s, x * s + y * c)
    def poly(pts, layer, w=0.12): return '\n'.join(gline(*R(*a), *R(*b), layer, w) for a, b in zip(pts, pts[1:] + pts[:1]))
    def seg(a, b, layer): return gline(*R(*a), *R(*b), layer)
    body = [(-13.9, -7.95), (13.9, -7.95), (13.9, 7.95), (-13.9, 7.95)]
    lab = 'B.SilkS' if silk_labels else 'B.Fab'
    parts = [gtext('reference', 'REF**', 0, -10.5, 'B.SilkS', 1.0, True), gtext('value', 'VAL', 0, 0, 'B.Fab', 1.0, True, angle=-SW_TILT),
        npth(*R(-11.1, -5.15), 3.2), npth(*R(11.1, 5.15), 3.2),
        th('2', SW_COM[0] - ox, SW_COM[1] - oy, 3.2, 1.6), th('1', SW_NO[0] - ox, SW_NO[1] - oy, 3.2, 1.6),
        poly(body, 'B.Fab'), seg((13.9, -9.5), (-22, -12.5), 'B.Fab'),
        seg((-13.9, 5.5), (-13.9, 7.95), 'B.SilkS'), seg((-13.9, 7.95), (-12, 7.95), 'B.SilkS'),
        seg((13.9, 5.5), (13.9, 7.95), 'B.SilkS'), seg((13.9, 7.95), (12, 7.95), 'B.SilkS'),
        gtext('user', 'COM', SW_COM[0] - ox, SW_COM[1] + 3.0 - oy, lab, 0.9, True), gtext('user', 'NO', SW_NO[0] - ox, SW_NO[1] + 2.9 - oy, lab, 0.9, True),
        poly([(-14.4, -8.45), (14.4, -8.45), (14.4, 8.45), (-14.4, 8.45)], 'B.CrtYd', 0.05)]
    if spare_holes: parts += [th('', x - ox, y - oy, 1.9, 1.0) for x, y in SW_SPARE]
    footprint_file(path, 'SW_Vsize_Flat_Bottom', 'V-size (Omron V/D3V/D2VW, Honeywell V7/V15W) snap-action switch bolted flat on the bottom side, 22.2 x 10.3 mm hole pattern, tilted about 6 degrees as on the original RowKraft board. Tabs are bent to the COM and NO pads. Drawn as viewed from the top side.', '\n'.join(parts))
