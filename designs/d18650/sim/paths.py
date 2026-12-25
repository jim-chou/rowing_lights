"""DC and analog analysis of the routed power paths of the d18650 board.

Paths: cell -> reverse-polarity FET Q2 -> lever switch SW3 (VSW) -> load switch Q6 -> VLED -> boost drivers U3/U4 (inductors L1/L2),
the GND return through the pours to the protection IC U2 and BAT_N to the cell, and each driver's
output -> LED strings -> ballast -> sense resistors.

Reads paths_copper.json (written by paths_dump.py with KiCad's python). Run with the repo venv:
    ../../../.venv/Scripts/python.exe -I paths.py
Writes results_paths.json and prints a report.

Method
- Each signal/power net is a resistor network built from its tracks (R = Rs * length / width), vias
  (barrel resistance) and pads (ideal). The network is solved with all the scenario's currents at once,
  so branches and shared trunks are handled exactly (no single-path approximation).
- GND is solved on a 0.2 mm grid (0.4 mm gives about 7% less, so expect about +5% from a finer grid) of the real copper (filled pours + tracks + pads on both layers,
  joined by the GND vias), with the drivers' return currents injected at their pads and U2's VM pins
  (where GND meets the cell's protection switch) held at 0 V.
- Trace heating: IPC-2221 external-layer chart fit, I = 0.048 dT^0.44 A^0.725 (A in mil^2).
- Inductance: microstrip over the opposite layer's pour (1.53 mm FR-4, er 4.5), summed along the
  segments carrying at least half the path current. Rough: the opposite pour is not continuous.
"""
import argparse
import os
import sys

VERSION = "0.2.1"


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        epilog=f"Version: {VERSION}",
        formatter_class=_HelpFormatter,
    )
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    return ap.parse_args(argv)


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json, math, heapq
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
C = None

RHO = 1.72e-8            # ohm m, copper at 25 C
T_CU = 0.035e-3          # 1 oz
RS = RHO / T_CU          # 0.491 mohm per square
TEMPCO = 0.00393         # per C
BOARD_T = 1.6
PLATING = 0.020          # mm via barrel plating (typical fab 18-25 um)
H_DIEL = BOARD_T - 0.035  # mm, microstrip height over the opposite layer
ER = 4.5
HALF = 0.5 * (1 - 1e-6)   # share of the current that puts a track on the main path; two equal
                          # branches both count, whichever way the last digit is rounded
VIA = R_VIA = A_VIA = L_VIA = None


def load_copper():
    global C, BOARD_T, H_DIEL, VIA, R_VIA, A_VIA, L_VIA
    copper_path = os.path.join(HERE, 'paths_copper.json')
    C = json.load(open(copper_path))
    BOARD_T = C['thickness']
    H_DIEL = BOARD_T - 0.035
    VIA = C['vias'][0]
    R_VIA = via_r(VIA['drill'])
    A_VIA = via_area_mil2(VIA['drill'])
    L_VIA = 0.2 * BOARD_T * (math.log(4 * BOARD_T / VIA['drill']) + 1)   # nH
    return copper_path


def via_r(drill):
    r_o, r_i = drill / 2, drill / 2 - PLATING
    return RHO * BOARD_T * 1e-3 / (math.pi * (r_o ** 2 - r_i ** 2) * 1e-6)


def via_area_mil2(drill):
    r_o, r_i = drill / 2, drill / 2 - PLATING
    return math.pi * (r_o ** 2 - r_i ** 2) / 0.0254 ** 2


def ipc_dt(i, area_mil2, k=0.048):
    return (abs(i) / (k * area_mil2 ** 0.725)) ** (1 / 0.44) if i else 0.0


def ipc_imax(area_mil2, dt=10, k=0.048):
    return k * dt ** 0.44 * area_mil2 ** 0.725


