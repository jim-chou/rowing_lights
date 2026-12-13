"""Steady-state heat model of the preliminary board and its YDL 113442 pouch in the closed tube.

Same method as designs/d18650/sim/thermal.py (its docstring explains the grid), with this board's
copper, its own currents and the battery as a 44 x 34 x 11 mm block on the green face. Nav and
stern run in the closed tube. The USB-C sockets are inside the tube, so charging needs the
enclosure open: "open air" is the board out in room air, and the closed-tube charging figures are
only an upper bound for a board left inside the open tube.

Run: ../../../.venv/Scripts/python.exe -I thermal.py            (prints; writes results_thermal.json)
     ... thermal.py --check [fine.npz]                          (energy balance, grid size, no-heat case)
Refresh the copper after a layout change, on a copy of the board:
     "C:/Program Files/KiCad/10.0/bin/python.exe" ../../d18650/sim/thermal_dump.py copy.kicad_pcb thermal_board.npz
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
    ap.add_argument("--check", action="store_true", help="check energy balance, grid size and no-heat case")
    ap.add_argument("fine", metavar="FINE_NPZ", nargs="*",
                    help="optional finer .npz raster(s) to compare under --check")
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    a = ap.parse_args(argv)
    if a.fine and not a.check:
        ap.error("extra files are only used with --check")
    if any(not f.endswith(".npz") for f in a.fine):
        ap.error("expected .npz file(s)")
    return a


if __name__ == "__main__":
    _COMMON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "common")
    if _COMMON not in sys.path:
        sys.path.insert(0, _COMMON)
    import perflog  # noqa: E402
    _ARGS = perflog.parse(_parse_args, __file__, VERSION)

import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SB = 5.67e-8
K_FR4 = 0.8
RED = ["D7", "D25", "D9", "D26", "D11", "D27", "D32", "D33"]
GREEN = ["D1", "D3", "D5"]
WHITE = [f"D{i}" for i in range(18, 24)]
RTH_JS = dict(red=30.0, green=7.5, white=15.0)     # junction to board, K/W; red and white assumed, green OSRAM
BLOCK = (5.9, 49.9, 72.0, 106.0, 11.0)             # battery: x, x, y, y, thickness (combined/board.json)
PACK_R = 0.16                                      # ohm: limit of a like 1800 mAh pouch; YDL gives none
CONTACT = 50.0                                     # W/m2K, battery to board: about 0.5 mm of air (assumed)


def losses(mode):
    """Heat per part in W, light in W, heat in the battery in W. Currents and voltages at 3.7 V from
    results_drivers.json; driver efficiency 85 %, as for the d18650 board (the simulation's 94 %
    leaves out switching losses). Light: red 30 %, green 50 %, white 60 % of the electrical power."""
    if mode == "nav":
        r, g = 1.94 * 0.040, 2.563 * 0.0625
        q = {d: r * 0.70 for d in RED} | {d: g * 0.50 for d in GREEN}
        q |= dict(U3=0.070, L2=0.022, D16=0.018, R2=0.004, R4=0.004)
        q |= dict(U2=0.042, L1=0.015, D15=0.028, R1=0.0085, R7=0.004, Q1=0.007, Q3=0.007)
        return q, 8 * r * 0.30 + 3 * g * 0.50, 0.33 ** 2 * PACK_R
    if mode == "stern":
        w = 2.671 * 0.0392
        q = {d: w * 0.40 for d in WHITE} | dict(U4=0.071, L3=0.022, D17=0.018, R3=0.008, Q1=0.002, Q3=0.002)
        return q, 6 * w * 0.60, 0.186 ** 2 * PACK_R
    # 580 mA from 5 V through D28 (0.45 V) and the linear TP4056
    v = {"charge": 3.7, "charge_low_cell": 3.2}[mode]
    return dict(D28=0.26, U1=0.58 * (5 - 0.45 - v), R16=0.008, D13=0.006), 0.0, 0.58 ** 2 * PACK_R


class Board:
    def __init__(self, k=1, path=os.path.join(HERE, "thermal_board.npz")):
        d = np.load(path)
        ny, nx = d["shape"]
        cu = [np.unpackbits(d[s], axis=1)[:, :nx].astype(float)[:ny // k * k, :nx // k * k]
              .reshape(ny // k, k, nx // k, k).mean(axis=(1, 3)) for s in "FB"]
        self.cu = np.array(cu)
        self.h, self.x0 = float(d["step"]) * k, float(d["x0"])
        self.ny, self.nx = self.cu.shape[1:]
        sheet = 390 * 35e-6 * self.cu + K_FR4 * 0.8e-3
        self.gx = 2 / (1 / sheet[:, :, 1:] + 1 / sheet[:, :, :-1])
        self.gy = 2 / (1 / sheet[:, 1:] + 1 / sheet[:, :-1])
        self.a = (self.h * 1e-3) ** 2
        self.gz = np.full((self.ny, self.nx), 0.3 / 1.6e-3 * self.a)
        for vx, vy, dr in d["vias"]:
            j, i = min(int(vy / self.h), self.ny - 1), min(int((vx - self.x0) / self.h), self.nx - 1)
            self.gz[j, i] += np.pi * dr * 1e-3 * 20e-6 * 390 / 1.6e-3
        self.pads = {}
        for ref, side, g in zip(d["pad_ref"], d["pad_side"], d["pad_geo"]):
            self.pads.setdefault(str(ref), []).append((0 if side == "F" else 1, *g))
        X, Y = np.meshgrid(self.x0 + (np.arange(self.nx) + 0.5) * self.h, (np.arange(self.ny) + 0.5) * self.h)
        self.under = (X > BLOCK[0]) & (X < BLOCK[1]) & (Y > BLOCK[2]) & (Y < BLOCK[3])

    def mask(self, ref):
        m = np.zeros_like(self.cu, bool)
        for side, x, y, w, h in self.pads[ref]:
            i0, i1 = int((x - w / 2 - self.x0) / self.h), int(np.ceil((x + w / 2 - self.x0) / self.h))
            j0, j1 = int((y - h / 2) / self.h), int(np.ceil((y + h / 2) / self.h))
            m[side, max(j0, 0):max(j1, j0 + 1), max(i0, 0):max(i1, i0 + 1)] = True
        return m

    def at(self, T, ref):
        return float(T[self.mask(ref)].mean())

    def solve(self, q, light, qbat, tamb, wind=0.0, hin=1.0, contact=CONTACT, open_air=False):
        """Temperatures of the board and of [air F, air B, wall F, wall B, battery]."""
        Q = np.zeros_like(self.cu)
        for ref, p in q.items():
            m = self.mask(ref)
            Q[m] += p / m.sum()
        Q += 0.075 * light / Q.size                # 15 % of the light stays inside: half board, half wall
        s = np.array([0, 0, 0.0375 * light, 0.0375 * light, qbat])
        L, R, H = 0.109, 0.02815, 0.115   # R: measured 56.3 mm inside diameter (2026-12-12)
        Aw = np.pi * R * H + np.pi * R * R
        bx, by, bz = (BLOCK[1] - BLOCK[0]) / 1e3, (BLOCK[3] - BLOCK[2]) / 1e3, BLOCK[4] / 1e3
        Abat = bx * by + 2 * (bx + by) * bz        # outer face and four sides
        free = np.array([~self.under, np.ones_like(self.under)])
        Ab = free.sum(axis=(1, 2)) * self.a
        T, n = np.full_like(self.cu, tamb + 15.0), np.full(5, tamb + 10.0)
        nat = lambda dT, l: 1.42 * (max(abs(dT), 0.5) / l) ** 0.25
        rad = lambda a, b: 4 * SB * ((a + b) / 2 + 273.15) ** 3
        hwind = 0.193 * (wind * 0.06 / 1.6e-5) ** 0.618 * 0.71 ** (1 / 3) * 0.026 / 0.06
        for outer in range(40):
            Told, nold = T.copy(), n.copy()
            gA, gW, gC = np.zeros_like(T), np.zeros_like(T), np.zeros_like(T)
            S, G = np.zeros((5, 5)), np.zeros(5)
            for f in (0, 1):
                gA[f] = free[f] * hin * 1.42 * (np.maximum(abs(T[f] - n[f]), 0.5) / L) ** 0.25 * self.a
                gW[f] = free[f] * hin * rad(T[f], n[2 + f]) / (1 / 0.9 + Ab[f] / Aw * (1 / 0.9 - 1)) * self.a
                S[f, 2 + f] = hin * nat(n[f] - n[2 + f], H) * Aw
                he = (hwind if wind else nat(n[2 + f] - tamb, H)) + 0.9 * rad(n[2 + f], tamb)
                G[2 + f] = 1 / (1 / he + 1.5e-3 / 0.2) * Aw * 1.05
            gC[0] = self.under * contact * self.a
            S[0, 4] = hin * nat(n[4] - n[0], 0.034) * Abat
            S[2, 4] = hin * 0.8 * rad(n[4], n[2]) * Abat
            if open_air:                            # no tube: air and wall nodes tied to the room
                S[:4, :4] = 0
                G[:] = 0
                G[:4] = 1e3
            S = S + S.T
            D = np.diag(S.sum(1) + G + [gA[0].sum(), gA[1].sum(), gW[0].sum(), gW[1].sum(), gC.sum()]) - S

            def mul(t, m):
                o = (gA + gW + gC) * t
                fx, fy = self.gx * (t[:, :, 1:] - t[:, :, :-1]), self.gy * (t[:, 1:] - t[:, :-1])
                fz = self.gz * (t[0] - t[1])
                o[:, :, 1:] += fx; o[:, :, :-1] -= fx; o[:, 1:] += fy; o[:, :-1] -= fy
                o[0] += fz; o[1] -= fz
                for f in (0, 1):
                    o[f] -= gA[f] * m[f] + gW[f] * m[2 + f]
                o -= gC * m[4]
                return o, D @ m - [(gA[0] * t[0]).sum(), (gA[1] * t[1]).sum(), (gW[0] * t[0]).sum(),
                                   (gW[1] * t[1]).sum(), (gC * t).sum()]

            P = gA + gW + gC + self.gz
            P[:, :, 1:] += self.gx; P[:, :, :-1] += self.gx; P[:, 1:] += self.gy; P[:, :-1] += self.gy
            Pm = np.diag(D)
            t, m = T - tamb, n - tamb
            o, e = mul(t, m)
            r, rm = Q - o, s - e
            p, pm = r / P, rm / Pm
            rz = (r * p).sum() + rm @ pm
            stop = 1e-9 * max(Q.sum() + s.sum(), 1e-3) ** 2
            for it in range(20000):
                if rz < stop:
                    break
                o, e = mul(p, pm)
                al = rz / ((p * o).sum() + pm @ e)
                t = t + al * p; m = m + al * pm; r = r - al * o; rm = rm - al * e
                z, zm = r / P, rm / Pm
                new = (r * z).sum() + rm @ zm
                p, pm, rz = z + new / rz * p, zm + new / rz * pm, new
            T, n = t + tamb, m + tamb
            if abs(T - Told).max() < 0.02 and abs(n - nold).max() < 0.02:
                break
        self.last = dict(heat_in=round(float(Q.sum() + s.sum()), 4), heat_out=round(float((G * (n - tamb)).sum()), 4), passes=outer + 1)
        return T, n


def report(b, mode, tamb, loss=1.0, **kw):
    q, light, qbat = losses(mode)
    q = {k: v * loss for k, v in q.items()}
    T, n = b.solve(q, light, qbat * loss, tamb, **kw)
    r = dict(battery=n[4], air_red_side=n[1], air_green_side=n[0], wall=n[2:4].mean(), board_under_battery=T[0][b.under].mean(),
             heat_W=b.last["heat_in"])
    for name, refs in (("red", RED), ("green", GREEN), ("white", WHITE)):
        if refs[0] in q:
            j = [b.at(T, d) + q[d] * RTH_JS[name] for d in refs]
            r[name + "_chip_mean"], r[name + "_chip_max"] = np.mean(j), max(j)
    if "U1" in q:
        r["U1_board"], r["D28_board"] = b.at(T, "U1"), b.at(T, "D28")
    return {k: round(float(v), 2 if k == "heat_W" else 1) for k, v in r.items()}


HOT, COOL = dict(hin=0.8, loss=1.15), dict(hin=1.25, loss=0.9)
TUBE = {"still air": {}, "3 m/s wind": dict(wind=3.0), "hot case": HOT, "cool case": COOL,
        "battery taped to the board": dict(contact=300.0), "battery 2 mm off the board": dict(contact=15.0)}
OPEN = {"open air": dict(open_air=True), "open air, hot case": dict(open_air=True, **HOT),
        "open air, cool case": dict(open_air=True, **COOL), "closed tube (upper bound)": {}}


def job(j):
    mode, sc, ta = j
    return report(Board(), mode, float(ta), **(TUBE if mode in ("nav", "stern") else OPEN)[sc])


if __name__ == "__main__":
    with perflog.run(__file__, VERSION) as rec:
        rec.add_file(os.path.join(HERE, "thermal_board.npz"))
        rec.work["mode"] = "check" if _ARGS.check else "solve"
        if _ARGS.check:
            rec.phase("check")
            for f in _ARGS.fine:
                rec.add_file(f)
            for b in [Board(1), Board(2)] + [Board(1, a) for a in _ARGS.fine]:
                print(f"grid {b.h} mm:", report(b, "nav", 25.0), b.last)
            b = Board()
            print("charge, open air:", report(b, "charge", 25.0, open_air=True), b.last)
            T, n = b.solve({}, 0, 0, 25.0)
            print("no heat: largest rise", abs(T - 25).max())
            sys.exit()
        jobs = [(m, sc, ta) for m in ("nav", "stern") for sc in TUBE for ta in (25, 35, 43)]
        jobs += [(m, sc, ta) for m in ("charge", "charge_low_cell") for sc in OPEN for ta in (25, 35, 45)]
        workers = min(6, os.cpu_count() or 1)
        rec.work["jobs"] = len(jobs)
        rec.work["workers"] = workers
        rec.phase("solve")
        out = dict(note="Temperatures in C, calculated. hot case: 15 % more heat, 20 % less heat transfer; cool case: 10 % less, 25 % more.")
        with ProcessPoolExecutor(workers) as ex:
            for (m, sc, ta), r in zip(jobs, ex.map(job, jobs)):
                out.setdefault(m, {}).setdefault(sc, {})[str(ta)] = r
                print(m, "|", sc, "|", ta, r, flush=True)

        def outside_at(m, sc, key, t):
            """Outside temperature at which key reaches t (straight line through the cases)."""
            p = [(v[key], float(k)) for k, v in out[m][sc].items()]
            g, c = np.polyfit([x[0] for x in p], [x[1] for x in p], 1)
            return round(float(g * t + c), 1)

        out["outside_limits"] = dict(
            battery_60C={m: {sc: outside_at(m, sc, "battery", 60) for sc in TUBE} for m in ("nav", "stern")},
            battery_45C_charging={m: {sc: outside_at(m, sc, "battery", 45) for sc in OPEN} for m in ("charge", "charge_low_cell")},
            red_derating_48C_air={sc: outside_at("nav", sc, "air_red_side", 48) for sc in TUBE})
        print(json.dumps(out["outside_limits"], indent=1))
        rec.phase("write")
        with open(os.path.join(HERE, "results_thermal.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