def microstrip_nh_per_mm(w, h=None, er=ER):
    if h is None:
        h = H_DIEL
    u = w / h
    eeff = (er + 1) / 2 + (er - 1) / 2 * ((1 + 12 / u) ** -0.5 + (0.04 * (1 - u) ** 2 if u < 1 else 0))
    z0 = 60 / math.sqrt(eeff) * math.log(8 / u + u / 4) if u <= 1 else \
        120 * math.pi / math.sqrt(eeff) / (u + 1.393 + 0.667 * math.log(u + 1.444))
    return z0 * math.sqrt(eeff) / 3e8 * 1e9 * 1e-3   # nH per mm


# ---------------------------------------------------------------- trace networks
def network(net):
    """Nodes: snapped (x, y, layer). Edges: [a, b, R, kind, info]. Segments are split wherever another
    item's end lands on them (T-junctions), so branches join where the copper actually joins."""
    key = lambda x, y, l: (round(x * 200), round(y * 200), l)   # 5 um snap
    segs = [t for t in C['tracks'] if t['net'] == net]
    vias = [v for v in C['vias'] if v['net'] == net]
    ends = [(t['x1'], t['y1'], t['layer']) for t in segs] + [(t['x2'], t['y2'], t['layer']) for t in segs] +            [(v['x'], v['y'], l) for v in vias for l in ('F.Cu', 'B.Cu')]
    edges = []
    for t in segs:
        dx, dy = t['x2'] - t['x1'], t['y2'] - t['y1']
        L2 = dx * dx + dy * dy
        ln = math.sqrt(L2)
        us = {0.0, 1.0}
        if L2 > 0:
            for x, y, l in ends:
                if l != t['layer']:
                    continue
                u = ((x - t['x1']) * dx + (y - t['y1']) * dy) / L2
                if 1e-6 < u < 1 - 1e-6 and math.hypot(t['x1'] + u * dx - x, t['y1'] + u * dy - y) <= t['w'] / 2:
                    us.add(u)
        us = sorted(us)
        pts = [(t['x1'] + u * dx, t['y1'] + u * dy) for u in us]
        # interior split points snap to the end that caused them, so the joint is a shared node
        nodes = [key(*pts[0], t['layer'])]
        for k, u in enumerate(us[1:-1], 1):
            px, py = pts[k]
            ex = min((e for e in ends if e[2] == t['layer']), key=lambda e: math.hypot(e[0] - px, e[1] - py))
            nodes.append(key(ex[0], ex[1], t['layer']))
        nodes.append(key(*pts[-1], t['layer']))
        for k in range(len(us) - 1):
            seg_len = (us[k + 1] - us[k]) * ln
            edges.append([nodes[k], nodes[k + 1], max(RS * seg_len / t['w'], 1e-9), 'track',
                          dict(w=t['w'], len=seg_len, layer=t['layer'])])
    for v in vias:
        edges.append([key(v['x'], v['y'], 'F.Cu'), key(v['x'], v['y'], 'B.Cu'), R_VIA, 'via', dict(x=v['x'], y=v['y'])])
    for p in C['pads']:
        if p['net'] != net:
            continue
        pk = ('pad', p['ref'], p['num'])
        for x, y, l in ends:
            if l in p['layers'] and abs(x - p['x']) <= p['sx'] / 2 + 0.01 and abs(y - p['y']) <= p['sy'] / 2 + 0.01:
                edges.append([pk, key(x, y, l), 1e-6, 'pad', {}])
    return edges


def solve_net(net, source, sinks):
    """source: list of pad keys held at 0 V (current enters there). sinks: [(pad, amps)] drawn out.
    Returns node voltages (negative = drop), edge currents, edges."""
    edges = network(net)
    nodes = sorted({e[0] for e in edges} | {e[1] for e in edges}, key=str)
    idx = {n: i for i, n in enumerate(nodes)}
    n = len(nodes)
    G = np.zeros((n, n))
    for a, b, r, *_ in edges:
        g = 1 / r
        i, j = idx[a], idx[b]
        G[i, i] += g; G[j, j] += g; G[i, j] -= g; G[j, i] -= g
    I = np.zeros(n)
    for pk, amps in sinks:
        I[idx[('pad',) + pk]] -= amps
    fixed = [idx[('pad',) + s] for s in source]
    free = [i for i in range(n) if i not in fixed]
    V = np.zeros(n)
    sub = G[np.ix_(free, free)]
    V[free] = np.linalg.lstsq(sub, I[free], rcond=None)[0]
    cur = []
    for a, b, r, kind, info in edges:
        cur.append((V[idx[a]] - V[idx[b]]) / r)
    return {nd: V[idx[nd]] for nd in nodes}, cur, edges


def analyse(name, net, source, sinks):
    V, cur, edges = solve_net(net, source, sinks)
    itot = sum(a for _, a in sinks)
    out = dict(path=name, net=net, current_A=round(itot, 4), sinks={})
    for pk, amps in sinks:
        v = V[('pad',) + pk]
        out['sinks'][f'{pk[0]}.{pk[1]}'] = dict(I_A=amps, drop_mV=round(-v * 1e3, 2))
    loss = sum(c * c * e[2] for c, e in zip(cur, edges) if e[3] != 'pad')
    tr = [(abs(c), e) for c, e in zip(cur, edges) if e[3] == 'track']
    vi = [(abs(c), e) for c, e in zip(cur, edges) if e[3] == 'via']
    main = [(c, e) for c, e in tr if c >= HALF * itot]
    # hottest segment
    worst = max(tr, key=lambda ce: ipc_dt(ce[0], ce[1][4]['w'] / 0.0254 * 1.378), default=None)
    out['loss_mW'] = round(loss * 1e3, 2)
    out['main_path_mm'] = round(sum(e[4]['len'] for _, e in main), 1)
    out['main_widths_mm'] = sorted({e[4]['w'] for _, e in main})
    out['min_width_carrying_mm'] = min((e[4]['w'] for c, e in tr if c > 0.05 * itot), default=None)
    out['vias'] = len(vi)
    out['vias_main_path'] = sum(1 for c, _ in vi if c >= HALF * itot)
    out['max_via_A'] = round(max((c for c, _ in vi), default=0), 3)
    if worst:
        c, e = worst
        area = e[4]['w'] / 0.0254 * 1.378       # mil^2 (1 oz = 1.378 mil)
        out['hottest_segment'] = dict(width_mm=e[4]['w'], I_A=round(c, 3), J_A_per_mm2=round(c / (e[4]['w'] * 0.035), 1),
                                      dT_C=round(ipc_dt(c, area), 2), layer=e[4]['layer'])
    out['L_series_nH'] = round(sum(microstrip_nh_per_mm(e[4]['w']) * e[4]['len'] for _, e in main) +
                               L_VIA * out['vias_main_path'], 1)
    return out


# ---------------------------------------------------------------- GND grid
def gnd_solve(injections, sink_pads, pitch=0.2, tol=1e-6, maxit=40000):
    """injections: [(pad key, amps)] entering GND; sink_pads: pad keys held at 0 V.
    Returns {pad key: mean voltage in V} for every injected/sink pad and the grid size."""
    xs = [x for l in C['gnd_polys'].values() for poly in l for x, _ in poly]
    ys = [y for l in C['gnd_polys'].values() for poly in l for _, y in poly]
    x0, y0 = min(xs) - 0.5, min(ys) - 0.5
    W, H = int((max(xs) - x0 + 0.5) / pitch) + 1, int((max(ys) - y0 + 0.5) / pitch) + 1
    masks = {}
    for l, polys in C['gnd_polys'].items():
        im = Image.new('L', (W, H), 0)
        d = ImageDraw.Draw(im)
        for poly in polys:
            d.polygon([((x - x0) / pitch, (y - y0) / pitch) for x, y in poly], fill=1)
        masks[l] = np.array(im, dtype=bool)
    lays = ['F.Cu', 'B.Cu']
    ids = -np.ones((2, H, W), dtype=np.int64)
    n = 0
    for li, l in enumerate(lays):
        m = masks[l]
        ids[li][m] = np.arange(n, n + m.sum())
        n += int(m.sum())
    ea, eb, eg = [], [], []
    g_sq = 1 / RS
    for li in range(2):
        a = ids[li]
        h = (a[:, :-1] >= 0) & (a[:, 1:] >= 0)
        ea.append(a[:, :-1][h]); eb.append(a[:, 1:][h]); eg.append(np.full(h.sum(), g_sq))
        v = (a[:-1, :] >= 0) & (a[1:, :] >= 0)
        ea.append(a[:-1, :][v]); eb.append(a[1:, :][v]); eg.append(np.full(v.sum(), g_sq))
    cell = lambda x, y: (int(round((y - y0) / pitch)), int(round((x - x0) / pitch)))
    for v in C['vias']:
        if v['net'] != '/GND':
            continue
        r, c = cell(v['x'], v['y'])
        if ids[0, r, c] >= 0 and ids[1, r, c] >= 0:
            ea.append(np.array([ids[0, r, c]])); eb.append(np.array([ids[1, r, c]])); eg.append(np.array([1 / R_VIA]))
    for p in C['pads']:                       # THT GND pads (USB shells) join the layers too
        if p['net'] == '/GND' and p['tht']:
            r, c = cell(p['x'], p['y'])
            if ids[0, r, c] >= 0 and ids[1, r, c] >= 0:
                ea.append(np.array([ids[0, r, c]])); eb.append(np.array([ids[1, r, c]])); eg.append(np.array([1 / 1e-4]))
    ea, eb, eg = np.concatenate(ea), np.concatenate(eb), np.concatenate(eg)

    def pad_cells(pk):
        p = next(q for q in C['pads'] if (q['ref'], q['num']) == pk and q['net'] == '/GND')
        out = []
        for li, l in enumerate(lays):
            if l not in p['layers']:
                continue
            r0, c0 = cell(p['x'] - p['sx'] / 2, p['y'] - p['sy'] / 2)
            r1, c1 = cell(p['x'] + p['sx'] / 2, p['y'] + p['sy'] / 2)
            blk = ids[li, r0:r1 + 1, c0:c1 + 1]
            out += list(blk[blk >= 0])
        return np.array(out, dtype=np.int64)

    b = np.zeros(n)
    for pk, amps in injections:
        cs = pad_cells(pk)
        b[cs] += amps / len(cs)
    fixed = np.zeros(n, dtype=bool)
    for pk in sink_pads:
        fixed[pad_cells(pk)] = True
    diag = np.bincount(ea, eg, n) + np.bincount(eb, eg, n)

    def A(x):
        x = np.where(fixed, 0, x)
        d = eg * (x[ea] - x[eb])
        y = np.bincount(ea, d, n) - np.bincount(eb, d, n)
        return np.where(fixed, 0, y)
    b = np.where(fixed, 0, b)
    Minv = np.where(fixed, 0, 1 / np.maximum(diag, 1e-30))
    x = np.zeros(n); r = b - A(x); z = Minv * r; p = z.copy(); rz = r @ z
    bn = np.linalg.norm(b)
    for it in range(maxit):
        Ap = A(p); alpha = rz / (p @ Ap)
        x += alpha * p; r -= alpha * Ap
        if np.linalg.norm(r) < tol * bn:
            break
        z = Minv * r; rz2 = r @ z; p = z + (rz2 / rz) * p; rz = rz2
    res = {pk: float(x[pad_cells(pk)].mean()) for pk, _ in injections}
    res.update({pk: 0.0 for pk in sink_pads})
    return res, dict(cells=n, iterations=it + 1, pitch_mm=pitch)


# ---------------------------------------------------------------- scenarios
# Worst case for the supply side: cell at 3.0 V (cut-off), 85% boost efficiency.
VCELL = 3.0
EFF = 0.85
RED = dict(i_led=0.111, vout=12.8)                    # drivers.red
GREEN = dict(i_led=0.066, vout=8.0)                   # nav, green string
WHITE = dict(i_led=0.105, vout=12.2)                  # stern, two white strings
iin = lambda d: d['i_led'] * d['vout'] / EFF / VCELL
I_RED, I_GRN, I_WHT = iin(RED), iin(GREEN), iin(WHITE)
# Full brightness (8 hour jumper not fitted): share of the LED current in each sense branch, 0.2 V across all.
G_RED = {'R14': 1 / 5.1, 'R15': 1 / 7.5, 'R42': 1 / 7.5, 'R43': 1 / 10}
F_RED = {k: v / sum(G_RED.values()) for k, v in G_RED.items()}
F_GRN = {'R16': 7.5 / 12.6, 'R17': 5.1 / 12.6}                  # R17 returns through Q10
MODES = {'nav': dict(red=I_RED, gw=I_GRN, gw_led=GREEN['i_led'], red_led=RED['i_led']),
         'stern': dict(red=0.0, gw=I_WHT, gw_led=WHITE['i_led'], red_led=0.0)}
LOGIC_mA = 2      # U5/U6, U9, pull-ups: negligible next to the drivers

# Series parts on the supply path (datasheet maxima where given; at about 3 V of gate drive).
PARTS = {
    'Q2 AO3401A (reverse polarity), RDS(on) max at VGS -2.5 V': 0.085,
    'Q6 AO3401A (load switch), RDS(on) max at VGS -2.5 V': 0.085,
    'U2 XB5352A protection FETs, typ': 0.045,
    'BT1 holder, two leaf-spring contacts (estimate)': 0.020,
}

def main(rec=None):
    if rec is not None:
        rec.phase('load')
    copper_path = load_copper()
    if rec is not None:
        rec.add_file(copper_path)
        rec.work['tracks'] = len(C['tracks'])
        rec.work['vias'] = len(C['vias'])
        rec.work['pads'] = len(C['pads'])
        rec.phase('supply')

    results = dict(assumptions=dict(cell_V=VCELL, boost_efficiency=EFF, sheet_mohm=round(RS * 1e3, 3),
                                    via=dict(drill_mm=VIA['drill'], pad_mm=VIA['dia'], plating_mm=PLATING,
                                             R_mohm=round(R_VIA * 1e3, 2), L_nH=round(L_VIA, 2),
                                             I_10C_A=round(ipc_imax(A_VIA), 2), I_10C_conservative_A=round(ipc_imax(A_VIA, k=0.024), 2)),
                                    input_A=dict(red=round(I_RED, 3), green_nav=round(I_GRN, 3), white_stern=round(I_WHT, 3))),
                   supply={}, gnd={}, outputs={})

    for mode, m in MODES.items():
        itot = m['red'] + m['gw'] + LOGIC_mA / 1e3
        sup = [
            analyse('cell + (BT1) -> Q2', '/BAT_RAW', [('BT1', '1')], [(('Q2', '3'), itot)]),
            # Since the lever switch (2026-12-17): VBAT -> SW3 -> VSW -> Q6. SW3's contact (about 20 mohm) is not in PARTS.
            analyse('Q2 -> SW3 (VBAT)', '/VBAT', [('Q2', '2')], [(('SW3', '2'), itot)]),
            analyse('SW3 -> Q6 (VSW)', '/VSW', [('SW3', '1')], [(('Q6', '2'), itot)]),
            analyse('Q6 -> L1 / L2 (VLED)', '/VLED', [('Q6', '3')],
                    [(p, a) for p, a in ((('L1', '1'), m['red']), (('L2', '1'), m['gw'])) if a > 0]),
            analyse('U2 -> cell - (BAT_N)', '/BAT_N', [('U2', '2')], [(('BT1', '2'), itot)]),
        ]
        inj = []
        if m['red']:
            inj += [(('U3', '4'), m['red'] - m['red_led']), (('R14', '2'), m['red_led'] * F_RED['R14']), (('R15', '2'), m['red_led'] * F_RED['R15']),
                    (('Q9', '2'), m['red_led'] * (F_RED['R42'] + F_RED['R43']))]
        if mode == 'nav':
            inj += [(('U4', '4'), m['gw'] - m['gw_led']), (('R16', '2'), m['gw_led'] * F_GRN['R16']), (('Q10', '2'), m['gw_led'] * F_GRN['R17'])]
        else:
            f = np.array([1 / 5.1, 1 / 7.54, 1 / 5.14]); f /= f.sum()
            inj += [(('U4', '4'), m['gw'] - m['gw_led']), (('R16', '2'), m['gw_led'] * f[0]), (('Q10', '2'), m['gw_led'] * f[1]),
                    (('Q1', '2'), m['gw_led'] * f[2])]
        gv, info = gnd_solve(inj, [('U2', '4'), ('U2', '5')])
        results['gnd'][mode] = dict(grid=info, pad_mV={f'{k[0]}.{k[1]}': round(v * 1e3, 2) for k, v in gv.items()})
        drop_tr = sum(s['sinks'][max(s['sinks'], key=lambda k: s['sinks'][k]['drop_mV'])]['drop_mV'] for s in sup)
        gdrop = max(v for k, v in gv.items() if k[0] in ('U3', 'U4')) * 1e3
        parts_mV = sum(PARTS.values()) * itot * 1e3
        results['supply'][mode] = dict(total_A=round(itot, 3), paths=sup, copper_drop_mV=round(drop_tr + gdrop, 1),
                                       gnd_return_mV=round(gdrop, 1), parts_drop_mV=round(parts_mV, 1),
                                       driver_vin_at_cell_3V0=round(VCELL - (drop_tr + gdrop + parts_mV) / 1e3, 3),
                                       copper_loss_mW=round(sum(s['loss_mW'] for s in sup) + 0, 1))
        # sense-resistor Kelvin error: voltage between the sense resistor's GND pad and the IC's GND pin
        kel = {}
        if m['red']:
            kel['red'] = (gv[('R14', '2')] - gv[('U3', '4')]) * 1e3
        kel['gw'] = (gv[('R16', '2')] - gv[('U4', '4')]) * 1e3
        results['gnd'][mode]['sense_gnd_offset_mV'] = {k: round(v, 3) for k, v in kel.items()}
        results['gnd'][mode]['sense_error_pct'] = {k: round(v / 200 * 100, 2) for k, v in kel.items()}   # FB ref 200 mV

    # Charging (USB in, light off): 1.5 A from L3 through VBAT, Q2 and BAT_RAW into the cell, back on BAT_N.
    ICHG = 1.5
    results['charge'] = [
        analyse('L3 -> Q2 (VBAT, charging)', '/VBAT', [('L3', '2')], [(('Q2', '2'), ICHG)]),
        analyse('Q2 -> cell + (BAT_RAW, charging)', '/BAT_RAW', [('Q2', '3')], [(('BT1', '1'), ICHG)]),
        analyse('cell - -> U2 (BAT_N, charging)', '/BAT_N', [('BT1', '2')], [(('U2', '2'), ICHG)]),
    ]

    if rec is not None:
        rec.phase('outputs')
    R1 = 0.111 / 2
    W1 = WHITE['i_led'] / 2
    OUT = [
        ('VOUT_RED: D34 -> both red strings', '/VOUT_RED', [('D34', '1')], [(('D4', '2'), R1), (('D12', '2'), R1)]),
    ] + [(f'{n} (red string 1)', n, [(a, '1')], [((b_, '2'), R1)]) for n, a, b_ in
         [('Net-(D4-K)', 'D4', 'D5'), ('Net-(D5-K)', 'D5', 'D6'), ('Net-(D6-K)', 'D6', 'D7'), ('Net-(D7-K)', 'D7', 'D8'), ('Net-(D8-K)', 'D8', 'D9')]] + [
        ('RED1_K: D9 -> R12', '/RED1_K', [('D9', '1')], [(('R12', '1'), R1)]),
    ] + [(f'{n} (red string 2)', n, [(a, '1')], [((b_, '2'), R1)]) for n, a, b_ in
         [('Net-(D12-K)', 'D12', 'D13'), ('Net-(D13-K)', 'D13', 'D14'), ('Net-(D14-K)', 'D14', 'D15'), ('Net-(D15-K)', 'D15', 'D16'), ('Net-(D16-K)', 'D16', 'D17')]] + [
        ('RED2_K: D17 -> R13', '/RED2_K', [('D17', '1')], [(('R13', '1'), R1)]),
        ('FB_RED: R12/R13 -> R14/R15/R42/R43 (nav)', '/FB_RED', [('R12', '2')], [((r, '1'), 0.111 * f) for r, f in F_RED.items()]),
        ('RED_BRIGHT: R42/R43 -> Q9 (nav)', '/RED_BRIGHT', [('R42', '2')], [(('Q9', '3'), 0.111 * (F_RED['R42'] + F_RED['R43']))]),
        ('GRN_BRIGHT: R17 -> Q10', '/GRN_BRIGHT', [('R17', '2')], [(('Q10', '3'), 0.066 * F_GRN['R17'])]),
        ('VOUT_GW: D35 -> green string (nav)', '/VOUT_GW', [('D35', '1')], [(('D1', '2'), GREEN['i_led'])]),
        ('VOUT_GW: D35 -> R18/R19 white (stern)', '/VOUT_GW', [('D35', '1')], [(('R18', '1'), W1), (('R19', '1'), W1)]),
        ('Net-(D1-K) (green)', 'Net-(D1-K)', [('D1', '1')], [(('D2', '2'), GREEN['i_led'])]),
        ('Net-(D2-K) (green)', 'Net-(D2-K)', [('D2', '1')], [(('D3', '2'), GREEN['i_led'])]),
        ('GREEN_K: D3 -> Q4', '/GREEN_K', [('D3', '1')], [(('Q4', '3'), GREEN['i_led'])]),
        ('WH1_A: R18 -> D20', '/WH1_A', [('R18', '2')], [(('D20', '2'), W1)]),
        ('Net-(D20-K) (white 1)', 'Net-(D20-K)', [('D20', '1')], [(('D22', '2'), W1)]),
        ('Net-(D22-K) (white 1)', 'Net-(D22-K)', [('D22', '1')], [(('D24', '2'), W1)]),
        ('Net-(D24-K) (white 1)', 'Net-(D24-K)', [('D24', '1')], [(('D26', '2'), W1)]),
        ('WH2_A: R19 -> D21', '/WH2_A', [('R19', '2')], [(('D21', '2'), W1)]),
        ('Net-(D21-K) (white 2)', 'Net-(D21-K)', [('D21', '1')], [(('D23', '2'), W1)]),
        ('Net-(D23-K) (white 2)', 'Net-(D23-K)', [('D23', '1')], [(('D25', '2'), W1)]),
        ('Net-(D25-K) (white 2)', 'Net-(D25-K)', [('D25', '1')], [(('D27', '2'), W1)]),
        ('WHITE_K: D26/D27 -> Q5', '/WHITE_K', [('Q5', '3')], [(('D26', '1'), W1), (('D27', '1'), W1)]),
    ]
    for name, net, src, sinks in OUT:
        results['outputs'][name] = analyse(name, net, src, sinks)

    # string balance: copper resistance per red string vs the 10 ohm ballast
    s1 = [v for k, v in results['outputs'].items() if 'red string 1' in k or k.startswith('RED1_K')]
    s2 = [v for k, v in results['outputs'].items() if 'red string 2' in k or k.startswith('RED2_K')]
    r1 = sum(max(x['sinks'].values(), key=lambda s: s['drop_mV'])['drop_mV'] for x in s1) / 1e3 / R1
    r2 = sum(max(x['sinks'].values(), key=lambda s: s['drop_mV'])['drop_mV'] for x in s2) / 1e3 / R1
    vr = results['outputs']['VOUT_RED: D34 -> both red strings']['sinks']
    r1 += vr['D4.2']['drop_mV'] / 1e3 / R1 * 0.5
    r2 += vr['D12.2']['drop_mV'] / 1e3 / R1 * 0.5
    results['red_string_balance'] = dict(copper_ohm_string1=round(r1, 3), copper_ohm_string2=round(r2, 3),
                                         imbalance_pct_with_10ohm_ballast=round(abs(r1 - r2) / (10 + 2 * 0.37) * 100, 2))

    if rec is not None:
        rec.phase('write')
    json.dump(results, open(os.path.join(HERE, 'results_paths.json'), 'w'), indent=1)

    # ---------------------------------------------------------------- report
    a = results['assumptions']
    print(f"via {a['via']['drill_mm']}/{a['via']['pad_mm']} mm: {a['via']['R_mohm']} mohm, {a['via']['L_nH']} nH, "
          f"{a['via']['I_10C_A']} A for 10 C rise ({a['via']['I_10C_conservative_A']} A conservative)")
    print(f"input currents at {VCELL} V: red {a['input_A']['red']} A, green (nav) {a['input_A']['green_nav']} A, white (stern) {a['input_A']['white_stern']} A")
    for mode, s in results['supply'].items():
        print(f"\n== supply, {mode}: {s['total_A']} A from the cell")
        for p in s['paths']:
            sk = ', '.join(f"{k} {v['drop_mV']} mV" for k, v in p['sinks'].items())
            hs = p.get('hottest_segment', {})
            print(f"  {p['path']:28s} {p['main_path_mm']:6.1f} mm w {p['main_widths_mm']} vias {p['vias_main_path']}/{p['vias']} "
                  f"max via {p['max_via_A']} A | drop {sk} | {p['loss_mW']} mW | L {p['L_series_nH']} nH | "
                  f"hottest {hs.get('width_mm')} mm @ {hs.get('I_A')} A dT {hs.get('dT_C')} C")
        g = results['gnd'][mode]
        print(f"  GND return (grid {g['grid']['cells']} cells, {g['grid']['iterations']} it): " +
              ', '.join(f'{k} {v} mV' for k, v in g['pad_mV'].items()))
        print(f"  sense GND offset: {g['sense_gnd_offset_mV']} mV -> LED current error {g['sense_error_pct']} %")
        print(f"  copper drop {s['copper_drop_mV']} mV (GND {s['gnd_return_mV']}), parts {s['parts_drop_mV']} mV -> driver VIN {s['driver_vin_at_cell_3V0']} V")
    print('\n== charging, 1.5 A')
    for p in results['charge']:
        hs = p.get('hottest_segment', {})
        print(f"  {p['path']:34s} {p['main_path_mm']:6.1f} mm w {p['main_widths_mm']} vias {p['vias_main_path']}/{p['vias']} "
              f"max via {p['max_via_A']} A | drop {list(p['sinks'].values())[0]['drop_mV']} mV | {p['loss_mW']} mW | "
              f"hottest {hs.get('width_mm')} mm dT {hs.get('dT_C')} C")
    print('\n== driver outputs')
    for k, p in results['outputs'].items():
        d = max(p['sinks'].values(), key=lambda s: abs(s['drop_mV']))['drop_mV']
        hs = p.get('hottest_segment', {})
        print(f"  {k:40s} {p['main_path_mm']:6.1f} mm w {p['main_widths_mm']} vias {p['vias_main_path']} drop {d} mV "
              f"J {hs.get('J_A_per_mm2')} A/mm2 dT {hs.get('dT_C')} C")
    print('\n', results['red_string_balance'])


if __name__ == '__main__':
    with perflog.run(__file__, VERSION) as rec:
        main(rec)
